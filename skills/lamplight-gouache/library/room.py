"""The log hut: walls, window, clutter, floor, chairs, lamp, crate. LX,LY is the lamp. WIN is the window rectangle for rain."""
from art import *
import air as A
from light import part, occlude, contact, silhouette
W1=[C('#120e16'),C('#241a20'),C('#43291f'),C('#77482a'),C('#b87a42')]
LX,LY=940,150
def lamp(x,y): d=math.hypot((x-LX),(y-LY-60)*1.1); return max(0,1.02-d/900)
WIN=(655,150,560,410)   # x y w h
def room(c):
    r=np.random.default_rng(2)
    # log walls
    for i in range(12):
        y=-60+i*82; P=[(-80,y+4),(500,y),(1000,y+3),(1500,y),(2000,y+5),(2000,y+78),(1400,y+82),(900,y+80),(300,y+82),(-80,y+78)]
        gouache(c,P,W1,i,900,230,13,0,lambda X,Y:lamp(X,Y)*.95+.10*math.cos((Y-y-20)/26),.22)
        c.set_source(lin(0,y,0,y+82,[(0,C('#ffcf8a',.10)),(.28,C('#ffcf8a',.05)),(.7,C('#0c0710',.2)),(1,C('#0c0710',.78))])); c.rectangle(-80,y,2100,82); c.fill()
        for _ in range(4):
            kx=r.uniform(0,1900); ky=y+r.uniform(24,58)
            for q in range(3): c.save(); c.translate(kx,ky); c.scale(1.7,1); c.arc(0,0,4+q*5,0,TAU); c.restore(); c.set_source_rgba(*C('#160c0c',.4-q*.1)); c.set_line_width(2); c.stroke()
    # window: outside night forest
    x,y,w,h=WIN; c.save(); c.rectangle(x,y,w,h); c.clip(); c.set_source(lin(0,y,0,y+h,[(0,C('#1d3b4c')),(.5,C('#37606a')),(1,C('#54807f'))])); c.paint(); rad(c,x+w*.62,y+90,240,[(0,C('#b9d6cf',.42)),(1,C('#b9d6cf',0))])
    for L,(col,n,sc) in enumerate((('#3f6970',15,.75),('#28474f',11,1.0),('#152a34',8,1.35))):
        for i in range(n):
            tx=x-30+(i+r.uniform(-.3,.3))*(w+80)/n; hh=h*(.62+.2*L)*r.uniform(.8,1.15); by=y+h+30; tw=54*sc*r.uniform(.8,1.2); c.set_source_rgba(*C(col))
            for k in range(7):
                f=k/7; yy=by-hh+hh*f; ww=tw*(.12+f*.95); c.move_to(tx,yy-hh*.09); c.line_to(tx+ww,yy+hh*.13); c.line_to(tx+ww*.35,yy+hh*.10); c.line_to(tx-ww*.35,yy+hh*.10); c.line_to(tx-ww,yy+hh*.13); c.close_path(); c.fill()
        c.set_source(lin(0,y+h*.4,0,y+h,[(0,C('#9cc3bd',0)),(1,C('#9cc3bd',.16))])); c.paint()
    c.restore()
def winframe(c):
    x,y,w,h=WIN
    def bar(P,s): gouache(c,P,[C('#1c1115'),C('#4b2c1e'),C('#8d5a33'),C('#cf9050')],s,160,120,8,0 if abs(P[1][0]-P[0][0])>60 else 1.57,lambda X,Y:lamp(X,Y)*.9+.12,.22,.05); smooth(c,P,True,.05); c.set_source_rgba(*C('#12090c',.8)); c.set_line_width(3); c.stroke()
    bar([(x+w/2-10,y),(x+w/2+10,y),(x+w/2+10,y+h),(x+w/2-10,y+h)],3); bar([(x,y+h*.46),(x+w,y+h*.46),(x+w,y+h*.46+17),(x,y+h*.46+17)],4)
    for k,P in enumerate(([(x-34,y-34),(x+w+34,y-34),(x+w+34,y+2),(x-34,y+2)],[(x-34,y),(x+2,y),(x+2,y+h),(x-34,y+h)],[(x+w-2,y),(x+w+34,y),(x+w+34,y+h),(x+w-2,y+h)],[(x-56,y+h-2),(x+w+56,y+h-2),(x+w+56,y+h+38),(x-56,y+h+38)])): bar(P,10+k)
    c.set_source(lin(0,y+h+38,0,y+h+80,[(0,C('#08050a',.6)),(1,C('#08050a',0))])); c.rectangle(x-56,y+h+38,w+112,42); c.fill()
