"""Whole characters in one call, for inserts and stills. Films use cached layers instead (see starter/film.py)."""
import noura as N, bigfoot as B
def noura(c,p):
    N.skirt(c); N.torso(c); N.bag(c); N.hijab(c); N.face(c); N.live(c,p); N.notes(c,700,770,.12,.95); N.arm(c,(470,680),(500,820),(640,808),seed=51,rl=False); N.hand(c,654,808,.0,1.05); N.arm(c,(712,672),(796,790),(760,830),(66,58,46),seed=52); N.hand(c,752,834,2.6,1.0,'rest',-1)
def bf(c,p):
    B.body(c); B.armB(c); B.armF(c); B.legs(c); B.foot(c,1120,1000); B.foot(c,1470,1004); B.hand(c,1350,772,1.2,1,.05); B.hand(c,1270,790,1.2,-1,-.1); B.head(c); B.face(c); B.beard(c); B.live(c,p)
