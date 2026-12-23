"""Noura, seated, facing right. Head centre (604,455). Static parts are painted once; live() is redrawn every frame."""
from art import *
import features as F
from light import part, occlude
SKN=[C('#4a2720'),C('#8a5038'),C('#c07d55'),C('#e0a377'),C('#f6c79a')]
HJ=[C('#24101f'),C('#45193a'),C('#6e2a58'),C('#99437a'),C('#c96f9d')]
AB=[C('#0c0a12'),C('#15121d'),C('#211c2b'),C('#342c3d'),C('#57474f')]
GD=C('#d9a441')
LP=(940,190)
def lit(cx,cy,rx,ry,base=.42,g=.62):
    def f(x,y):
        nx,ny=(x-cx)/rx,(y-cy)/ry; q=nx*nx+ny*ny; nz=math.sqrt(max(0,1-q)); lx,ly=LP[0]-x,LP[1]-y; d=math.hypot(lx,ly)+1
        return base-.12+g*((lx/d*nx+ly/d*ny)*.8+nz*.32)
    return f
# seated, facing right; head centre (600,452), face about 104 wide
FACE=[(560,398),(590,384),(626,388),(651,412),(660,446),(657,484),(644,516),(622,538),(604,541),(582,530),(562,502),(551,462),(551,425)]
HIJ=[(603,350),(560,354),(522,384),(503,432),(502,488),(514,540),(500,582),(470,618),(500,650),(566,668),(640,664),(700,640),(716,612),(690,588),(676,556),(684,512),(690,456),(682,404),(650,364)]
OPEN=[(566,398),(594,383),(628,386),(653,409),(663,446),(660,486),(646,520),(622,544),(603,547),(580,535),(560,505),(549,462),(551,424)]
BODY=[(500,612),(440,640),(404,700),(388,790),(382,860),(430,900),(560,905),(700,890),(742,850),(738,770),(736,690),(712,640),(660,618)]
SKIRT=[(384,820),(420,790),(560,800),(700,800),(800,806),(850,836),(858,890),(846,960),(842,1010),(700,1022),(640,1016),(620,960),(560,940),(420,930),(380,890)]
def cloth(c,P,cols,seed,L,n=700,ang=1.3,ln=90,w=14,al=.13): gouache(c,P,cols,seed,n,ln,w,ang,L,al)
def folds(c,F,dk,lt,w=5):
    for P,s in F:
        taper(c,[(x+2.5*s,y+1) for x,y in P],(*lt[:3],.34*s),.5,.5,mid=w*1.1*s); taper(c,P,(*dk[:3],.72),.6,.6,mid=w*s)
def rim(c,P,col,w=2.4,a=.8): taper(c,P,(*col[:3],a),.4,.4,mid=w)
def skirt(c):
    # boots
    for x,y,s in ((700,1002,1),(808,1000,1)):
        P=[(x-46,y-64),(x+14,y-64),(x+18,y-26),(x+62,y-14),(x+70,y+12),(x-46,y+14)]; fill(c,P,C('#4a2f22'),.7); rim(c,[(x+16,y-60),(x+20,y-26),(x+60,y-13)],C('#e0a060'),4,.7); line(c,[(x-46,y+12),(x+70,y+11)],C('#1c110e'),6)
        for i in range(3): line(c,[(x-8,y-52+i*13),(x+16,y-50+i*13)],C('#c99b62',.8),2)
    cloth(c,SKIRT,AB,41,lit(620,860,300,190,.40,.6),900,.25,110,16,.16)
    folds(c,[([(560,830),(640,880),(700,960),(706,1010)],1.2),([(660,816),(740,850),(782,930),(786,1006)],1.1),([(480,850),(560,880),(640,900)],.9),([(780,822),(826,860),(832,930),(826,1000)],.9),([(610,900),(640,950),(646,1008)],.8)],AB[0],C('#6b5866'),7)
    rim(c,[(700,800),(800,806),(850,836),(858,890),(848,960)],C('#f0b46c'),4,.75)
