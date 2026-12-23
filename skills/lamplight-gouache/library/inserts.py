"""Case-file cutaways: fn(ctx, seconds_in, length). Copy the nearest one for a new insert."""
from world import *
import room as R
ease=lambda t:(lambda x:x*x*(3-2*x))(max(0,min(1,t)))
out=lambda t:1-(1-max(0,min(1,t)))**3
_c={}
def cached(k,fn,w=1920,h=1080):
    if k not in _c: s,c=surf(w,h); fn(c); _c[k]=s
    return _c[k]
def bgp(c,k,seed=1,tint=None): c.set_source_surface(cached('p'+k,lambda q:paper(q,seed,tint)),0,0); c.paint()
def head(c,l,r,t):
    text(c,l,110,112,30,al=.8,sp=2); s=r; c.select_font_face('Special Elite',0,0); c.set_font_size(30); w=c.text_extents(s).x_advance+2*len(s); text(c,s,1810-w,112,30,al=.8,sp=2); c.set_source_rgba(*INK[:3],.5); c.rectangle(110,134,1700*out(t*1.6),2.5); c.fill()
def news(c,t,d):
    bgp(c,'news',3); z=1+.05*t/d; c.translate(960,540); c.rotate(-.03+.012*t/d); c.scale(z*1.02,z*1.02); c.translate(-960,-540)
    text(c,'THE  DAILY  WOODSMAN',960,170,78,font='Lora',b=1,center=True); c.set_source_rgba(*INK[:3],.8); c.rectangle(180,200,1560,4); c.rectangle(180,210,1560,2); c.rectangle(180,256,1560,3); c.fill(); text(c,'1958',190,244,28); text(c,'FIVE CENTS',1560,244,28)
    a=out((t-.35)*3); c.save(); c.translate(960,420); c.scale(1.5-.5*a,1.5-.5*a); text(c,'“BIGFOOT”',0,60,230,font='Anton',al=a,center=True); c.restore()
    for k in range(3):
        for i in range(12): c.set_source_rgba(*INK[:3],.42); c.rectangle(190+k*530,590+i*32,(470 if (i+k)%5 else 330),9); c.fill() if not(k==1) else c.new_path()
    s=cached('newsfoot',lambda q:(gouache(q,[(720,570),(1200,570),(1200,960),(720,960)],[C('#6d5a3c'),C('#a08a60'),C('#c7b184')],4,160,90,18,.3,None,.2,.02),footprint(q,960,770,.2,2.5,.9))); c.set_source_surface(s,0,0); c.paint()
def web(c,t,d):
    bgp(c,'web',5,C('#b9cfd0')); z=1+.04*t/d; c.translate(960,540); c.scale(z,z); c.translate(-960,-540)
    c.set_source_rgba(0,0,0,.28); c.rectangle(250,170,1450,800); c.fill(); c.set_source_rgba(*C('#f6f1e4')); c.rectangle(230,150,1450,800); c.fill(); c.set_source_rgba(*C('#2f4a4e')); c.rectangle(230,150,1450,70); c.fill()
    for i,k in enumerate(('#d9674f','#e2b04a','#7fae78')): c.arc(268+i*34,185,10,0,TAU); c.set_source_rgba(*C(k)); c.fill()
    c.set_source_rgba(*C('#f6f1e4',.92)); c.rectangle(400,166,1180,38); c.fill(); text(c,'forest records / reading room / bigfoot',420,194,25)
    text(c,'READING ROOM',320,330,86,font='Anton'); text(c,'Documents available: 3',324,384,30,al=.75)
    for i,n in enumerate(('Montana, 1940s','Tracks, 1982','Newspaper cutting, 2003')):
        a=out((t-.3-i*.22)*3); y=430+i*106; c.set_source_rgba(*C('#d8b06c',a)); c.rectangle(324-30*(1-a),y+10,64,46); c.rectangle(324-30*(1-a),y,30,14); c.fill(); text(c,n,420-30*(1-a),y+46,38,al=a)
    a=out((t-1.4)*2.5); text(c,'Seating: none',324,820,34,C('#b5382f'),al=a)
    x=1180-out((t-.9)*1.2)*560; y=880-out((t-.9)*1.2)*110; c.move_to(x,y); [c.line_to(x+p,y+q) for p,q in ((0,44),(11,34),(19,52),(28,48),(20,31),(34,30))]; c.close_path(); c.set_source_rgba(1,1,1); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(3); c.stroke()
