"""Bigfoot, seated, facing left, about (1300,560). body/legs/head are hair-by-hair fur: cache them. live() is the moving face."""
from art import *
import features as F
from light import part as litpart, occlude
FUR=[C('#1a1220'),C('#32202a'),C('#5a3224'),C('#8a4e2b'),C('#c47c3f'),C('#f6bd72')]
SK=[C('#2b1c24'),C('#4a3133'),C('#7a5347'),C('#a87a60'),C('#d8a882')]
LAMP=(940,190)
def ball(cx,cy,rx,ry,gain=.62,base=.40):
    def f(x,y):
        nx,ny=(x-cx)/rx,(y-cy)/ry; q=nx*nx+ny*ny; nz=math.sqrt(max(0,1-q)); lx,ly=LAMP[0]-x,LAMP[1]-y; d=math.hypot(lx,ly)+1
        L=(lx/d*nx+ly/d*ny)*.8+nz*.32; return base-.12+gain*L*min(1.25,620/(d+160))
    return f
def down(cx,s=.0016): return lambda x,y: math.pi/2-(x-cx)*s
# --- cached parts, set units, pose: sitting on a tiny chair at x~1330, facing left to Noura
BODY=[(1100,400),(1060,520),(1040,650),(1050,790),(1110,880),(1330,905),(1560,880),(1630,770),(1640,610),(1600,460),(1520,350),(1400,290),(1280,285),(1170,320)]
HEAD=[(1150,300),(1142,220),(1168,140),(1230,92),(1310,82),(1385,110),(1430,175),(1442,260),(1428,340),(1390,400),(1320,440),(1240,445),(1180,405),(1158,355)]
FACE=[(1163,262),(1172,205),(1210,172),(1262,184),(1318,170),(1362,205),(1372,270),(1356,335),(1310,382),(1250,392),(1200,372),(1170,325)]
ARM_F=[(1120,470),(1075,560),(1062,660),(1090,745),(1150,790),(1215,790),(1262,755),(1250,700),(1212,650),(1216,570),(1210,480)]
ARM_B=[(1500,460),(1590,560),(1600,670),(1560,760),(1470,800),(1380,795),(1335,760),(1360,712),(1430,690),(1462,620),(1440,520)]
LEG_F=[(1060,640),(1082,585),(1140,560),(1205,578),(1236,640),(1240,740),(1214,850),(1206,960),(1180,1000),(1090,1000),(1064,950),(1062,850),(1046,740)]
LEG_B=[(1384,640),(1412,582),(1475,560),(1545,580),(1580,640),(1588,750),(1562,860),(1552,960),(1526,1000),(1436,1000),(1410,950),(1404,850),(1384,740)]
def part(c,P,cx,cy,rx,ry,n,seed,ln=(20,46),w=(2,5),flow=None,base=.4,gain=.62):
    L=ball(cx,cy,rx,ry,gain,base); fill(c,P,mix(FUR[1],FUR[2],.4)); fur(c,P,flow or down(cx),L,FUR,n,ln,w,seed)
def legs(c):
    part(c,LEG_B,1480,700,130,230,4300,11,(18,42),(2,4.8),down(1480,.002),base=.36); part(c,LEG_F,1145,700,125,230,4300,12,(18,42),(2,4.8),down(1145,.002),base=.46)
def foot(c,x,y,s=1,flip=1,curl=0):
    c.save(); c.translate(x,y); c.scale(s*flip,s)
    P=[(-120,34),(-118,2),(-92,-18),(-40,-34),(20,-62),(74,-60),(92,-20),(94,34)]
    fill(c,P,SK[2],.9); c.save(); smooth(c,P,True,.9); c.clip(); rad(c,-30,-50,150,[(0,(*SK[4][:3],.55)),(1,(*SK[4][:3],0))]); rad(c,60,40,120,[(0,(*SK[0][:3],.6)),(1,(*SK[0][:3],0))])
    for i in range(5): line(c,[(-60+i*22,-30+i*-3),(-50+i*24,-8),(-64+i*24,10)],(*SK[1][:3],.28),2)
    c.restore()
    for i,(tx,r) in enumerate([(-122,21),(-97,17.5),(-73,16),(-51,14.5),(-31,13)]):
        ty=20+i*1.5-curl*(4+i); c.save(); c.translate(tx,ty); c.scale(1,.86); c.arc(0,0,r,0,TAU); c.set_source(lin(-r,-r,r,r,[(0,SK[4]),(.6,SK[2]),(1,SK[1])])); c.fill(); c.restore()
        c.save(); c.translate(tx-r*.35,ty-r*.2); c.scale(1,.8); c.arc(0,0,r*.5,0,TAU); c.set_source_rgba(*C('#e8cbb0',.75)); c.fill(); c.restore()
    c.restore()
