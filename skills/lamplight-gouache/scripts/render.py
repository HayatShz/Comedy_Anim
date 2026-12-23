"""python3 render.py FILM.py info
   python3 render.py FILM.py stills OUT.jpg [shot|seconds ...]      look before you render
   python3 render.py FILM.py video OUT.mp4 [--audio MIX.wav] [--from S --to S] [--procs 2] [--crf 19] [--keep DIR]
Renders each take to its own file (safe to stop and rerun with --keep), joins them, adds sound."""
import argparse, importlib.util, os, re, shutil, subprocess, sys, tempfile, time
from multiprocessing import Process
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'library')]
def load(p):
    sys.path.insert(0, os.path.dirname(os.path.abspath(p))); s = importlib.util.spec_from_file_location('film_module', p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.film
def enc(F, p, crf): return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{F.W}x{F.H}', '-r', str(F.FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '48', p], stdin=subprocess.PIPE)
def jobs(F, a, b):
    e = [round(k['a']*F.FPS) for k in F.takes]+[F.n]; J = [(i, max(e[i], a), min(e[i+1], b)) for i in range(len(F.takes))]; return [j for j in J if j[2] > j[1]]
def work(film, js, D, crf):
    F = load(film); t0 = time.time(); n = 0
    for i, a, b in js:
        o = f'{D}/{i:04}_{a}_{b}.mp4'
        if os.path.exists(o): continue
        p = enc(F, o+'.part.mp4', crf)
        for f in range(a, b): p.stdin.write(F.frame(f, F.takes[i]).tobytes()); n += 1
        p.stdin.close()
        if p.wait(): sys.exit(1)
        os.rename(o+'.part.mp4', o); print(f"{F.takes[i]['shot']:10} {b-a:4} frames  {(time.time()-t0)/n:.2f} s/frame", flush=True)
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('film'); ap.add_argument('mode', choices=['info', 'stills', 'video']); ap.add_argument('rest', nargs='*'); ap.add_argument('--audio'); ap.add_argument('--from', dest='a', type=float, default=0); ap.add_argument('--to', dest='b', type=float); ap.add_argument('--procs', type=int, default=os.cpu_count() or 2); ap.add_argument('--crf', type=int, default=19); ap.add_argument('--keep'); o = ap.parse_args(); F = load(o.film)
    if F.fake: print(f'NOTE stand-in timing for {len(F.fake)} of {len(F.text)} lines (no recordings yet)')
    if o.mode == 'info':
        print(f'{F.total:.1f} s, {F.n} frames, {len(F.takes)} takes'); [print(f"{k['a']:7.1f} {k['b']:7.1f}  {k['shot']}") for k in F.takes]; return
    if o.mode == 'stills':
        import cv2, numpy as np
        A = o.rest[1:] or list(dict.fromkeys(k['shot'] for k in F.takes)); I = []
        for x in A:
            if re.fullmatch(r'[\d.]+', x): f = int(float(x)*F.FPS)
            else: k = next(k for k in F.takes if k['shot'] == x); f = int((k['a']+min(2.2, (k['b']-k['a'])*.7))*F.FPS)
            im = F.frame(min(f, F.n-1)); I.append(cv2.resize(im, (960, round(960*F.H/F.W)), interpolation=3))
        if len(I) % 2: I.append(I[0]*0)
        cv2.imwrite(o.rest[0], np.vstack([np.hstack(I[i:i+2]) for i in range(0, len(I), 2)])); print('wrote', o.rest[0], A); return
    D = o.keep or tempfile.mkdtemp(); os.makedirs(D, exist_ok=True); a = int(o.a*F.FPS); b = min(F.n, int(o.b*F.FPS)) if o.b else F.n; J = jobs(F, a, b); g = {}
    for j in J: g.setdefault(F.takes[j[0]]['shot'], []).append(j)            # one shot stays in one process: its painted layers are reused
    Q = [[] for _ in range(o.procs)]
    for q in sorted(g.values(), key=lambda q: -sum(x[2]-x[1] for x in q)): min(Q, key=lambda z: sum(x[2]-x[1] for x in z)).extend(q)
    P = [Process(target=work, args=(o.film, q, D, o.crf)) for q in Q if q]; [p.start() for p in P]; [p.join() for p in P]
    if any(p.exitcode for p in P): sys.exit('a render process failed')
    l = f'{D}/list.txt'; open(l, 'w').write(''.join(f"file '{os.path.abspath(D)}/{i:04}_{x}_{y}.mp4'\n" for i, x, y in J)); out = o.rest[0]
    c = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', l]
    if o.audio: c += ['-ss', str(a/F.FPS), '-i', o.audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '320k', '-t', str((b-a)/F.FPS)]
    subprocess.run(c+['-c:v', 'copy', '-movflags', '+faststart', out], check=True); print('wrote', out, f'{(b-a)/F.FPS:.1f} s')
    if not o.keep: shutil.rmtree(D)
if __name__ == '__main__': main()