def hairs(c,t,d):
    bgp(c,'hairs',7); head(c,'F.B.I. LABORATORY','1977',t); r=np.random.default_rng(5); z=1+.05*t/d; c.translate(960,540); c.scale(z,z); c.translate(-960,-540)
    for i in range(15):
        a=out((t-.12-i*.10)*5); x=300+i*94; 
        if a<=0: continue
        k=r.normal(0,14,3); y0=300-40*(1-a); taper(c,[(x,y0),(x+k[0]*2,y0+130),(x+k[1]*2.4,y0+270),(x+k[2]*2,y0+390)],(*C('#6b3d22')[:3],a),5,.8,mid=5.5); c.set_source_rgba(*C('#e9e2c4',.75*a)); c.rectangle(x-24,y0+16,48,22); c.fill(); text(c,str(i+1),x,770,26,al=a*.8,center=True)
    a=max(0,min(1,(t-2.2)*9)); 
    if a>0: stamp(c,'DEER',1330,880,120,-.1,a,1.6-.6*out((t-2.2)*6))
def elkmen(c,t,d):
    bgp(c,'elk',8,C('#c3cfd2')); head(c,'MONTANA','1940s',t); r=np.random.default_rng(3)
    def g(q):
        fill(q,[(-40,820),(400,700),(900,560),(1400,430),(1960,330),(1960,1120),(-40,1120)],C('#f3f1ea'),1); line(q,[(-40,820),(400,700),(900,560),(1400,430),(1960,330)],(*INK[:3],.8),5)
        for x,h in ((90,330),(210,260),(560,300),(1130,250),(1560,330),(1760,280),(1880,340)): tree_ink(q,x,820-(x+40)*.262+10,h,.75)
    c.set_source_surface(cached('elkg',g),0,0); c.paint()
    # hollow where the elk was: dashed outline
    a=out((t-1.6)*1.6); c.save(); c.translate(1290,520); c.set_dash([13,11]); c.set_line_width(5); c.set_source_rgba(*C('#b5382f',a)); smooth(c,[(-150,30),(-140,-24),(-60,-44),(50,-40),(110,-56),(140,-92),(176,-84),(182,-58),(156,-34),(130,20),(60,42),(-40,44)],True); c.stroke()
    for s in (0,14): line(c,[(150+s,-90),(150+s*2,-130),(186+s*2,-164)],C('#b5382f',a),5)
    c.set_dash([]); c.restore(); text(c,'elk (moved)',1215,625,34,C('#b5382f'),al=a)
    for i in range(3): f=min(1,t/3.0); x=300+i*105+f*430; y=820-(x+40)*.262+4; man_ink(c,x,y,1.35-.08*i,t*7+i if f<1 else i*.0,look=2)
    for i in range(7):
        b=max(0,min(1,(t-2.4-i*.16)*6)); x=1480+i*62; y=820-(x+40)*.262-20; footprint(c,x,y,1.2,.42,b*.8)
