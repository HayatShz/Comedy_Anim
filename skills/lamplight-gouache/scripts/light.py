"""Light, shadow and colour for Lamplight Gouache.

Painted parts are flat pictures. part() gives them volume: it inflates the silhouette into a rounded height map, adds
hand-placed bumps (cheekbone, brow, knuckle) and the ridges of the brush strokes, then lights that surface with the scene's look:
  key (lamp, warm)  ambient (cool)  rim (window behind, cold)  bounce (floor, dull red)  skin glow at the shadow edge
It also drops a cast shadow on whatever is already painted beneath. All of this happens once per camera, inside a cached layer.

    use('hut_night')
    part(c, N.torso, r=95)
    part(c, N.hijab, r=70, cast=(26,14,.6))            # length, softness, strength, in set units
    part(c, N.face,  r=60, skin=1, inset=(12,9,.7), bumps=[(646,474,20,16,5)])
"""
import math, numpy as np, cv2, cairo
from art import *

# ------------------------------------------------------------------------------ looks: one per place and time of day
# key=(x,y,height) in set units, colours are RGB multipliers around 1. grade: (shadow tint, highlight tint, contrast, saturation, exposure)
LOOKS = dict(
 hut_night=dict(key=(940,170,250), keycol=(.90,.76,.55), reach=980, amb=(.55,.53,.68), rim=(-.25,-.75), rimcol=(.20,.42,.52), bounce=(.16,.06,.07), shadow='#0b0714',
    grade=((.006,.014,.034),(.022,.010,-.020),.12,1.02,1.03), bloom=.34, wall=(1.,1.)),
 hut_low  =dict(key=(940,420,200), keycol=(1.02,.74,.46), reach=800, amb=(.46,.43,.62), rim=(-.25,-.75), rimcol=(.16,.36,.50), bounce=(.30,.12,.08), shadow='#08050f',
    grade=((.012,.010,.050),(.050,.014,-.045),.26,1.04,.98), bloom=.40),
 dawn     =dict(key=(1500,240,700), keycol=(1.10,1.00,.78), reach=4000, amb=(.62,.72,.76), rim=(.7,-.5), rimcol=(.44,.40,.24), bounce=(.05,.10,.08), shadow='#0d2226',
    grade=((-.010,.020,.028),(.030,.022,-.020),.12,1.04,1.02), bloom=.30),
 dusk     =dict(key=(300,560,500), keycol=(1.02,.80,.70), reach=4000, amb=(.52,.46,.76), rim=(-.8,-.2), rimcol=(.46,.24,.14), bounce=(.10,.04,.14), shadow='#0c0820',
    grade=((.018,.000,.050),(.045,.008,-.010),.16,1.02,1.0), bloom=.34),
 paper    =dict(key=(500,-300,1600), keycol=(1.03,1.00,.94), reach=9000, amb=(.78,.78,.80), rim=(0,-1), rimcol=(0,0,0), bounce=(0,0,0), shadow='#2a1c14',
    grade=((.012,.006,.000),(.012,.004,-.014),.08,1.0,1.0), bloom=.10),
 memory   =dict(key=(900,100,900), keycol=(1.08,.98,.82), reach=4000, amb=(.72,.66,.72), rim=(.4,-.8), rimcol=(.30,.22,.16), bounce=(.10,.06,.06), shadow='#2b1a2c',
    grade=((.040,.022,.040),(.030,.016,-.010),-.04,.86,1.03), bloom=.44),
)
NOW = dict(LOOKS['hut_night'], name='hut_night')
def use(name):
    """choose the look that following part() calls are lit by"""
    NOW.clear(); NOW.update(LOOKS[name], name=name)

