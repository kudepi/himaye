# The last train, everything it is pulling, and where it stops.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props4 import *
P5={}
def p5(**o):
    def d(f): P5[f.__name__]=(f,o); return f
    return d
RED=(1.5,.42,.36); WOOD=(1.15,.72,.5); DARK=(.42,.3,.3); GOLD=(1.3,1.05,.6); GREEN=(.5,.95,.7); CREAM=(1.35,1.2,.95); NIGHT=(.55,.5,.95)
def arc(r,a0,a1,n,z=0,y=0,x=0): return [(x+r*math.cos(a0+(a1-a0)*i/(n-1)),y,z+r*math.sin(a0+(a1-a0)*i/(n-1))) for i in range(n)]
def rail_(pts,r=.02,mat='brass',seg=6,n=None): return tube(pts,[r]*max(2,len(pts)),seg,n or len(pts),mat,.3)
def panel(x,y,z,w,h,c=(.7,.45,.34),d=.02,mat='planks'): # a raised field with a bead round it
    return [T(box(mat,(x,y,z),(w,d,h),ts=.9,bv=.008),*c)]+[T(box('beam',(x,y-d*.4,z+s*(h/2+.012)),(w+.05,d*1.3,.026),ts=.5,bv=0),*c) for s in(-1,1)]+[T(box('beam',(x+s*(w/2+.012),y-d*.4,z),(.026,d*1.3,h),ts=.5,bv=0),*c) for s in(-1,1)]
def drape(x,y,z0,z1,w,side,c=RED,ty=.45): # a curtain, tied back
    n=13; m=11; vs=[];uv=[];fs=[]
    for j in range(m):
        t=j/(m-1); z=z1+(z0-z1)*t; k=1-.62*math.exp(-((t-ty)/.2)**2)-.12*t
        for i in range(n):
            u=i/(n-1); vs.append((x+side*(u*w*k),y-.03-.035*math.sin(u*17+t*1.5)*(.6+.4*k)-.03*math.exp(-((t-ty)/.16)**2),z)); uv.append((u*1.4,(z1-z)*1.2))
    for j in range(m-1):
        for i in range(n-1): a=j*n+i; fs.append((a,a+1,a+n+1,a+n))
    o=mk('drape',vs,fs,'velvet',uv); o2=dup(o); flip(o2); xf(o2,(0,.012,0)); zt=z1+(z0-z1)*ty
    return [T(o,*c),T(o2,*[q*.6 for q in c]),rail_([(x+side*.0,y-.09,zt),(x+side*w*.22,y-.11,zt-.02),(x+side*w*.42,y-.05,zt+.01)],.014,'brass')]
def hinge(o): return o
L_=3.4
@p5(aod=.6,floor=.3)
def dt_wallw(): # the outside wall of the corridor: a big window with a rounded top and half a view of everything
    o=[T(box('planks',(0,.02,.52),(L_,.1,1.04),ts=1.1,bv=0),*WOOD),T(box('plaster',(0,.02,3.03),(L_,.1,.94),ts=1.1,bv=0),*CREAM),T(box('beam',(0,-.05,1.05),(L_,.17,.09),ts=.8),.9,.6,.45),T(box('beam',(0,-.045,.1),(L_,.12,.2),ts=.8),.6,.4,.34),T(box('beam',(0,-.05,2.58),(L_,.14,.07),ts=.8),.9,.6,.45)]
    for s in(-1,1): o+=[T(box('planks',(s*1.36,.02,1.82),(.68,.1,1.5),ts=1.1,bv=0),*WOOD)]+panel(s*1.37,-.045,1.82,.34,1.12,(.95,.6,.42))
    for x in(-1.12,0,1.12): o+=panel(x,-.045,.58,.84,.6,(.95,.6,.42))
    r=.3; w,h0,h1=1.02,1.12,2.52; pts=[(-w,-.04,h0),(-w,-.04,h1-r)]+[(-w+r-r*math.cos(a),-.04,h1-r+r*math.sin(a)) for a in [i*pi/12 for i in range(1,7)]]+[(w-r+r*math.sin(a),-.04,h1-r+r*math.cos(a)) for a in [i*pi/12 for i in range(0,7)]]+[(w,-.04,h0),(-w,-.04,h0)]
    o+=[tube(pts,[.032]*len(pts),6,mat='brass',ts=.3,raw=True)]+[box('beam',(s*(w-.05),.02,h1-.06),(.16,.07,.2),(0,s*.78,0),ts=.5,bv=0) for s in(-1,1)]+[T(box('beam',(0,.02,1.86),(2*w,.045,.045),ts=.5,bv=0),.8,.55,.4)]
    o+=drape(-1.22,-.09,1.14,2.62,.5,1)+drape(1.22,-.09,1.14,2.62,.5,-1)+[rail_([(-1.32,-.14,2.63),(1.32,-.14,2.63)],.022)]+[prim('sph','brass',(s*1.34,-.14,2.63),(.07,.07,.07),ts=.1,seg=8) for s in(-1,1)]
    o+=[rail_([(-L_/2,-.15,z),(L_/2,-.15,z)],.028,'copper') for z in(.24,.33)]+[rail_([(-1.02,-.14,1.22),(1.02,-.14,1.22)],.018)]+[T(tube([(.1,-.1,1.12),(.11,-.12,.95),(.09,-.12,.72)],[.03]*3,5,6,'velvet',.1,.25),.7,.4,.22)]
    return o
