"""Recordings -> one WAV per line + timing.json (length and mouth shapes at the film's frame rate).

    python3 lips.py FILM.py --out vo  N1=noura_part1.mp3:a1,a2,a3  B1=bigfoot.wav:b1b,b2b
    python3 lips.py FILM.py --out vo  a1=a1.wav a2=a2.wav            (already one file per line)

Each recording must hold its lines in order with about 0.7 s or more between them.
Speech check is optional: set LG_WHISPER to a folder with sherpa-onnx whisper files (encoder/decoder .onnx, tokens.txt)."""
import sys,os,json,re,glob,subprocess,numpy as np,soundfile as sf
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
SRB=48000; TX={}
def load(p,sr=SRB): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').copy()
_r=None
def asr(x):
    """words heard, or None when no speech model is set up"""
    global _r
    m=os.environ.get('LG_WHISPER')
    if not m: return None
    import sherpa_onnx
    if _r is None: g=lambda p:sorted(glob.glob(os.path.join(m,p)))[0]; _r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=g('*encoder*.onnx'),decoder=g('*decoder*.onnx'),tokens=g('*tokens.txt'),num_threads=2)
    s=_r.create_stream(); s.accept_waveform(16000,np.r_[np.zeros(3200,'f4'),x,np.zeros(6400,'f4')]); _r.decode_stream(s); return s.result.text.strip()
def isl(x,sr=SRB,th=-42,gap=.16):
    h=int(sr*.01); n=len(x)//h; e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7); pk=np.percentile(e,96); a=e>pk+th; o=[]; i=0
    while i<n:
        if a[i]:
            j=i
            while j<n and a[j]: j+=1
            if o and (i-o[-1][1])*.01<gap: o[-1][1]=j
            else: o.append([i,j])
            i=j
        else: i+=1
    return [(a*.01,b*.01) for a,b in o if b-a>4]
W=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower().replace('-',' ')).split()
def split(ids,x):
    """dynamic programming: join sound islands into the expected lines, longest gaps between lines, lengths matching the text"""
    I=isl(x); m,n=len(I),len(ids); syl=[max(1,len(re.findall(r'[aeiouy]+',TX[i].lower()))) +1.2*TX[i].count('...')+1.0*TX[i].count('. ') for i in ids]; tot=sum(b-a for a,b in I); R=tot/sum(syl)*1.15
    assert m>=n, f'found {m} bursts of speech for {n} lines: a line is missing or the pauses are too short'
    INF=1e9; D=np.full((n+1,m+1),INF); B=np.zeros((n+1,m+1),int); D[0,0]=0
    for a in range(1,n+1):
        for j in range(a,m+1):
            for i in range(a-1,j):
                if D[a-1,i]>=INF: continue
                d=I[j-1][1]-I[i][0]; g=(I[i][0]-I[i-1][1]) if i else 1; inner=max([I[q+1][0]-I[q][1] for q in range(i,j-1)] or [0])
                c=D[a-1,i]+abs(np.log((d+.15)/(syl[a-1]*R+.15)))*1.6+max(0,.8-g)*2.6+max(0,inner-.55)*1.6
                if c<D[a,j]: D[a,j]=c; B[a,j]=i
    o=[]; j=m
    for a in range(n,0,-1): i=B[a,j]; o.append((I[i][0],I[j-1][1])); j=i
    return list(zip(ids,o[::-1])),I
def mouth(x,sr=SRB,fps=24):
    h=sr//fps; n=int(np.ceil(len(x)/h)); x=np.r_[x,np.zeros(n*h+4096-len(x),'f4')]; O=dict(mo=[],mw=[],mr=[]); win=np.hanning(2048); f=np.fft.rfftfreq(2048,1/sr); lev=[]
    for i in range(n):
        s=x[i*h:i*h+2048]*win; S=np.abs(np.fft.rfft(s))**2+1e-12; b=lambda a,c:S[(f>=a)&(f<c)].sum(); T=b(90,6000); lev.append(10*np.log10(T)); lo,f1,f2,hi=b(90,420)/T,b(420,1000)/T,b(1500,3000)/T,b(3500,6000)/T
        O['mo'].append((.42+1.25*f1)*(1-.45*lo)); O['mw'].append(np.clip((f2+hi)*3.2-.25,-.4,1)); O['mr'].append(np.clip((lo-.52)*1.7,0,1)*(f1<.4))
    lev=np.array(lev); g=np.clip((lev-(np.percentile(lev,95)-27))/21,0,1)**1.15; mo=np.clip(np.array(O['mo'])*g,0,1); mo[mo<.07]=0
    mo=np.convolve(np.r_[mo[0],mo,mo[-1]],[.16,.68,.16],'valid'); sm=lambda y:np.convolve(np.r_[y[0],y,y[-1]],[.25,.5,.25],'valid'); mo[-1]=0
    return dict(mo=[round(float(v),3) for v in mo],mw=[round(float(v),3) for v in sm(np.array(O['mw'])*g)],mr=[round(float(v),3) for v in sm(np.array(O['mr'])*g)])
def main():
    from render import load as film
    a=sys.argv[1:]; out='vo'
    if '--out' in a: i=a.index('--out'); out=a[i+1]; a=a[:i]+a[i+2:]
    F=film(a[0]); TX.update({i:x for i,(w,x) in F.text.items()}); os.makedirs(out,exist_ok=True); tj=f'{out}/timing.json'; T=json.load(open(tj)) if os.path.exists(tj) else {}; low=[]
    for q in a[1:]:
        k,p=q.split('=',1); p,ids=(p.rsplit(':',1)+[None])[:2] if ':' in p else (p,None); ids=ids.split(',') if ids else [k]; x=load(p); y=load(p,16000)
        S=split(ids,x)[0] if len(ids)>1 else [(ids[0],(isl(x)[0][0],isl(x)[-1][1]))]
        for i,(s0,s1) in S:
            s0=max(0,s0-.05); s1=min(len(x)/SRB,s1+.16); s=x[int(s0*SRB):int(s1*SRB)].copy(); n=int(.012*SRB); s[:n]*=np.linspace(0,1,n); n=int(.06*SRB); s[-n:]*=np.linspace(1,0,n); sf.write(f'{out}/{i}.wav',s,SRB,subtype='FLOAT')
            h=asr(y[int(s0*16000):int(s1*16000)]); ok=None if h is None else len(set(W(TX[i]))&set(W(h)))/max(1,len(set(W(TX[i]))))
            if ok is not None and ok<.5: low.append(i)
            print(f"{i:5} {s1-s0:5.2f}s {'' if ok is None else f'{ok:.2f}'} {'<<< check' if i in low else ''} {TX[i][:56]} | {(h or '')[:56]}"); T[i]=dict(dur=round(s1-s0,3),**mouth(s,fps=F.FPS))
    json.dump(T,open(tj,'w')); print(len(T),'of',len(TX),'lines timed ->',tj,'| check by ear:',low or 'none flagged')
if __name__=='__main__': main()