def ridge(c,t,d):
    """the picnic nobody came to"""
    def bg(q):
        q.set_source(lin(0,0,0,1080,[(0,C('#2a2b56')),(.45,C('#a4567a')),(.72,C('#f2a068')),(1,C('#f7d08a'))])); q.paint(); rad(q,560,700,520,[(0,C('#fff0b8',.95)),(.12,C('#ffdf9a',.75)),(1,C('#ffb27a',0))])
        for y,k in ((640,'#8d5a80'),(730,'#5d416f')): P=[(-60,1140)]+[(x,y+70*math.sin(x*.004+y)+26*math.sin(x*.013)) for x in range(-60,2041,70)]+[(2000,1140)]; fill(q,P,C(k),1)
        G=[(-60,930),(300,900),(800,870),(1300,850),(2000,880),(2000,1140),(-60,1140)]; fill(q,G,C('#1d1730'),1); r=np.random.default_rng(2)
        for i in range(700): x=r.uniform(-20,1940); y=890+r.uniform(-34,60)-20*(x>700); taper(q,[(x,y+20),(x+r.normal(4,4),y),(x+r.normal(10,8),y-r.uniform(10,34))],mix(C('#1d1730'),C('#e08a5a'),r.uniform(0,.5)),3,.4)
        for x,h in ((90,620),(230,480),(1790,560),(1900,660)): tree_ink(q,x,920,h,1,C('#140f26'))
    c.save(); z=1.0+.07*t/max(d,1); c.translate(1100,760); c.scale(z,z); c.translate(-1100,-760); c.set_source_surface(cached('rbg',bg),0,0); c.paint()
    def bfs(q):
        import poses; q.scale(.62,.62); q.translate(-900,0); poses.bf(q,dict(look=(-.8,-.05),brow=.7,lid=.3)); q.set_operator(cairo.OPERATOR_ATOP); q.set_source_rgba(*C('#5a2d58',.34)); q.paint(); q.set_operator(cairo.OPERATOR_OVER)
    s=cached('rbf',bfs,560,690); fill(c,[(1010,852),(1420,850),(1432,902),(1000,906)],C('#2c1d30'),.5); c.set_source_surface(s,980,240+2*math.sin(t*1.7)); c.paint()
    # cloth, plates, places laid
    fill(c,[(470,930),(930,915),(1010,985),(430,1000)],C('#e9d9c2'),.3)
    c.save(); smooth(c,[(470,930),(930,915),(1010,985),(430,1000)],True,.3); c.clip(); c.set_source_rgba(*C('#b5382f',.6))
    for i in range(12): c.rectangle(430+i*56,900,22,120); c.rectangle(420,918+i*28,640,9)
    c.fill(); c.restore()
    for i,(x,y) in enumerate(((545,958),(660,950),(775,946),(880,962))):
        c.save(); c.translate(x,y); c.scale(1,.34); c.arc(0,0,40,0,TAU); c.set_source_rgba(*C('#fffdf4')); c.fill_preserve(); c.set_source_rgba(*C('#7d8f9a')); c.set_line_width(3); c.stroke(); c.restore(); fill(c,[(x-20,y-3),(x-10,y-15),(x+13,y-14),(x+22,y-3),(x,y+4)],C('#7a3b28'),.8)
        steam=[(x+math.sin(t*2+i+k)*5,y-18-k*15) for k in range(4)]; taper(c,steam,C('#fff3df',.35*max(0,1-t/7)),1,1,mid=5)
    c.restore()
def snow(c,t,d):
    bgp(c,'snow',9,C('#e6eef4')); head(c,'JANUARY','2003',t); z=1.12-.12*ease(t/d); c.translate(960,560); c.scale(z,z); c.translate(-960,-560)
    n=150; f=ease(t/(d*.86)); 
    for i in range(int(n*f)):
        u=i/n; a=u*TAU*3.1; R1=360-70*math.sin(u*9); x=1050+math.cos(a)*R1*1.45*(1-.30*u); y=590+math.sin(a)*R1*.92*(1-.30*u); footprint(c,x,y,a+math.pi,.34,.62,C('#4c6078'),1 if i%2 else -1)
    # wee boy, bobble hat, seen from the path
    c.save(); c.translate(250,800); c.scale(1.5,1.5); rad(c,6,2,46,[(0,C('#4c6078',.45)),(1,C('#4c6078',0))]); fill(c,[(-20,0),(-24,-46),(-14,-76),(14,-76),(24,-46),(20,0)],C('#c9472f'),.8); 
    for q in (-1,1): taper(c,[(q*17,-66),(q*31,-44),(q*28,-26)],C('#a83723'),12,10); c.arc(q*28,-22,6,0,TAU); c.set_source_rgba(*C('#2d5d6b')); c.fill(); c.rectangle(q*10-7,-6,14,18); c.set_source_rgba(*INK); c.fill()
    c.arc(1,-92,18,0,TAU); c.set_source_rgba(*C('#edc19c')); c.fill(); fill(c,[(-20,-94),(-14,-116),(6,-120),(20,-108),(22,-92),(0,-98)],C('#2d5d6b'),.8); c.arc(4,-124,8,0,TAU); c.set_source_rgba(*C('#fbf3e3')); c.fill(); c.set_source_rgba(*INK); c.arc(9,-89,2,0,TAU); c.fill(); c.restore()