def body(c):
    part(c,BODY,1330,600,310,330,15000,3,(24,58),(2.2,5.6),down(1330,.0013))
    # paler chest
    CH=[(1200,440),(1190,560),(1210,680),(1300,720),(1390,680),(1410,560),(1390,440)]
    fur(c,CH,down(1300,.003),lambda x,y:ball(1330,600,310,330)(x,y)+.16*(1-abs(x-1300)/120),FUR,2600,(24,50),(2,5),4,edge=0,al=.7)
def head(c):
    f=lambda x,y: math.atan2(y-205,x-1290)*.55+math.pi/2*.55 if y<300 else math.pi/2-(x-1290)*.004
    def flow(x,y):
        a=math.atan2(y-215,x-1285); return a if y<205 else math.pi/2-(x-1290)*.0045
    part(c,HEAD,1295,270,160,190,8200,5,(20,52),(1.8,4.6),flow,base=.42)
def face(c):
    L=ball(1270,280,140,140,.7,.52)
    gouache(c,FACE,SK,7,420,46,10,1.4,L,.2)
    c.save(); smooth(c,FACE,True,1); c.clip()
    rad(c,1200,215,110,[(0,(*SK[4][:3],.42)),(1,(*SK[4][:3],0))]); rad(c,1370,330,120,[(0,(*SK[0][:3],.5)),(1,(*SK[0][:3],0))])
    c.restore()
    # fur fringe over face edge
    r=np.random.default_rng(9); D=dense(FACE,10); cx,cy=1268,285
    for x,y in D:
        for _ in range(5):
            a=math.atan2(cy-y,cx-x)+r.normal(0,.45); l=r.uniform(8,24); X,Y=x+r.normal(0,5)-math.cos(a)*8,y+r.normal(0,5)-math.sin(a)*8
            if y>330: a=math.pi/2+r.normal(0,.3)
            taper(c,[(X,Y),(X+math.cos(a)*l*.5+r.normal(0,2),Y+math.sin(a)*l*.5),(X+math.cos(a)*l,Y+math.sin(a)*l)],ramp(FUR,ball(1295,270,160,190,.62,.42)(X,Y)+r.normal(0,.1)),r.uniform(2.5,4.5),.3)
def beard(c):
    B=[(1186,372),(1200,420),(1240,462),(1290,466),(1335,430),(1356,372),(1300,388),(1240,392)]
    fur(c,B,down(1268,.004),lambda x,y:ball(1270,330,150,150,.6,.5)(x,y)+.06,FUR[1:]+[C('#ffdba8')],1500,(16,38),(1.6,3.8),21,edge=.3)