def torso(c):
    cloth(c,BODY,AB,42,lit(580,760,210,190,.40,.62),900,1.35,110,16,.16)
    folds(c,[([(500,660),(486,740),(492,830)],1),([(620,676),(626,760),(606,850)],.9),([(690,680),(700,750),(690,820)],.8),([(440,700),(424,780),(420,860)],.8)],AB[0],C('#6b5866'),6)
    rim(c,[(702,642),(734,690),(738,770)],C('#f0b46c'),4,.8)
def bag(c):
    taper(c,[(690,640),(610,720),(520,800),(452,850)],C('#4d2c1c'),11,11); taper(c,[(692,637),(612,716),(522,796),(454,846)],C('#a8693f',.8),1.5,1.5,mid=3)
    P=[(384,830),(476,826),(486,900),(478,936),(388,940),(378,900)]; gouache(c,P,[C('#2c1711'),C('#53301f'),C('#855236'),C('#b9794c')],5,160,40,10,.3,lit(430,880,80,80,.45,.5),.2)
    fill(c,[(380,826),(480,822),(484,868),(432,892),(382,872)],C('#6b3f29'),.8); line(c,[(382,872),(432,892),(484,868)],C('#2c1711'),2.5); rad(c,432,880,6,[(0,C('#ffe0a0')),(1,GD)])
    c.set_dash([5,4]); line(c,[(386,866),(432,884),(479,862)],C('#e8bd84',.6),1.3); c.set_dash([])
def hijab(c):
    L=lit(596,500,120,170,.46,.66); cloth(c,HIJ,HJ,43,L,1300,1.2,70,11,.15)
    folds(c,[([(548,366),(522,420),(524,486),(544,540)],1),([(530,400),(512,460),(520,530),(552,580)],.8),([(560,540),(600,574),(650,576),(684,556)],1.15),([(536,566),(590,606),(652,604),(698,582)],1.1),([(512,592),(570,634),(650,634),(708,610)],1),([(560,360),(600,352),(650,370),(676,412)],.7),([(676,420),(684,470),(676,530),(668,556)],.7)],HJ[0],HJ[4],6)
    # weave
    r=np.random.default_rng(3); c.save(); smooth(c,HIJ,True,1); c.clip(); c.set_line_width(.7)
    for i in range(900):
        x,y=r.uniform(495,720),r.uniform(345,670); c.set_source_rgba(1,.8,.95,.07); c.move_to(x,y); c.line_to(x+4,y+9); c.stroke()
    c.restore()
    rim(c,[(640,358),(680,402),(692,456),(686,512),(678,556),(692,590),(716,612)],C('#ffc188'),3.4,.85)
    rad(c,536,520,5.5,[(0,C('#fff0c0')),(.5,GD),(1,C('#7a5218'))])
def face(c):
    # inner shadow then skin
    fill(c,[(x+(x-605)*.045,y+(y-462)*.04) for x,y in OPEN],HJ[0],1)
    gouache(c,FACE,SKN,44,520,34,8,1.2,lit(600,460,78,100,.52,.62),.15)
    c.save(); smooth(c,FACE,True,1); c.clip()
    rad(c,556,480,46,[(0,(*SKN[0][:3],.42)),(1,(*SKN[0][:3],0))],1.8); rad(c,600,386,60,[(0,(*SKN[0][:3],.5)),(1,(*SKN[0][:3],0))],.4)
    rad(c,646,476,30,[(0,C('#e8805f',.34)),(1,C('#e8805f',0))]); rad(c,575,484,30,[(0,C('#c4573f',.28)),(1,C('#c4573f',0))]); rad(c,640,430,40,[(0,(*SKN[4][:3],.4)),(1,(*SKN[4][:3],0))]); rad(c,606,534,36,[(0,(*SKN[1][:3],.4)),(1,(*SKN[1][:3],0))],.5)
    c.restore(); rim(c,[(654,412),(662,446),(659,486),(646,518)],C('#ffd9a8'),2.6,.75)