def plaster(c,t,d):
    bgp(c,'pl',10); head(c,'PLASTER CAST','1982',t); z=1+.05*t/d; c.translate(960,560); c.scale(z,z); c.translate(-960,-560)
    def g(q): gouache(q,[(520,250),(1400,270),(1440,900),(490,880)],[C('#8d867a'),C('#c9c1b0'),C('#efe8d8'),C('#fffdf5')],3,800,90,22,.8,lambda x,y:.75-(x-520)/1500,.2,.8); footprint(q,966,600,.35,4.6,.25,C('#5d5648')); footprint(q,958,590,.35,4.35,.55,C('#a39a88'))
    c.set_source_rgba(0,0,0,.25); smooth(c,[(545,285),(1425,300),(1465,930),(515,910)],True,.8); c.fill(); c.set_source_surface(cached('plg',g),0,0); c.paint()
    a=out((t-.7)*2); line(c,[(1500,300),(1500,300+560*a)],INK,3); 
    for i in range(int(15*a)+1): line(c,[(1490,300+i*37),(1510+(12 if i%5==0 else 0),300+i*37)],INK,3)
    text(c,'15 in.',1530,600,44,al=a); 
    if t>1.4: stamp(c,'FOOT NOT INCLUDED',420,880,58,-.07,1,1.5-.5*out((t-1.4)*7))
def fakefeet(c,t,d):
    bgp(c,'ff',11,C('#d8d0b6')); head(c,'A MAN, IN THE MORNING','1982',t); z=1+.05*t/d; c.translate(960,600); c.scale(z,z); c.translate(-960,-600)
    line(c,[(120,930),(1800,930)],INK,5); c.set_source_rgba(*C('#7a5a3a')); c.rectangle(380,760,330,34); c.rectangle(400,790,24,140); c.rectangle(664,790,24,140); c.fill()
    # window with sunrise, clock
    c.set_source_rgba(*C('#f5c87a')); c.rectangle(200,260,230,230); c.fill(); rad(c,315,470,120,[(0,C('#fff2b8')),(1,C('#f5c87a',0))]); c.set_source_rgba(*INK); c.set_line_width(8); c.rectangle(200,260,230,230); c.stroke(); line(c,[(315,260),(315,490)],INK,5); line(c,[(200,375),(430,375)],INK,5)
    c.arc(700,340,58,0,TAU); c.set_source_rgba(*C('#fffaf0')); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(7); c.stroke(); line(c,[(700,340),(700,382)],INK,6); line(c,[(700,340),(700,296)],INK,4)
    st=ease((t-1.5)/1.1); x=545+st*560; bob=abs(math.sin(max(0,t-1.7)*4.2))*16*(t>1.7) if st<1 else 0; y=930-bob
    # sitting to standing man in vest
    h=170*(st)+0; hip=(x,760-90*st-bob); 
    for q in (-1,1): kx=x+90*(1-st)+q*26; taper(c,[hip,(kx,hip[1]+80*st+10*(1-st)),(kx+(-10 if st>.5 else 10)+q*22*st,y-40)],C('#3d4c63'),58,40)
    fill(c,[(x-52,hip[1]+22),(x-60,hip[1]-150),(x-34,hip[1]-206),(x+34,hip[1]-206),(x+60,hip[1]-150),(x+52,hip[1]+22)],C('#f4ecdb'),.8)
    for q in (-1,1): taper(c,[(x+q*48,hip[1]-186),(x+q*88,hip[1]-100),(x+q*(66+10*math.sin(t*3)),hip[1]-14)],C('#dca982'),32,24)
    hy=hip[1]-262; c.arc(x,hy,47,0,TAU); c.set_source_rgba(*C('#dca982')); c.fill(); fill(c,[(x-49,hy-6),(x-40,hy-46),(x,hy-60),(x+42,hy-44),(x+49,hy-8),(x+20,hy-30),(x-20,hy-28)],C('#5a3826'),.8); c.set_source_rgba(*INK); [ (c.arc(x+q*17,hy-2,4.6,0,TAU),c.fill()) for q in (-1,1)]; line(c,[(x-14,hy+22),(x,hy+25),(x+15,hy+20)],INK,4)
    for q in (-1,1):
        kx=x+90*(1-st)+q*26+(-10 if st>.5 else 10)+q*22*st; dy=0 if t>.9+(q>0)*.45 else (1-out((t-.35-(q>0)*.45)*3))*-150; c.save(); c.translate(kx+q*10,y-34+dy); B.foot(c,0,0,.98,-1 if q>0 else 1); c.restore(); taper(c,[(kx-24,y-60+dy),(kx,y-52+dy),(kx+26,y-60+dy)],INK,9,9)