def armF(c): part(c,ARM_F,1150,630,120,190,4200,6,base=.44)
def armB(c): part(c,ARM_B,1480,650,150,190,3800,8,base=.30)
def hand(c,x,y,s=1,flip=1,rot=0,spread=0,curl=0):
    """big soft hand, knuckles up, fingers pointing to -x"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip,s)
    for i in range(4):
        fy=-26+i*17+spread*(i-1.5)*5; L=66-abs(i-1.2)*7-curl*16
        P=[(4,fy-9),(-L*.5,fy-10-curl*7),(-L,fy-7+curl*10),(-L-9,fy+2+curl*12),(-L,fy+9+curl*10),(-L*.5,fy+8),(4,fy+9)]
        fill(c,P,mix(SK[3],SK[2],i/4),.9); line(c,[(-2,fy+9),(-L*.5,fy+8.5),(-L,fy+9+curl*10)],(*SK[0][:3],.5),1.8)
        c.save(); c.translate(-L-2,fy+curl*10); c.scale(1,.75); c.arc(0,0,5.4,0,TAU); c.set_source_rgba(*C('#efd3b6',.7)); c.fill(); c.restore()
        line(c,[(-L*.52,fy-6),(-L*.55,fy)],(*SK[1][:3],.5),1.6)
    P=[(-8,-38),(30,-44),(66,-30),(78,8),(60,38),(20,42),(-6,36)]; fill(c,P,SK[2],.9)
    c.save(); smooth(c,P,True,.9); c.clip(); rad(c,-4,-30,70,[(0,(*SK[4][:3],.6)),(1,(*SK[4][:3],0))]); c.restore()
    P=[(26,30),(0,48),(-26,54),(-34,46),(-20,36),(4,24)]; fill(c,P,SK[2],.9); line(c,[(26,30),(0,48),(-26,54)],(*SK[0][:3],.4),1.6)
    fur(c,[(20,-46),(90,-40),(104,10),(80,46),(40,40),(52,0)],lambda X,Y:math.pi+(Y)*.006,lambda X,Y:.52-Y*.004,FUR,420,(16,32),(2,4.4),31,edge=.2)
    c.restore()
# ---- live face. p: look(x,y) lid brow(inner raise) browf(frown) mo mw mr(open,width,round) smile tear turn blink
def live(c,p):
    lx,ly=p.get('look',(0,0)); T=p.get('turn',0)*9; ny=p.get('nod',0)*5
    c.save(); c.translate(0,0)
    eyes=[(1222,252,.92),(1312,250,1.0)]
    for k,(ex,ey,s) in enumerate(eyes):
        ex+=T; ey+=ny; c.save(); c.translate(ex,ey); c.scale(s,s)
        # socket
        rad(c,0,0,46,[(0,(*SK[0][:3],.62)),(.6,(*SK[0][:3],.34)),(1,(*SK[0][:3],0))],.8)
        lid=1-(1-p.get('lid',.26))*(1-p.get('blink',0)); low=p.get('low',.12); H=19
        E=[(-25,3),(-14,-13),(2,-17),(17,-12),(25,2),(15,13),(0,16),(-15,12)]
        c.save(); smooth(c,E,True,.95); c.clip(); F.eyeball(c,26,18,-1); ix,iy=lx*9-1,ly*7; F.iris(c,ix,iy,14.8,(C('#2a130a'),C('#8f5423'),C('#e8a24e')),-1,wet=p.get('wet',0))
        w=p.get('wet',0)
        if w>0: c.set_source_rgba(1,.97,.9,.75*w); c.rectangle(-26,11-3*w,52,8); c.fill()
        # lids
        yl=-19+lid*36; F.lid_shadow(c,34,yl,15); c.move_to(-34,-34); c.line_to(34,-34); c.line_to(34,yl+3); c.curve_to(16,yl-5+lid*4,-14,yl-7+lid*4,-34,yl+5); c.close_path(); c.set_source(lin(0,-24,0,yl+3,[(0,SK[1]),(.7,mix(SK[2],SK[3],.35)),(1,SK[1])])); c.fill()
        yb=18-low*16; F.wetline(c,26,yb,.34+.4*p.get('wet',0)); c.move_to(-34,34); c.line_to(34,34); c.line_to(34,yb-2); c.curve_to(14,yb+3,-14,yb+3,-34,yb-2); c.close_path(); c.set_source_rgba(*mix(SK[2],SK[1],.3)); c.fill()
        c.restore()
        taper(c,[(-27,5+lid*4),(-14,yl-5+lid*4),(4,yl-6+lid*4),(19,yl-1+lid*2),(28,4+lid*3)],C('#160c10'),2,2,mid=5.4)
        line(c,[(-22,13),(-4,19),(18,15)],(*SK[0][:3],.55),2); line(c,[(-24,24),(-4,31),(22,25)],(*SK[0][:3],.42),2.6); line(c,[(-18,33),(0,39),(20,33)],(*SK[0][:3],.25),2)
        # brow tuft
        inn=1 if k==0 else -1; b=p.get('brow',.3); f=p.get('browf',0); by=-33-p.get('browu',0)*9
        q=[(-34,by+(0 if inn>0 else -b*15+f*11)+6),(-12,by-6-(b*4 if inn<0 else 0)),(12,by-6-(b*4 if inn>0 else 0)),(35,by+(0 if inn<0 else -b*15+f*11)+6)]
        taper(c,q,SK[1],16,16,mid=25); rr=np.random.default_rng(40+k)
        for u in np.linspace(0,1,46):
            i=min(int(u*3),2); g=u*3-i; X=q[i][0]*(1-g)+q[i+1][0]*g; Y=q[i][1]*(1-g)+q[i+1][1]*g-3
            for _ in range(2):
                a=(-.5 if inn<0 else math.pi+.5)*1+rr.normal(0,.35); a=math.pi*.92+rr.normal(0,.35) if inn>0 else .22+rr.normal(0,.35); l=rr.uniform(12,24)
                taper(c,[(X+rr.normal(0,3),Y+rr.normal(0,5)),(X+math.cos(a)*l*.5,Y-3+math.sin(a)*l*.5),(X+math.cos(a)*l,Y+math.sin(a)*l+2)],ramp(FUR,.62-(X+ex-1200)*.0018+rr.normal(0,.12)),4,.4)
        t=p.get('tear',0)
        if t>0 and k==0:
            ty=17+max(0,t-.25)*92; c.set_source_rgba(1,.95,.88,.55); taper(c,[(-6,17),(-9,(17+ty)/2),(-8,ty)],C('#fff2df',.35),2.4,2.4); rad(c,-8,ty,5.5,[(0,C('#ffffff',.95)),(.5,C('#ffe9cc',.75)),(1,C('#ffe9cc',.15))],1.25)
        c.restore()
    # brow ridge furrow
    f=p.get('brow',.3); line(c,[(1258+T,214+ny),(1262+T,228+ny-f*3)],(*SK[0][:3],.45),3); line(c,[(1276+T,214+ny),(1272+T,228+ny-f*3)],(*SK[0][:3],.45),3)
    # nose
    c.save(); c.translate(1262+T*1.35,300+ny); fl=p.get('flare',0)
    N=[(-16,-40),(-20,-14),(-38,2),(-40,20),(-24,28),(0,24),(24,28),(40,18),(36,0),(20,-14),(16,-40)]
    fill(c,N,SK[2],.9); c.save(); smooth(c,N,True,.9); c.clip(); rad(c,-14,-8,44,[(0,(*SK[4][:3],.85)),(1,(*SK[4][:3],0))]); rad(c,30,24,40,[(0,(*SK[0][:3],.6)),(1,(*SK[0][:3],0))]); c.restore()
    for s in (-1,1): c.save(); c.translate(s*19,16); c.scale(1+fl*.2,.62); c.arc(0,0,9.5,0,TAU); c.set_source_rgba(*C('#140a0e')); c.fill(); c.restore()
    line(c,[(-40,20),(-24,29),(0,25),(24,29),(40,18)],(*SK[0][:3],.6),2.4); c.restore()
    F.nose_shadow(c,[(1284+T*1.2,262+ny),(1290+T*1.2,286+ny),(1306+T*1.2,308+ny),(1304+T*1.2,326+ny)],SK[0],.42,16); F.cheek(c,1268+T,340+ny,34,SK[0],.34)
    # muzzle lines
    line(c,[(1212+T,300),(1192+T*.6,330),(1196+T*.6,356)],(*SK[0][:3],.35),3); line(c,[(1314+T,300),(1338+T*.6,330),(1334+T*.6,356)],(*SK[0][:3],.35),3)
    # mouth
    mo,mw,mr,sm=p.get('mo',0),p.get('mw',0),p.get('mr',0),p.get('smile',0); c.save(); c.translate(1263+T*1.15,352+ny*.8); q=p.get('quiver',0)
    W=50+mw*7-mr*20; h=2+mo*30; cy=-sm*10+p.get('sad',0)*8
    if mo>.05:
        M=[(-W,cy),(-W*.5,-h*.22),(0,-h*.26),(W*.5,-h*.22),(W,cy),(W*.55,h*.7+q),(0,h*.86+q),(-W*.55,h*.7+q)]
        c.save(); smooth(c,M,True,.95); c.clip(); c.set_source_rgba(*C('#1c0a10')); c.paint(); rad(c,0,h*.95,W*.75,[(0,C('#b0564f')),(.8,C('#7c3236')),(1,C('#7c3236',0))],.5)
        if mo>.18: fill(c,[(-W*.62,-h*.34),(W*.62,-h*.34),(W*.55,-h*.02),(0,h*.05),(-W*.55,-h*.02)],C('#eadcc0'),.6)
        c.restore()
    top=[(-W-3,cy+1),(-W*.5,-h*.22-2),(0,-h*.26-1),(W*.5,-h*.22-2),(W+3,cy+1)]
    taper(c,top,C('#2a1418'),2.4,2.4,mid=5); 
    lowl=[(-W*.6,h*.72+9+q),(0,h*.86+13+q),(W*.6,h*.72+9+q)]; line(c,lowl,(*SK[4][:3],.35),6); line(c,[(x,y+7) for x,y in lowl],(*SK[0][:3],.35),2.5)
    c.restore(); c.restore()

# ---- lit versions
FACE_BUMPS=[(1222,252,34,24,-8),(1312,250,34,24,-8),(1204,318,28,26,7),(1336,316,28,26,6),(1266,214,74,15,8),(1264,372,40,16,5)]
def lit_body(c):
    litpart(c,body,r=170,bump=.8); litpart(c,armB,r=78,bump=.8,cast=(22,18,.6)); litpart(c,armF,r=78,bump=.8,cast=(26,18,.6)); litpart(c,legs,r=74,bump=.8,cast=(30,22,.7))
def lit_feet(c,curl=0): [litpart(c,lambda q,x=x,y=y:foot(q,x,y,curl=curl),r=30,bump=.2,skin=.6,cast=(12,8,.6)) for x,y in ((1120,1000),(1470,1004))]
def lit_hands(c): litpart(c,lambda q:hand(q,1350,772,1.2,1,.05),r=22,bump=.4,skin=.5,cast=(26,14,.65)); litpart(c,lambda q:hand(q,1270,790,1.2,-1,-.1),r=22,bump=.4,skin=.5,cast=(18,10,.6))
def lit_head(c): litpart(c,head,r=112,bump=.8,cast=(40,26,.7)); litpart(c,face,r=64,bump=.3,skin=.6,bumps=FACE_BUMPS); litpart(c,beard,r=38,bump=.8,cast=(14,10,.5))
