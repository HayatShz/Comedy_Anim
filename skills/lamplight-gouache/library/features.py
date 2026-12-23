"""Face details shared by every character. Local coordinates, redrawn each frame, so they are only gradients and a few strokes.
key=+1 when the lamp is to the character's screen right, -1 when it is to the left."""
from art import *
def iris(c, x, y, r, cols, key=1, pupil=.44, wet=0):
    """cols = [ring, iris, glow]. Layers: ring, colour, fibres, glow opposite the lamp, pupil, lamp catchlight, window catchlight."""
    ring, col, glow = cols; rad(c, x, y, r, [(0, mix(col, C('#000000'), .25)), (.72, col), (.90, mix(col, ring, .6)), (1, ring)])
    c.save(); c.arc(x, y, r*.93, 0, TAU); c.clip()
    rad(c, x-key*r*.34, y+r*.46, r*.92, [(0, (*glow[:3], .85)), (.55, (*glow[:3], .32)), (1, (*glow[:3], 0))])      # light crosses the eye and lands opposite the lamp
    c.set_line_width(max(.5, r*.055))
    for i in range(22): a = i/22*TAU+.13*(i % 3); q = .62+.28*((i*7) % 5)/5; c.set_source_rgba(*(glow if i % 2 else ring)[:3], .30); c.move_to(x+math.cos(a)*r*.42, y+math.sin(a)*r*.42); c.line_to(x+math.cos(a)*r*q, y+math.sin(a)*r*q); c.stroke()
    c.restore(); rad(c, x, y, r*pupil*1.12, [(0, C('#080405')), (.82, C('#0b0506')), (1, C('#0b0506', 0))])
    c.set_source_rgba(1, .95, .82, .97); c.arc(x+key*r*.34, y-r*.38, r*(.25+.05*wet), 0, TAU); c.fill()                # lamp: round, warm, sharp
    c.save(); c.translate(x-key*r*.44, y-r*.10); c.scale(.55, 1); c.set_source_rgba(.62, .86, .92, .42+.3*wet); c.arc(0, 0, r*.17, 0, TAU); c.fill(); c.restore()      # window: dim, cool
def eyeball(c, w, h, key=1, white=('#a08f8a', '#f3e6d6', '#d9c4b4')):
    """not white: shaded at the top and toward the far corner, so the ball looks round. Call inside the eye clip."""
    c.set_source(lin(0, -h, 0, h, [(0, C(white[0])), (.42, C(white[1])), (1, C(white[2]))])); c.paint(); rad(c, -key*w, 0, w*1.1, [(0, C('#4a2a34', .50)), (1, C('#4a2a34', 0))]); rad(c, key*w*1.05, h*.2, w*.42, [(0, C('#b5564a', .42)), (1, C('#b5564a', 0))])
def lid_shadow(c, w, yl, h, k=.55): c.set_source(lin(0, yl-1, 0, yl+h, [(0, C('#1a0a12', k)), (.45, C('#1a0a12', k*.42)), (1, C('#1a0a12', 0))])); c.rectangle(-w, yl-2, 2*w, h+2); c.fill()
def wetline(c, w, y, k=.4): line(c, [(-w*.7, y-1.2), (0, y+.6), (w*.7, y-1.2)], (1, .95, .88, k), max(.8, w*.055))
def nose_shadow(c, P, col, k=.34, w=7):
    """shadow side of the nose: P runs brow to nostril on the side away from the lamp"""
    for q, a in ((1.7, .35), (1.15, .35), (.7, .5)): taper(c, P, (*col[:3], k*a), .5, w*q*.8, mid=w*q)
def cheek(c, x, y, r, col, k=.25): rad(c, x, y, r, [(0, (*col[:3], k)), (.5, (*col[:3], k*.45)), (1, (*col[:3], 0))], .72)
def blush(c, x, y, r, k): cheek(c, x, y, r, C('#d8563f'), k)