def hill(c,t,d,k=0):
    """k0: evenly spaced fake steps climb; k1: small real steps"""
    bgp(c,'hill',12,C('#e4d9bd')); head(c,'STRIDE ON SLOPE','see biologist’s note',t+2*k); Y=lambda x:900-max(0,x-420)*.40
    def g(q):
        P=[(-40,900),(420,900),(1960,284),(1960,1130),(-40,1130)]; q.move_to(*P[0]); [q.line_to(*p) for p in P[1:]]; q.close_path(); q.set_source_rgba(*C('#a9a06c',.55)); q.fill(); r=np.random.default_rng(1)
        for i in range(900): x=r.uniform(-20,1940); y=Y(x)+r.uniform(0,260); taper(q,[(x,y),(x+r.normal(0,5),y-r.uniform(8,22))],(*C('#5c5a34')[:3],.35),2.6,.3)
        line(q,[(-40,900),(300,900),(420,898),(560,844),(1960,284)],(*INK[:3],.85),5,.6)
        for x,h in ((1500,230),(1700,270),(1850,240)): tree_ink(q,x,Y(x)+4,h,.7)
    c.set_source_surface(cached('hillg',g),0,0); c.paint()
    if k==0:
        for i in range(9):
            b=max(0,min(1,(t-.35-i*.34)*7)); x=130+i*180; footprint(c,x,Y(x)-26,1.57-(.38 if x>420 else 0),.55,b*.9)
            if b>0 and i: a=b; y0=Y(x-90)-104; line(c,[(x-168,Y(x-168)-84),(x-12,Y(x-12)-84)],C('#b5382f',a),3); text(c,'same',x-120,Y(x-90)-104,24,C('#b5382f'),al=a)
        a=max(0,min(1,(t-3.9)*8)); 
        if a: stamp(c,'NO',1180,300,130,-.12,a,1.7-.7*out((t-3.9)*6))
    else:
        x=130; i=0
        while x<1500:
            b=max(0,min(1,(t-i*.17)*7)); footprint(c,x,Y(x)-26,1.57-(.38 if x>420 else 0),.55,b*.9,C('#7a3f22')); x+=180 if x<420 else 84; i+=1
def woodbg(c,k='w'):
    def g(q):
        for i in range(5): gouache(q,[(-40,i*230-20),(1960,i*230-20),(1960,i*230+206),(-40,i*230+206)],[C('#120a0e'),C('#2f1c1a'),C('#56341f'),C('#8a5a33')],i+4,420,320,22,0,lambda x,y:.8-math.hypot(x-900,y-380)/1150,.2,.01); q.set_source_rgba(*C('#08050a',.8)); q.rectangle(0,i*230+204,1920,8); q.fill()
    c.set_source_surface(cached('wood'+k,g),0,0); c.paint()
