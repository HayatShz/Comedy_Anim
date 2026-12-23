"""Lamplight Gouache film engine.
Turns a shot list + voice timing into frames. Everything still is painted once per camera and cached;
only faces, breath, rain and light are redrawn each frame. That is what makes hair-by-hair art affordable.

    film = Film(lines, shots, cast, cams, draw, timing='vo/timing.json', lamp=(940,160))
    img  = film.frame(120)          # uint8 BGR
"""
import json, math, os, re, subprocess
import numpy as np, cv2, cairo
from art import *
import light
from light import part, silhouette, contact, occlude, hue_ramp
cv2.setNumThreads(1)          # render.py runs several processes; nested threads slow it down
PAD = 90                      # spare pixels around cached layers so camera drift never shows an edge
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'\[.*?\]', '', s)).strip()      # strips [acting tags]
ease = lambda t: (lambda x: x*x*(3-2*x))(max(0, min(1, t)))
out = lambda t: 1-(1-max(0, min(1, t)))**3

# ---- shot-list helpers -------------------------------------------------------------------------
def H(sec, shot, key=None, **act): return ('H', sec, shot, act, key)     # hold (silence)
def L(id, shot, key=None, **act): return ('L', id, shot, act, key)       # spoken line
def T(title): return ('T', title)                                        # scene title / marker
# shot is a name, or a split: [('NC', .4), ('BC', 1)] = 40 % on NC, then cut to BC

def fake_timing(text, slow=1.0, fps=24):
    """stand-in timing so a film can be planned and previewed before voices exist"""
    n = len(text.split()); d = (n/2.4 + .35 + .35*text.count('...') + .3*text.count('. '))*slow; k = int(d*fps); i = np.arange(k)
    env = np.clip(np.minimum(i/3, (k-i)/4), 0, 1); r = np.random.default_rng(len(text))
    return dict(dur=d, mo=list(np.clip(.5+.5*np.sin(i*1.7+r.uniform(0, 6)), 0, 1)*env*.75), mw=list(np.sin(i*.9)*.5), mr=list(np.clip(np.sin(i*.6), 0, 1)*.5))

def spring(x, fps, hz, damp):
    """second-order follow. damp 1 = no overshoot, .7 = human weight, .35 = cloth and hair"""
    w = TAU*hz; y, v = float(x[0]), 0.; o = np.empty(len(x)); h = 1/fps/4
    for i, q in enumerate(x):
        for _ in range(4): v += (w*w*(q-y)-2*damp*w*v)*h; y += v*h
        o[i] = y
    return o

