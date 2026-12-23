"""EXAMPLE OF A NEW CHARACTER: an old lighthouse keeper, facing left, head centre about (1296,455).
Written to show the recipe: outline points -> gouache -> folds -> part() for volume and cast shadow -> live face."""
from art import *
import noura as N
from light import part, occlude
SKIN=[C('#4b2a24'),C('#8f5a47'),C('#c98d70'),C('#e6b394'),C('#f8d5b4')]           # dark..light, always five
WOOL=[C('#0f1a26'),C('#1c3244'),C('#2f5266'),C('#4d7b8d'),C('#8fb3b8')]
OIL =[C('#2a1508'),C('#6b3a10'),C('#ad6a17'),C('#dd9a2c'),C('#f8cd6c')]
WHITE=[C('#4a4650'),C('#8a8488'),C('#bdb4ae'),C('#e4dbcd'),C('#fffaf0')]
LAMP=(940,160)
def lit(cx,cy,rx,ry,base=.42,g=.62):                                              # brightness of a rounded form lit by the lamp
    def f(x,y):
        nx,ny=(x-cx)/rx,(y-cy)/ry; nz=math.sqrt(max(0,1-nx*nx-ny*ny)); lx,ly=LAMP[0]-x,LAMP[1]-y; d=math.hypot(lx,ly)+1; return base-.12+g*((lx/d*nx+ly/d*ny)*.8+nz*.32)
    return f
COAT=[(1200,640),(1150,700),(1130,800),(1126,930),(1300,960),(1500,930),(1504,800),(1480,700),(1420,636),(1310,610)]
FACE=[(1246,398),(1290,382),(1336,392),(1356,430),(1354,486),(1336,530),(1296,548),(1258,532),(1240,490),(1236,440)]
HAT =[(1228,414),(1230,360),(1262,318),(1310,308),(1352,326),(1374,372),(1372,416),(1300,398)]
CUFF=[(1222,392),(1300,374),(1380,394),(1382,426),(1300,408),(1222,424)]
BEARD=[(1240,498),(1262,512),(1296,508),(1332,510),(1358,478),(1366,540),(1346,610),(1306,650),(1266,620),(1242,560)]
def coat(c):
    gouache(c,COAT,OIL,71,900,110,16,1.35,lit(1310,780,200,190),.16)
    N.folds(c,[([(1290,660),(1276,760),(1286,930)],1.2),([(1200,700),(1190,790),(1200,900)],.9),([(1420,690),(1440,790),(1424,910)],.9)],OIL[0],OIL[4],6); N.rim(c,[(1200,642),(1152,700),(1132,800)],C('#ffe2a0'),4,.6)
    for y in (730,800,870): rad(c,1262,y,8,[(0,C('#fff0c0')),(.5,C('#c98b34')),(1,C('#4a2a10'))])
SLEEVES=(([(1448,690),(1502,740),(1506,840),(1440,892),(1330,900),(1300,862),(1330,830),(1410,820),(1430,770)],77,.34),([(1172,690),(1128,740),(1122,840),(1170,892),(1270,900),(1300,862),(1276,830),(1206,820),(1190,770)],78,.50))
def sleeve(c,P,sd,b): gouache(c,P,OIL,sd,340,70,12,.5,lit(sum(x for x,_ in P)/9,810,120,120,b,.6),.18)
def body(c):
    part(c,coat,r=110,bump=.5)
    for a,f in zip(SLEEVES,((1462,680,1474,766),(1158,680,1146,766))): part(c,lambda q:sleeve(q,*a),r=36,bump=.5,cast=(14,10,.5),fade=f)
    part(c,lambda q:N.hand(q,1322,866,3.0,1.15,'rest',-1),r=12,skin=.8,bump=.2,cast=(10,6,.6)); part(c,lambda q:N.hand(q,1284,872,.12,1.15),r=12,skin=.8,bump=.2,cast=(8,5,.55))
def head(c):
    part(c,lambda q:gouache(q,[(1250,520),(1350,520),(1372,640),(1300,668),(1232,640)],WOOL,72,260,60,10,.1,lit(1300,590,90,90),.2),r=36,bump=.7,cast=(18,12,.55))      # roll-neck
    part(c,lambda q:gouache(q,FACE,SKIN,73,420,34,8,1.2,lit(1296,460,80,100,.54,.6),.15),r=44,bump=.25,skin=1,cast=(16,10,.5),bumps=[(1258,478,20,15,5),(1326,480,19,15,4.5),(1315,447,17,11,-5),(1266,446,16,10,-5),(1296,414,34,12,4),(1287,470,8,26,5)])
    part(c,lambda q:fur(q,BEARD,lambda x,y:math.pi/2-(x-1300)*.006,lit(1300,560,90,100,.60,.5),WHITE,1500,(16,40),(1.4,3.6),74,edge=.3),r=52,bump=.7,cast=(16,12,.55))
    part(c,lambda q:gouache(q,HAT,WOOL,75,500,46,9,1.4,lit(1300,380,90,90,.46,.62),.18),r=60,bump=.9,cast=(16,9,.6)); part(c,lambda q:(gouache(q,CUFF,WOOL,76,260,24,9,1.57,lit(1300,400,95,60,.52,.6),.25),N.rim(q,[(1232,356),(1262,318),(1308,308)],C('#ffd9a0'),3,.5)),r=16,bump=.9,cast=(14,8,.65))
def live(c,p):
    """Noura's face rig, mirrored and repainted; poses keep film directions (look -1 = screen left)."""
    q=dict(p); lx,ly=q.get('look',(0,0)); q['look']=(-lx,ly); q['turn']=-q.get('turn',0); c.save(); c.translate(1296,455); c.scale(-1.0,1.0); c.translate(-604,-455); N.live(c,q,SKIN,'#cfc6bd',False,('#a8604f','#74382f'),('#4a6a78','#b9d6d2')); c.restore()
    r=np.random.default_rng(5); T=p.get('turn',0)*5; m=p.get('mo',0)*2                 # moustache sits over the top lip and lifts when he speaks
    for i in range(110): u=r.uniform(-1,1); x=1287+T+u*27; y=499-m-(1-u*u)*3; taper(c,[(x,y),(x+u*5,y+6),(x+u*11,y+11+abs(u)*6)],ramp(WHITE,.78-.25*(u>0)*u+r.normal(0,.09)),2.6,.4)