def live(c,p,pal=SKN,hair='#1d1011',mole=True,lips=('#9c4f45','#6e2f2d'),eye=('#4e2a14','#a8662c')):
    """moving part of a human face, drawn around (604,455). Reuse for any human: pass a skin ramp, brow colour and lip colours."""
    lx,ly=p.get('look',(0,0)); T=p.get('turn',0)*5; ny=p.get('nod',0)*4
    for k,(ex,ey,s) in enumerate([(585,447,.94),(634,446,.88)]):
        c.save(); c.translate(ex+T,ey+ny); c.scale(s,s)
        rad(c,0,1,23,[(0,(*pal[0][:3],.34)),(.6,(*pal[0][:3],.18)),(1,(*pal[0][:3],0))],.8)
        lid=1-(1-p.get('lid',.34))*(1-p.get('blink',0)); low=p.get('low',.1); E=[(-16,2),(-9,-7),(1,-9.5),(11,-6.5),(17,1),(9,7),(-1,8.5),(-10,6.5)]
        c.save(); smooth(c,E,True,.95); c.clip(); F.eyeball(c,17,10,1); ix,iy=lx*6+.5,ly*4; F.iris(c,ix,iy,8.0,(C('#1a0c08'),C(eye[0]),C(eye[1])),1)
        yl=-10+lid*19; F.lid_shadow(c,22,yl,8.5); c.move_to(-22,-20); c.line_to(22,-20); c.line_to(22,yl+2); c.curve_to(9,yl-3+lid*2,-8,yl-3+lid*2,-22,yl+2.5); c.close_path(); c.set_source(lin(0,-12,0,yl+2,[(0,pal[1]),(.8,mix(pal[2],pal[1],.3)),(1,pal[0])])); c.fill()
        yb=9.5-low*8; F.wetline(c,16,yb,.32); c.move_to(-22,20); c.line_to(22,20); c.line_to(22,yb-1); c.curve_to(8,yb+1.5,-8,yb+1.5,-22,yb-1); c.close_path(); c.set_source_rgba(*mix(pal[2],pal[1],.35)); c.fill(); c.restore()
        taper(c,[(-18,3+lid*2),(-8,yl-2+lid*2),(2,yl-2.6+lid*2),(11,yl-1+lid*1.4),(19,1+lid*2.4)],C('#1a0c0b'),1,1.4,mid=3.6)
        o=1 if k else -1; taper(c,[(17*o,1+lid*2),(21*o,-1.5+lid*2)],C('#1a0c0b'),1.8,.3)
        line(c,[(-13,-13.5),(0,-15.5),(13,-12.5)],(*pal[0][:3],.45),1.3); line(c,[(-13,12),(0,15),(12,12)],(*pal[0][:3],.34),1.5)
        c.restore()
        inn=1 if k==0 else -1; b=p.get('brow',.35); u=p.get('browu',0)+(p.get('browr',0) if k else p.get('browl',0)); f=p.get('browf',0)
        by=ey+ny-22-u*6; xi=ex+T+inn*15; xo=ex+T-inn*20
        q=[(xi,by-b*6+f*5+2),(ex+T+inn*3,by-4-b*1),(ex+T-inn*10,by-3.5),(xo,by+5)]; taper(c,q,C(hair),6.2,1.2,mid=7.6)
        for j in range(12):
            t=j/12; i=min(int(t*3),2); g=t*3-i; X=q[i][0]*(1-g)+q[i+1][0]*g; Y=q[i][1]*(1-g)+q[i+1][1]*g; taper(c,[(X,Y+2),(X-inn*4,Y-3.4)],mix(C(hair,.8),(1,1,1,.8),.12),1.3,.2)
    # nose, bridge lit from the right
    c.save(); c.translate(T*1.3,ny); F.nose_shadow(c,[(601,444),(602,462),(596,478),(597,490)],pal[0],.40,8); F.cheek(c,611,505,7,pal[0],.30); taper(c,[(604,440),(607,462),(603,478),(600,486)],(*pal[0][:3],.42),.6,1,mid=3.2); rad(c,617,482,14,[(0,(*pal[4][:3],.6)),(1,(*pal[4][:3],0))])
    taper(c,[(598,486),(602,492),(611,493),(618,496),(626,491),(628,485)],(*pal[0][:3],.78),.8,.8,mid=2.8); c.set_source_rgba(*pal[0][:3],.75); c.save(); c.translate(606,491.5); c.scale(1,.5); c.arc(0,0,3.4,0,TAU); c.restore(); c.fill(); c.save(); c.translate(621,491); c.scale(1,.5); c.arc(0,0,3,0,TAU); c.restore(); c.fill(); rad(c,618,470,7,[(0,C('#ffe3bd',.6)),(1,C('#ffe3bd',0))],1.8); c.restore()
    line(c,[(590+T,492+ny),(584+T,503+ny)],(*pal[0][:3],.24),2); line(c,[(638+T,491+ny),(643+T,502+ny)],(*pal[0][:3],.2),2)
    if mole: c.set_source_rgba(*C('#3b1c17',.85)); c.arc(644+T*.8,500+ny,1.9,0,TAU); c.fill()
    # mouth
    mo,mw,mr=p.get('mo',0),p.get('mw',0),p.get('mr',0); sm=p.get('smile',0); dn=p.get('down',.5); c.save(); c.translate(613+T*1.15,512+ny+p.get('swallow',0)*1.5); LPc=C(lips[0]); LD=C(lips[1])
    W=17.5+mw*3-mr*7; h=.6+mo*12; cy=dn*2.6-sm*3
    up=[(-W,cy),(-W*.5,-2.6-h*.2),(-2.4,-4.2-h*.24),(0,-3.2-h*.22),(2.4,-4.2-h*.24),(W*.5,-2.6-h*.2),(W,cy)]
    if mo>.05:
        M=[(-W+1,cy),(-W*.5,-h*.2),(0,-h*.24),(W*.5,-h*.2),(W-1,cy),(W*.55,h*.62),(0,h*.8),(-W*.55,h*.62)]; c.save(); smooth(c,M,True,.95); c.clip(); c.set_source_rgba(*C('#2a0d10')); c.paint(); rad(c,0,h*.95,W*.7,[(0,C('#b9585a')),(1,C('#7a3034'))],.5)
        if mo>.15: fill(c,[(-W*.7,-h*.4),(W*.7,-h*.4),(W*.6,0),(0,h*.07),(-W*.6,0)],C('#f4eadb'),.5)
        c.restore()
    fill(c,up+[(W*.5,-h*.2+.3),(0,-h*.2+.6),(-W*.5,-h*.2+.3)],LD,.8)
    fill(c,[(-W*.86,cy+h*.2),(-W*.45,h*.62+.4),(0,h*.78+.2),(W*.45,h*.62+.4),(W*.86,cy+h*.2),(W*.45,h*.66+4.4),(0,h*.8+5.8),(-W*.45,h*.66+4.4)],LPc,.8); rad(c,W*.18,h*.8+3,7,[(0,C('#ffd0b8',.72)),(1,C('#ffd0b8',0))],.34); rad(c,0,h*.8+10.5,13,[(0,(*pal[0][:3],.34)),(1,(*pal[0][:3],0))],.34); [line(c,[(q*2.6,-9.5-h*.2),(q*3.2,-5.2-h*.24)],(*pal[0][:3],.22),1.5) for q in (-1,1)]; line(c,[(3.4,-9.2-h*.2),(4.2,-5.4-h*.24)],(*pal[4][:3],.45),1.1)
    taper(c,[(-W-1.5,cy+.6),(-W*.4,-h*.1+.4 if mo<.05 else cy),(W*.4,-h*.1+.4 if mo<.05 else cy),(W+1.5,cy+.6)] if mo<.05 else [(-W-1.5,cy+.6),(-W+1,cy)],C('#3d1518'),1.2,1.2,mid=2)
    line(c,[(-W-2,cy),(-W-4,cy+3)],(*pal[0][:3],.35),1.4); line(c,[(W+2,cy),(W+4,cy+3)],(*pal[0][:3],.35),1.4); line(c,[(-8,h*.8+10),(0,h*.8+11.5),(8,h*.8+10)],(*pal[0][:3],.25),2)
    c.restore()