def clutter(c):
    # map with pins, left wall
    c.save(); c.translate(90,170); c.rotate(-.018); c.set_source_rgba(0,0,0,.4); c.rectangle(10,12,390,300); c.fill(); gouache(c,[(0,0),(390,0),(390,300),(0,300)],[C('#5a4a34'),C('#94805a'),C('#c4ab78'),C('#ead6a4')],7,500,70,20,.4,lambda X,Y:.35+X/800,.16,.02)
    c.save(); c.rectangle(6,6,378,288); c.clip()
    for i in range(10): c.save(); c.translate(150+i*4,150); c.scale(1.3,.8); smooth(c,[(math.cos(a)*(26+i*20)*(1+.16*math.sin(a*3+i*.3)),math.sin(a)*(26+i*20)*(1+.14*math.cos(a*2+i*.2))) for a in np.linspace(0,TAU,14)[:-1]],True); c.restore(); c.set_source_rgba(*C('#5b6b3e',.5)); c.set_line_width(1.8); c.stroke()
    line(c,[(-10,220),(90,190),(170,230),(260,170),(400,190)],C('#3f7686',.8),6); c.restore()
    c.set_dash([7,7]); line(c,[(70,250),(130,170),(210,120),(300,90)],C('#b5382f',.9),3); c.set_dash([])
    for X,Y in ((70,250),(130,170),(210,120),(300,90)): c.set_source_rgba(0,0,0,.35); c.arc(X+3,Y+4,7,0,TAU); c.fill(); rad(c,X,Y,7.5,[(0,C('#ff9a80')),(.4,C('#c93a2c')),(1,C('#7a1d18'))])
    c.select_font_face('DejaVu Serif',0,1); c.set_font_size(19); c.set_source_rgba(*C('#3a2c20')); c.move_to(18,34); c.show_text('PETTY CREEK & HILLS'); c.restore()
    # shelf, right
    x0,y0=1330,300; 
    c.set_source_rgba(0,0,0,.4); c.rectangle(x0+4,y0+18,520,26); c.fill(); gouache(c,[(x0,y0),(x0+520,y0),(x0+520,y0+20),(x0,y0+20)],W1,21,120,120,8,0,lambda X,Y:.75-(X-x0)/1100,.2,.02)
    def mug(X,Y,col,h=52,w=46): c.set_source(lin(X,0,X+w,0,[(0,mix(C(col),C('#ffe2b0'),.35)),(.5,C(col)),(1,mix(C(col),C('#0a060c'),.6))])); c.rectangle(X,Y-h,w,h); c.fill(); line(c,[(X+w,Y-h+10),(X+w+16,Y-h+18),(X+w,Y-14)],mix(C(col),C('#0a060c'),.4),5); line(c,[(X,Y-h),(X+w,Y-h)],C('#1d2a33'),3)
    mug(1690,y0,'#3f6d86'); mug(1768,y0,'#b9b19c',44)
    for i,(w,h,col) in enumerate(((22,96,'#6b2f2c'),(30,112,'#3b5148'),(20,88,'#8a6a37'),(26,104,'#33405e'),(24,92,'#70463a'))): X=1545+sum((22,30,20,26,24)[:i])+i*2; c.set_source(lin(X,0,X+w,0,[(0,mix(C(col),C('#ffd79c'),.25)),(1,mix(C(col),C('#0a060c'),.45))])); c.rectangle(X,y0-h,w,h); c.fill(); c.set_source_rgba(*C('#e3c27d',.5)); c.rectangle(X+4,y0-h+16,w-8,3); c.rectangle(X+4,y0-h+24,w-8,2); c.fill()
    # antlers over the window: the elk
    for s in (-1,1):
        c.save(); c.translate(935,92); c.scale(s,1)
        for P,w0 in (([(12,8),(60,-20),(120,-28),(176,-70)],15),([(60,-20),(66,-54),(58,-84)],9),([(106,-28),(120,-62),(116,-92)],9),([(150,-52),(196,-44),(224,-60)],8)): taper(c,[(x+3,y+5) for x,y in P],C('#0a060c',.45),w0,3); taper(c,P,C('#a98559'),w0,3); taper(c,[(x-1,y-3) for x,y in P],C('#e8c993',.6),w0*.35,1)
        c.restore()
    fill(c,[(900,70),(970,70),(980,104),(935,126),(890,104)],C('#3a2119'),.5)
def floor(c):
    y=920
    for i in range(6):
        a,b=y+(i/6)**1.5*170,y+((i+1)/6)**1.5*170; P=[(-60,a),(2000,a),(2000,b+1),(-60,b+1)]; gouache(c,P,W1,60+i,420,260,8,0,lambda X,Y:max(0,.92-abs(X-950)/900),.22,.01); c.set_source_rgba(*C('#0a060c',.75)); c.rectangle(-60,b-2,2060,3); c.fill()
    c.set_source(lin(0,900,0,960,[(0,C('#08050a',.8)),(1,C('#08050a',0))])); c.rectangle(-60,900,2060,60); c.fill()
    # rug
    c.save(); c.translate(960,1040); c.scale(1,.12)
    for R,col in ((840,'#4a1f27'),(800,'#a8602f'),(770,'#5a2430'),(560,'#c08a45'),(535,'#33283f')): c.arc(0,0,R,0,TAU); c.set_source_rgba(*C(col)); c.fill()
    c.restore()
