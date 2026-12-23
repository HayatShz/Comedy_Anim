"""Forest (dawn/dusk, five depth layers), tiny walking figures, and the paper-and-ink kit: paper, text, stamp, footprint, tree_ink, man_ink."""
from art import *
import noura as N, bigfoot as B
# ---------- forest --------------------------------------------------
PAL=dict(dawn=dict(sky=['#7fb0b4','#cfd9bf','#f7dfa6'],lay=['#a9bfae','#7d9f97','#4f7a78','#2b5254','#12282d'],bark='#d9a26a',sun='#fff0bd'),
         dusk=dict(sky=['#1b2350','#5b3a6b','#e0714f'],lay=['#8a5a78','#5e4270','#3c3159','#241f40','#0e0c1f'],bark='#e07a55',sun='#ffb27a'))
def forest_layer(c,L,pal,W=2500,H=1080,seed=0):
    """L 0 far .. 4 near"""
    p=PAL[pal]; r=np.random.default_rng(seed*10+L); col=C(p['lay'][L]); gy=H*(.70+.075*L)
    if L==4: gy=H*.97
    n=(26,17,11,7,4)[L]; tw=(22,40,74,124,215)[L]
    for i in range(n):
        x=(i+r.uniform(.1,.9))*W/n; w=tw*r.uniform(.75,1.3); 
        if L==4 and W*.25<x<W*.66: continue
        P=[(x-w*.40,-60),(x+w*.40,-60),(x+w*.46,gy*.5),(x+w*.55,gy*.86),(x+w*.95,gy+30),(x-w*.95,gy+30),(x-w*.55,gy*.86),(x-w*.46,gy*.5)]
        c.set_source_rgba(*col); smooth(c,P,True,.4); c.fill()
        if L>0:
            c.save(); smooth(c,P,True,.4); c.clip(); lt=C(p['bark'])
            for j in range(int(8+L*16)):
                bx=x+r.uniform(-.5,.5)*w; y0=r.uniform(-60,gy); l=r.uniform(60,260); u=(bx-x)/w+.5; k=mix(mix(col,C('#05060a'),.42),mix(col,lt,.55),u+r.normal(0,.18)); taper(c,[(bx,y0),(bx+r.normal(0,5),y0+l/2),(bx+r.normal(0,7),y0+l)],(*k[:3],.5),.5,.5,mid=1.5+L*1.6)
            c.set_source(lin(x+w*.2,0,x+w*.55,0,[(0,(*lt[:3],0)),(1,(*lt[:3],.42))])); c.paint(); c.restore()
        for j in range(int(r.integers(1,4))):
            by=r.uniform(40,gy*.6); s=r.choice([-1,1]); l=w*r.uniform(1,2.4)
            taper(c,[(x+s*w*.4,by),(x+s*(w*.4+l*.6),by-l*.05),(x+s*(w*.4+l),by+l*.2)],col,3+L*2,1)
            for q in range(44):
                f=q/44; X=x+s*(w*.4+l*f); Y=by-l*.05*math.sin(f*3.1)+l*.2*f*f*f
                for m in range(3): g=l*r.uniform(.05,.11)*(1.2-f*.7); a=r.uniform(-.25,.55); taper(c,[(X,Y),(X+s*math.sin(a)*g*.6,Y+math.cos(a)*g*.6),(X+s*math.sin(a*1.3)*g,Y+math.cos(a*1.3)*g)],col,2.2+L*1.1,.3)
    # ground
    P=[(-60,gy)]+[(x,gy+math.sin(x*.004+L*2)*14*(1+L*.3)+r.normal(0,5)) for x in range(0,W+120,120)]+[(W+80,H+60),(-60,H+60)]; c.set_source_rgba(*col); smooth(c,P,True,.5); c.fill()
    # ferns
    if L>=2:
        for i in range((0,0,26,24,20)[L]):
            x=r.uniform(0,W); y=gy+r.uniform(-4,40); s=(0,0,.42,.7,1.45)[L]*r.uniform(.7,1.25)
            for a in np.linspace(-2.7,-.45,9):
                ln=95*s*r.uniform(.8,1.2); q=[(x,y),(x+math.cos(a)*ln*.6,y+math.sin(a)*ln*.75),(x+math.cos(a)*ln*1.1,y+math.sin(a)*ln*.5)]; k=mix(col,C(p['bark']),.10+.12*(math.cos(a)>0)); taper(c,q,k,2.6*s,.6)
                for f in np.linspace(.25,.95,8):
                    X=(1-f)**2*q[0][0]+2*f*(1-f)*q[1][0]+f*f*q[2][0]; Y=(1-f)**2*q[0][1]+2*f*(1-f)*q[1][1]+f*f*q[2][1]; m=15*s*(1.1-f)
                    for sg in (-1,1): taper(c,[(X,Y),(X+math.cos(a+sg*1.05)*m,Y+math.sin(a+sg*1.05)*m)],k,3.4*s,.4)