def arm(c,sh,el,wr,w=(74,62,52),seed=1,cuff=True,rl=True):
    """sleeve as a tapered tube through shoulder, elbow, wrist"""
    P=np.array([sh,el,wr],float); d1=P[1]-P[0]; d2=P[2]-P[1]; n=lambda d:np.array([-d[1],d[0]])/np.linalg.norm(d); a,b=n(d1),n(d2); m=(a+b)/np.linalg.norm(a+b)
    Q=[P[0]+a*w[0]/2,P[1]+m*w[1]*.62,P[2]+b*w[2]/2,P[2]-b*w[2]/2,P[1]-m*w[1]*.5,P[0]-a*w[0]/2]; cx,cy=P.mean(0); cloth(c,Q,AB,seed,lit(cx,cy,130,130,.46,.62),260,math.atan2(d2[1],d2[0]),70,12,.17)
    folds(c,[([P[1]-m*20,P[1]+d2*.2,P[1]+d2*.45+b*6],1),([P[1]-m*6-d1*.12,P[1]+m*12],.9),([P[0]+d1*.3-a*8,P[0]+d1*.65+a*2],.8)],AB[0],C('#6b5866'),5)
    up=max(((Q[0],Q[1],Q[2]),(Q[5],Q[4],Q[3])),key=lambda q:-q[1][1]); rl and rim(c,up,C('#f0b46c'),3.4,.7)
    if cuff:
        u=d2/np.linalg.norm(d2); e=P[2]; K=[e+b*w[2]/2+u*1,e-b*w[2]/2+u*1,e-b*w[2]*.47-u*17,e+b*w[2]*.47-u*17]
        c.move_to(*K[0]); [c.line_to(*k) for k in K[1:]]; c.close_path(); c.set_source_rgba(*C('#8f6420')); c.fill_preserve(); c.save(); c.clip()
        for i in range(-6,7):
            q=e+b*i*7-u*8; c.set_source_rgba(*GD); c.move_to(*(q-u*6)); c.line_to(*(q+b*3.4)); c.line_to(*(q+u*6)); c.line_to(*(q-b*3.4)); c.close_path(); c.fill()
        c.restore(); 
        for o in (0,-17): line(c,[e+b*w[2]/2+u*o,e-b*w[2]/2+u*o],C('#f3cd7c'),2.2)