def chair(c,x,s,back,seat=880,fl=1010,tilt=0):
    cols=[C('#23131a'),C('#5a3322'),C('#9c6437'),C('#e0a45c')]
    def bar(a,b,w,sd):
        a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])*w/2; gouache(c,[tuple(a+n),tuple(b+n),tuple(b-n),tuple(a-n)],cols,sd,26,60,5,math.atan2(d[1],d[0]),lambda X,Y:max(.12,.9-math.hypot(X-LX,Y-LY)/1300),.3,.05)
    bar((x-90*s,seat),(x+70*s,fl),16,1); bar((x+90*s,seat),(x-70*s,fl),16,2); 
    if back: bar((x-back*86*s,seat+30),(x-back*(104+tilt)*s,seat-230),17,3)
    bar((x-104*s,seat),(x+104*s,seat),20,4)
def lampshade(c,flick=1):
    line(c,[(LX,-60),(LX,40)],C('#0b0709'),5); fill(c,[(LX-26,36),(LX+26,36),(LX+92,112),(LX+96,124),(LX-96,124),(LX-92,112)],C('#1d3a34'),.25)
    c.save(); smooth(c,[(LX-26,36),(LX+26,36),(LX+92,112),(LX+96,124),(LX-96,124),(LX-92,112)],True,.25); c.clip(); c.set_source(lin(LX-90,0,LX+90,0,[(0,C('#0d1d1c')),(.35,C('#3d7566')),(.5,C('#5c9a82')),(1,C('#0f2321'))])); c.paint(); c.restore()
    c.save(); c.translate(LX,122); c.scale(1,.16); c.arc(0,0,95,0,TAU); c.set_source(cairo.RadialGradient(0,0,0,0,0,95)); g=cairo.RadialGradient(0,0,0,0,0,95); g.add_color_stop_rgba(0,*C('#fffbe6')); g.add_color_stop_rgba(.6,*C('#ffdf97')); g.add_color_stop_rgba(1,*C('#d98f3d')); c.set_source(g); c.fill(); c.restore()
    rad(c,LX,134,20,[(0,C('#ffffff')),(.6,C('#fff0c2')),(1,C('#ffd27a',0))])
def crate(c):
    P=[(850,842),(1010,842),(1010,1000),(850,1000)]; cols=[C('#23131a'),C('#5a3322'),C('#9c6437'),C('#e0a45c')]
    for i in range(3): gouache(c,[(850,846+i*52),(1010,846+i*52),(1010,892+i*52),(850,892+i*52)],cols,30+i,80,90,7,0,lambda X,Y:.72-(Y-842)/320,.25,.03)
    gouache(c,[(838,832),(1022,832),(1022,850),(838,850)],cols,40,60,90,6,0,lambda X,Y:.92,.25,.05)
def biscuits(c,x=968,y=832):
    fill(c,[(x-36,y-2),(x-40,y-44),(x-20,y-50),(x+22,y-46),(x+38,y-2)],C('#b8402f'),.4); c.set_source_rgba(*C('#f3dcae')); c.rectangle(x-34,y-32,66,17); c.fill(); c.select_font_face('DejaVu Serif',0,1); c.set_font_size(11.5); c.set_source_rgba(*C('#5a1f18')); c.move_to(x-31,y-19); c.show_text('BISCUITS'); line(c,[(x-40,y-44),(x-20,y-50),(x+22,y-46)],C('#ffb49a',.8),2.5)
def mug2(c,x=884,y=832): c.set_source(lin(x-22,0,x+22,0,[(0,C('#b9c4c0')),(.5,C('#f3efe0')),(1,C('#8a8f90'))])); c.rectangle(x-22,y-44,44,44); c.fill(); line(c,[(x-22,y-34),(x-38,y-26),(x-22,y-12)],C('#a9b0ae'),5); line(c,[(x-22,y-44),(x+22,y-44)],C('#26465a'),3.5)

# ---- lit versions
def lit_wall(c): room(c)
def lit_front(c):
    part(c,winframe,r=9,bump=.7,amt=.6,cast=(16,10,.75)); part(c,clutter,r=7,bump=.3,amt=.55,cast=(18,12,.7)); floor(c)
    A.pool(c,940,1040,620,58,'#ff9a48',.30); A.pool(c,935,470,520,330,'#ff9a48',.10); A.corners(c,0,0,1920,1080,k=.46)
    x,y,w,h=WIN; A.shaft(c,[(x,y+h+36),(x+w,y+h+36),(x+w+90,y+h+190),(x-90,y+h+190)],'#7fb7c4',.055)      # cold light sliding off the sill
def lit_table(c): contact(c,930,1002,120,.8); part(c,crate,r=10,bump=.6,cast=None); occlude(c,[(846,853),(1014,853)],9,.7); contact(c,884,832,30,.7,.18); part(c,mug2,r=18,bump=0,cast=(14,7,.6)); contact(c,968,832,44,.7,.16); part(c,biscuits,r=12,bump=.2,cast=(12,7,.6))