class Film:
    def __init__(s, lines, shots, cast, cams, draw, timing=None, fps=24, size=(1920, 1080), lamp=None, gaps=(.12, .25, .34), looks='hut_night', fade_in=1.2):
        """lines [(id, who, text)], shots from H/L/T, cast {who: dict(rest=pose, tau=.14, talk=dict(nod,browu), seed=n, hook=fn, still=(keys))}
        looks: one name from light.LOOKS, or {shot: name, 'default': name}
        cams {shot: dict(c=(cx,cy), z=zoom, push=per_second, dof=blur, lamp=True)}, draw {shot: fn(film, ctx, t, take)}
        gaps = pause before a line: after a hold / same speaker / other speaker"""
        s.FPS, (s.W, s.H), s.lamp, s.cams, s.draw, s.cast, s.fade = fps, size, lamp, cams, draw, cast, fade_in; s.looks = looks if isinstance(looks, dict) else dict(default=looks)
        s.text = {i: (w, clean(x)) for i, w, x in lines}
        real = json.load(open(timing)) if timing and os.path.exists(timing) else {}
        s.fake = [i for i in s.text if i not in real]
        s.tm = {i: real.get(i) or fake_timing(s.text[i][1], cast[s.text[i][0]].get('slow', 1), fps) for i in s.text}
        s.seg, s.ev, s.titles, s.takes, t, prev = [], [], [], [], 0., None
        used = [x[1] for x in shots if x[0] == 'L']; miss = [i for i in s.text if i not in used]
        if miss or len(set(used)) != len(used): print('WARNING lines not used once each:', miss or 'duplicates')
        for it in shots:
            if it[0] == 'T': s.titles.append((t, it[1])); prev = None; continue
            k, v, sh, act, key = it
            if k == 'L':
                who = s.text[v][0]; gap = gaps[0] if prev is None else gaps[1] if prev == who else gaps[2]; prev = who; d = s.tm[v]['dur']+gap; s.ev.append((v, t+gap*.75))
            else: d = v; prev = None
            a = t
            for nm, f in (sh if isinstance(sh, list) else [(sh, 1)]):
                b = t+d*f; s.seg.append(dict(shot=nm, a=a, b=b, act=act, key=key, id=v if k == 'L' else None, ia=t, ib=t+d)); a = b
            t += d
        s.total, s.n = t, int(t*fps)
        for g in s.seg:                                        # same shot back to back = one take
            if s.takes and s.takes[-1]['shot'] == g['shot']: s.takes[-1]['b'] = g['b']
            else: s.takes.append(dict(shot=g['shot'], a=g['a'], b=g['b']))
        s.curve = {w: s._curves(w, c) for w, c in cast.items()}
        s._l, s._b = {}, {}
        s.grain = [cv2.merge([x]*3) for x in [np.random.default_rng(i).normal(128, 48, (s.H, s.W)).clip(0, 255).astype('u1') for i in range(8)]]

    # ---- acting ------------------------------------------------------------------------------
    def _curves(s, who, cd):
        """pose targets per beat -> smooth motion. Eyes lead (fast), lids follow, head and brows are slow."""
        D = dict(cd['rest']); lk = D.pop('look'); D['lx'], D['ly'] = lk; n = s.n+2; F = s.FPS; O = {k: np.full(n, float(v)) for k, v in D.items()}; gaze = []
        for g in s.seg:
            a, b = int(g['ia']*F)+4, int(g['ib']*F)+4                     # react ~4 frames late: people hear, then move
            p = dict(D, **g['act'].get(who, {})); lk = p.pop('look', None)
            if lk: p['lx'], p['ly'] = lk
            if a < s.n:
                jump = abs(p['lx']-O['lx'][a-1])+abs(p['ly']-O['ly'][a-1])
                if jump > .75: gaze.append(a)                             # big eye moves hide behind a blink
                for k in ('turn', 'nod', 'lean'):                         # anticipation: a small move the other way first
                    if k in O and abs(p[k]-O[k][a-1]) > (.5 if k != 'nod' else 1.2): O[k][max(0, a-5):a] -= .13*(p[k]-O[k][a-1])
            for k in O: O[k][a:b] = p[k]
        sil = np.zeros(n)
        for g in s.seg:
            a, b = int(g['ia']*F), int(g['ib']*F); u = np.linspace(0, 1, max(b-a, 1))
            if g['key'] in cd.get('still', ()): sil[a:b] = 1              # no blinks here
            if g['key'] and 'hook' in cd: cd['hook'](g['key'], O, slice(a, b), u)
        for k, x in O.items():
            if k in ('nod', 'tilt', 'turn', 'lean'): O[k] = spring(x, F, cd.get('hz', 1.5), cd.get('damp', .72)); continue      # weight: eases in, passes the mark a little, settles
            tau = {'lx': .035, 'ly': .035, 'lid': .07, 'swallow': .02}.get(k, cd.get('tau', .14)); al = 1-math.exp(-1/(F*tau)); z = v = x[0]; y = x.copy()
            for i in range(len(x)): z += (x[i]-z)*al; v += (z-v)*min(1, al*1.5); y[i] = v
            O[k] = y
        r = np.random.default_rng(cd.get('seed', 4)); bl = np.zeros(n+8); f = int(1.2*F)
        while f < s.n:
            if not sil[f]: bl[f:f+5] = (.5, 1, 1, .6, .25)
            f += int(r.uniform(2.4, 6.2)*F)
        for f in gaze:
            if not sil[min(f, n-1)] and r.random() < .7: bl[f:f+5] = (.55, 1, .9, .5, .2)
        O['blink'] = bl[:n]
        w = O.get('tilt', np.zeros(n))*60+O.get('turn', np.zeros(n))*2.2+O.get('lean', np.zeros(n))*9; O['lag'] = spring(w, F, cd.get('drape_hz', 1.1), .34)-w      # loose things arrive late and swing
        tt = np.arange(n)/F; hz = cd.get('breath', .25); ph = cd.get('seed', 4)*.7; b = .5-.5*np.cos(TAU*hz*tt+ph+.5*np.sin(TAU*hz*tt+ph)); 
        for k in ('mo', 'mw', 'mr'): O[k] = O.get(k, np.zeros(n))
        for i, t0 in s.ev:
            if s.text[i][0] == who:
                a = int(round(t0*F))
                for k in ('mo', 'mw', 'mr'): m = s.tm[i][k]; e = min(len(m), s.n-a); O[k][a:a+e] = m[:e]
                j = max(0, a-int(.42*F)); b[j:a] = b[j]+(1.25-b[j])*np.sin(np.linspace(0, np.pi/2, a-j)); e = min(n, a+int(s.tm[i]['dur']*F)); b[a:e] = np.linspace(1.25, .15, e-a); q = min(n, e+int(.7*F)); b[e:q] = np.linspace(.15, b[min(q, n-1)], q-e)      # breathe in before speaking, spend it on the line
        O['breath'] = np.convolve(np.pad(b, 3, 'edge'), np.ones(7)/7, 'valid')
        g = O['mo']; z = v = 0.; y = g.copy(); al = 1-math.exp(-1/(F*.055))
        for i in range(n): z += (g[i]-z)*al; v += (z-v)*al; y[i] = v
        O['say'] = y                                             # loudness without the flutter: drives head and brows
        return O
    def pose(s, who, t):
        f = min(int(t*s.FPS+1e-6), s.n); cd = s.cast[who]; p = {k: float(v[f]) for k, v in s.curve[who].items()}
        j = np.random.default_rng(int(t*1.3)*7+cd.get('seed', 4)).normal(0, .035, 2)          # tiny eye darts keep a held face alive
        p['look'] = (p.pop('lx')+j[0], p.pop('ly')+j[1]); p['quiver'] = p.get('quiver', 0)*math.sin(t*31)*1.6
        for k, v in cd.get('talk', dict(nod=.6, browu=.14)).items(): p[k] = p.get(k, 0)+p['say']*v
        e = cd.get('seed', 4); d = lambda a, b, c_, q: math.sin(t*a+e+q)*.55+math.sin(t*b+e*2.3+q)*.3+math.sin(t*c_+e*1.7+q)*.15
        p['tilt'] = p.get('tilt', 0)+d(.61, 1.07, 2.3, 0)*.0055; p['dx'], p['dy'] = d(.47, .93, 1.9, 1)*1.1, d(.53, 1.21, 2.1, 2)*.8         # nobody is ever perfectly still
        return p

    # ---- camera and cached layers --------------------------------------------------------------
    def cam(s, c, shot, t, take, depth=1.0):
        """depth <1 = further away (moves less). Slow push-in plus a hand-held drift of about 2 px."""
        q = s.cams[shot]; u = t-take['a']; u = u*u/1.6 if u < .8 else u-.4; z = q['z']*(1+q.get('push', .006)*u*depth); cx, cy = q['c']      # the push eases in, it never starts with a jerk
        px, py = q.get('pan', (0, 0)); dx = (math.sin(t*.55)*2.0+math.sin(t*1.31+.7)*.6)/q['z']*depth+px*u*depth; dy = (math.sin(t*.43+1)*1.5+math.sin(t*1.13)*.5)/q['z']*depth+py*u*depth
        c.identity_matrix(); c.translate(s.W/2, s.H/2); c.scale(z, z); c.translate(-(cx+dx), -(cy+dy))
    def _paint(s, name, shot, fn, blur):
        q = s.cams[shot]; z, (cx, cy) = q['z'], q['c']; lk = s.look(shot); k = (name, z, cx, cy, blur, lk)
        if k not in s._l:
            if len(s._l) > 60: s._l.pop(next(iter(s._l)))
            light.use(lk)
            r = .5 if blur > 5 else 1; im, x = surf((s.W+2*PAD)*r, (s.H+2*PAD)*r); x.scale(r, r); x.translate(s.W/2+PAD, s.H/2+PAD); x.scale(z, z); x.translate(-cx, -cy); fn(x)
            if blur: a = arr(im); a[...] = cv2.GaussianBlur(a, (0, 0), blur*r); im.mark_dirty()
            s._l[k] = (im, r)
        return s._l[k]
    def _put(s, c, shot, im, r, alpha=1, op=None, ox=0, oy=0):
        q = s.cams[shot]; z, (cx, cy) = q['z'], q['c']; c.save(); c.translate(cx, cy); c.scale(1/z/r, 1/z/r); c.translate(-(s.W/2+PAD)*r+ox, -(s.H/2+PAD)*r+oy); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR)
        if op is not None: c.set_operator(op)
        c.paint_with_alpha(alpha) if alpha < 1 else c.paint(); c.restore()
    def look(s, shot): return s.looks.get(shot, s.looks.get('default', 'hut_night'))
    def layer(s, c, name, shot, fn, blur=0, alpha=1, op=None):
        """paint fn(ctx) once for this camera, then reuse. Call after cam(). op=cairo.OPERATOR_ADD for light.
        Rack focus: draw the layer sharp, then again with blur and alpha going 0 -> 1."""
        s._put(c, shot, *s._paint(name, shot, fn, blur), alpha, op)
    def sway(s, c, name, shot, fn, t, amp=1.2, lag=0, anchor=(0, 0), hold=60, reach=200, wave=.021, speed=1.7):
        """a still layer that moves like fur or cloth. Nothing moves within `hold` units of anchor; beyond that, movement grows
        until `reach`. amp = idle ripple, lag = p['lag'] (follow-through from the head), both in set units."""
        im, r = s._paint(name, shot, fn, 0); q = s.cams[shot]; z = q['z']; k = ('sway', name, shot, hold, reach)
        if k not in s._l:
            a = arr(im); m = a[..., 3] > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); y0, y1, x0, x1 = max(0, ys[0]-12), min(a.shape[0], ys[-1]+12), max(0, xs[0]-12), min(a.shape[1], xs[-1]+12); g = 8
            X, Y = np.meshgrid(np.arange(x0, x1+g, g, 'f4'), np.arange(y0, y1+g, g, 'f4')); U, V = (X-s.W/2-PAD)/z+q['c'][0], (Y-s.H/2-PAD)/z+q['c'][1]; d = np.hypot(U-anchor[0], V-anchor[1]); wt = np.clip((d-hold)/max(reach-hold, 1), 0, 1)**1.4
            s._l[k] = (a[y0:y1, x0:x1].copy(), x0, y0, X-x0, Y-y0, U, V, wt, g)
        a, x0, y0, X, Y, U, V, wt, g = s._l[k]; f = wave*TAU/2
        mx = X-wt*z*(amp*(np.sin(V*f+t*speed)+.5*np.sin(U*f*1.7+V*f*.6-t*speed*1.6))+lag); my = Y-wt*z*amp*.45*np.sin(U*f*1.2+t*speed*.8)
        size = (mx.shape[1]*g, mx.shape[0]*g); M = lambda v: cv2.warpAffine(v.astype('f4'), np.float32([[g, 0, 0], [0, g, 0]]), a.shape[1::-1], flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        w = np.ascontiguousarray(cv2.remap(a, M(mx), M(my), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))); s._put(c, shot, cairo.ImageSurface.create_for_data(w, cairo.FORMAT_ARGB32, w.shape[1], w.shape[0], w.strides[0]), 1, ox=x0, oy=y0)
    def still(s, c, name, fn, w=None, h=None, x=0, y=0, blur=0):
        """same idea in screen space: backgrounds, paper, out-of-focus foregrounds"""
        k = ('still', name)
        if k not in s._l:
            im, q = surf(w or s.W, h or s.H); fn(q)
            if blur: a = arr(im); a[...] = cv2.GaussianBlur(a, (0, 0), blur); im.mark_dirty()
            s._l[k] = im
        c.set_source_surface(s._l[k], x, y); c.paint()

    # ---- finishing: lamp bloom, vignette, grain ------------------------------------------------
    def _post(s, im, t, shot):
        """lamp glow, vignette, bloom from real highlights, colour grade, grain: the same order for every frame"""
        if shot not in s._b:
            y, x = np.mgrid[0:s.H//4, 0:s.W//4]; q = s.cams.get(shot); v = 1-.82*np.clip((x/(s.W/4)-.5)**2*1.5+(y/(s.H/4)-.5)**2*1.9-.10, 0, 1)
            v = cv2.merge([cv2.resize((np.clip(v, 0, 1)*255).astype('u1'), (s.W, s.H))]*3); b = None
            if q and s.lamp and q.get('lamp', True):
                m, c = surf(s.W//4, s.H//4); c.scale(.25, .25); X, Y = (s.lamp[0]-q['c'][0])*q['z']+s.W/2, (s.lamp[1]-q['c'][1])*q['z']+s.H/2
                rad(c, X, Y, 900*q['z']**.5, [(0, C('#ffb860', .40)), (.10, C('#ff9f45', .20)), (.4, C('#c8641f', .07)), (1, C('#000000', 0))]); b = cv2.resize(arr(m)[..., :3].copy(), (s.W, s.H))
            s._b[shot] = (b, v)
        b, v = s._b[shot]; fl = 1+.05*math.sin(t*7.3)*math.sin(t*2.9)-(0 if int(t*3) % 17 else .05)
        if b is not None: im = cv2.addWeighted(im, 1, b, fl, 0)
        light.use(s.look(shot)); im = light.grade(light.bloom(cv2.multiply(im, v, scale=1/255), light.NOW['bloom']*fl), light.NOW); im = cv2.addWeighted(im, 1, s.grain[int(t*12) % 8], .055, -7.0)
        return (im*(t/s.fade)).astype('u1') if s.fade and t < s.fade else im
    def take_at(s, f):
        t = f/s.FPS+1e-6
        return next((k for k in s.takes if k['a'] <= t < k['b']), s.takes[-1])
    def frame(s, f, take=None):
        take = take or s.take_at(f); t = f/s.FPS; im, c = surf(s.W, s.H); s.draw[take['shot']](s, c, t, take); return s._post(arr(im)[..., :3].copy(), t, take['shot'])
    def seg_at(s, t, key=None): return next((g for g in s.seg if g['ia'] <= t < g['ib'] and (key is None or g['key'] == key)), None)
