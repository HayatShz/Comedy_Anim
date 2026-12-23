"""STARTER FILM (about 25 s). Copy this file into your project, then change lines, shots and drawings.
    python3 SKILL/scripts/render.py film.py stills look.jpg
    python3 SKILL/scripts/render.py film.py video test.mp4"""
import os
from engine import *
import noura as N, bigfoot as B, keeper as K, room as R, world as W, inserts as I, air as A
LINES=[('n1','N','[flat] They say you keep the light on for the ships.'),('k1','K','[gently] I do. Every night.'),('n2','N','[beat] And do they ever say thank you?'),('k2','K','No... They just go past.')]
# ---- resting poses. look: x -1 left..1 right, y -1 up..1 down; lid 0 open..1 shut; brow = inner ends up (worry); down = mouth corners
NOURA=dict(look=(.62,-.12),lid=.36,brow=.38,down=.55,nod=0,turn=.25,tilt=.025,low=.12,browu=0,browf=0,swallow=0,smile=0,browr=0)
KEEPER=dict(look=(-.62,.05),lid=.30,brow=.40,down=.25,nod=0,turn=-.25,tilt=0,low=.15,browu=0,browf=0,swallow=0,smile=0,browr=0)
CAST=dict(N=dict(rest=NOURA,tau=.14,seed=4,talk=dict(nod=.45,browu=.10),still=('still',)), K=dict(rest=KEEPER,tau=.17,seed=9,slow=1.15,talk=dict(nod=.6,browu=.18),still=('still',)))
CAMS=dict(W=dict(c=(960,540),z=1.0,push=.0045), NC=dict(c=(662,520),z=2.35,push=.008,dof=7), KC=dict(c=(1240,500),z=2.2,push=.008,dof=7), KX=dict(c=(1282,490),z=3.2,push=.014,dof=12))
SHOTS=[
 T('THE KEEPER'),
 H(2.6,'W',K=dict(look=(.2,.7),lid=.5)),                                   # start wide: small people, big room
 L('n1',[('NC',.6),('KC',1)],K=dict(browu=.3)),                             # cut to the listener before the line ends
 L('k1','KC',K=dict(look=(-.6,.1),smile=.2)), H(1.2,'NC',N=dict(browr=.4)),
 L('n2','NC',N=dict(brow=.6,tilt=.05)),
 H(3.0,'KX',key='still',K=dict(look=(-.1,.75),lid=.45,brow=.9)),            # the pause is the point: hold the listener, no blink
 L('k2','KX',K=dict(look=(-.55,.15),brow=.8)),
 H(2.6,'sea'), H(2.2,'W',N=dict(look=(.45,.6),lid=.5),K=dict(look=(-.3,.6),lid=.5)),
]
# ---- drawing: back to front, far layers with depth < 1 ---------------------------------------
def noura_body(c): part(c,lambda q:R.chair(q,560,1.15,1),r=7,bump=.6); N.lit_body(c)
def rain(c,t):
    x,y,w,h=R.WIN; r=np.random.default_rng(1); c.save(); c.rectangle(x,y,w,h); c.clip()
    for i in range(130):
        X,Y0,l,v=r.uniform(x,x+w+60),r.uniform(0,h),r.uniform(24,74),r.uniform(650,1000); Y=y+(Y0+t*v)%(h+90)-80; c.set_source(lin(0,Y,0,Y+l,[(0,C('#d8efea',0)),(1,C('#d8efea',r.uniform(.12,.42)))])); c.set_line_width(r.uniform(.8,2)); c.move_to(X,Y); c.line_to(X-l*.1,Y+l); c.stroke()
    c.restore()
def head_move(c,p,px,py,k=1):
    """rotate and slide the head about the neck: tilt, turn, nod, breath and drift, never a rigid stamp"""
    c.translate(px,py); c.rotate(p.get('tilt',0)+p.get('turn',0)*.012); c.translate(-px+p.get('turn',0)*1.5+p['dx'],-py-p['breath']*1.7+p.get('nod',0)*2*k+p['dy'])
def wall_shadows(c):
    """the lamp throws people onto the logs: shadow slides away from the lamp, larger and softer than the person"""
    silhouette(c,lambda q:(N.torso(q),N.hijab(q)),-74,34,1.07,1.05,(600,600),k=.64); silhouette(c,lambda q:(K.coat(q),K.head(q)),70,34,1.07,1.05,(1300,600),k=.64)
def floor_shadows(c):
    contact(c,610,1016,250,.72,.11); contact(c,1310,1016,220,.72,.11); silhouette(c,N.torso,-60,0,1.15,-.10,(600,1010),k=.42); silhouette(c,K.coat,60,0,1.15,-.10,(1310,1010),k=.42)