def form(c,t,d,upto=9):
    """release form; Noura writes the contact"""
    woodbg(c); c.save(); z=1+.03*t/d; c.translate(960,560); c.scale(z,z); c.rotate(-.035); c.translate(-960,-560); c.set_source_rgba(0,0,0,.4); c.rectangle(390,96,1190,1100); c.fill(); c.set_source(lin(380,60,1500,1000,[(0,C('#fff8e6')),(1,C('#dccba8'))])); c.rectangle(370,70,1190,1100); c.fill()
    text(c,'RELEASE FORM',430,190,92,font='Anton'); c.set_source_rgba(*INK[:3],.8); c.rectangle(430,214,1070,4); c.fill()
    for i,(l,v) in enumerate((('Name','Bigfeet'),('Address','the forest'),('Number','none'),('Emergency contact',''))):
        y=330+i*140; text(c,l,430,y,38,al=.8); c.set_source_rgba(*INK[:3],.45); c.rectangle(860,y+10,640,2.5); c.fill(); text(c,v,890,y-2,84,C('#1f3f86'),font='Caveat',b=1)
    f=max(0,min(1,(t-.35)/1.5)); c.save(); c.rectangle(860,640,30+300*f,200); c.clip(); text(c,'Noura',890,748,104,C('#1f3f86'),font='Caveat',b=1); c.restore()
    x=900+290*f; y=742+math.sin(t*19)*13*(0<f<1); c.translate(x,y)
    taper(c,[(0,0),(60,-78),(160,-206)],C('#16131c'),12,24); taper(c,[(0,0),(13,-17)],C('#d9a441'),3,12); taper(c,[(40,-52),(150,-196)],C('#7c86a8',.6),2,4)
    c.translate(120,-34); c.scale(3.3,3.3); N.hand(c,40,8,math.pi+.35,1,'pen',-1); N.arm(c,(190,120),(130,70),(56,16),(60,54,44),seed=77,rl=False); c.restore()
def palm(c,t,d):
    """a foot file in a giant palm"""
    woodbg(c,'p'); z=1+.06*t/d; c.translate(960,560); c.scale(z,z); c.translate(-960,-560); S=B.SK
    def g(q):
        L=lambda x,y:.86-math.hypot(x-800,y-330)/900; cols=[S[1],S[2],S[3],S[4]]
        for i,(x0,y0,x1,y1,w) in enumerate(((700,420,420,190,150),(850,360,690,40,158),(1010,360,1010,10,150),(1160,420,1300,110,132))): 
            d_=np.array([x1-x0,y1-y0],float); d_/=np.linalg.norm(d_); n=np.array([-d_[1],d_[0]])*w/2; a,b=np.array([x0,y0]),np.array([x1,y1]); gouache(q,[tuple(a+n-d_*60),tuple(a+n*1.04+(b-a)*.5),tuple(b+n*.9),tuple(b+d_*62),tuple(b-n*.9),tuple(a-n*1.04+(b-a)*.5),tuple(a-n-d_*60)],cols,60+i,220,60,16,math.atan2(d_[1],d_[0]),L,.2)
            for f in (.42,.78): m=a+(b-a)*f; line(q,[tuple(m+n*.72),tuple(m+d_*9),tuple(m-n*.72)],(*S[0][:3],.45),6)
        gouache(q,[(610,430),(780,330),(1030,310),(1240,390),(1310,560),(1290,780),(1200,960),(1160,1160),(700,1160),(660,940),(560,760),(560,560)],cols,70,900,90,20,.4,L,.18)
        gouache(q,[(1240,760),(1330,640),(1470,540),(1560,520),(1590,580),(1520,680),(1420,820),(1290,930)],cols,71,240,60,16,-.8,L,.2)
        for P in ([(640,560),(800,520),(1000,540),(1200,480)],[(620,650),(780,690),(960,680),(1140,600)],[(1190,620),(1080,740),(1040,900),(1050,1060)]): taper(q,P,(*S[0][:3],.6),2,2,mid=9); taper(q,[(x,y+8) for x,y in P],(*S[4][:3],.25),1,1,mid=5)
        fur(q,[(560,1000),(1300,1000),(1330,1190),(540,1190)],lambda x,y:math.pi/2+(x-930)*.0012,lambda x,y:.55-(x-600)/2200,B.FUR,900,(90,170),(7,15),5,edge=.5)
    c.set_source_surface(cached('palm',g),0,0); c.paint()
    f=out((t-.25)*1.8); c.save(); c.translate(960,600-(1-f)*640); c.rotate(-.22+.10*(1-f)); c.set_source_rgba(0,0,0,.32*f); smooth(c,[(-262,30),(60,32),(300,44),(290,-20),(-262,-24)],True,.5); c.fill()
    gouache(c,[(-270,-20),(-60,-26),(-40,-14),(-40,20),(-60,30),(-270,24),(-290,2)],[C('#7a1e2c'),C('#c13a4a'),C('#f0808a')],3,90,70,8,0,lambda x,y:.7-y/70,.25,.7); c.set_source(lin(0,-24,0,26,[(0,C('#f2f5f2')),(.5,C('#a7b2b4')),(1,C('#69767c'))])); smooth(c,[(-46,-16),(0,-34),(250,-34),(278,0),(250,34),(0,34),(-46,20)],True,.5); c.fill()
    r=np.random.default_rng(2); 
    for i in range(130): x,y=r.uniform(6,250),r.uniform(-24,24); c.set_source_rgba(*C('#3f4a50',.6)); c.arc(x,y,2.4,0,TAU); c.fill(); c.set_source_rgba(1,1,1,.5); c.arc(x-1.2,y-1.2,1.1,0,TAU); c.fill()
    c.set_source_rgba(*C('#fff8e0')); c.rectangle(-236,-12,92,26); c.fill(); text(c,'£4',-212,10,24,C('#b5382f'),font='Anton'); c.restore()