def sky(c,pal,W=2500,H=1080):
    p=PAL[pal]; c.set_source(lin(0,0,0,H*.9,[(0,C(p['sky'][0])),(.55,C(p['sky'][1])),(1,C(p['sky'][2]))])); c.paint()
    s=C(p['sun']); X,Y=(W*.60,H*.40) if pal=='dawn' else (W*.42,H*.66); rad(c,X,Y,720,[(0,(*s[:3],.95)),(.14,(*s[:3],.62)),(1,(*s[:3],0))])
def shafts(c,pal,W=2500,H=1080,seed=1):
    r=np.random.default_rng(seed); s=C(PAL[pal]['sun'])
    for i in range(11):
        x=r.uniform(W*.25,W*.95); w=r.uniform(30,120); c.move_to(x,-40); c.line_to(x+w*.5,-40); c.line_to(x-620+w*2.1,H); c.line_to(x-620,H); c.close_path(); c.set_source(lin(0,0,0,H,[(0,(*s[:3],.26)),(1,(*s[:3],0))])); c.fill()
def mist(c,y,h,pal,a=.5,W=2500):
    s=C(PAL[pal]['sky'][2 if pal=='dawn' else 1]); c.set_source(lin(0,y-h,0,y+h,[(0,(*s[:3],0)),(.5,(*s[:3],a)),(1,(*s[:3],0))])); c.rectangle(0,y-h,W,2*h); c.fill()
def tiny_noura(c,x,y,s,ph=0,still=False):
    c.save(); c.translate(x,y); c.scale(s,s); b=0 if still else abs(math.sin(ph))*2.4; sw=0 if still else math.sin(ph)
    c.save(); c.translate(4,2); c.scale(1,.18); rad(c,0,0,40,[(0,C('#05070a',.55)),(1,C('#05070a',0))]); c.restore()
    for k in (-1,1): fx=k*sw*11; fill(c,[(fx-8,-10),(fx+5,-10),(fx+15,-1),(fx+14,2),(fx-8,2)],C('#5a3a28'),.5)
    fill(c,[(-15,-122-b),(15,-122-b),(24,-70-b),(30-sw*2,-20),(34-sw*5,-6),(0,-2),(-32-sw*5,-6),(-28,-30),(-24,-70-b)],C('#17131f'),1)
    rim=[(15,-120-b),(24,-70-b),(30-sw*2,-20),(33-sw*5,-6)]; taper(c,rim,C('#ffd79c',.85),1,1,mid=2.6)
    taper(c,[(8,-112-b),(-4,-84-b),(-20,-62-b)],C('#8a5634'),2.6,2.6); fill(c,[(-30,-70-b),(-14,-72-b),(-12,-52-b),(-30,-50-b)],C('#7a4a30'),.5)
    for k in (-1,1): taper(c,[(k*14,-114-b),(k*21+sw*k*4,-88-b),(k*18+sw*k*9,-64-b)],C('#1f1a2a'),11,9); c.arc(k*18+sw*k*9,-61-b,4,0,TAU); c.set_source_rgba(*C('#d59a6d')); c.fill()
    fill(c,[(0,-166-b),(15,-160-b),(20,-144-b),(16,-128-b),(24,-114-b),(0,-106-b),(-24,-114-b),(-17,-128-b),(-19,-146-b),(-13,-161-b)],C('#6e2a58'),1); fill(c,[(5,-157-b),(14,-150-b),(14,-138-b),(6,-131-b),(-1,-140-b),(-1,-151-b)],C('#d59a6d'),1); taper(c,[(13,-160-b),(20,-146-b),(16,-130-b),(24,-115-b)],C('#ffc4a0',.9),.8,.8,mid=2.4); c.restore()
# back view of Bigfoot, walking away; cached fur pieces drawn at size ~ 480 high
def bf_back_parts(col):
    pr=[]; keep=B.LAMP; F=B.FUR[:]
    def mk(P,seed,n):
        s,c=surf(420,620); cx=np.mean([p[0] for p in P]); cy=np.mean([p[1] for p in P]); fill(c,P,mix(F[1],F[0],.4),1); fur(c,P,lambda x,y:math.pi/2-(x-210)*.003,lambda x,y:.18+.5*max(0,(210-x)/130)+.10*(1-(y/560)),[mix(k,col,.38) for k in F],n,(16,34),(1.8,4),seed,edge=.5); return s
    pr.append(mk([(210,36),(258,48),(276,96),(270,130),(322,176),(344,250),(332,350),(300,420),(210,440),(120,420),(88,350),(76,250),(98,176),(150,130),(144,96),(162,48)],1,5200))
    pr.append(mk([(150,390),(200,392),(204,480),(196,566),(140,566),(134,480)],2,1200)); pr.append(mk([(220,392),(270,390),(286,480),(280,566),(224,566),(216,480)],3,1200))
    pr.append(mk([(92,190),(126,196),(118,300),(108,400),(78,404),(66,300)],4,900)); pr.append(mk([(294,196),(328,190),(354,300),(342,404),(312,400),(302,300)],5,900)); return pr
