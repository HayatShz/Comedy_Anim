import cairo,numpy as np,math
TAU=math.tau
def C(h,a=1):
    h=h.lstrip('#'); return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def mix(a,b,t):
    t=max(0,min(1,t)); return tuple(x+(y-x)*t for x,y in zip(a,b))
def ramp(st,t):
    t=max(0,min(1,t))*(len(st)-1); i=min(int(t),len(st)-2); return mix(st[i],st[i+1],t-i)
def surf(w,h): 
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(w),int(h)); return s,cairo.Context(s)
def arr(s): s.flush(); return np.ndarray((s.get_height(),s.get_width(),4),np.uint8,s.get_data(),strides=(s.get_stride(),4,1))
def smooth(c,P,closed=True,t=.5,move=True):
    n=len(P)
    if move: c.move_to(*P[0])
    for i in range(n if closed else n-1):
        g=(lambda j:P[j%n]) if closed else (lambda j:P[max(0,min(n-1,j))])
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2); k=t/3
        c.curve_to(p1[0]+(p2[0]-p0[0])*k/2,p1[1]+(p2[1]-p0[1])*k/2,p2[0]-(p3[0]-p1[0])*k/2,p2[1]-(p3[1]-p1[1])*k/2,p2[0],p2[1])
    if closed: c.close_path()
def fill(c,P,col,t=1.0):
    smooth(c,P,True,t); c.set_source_rgba(*col); c.fill()
def line(c,P,col,w,t=1.0):
    smooth(c,P,False,t); c.set_source_rgba(*col); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def taper(c,P,col,w0,w1=0,t=1.0,mid=None):
    """brush line with changing width"""
    P=np.array(P,float); n=len(P); T=np.linspace(0,n-1,max(8,n*7)); Q=[]
    for u in T:
        i=min(int(u),n-2); f=u-i; p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
        Q.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    Q=np.array(Q); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; N=np.c_[-d[:,1],d[:,0]]
    s=np.linspace(0,1,len(Q))
    w=(w0+(w1-w0)*s) if mid is None else np.where(s<.5,w0+(mid-w0)*np.sin(s*math.pi),w1+(mid-w1)*np.sin(s*math.pi))
    L=Q+N*w[:,None]/2; R=Q-N*w[:,None]/2
    c.move_to(*L[0]); [c.line_to(*p) for p in L[1:]]; [c.line_to(*p) for p in R[::-1]]; c.close_path(); c.set_source_rgba(*col); c.fill()
def rad(c,x,y,r,st,sy=1):
    g=cairo.RadialGradient(0,0,0,0,0,r); [g.add_color_stop_rgba(o,*k) for o,k in st]
    c.save(); c.translate(x,y); c.scale(1,sy); c.set_source(g); c.arc(0,0,r,0,TAU); c.fill(); c.restore()
def lin(x0,y0,x1,y1,st):
    g=cairo.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(o,*k) for o,k in st]; return g
def gouache(c,P,cols,seed=0,n=260,ln=70,w=16,ang=.6,light=None,al=.16,t=1.0):
    """clip to shape and lay dry brush strokes; cols=[dark..light]; light(x,y)->0..1"""
    r=np.random.default_rng(seed); A=np.array(P); x0,y0=A.min(0); x1,y1=A.max(0)
    c.save(); smooth(c,P,True,t); c.clip(); c.set_source_rgba(*ramp(cols,.5)); c.paint()
    for i in range(n):
        x,y=r.uniform(x0-20,x1+20),r.uniform(y0-20,y1+20); v=(light(x,y) if light else .5)+r.normal(0,.1); a=ang+r.normal(0,.25)
        l=ln*r.uniform(.5,1.4); k=ramp(cols,v); c.set_source_rgba(k[0],k[1],k[2],al*r.uniform(.6,2.2)); c.set_line_width(w*r.uniform(.4,1.6)); c.set_line_cap(1)
        dx,dy=math.cos(a)*l/2,math.sin(a)*l/2; b=r.normal(0,8); c.move_to(x-dx,y-dy); c.curve_to(x-dx/3+b,y-dy/3-b,x+dx/3+b,y+dy/3-b,x+dx,y+dy); c.stroke()
    c.restore()
def inside(P,x,y):
    P=np.asarray(P); j=np.roll(P,1,0); r=np.zeros(len(x),bool)
    for (x1,y1),(x2,y2) in zip(P,j):
        k=((y1>y)!=(y2>y)); r^=k&(x<(x2-x1)*(y-y1)/((y2-y1) or 1e-9)+x1)
    return r
def dense(P,k=8):
    P=np.array(P,float); n=len(P); o=[]
    for i in range(n):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        for f in np.linspace(0,1,k,endpoint=False): o.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    return np.array(o)
def fur(c,P,flow,light,cols,n,ln=(18,40),w=(1.6,4),seed=1,pad=4,al=.95,edge=.35):
    """hair by hair, bottom up so upper hair overlaps lower"""
    r=np.random.default_rng(seed); D=dense(P); x0,y0=D.min(0); x1,y1=D.max(0)
    x=r.uniform(x0,x1,n*3); y=r.uniform(y0,y1,n*3); k=inside(D,x,y); x,y=x[k][:n],y[k][:n]
    m=int(n*edge); i=r.integers(0,len(D),m); x=np.r_[x,D[i,0]+r.normal(0,pad,m)]; y=np.r_[y,D[i,1]+r.normal(0,pad,m)]
    o=np.argsort(-y+r.normal(0,14,len(y)))
    for j in o:
        X,Y=x[j],y[j]; a=flow(X,Y)+r.normal(0,.2); l=r.uniform(*ln); W=r.uniform(*w); v=light(X,Y)+r.normal(0,.13)
        dx,dy=math.cos(a),math.sin(a); b=r.normal(0,.22)*l; k=ramp(cols,v)
        ex,ey=X+dx*l,Y+dy*l; mx,my=X+dx*l*.5-dy*b,Y+dy*l*.5+dx*b; nx,ny=-dy*W/2,dx*W/2
        c.move_to(X+nx,Y+ny); c.curve_to(mx+nx,my+ny,mx+nx*.7,my+ny*.7,ex,ey); c.curve_to(mx-nx*.7,my-ny*.7,mx-nx,my-ny,X-nx,Y-ny); c.close_path()
        c.set_source_rgba(k[0],k[1],k[2],al); c.fill()