def biscuit(c,t,d):
    """offered, and very carefully taken"""
    woodbg(c,'b'); z=1+.05*t/d; c.translate(960,560); c.scale(z,z); c.translate(-960,-560); g=ease((t-.9)/.8); away=ease((t-2.1)/1.1); S=B.SK
    c.save(); c.translate(470,700); c.scale(3.6,3.6); N.arm(c,(-190,70),(-110,40),(-40,16),(70,62,54),seed=88,rl=False); fill(c,[(-14,-30),(66,-42),(74,14),(-8,26)],C('#b8402f'),.25); fill(c,[(66,-42),(80,-38),(84,-30),(76,-18),(84,-6),(74,14)],C('#e07a60'),.3); c.set_source_rgba(*C('#f3dcae')); c.save(); c.rotate(-.12); c.rectangle(-4,-20,60,20); c.fill(); text(c,'BISCUITS',-1,-6,12.5,C('#5a1f18'),font='Special Elite'); c.restore(); N.hand(c,-34,8,-.05,1.05,'rest'); c.restore()
    bx,by=770+(0 if away<=0 else 760*away),640-250*away
    def bis(x,y):
        c.save(); c.translate(x,y); c.rotate(-.15); c.arc(0,0,66,0,TAU); c.set_source(cairo.LinearGradient(-60,-60,60,60)); q=lin(-60,-60,60,60,[(0,C('#f3c987')),(.6,C('#d79a52')),(1,C('#8f5a2a'))]); c.set_source(q); c.fill()
        for i in range(18): a=i/18*TAU; c.arc(math.cos(a)*64,math.sin(a)*64,6.5,0,TAU); c.set_source_rgba(*C('#c98a45')); c.fill()
        for a in range(8): c.arc(math.cos(a*.785)*34,math.sin(a*.785)*34,4,0,TAU); c.set_source_rgba(*C('#7a4a22')); c.fill()
        c.restore()
    bis(bx,by)
    fx=(1-g)*620+(bx-770); fy=(by-640)-(1-g)*70+math.sin(t*22)*2.2*(g<1)
    for i,P in enumerate(([(1720,250),(1300,330),(1010,470),(845,588)],[(1760,560),(1360,720),(1060,760),(850,700)])):
        P=[(x+fx,y+fy+(-16 if i==0 else 16)*(1-g)) for x,y in P]; taper(c,P,S[2],250,84); taper(c,[(x-5,y-26+i*8) for x,y in P],(*S[4][:3],.38),90,30); taper(c,[(x+5,y+38) for x,y in P[1:]],(*S[0][:3],.3),60,16); ex,ey=P[-1]; c.arc(ex,ey,42,0,TAU); c.set_source_rgba(*S[2]); c.fill(); c.save(); c.translate(ex-10,ey-(12 if i==0 else -12)); c.rotate(.5 if i==0 else -.4); c.scale(1.35,.8); c.arc(0,0,23,0,TAU); c.set_source_rgba(*C('#efd3b6',.85)); c.fill(); c.restore()
    s=cached('bff',lambda q:fur(q,[(330,20),(740,-10),(760,960),(350,930),(290,460)],lambda x,y:math.pi+(y-460)*.0006,lambda x,y:.62-y/1500,B.FUR,1600,(90,190),(7,15),8,edge=.5),760,960); c.set_source_surface(s,1190+fx,40+fy); c.paint()