def hand(c,x,y,rot=0,s=1,pose='rest',flip=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*flip); g=lin(0,-20,0,20,[(0,SKN[4]),(.5,SKN[2]),(1,SKN[1])])
    F={'rest':[(44,-12,42,-9),(50,-3,46,-2),(48,6,44,5),(40,14,37,11)],'point':[(64,-13,38,-9),(30,-2,26,0),(28,6,24,6),(24,13,22,11)],'open':[(56,-26,42,-14),(62,-8,46,-4),(58,8,44,6),(46,22,38,14)],'pen':[(46,-6,32,-13),(44,2,32,-4),(34,9,26,4),(28,15,22,11)]}[pose]
    for i,(tx,ty,mx,my) in list(enumerate(F))[::-1]:
        P0=(14,-9+i*6); taper(c,[P0,(mx*.6,my*1.05),(tx*.82,(my+ty)/2),(tx,ty)],mix(SKN[3],SKN[1],i*.16),12.5,9.4,mid=12); c.arc(tx,ty,4.7,0,TAU); c.set_source_rgba(*mix(SKN[3],SKN[1],i*.16)); c.fill(); line(c,[P0,(mx*.6,my*1.05+6),(tx*.9,ty+5)],(*SKN[0][:3],.4),1.3)
        c.save(); c.translate(tx+.6,ty-1); c.rotate(.1); c.scale(1.2,.8); c.arc(0,0,2.8,0,TAU); c.set_source_rgba(*C('#f9d9c0',.85)); c.fill(); c.restore()
    fill(c,[(-10,-15),(14,-17),(26,-10),(27,8),(16,18),(-10,14)],SKN[2],.9); c.save(); smooth(c,[(-10,-15),(14,-17),(26,-10),(27,8),(16,18),(-10,14)],True,.9); c.clip(); rad(c,10,-14,26,[(0,(*SKN[4][:3],.85)),(1,(*SKN[4][:3],0))]); rad(c,10,20,18,[(0,(*SKN[0][:3],.45)),(1,(*SKN[0][:3],0))]); c.restore()
    th=[(2,12),(16,20),(30,18)] if pose!='pen' else [(4,8),(18,12),(38,3)]; taper(c,th,SKN[2],13,9,mid=12); c.arc(*th[-1],4.5,0,TAU); c.set_source_rgba(*SKN[2]); c.fill(); line(c,[(2,18),(16,26),(31,23)] if pose!='pen' else [(4,14),(18,18),(38,8)],(*SKN[0][:3],.4),1.3)
    c.restore()