def hut(f,c,t,tk):
    """back to front: wall, rain, frame + floor, shadows, light, people, table, dust"""
    sh=tk['shot']; q_=f.cams[sh]; dof=q_.get('dof',0); z=q_['z']
    f.cam(c,sh,t,tk,.45); f.layer(c,'wall',sh,R.lit_wall,dof); rain(c,t); f.layer(c,'front',sh,R.lit_front,dof); f.layer(c,'wshadow',sh,wall_shadows,15*z)
    f.cam(c,sh,t,tk,.7); f.layer(c,'beam',sh,lambda q:A.beam(q,R.LX,130,90,520,900,a=.17),6,op=cairo.OPERATOR_ADD); f.layer(c,'lamp',sh,lambda q:part(q,R.lampshade,r=26,bump=0,amt=.4),dof*.6); f.cam(c,sh,t,tk)
    if sh=='W': f.layer(c,'fshadow',sh,floor_shadows,7)
    if sh in ('W','NC'):
        p=f.pose('N',t); f.layer(c,'nb',sh,noura_body); c.save(); c.translate(0,-p['breath']*1.8); f.layer(c,'na',sh,N.lit_arms); c.restore()
        c.save(); head_move(c,p,604,600); f.sway(c,'nh',sh,N.lit_head,t,amp=.35,lag=p['lag']*.35,anchor=(604,455),hold=85,reach=230); N.live(c,p); c.restore()
    if sh=='W': f.layer(c,'crate',sh,R.lit_table); A.steam(c,884,786,t)
    if sh in ('W','KC','KX'):
        p=f.pose('K',t); f.layer(c,'kc',sh,lambda q:part(q,lambda w:R.chair(w,1310,1.2,-1,900,1020),r=7,bump=.6)); c.save(); c.translate(0,-p['breath']*1.8); f.layer(c,'kb',sh,K.body); c.restore()
        c.save(); head_move(c,p,1300,600); f.sway(c,'kh',sh,K.head,t,amp=.9,lag=p['lag']*.6,anchor=(1296,430),hold=100,reach=230); K.live(c,p); c.restore()
    f.cam(c,sh,t,tk,1.15); A.motes(c,t,R.LX,140,80,480,760,30); c.identity_matrix(); tab(f,c,t)
def tab(f,c,t):
    """manila folder tab that drops in with each scene title"""
    for t0,s in f.titles:
        u=t-t0
        if s and .0<u<3.4:
            a=out(u*2.4)*(1-ease((u-2.8)/.5)); c.save(); c.translate(0,-(1-a)*150); c.set_source(lin(0,0,0,110,[(0,C('#b98843')),(1,C('#e9c485'))])); c.move_to(80,-40); c.line_to(80,92); c.curve_to(80,104,86,106,96,106); c.line_to(450,106); c.curve_to(470,106,478,98,484,84); c.line_to(524,-40); c.close_path(); c.fill(); W.text(c,s,110,76,42,sp=2); c.restore()
def sea(f,c,t,tk):
    """paper-and-ink cutaway: a ship going past the light"""
    u=t-tk['a']; f.still(c,'paper',lambda q:W.paper(q,12,C('#b9cfd0'))); I.head(c,'SHIPS THANKED','0',u)
    line(c,[(-40,760),(500,748),(1100,764),(1960,752)],W.INK,5); x=1500-u*150; fill(c,[(x-170,700),(x+170,700),(x+130,756),(x-140,756)],W.INK,.3); fill(c,[(x-60,650),(x+60,650),(x+60,702),(x-60,702)],C('#b5382f'),.2)
    fill(c,[(300,752),(330,430),(390,430),(420,752)],C('#f4ead2'),.2); taper(c,[(300,752),(330,430),(390,430),(420,752)],W.INK,5,5); a=.35+.3*math.sin(u*2.4)
    c.set_source(lin(360,0,1700,0,[(0,C('#f2b84a',a)),(1,C('#f2b84a',0))])); c.move_to(372,404); c.line_to(1700,250); c.line_to(1700,520); c.close_path(); c.fill(); rad(c,360,404,34,[(0,C('#fff3c0')),(1,C('#f2b84a'))]); fill(c,[(322,380),(360,340),(398,380)],W.INK,.2)
DRAW=dict(W=hut,NC=hut,KC=hut,KX=hut,sea=sea)
film=Film(LINES,SHOTS,CAST,CAMS,DRAW,timing=os.path.join(os.path.dirname(os.path.abspath(__file__)),'vo/timing.json'),lamp=(R.LX,R.LY+10),looks=dict(default='hut_night',sea='paper'))