# ------------------------------------------------------------------------------ form
def relight(a, mat, org, r, bump, amt, skin, bumps, look, fade=None):
    """a: premultiplied BGRA crop, changed in place. mat: set->device matrix. org: crop corner in device pixels"""
    al = a[..., 3].astype('f4')/255; s = math.hypot(mat.xx, mat.yx); R = max(2., r*s); h, w = al.shape
    d = cv2.distanceTransform((al > .45).astype('u1'), cv2.DIST_L2, 5); q = np.minimum(d/R, 1); H = R*.72*np.sqrt(q*(2-q)); H = cv2.GaussianBlur(H, (0, 0), max(1., R*.13))
    x = np.arange(w, dtype='f4')+org[0]; y = (np.arange(h, dtype='f4')+org[1])[:, None]
    for bx, by, rx, ry, k in bumps: X, Y = mat.transform_point(bx, by); H += k*s*np.exp(-((x-X)/(rx*s))**2-((y-Y)/(ry*s))**2)
    if bump:                                                   # raised paint: strokes and hairs catch the light
        lum = a[..., :3].astype('f4').mean(2)/255/np.maximum(al, .05); H += bump*s*9*(lum-cv2.GaussianBlur(lum, (0, 0), 3.2*s))
    gx, gy = cv2.Sobel(H, cv2.CV_32F, 1, 0, scale=.125), cv2.Sobel(H, cv2.CV_32F, 0, 1, scale=.125)
    if fade: (ax, ay), (bx, by) = mat.transform_point(*fade[:2]), mat.transform_point(*fade[2:]); ex, ey = bx-ax, by-ay; f = np.clip(((x-ax)*ex+(y-ay)*ey)/(ex*ex+ey*ey), 0, 1); f = f*f*(3-2*f); gx, gy = gx*f, gy*f
    nz = 1/np.sqrt(1+gx*gx+gy*gy); nx, ny = -gx*nz, -gy*nz
    kx, ky, kz = look['key']; LX, LY = mat.transform_point(kx, ky); dx, dy, dz = LX-x, LY-y, kz*s; D = np.sqrt(dx*dx+dy*dy+dz*dz); ndl = (nx*dx+ny*dy+nz*dz)/D
    dif = np.clip((ndl+.28)/1.28, 0, 1)**1.25; fall = 1.12/(1+(D/s/look['reach'])**2); k = dif*fall
    up = np.clip(ny, 0, 1); edge = (1-nz)**1.5; rx_, ry_ = look['rim']; rim = edge*np.clip(nx*rx_+ny*ry_, 0, 1)*2.2
    warm = edge*np.clip(ndl, 0, 1)*1.5                           # thin hot line where the form turns toward the lamp
    glow = skin*np.exp(-((ndl-.22)/.17)**2)*(.35+.65*fall)       # light passing through skin just before the shadow
    out_ = a[..., :3].astype('f4')
    for c, i in ((0, 2), (1, 1), (2, 0)):                        # RGB index c is BGR channel i
        F = look['amb'][c]+look['keycol'][c]*k*.95+look['bounce'][c]*up; F = 1+(F-1)*amt
        out_[..., i] = out_[..., i]*F+al*255*amt*(look['rimcol'][c]*rim*.42+look['keycol'][c]*warm*.16+(.050, .010, .0)[c]*glow)
    top = al[..., None]*255; v = out_/np.maximum(top, 1); m = v.max(2, keepdims=True); v *= np.where(m > .70, .70+.29*(1-np.exp(-(m-.70)/.45)), m)/np.maximum(m, 1e-4)      # soft shoulder on brightness only: lights glow and keep their colour
    a[..., :3] = np.minimum(v*top, top).clip(0, 255).astype('u1')
def _crop(a, pad=4):
    m = a[..., 3] > 0; ys = np.flatnonzero(m.any(1)); xs = np.flatnonzero(m.any(0))
    if not len(ys): return None
    return max(0, ys[0]-pad), min(a.shape[0], ys[-1]+pad), max(0, xs[0]-pad), min(a.shape[1], xs[-1]+pad)
def _tint(al, col, k): c = C(col); z = np.zeros(al.shape+(4,), 'u1'); v = al*k; [z.__setitem__((..., i), (v*c[2-i]*255).clip(0, 255).astype('u1')) for i in range(3)]; z[..., 3] = (v*255).clip(0, 255).astype('u1'); return z
def _blit(c, z, x, y, op=None):
    z = np.ascontiguousarray(z); s = cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, z.shape[1], z.shape[0], z.strides[0]); c.save(); c.identity_matrix(); c.set_source_surface(s, int(x), int(y))
    if op is not None: c.set_operator(op)
    c.paint(); c.restore()
def part(c, fn, r=60, bump=.5, amt=.85, skin=0, bumps=(), cast=None, inset=None, fade=None):
    """paint fn, light it, and place it. r = how far in from the edge the form keeps curving (big = round, small = slab).
    cast=(length, softness, strength): shadow thrown away from the lamp onto paint already in this layer.
    inset=(length, softness, strength): shadow falling INTO the part from its own border (face inside a hood, eye socket, sleeve mouth).
    fade=(x0,y0,x1,y1): flat at the first point, fully rounded at the second. Melts a sleeve or limb into the body where they join."""
    t = c.get_target(); im, q = surf(t.get_width(), t.get_height()); m = c.get_matrix(); q.set_matrix(m); fn(q); a = arr(im); b = _crop(a)
    if b is None: return
    y0, y1, x0, x1 = b; a = a[y0:y1, x0:x1].copy(); s = math.hypot(m.xx, m.yx); look = NOW; kx, ky, _ = look['key']; LX, LY = m.transform_point(kx, ky)
    vx, vy = (x0+x1)/2-LX, (y0+y1)/2-LY; d = math.hypot(vx, vy)+1e-6; vx, vy = vx/d, vy/d
    relight(a, m, (x0, y0), r, bump, amt, skin, bumps, look, fade)
    al = a[..., 3].astype('f4')/255
    if inset:
        L, S, K = inset; M = np.float32([[1, 0, vx*L*s], [0, 1, vy*L*s]]); hole = cv2.warpAffine(1-al, M, al.shape[::-1], borderValue=1); hole = cv2.GaussianBlur(hole, (0, 0), max(.6, S*s)); g = C(look['shadow'])
        for i in range(3): a[..., i] = (a[..., i]*(1-hole*K)+al*255*g[2-i]*hole*K*.5).clip(0, 255).astype('u1')
        a[..., :3] = np.minimum(a[..., :3], a[..., 3:4])
    if cast:
        L, S, K = cast; p = int((L+S*3)*s)+2; z = np.pad(al, p); z = cv2.warpAffine(z, np.float32([[1, 0, vx*L*s], [0, 1, vy*L*s]]), z.shape[::-1]); tight = cv2.GaussianBlur(z, (0, 0), max(.6, S*s*.35)); z = cv2.GaussianBlur(z, (0, 0), max(.6, S*s))
        _blit(c, _tint(z*.65+tight*.35, look['shadow'], K), x0-p, y0-p, cairo.OPERATOR_ATOP)
    _blit(c, a, x0, y0)

