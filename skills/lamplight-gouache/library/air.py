"""The space between things: light cones, dust, steam, pools of light, mist. Draw after the set, some behind people and some in front."""
from art import *
def _add(c, fn): c.save(); c.set_operator(cairo.OPERATOR_ADD); fn(); c.restore()
def beam(c, x, y, w0, w1, h, col='#ffb866', a=.20):
    """visible cone under a lamp. Three nested cones make the soft edge. Cache it."""
    def go():
        for q, k in ((1.0, .30), (.80, .33), (.58, .37)):
            K = C(col); c.set_source(lin(0, y, 0, y+h, [(0, (*K[:3], a*k*1.4)), (.35, (*K[:3], a*k*.62)), (1, (*K[:3], 0))])); c.move_to(x-w0*q, y); c.line_to(x+w0*q, y); c.line_to(x+w1*q, y+h); c.line_to(x-w1*q, y+h); c.close_path(); c.fill()
    _add(c, go)
def pool(c, x, y, rx, ry, col='#ff9f4a', a=.22):
    """light landing on a floor, wall or table"""
    K = C(col); _add(c, lambda: rad(c, x, y, rx, [(0, (*K[:3], a)), (.5, (*K[:3], a*.45)), (1, (*K[:3], 0))], ry/rx))
def motes(c, t, x, y, w0, w1, h, n=34, seed=3, col='#ffdca0', a=.55):
    """dust in the beam: slow rise, sideways drift, twinkle as each speck turns"""
    r = np.random.default_rng(seed); K = C(col)
    for i in range(n):
        u, v, s, ph, sp = r.uniform(-1, 1), r.uniform(0, 1), r.uniform(.9, 2.8), r.uniform(0, TAU), r.uniform(.006, .022); v = (v-t*sp) % 1; wd = w0+(w1-w0)*v; X = x+u*wd*.85+math.sin(t*.35+ph)*13; Y = y+v*h; q = a*(.35+.65*max(0, math.sin(t*(.6+sp*30)+ph))**2)*math.sin(v*math.pi)**.6; rad(c, X, Y, s*2.1, [(0, (*K[:3], q)), (.3, (*K[:3], q*.55)), (1, (*K[:3], 0))])
def steam(c, x, y, t, h=78, a=.17, seed=0):
    """two ribbons that widen, slow and vanish; never loops visibly"""
    for k in (0, 1):
        for j in range(5): u = ((t*.16+j/5+k*.1) % 1); X = x+math.sin(u*5.2+t*.8+k*2+j)*7*u+k*5-2; rad(c, X, y-u*h, 5+15*u, [(0, C('#fff0da', a*math.sin(u*math.pi)*.62)), (1, C('#fff0da', 0))], 1.5)
def corners(c, x0, y0, w, h, col='#0a0615', k=.72):
    """rooms fall dark away from the lamp. Warm middle, plum edges."""
    K = C(col); g = cairo.RadialGradient(x0+w/2, y0+h*.36, w*.14, x0+w/2, y0+h*.42, w*.62); [g.add_color_stop_rgba(o, *K[:3], v*k) for o, v in ((0, 0), (.45, .20), (.8, .68), (1, 1))]; c.set_source(g); c.rectangle(x0-200, y0-200, w+400, h+400); c.fill()
def shaft(c, P, col='#8fc6d0', a=.10): K = C(col); y0, y1 = P[0][1], P[2][1]; c.save(); c.set_operator(cairo.OPERATOR_ADD); c.set_source(lin(P[0][0], y0, P[2][0], y1, [(0, (*K[:3], a)), (1, (*K[:3], 0))])); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill(); c.restore()