@p5(aod=.6,floor=.3)
def dt_part(): # and the inside wall: a sliding door with a number on it, and glass either side so you can see who has got in first
    h=2.5; o=[T(box('plaster',(0,.02,3.0),(L_,.09,.98),ts=1.1,bv=0),*CREAM),T(box('beam',(0,-.04,h+.03),(L_,.15,.08),ts=.8),.9,.6,.45)]
    for s in(-1,1):
        x=s*1.12; o+=[T(box('planks',(x,.02,.5),(1.16,.09,1.0),ts=1.1,bv=0),*WOOD)]+panel(x,-.04,.56,.84,.56,(.95,.6,.42))+[T(box('beam',(x,-.04,1.03),(1.16,.13,.07),ts=.8),.9,.6,.45),T(box('beam',(s*.55,0,h/2),(.09,.15,h),ts=.8),.8,.5,.4),T(box('beam',(s*1.67,0,h/2),(.07,.13,h),ts=.8),.8,.5,.4),T(box('beam',(x,-.0,2.42),(1.12,.08,.1),ts=.8),.9,.6,.45),T(box('beam',(x,0,1.74),(.03,.05,1.36),ts=.5,bv=0),.8,.5,.4)]
        o+=[tube([(x+q[0]*.5,-.03,1.74+q[1]*.63) for q in ((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],[.014]*5,5,mat='brass',ts=.2,raw=True)]
    o+=[T(xf(box('planks',(0,0,.5),(.98,.035,.98),ts=1.1),(1.02,-.095,0)),1.0,.66,.46),T(box('planks',(1.02,-.095,2.3),(.98,.035,.24),ts=1.1),1.0,.66,.46)]+[T(box('planks',(1.02+s*.44,-.095,1.6),(.1,.035,1.24),ts=1.1),1.0,.66,.46) for s in(-1,1)]+[box('jar',(1.02,-.095,1.6),(.8,.008,1.2),bv=0),rail_([(.62,-.14,1.1),(.62,-.16,1.2),(.62,-.14,1.32)],.014)]
    o+=[rail_([(-.6,-.13,2.6),(1.62,-.13,2.6)],.018),xf(T(lathe([(.0,.02),(.11,.018),(.125,.0)],20,'porcelain',.2),1.4,1.35,1.2),(0,-.07,2.86),(pi/2,0,0)),tube([(.128*math.cos(a),-.07,2.86+.128*math.sin(a)) for a in [i*pi/10 for i in range(21)]],[.013]*21,5,mat='brass',ts=.1,raw=True)]
    return o
def case_(x,y,z,w,d,h,c,rz=0,m='velvet'): # a suitcase that has been everywhere
    q=[T(box(m,(0,0,h/2),(w,d,h),ts=.5,bv=.03),*c)]+[box('brass',(sx*(w/2-.03),sy*(d/2-.02),sz),(.075,.06,.075),ts=.1,bv=.01) for sx in(-1,1) for sy in(-1,1) for sz in(.035,h-.035)]+[T(box('velvet',(sx*w*.27,0,h/2),(.05,d+.02,h+.02),ts=.2,bv=.005),.35,.2,.13) for sx in(-1,1)]+[T(tube([(-.09,-d/2-.0,h*.6),(-.08,-d/2-.06,h*.66),(.08,-d/2-.06,h*.66),(.09,-d/2,h*.6)],[.016]*4,5,9,'velvet',.1),.35,.2,.13)]
    return [xf(e,(x,y,z),(0,0,rz)) for e in q]
@p5(aod=.7,floor=.28)
def dt_seats(): # one compartment. Front edge at y=0, the view at y=3.1
    D=3.1; H=3.45; o=[]
    for s in(-1,1):
        x=s*1.67; o+=[T(box('planks',(x,D/2,H/2),(.05,D,H),ts=1.2,bv=0),*WOOD),T(box('plaster',(s*1.63,D/2,2.98),(.03,D,.9),ts=1.2,bv=0),*CREAM)]
        # the bench: buttoned plush, going bald
        o+=[T(box('beam',(s*1.3,D/2,.2),(.6,D-.3,.4),ts=.8),.7,.45,.36),T(box('velvet',(s*1.22,D/2,.5),(.86,D-.26,.24),ts=.7,bv=.08),*RED),T(box('velvet',(s*1.52,D/2,1.02),(.24,D-.26,.92),(0,s*.13,0),ts=.7,bv=.08),*RED)]
        for i in range(6):
            for j in range(2): o.append(T(prim('ico','velvet',(s*(1.39+j*.05),.42+i*.46,.86+j*.3),(.05,.06,.06),ts=.1,sub=1),.8,.2,.18))
        for i in(0,1,2): o.append(T(box('cloth',(s*1.42,.62+i*.95,1.46),(.2,.4,.06),(0,s*.2,0),ts=.3,bv=.01),1.6,1.55,1.4))
        o+=[T(tube([(s*1.18,y,.42),(s*1.05,y,.72),(s*1.3,y,.84),(s*1.52,y,.86)],[.045,.05,.05,.045],6,10,'beam',.4),.9,.6,.45) for y in(.2,D-.24)]
        # the rack, and what people could not bear to leave behind
        o+=[rail_([(s*1.62,y,2.12),(s*1.36,y,2.06),(s*1.12,y,2.12),(s*1.1,y,2.2)],.014,n=8) for y in(.25,1.5,2.85)]+[rail_([(s*q,.2,z),(s*q,D-.2,z)],.012) for q,z in((1.12,2.13),(1.34,2.07))]
        o+=[T(box('planks',(s*1.63,1.55,1.78),(.02,.62,.4),ts=.5,bv=0),.5,.65,1.1),T(box('beam',(s*1.62,1.55,1.78),(.015,.7,.48),ts=.5,bv=0),.9,.65,.4)]
    o+=case_(-1.36,.8,2.13,.42,.6,.24,(.9,.45,.25))+case_(-1.36,1.7,2.13,.4,.7,.2,(.35,.5,.7))+case_(1.36,.75,2.13,.42,.72,.26,(.35,.55,.4))+[T(lathe([(.0,.0),(.22,.0),(.23,.02),(.23,.22),(.245,.22),(.245,.3),(.2,.32),(0,.325)],20,'cloth',.3),1.5,.9,1.1)]
    o[-1]=xf(o[-1],(1.36,1.75,2.13)); o+=[T(tube([(1.18,2.2,2.16),(1.5,2.75,2.2)],[.035,.012],6,6,'velvet',.2),.2,.2,.3)]
    # the window end
    o+=[T(box('planks',(0,D,.5),(3.3,.08,1.0),ts=1.1,bv=0),*WOOD),T(box('plaster',(0,D,3.05),(3.3,.08,.9),ts=1.1,bv=0),*CREAM)]+[T(box('planks',(s*1.2,D,1.8),(.95,.08,1.64),ts=1.1,bv=0),*WOOD) for s in(-1,1)]+[tube([(q[0]*.74,D-.05,1.8+q[1]*.8) for q in ((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],[.03]*5,6,mat='brass',ts=.2,raw=True)]+drape(-.95,D-.05,1.0,2.66,.42,1,(.5,.5,1.25))+drape(.95,D-.05,1.0,2.66,.42,-1,(.5,.5,1.25))
    o+=[T(box('planks',(0,D-.28,.96),(.7,.48,.04),ts=.6),1.1,.75,.5),tube([(0,D-.1,.94),(0,D-.35,.5),(0,D-.12,.1)],[.03,.025,.03],6,8,'brass',.2)]
    return o
@p5(aod=.8,ground=False,floor=.45)
def dt_vault(): # overhead: cream boards, one brass line, and a hundred years of other people's tobacco
    y0,y1=-2.75,3.15; n=15; o=[]; pts=[]
    for i in range(n): t=i/(n-1); y=y0+(y1-y0)*t; pts.append((y,3.42+.62*math.sin(pi*t)**.6))
    vs=[];uv=[];fs=[]
    for i,(y,z) in enumerate(pts):
        for k,x in enumerate((-L_/2,L_/2)): vs.append((x,y,z)); uv.append((x/1.1,i*.42))
    for i in range(n-1): a=i*2; fs.append((a,a+1,a+3,a+2))
    v=mk('v',vs,fs,'planks',uv); fixn(v); v.data.update()
    if sum(f.normal.z*f.area for f in v.data.polygons)>0: flip(v)
    o.append(T(v,1.35,1.15,.9)); o+=[T(tube([(s*L_/2,y,z-.02) for y,z in pts],[.05]*n,4,mat='beam',ts=.5,raw=True),.8,.52,.4) for s in(-1,1)]+[rail_([(-L_/2,pts[k][0],pts[k][1]-.03),(L_/2,pts[k][0],pts[k][1]-.03)],.018) for k in(3,11)]
    return o
@p5(aod=.7,floor=.3)
def dt_end(): # the end of a carriage. Corridor door at x=0, the rest of the wall goes off to +X
    o=[]; W=5.9; x1=-1.32; x2=x1+W; o+=[T(box('planks',((.72+x2)/2,.03,2.0),(x2-.72,.1,4.0),ts=1.2,bv=0),*WOOD),T(box('planks',((x1-.72)/2,.03,2.0),(-.72-x1,.1,4.0),ts=1.2,bv=0),*WOOD),T(box('plaster',(0,.03,3.25),(1.44,.1,1.5),ts=1.2,bv=0),*CREAM)]
    a=[(-.72,-.05,0),(-.72,-.05,1.9)]+[(-.72*math.cos(t),-.05,1.9+.6*math.sin(t)) for t in [i*pi/10 for i in range(1,10)]]+[(.72,-.05,1.9),(.72,-.05,0)]; o+=[T(tube(a,[.09]*len(a),6,mat='beam',ts=.6,raw=True,up=(0,1,0)),.9,.6,.45),tube([(x*.88,-.1,z*.985) for x,_,z in a],[.018]*len(a),5,mat='brass',ts=.2,raw=True,up=(0,1,0))]
    for s in(-1,1): o.append(T(flat('planks',[(s*.72,2.6),(s*.72,1.9)]+[(s*.72*math.cos(t),1.9+.6*math.sin(t)) for t in [i*pi/16 for i in range(1,9)]]+[(0,2.6)],.03,.06),*WOOD))
    for x in(1.55,2.65,3.75): o+=panel(x,-.035,.75,.8,1.0,(.95,.6,.42))+panel(x,-.035,2.15,.8,1.3,(.95,.6,.42))
    o+=[T(box('beam',(x2/2-.6,-.02,1.38),(W,.12,.08),ts=.8),.9,.6,.45),T(box('beam',(x2/2-.6,-.02,.1),(W-1.6,.1,.2),ts=.8),.6,.4,.34)]+[xf(q,(0,-.06,2.9),(pi/2,0,0)) for q in [T(lathe([(.0,.03),(.2,.025),(.24,.0)],24,'brass',.3),1,1,1),T(lathe([(.0,.036),(.15,.034)],20,'glow_amber',.2),.5,.5,.5)]]
    return o
@p5(aod=.6,floor=.25)
def dt_bellows(): # the bit between: leather, wind, and a plate that never lines up. 1.6 long along X
    o=[]; 
    for i in range(9):
        k=.05*(i%2); x=-.8+i*.2; o.append(T(tube([(x,-.8-k,0),(x,-.8-k,2.3+k),(x,0,2.5+k),(x,.8+k,2.3+k),(x,.8+k,0)],[.13]*5,4,mat='velvet',ts=.4,raw=True,flat=.9),.28,.24,.32))
    return o+[box('iron',(0,0,.0),(1.7,1.3,.05),ts=.5),*[box('iron',(-.7+i*.28,0,.03),(.05,1.2,.02),ts=.3,bv=0) for i in range(6)]]
@p5(aod=.3,ground=False,cut=0)
def dt_gas(): # a bracket and a tulip; the flame goes at (0,-.3,.3)
    o=[xf(lathe([(.0,.035),(.07,.03),(.1,.0)],18,'brass',.2),(0,0,0),(pi/2,0,0)),tube([(0,-.02,0),(0,-.14,-.07),(0,-.27,-.03),(0,-.3,.08)],[.016,.018,.018,.022],7,12,'brass',.2),tube([(.0,-.1,-.05),(.07,-.14,-.1),(.02,-.2,-.13),(-.03,-.16,-.09)],[.01,.01,.008,.004],5,10,'brass',.1),lathe([(.03,.08),(.06,.09),(.05,.12)],14,'brass',.1)]
    o[-1]=xf(o[-1],(0,-.3,0)); g=lathe([(.05,.12),(.1,.2),(.115,.3),(.1,.4),(.13,.5)],16,'jar',.2,lambda a,t,r,z:(r*(1+.1*t*math.sin(a*6)),z)); return o+[xf(g,(0,-.3,0))]
@p5(aod=.6)
def dt_trunk(): # it has been in the way since 1860
    c=(.75,.42,.28); o=[T(box('velvet',(0,0,.38),(1.25,.72,.7),ts=.7,bv=.03),*c),T(lathe([(.36,-.62),(.36,.62)],16,'velvet',.7,arc=(0,2*pi)),*c)]; o[-1]=xf(xf(o[-1],(0,0,0),(0,pi/2,0)),(0,0,.7),(0,0,0),(1,1,.55))
    for x in(-.5,-.17,.17,.5): o+=[T(box('beam',(x,0,.38),(.08,.76,.74),ts=.5,bv=.006),.9,.62,.42),T(tube([(x,.37*math.cos(a),.71+.21*math.sin(a)) for a in [i*pi/8 for i in range(9)]],[.032]*9,4,mat='beam',ts=.4,raw=True),.9,.62,.42)]
    o+=[box('brass',(sx*.6,sy*.34,z),(.12,.1,.12),ts=.2) for sx in(-1,1) for sy in(-1,1) for z in(.08,.66)]+[box('brass',(0,-.38,.66),(.2,.03,.22),ts=.2),T(box('paper',(-.34,-.366,.42),(.2,.01,.14),(0,.1,0),ts=.2,bv=0),1.4,1.3,1),T(box('paper',(.33,-.366,.5),(.16,.01,.2),(0,-.15,0),ts=.2,bv=0),.6,1.0,1.4)]
    for s in(-1,1): o+=[xf(tube([(.62,-.12,.5),(.7,-.08,.44),(.7,.08,.44),(.62,.12,.5)],[.022]*4,5,10,'velvet',.1),scale=(s,1,1)),cyl('iron',(s*.5,0,.02),(.09,.7,.09),(pi/2,0,0),ts=.2,seg=10)]
    return o
@p5(aod=.6)
def dt_lug(): # a heap of it, about as tall as a man with a hat, which is just as well
    o=case_(0,0,0,1.3,.75,.42,(.8,.4,.26))+case_(-.1,.02,.42,1.05,.66,.3,(.35,.5,.75),.08)+case_(.12,0,.72,.9,.58,.28,(.4,.62,.42),-.1)+case_(-.06,.03,1.0,.66,.46,.24,(1.0,.62,.35),.14)
    h=[T(lathe([(.0,.0),(.24,.0),(.25,.02),(.25,.24),(.27,.24),(.27,.32),(.22,.345),(0,.35)],20,'cloth',.3),1.6,1.0,1.2)]; o+=[xf(q,(-.12,0,1.24)) for q in h]; o+=[T(tube([(.62,-.2,.44),(.66,-.1,1.1),(.62,0,1.5)],[.03,.04,.012],6,8,'velvet',.2),.2,.2,.32),T(box('paper',(.3,-.386,.24),(.24,.01,.16),(0,.2,0),ts=.2,bv=0),1.5,1.35,1)]
    o+=[T(lathe([(.0,.0),(.13,.01),(.16,.1),(.13,.2),(.05,.25)],14,'tapestry',.6),1.2,.8,.7)]; o[-1]=xf(o[-1],(.3,-.04,1.0),(0,0,0),(1.2,.9,1)); return o
@p5(aod=.5)
def dt_trolley(): # tea, in theory
    o=[T(box('planks',(0,0,z),(1.1,.6,.04),ts=.7),1.2,.8,.55) for z in(.3,.86)]+[rail_([(sx*.52,sy*.27,.12),(sx*.52,sy*.27,.98)],.018) for sx in(-1,1) for sy in(-1,1)]+[tube([(x*.54,y*.29,.95) for x,y in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],[.014]*5,5,mat='brass',ts=.2,raw=True),rail_([(.52,-.27,.98),(.68,-.2,1.04),(.68,.2,1.04),(.52,.27,.98)],.018,n=12)]
    for sx in(-1,1):
        for sy in(-1,1): o+=[tube([(sx*.42+.1*math.cos(a),sy*.3,.1+.1*math.sin(a)) for a in [i*pi/8 for i in range(17)]],[.014]*17,5,mat='iron',ts=.2,raw=True)]+[rail_([(sx*.42,sy*.3,.1),(sx*.42+.1*math.cos(a),sy*.3,.1+.1*math.sin(a))],.007,'iron',4) for a in(0,1.05,2.1,3.14,4.2,5.2)]
    o+=[xf(q,(-.28,0,.88)) for q in [lathe([(.1,.0),(.14,.03),(.17,.16),(.16,.34),(.1,.44),(.04,.48),(.02,.54),(0,.55)],20,'copper',.3),tube([(0,-.16,.12),(0,-.24,.12),(0,-.24,.07)],[.018,.016,.014],6,6,'brass',.1),*[tube([(s*.16,0,.3),(s*.24,0,.26),(s*.17,0,.16)],[.013]*3,5,8,'brass',.1) for s in(-1,1)]]]
    for i,(x,y) in enumerate(((.06,-.16),(.2,-.1),(.08,.04),(.24,.1),(.4,-.16),(.4,.02))): o+=[xf(q,(x,y,.88)) for q in [T(lathe([(.0,.004),(.025,.004),(.045,.05),(.048,.07),(.04,.07),(.0,.055)],12,'porcelain',.1),1.5,1.4,1.3),T(lathe([(.0,.0),(.06,.004),(.07,.012)],14,'porcelain',.1),1.5,1.4,1.3)]]
    o+=[xf(q,(.1,0,.32)) for q in [T(lathe([(.0,.0),(.22,.0),(.24,.02),(.0,.02)],20,'porcelain',.2),1.4,1.3,1.2),T(lathe([(.17,.02),(.18,.05),(.18,.14),(.16,.16),(0,.165)],18,'straw',.2,lambda a,t,r,z:(r*(0.55 if .3<a<1.0 else 1),z)),1.3,.7,.6),*[prim('sph','capred',(.13*math.cos(a),.13*math.sin(a),.18),(.035,.035,.035),ts=.1,seg=6) for a in [i*pi/3+1.6 for i in range(5)]]]]
    return o
@p5(aod=.4)
def dt_goose(): # she has an opinion about you. origin between the feet
    b=blob([sph((0,.02,.32),.17,(1,1.45,.95)),caps((0,.2,.36),(0,.36,.44),.1,.03),caps((0,-.14,.36),(0,-.24,.56),.09,.052),caps((0,-.24,.56),(0,-.2,.78),.05,.045),sph((0,-.23,.83),.066,(1,1.15,1))],.02,900,'cloth',.35,2); o=[T(b,1.7,1.7,1.75)]
    for s in(-1,1): o+=[T(blob([sph((s*.15,.06,.34),.12,(.34,1.5,.8)),caps((s*.15,.16,.34),(s*.12,.34,.4),.05,.02)],.02,240,'cloth',.3,1),1.45,1.45,1.6),prim('sph','eye_dark',(s*.052,-.262,.85),(.022,.022,.022),ts=.1,seg=6),T(tube([(s*.07,.0,.2),(s*.07,.01,.03)],[.018,.014],5,3,'wax',.1),1.8,.8,.2),T(flat('wax',[(s*.07-.05,.0),(s*.07+.05,.0),(s*.07+.02,.1),(s*.07-.02,.1)],0,.012),1.8,.8,.2)]; o[-1]=xf(o[-1],(0,0,.012),(pi/2,0,0))
    o+=[T(tube([(0,-.27,.83),(0,-.35,.81),(0,-.4,.785)],[.04,.032,.012],7,7,'wax',.1,.62,up=(1,0,0)),1.9,.85,.2)]+bow(0,-.285,.62,.06,(.35,.6,1.5)); return o
@p5(aod=.25,ground=False,cut=0)
def dt_bowler(): return [T(lathe([(.105,.02),(.165,.0),(.182,.022),(.172,.034),(.112,.026),(.118,.06),(.116,.1),(.09,.145),(.04,.165),(0,.168)],24,'velvet',.2,lambda a,t,r,z:(r*math.sin(a),-r*1.14*math.cos(a),z+(.03*abs(math.sin(a))**2 if r>.13 else 0))),.16,.14,.18),T(lathe([(.114,.028),(.121,.03),(.121,.055),(.115,.058)],24,'cloth',.2,lambda a,t,r,z:(r*math.sin(a),-r*1.14*math.cos(a),z)),.5,.2,.6)]
@p5(aod=.25,ground=False,cut=0)
def dt_flatcap(): # eight pieces of somebody's trousers
    o=lathe([(.128,.0),(.142,.02),(.182,.055),(.178,.09),(.12,.118),(.04,.128),(0,.128)],24,'cloth',.16,lambda a,t,r,z:(r*(1+.03*math.cos(a*8))*math.sin(a),-r*(1.1+.12*max(0,math.cos(a)))*math.cos(a),z)); return [T(o,.62,.5,.42),T(prim('sph','cloth',(0,.0,.13),(.035,.035,.02),ts=.1,seg=8),.5,.4,.34),T(blob([sph((0,-.17,.012),.09,(1.15,.85,.16))],.012,200,'cloth',.12,1),.55,.44,.37)]
@p5(aod=.2,ground=False,cut=0,floor=.5)
def dt_label(): # TO BE MET. Hangs from the string at the origin, front -Y
    return [T(tube([(-.07,.07,.12),(-.03,.0,.03),(0,-.01,0),(.03,.0,.03),(.07,.07,.12)],[.005]*5,4,12,'straw',.05),1.2,1,.7),T(flat('paper',[(-.03,-.02),(.03,-.02),(.062,-.055),(.062,-.2),(-.062,-.2),(-.062,-.055)],-.012,.006),1.6,1.4,1.0),prim('sph','brass',(0,-.016,-.045),(.022,.01,.022),ts=.05,seg=8)]+[scr(0,z,w,-.017) for z,w in((-.085,.08),(-.108,.05),(-.13,.075),(-.165,.09))]
@p5(aod=.3)
def dt_cards(): # a suitcase over four knees, and a hand that has been going on for some time
    o=case_(0,0,.0,.78,.46,.12,(.8,.42,.28)); R.seed(5)
    for i,(x,y,r) in enumerate(((-.2,-.1,.2),(-.16,-.07,.5),(.02,.02,-.3),(.05,.03,.1),(.07,.0,.6),(.22,.1,-.2),(.25,.08,.3))): o+=[T(box('paper',(x,y,.128+i*.002),(.075,.11,.002),(0,0,r),ts=.1,bv=0),1.6,1.55,1.4),T(box('velvet',(x,y,.1305+i*.002),(.022,.03,.002),(0,0,r+.78),ts=.05,bv=0),*((1.6,.2,.15) if i%2 else (.1,.1,.14)))]
    return o+[T(box('paper',(-.26,.1,.145),(.08,.115,.035),(0,0,.1),ts=.1,bv=.002),.5,.6,1.5),T(lathe([(.0,.004),(.025,.004),(.045,.05),(.048,.07),(.04,.07),(.0,.055)],12,'porcelain',.1),1.4,1.3,1.2)]

@p5(aod=.7,floor=.3)
def dt_endm(): return [xf(q,scale=(-1,1,1)) for q in dt_end()]
@p5(aod=.5,floor=.35)
def dt_leaf(): # a compartment door that is shut, with the blind down. Somebody is asleep in there
    return [T(box('planks',(0,-.02,.52),(1.02,.04,1.04),ts=1.1),1.0,.66,.46),T(box('planks',(0,-.02,2.36),(1.02,.04,.3),ts=1.1),1.0,.66,.46)]+[T(box('planks',(s*.46,-.02,1.62),(.1,.04,1.24),ts=1.1),1.0,.66,.46) for s in(-1,1)]+panel(0,-.05,.56,.7,.56,(.95,.6,.42))+[T(box('cloth',(0,.0,1.64),(.84,.02,1.2),ts=.4,bv=0),1.5,1.05,.5),T(box('beam',(0,-.02,1.1),(.8,.03,.03),ts=.3,bv=0),.8,.5,.4),rail_([(-.4,-.07,1.12),(-.4,-.09,1.22),(-.4,-.07,1.34)],.014),tube([(.1,-.03,1.1),(.1,-.03,.98)],[.004,.012],5,3,'straw',.1)]
@p5(aod=.4,cut=0)
def dt_trackl(): return [T(box('iron',(s*.78,0,.13),(.08,4.0,.13),ts=.6,bv=0),1.7,1.6,1.9) for s in(-1,1)]+[T(box('beam',(0,-1.6+i*.8,.0),(2.4,.26,.14),ts=.9,bv=0),.8,.62,.55) for i in range(5)]
# ================================================================ outside
def wheel_(R,r=.07,sp=10,c=(1.3,.3,.25),w=.14,N=28):
    o=[tube([(0,R*math.cos(a),R*math.sin(a)) for a in [i*2*pi/N for i in range(N+1)]],[r]*(N+1),6 if N>20 else 4,mat='iron',ts=.5,raw=True,cap=False),tube([(-.05,(R+.05)*math.cos(a),(R+.05)*math.sin(a)) for a in [i*2*pi/N for i in range(N+1)]],[r*.7]*(N+1),5 if N>20 else 3,mat='iron',ts=.5,raw=True,cap=False),cyl('iron',(0,0,0),(R*.42,R*.42,w*1.6),(0,pi/2,0),ts=.4,seg=14)]
    return o+[T(tube([(0,.1*math.cos(a),.1*math.sin(a)),(0,R*math.cos(a),R*math.sin(a))],[.05,.034],5 if N>20 else 3,2,'iron',.4,.6),*c) for a in [i*2*pi/sp for i in range(sp)]]+[T(tube([(0,R*.9*math.cos(a),R*.9*math.sin(a)) for a in [-.9+i*.18 for i in range(11)]],[.07]*11,5,mat='iron',ts=.4,raw=True),*c)]
@p5(aod=.6,ground=False,cut=0)
def dt_wheel(): return wheel_(.95)+[cyl('brass',(.12,.42,0),(.16,.16,.2),(0,pi/2,0),ts=.2,seg=10)]
@p5(aod=.6,ground=False,cut=0)
def dt_bogie(): return [xf(q,(x,y,.46)) for x in(-.75,.75) for y in(-.95,.95) for q in wheel_(.44,.05,6,(.7,.6,.6),.1,14)]+[T(box('iron',(s*.88,0,.5),(.08,2.7,.24),ts=.6),.8,.7,.7) for s in(-1,1)]+[cyl('iron',(0,y,.46),(.1,.1,1.6),(0,pi/2,0),ts=.4,seg=8) for y in(-.95,.95)]
@p5(aod=.8,cut=2.2)
def dt_loco(): # chimney at -Y. She was somebody's idea of a dragon before she was somebody's idea of an engine
    G=(.34,.5,.46); K=(.5,.44,.52); o=[]
    by=lambda pr,m,c,seg=30,ts=1.0:[T(xf(xf(lathe(pr,seg,m,ts),(0,0,0),(pi/2,0,0)),(0,0,2.55)),*c)]
    o+=by([(.98,-3.6),(.98,3.9),(1.0,3.92),(1.0,4.9),(1.06,4.92),(1.06,5.02),(.98,5.08),(.62,5.26),(.2,5.36),(0,5.37)],'iron',(.42,.62,.56),34,1.1)
    for y in(-3.2,-1.6,0,1.6,3.2,3.95): o+=[xf(q,(0,-y,2.55)) for q in [tube([(1.0*math.sin(a),0,1.0*math.cos(a)) for a in [i*pi/15 for i in range(31)]],[.028]*31,5,mat='brass',ts=.3,raw=True,cap=False)]]
    # the face: a door with a lamp for an eye, hinges for eyebrows, and rather more teeth than the timetable asks for
    o+=[tube([(1.02*math.sin(a),-5.02,2.55+1.02*math.cos(a)) for a in [i*pi/17 for i in range(35)]],[.045]*35,6,mat='brass',ts=.3,raw=True,cap=False)]+[prim('sph','iron',(.93*math.sin(a),-5.1,2.55+.93*math.cos(a)),(.08,.07,.08),ts=.2,seg=6) for a in [i*pi/10 for i in range(20)]]
    o+=[tube([(s*.86,-5.16,2.55+z),(s*.4,-5.34,2.55+z*1.05),(s*.05,-5.42,2.55+z*1.1)],[.045,.06,.03],6,8,'brass',.3) for s,z in((1,.42),(1,-.36))]+[tube([(0,-5.36,2.1),(0,-5.46,2.35)],[.03,.03],6,2,'brass',.2),tube([(-.2,-5.44,2.02),(.2,-5.44,2.18)],[.022]*2,6,2,'brass',.2)]
    o+=[xf(xf(q,(0,0,0),(pi/2,0,0)),(0,-5.32,2.62)) for q in [lathe([(.3,-.08),(.36,-.04),(.38,.12),(.44,.3),(.4,.32),(.33,.16)],24,'brass',.3),lathe([(.0,.16),(.33,.15)],24,'glow_sun',.3)]]
    # chimney, with a crown that has seen better balls
    o+=[xf(q,(0,-4.45,3.35)) for q in [T(lathe([(.42,.0),(.34,.12),(.28,.3),(.27,1.0),(.33,1.25),(.46,1.46),(.5,1.56),(.44,1.6),(.32,1.5),(.24,1.1)],24,'iron',.6,lambda a,t,r,z:(r,z+(.08*abs(math.sin(a*4)) if t>.6 else 0))),.5,.44,.5),lathe([(.3,1.1),(.36,1.12),(.36,1.2),(.32,1.22)],24,'brass',.3),lathe([(.3,.26),(.33,.28),(.3,.34)],24,'brass',.3)]]
    o+=[xf(q,(0,-1.9,3.42)) for q in [lathe([(.52,.0),(.44,.1),(.42,.45),(.36,.68),(.22,.82),(.06,.88),(.05,.98),(0,1.0)],24,'brass',.5)]]+[xf(q,(0,.9,3.45)) for q in [T(lathe([(.4,.0),(.34,.08),(.33,.4),(.24,.54),(0,.58)],20,'iron',.5),.42,.62,.56),*[lathe([(.05,.5),(.05,.86),(.08,.88),(.0,.9)],8,'brass',.2)]]]
    o+=[xf(q,(.34,2.1,3.5)) for q in [lathe([(.05,.0),(.05,.24),(.1,.3),(.1,.36),(.03,.4),(.0,.4)],10,'brass',.2)]]
    # running boards, splashers, pipes, the handrail
    for s in(-1,1):
        o+=[T(box('iron',(s*1.24,-.6,1.72),(.62,9.0,.07),ts=.8),*K),T(box('iron',(s*1.53,-.6,1.62),(.05,9.0,.2),ts=.8,bv=0),1.3,.32,.26),rail_([(s*1.08,-4.9,2.95),(s*1.1,3.4,2.95)],.028)]+[prim('sph','brass',(s*1.07,y,2.95),(.09,.09,.09),ts=.1,seg=6) for y in(-4.6,-2.6,-.6,1.4,3.2)]
        for y in(-1.9,.2,2.3): o.append(T(tube([(s*1.22,y+1.04*math.cos(a),1.02+1.04*math.sin(a)) for a in [pi*.2+i*pi*.6/9 for i in range(10)]],[.1]*10,4,mat='iron',ts=.5,raw=True,flat=2.6,up=(1,0,0)),.42,.62,.56))
        o+=[T(xf(cyl('iron',(0,0,0),(.8,.8,1.5),(pi/2,0,0),ts=.7,seg=18),(s*1.28,-3.9,1.08)),.42,.62,.56),xf(cyl('brass',(0,0,0),(.84,.84,.07),(pi/2,0,0),ts=.4,seg=18),(s*1.28,-3.16,1.08)),xf(cyl('brass',(0,0,0),(.84,.84,.07),(pi/2,0,0),ts=.4,seg=18),(s*1.28,-4.64,1.08)),xf(prim('sph','iron',(0,0,0),(.6,.3,.6),ts=.4,seg=10),(s*1.28,-4.68,1.08))]
        o+=[rail_([(s*1.05,-4.2,2.2),(s*1.25,-4.1,1.9),(s*1.26,-3.95,1.5)],.07,'copper',8,10),rail_([(s*1.0,3.0,3.1),(s*1.06,1.0,3.0),(s*1.04,-.4,2.7),(s*1.12,-1.0,2.2)],.035,'copper',6,14)]
    # the front end: buffers, a cowcatcher made by somebody who had seen a whale
    o+=[T(box('beam',(0,-5.25,1.18),(2.9,.2,.5),ts=.8),1.7,.42,.34)]+[xf(q,(s*.95,-5.3,1.18)) for s in(-1,1) for q in [xf(cyl('iron',(0,0,0),(.26,.26,.5),(pi/2,0,0),ts=.4,seg=12),(0,-.2,0)),xf(cyl('iron',(0,0,0),(.56,.56,.07),(pi/2,0,0),ts=.4,seg=18),(0,-.48,0))]]
    for i in range(9): x=(i-4)*.31; o.append(T(tube([(x,-5.3,.92),(x*.9,-5.9-.5*(1-abs(i-4)/4.6),.5),(x*.86,-6.2-.75*(1-abs(i-4)/4.6),.12)],[.05,.05,.012],5,8,'bone',.4),1.4,1.3,1.15))
    o+=[xf(q,(s*1.15,-5.3,1.72)) for s in(-1,1) for q in [box('iron',(0,0,.02),(.3,.26,.06),ts=.2),box('brass',(0,0,.2),(.24,.22,.3),ts=.2),xf(lathe([(.0,.02),(.09,.02)],14,'glow_red',.2),(0,-.115,.2),(pi/2,0,0)),lathe([(.1,.34),(.06,.42),(.03,.46)],10,'brass',.2)]]
    # the cab
    o+=[T(box('iron',(s*1.38,4.3,2.6),(.07,1.7,1.2),ts=.8,bv=0),.42,.62,.56) for s in(-1,1)]+[T(box('iron',(s*1.38,y,3.7),(.07,.14,1.1),ts=.6,bv=0),.42,.62,.56) for s in(-1,1) for y in(3.52,4.3,5.08)]+[T(box('iron',(0,3.5,3.75),(2.7,.07,1.2),ts=.8,bv=0),.42,.62,.56)]+[xf(lathe([(.0,.0),(.2,.0)],16,'win_amber',.3),(s*.86,3.45,3.85),(pi/2,0,0)) for s in(-1,1)]+[xf(tube([(.21*math.cos(a),0,.21*math.sin(a)) for a in [i*pi/9 for i in range(19)]],[.03]*19,5,mat='brass',ts=.2,raw=True),(s*.86,3.44,3.85)) for s in(-1,1)]
    rf=[]; 
    for i in range(9): a=-1.0+i*.25; rf.append((1.62*math.sin(a*1.0),4.02+.42*math.cos(a)))
    vs=[(x,y,z) for y in(3.2,5.5) for x,z in rf]; m=mk('rf',vs,[(i,i+1,i+10,i+9) for i in range(8)],'iron'); mod(m,'SOLIDIFY',thickness=.06); boxuv(m,.8); o.append(T(m,.5,.44,.52)); o+=[T(box('iron',(0,4.4,1.62),(2.7,2.2,.1),ts=.8,bv=0),*K),box('win_amber',(0,3.57,2.35),(.7,.02,.5),bv=0)]
    o+=[T(box('iron',(s*.62,-.6,1.15),(.12,9.6,.5),ts=.8,bv=0),.45,.4,.45) for s in(-1,1)]+[box('brass',(s*1.42,4.3,2.62),(.03,1.1,.36),ts=.5)for s in(-1,1)]
    return o
@p5(aod=.8,cut=2.2)
def dt_tender(): 
    G=(.42,.62,.56); o=[T(box('iron',(0,0,1.5),(2.8,5.6,.14),ts=.8),.5,.44,.5)]+[T(box('iron',(s*1.36,0,2.2),(.08,5.4,1.35),ts=.9,bv=0),*G) for s in(-1,1)]+[T(box('iron',(0,2.7,2.2),(2.8,.08,1.35),ts=.9,bv=0),*G),T(box('iron',(0,-2.7,1.95),(2.8,.08,.85),ts=.9,bv=0),*G)]+[rail_([(s*1.4,-2.7,2.9),(s*1.42,2.7,2.9)],.05,'brass') for s in(-1,1)]+[box('brass',(s*1.415,0,2.2),(.02,3.6,.06),ts=.5,bv=0) for s in(-1,1)]
    R.seed(4); h=rough(prim('ico','rock',(0,0,2.35),(2.7,5.3,1.9),ts=.9,sub=3),.22,1.6,3); o.append(T(h,.16,.15,.2)); o+=[T(sharp(rough(prim('ico','rock',(x,y,2.35+.86*math.sqrt(max(0,1-(x/1.35)**2-(y/2.65)**2))),(ru(.35,.7),ru(.35,.7),ru(.25,.45)),(ru(0,3),ru(0,3),0),ts=.5,sub=1),.06,3,i),20),.14,.13,.18) for i in range(26) for x,y in [(ru(-1,1),ru(-2.2,2.2))]]
    return o+[xf(q,(0,y,0)) for y in(-1.5,1.5) for q in dt_bogie()]
def bow_side(z0=1.12,z1=3.1): return [(1.42,z0),(1.5,z0+.35),(1.52,(z0+z1)/2),(1.5,z1)]
@p5(aod=.8,cut=0)
def dt_car(): # one carriage, 14 long, Y along the track, the lit side out both ways. Top of the roof at 4.1
    W=1.5; H=14.0; o=[]; P=(1.25,.34,.3)
    for s in(-1,1):
        o+=[T(box('planks',(s*W,0,1.52),(.09,H,.8),ts=1.1,bv=0),*P),T(box('planks',(s*W,0,3.13),(.09,H,.34),ts=1.1,bv=0),1.35,1.15,.8),T(box('beam',(s*(W+.03),0,1.94),(.08,H,.07),ts=.8,bv=0),1.3,1.0,.5),T(box('beam',(s*(W+.03),0,1.1),(.08,H,.08),ts=.8,bv=0),.6,.4,.4),box('brass',(s*(W+.05),0,1.72),(.012,H-.8,.03),ts=.6,bv=0)]
        for i in range(8):
            y=-H/2+.875+i*1.75; o+=[T(box('planks',(s*W,y+dy,2.45),(.09,.34,1.04),ts=1.1,bv=0),*P) for dy in(-.71,.71)]+[box('win_amber',(s*(W-.02),y,2.45),(.02,1.08,1.0),bv=0),box('beam',(s*(W+.02),y,2.45),(.03,.04,1.0),ts=.4,bv=0),tube([(s*(W+.05),y+q[0]*.54,2.45+q[1]*.5) for q in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],[.022]*5,4,mat='brass',ts=.3,raw=True)]
            if i%2==0: o+=[box('brass',(s*(W+.07),y+.86,1.78),(.05,.03,.16),ts=.1,bv=0),T(box('beam',(s*(W+.045),y+.875,2.2),(.02,.02,2.1),ts=.4,bv=0),.4,.2,.2)]
        o+=[T(box('beam',(s*(W+.22),0,.62),(.34,H-1.5,.05),ts=.8),.7,.55,.45)]
    n=13; pr=[(1.66*math.sin(-pi/2*.98+i*pi*.98/(n-1)),3.3+.8*max(0,math.cos(-pi/2*.98+i*pi*.98/(n-1)))**.62) for i in range(n)]; vs=[(x,y,z) for y in(-H/2-.12,-H/4,0,H/4,H/2+.12) for x,z in pr]; uv=[(j*H/4/1.4,i*.3) for j in range(5) for i in range(n)]; r_=mk('r',vs,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(4) for i in range(n-1)],'iron',uv); fixn(r_); r_.data.update()
    if sum(f.normal.z*f.area for f in r_.data.polygons)<0: flip(r_)
    o.append(T(r_,.6,.55,.72)); o+=[T(tube([(x,y,z+.01) for x,z in pr],[.045]*n,4,mat='iron',ts=.5,raw=True),.5,.45,.6) for y in(-H/2-.1,-H/4,0,H/4,H/2+.1)]
    o+=[T(box('planks',(0,s*H/2,2.2),(2.9,.08,2.3),ts=1.1,bv=0),*P) for s in(-1,1)]+[T(box('iron',(0,0,.98),(2.6,H,.2),ts=.8,bv=0),.5,.45,.5)]+[T(tube([(0,s*(H/2+.05),1.0),(0,s*(H/2+.4),.98)],[.1,.13],7,3,'iron',.4),.6,.5,.5) for s in(-1,1)]
    return o+[xf(q,(0,y,0)) for y in(-4.6,4.6) for q in dt_bogie()]
@p5(aod=.5)
def dt_vent(): return [T(lathe([(.2,-.2),(.18,.2),(.16,.3),(.3,.34),(.3,.44),(.12,.56),(0,.58)],14,'iron',.4),.7,.65,.8)]
@p5(aod=.5)
def dt_stove(): return [T(tube([(0,0,-.3),(0,0,.75)],[.12,.11],10,3,'iron',.4),.6,.5,.5),T(lathe([(.24,.72),(.2,.86),(.04,.98),(0,1.0)],12,'iron',.4),.6,.5,.5)]
@p5(aod=.6)
def dt_track(): # 4 long along Y, rail heads at .2
    R.seed(6); return [T(box('iron',(s*.78,0,.13),(.09,4.02,.14),ts=.6,bv=.01),1.5,1.4,1.6) for s in(-1,1)]+[T(rough(box('beam',(ru(-.04,.04),-1.6+i*.8,.0),(2.5,.26,.16),(0,0,ru(-.03,.03)),ts=.9),.012,3,i),.8,.62,.55) for i in range(5)]
@p5(aod=.7)
def dt_pole(): # telegraph. Somebody is always saying something
    o=[rough(tube([(0,0,-.5),(.04,0,4),(0,0,8.4)],[.15,.12,.09],8,8,'bark',.9),.02,3,1)]+[T(box('beam',(0,0,z),(w,.12,.12),ts=.7),.8,.65,.6) for z,w in((7.9,2.2),(7.35,1.7))]+[lathe([(.0,.0),(.05,.0),(.06,.08),(.03,.15),(0,.16)],8,'porcelain',.1) for _ in range(6)]
    for q,(x,z) in zip(o[-6:],((-1.0,7.96),(-.5,7.96),(.5,7.96),(1.0,7.96),(-.75,7.41),(.75,7.41))): xf(q,(x,0,z))
    return o
@p5(aod=.8)
def dt_signal(): # the post; the arm is its own piece and hangs at (0,-.16,5.2)
    o=[T(tube([(0,0,-.3),(0,0,5.9)],[.14,.1],8,6,'beam',.8),1.6,1.5,1.4),lathe([(.12,5.9),(.16,5.96),(.08,6.1),(.05,6.4),(0,6.5)],10,'iron',.4)]+[tube([(.3,.1,0),(.3,.1,5.0)],[.02]*2,5,2,'iron',.4),tube([(.52,.1,0),(.52,.1,5.0)],[.02]*2,5,2,'iron',.4)]+[tube([(.3,.1,.4+i*.42),(.52,.1,.4+i*.42)],[.014]*2,4,2,'iron',.3) for i in range(11)]+[box('iron',(-.02,.05,4.95),(.5,.5,.05),ts=.4)]
    return o+[xf(q,(0,.12,5.2)) for q in [box('iron',(0,0,0),(.24,.22,.34),ts=.3),lathe([(.12,.17),(.05,.27),(0,.28)],8,'iron',.3)]]
@p5(aod=.4,ground=False)
def dt_arm(): return [T(box('planks',(.85,0,0),(1.35,.04,.3),ts=.6),2.2,.35,.25),T(box('planks',(1.3,-.003,0),(.12,.045,.302),ts=.6,bv=0),1.6,1.5,1.4),T(flat('iron',[(-.42,-.2),(.2,-.16),(.2,.16),(-.42,.2)],0,.04),.8,.8,.8),xf(lathe([(.0,.0),(.13,.0)],14,'glow_red',.2),(-.24,-.03,.0),(pi/2,0,0)),box('iron',(0,0,0),(.1,.14,.1),ts=.2)]
@p5(aod=1.4,cut=3)
def dt_tunnel(): # 7.4 across at the feet, 8 high inside; the hill comes with it
    o=[]; R.seed(9)
    pts=[(-3.7,0),(-3.7,3.6)]+[(-3.7*math.cos(a),3.6+3.7*math.sin(a)) for a in [i*pi/13 for i in range(1,13)]]+[(3.7,3.6),(3.7,0)]
    for i in range(len(pts)-1):
        (x0,z0),(x1,z1)=pts[i],pts[i+1]; mx,mz=(x0+x1)/2,(z0+z1)/2; L=math.hypot(x1-x0,z1-z0); a=math.atan2(z1-z0,x1-x0); n=max(1,round(L/1.0))
        for k in range(n): t=(k+.5)/n; q=box('wall',(0,0,.42),(L/n*1.04,1.3,.95),ts=2.2,bv=.05); rough(q,.03,2,i*3+k); o.append(xf(q,(x0+(x1-x0)*t,0,z0+(z1-z0)*t),(0,-a,0)))
    o+=[T(box('wall',(s*6.6,.35,4.6),(4.4,1.0,10.4),ts=2.6,bv=.04),.8,.8,.9) for s in(-1,1)]+[T(box('wall',(0,.35,9.0),(8.9,1.0,1.8),ts=2.6,bv=.04),.8,.8,.9),box('wall',(0,-.1,10.1),(18,1.7,.6),ts=2.4,bv=.06)]
    face=[(-9,10),(9,10)]
    o+=[T(q,1,1,1) for q in [lathe([(.0,.5),(.55,.44),(.7,.1),(.7,.0)],16,'handstone',1.2)]]; o[-1]=xf(o[-1],(0,-.75,8.1),(pi/2,0,0)); o+=[xf(boulder(4.2,(1.3,.8,1.1),30+i,ts=4,sub=3),(x,3.2,z)) for i,(x,z) in enumerate(((-9,7),(9,7.5),(-3.5,12.5),(4,12.8)))]
    return o
@p5(aod=1.2,cut=2.5)
def dt_bridge(): # low. Somebody has painted MIND YOUR HAT on it, in effect
    o=[box('wall',(s*3.6,0,3.0),(1.3,3.0,6.4),ts=2.4,bv=.05) for s in(-1,1)]+[T(box('beam',(0,y,6.35),(8.4,.34,.5),ts=1.2),.8,.6,.55) for y in(-1.2,0,1.2)]+[T(box('planks',(0,0,6.7),(8.6,3.2,.14),ts=1.2),.9,.75,.7)]+[T(box('beam',(x,s*1.5,7.25),(.12,.12,1.0),ts=.6),.8,.6,.55) for x in(-3.9,-2.6,-1.3,0,1.3,2.6,3.9) for s in(-1,1)]+[T(box('beam',(0,s*1.5,7.75),(8.6,.14,.12),ts=.8),.8,.6,.55) for s in(-1,1)]
    for i in range(9): o.append(T(box('planks',(-2.7+i*.675,-1.42,6.35),(.34,.05,.52),(0,.0,0),ts=.6,bv=0),*((1.9,1.6,.5) if i%2 else (.15,.14,.16))))
    return o
@p5(aod=.9,cut=2.5)
def dt_gantry(): # 7 wide, 7.6 high, for hanging signals off
    o=[]
    for s in(-1,1): o+=[tube([(s*3.5+dx,dy,0),(s*3.5+dx*.7,dy*.7,7.2)],[.06,.05],5,4,'iron',.6) for dx in(-.3,.3) for dy in(-.3,.3)]+[tube([(s*3.5+(-1)**i*.28,-.28,.2+i*.78),(s*3.5-(-1)**i*.28,-.28,.98+i*.78)],[.025]*2,4,2,'iron',.5) for i in range(9)]
    o+=[tube([(-3.8,dy,z),(3.8,dy,z)],[.06]*2,5,8,'iron',.6) for dy in(-.24,.24) for z in(6.7,7.3)]+[tube([(-3.4+i*.62,-.24,6.7+.6*(i%2)),(-3.4+(i+1)*.62,-.24,6.7+.6*((i+1)%2))],[.025]*2,4,2,'iron',.5) for i in range(11)]; return o
@p5(aod=.8,cut=2)
def dt_canopy(): # 6 long along X, posts at y=1.4; it only ever kept the rain off the timetable
    o=[]
    for x in(-2.9,2.9): o+=[lathe([(.22,.0),(.2,.18),(.1,.3),(.075,.9),(.07,3.1),(.12,3.2),(.16,3.35),(.1,3.4)],12,'iron',.5)]; o[-1]=xf(T(o[-1],.42,.8,.62),(x,1.2,0)); o+=[T(tube([(x,1.2,2.5),(x,.7,3.0),(x,-.1,3.35),(x,-.9,3.5)],[.05,.045,.04,.03],6,12,'iron',.4),.42,.8,.62),T(tube([(x,.75+.22*math.cos(a),2.96+.22*math.sin(a)) for a in [i*pi/8 for i in range(17)]],[.022]*17,5,mat='iron',ts=.3,raw=True),.42,.8,.62)]
    o+=[T(box('shingle',(0,.55,3.72),(6.1,1.9,.08),(.28,0,0),ts=1.6),.8,.7,1.0),T(box('shingle',(0,-.95,3.85),(6.1,1.5,.08),(-.22,0,0),ts=1.6),.8,.7,1.0)]
    for i in range(20): x=-2.92+i*.308; o.append(T(flat('planks',[(x-.14,.0),(x+.14,.0),(x+.14,-.3),(x,-.48),(x-.14,-.3)],-1.68,.03),*((1.3,1.15,.8) if i%2 else (1.3,.4,.34))))
    for q in o[-20:]: xf(q,(0,0,3.74))
    return o+[T(box('beam',(0,-1.66,3.74),(6.1,.08,.12),ts=.7),.9,.6,.45)]
@p5(aod=.6,cut=0)
def dt_clock(): # two faces and it is one minute to twelve on both. Hands are their own piece: pivot at (0,-.34,3.5)
    o=[xf(q,(0,0,0)) for q in [T(lathe([(.34,.0),(.3,.22),(.16,.36),(.1,.7),(.085,2.3),(.14,2.45),(.2,2.6),(.12,2.72)],16,'iron',.6),.42,.8,.62)]]
    o+=[T(xf(lathe([(.72,-.2),(.75,-.1),(.75,.1),(.72,.2)],32,'iron',.5),(0,0,3.5),(pi/2,0,0)),.42,.8,.62)]
    for s in(-1,1): o+=[xf(q,(0,0,3.5),(0,0,0 if s<0 else pi)) for q in [xf(lathe([(.0,.25),(.66,.25)],32,'glow_sun',.5,face='up'),(0,0,0),(pi/2,0,0)),xf(lathe([(.64,.1),(.74,.12),(.78,.24),(.74,.32),(.67,.3),(.65,.22)],32,'brass',.4),(0,0,0),(pi/2,0,0)),*[T(xf(box('velvet',(0,-.27,.55),(.045 if i%3 else .08,.012,.13 if i%3 else .18),ts=.1,bv=0),(0,0,0),(0,i*pi/6,0)),.06,.05,.1) for i in range(12)]]]
    return o+[lathe([(.3,4.2),(.18,4.3),(.08,4.5),(.05,4.75),(0,4.8)],12,'brass',.3)]
@p5(aod=.2,ground=False,cut=0)
def dt_hand(): return [T(flat('velvet',[(-.03,-.12),(.03,-.12),(.045,.3),(0,.56),(-.045,.3)],0,.02),.06,.05,.1),prim('sph','brass',(0,-.01,0),(.08,.04,.08),ts=.1,seg=8)]
@p5(aod=.2,ground=False,cut=0)
def dt_hand2(): return [T(flat('velvet',[(-.04,-.1),(.04,-.1),(.07,.18),(0,.36),(-.07,.18)],0,.02),.06,.05,.1)]
@p5(aod=.6)
def dt_sign(): # a station nameboard; the name goes on in the game
    return [T(box('planks',(0,0,1.75),(3.2,.08,.66),ts=.9),.3,.3,.75),T(box('porcelain',(0,-.045,1.75),(3.0,.02,.48),ts=.6,bv=0),1.35,1.25,1.0)]+[T(tube([(s*1.5,.05,0),(s*1.5,.05,2.25)],[.07,.06],7,4,'beam',.6),.9,.65,.5) for s in(-1,1)]+[prim('sph','beam',(s*1.5,.05,2.32),(.17,.17,.17),ts=.3,seg=8) for s in(-1,1)]
@p5(aod=.6)
def dt_barrow(): return [T(box('planks',(0,.1,.42),(.9,1.6,.05),ts=.7),1,.75,.55)]+[T(tube([(s*.4,-1.3,.8),(s*.4,-.7,.46),(s*.4,.9,.42)],[.03,.035,.035],6,8,'beam',.5),.9,.6,.45) for s in(-1,1)]+[xf(q,(s*.42,.45,.24)) for s in(-1,1) for q in wheel_(.22,.025,6,(1.2,.4,.3),.05,12)]+case_(-.12,.2,.45,.6,.5,.3,(.9,.45,.28),.2)+case_(.1,-.35,.45,.5,.4,.22,(.35,.55,.8),-.2)+[rail_([(-.4,.9,.45),(-.4,.92,1.1),(.4,.92,1.1),(.4,.9,.45)],.022,'iron')]
@p5(aod=.9,cut=2)
def dt_buffer(): return [T(box('beam',(s*.78,.0,.9),(.26,.3,1.8),ts=.7),.9,.6,.5) for s in(-1,1)]+[T(box('beam',(0,-.2,1.2),(2.8,.34,.42),ts=.8),1.8,.42,.34),T(tube([(-.78,.1,1.5),(-.78,1.8,.1)],[.1]*2,6,3,'beam',.6),.9,.6,.5),T(tube([(.78,.1,1.5),(.78,1.8,.1)],[.1]*2,6,3,'beam',.6),.9,.6,.5)]+[xf(cyl('iron',(0,0,0),(.5,.5,.3),(pi/2,0,0),ts=.4,seg=14),(s*.95,-.45,1.2)) for s in(-1,1)]+[xf(lathe([(.0,.02),(.12,.02)],14,'glow_red',.2),(0,-.4,1.65),(pi/2,0,0)),box('iron',(0,-.28,1.65),(.3,.2,.34),ts=.3)]
@p5(aod=.9,cut=2)
def dt_hut(): # tickets. There has not been anybody in it since tickets
    o=[T(box('planks',(0,0,1.3),(2.4,1.9,2.6),ts=1.1),.5,.85,.65)]+[T(box('beam',(sx*1.2,sy*.95,1.3),(.14,.14,2.6),ts=.7),.9,.75,.5) for sx in(-1,1) for sy in(-1,1)]+[T(box('shingle',(0,s*.62,2.86),(2.9,1.6,.09),(s*.42*-1,0,0),ts=1.5),.9,.7,.9) for s in(-1,1)]+[box('win_amber',(0,-.96,1.55),(.9,.03,.8),bv=0),*[T(box('beam',(x,-.98,1.55),(.05,.05,.86),ts=.4,bv=0),.9,.75,.5) for x in(-.45,-.15,.15,.45)],T(box('beam',(0,-1.05,1.1),(1.2,.3,.07),ts=.5),1.1,.8,.5),T(box('planks',(0,-1.0,2.25),(1.3,.05,.3),ts=.5),.3,.3,.75)]
    return o+[tube([(.7,.5,2.8),(.7,.5,3.7)],[.1,.09],8,3,'iron',.4),T(box('paper',(-.86,-.97,1.7),(.36,.02,.5),(0,.06,0),ts=.3,bv=0),1.4,1.3,1.0)]

# ================================================================ the sleeping car. All of this is on, in, or beside one bed
@p5(aod=1.2,cut=0)
def dt_pillow(): # the size of a small hill, and as hard to get to the top of
    o=lathe([(.0,.0),(3.2,.2),(4.6,.9),(4.4,1.7),(3.0,2.5),(1.2,2.75),(0,2.7)],40,'cloth',1.6,lambda a,t,r,z:(r*(1.45*abs(math.sin(a))**.6*(1 if math.sin(a)>0 else -1)),-r*.95*abs(math.cos(a))**.6*(1 if math.cos(a)>0 else -1),z*(1+.1*math.sin(a*3+r)))); rough(o,.14,.5,2); o=T(o,1.7,1.65,1.75); R.seed(3)
    fr=[]; 
    for i in range(44):
        a=i*2*pi/44; sa,ca=math.sin(a),math.cos(a); x=4.6*1.45*abs(sa)**.6*(1 if sa>0 else -1); y=-4.6*.95*abs(ca)**.6*(1 if ca>0 else -1); fr.append(T(tube([(x*.98,y*.98,.95),(x*1.05,y*1.06,1.05+.12*math.sin(i*2.4)),(x*1.1,y*1.12,.88+.12*math.sin(i*1.7))],[.3,.34,.16],5,4,'cloth',.6,.24),1.5,1.35,1.6))
    return [o]+fr
@p5(aod=1.0,cut=0)
def dt_tuft(): # what holds a quilt down. And what throws you off it. Radius 1.3
    o=lathe([(1.45,-.3),(1.3,.05),(1.08,.3),(.72,.42),(.4,.36),(.0,.3)],30,'velvet',.8,lambda a,t,r,z:(r*(1+.035*math.cos(a*10)*(1-t)),z)); return [T(o,2.2,.5,.75),*[T(tube([(1.42*math.sin(a),-1.42*math.cos(a),-.16) for a in [i*pi/14 for i in range(29)]],[.09]*29,6,mat='cloth',ts=.4,raw=True,cap=False,mod=lambda q,t:1+.18*math.sin(t*150)),1.9,1.5,.7)],T(prim('sph','brass',(0,0,.34),(.5,.5,.2),ts=.3,seg=14),1,1,1)]
@p5(aod=1.5,cut=0,ground=False)
def dt_sleeper(): # head on the pillow, facing up and a bit this way: chin -Y. About twelve across the ears
    b=blob([sph((0,2.0,0),3.6,(1,1.12,.92),sub=3),sph((0,-1.6,-.5),2.7,(1,.85,.82),sub=3),sph((-1.9,-.3,.7),1.35,(1,1,.8)),sph((1.9,-.3,.7),1.35,(1,1,.8)),caps((0,1.6,2.7),(0,.2,4.1),.55,.95),sph((-.62,.1,3.55),.6),sph((.62,.1,3.55),.6),sph((0,-2.7,.6),1.0,(1.5,.8,.7)),caps((-1.7,2.1,2.75),(1.7,2.1,2.75),.42,.42)],.17,5200,'skin',1.6,3,noise_=.03,nf=1.2); bv=BVHTree.FromPolygons([v.co for v in b.data.vertices],[tuple(q.vertices) for q in b.data.polygons]); Z=lambda x,y:bv.ray_cast(V((x,y,20)),V((0,0,-1)))[0].z; o=[T(b,1.35,1.05,.92)]
    for s in(-1,1): 
        o+=[T(blob([sph((s*3.55,1.0,-.1),1.0,(.35,.9,1.1)),caps((s*3.6,1.7,.5),(s*3.65,.2,.8),.28,.3)],.12,420,'skin',1,2),1.3,.95,.85)]
        o+=[T(tube([(s*x,y,Z(s*x,y)-.12) for x,y in((.85,1.05),(1.4,.88),(1.95,.98),(2.35,1.2))],[.16,.3,.27,.1],8,14,'skin',.8),1.25,.92,.82),T(tube([(s*x,y,Z(s*x,y)+.12) for x,y in((.8,.9),(1.4,.66),(2.0,.78),(2.45,1.1))],[.04,.07,.07,.03],5,14,'velvet',.3),.5,.25,.25)]+[T(tube([(s*(.95+i*.3),.74-.05*math.sin(i*1.05),Z(s*(.95+i*.3),.7)+.14),(s*(1.0+i*.36),.34,Z(s*(1.0+i*.36),.34)+.3)],[.05,.012],4,3,'hair',.3),.6,.5,.5) for i in range(5)]
        o+=[T(tube([(s*x,y,Z(s*x,y)+.12) for x,y in((.6,1.75),(1.3,2.05),(2.05,1.95),(2.6,1.6))],[.24,.42,.34,.08],8,16,'hair',.4,.7,mod=lambda a,t:1+.16*math.sin(a*4+t*30)),1.7,1.65,1.7)]
    # nightcap, with the tassel gone over the side
    o+=[T(lathe([(3.05,.0),(3.35,.35),(3.3,.8),(3.0,1.0)],34,'cloth',1.0,lambda a,t,r,z:(r*(1+.025*math.sin(a*9)),z)),1.7,1.6,1.5)]; o[-1]=xf(o[-1],(0,3.0,.1),(-pi/2+.28,0,0)); c=tube([(0,3.7,.4),(.3,5.3,.8),(1.8,6.5,.5),(3.7,6.6,-.9),(4.8,5.8,-2.4)],[3.1,2.5,1.6,.85,.36],26,22,'quilt',2.4,mod=lambda a,t:1+.05*math.sin(a*5+t*14)); o+=[T(c,.7,.62,1.5),T(rough(prim('ico','cloth',(4.95,5.6,-2.75),(1.3,1.3,1.3),ts=.4,sub=3),.18,4,2),1.8,1.6,1.2)]
    return o
@p5(aod=.6,ground=False,cut=0)
def dt_stache(): # blows about on its own. Origin under the nose
    o=[]
    for s in(-1,1):
        for k in range(4): o.append(T(tube([(s*.12,.1-.12*k,.1-.1*k),(s*(1.1+.1*k),-.2-.22*k,.22-.12*k),(s*(2.3-.1*k),-.05-.3*k,-.25-.16*k),(s*(3.0-.35*k),.35-.36*k,-.5-.2*k)],[.3,.42,.28,.04],7,14,'hair',.4,.62,mod=lambda a,t,k=k:1+.14*math.sin(a*3+t*24+k)),1.65,1.55,1.5))
    return o
@p5(aod=1.2,cut=3)
def dt_bedpost(): # sixteen high; there is a pineapple on it, for luck
    o=lathe([(.95,-1),(.95,1.6),(1.1,1.8),(1.1,2.2),(.6,2.5),(.5,3.2),(.8,4.4),(.86,5.4),(.6,7.2),(.46,8.6),(.62,8.9),(.62,9.2),(.42,9.5),(.4,11.6),(.66,12.0),(.7,12.3),(.4,12.6)],22,'beam',1.8); p=lathe([(.3,12.6),(.72,13.0),(.86,13.8),(.7,14.8),(.3,15.4),(0,15.6)],20,'beam',.9,lambda a,t,r,z:(r*(1+.09*math.sin(a*8+z*5)*math.sin(a*8-z*5)),z)); return [T(o,1.05,.68,.5),T(p,1.3,.95,.5)]+[T(tube([(0,0,15.3),(.35*math.cos(a),.35*math.sin(a),16.2),(.8*math.cos(a),.8*math.sin(a),16.3)],[.16,.13,.02],5,8,'beam',.6),1.0,1.1,.5) for a in [i*pi/3 for i in range(6)]]
@p5(aod=1.4,cut=3.2)
def dt_headb(): # the head of the bed: 34 wide, and carved by somebody who was paid by the owl
    W=34; pts=[(-W/2,-2),(-W/2,9)]+[(-W/2+W*t,9+5*math.sin(pi*t)+1.2*math.cos(t*pi*4)-1.2) for t in [i/24 for i in range(25)]]+[(W/2,9),(W/2,-2)]
    o=[T(flat('planks',pts,0,1.0,ts=3.2),.95,.6,.45)]+[T(tube([(x,-.6,z) for x,z in pts[1:-1]],[.5]*(len(pts)-2),8,mat='beam',ts=1.6,raw=True),1.1,.72,.5)]
    for x in(-10,0,10): o+=[T(flat('planks',[(x-3.6,1),(x-3.6,7.2)]+[(x-3.6*math.cos(a),7.2+2.4*math.sin(a)) for a in [i*pi/10 for i in range(11)]]+[(x+3.6,1)],-.7,.3,ts=2.4),1.2,.78,.55)]+[T(tube([(x+3.8*math.cos(a),-.9,6+3.8*math.sin(a)*.98) for a in [i*pi/12 for i in range(13)]],[.2]*13,6,mat='beam',ts=1,raw=True),1.3,.9,.6)]
    for s in(-1,1): o+=[T(q,1.3,.95,.6) for q in [blob([sph((s*10,-1.1,4.2),1.5,(1,.6,1.25)),sph((s*10,-1.3,6.1),1.15,(1.1,.7,.95)),caps((s*10-.8,-1.2,6.9),(s*10-1.05,-1.2,7.6),.3,.1),caps((s*10+.8,-1.2,6.9),(s*10+1.05,-1.2,7.6),.3,.1)],.16,900,'beam',1.4,2)]]+[prim('sph','eye_amber',(s*10+d*.46,-2.06,6.2),(.56,.3,.56),ts=.3,seg=12) for d in(-1,1)]+[T(prim('ico','beam',(s*10,-2.15,5.7),(.3,.5,.5),ts=.4,sub=1),1.6,1.2,.6)]
    o+=[T(q,1.5,1.25,.7) for q in [lathe([(.0,.7),(1.4,.6),(1.9,.1)],30,'beam',1.2)]]; o[-1]=xf(o[-1],(0,-.7,5.6),(pi/2,0,0)); o+=[prim('sph','glow_moon',(0,-1.4,5.6),(2.2,.5,2.2),ts=1,seg=20)]
    return o
@p5(aod=1.4,cut=3)
def dt_table(): # the bedside table: 14 across, top at z=0, legs going down into where the slippers live
    return [T(cyl('planks',(0,0,-.5),(14,14,1.0),ts=2.6,seg=40,bv=.18),1.15,.75,.52),T(cyl('beam',(0,0,-1.6),(12,12,1.3),ts=2,seg=40),.8,.52,.4),T(tube([(7.0*math.cos(a),7.0*math.sin(a),-.5) for a in [i*pi/20 for i in range(41)]],[.32]*41,8,mat='beam',ts=1.2,raw=True,cap=False),1.2,.8,.55)]+[T(lathe([(.9,-2),(.6,-3.2),(1.0,-5),(.5,-9),(.8,-14),(1.1,-15)],16,'beam',1.8),.9,.58,.42)]+[T(lathe([(.0,.02),(4.2,.02),(4.3,.05)],36,'cloth',1.2,lambda a,t,r,z:(r*(1+.05*math.sin(a*12)*(1 if r>4 else 0)),z)),1.7,1.6,1.7)]
@p5(aod=.9,cut=0)
def dt_night(): # his candle: saucer, handle, forty years of dribble. Wick at z=5.3
    o=[T(lathe([(.0,.12),(2.3,.14),(2.7,.42),(2.85,.7),(2.7,.72),(2.4,.36),(.0,.3)],34,'brass',.9),1.1,.95,.8),tube([(2.6,0,.5),(3.7,.0,.8),(3.9,0,1.6),(3.2,0,1.9),(2.7,0,1.0)],[.2]*5,7,18,'brass',.5),lathe([(1.15,.3),(1.15,1.0),(1.25,1.05),(1.25,1.2),(1.1,1.25)],24,'brass',.6)]
    c=lathe([(1.0,.3),(1.02,2.0),(.98,3.6),(1.02,4.5),(.9,4.75),(.5,4.6),(0,4.55)],26,'wax',1.0,lambda a,t,r,z:(r*(1+.05*math.sin(a*3+z)),z+(.2*math.sin(a*2+1) if t>.6 and r>.6 else 0))); o.append(T(c,1.5,1.35,1.05)); R.seed(2)
    for i in range(13): a=ru(0,6.28); L=ru(.8,3.4); o.append(T(tube([(1.0*math.cos(a),1.0*math.sin(a),4.6),(1.12*math.cos(a),1.12*math.sin(a),4.5-L*.5),(1.08*math.cos(a),1.08*math.sin(a),4.5-L)],[.12,.15,.2],6,7,'wax',.6),1.5,1.35,1.05))
    return o+[T(tube([(0,0,4.5),(.05,0,5.0),(.16,0,5.3)],[.07,.06,.04],5,5,'velvet',.2),.2,.16,.2)]
@p5(aod=.8,cut=0)
def dt_tumbler(): # where they are supposed to be
    return [lathe([(.0,.12),(1.5,.12),(1.75,2.0),(1.95,4.4)],28,'jar',1),lathe([(.0,.0),(1.45,.0),(1.55,.14),(1.45,.2)],28,'porcelain',.6),T(lathe([(.0,2.9),(1.72,2.92)],28,'glow_blue',.6),.4,.6,.8),*[tube([((1.95)*math.cos(a),(1.95)*math.sin(a),4.4) for a in [i*pi/16 for i in range(33)]],[.06]*33,5,mat='porcelain',ts=.3,raw=True,cap=False)]]
def jaw_(up):
    s=1 if up else -1; n=11; pts=[(1.25*math.sin(-1.45+2.9*i/(n-1)),-1.35*math.cos(-1.45+2.9*i/(n-1))+.35,0) for i in range(n)]
    g=tube(pts,[.34]*n,9,26,'skin',.5,.9); o=[T(rough(g,.03,3,1),2.2,.55,.6),T(lathe([(.0,.1*s),(.8,.06*s),(1.02,.0)],22,'skin',.5,lambda a,t,r,z:(r*math.sin(a),-r*1.1*math.cos(a)+.12,z)),2.0,.5,.55)]
    for i in range(12):
        a=-1.36+2.72*i/11; w=.2 if abs(i-5.5)<2 else .17; h=.46 if abs(i-5.5)<2 else .36; q=box('porcelain',(0,0,-s*(.24+h/2)),(w*1.25,.2,h),ts=.3,bv=.05); o.append(T(xf(q,(1.27*math.sin(a),-1.37*math.cos(a)+.35,0),(0,0,a)),1.7,1.6,1.35))
    return o
@p5(aod=.4,ground=False,cut=0)
def dt_teethu(): return jaw_(True)
@p5(aod=.4,ground=False,cut=0)
def dt_teethl(): return jaw_(False)
@p5(aod=1.0,cut=0)
def dt_watch(): # his watch, open, leaning on the lamp. It says a minute to twelve. It is as big as a cartwheel
    o=[xf(q,(0,0,2.3),(-.22,0,0)) for q in [xf(lathe([(.0,-.2),(1.7,-.18),(2.05,.0),(2.0,.2),(1.86,.24)],36,'brass',.8),(0,0,0),(pi/2,0,0)),xf(lathe([(.0,.2),(1.86,.2)],36,'glow_white',.8,face='up'),(0,0,0),(pi/2,0,0)),tube([(.0,0,2.05),(0,0,2.5)],[.16,.2],10,3,'brass',.3),tube([(.36*math.cos(a),0,2.75+.36*math.sin(a)) for a in [i*pi/9 for i in range(19)]],[.07]*19,6,mat='brass',ts=.3,raw=True)]+[xf(T(box('velvet',(0,-.25,1.5),(.08 if i%3 else .14,.03,.34 if i%3 else .5),ts=.2,bv=0),.05,.05,.1),(0,0,0),(0,i*pi/6,0)) for i in range(12)]]
    o+=[xf(T(q,.05,.05,.1),(0,0,2.3),(-.22,0,0)) for q in [xf(flat('velvet',[(-.05,-.2),(.05,-.2),(.09,.9),(0,1.5),(-.09,.9)],-.28,.03),(0,0,0),(0,-.1,0)),flat('velvet',[(-.06,-.2),(.06,-.2),(.13,.5),(0,1.0),(-.13,.5)],-.31,.03)]]
    return o+[tube([(.2,.2,4.9),(1.4,.5,4.0),(2.4,.2,.4),(3.6,-.8,.12),(5.0,-.4,.12),(6.0,-1.2,.12)],[.09]*6,6,40,'brass',.3,mod=lambda a,t:1+.5*math.sin(t*190))]
@p5(aod=.9,cut=0)
def dt_specs(): # arches, if you are the right height
    o=[]
    for s in(-1,1): o+=[tube([(s*1.75+1.35*math.cos(a),0,1.45+1.35*math.sin(a)) for a in [i*pi/14 for i in range(29)]],[.11]*29,7,mat='brass',ts=.3,raw=True,cap=False),xf(lathe([(.0,.0),(1.32,.0)],28,'jar',1),(s*1.75,0,1.45),(pi/2,0,0)),tube([(s*3.1,0,1.7),(s*3.25,.3,1.7),(s*3.2,3.2,1.5),(s*3.0,4.4,.3)],[.09,.09,.08,.07],6,18,'brass',.3)]
    return o+[tube([(-.42,0,1.7),(0,0,2.05),(.42,0,1.7)],[.1]*3,7,10,'brass',.3)]
@p5(aod=.4)
def dt_sheep(): # number four million, two hundred and six. origin between the feet, facing -Y
    R.seed(8); b=blob([sph((0,.05,.62),.36,(1,1.35,.92)),*[sph((.3*math.cos(a)*math.cos(e),.05+.42*math.sin(a)*math.cos(e),.62+.28*math.sin(e)),.13) for a in [i*pi/5 for i in range(10)] for e in(-.35,.45)],*[sph((ru(-.14,.14),ru(-.3,.36),.9),.12) for _ in range(5)]],.035,1500,'cloth',.3,1,noise_=.012,nf=9); o=[T(b,1.75,1.7,1.65),T(blob([caps((0,-.42,.82),(0,-.66,.7),.11,.085),sph((0,-.4,.86),.12)],.025,300,'velvet',.3,2),.2,.18,.22),T(blob([sph((0,-.34,.98),.13,(1.1,.9,.7)),sph((.07,-.38,1.0),.07),sph((-.07,-.38,1.0),.07)],.03,200,'cloth',.3,1),1.8,1.7,1.65)]
    for s in(-1,1): o+=[prim('sph','eye_amber',(s*.085,-.52,.83),(.045,.04,.05),ts=.1,seg=8),T(tube([(s*.1,-.4,.9),(s*.24,-.42,.86)],[.045,.02],6,4,'velvet',.1,.5),.24,.2,.24)]+[T(tube([(s*.17,y,.42),(s*.17,y,.04)],[.05,.045],6,3,'velvet',.2),.2,.18,.22) for y in(-.22,.32)]
    return o+[T(prim('sph','cloth',(0,.56,.68),(.16,.16,.18),ts=.2,seg=8),1.75,1.7,1.65),T(tube([(.13*math.cos(a),-.4+.12*math.sin(a),.72) for a in [i*pi/8 for i in range(17)]],[.02]*17,5,mat='velvet',ts=.1,raw=True,cap=False),1.6,.3,.25),prim('sph','brass',(0,-.54,.62),(.08,.07,.09),ts=.1,seg=8)]
@p5(aod=.7)
def dt_stile(): # what they are supposed to be going over
    o=[T(tube([(s*1.7,0,-.2),(s*1.7,0,1.25)],[.12,.1],8,4,'bark',.7),1.6,1.4,1.2) for s in(-1,1)]+[T(tube([(-1.75,0,z),(0,-.03,z+.03),(1.75,0,z)],[.065]*3,7,8,'bark',.7),1.5,1.35,1.15) for z in(.35,.68,1.0)]+[T(tube([(-1.6,-.05,.3),(1.6,-.05,1.05)],[.05]*2,6,4,'bark',.7),1.4,1.25,1.1)]
    return o+[xf(q,(0,-.12,1.32)) for q in [T(box('planks',(0,0,0),(1.5,.06,.36),ts=.6),1.6,1.45,1.2)]]
@p5(aod=.5,ground=False,cut=0)
def dt_star(): # cut out of tin, on a thread
    P=[(.8*math.sin(i*pi/5)*(1 if i%2==0 else .42),.8*math.cos(i*pi/5)*(1 if i%2==0 else .42)) for i in range(10)]; vs=[(0,-.16,0),(0,.16,0)]+[(x,0,z) for x,z in P]; o=mk('st',vs,[(0,2+(i+1)%10,2+i) for i in range(10)]+[(1,2+i,2+(i+1)%10) for i in range(10)],'glow_sun'); sharp(o,10); boxuv(o,1); return [T(o,1,1,1),tube([(0,0,.75),(0,0,14)],[.015]*2,3,2,'iron',1)]
@p5(aod=.5,ground=False,cut=0)
def dt_moon(): # the big one
    n=26; A=[.62+i*(2*pi-1.24)/(n-1) for i in range(n)]; out=[(2.6*math.cos(a),2.6*math.sin(a)) for a in A]; inn=[]
    for x,z in out: # straight across to the bite that has been taken out of it
        a=math.atan2(z,x-1.15); inn.append((1.15+2.12*math.cos(a),2.12*math.sin(a)) if math.hypot(x-1.15,z)>2.12 else (x,z))
    vs=[(x,y,z) for y,L in((-.25,out),(-.25,inn),(.25,out),(.25,inn)) for x,z in L]; fs=[]
    for i in range(n-1): fs+=[(i,i+1,n+i+1,n+i),(2*n+i,3*n+i,3*n+i+1,2*n+i+1),(i,2*n+i,2*n+i+1,i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
    mo=mk('mo',vs,fs,'glow_moon'); weld(mo,.001); fixn(mo); boxuv(mo,1); sharp(mo,40)
    o=[T(mo,1,1,1)]; fc=[T(tube([(-1.75,-.3,.62),(-1.55,-.34,.5),(-1.3,-.3,.62)],[.05]*3,5,8,'iron',.3),.3,.25,.4),T(tube([(-1.35,-.3,-.7),(-1.6,-.36,-.95),(-1.95,-.3,-.95)],[.05]*3,5,8,'iron',.3),.3,.25,.4)]; return o+fc+[tube([(0,0,2.6),(0,0,16)],[.02]*2,3,2,'iron',1)]
# ================================================================ the mail
def env_(w=.36,h=.23,c=(1.6,1.45,1.15),seal=(1.6,.2,.15),d=.014): return [T(box('paper',(0,0,0),(w,h,d),ts=.4,bv=.002),*c),T(flat('paper',[(-w/2,h/2),(w/2,h/2),(0,-.01)],0,.004),*[q*.86 for q in c]),T(lathe([(.0,.009),(.022,.008),(.026,.0)],10,'wax',.1),*seal)]
@p5(aod=.1,ground=False,cut=0,floor=.6)
def dt_env(): # flat, wings are the flap
    e=env_(); xf(e[1],(0,0,d_),(-pi/2,0,0)); xf(e[1],(0,0,0),(0,0,0)); xf(e[2],(0,.0,d_)); return e
d_=.0085
def env(c,seal,x,y,z,rz=0,rx=0,ry=0,w=.36,h=.23): e=env_(w,h,c,seal); xf(e[1],(0,0,d_),(-pi/2,0,0)); xf(e[2],(0,0,d_)); return [xf(q,(x,y,z),(rx,ry,rz)) for q in e]
SEAL=((1.7,.8,.15),(.3,.7,1.8),(1.0,.35,1.7),(1.7,1.35,.4)); PAPER=((1.6,1.45,1.15),(1.45,1.3,1.35),(1.3,1.35,1.55),(1.6,1.35,.95))
@p5(aod=.6)
def dt_heap(): # a drift of them
    R.seed(12); o=[T(rough(prim('ico','paper',(0,0,-.35),(3.2,2.8,1.9),ts=.7,sub=3),.12,1.4,2),1.25,1.1,.9)]
    for i in range(54):
        a=ru(0,6.28); r_=ru(0,1)**.6*1.55; z=-.35+.95*math.sqrt(max(0,1-(r_/1.62)**2)); 
        if z<-.02: z=.02
        k=i%4; q=env(PAPER[k],SEAL[(i*7)%4],r_*math.cos(a)*1.02,r_*math.sin(a)*.9,z+.03,ru(0,6.28),ru(-.3,.3)+.5*math.sin(a)*r_/1.6,ru(-.3,.3)-.5*math.cos(a)*r_/1.6); o+=q[:1] if i%3 else q
    return o
@p5(aod=.4)
def dt_pile(): # tied with string, on the floor
    R.seed(14); o=[]
    for j,(x,y) in enumerate(((0,0),(.44,.1),(.15,.36))): 
        for i in range(5+j): o+=env(PAPER[(i+j)%4],SEAL[(i*3+j)%4],x+ru(-.02,.02),y+ru(-.02,.02),.02+i*.022,ru(-.12,.12))[:1 if i<4+j else 3]
        o+=[T(box('straw',(x,y,.05+j*.012),(.025,.25,.12+j*.024),ts=.1,bv=0),1,.8,.5)]
    return o
@p5(aod=.7,floor=.22,cut=2)
def dt_pigeon(more=True): # a wall of it. 3.6 wide, 6.2 high, twelve by sixteen, and every one is somebody who thought better of it
    W,H,n,m=3.6,6.2,10,14; o=[T(box('planks',(0,.2,H/2),(W,.06,H),ts=1.1,bv=0),.4,.28,.26)]+[T(box('beam',(0,0,.35+i*(H-.6)/m),(W,.42,.04),ts=.8,bv=0),.95,.65,.48) for i in range(m+1)]+[T(box('beam',(-W/2+i*W/n,0,H/2+.05),(.035,.42,H-.6),ts=.8,bv=0),.85,.58,.44) for i in range(n+1)]+[T(box('beam',(0,-.02,.17),(W+.1,.5,.34),ts=.8),.7,.45,.36),T(box('beam',(0,-.03,H-.08),(W+.16,.56,.2),ts=.8),1.1,.75,.5)]
    R.seed(21)
    for i in range(n):
        for j in range(m):
            if R.random()<(.3 if more else .5): continue
            x=-W/2+(i+.5)*W/n; z=.35+(j)*(H-.6)/m+.02; k=R.randint(0,3); t=ru(.05,.24); o.append(T(box('paper',(x+ru(-.02,.02),-.03+ru(-.05,.03),z+t/2),(.26,.3,t),(0,0,ru(-.05,.05)),ts=.12,bv=0),*PAPER[k]))
            if R.random()<.14 and more: o+=env(PAPER[k],SEAL[k],x,-.18,z+t+.05,ru(-.3,.3),ru(-.1,.4),ru(-.4,.4))
    return o
@p5(aod=.7,floor=.22,cut=2)
def dt_pigeonl(): return dt_pigeon(False) # the same, higher up, where nobody counts
@p5(aod=.6,cut=0)
def dt_post(): # a pillar box. The lamp on top says what it will take: swap glow_amber
    o=[T(lathe([(.5,.0),(.52,.1),(.42,.16),(.4,1.32),(.47,1.36),(.47,1.46),(.36,1.56),(.2,1.62),(.0,1.64)],26,'iron',.7),2.4,.4,.32),T(box('velvet',(0,-.405,1.12),(.44,.04,.09),ts=.2,bv=0),.03,.03,.05),T(box('iron',(0,-.42,1.2),(.52,.08,.05),ts=.3),2.6,.5,.4),T(box('porcelain',(0,-.41,.8),(.3,.02,.34),ts=.3,bv=0),1.4,1.3,1.1)]+[T(tube([(-.2,-.41,.35),(.2,-.41,.35)],[.02]*2,5,2,'brass',.2),1,1,1)]
    return o+[lathe([(.2,1.62),(.23,1.66),(.2,1.7)],16,'brass',.2),lathe([(.14,1.7),(.2,1.86),(.17,2.04),(.08,2.12)],16,'glow_amber',.2),lathe([(.16,2.08),(.19,2.12),(.1,2.22),(.03,2.34),(.0,2.4)],14,'brass',.2)]
@p5(aod=.6)
def dt_bag(): o=lathe([(.3,.0),(.46,.12),(.5,.4),(.42,.72),(.2,.9),(.14,.96),(.24,1.08),(.2,1.1)],18,'cloth',.5,lambda a,t,r,z:(r*(1+.07*math.sin(a*3+z*4)),z)); return [T(rough(o,.03,2,5),1.0,.82,.55),T(tube([(.17*math.cos(a),.17*math.sin(a),.94) for a in [i*pi/8 for i in range(17)]],[.025]*17,5,mat='straw',ts=.1,raw=True,cap=False),.9,.7,.4)]+env(PAPER[0],SEAL[0],.05,-.05,1.12,.4,.9,.2)+env(PAPER[2],SEAL[1],-.08,.02,1.12,-.6,1.2,-.3)
@p5(aod=.7)
def dt_desk(): # sorting, stamping, and a great deal of looking at handwriting
    o=[T(box('planks',(0,0,.92),(2.6,1.0,.08),ts=1),1.1,.75,.55),T(box('planks',(0,.1,.45),(2.3,.7,.86),ts=1),.6,.4,.34)]+[T(box('beam',(s*1.2,sy*.42,.45),(.12,.12,.9),ts=.6),.9,.6,.45) for s in(-1,1) for sy in(-1,1)]+[T(box('planks',(0,.44,1.25),(2.5,.06,.6),ts=1),.8,.55,.42)]+[T(box('beam',(-1.2+i*.48,.3,1.2),(.04,.3,.5),ts=.5,bv=0),.9,.6,.45) for i in range(6)]
    o+=[xf(q,(.75,-.15,.96)) for q in [cyl('iron',(0,0,.03),(.34,.24,.06),ts=.3,seg=14),tube([(0,0,.05),(0,0,.4)],[.02,.016],6,2,'brass',.2),tube([(-.3,0,.36),(0,0,.42),(.3,0,.3)],[.012]*3,5,8,'brass',.2),*[lathe([(.0,.0),(.12,.01),(.14,.03)],14,'brass',.2) for _ in(0,1)]]]
    xf(o[-2],(-.3,0,.18)); xf(o[-1],(.3,0,.12)); o+=[xf(q,(-.2,-.2,.96)) for q in [tube([(0,0,.03),(0,0,.12),(0,0,.22)],[.05,.02,.045],8,6,'beam',.2),T(cyl('velvet',(0,0,.02),(.13,.13,.04),ts=.1,seg=12),.1,.1,.2)]]+[T(box('velvet',(-.5,-.2,.985),(.26,.18,.03),ts=.2,bv=.005),.12,.1,.3)]
    for i in range(6): o+=env(PAPER[i%4],SEAL[i%4],-.95+ru(-.1,.1),-.1+ru(-.15,.15),.975+i*.016,ru(-.5,.5))
    return o
@p5(aod=.6)
def dt_ladder(): return [T(tube([(s*.3,0,0),(s*.24,.9,5.6)],[.045,.04],6,4,'beam',.7),1.1,.75,.5) for s in(-1,1)]+[T(tube([(-.29+.004*i,i*.066,.4+i*.41),(.29-.004*i,i*.066,.4+i*.41)],[.028]*2,5,2,'beam',.5),1.0,.7,.48) for i in range(13)]+[xf(cyl('brass',(0,0,0),(.12,.12,.05),(0,pi/2,0),ts=.1,seg=10),(s*.32,0,.06)) for s in(-1,1)]
@p5(aod=.7,ground=False,cut=0)
def dt_tubes(): # 6 long along X, hangs from above. It goes THUP
    o=[tube([(-3,y,z),(-1,y,z+.03),(1,y,z-.03),(3,y,z)],[r_]*4,9,10,'brass',.5) for y,z,r_ in((0,0,.13),(.34,-.12,.1),(-.3,-.16,.09))]+[tube([(x,-.45,-.05),(x,0,.2),(x,.5,-.02)],[.025]*3,5,8,'iron',.3) for x in(-2.4,0,2.4)]+[tube([(x,0,.2),(x,0,3.5)],[.02]*2,4,2,'iron',.5) for x in(-2.4,0,2.4)]+[lathe([(.14,-.05),(.17,-.04),(.17,.04),(.14,.05)],12,'copper',.3) for _ in range(3)]
    for q,x in zip(o[-3:],(-1.8,.4,1.6)): xf(q,(x,0,0),(0,pi/2,0))
    return o
@p5(aod=.5,ground=False,cut=0)
def dt_hanglight(): return [tube([(0,0,0),(0,0,-1.2)],[.015]*2,4,2,'iron',.4),T(lathe([(.05,-1.2),(.12,-1.26),(.5,-1.5),(.52,-1.53)],22,'iron',.4),.4,.8,.62),lathe([(.46,-1.5),(.1,-1.3)],22,'porcelain',.4,face='down'),prim('sph','glow_sun',(0,0,-1.5),(.18,.18,.2),ts=.2,seg=10)]
# ================================================================ the engine, from the inside
@p5(aod=.8)
def dt_coal(): R.seed(31); return [T(sharp(rough(prim('ico','rock',(ru(-1,1)*(1-i/40),ru(-1,1)*(1-i/40),.1+i*.022),(ru(.5,.9),ru(.5,.9),ru(.35,.6)),(ru(0,3),ru(0,3),0),ts=.6,sub=1),.09,2.4,i),18),.15,.14,.2) for i in range(26)]
@p5(aod=.8)
def dt_ember(): R.seed(33); return [T(sharp(rough(prim('ico','rock',(ru(-.8,.8),ru(-.8,.8),.06+i*.02),(ru(.4,.7),)*3,(ru(0,3),ru(0,3),0),ts=.6,sub=1),.08,2.4,i),18),.2,.13,.12) if i%3 else T(rough(prim('ico','glow_red' if i%2 else 'glow_amber',(ru(-.7,.7),ru(-.7,.7),.08+i*.02),(ru(.35,.6),)*3,(ru(0,3),0,0),ts=.6,sub=1),.08,2.4,i),1,1,1) for i in range(18)]
@p5(aod=1.4,cut=3)
def dt_rib(): # an iron arch, riveted, 12 across and 9 high: the inside of a boiler, if you were a cinder
    pts=[(-6,0),(-6,3.2)]+[(-6*math.cos(a),3.2+5.8*math.sin(a)) for a in [i*pi/14 for i in range(1,14)]]+[(6,3.2),(6,0)]; o=[T(tube([(x,0,z) for x,z in pts],[.5]*len(pts),4,mat='iron',ts=1.2,raw=True,up=(0,1,0),flat=.8),.6,.45,.45),T(tube([(x*.93,0,z*.955) for x,z in pts],[.16]*len(pts),4,mat='iron',ts=.8,raw=True,up=(0,1,0),flat=2.6),.8,.58,.55)]
    return o+[T(prim('sph','iron',(x*.9,s*.3,z*.93),(.2,.2,.2),ts=.2,seg=6),1.1,.8,.7) for x,z in pts[1:-1] for s in(-1,1)]
@p5(aod=1.0,cut=2.4)
def dt_plate(): # wall between the ribs: 6 long, 6 high, front -Y
    o=[T(box('iron',(0,.1,3),(6,.2,6),ts=1.8,bv=0),.45,.34,.36)]+[T(box('iron',(0,-.03,z),(6,.1,.24),ts=.8,bv=0),.6,.45,.45) for z in(.2,2.9,5.7)]+[T(prim('sph','iron',(-2.8+i*.8,-.08,z),(.13,.13,.13),ts=.2,seg=6),.9,.66,.6) for i in range(8) for z in(.2,2.9,5.7)]
    return o+[tube([(-3,-.35,4.3),(3,-.35,4.3)],[.14]*2,9,4,'copper',.6),tube([(-3,-.3,4.75),(-.6,-.3,4.75),(-.3,-.3,4.4),(-.3,-.3,.0)],[.09]*4,8,14,'copper',.5),*[lathe([(.17,-.06),(.21,-.05),(.21,.05),(.17,.06)],12,'brass',.3) for _ in(0,1)]]
@p5(aod=.7)
def dt_damper(): # a wheel on a post; the wheel is its own piece, pivot (0,-.42,1.35)
    return [T(lathe([(.55,.0),(.5,.12),(.2,.22),(.16,.9),(.24,1.05),(.24,1.6),(.1,1.72),(0,1.74)],18,'iron',.6),.7,.52,.5),xf(cyl('brass',(0,0,0),(.2,.2,.5),(pi/2,0,0),ts=.2,seg=10),(0,-.28,1.35)),tube([(0,.1,1.2),(0,.6,1.3),(0,.9,.4),(0,1.2,.0)],[.11]*4,8,14,'copper',.4),T(lathe([(.0,.02),(.12,.02),(.14,.0)],14,'glow_red',.2),1,1,1)]
P5['dt_damper'][1]['aod']=.7
@p5(aod=.4,ground=False,cut=0)
def dt_dwheel(): return [tube([(.52*math.cos(a),0,.52*math.sin(a)) for a in [i*pi/12 for i in range(25)]],[.05]*25,7,mat='iron',ts=.3,raw=True,cap=False),cyl('brass',(0,0,0),(.18,.18,.16),(pi/2,0,0),ts=.2,seg=12)]+[T(tube([(0,0,0),(.52*math.cos(a),0,.52*math.sin(a))],[.035,.03],5,2,'iron',.3),1.6,.4,.3) for a in [i*2*pi/5+.3 for i in range(5)]]+[T(prim('sph','capred',(.52*math.cos(.3),-.12,.52*math.sin(.3)),(.13,.2,.13),ts=.1,seg=8),1,1,1)]
@p5(aod=.8,cut=2)
def dt_piston(): # comes down. Foot at z=0, 2.2 across
    return [T(lathe([(.0,.0),(1.05,.0),(1.1,.1),(1.1,.5),(.95,.62),(.4,.7)],26,'iron',.9),.8,.62,.58),lathe([(.34,.6),(.34,6)],16,'brass',.8),*[T(prim('sph','iron',(.92*math.cos(a),.92*math.sin(a),.62),(.16,.16,.14),ts=.2,seg=6),1.1,.8,.7) for a in [i*pi/5 for i in range(10)]]]
@p5(aod=.9,cut=2)
def dt_firedoor(): # the mouth of it: 4.4 across, two leaves open, front -Y
    o=[xf(q,(0,0,2.5)) for q in [xf(lathe([(2.0,-.3),(2.1,.3),(2.5,.5),(2.7,.3),(2.7,-.3)],36,'iron',1.2),(0,0,0),(pi/2,0,0)),xf(lathe([(.0,-.3),(2.05,-.3)],32,'glow_red',1,face='up'),(0,0,0),(pi/2,0,0))]]; T(o[0],.7,.5,.45); T(o[1],.8,.6,.4)
    o+=[T(prim('sph','iron',(2.35*math.cos(a),-.45,2.5+2.35*math.sin(a)),(.24,.2,.24),ts=.2,seg=7),1.1,.8,.7) for a in [i*pi/9 for i in range(18)]]
    for s_ in(-1,1):
        L=[T(flat('iron',[(0,-1.95)]+[(s_*1.95*math.cos(a),1.95*math.sin(a)) for a in [-pi/2+i*pi/16 for i in range(1,16)]]+[(0,1.95)],0,.22,ts=1),.6,.46,.44)]+[T(prim('sph','iron',(s_*1.7*math.cos(a),-.14,1.7*math.sin(a)),(.18,.14,.18),ts=.2,seg=6),1.1,.8,.7) for a in [-1.2+i*.4 for i in range(7)]]+[tube([(s_*.3,-.16,-.5),(s_*.3,-.4,-.3),(s_*.3,-.4,.3),(s_*.3,-.16,.5)],[.07]*4,6,9,'iron',.3)]
        o+=[xf(xf(xf(q,(-s_*1.95,0,0)),(0,0,0),(0,0,-s_*1.9)),(s_*2.6,-.5,2.5)) for q in L]
    return o
@p5(aod=.8,cut=0)
def dt_gauges(): # a wall of dials, all of them wrong
    o=[T(box('planks',(0,.06,1.6),(3.4,.12,2.4),ts=1),.5,.34,.3)]
    for x,z,r_ in((-1.1,2.2,.42),(-.1,2.35,.3),(.8,2.15,.5),(-.75,1.2,.34),(.15,1.35,.44),(1.2,1.15,.3)): o+=[xf(q,(x,0,z)) for q in [xf(lathe([(.0,.1),(r_*.88,.1)],22,'glow_white',.3),(0,0,0),(pi/2,0,0)),xf(lathe([(r_*.86,.0),(r_,.02),(r_*1.04,.12),(r_*.9,.16)],22,'brass',.3),(0,0,0),(pi/2,0,0)),T(xf(box('velvet',(0,-.13,r_*.32),(.03,.01,r_*.75),ts=.1,bv=0),(0,0,0),(0,x*3+1,0)),1.6,.1,.08),*[T(xf(box('velvet',(0,-.115,r_*.72),(.02,.008,r_*.16),ts=.1,bv=0),(0,0,0),(0,i*pi/4,0)),.05,.05,.08) for i in range(-3,4)]]]
    return o+[tube([(x,.0,2.8),(x+.1,-.05,3.4),(x+.4,.0,4.6)],[.05]*3,7,8,'copper',.3) for x in(-1.1,-.1,.8)]+[tube([(-1.5,-.12,.55),(-.4,-.18,.8),(.6,-.14,.5),(1.5,-.1,.7)],[.06]*4,7,16,'copper',.3)]
@p5(aod=.5)
def dt_brake(): # the handle. Red, so you know
    return [T(box('iron',(0,0,.15),(.6,.9,.3),ts=.5),.7,.55,.52),*[T(flat('iron',[(-.3,.3),(.3,.3),(.42,.75),(0,.95),(-.42,.75)],s*.16,.05),.9,.7,.6) for s in(-1,1)],T(xf(tube([(0,0,.0),(0,0,1.5)],[.045,.035],7,4,'iron',.3),(0,0,.35),(-.35,0,0)),1,.9,.9),T(xf(tube([(0,0,1.4),(0,0,1.75)],[.06,.06],8,3,'capred',.2),(0,0,.35),(-.35,0,0)),1.6,.6,.5)]
@p5(aod=.5)
def dt_shovel(): return [T(tube([(0,0,.5),(0,.1,1.5)],[.03,.028],6,4,'beam',.4),1.1,.8,.5),T(lathe([(.0,.0),(.2,.02),(.26,.1)],12,'iron',.3,lambda a,t,r,z:(r*.8*math.sin(a),-z*1.2+.0,.28+r*1.2*math.cos(a))),1,.9,.9),T(tube([(-.1,.1,1.5),(.1,.1,1.5)],[.026]*2,5,2,'beam',.2),1.1,.8,.5)]
@p5(aod=.4,ground=False,cut=0)
def dt_dcap(): # the driver's cap. There has not been anybody under it for a while
    o=lathe([(.15,.0),(.16,.05),(.22,.12),(.21,.16),(.1,.19),(0,.19)],22,'cloth',.2,lambda a,t,r,z:(r*math.sin(a),-r*1.1*math.cos(a),z+.02*math.cos(a)*(t>.4))); return [T(o,.25,.28,.55),T(blob([sph((0,-.19,.015),.12,(1.15,.8,.16))],.014,160,'velvet',.1,1),.1,.1,.14),prim('sph','brass',(0,-.18,.09),(.07,.03,.07),ts=.1,seg=8)]
# ================================================================ for the shelf
@p5(**KS)
def k_card(): return lean([T(box('paper',(0,0,.105),(.14,.004,.2),ts=.2,bv=0),1.6,1.55,1.4)]+[T(flat('velvet',[(x-.017,z),(x,z+.025),(x+.017,z),(x,z-.025)],-.004,.003),1.7,.25,.15) for x,z in((-.036,.165),(.036,.165),(0,.135),(-.036,.105),(.036,.105),(-.036,.045),(.036,.045))]+[scr(-.052,.19,.012,-.005,(1.6,.2,.15))],-.18)
@p5(**KS)
def k_tooth2(): return [T(blob([sph((0,0,.13),.062,(1,.8,.9)),caps((-.032,0,.12),(-.042,0,.02),.034,.012),caps((.032,0,.12),(.042,.01,.03),.034,.012),sph((-.03,0,.165),.032),sph((.03,0,.165),.032)],.009,520,'porcelain',.15,2),1.7,1.55,1.2)]+bow(0,-.04,.1,.03,(.35,.6,1.5))
@p5(**KS)
def k_letter(): return lean([xf(q,(0,0,.1),(pi/2,0,0)) for q in env(PAPER[0],(1.2,.35,1.6),0,0,0,0,w=.26,h=.17)]+[T(flat('velvet',[(.075,.135),(.108,.135),(.108,.172),(.075,.172)],.0,.024),1.2,.3,.3)],-.22)
@p5(**KS)
def k_label(): return [xf(q,(0,0,.21),(0,0,0),.95) for q in dt_label()]
if __name__=='__main__':
    import traceback,fnmatch
    names=[n for n in P5 if not sys.argv[1:] or any(fnmatch.fnmatch(n,a) for a in sys.argv[1:])]
    for n in names:
        f,o=P5[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