def notes(c,x,y,rot=0,s=1,title=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.set_source_rgba(0,0,0,.35); c.rectangle(-54,-64,120,150); c.fill()
    c.set_source(lin(-60,-70,60,80,[(0,C('#d8ad6c')),(1,C('#a87a42'))])); c.rectangle(-62,-72,122,152); c.fill()
    c.set_source(lin(-60,-60,60,70,[(0,C('#fff6e2')),(1,C('#d9c8aa'))])); c.rectangle(-54,-62,108,136); c.fill()
    for i in range(10): c.set_source_rgba(*C('#51443f',.5)); c.rectangle(-44,-40+i*11,(82,70,86,60,78,84,50,80,66,40)[i],2.6); c.fill()
    c.set_source_rgba(*C('#b5382f',.8)); c.set_line_width(2.4); c.rectangle(6,-58,42,14); c.stroke(); c.restore()

# ---- lit versions: use these in films. Each is one still layer; live(c,p) goes on top of lit_head.
FACE_BUMPS=[(643,478,20,15,5),(574,484,19,15,4.5),(585,447,17,11,-4.5),(634,446,16,10,-4.5),(604,410,34,14,3.5),(606,530,15,9,4),(613,470,8,26,5)]   # cheeks, sockets, forehead, chin, bridge
def lit_body(c):
    part(c,skirt,r=70,bump=.45); part(c,torso,r=95,bump=.45,cast=(16,12,.55)); occlude(c,[(470,850),(560,880),(700,868)],18,.45); part(c,bag,r=22,bump=.6,cast=(12,8,.6))
def lit_arms(c):
    part(c,lambda q:notes(q,700,770,.12,.95),r=5,bump=0,amt=.6,cast=(16,9,.65)); part(c,lambda q:arm(q,(470,680),(500,820),(640,808),seed=51,rl=False),r=38,bump=.45,cast=(14,10,.5),fade=(474,672,480,752)); part(c,lambda q:hand(q,654,808,0,1.05),r=11,bump=.2,skin=.7,cast=(9,5,.6))
    part(c,lambda q:arm(q,(712,672),(796,790),(760,830),(66,58,46),seed=52),r=36,bump=.45,cast=(16,12,.5),fade=(706,662,736,722)); part(c,lambda q:hand(q,752,834,2.6,1.0,'rest',-1),r=11,bump=.2,skin=.7,cast=(9,5,.6))
def lit_head(c): part(c,hijab,r=62,bump=.5,cast=(26,15,.62)); part(c,face,r=46,bump=.2,skin=1,inset=(9,8,.72),bumps=FACE_BUMPS)
