# (kind, id|seconds, shots, acting).  shots: name or [(name,until fraction),...]; acting: dict N=..., B=...
def H(s,sh,**a): return ('H',s,sh,a)
def L(i,sh,**a): return ('L',i,sh,a)
ND=dict(look=(.62,-.22),lid=.36,brow=.38,down=.55,nod=0,turn=.25,tilt=.025,low=.12,browu=0,browf=0,swallow=0,smile=0,browr=0,lean=0)
BD=dict(look=(-.72,.22),lid=.24,brow=.38,low=.12,nod=0,turn=-.35,tilt=0,wet=0,tear=0,sad=.15,smile=0,browu=0,browf=0,quiver=0,lean=0)
notes=dict(look=(.45,.95),lid=.60,nod=1.6,turn=.35)
cam=dict(look=(.05,0),turn=0,tilt=0,lid=.32)
shy=dict(look=(-.25,.8),lid=.46,brow=.7,nod=1.2,tilt=.03); worry=dict(look=(-.7,.1),brow=1.0,lid=.12,sad=.6); hurt=dict(look=(-.5,.45),brow=.95,lid=.36,sad=.7,wet=.35)
S=[
('T','COLD'),
H(4.2,'F1'), L('a1','F1'), H(3.6,'F1t'), 
L('a2','F2',N=dict(cam)), H(2.2,'F2',N=dict(cam,browr=.5)), L('a3','F2',N=dict(cam,look=(.7,-.05),lid=.42)), H(1.1,'F2',N=dict(cam,look=(.75,0),down=.8)),
('T','THE NAME'),
H(3.4,'W',N=notes,B=dict(look=(-.2,.5),brow=.5)), L('b1','NC'), H(.9,'BC',B=dict(lean=.6)), L('b1b','BC',B=dict(lean=1,browu=.6,brow=.5)), L('b2',[('NC',.42),('BC',1)],B=dict(lean=.6,browu=.4,lid=.12)), H(.5,'BC'), L('b2b','BC',B=dict(look=(-.4,.6))),
H(2.3,'NM',N=dict(notes,browf=.5)), L('b3','NC',N=dict(browf=.2)), H(.7,'BC'),
L('b3b',[('BC',.20),('news',.52),('BC',1)],B=dict(shy,smile=.2)), H(1.2,'BC',B=dict(look=(-.1,-.35),smile=.55,brow=.55,lid=.3)), L('b4',[('NC',.5),('BC',1)],B=dict(look=(-.7,0),smile=.35)),
H(2.0,'BC',B=dict(look=(-.35,.5),mo=.35,brow=.7),key='openclose'), L('b4b','BC',B=dict(look=(.35,.55),brow=.75,smile=.25,lid=.36)), H(2.2,'NCp',N=dict(browr=.0,lid=.42,swallow=0,look=(.62,-.15),down=.7)), L('b5','NCp',N=dict(look=(.5,.5),lid=.5)), H(.7,'NCp',N=notes),
('T','THE FILES'),
L('c1',[('NM',.62),('BC',1)],B=dict(look=(-.6,.55),browu=.5)), L('c1b','BC',B=dict(brow=.6,look=(-.7,.15))), L('c2',[('NC',.5),('BC',1)],N=dict(look=(.6,.75)),B=dict(look=(-.5,.7),brow=.8)), L('c2b','BC'), L('c3','NC',N=dict(down=.75)),
H(2.4,'BC',B=dict(look=(-.15,1),lid=.42,nod=1.8,brow=.9,sad=.5)), H(2.6,'FEET',key='feet'), L('c3b','BC',B=worry), L('c4',[('NC',.55),('BC',1)],B=dict(worry,browu=.4)), H(1.7,'BC',B=dict(look=(-.6,.4),smile=.5,brow=.4,lid=.36)),
L('c5','NM',N=dict(notes)), L('c4b',[('BC',.42),('web',1)],B=dict(smile=.15)), H(1.3,'web'), L('c6','NC',N=dict(browr=.6)), L('c5b','BC',B=dict(shy,sad=.4)), H(.7,'NC',N=dict(lid=.55,look=(.4,.4))), L('c7','NC',N=dict(look=(.2,.7),lid=.56,down=1,nod=.8)), H(1.8,'W',N=dict(notes),B=dict(look=(-.4,.7))),
('T','THE F.B.I.'),
L('d1','NM',N=dict(notes)), H(1.2,'NC',N=dict(notes)), L('d2','NCp',N=dict(look=(.62,-.1),brow=.8,lid=.42,tilt=.06)), H(1.8,'BC',B=dict(browu=.6,lid=.08,look=(-.75,.1))),
L('d1b',[('BC',.30),('hairs',1)],B=dict(brow=.4)), H(1.0,'hairs'), L('d3',[('NC',.5),('BC',1)],N=dict(brow=.7,tilt=.05),B=dict(browf=.4)), L('d2b','BC',B=dict(browu=.8,browf=.3,lid=.08)), L('d4','NC',N=dict(brow=.85,tilt=.07,lid=.45)), L('d3b','BC',B=dict(browf=.7,brow=.1,look=(-.78,.05),lid=.28)), H(.6,'NC',N=dict(brow=.8)), L('d5','NC',N=dict(brow=.8,smile=.08,lid=.48,tilt=.06)),
H(2.8,'BM',B=dict(look=(-.55,1),lid=.45,nod=1.5,turn=-.9,brow=.6)),
('T','THE ELK'),
L('e1',[('NC',.26),('elk',1)],N=dict(brow=.1,browf=.4,lid=.42)), H(1.2,'elk'), L('e1b','BC',B=dict(look=(.5,-.2),lid=.3,brow=.5)), L('e2','NC',N=dict(brow=.1,browf=.4)), L('e2b','BC',B=dict(look=(.45,.5),lid=.4,brow=.7)), L('e3','NCp',N=dict(brow=.12,browf=.3,lid=.4)),
H(2.4,'W',N=dict(brow=.4),B=dict(look=(-.55,-1),lid=.10,brow=.7)), H(2.9,'BC',B=dict(look=(-.45,-1),lid=.08,brow=.9,nod=-1.2),key='lamp'), L('e3b','BC',B=dict(look=(-.2,.9),lid=.5,brow=.9,sad=.6)), L('e4','NC',N=dict(brow=0,browf=.7,down=.9,lid=.44)),
L('e4b','BC',B=dict(look=(-.3,.6),brow=.85,sad=.4,lid=.34)), L('e5',[('NC',.5),('BC',1)],B=dict(look=(-.7,.1),brow=.9,browu=.4,lid=.1)), H(2.0,'BC',B=dict(look=(-.4,.7),lid=.45,brow=.7),key='nods'),
L('e5b',[('BC',.30),('ridge',1)],B=dict(hurt)), H(2.4,'ridge'), H(1.7,'NCp',N=dict(lid=.42,brow=.55,look=(.62,-.1))), L('e6','NC',N=dict(look=(.55,.1))), L('e6b','BC',B=dict(look=(-.72,.05),brow=.5,lid=.28,wet=.3)), H(2.4,'NM',N=dict(look=(.6,-.15),brow=.6,lid=.42),key='page'),
('T','JANUARY'),
L('f1',[('NC',.22),('snow',.82),('BC',1)],N=notes,B=dict(look=(.2,.4),brow=.5)), L('f1b','BC',B=dict(shy)), L('f2','NC'), L('f2b','BC',B=dict(look=(-.68,.15),lid=.46,brow=.6)), H(.7,'NCp',N=dict(brow=.6)), L('f3','NCp',N=dict(brow=.95,smile=.22,lid=.5,tilt=.08,down=.25)), H(2.3,'W',N=dict(look=(.5,.5),brow=.7,lid=.5),B=dict(look=(-.6,.5),brow=.7,lid=.5),key='nods'),
L('f4','NM',N=dict(notes)), H(3.1,'BCp',B=dict(look=(-.74,.1),lid=0,brow=.55,browu=.9),key='still'), L('f3b','BCp',B=dict(worry,lid=.04)), L('f5','NC',N=dict(lid=.42,browr=.3)), L('f4b','BCp',B=dict(look=(-.3,.7),lid=.42,brow=1,sad=.8)), H(.6,'BCp'), L('f6','NC',N=dict(look=(.45,.8),lid=.56)), L('f5b','BC',B=dict(look=(.1,.35),lid=.3,brow=1,sad=.7)), L('f7','NC',N=dict(brow=.6,tilt=.04)), H(1.6,'BC',B=dict(look=(-.5,.6),brow=.8,lid=.42)),
('T','THE HILL'),
L('g1',[('NM',.40),('plaster',1)],N=notes), H(.8,'plaster'), L('g1b','BC',B=dict(brow=.5)), L('g2','NC',N=dict(down=.8,lid=.44)), L('g2b','BC',B=dict(look=(-.4,.5),brow=.6,lid=.36)), L('g3','fakefeet'), H(1.7,'fakefeet'), L('g3b','BC',B=dict(lid=.4)), L('g4','NC',N=dict(lid=.4)),
H(2.4,'BM',B=dict(look=(-.25,1),lid=.5,nod=1.8,brow=.8,sad=.4)), L('g4b','BCp',B=dict(look=(-.7,.05),brow=.95,lid=.2,wet=.2)), L('g5','NC'), L('g5b',[('BC',.20),('hill',.90),('BCp',1)],B=dict(hurt)), H(1.7,'BCp',B=dict(hurt,look=(-.2,.8),lid=.5,wet=.6,quiver=1)),
L('g6b',[('BCp',.45),('hill2',1)],B=dict(hurt,wet=.7,look=(-.68,.1),quiver=1)), H(1.5,'hill2'), H(1.2,'BX',B=dict(hurt,wet=.9,look=(-.4,.5),quiver=1)), L('g7b','BX',B=dict(hurt,wet=1,tear=1,brow=1.1,look=(-.62,.05),lid=.25,quiver=1)),
H(2.4,'Wp',N=dict(lid=.4,look=(.62,-.2)),B=dict(hurt,wet=1,tear=1,look=(-.2,.9),lid=.55,nod=2)), H(4.2,'NX',N=dict(look=(.62,-.2),brow=.62,lid=.40),key='swallow'), L('g6','NX',N=dict(brow=.85,lid=.42,look=(.62,-.12),tilt=.05)), L('g8b','BCp',B=dict(wet=.8,tear=1,smile=.25,brow=.8,look=(-.7,.1))),
H(3.7,'biscuit'), H(3.2,'BM',B=dict(look=(-.4,.5),wet=.5,smile=.2,brow=.55,lid=.4),key='chew'), L('g7','NC',N=dict(down=.8)), H(1.3,'BM',B=dict(look=(-.74,.1),browu=.7,lid=.08),key='chew'),
('T','THE FORM'),
L('h1','NM',N=dict(notes)), L('h1b','BC',B=dict(lid=.5,look=(-.5,.4))), L('h2','NM',N=dict(notes)), L('h2b','BC'), L('h3','NC',N=dict(notes)), H(1.9,'BC',B=dict(look=(.2,-.7),lid=.12,browu=.5,nod=-.8)), L('h3b','BC',B=dict(look=(-.6,.2),brow=.5)), L('h4','NM',N=dict(notes)),
H(3.2,'BC',B=dict(look=(-1,-.35),turn=-1.3,lid=.32,brow=.75,sad=.4)), L('h4b','BCp',B=dict(look=(-.5,.6),brow=.9,lid=.42,sad=.5)), L('h5','NC',N=dict(notes)), H(3.0,'NX',N=dict(look=(.62,-.15),brow=.7,lid=.38),key='lookup'), L('h6','form'), H(1.5,'form'),
L('h5b','BX',B=dict(look=(-.72,.05),brow=1,lid=.12,wet=.5)), L('h7','NC',N=dict(notes)), H(2.1,'BCp',B=dict(look=(-.5,.6),brow=.9,lid=.42,wet=.4,sad=.6)), L('h8','NX',N=dict(look=(.55,.35),lid=.5,brow=.6)), H(2.2,'BCp',B=dict(look=(-.5,.45),smile=.45,brow=.6,lid=.4,wet=.6),key='nods'), L('h6b','BC',B=dict(look=(-.72,0),smile=.5,brow=.7,lid=.14,browu=.4)), H(.5,'NC'), L('h9','NC',N=dict(lid=.44,browr=.25)), H(1.9,'W',N=dict(look=(-.5,1),lid=.6,nod=1.6),B=dict(browu=.5)),
H(1.5,'palm'), L('h10','palm'), H(.9,'palm'), L('h7b','BC',B=dict(look=(-.3,.95),lid=.45,brow=.7,nod=1.4,smile=.2)), L('h11','NC',N=dict(lid=.44)), H(2.3,'BX',B=dict(look=(-.7,.05),brow=.9,smile=.6,wet=1,lid=.2),key='thank'),
('T','OUTRO'),
H(3.4,'D1'), L('i1','D2',N=dict(cam)), H(1.2,'D2',N=dict(cam,down=.7)), H(2.4,'phone',key='ring'), H(2.6,'D2p',N=dict(look=(.3,1),lid=.62,nod=1.8,turn=.2),key='ring'), H(1.5,'phone2'), H(1.6,'D2',N=dict(look=(.2,.6),lid=.5),key='pocket'), H(1.6,'D2',N=dict(cam,smile=.62,down=0,lid=.44,brow=.5)), L('i2','D2',N=dict(cam,smile=.3,down=.2,lid=.44)), H(1.2,'D2',N=dict(cam)), H(8.2,'D3'), H(3.8,'END'),
]