def bf_back(c,pr,x,y,s,ph):
    """x,y=feet; ph walk phase"""
    c.save(); c.translate(x,y); c.scale(s,s); c.translate(-210,-572); sw=math.sin(ph); b=abs(math.cos(ph))*6
    def P(im,dx,dy,rot=0,px=210,py=400,sy=1): c.save(); c.translate(px+dx,py+dy); c.rotate(rot); c.scale(1,sy); c.translate(-px,-py); c.set_source_surface(im,0,0); c.paint(); c.restore()
    c.save(); c.translate(210,572); c.scale(1,.14); rad(c,0,0,170,[(0,C('#04050a',.6)),(1,C('#04050a',0))]); c.restore()
    P(pr[1],0,-max(0,sw)*20,0,170,400,1-max(0,sw)*.10); P(pr[2],0,-max(0,-sw)*20,0,248,400,1-max(0,-sw)*.10)
    P(pr[3],0,-b,sw*.10,110,200); P(pr[4],0,-b,sw*.10,310,200); P(pr[0],sw*3,-b,sw*.018); c.restore()
# ---------- case-file illustrations: ink and gouache on paper ----------
PAPER=[C('#9c8256'),C('#cdb587'),C('#e9d6ab'),C('#fbeecb')]
INK=C('#241a20')
def paper(c,seed=1,tint=None,tab=None,W=1920,H=1080):
    gouache(c,[(-40,-40),(W+40,-40),(W+40,H+40),(-40,H+40)],[mix(k,tint,.55) for k in PAPER] if tint else PAPER,seed,1500,320,60,.35,lambda x,y:.86-math.hypot(x-W/2,(y-H/2)*1.5)/1500,.10,.01)
    r=np.random.default_rng(seed)
    for _ in range(1500): x,y=r.uniform(0,W),r.uniform(0,H); a=r.uniform(0,TAU); l=r.uniform(3,16); c.set_source_rgba(*INK[:3],r.uniform(.02,.09)); c.set_line_width(.9); c.move_to(x,y); c.line_to(x+math.cos(a)*l,y+math.sin(a)*l); c.stroke()
def text(c,s,x,y,sz,col=INK,font='Special Elite',b=0,sp=0,al=1,center=False):
    c.select_font_face(font,0,b); c.set_font_size(sz); c.set_source_rgba(*col[:3],al)
    if center: x-=c.text_extents(s).x_advance/2+sp*len(s)/2
    for ch in s: c.move_to(x,y); c.show_text(ch); x+=c.text_extents(ch).x_advance+sp
    return x
def stamp(c,s,x,y,sz,rot=-.08,a=1,sc=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc); c.select_font_face('Anton',0,0); c.set_font_size(sz); w=c.text_extents(s).x_advance; c.set_source_rgba(*C('#b52a22',.86*a)); c.set_line_width(sz*.085); c.rectangle(-w/2-sz*.28,-sz*.72,w+sz*.56,sz*1.2); c.stroke(); c.move_to(-w/2,sz*.28); c.show_text(s); c.restore()
def footprint(c,x,y,rot,s=1,a=.8,col=INK,flip=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip,s); c.set_source_rgba(*col[:3],a); smooth(c,[(-15,-34),(4,-42),(20,-34),(22,-10),(15,14),(17,38),(4,54),(-13,46),(-17,20),(-13,-6)],True); c.fill()
    for i,(X,Y,r) in enumerate([(-13,-52,8.5),(1,-59,7),(13,-56,6),(23,-48,5.2),(30,-38,4.4)]): c.arc(X,Y,r,0,TAU); c.fill()
    c.restore()
def tree_ink(c,x,y,h,a=.8,col=INK,r=None):
    r=r or np.random.default_rng(int(x)); taper(c,[(x,y),(x+2,y-h)],(*col[:3],a),h*.035,1)
    for i in range(16):
        f=i/16; Y=y-h*.12-h*.86*f; l=h*.24*(1-f)+4
        for s in (-1,1): taper(c,[(x,Y),(x+s*l*.6,Y+l*.16),(x+s*l*r.uniform(.85,1.1),Y+l*.42)],(*col[:3],a),h*.03*(1-f)+1.5,.5)
def man_ink(c,x,y,s,ph=0,col=INK,hat=True,look=0):
    c.save(); c.translate(x,y); c.scale(s,s); k=(*col[:3],.93); sw=math.sin(ph)*9
    for q in (-1,1): taper(c,[(q*5,-46),(q*8+q*sw*.5,-22),(q*8+q*sw,0)],k,13,9); taper(c,[(q*8+q*sw-3,0),(q*8+q*sw+11,1)],k,8,4)
    fill(c,[(-16,-92),(15,-92),(19,-62),(16,-40),(-16,-40),(-19,-62)],k); taper(c,[(-14,-88),(-24,-66),(-17+sw*.6,-48)],k,9,7); taper(c,[(13,-88),(24,-66),(18-sw*.6,-48)],k,9,7); c.arc(1+look,-104,11.5,0,TAU); c.set_source_rgba(*k); c.fill()
    if hat: fill(c,[(-20+look,-110),(-10+look,-114),(-8+look,-126),(10+look,-126),(12+look,-114),(22+look,-110)],k,.4)
    c.restore()