def phone(c,t,d,done=9):
    def bg(q):
        q.set_source(lin(0,0,0,1080,[(0,C('#1b1a3a')),(1,C('#7a3f5e'))])); q.paint(); r=np.random.default_rng(4)
        for i in range(34): rad(q,r.uniform(0,1920),r.uniform(0,1080),r.uniform(30,130),[(0,(*C(('#ffb27a','#c97a9a','#6a5aa8')[i%3])[:3],.22)),(.8,(*C('#ffb27a')[:3],.13)),(1,C('#ffb27a',0))])
    c.set_source_surface(cached('phb',bg),0,0); c.paint(); on=t<done; sh=math.sin(t*70)*3*(on and (t%1.5)<.95); c.translate(960+sh,560); z=1.0+.05*t/d; c.scale(z,z); c.rotate(-.05)
    c.save(); c.scale(5.2,5.2); N.arm(c,(-60,190),(-34,130),(-8,96),(66,60,52),seed=91,rl=False); taper(c,[(-30,96),(-46,50),(-40,8)],N.SKN[2],30,17); c.restore()
    fill(c,[(-190,-370),(190,-370),(196,380),(-196,380)],C('#0b0a12'),.12); c.set_source(lin(0,-350,0,360,[(0,C('#25406b')),(1,C('#8a4a6a'))]) if on else lin(0,-350,0,360,[(0,C('#15203a')),(1,C('#33233c'))])); c.rectangle(-172,-346,344,700); c.fill()
    c.save(); c.rectangle(-172,-346,344,700); c.clip(); text(c,'CAMPSITE',0,-190,70,C('#fff6e2'),font='Anton',center=True); text(c,'payphone' if on else 'missed call',0,-136,36,C('#fff6e2') if on else C('#ff9a80'),center=True)
    s=.95+.07*math.sin(t*9)*on; c.save(); c.translate(0,20); 
    if on: [ (c.set_source_rgba(1,.9,.7,.20*(1-((t*.9+k/3)%1))),c.arc(0,0,80+90*((t*.9+k/3)%1),0,TAU),c.fill()) for k in range(3)]
    c.scale(s,s); c.arc(0,0,82,0,TAU); c.set_source_rgba(*C('#6a3a2a')); c.fill(); footprint(c,0,4,.15,1.1,1,C('#ffd9a0')); c.restore()
    for q,k in ((-1,'#d9483a'),(1,'#4fae6a')): c.arc(q*92,250,46,0,TAU); c.set_source_rgba(*C(k,1 if on else .35)); c.fill()
    c.restore(); c.save(); c.scale(5.2,5.2)
    for i in range(4): y=-6+i*17; taper(c,[(37,y+4),(30,y+2),(24,y)],mix(N.SKN[3],N.SKN[1],i*.18),14,12); c.arc(24,y,5.6,0,TAU); c.set_source_rgba(*mix(N.SKN[3],N.SKN[1],i*.18)); c.fill()
    taper(c,[(-44,30),(-37,0),(-29,-20)],N.SKN[3],17,12); c.arc(-29,-20,5.6,0,TAU); c.set_source_rgba(*N.SKN[3]); c.fill(); c.restore()