# ------------------------------------------------------------------------------ shadows between people and the room
def silhouette(c, fn, dx=0, dy=0, sx=1, sy=1, about=(0, 0), shear=0, k=.6, col=None):
    """fill the shape of fn with shadow colour, moved, stretched or laid down on a floor. Put it in a blurred layer behind the figure."""
    t = c.get_target(); im, q = surf(t.get_width(), t.get_height()); q.set_matrix(c.get_matrix()); q.translate(about[0]+dx, about[1]+dy); q.transform(cairo.Matrix(sx, 0, shear, sy, 0, 0)); q.translate(-about[0], -about[1]); fn(q)
    _blit(c, _tint(arr(im)[..., 3].astype('f4')/255, col or NOW['shadow'], k), 0, 0)
def contact(c, x, y, w, k=.75, flat=.13):
    """where weight meets ground: a tight dark core inside a wide soft one. Every object that touches something needs this."""
    g = C(NOW['shadow'])[:3]; rad(c, x, y, w, [(0, (*g, k*.62)), (.45, (*g, k*.34)), (1, (*g, 0))], flat); rad(c, x, y, w*.62, [(0, (*g, k)), (.6, (*g, k*.6)), (1, (*g, 0))], flat*.55)
def occlude(c, P, w=16, k=.5):
    """soft dark line where two surfaces press together (arm on chest, chin on collar, mug on crate)"""
    g = C(NOW['shadow'])[:3]
    for i in range(6): line(c, P, (*g, k/6), 2+(i+1)*w/3)

# ------------------------------------------------------------------------------ colour
def hue_ramp(base, warm='#ffd79a', cool='#2a1238', n=5, spread=.72):
    """five-step paint ramp from one colour. Darks slide toward cool, lights toward warm: never just darker or lighter."""
    b = C(base); o = []
    for i in range(n):
        t = i/(n-1)*2-1; k = mix(b, C(cool), -t*spread) if t < 0 else mix(b, C(warm), t*spread*.72); m = max(k[:3]); avg = sum(k[:3])/3; e = 1.12 if abs(t) < .6 else 1.0
        o.append(tuple(max(0, min(1, avg+(v-avg)*e)) for v in k[:3])+(1,))
    return o
_lut = {}
def grade(im, look):
    """film finish: cool shadows, warm lights, gentle contrast, saturation. im BGR uint8"""
    n = look['name']
    if n not in _lut:
        sh, hi, con, sat, ex = look['grade']; x = np.linspace(0, 1, 256); y = np.clip(x*ex, 0, 1); y = y+con*(y*y*(3-2*y)-y); L = np.zeros((1, 256, 3), 'u1')
        for c, i in ((0, 2), (1, 1), (2, 0)): L[0, :, i] = np.clip((y+sh[c]*(1-y)**2*(y*6).clip(0, 1)+hi[c]*y**1.5)*255, 0, 255)
        g = np.array([.114, .587, .299]); _lut[n] = (L, (np.eye(3)*sat+(1-sat)*np.repeat(g[None], 3, 0)).astype('f4'))
    L, M = _lut[n]; return cv2.LUT(cv2.transform(im, M), L)
def bloom(im, k):
    """glow only from what is already bright, slightly orange like old film"""
    s = cv2.resize(im, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); g = cv2.max(cv2.max(s[..., 0], s[..., 1]), s[..., 2]); m = cv2.LUT(g, (np.clip((np.arange(256)-150)/90, 0, 1)*255).astype('u1')); s = cv2.multiply(s, cv2.merge([m]*3), scale=1/255)
    b = cv2.addWeighted(cv2.GaussianBlur(s, (0, 0), 5), .55, cv2.GaussianBlur(s, (0, 0), 24), .75, 0); b = cv2.multiply(b, (.72, .90, 1.08, 0)); return cv2.addWeighted(im, 1, cv2.resize(b, im.shape[1::-1]), k, 0)
