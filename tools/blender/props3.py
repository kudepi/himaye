# Things for chapters eight to seventeen.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props2 import *
from chars2 import horn,ring,split
P3={}
def p3(**o):
    def d(f): P3[f.__name__]=(f,o); return f
    return d
# ---------------- eight: the fair
def pump(r,seed,squash=.8,tc=(1.5,.62,.16)):
    R.seed(seed); n=9; o=lathe([(.02,-r*squash),(r*.55,-r*squash*.93),(r*.93,-r*squash*.45),(r,0),(r*.93,r*squash*.45),(r*.55,r*squash*.84),(r*.12,r*squash*.8),(.02,r*squash*.74)],36,'wax',r*1.3,lambda a,t,q,z:(q*(1-.11*abs(math.cos(a*n/2))**.6*math.sin(pi*min(1,t*1.0))),z+.03*r*math.sin(a*2+seed)))
    st=tube([(0,0,r*squash*.7),(.04*r,0,r*squash*1.05),(.22*r,.05*r,r*squash*1.3)],[r*.16,r*.1,r*.12],7,6,'bark',.4); return [T(o,*tc),T(st,.6,.75,.4)]
def carve(r,sq,seed=0,smile=1):
    """a face cut in a pumpkin: glowing shapes just proud of the skin, front -Y"""
    o=[]
    def put(pts):
        vs=[]; 
        for x,z in pts:
            k=max(.05,1-(x/(r*1.0))**2-(z/(r*sq))**2); vs.append((x,-r*1.0*math.sqrt(k)-.012*r-.03,z))
        q=mk('c',vs,[tuple(range(len(vs)))],'glow_amber'); q.data.update(); boxuv(q,1)
        if q.data.polygons[0].normal.y>0: flip(q)
        o.append(q)
    for s in(-1,1): put([(s*r*.16,r*.1),(s*r*.52,r*.16+.05*seed*r),(s*r*.34,r*.42)])
    put([(-r*.07,-r*.04),(r*.07,-r*.04),(0,r*.1)])
    for i in range(4): x0=-.56+i*.28; m=lambda x:(-.3*smile+.34*smile*x*x); put([(r*x0,r*m(x0)),(r*(x0+.26),r*m(x0+.26)),(r*(x0+.22),r*(m(x0+.22)-.2)),(r*(x0+.13),r*(m(x0+.13)-(.08 if i%2 else .22))),(r*(x0+.04),r*(m(x0+.04)-.2))])
    return o
@p3(aod=.7)
def pumpkin(): return [xf(q,(0,0,.42)) for q in pump(.55,1)+carve(.55,.8)]
@p3(aod=.7)
def pumpkin_p(): return [xf(q,(0,0,.4)) for q in pump(.52,2,.76)]+[xf(q,(.75,.3,.24)) for q in pump(.3,5,.85,(1.4,.5,.12))]+[T(tube([(.1,.1,.75),(.5,.5,.5),(.9,.1,.1),(1.2,-.4,.06)],[.03,.03,.025,.01],5,10,'leaf',.3),.8,1.2,.6)]
@p3(aod=.7)
def pumpkin_head(): return [xf(q,(0,0,.18)) for q in pump(.36,7,.84)+carve(.36,.84,1,-1)]
@p3(aod=1.2)
def stall():
    R.seed(31); o=[box('planks',(0,-.6,.95),(3.0,.8,.09),ts=1),box('planks',(0,-.95,.48),(2.9,.08,.92),ts=1.0)]+[box('beam',(s*1.42,y,1.4),(.13,.13,2.9),(0,s*.03,0),ts=.9) for s in(-1,1) for y in(-.92,.85)]+[box('planks',(0,.85,1.4),(2.8,.07,2.1),ts=1.1)]
    n=10
    for i in range(n): # striped canopy, scalloped
        x0=-1.75+3.5*i/n; x1=x0+3.5/n; c=(1.5,.28,.16) if i%2 else (1.5,1.25,.95); vs=[(x0,1.15,3.35),(x1,1.15,3.35),(x1,-.2,3.2),(x0,-.2,3.2),(x1,-1.5,2.62),(x0,-1.5,2.62),(x1,-1.55,2.42),((x0+x1)/2,-1.56,2.28),(x0,-1.55,2.42)]; q=mk('cn',vs,[(0,1,2,3),(3,2,4,5),(5,4,6,7,8)],'cloth'); boxuv(q,.8); mod(q,'SOLIDIFY',thickness=.03); o.append(T(q,*c))
    return o
@p3(aod=.3)
def goblet():
    c=[lathe([(.0,0),(.17,0),(.18,.02),(.1,.05),(.035,.09),(.03,.17),(.05,.2),(.03,.23),(.07,.27),(.13,.34),(.165,.44),(.17,.52)],20,'copper',.5),lathe([(.165,.52),(.155,.44),(.12,.36)],20,'copper',.5,face='in')]; return [T(q,1.3,.75,.5) for q in c]+[lathe([(.158,.47),(0,.475)],16,'glow_green',.4)]
@p3(aod=1.2)
def highstriker():
    o=[box('planks',(0,0,.2),(1.5,1.5,.4),ts=1),cyl('beam',(0,-.5,.5),(.5,.5,.24),ts=.5,seg=14),box('planks',(0,.35,4.0),(.8,.16,7.4),ts=1.2),box('beam',(-.44,.35,4.0),(.12,.24,7.5),ts=.8),box('beam',(.44,.35,4.0),(.12,.24,7.5),ts=.8)]+[box('brass',(0,.26,.9+i*.62),(.5,.03,.05),ts=.3,bv=0) for i in range(11)]
    o+=[xf(q,(0,.2,8.4)) for q in [T(lathe([(.62,-.62),(.58,-.5),(.42,-.2),(.3,-.06),(0,0)],18,'brass',.7),1,1,1)]]+[box('beam',(0,.3,8.55),(1.3,.3,.16),ts=.8)]
    s=mk('st',[(0+(.55 if i%2 else 1.0)*math.sin(i*pi/8),.32,7.55+(.55 if i%2 else 1.0)*math.cos(i*pi/8)) for i in range(16)],[tuple(range(16))],'capred'); boxuv(s,.6); mod(s,'SOLIDIFY',thickness=.06); return o+[s]
@p3(aod=.3,ground=False)
def bunting(): # 8 long, hangs from y=0
    o=[tube([(-4,0,0),(-2,0,-.42),(0,0,-.56),(2,0,-.42),(4,0,0)],[.02]*5,4,16,'straw',.4)]; C=((1.5,.25,.15),(1.5,1.1,.25),(.25,.9,.5),(1.4,1.3,1.1),(.7,.35,1.3))
    for i in range(15):
        x=-3.7+i*.53; z=-.56+.56*(x/4)**2; f=mk('f',[(x-.2,0,z),(x+.2,0,z+.0),(x+.02,.05*math.sin(i),z-.48)],[(0,1,2)],'cloth'); boxuv(f,.5); mod(f,'SOLIDIFY',thickness=.015); o.append(T(f,*C[i%5]))
    return o
@p3(aod=.4,ground=False)
def paperlamp(): # hangs from the origin
    return [tube([(0,0,0),(0,0,-.3)],[.012,.012],4,2,'iron',.3),lathe([(.1,-.92),(.24,-.86),(.33,-.7),(.35,-.6),(.33,-.5),(.24,-.34),(.1,-.28)],16,'glow_red',.5),lathe([(.12,-.93),(.13,-.99),(.0,-1.0)],10,'beam',.3),lathe([(0,-.24),(.13,-.25),(.12,-.31)],10,'beam',.3),tube([(0,0,-1),(0,0,-1.24)],[.03,.005],6,3,'straw',.2)]+[tube([(.36*math.sin(a)*math.sqrt(max(0,1-((z+.6)/.36)**2)),.36*math.cos(a)*math.sqrt(max(0,1-((z+.6)/.36)**2)),z) for a in [i*2*pi/14 for i in range(15)]],[.008]*15,4,mat='beam',ts=.2,raw=True,cap=False) for z in(-.82,-.7,-.6,-.5,-.38)]
@p3(aod=1.4)
def carousel(): # turns as one piece
    o=[lathe([(3.4,.0),(3.45,.12),(3.3,.34),(0,.34)],26,'planks',1.4),T(lathe([(.5,.3),(.42,.6),(.42,3.6),(.7,4.0)],14,'brass',.8),1,1,1)]
    n=16
    for i in range(n):
        a0,a1=i*2*pi/n,(i+1)*2*pi/n; am=(a0+a1)/2; P=lambda r,a,z:(r*math.sin(a),-r*math.cos(a),z); q=mk('c',[P(.12,a0,5.7),P(.12,a1,5.7),P(1.9,a1,4.75),P(1.9,a0,4.75),P(3.75,a1,4.1),P(3.75,a0,4.1),P(3.8,a1,3.78),P(3.8,am,3.6),P(3.8,a0,3.78)],[(0,1,2,3),(3,2,4,5),(5,4,6,7,8)],'cloth'); boxuv(q,1); fixn(q); mod(q,'SOLIDIFY',thickness=.04); o.append(T(q,*((1.5,.28,.16) if i%2 else (1.5,1.25,.95))))
    for i in range(6): # snails, because horses are dead by now
        a=i*pi/3; c,s=math.cos(a),math.sin(a); z=.95+.25*(i%2); pl=tube([(0,0,.3),(0,0,4.2)],[.045,.045],7,3,'brass',.5); sh=T(lathe([(.0,-.17),(.2,-.15),(.36,-.05),(.38,.05),(.2,.15),(0,.17)],16,'capblue' if i%2 else 'capred',.6),1,1,1); xf(sh,(0,.05,z+.38),(0,pi/2,0)); bd=T(blob([caps((0,.6,z),(0,-.35,z+.02),.09,.13),caps((0,-.35,z+.02),(0,-.62,z+.36),.13,.11)]+[caps((k*.05,-.62,z+.42),(k*.1,-.72,z+.62),.03,.02) for k in(-1,1)],.035,360,'skin',.4,1),1.2,.95,.6); sd=box('quilt',(0,.05,z+.62),(.36,.4,.1),ts=.5)
        for q in(pl,sh,bd,sd): o.append(xf(q,(2.55*s,-2.55*c,0),(0,0,a+pi/2)))
    return o
@p3(aod=.9)
def throne():
    R.seed(33); o=[]
    for x,y,z in((-.5,.1,0),(.5,.1,0),(0,.65,0),(0,.35,.9)): o+=[xf(lathe([(.36,0),(.44,.2),(.46,.45),(.44,.7),(.36,.9),(0,.9)],16,'planks',.8),(x,y,z)),xf(lathe([(.45,.18),(.455,.26)],16,'iron',.5),(x,y,z)),xf(lathe([(.45,.64),(.455,.72)],16,'iron',.5),(x,y,z))]
    return o+[box('carpet',(0,-.25,.93),(1.3,.9,.06),ts=1),box('carpet',(0,-.72,.5),(1.3,.05,.9),ts=1),box('planks',(0,.62,2.0),(1.3,.1,1.5),(-.06,0,0),ts=1)]+[xf(q,(s*.62,.55,2.8)) for s in(-1,1) for q in pump(.24,3)]
# ---------------- nine: the pond
@p3(aod=.2)
def lilypad(): o=lathe([(0,.02),(.4,.03),(.8,.05),(1.0,.12)],22,'leaf',.8,lambda a,t,r,z:(r*(1 if abs(a-pi)>.16 else .35),z+.03*math.sin(a*5))); return [T(o,.5,1.3,.7)]
@p3(aod=.4)
def lunchbox(): return [T(box('iron',(0,0,.16),(.52,.34,.3),ts=.5,bv=.03),1,.6,.5),T(box('iron',(0,0,.34),(.54,.36,.08),ts=.5,bv=.03),1,.7,.6),tube([(-.16,0,.38),(-.14,0,.5),(.14,0,.5),(.16,0,.38)],[.018]*4,6,9,'iron',.3),box('paper',(.0,-.178,.18),(.26,.01,.16),ts=.4,bv=0)]
@p3(aod=.5)
def nameboard(): return [T(box('planks',(0,0,.5),(1.7,.08,.44),(0,.06,0),ts=.9),1.2,.9,.7),T(box('porcelain',(0,-.045,.5),(1.3,.02,.05),(0,.06,0),ts=.5,bv=0),1.4,1.2,.8),*[box('beam',(s*.7,.06,.2),(.1,.1,1.1),(0,s*.1,0),ts=.6) for s in(-1,1)]]
# ---------------- ten: everything on the kitchen table
@p3(aod=.6)
def spool(): return [T(cyl('planks',(0,0,.07),(1.0,1.0,.14),ts=.8,seg=20,bv=.02),1.3,1,.7),T(cyl('planks',(0,0,1.13),(1.0,1.0,.14),ts=.8,seg=20,bv=.02),1.3,1,.7),T(lathe([(.34,.14),(.42,.24),(.42,.96),(.34,1.06)],20,'straw',.25),1.5,.3,.25)]
@p3(aod=.6)
def matchbox(): return [T(box('paper',(0,0,.35),(2.2,1.3,.66),ts=1.3,bv=.02),1.2,.55,.3),box('paper',(0,0,.35),(2.24,1.1,.5),ts=1.2,bv=0),T(box('rock',(0,-.66,.35),(1.9,.02,.44),ts=.4,bv=0),.3,.2,.2)]+[xf(q,(1.4,.1+i*.25,.05),(0,0,.3+i*.4)) for i in range(2) for q in [T(box('planks',(0,0,0),(1.7,.09,.09),ts=.5,bv=0),1.4,1.2,.8),T(prim('sph','capred',(.85,0,0),(.24,.15,.15),ts=.2,seg=8),1.3,.4,.3)]]
@p3(aod=.4)
def button4(): o=lathe([(.0,.1),(.55,.09),(.62,.16),(.7,.15),(.74,.07),(.7,0),(0,0)],24,'porcelain',.8); return [T(o,.45,.75,1.3)]+[T(cyl('velvet',(x*.15,y*.15,.1),(.14,.14,.03),ts=.2,seg=8),.05,.05,.08) for x in(-1,1) for y in(-1,1)]
@p3(aod=.5)
def spoon(): return [lathe([(.0,.0),(.3,.03),(.5,.13),(.56,.24),(.54,.25),(.46,.15),(.28,.07),(0,.05)],20,'iron',.6,lambda a,t,r,z:(r*math.sin(a)*.8,-r*math.cos(a)*1.3,z)),tube([(0,.68,.2),(0,1.1,.4),(0,2.4,.3),(0,3.5,.12)],[.07,.06,.07,.15],8,12,'iron',.6,.35)]
@p3(aod=.6)
def teacup(): 
    o=[lathe([(.0,.1),(.26,.1),(.3,.16),(.42,.24),(.62,.5),(.72,.85),(.75,1.0)],26,'porcelain',1),lathe([(.74,1.0),(.7,.85),(.58,.5),(.3,.25),(0,.22)],26,'porcelain',1,face='in'),tube([(.68,0,.86),(1.02,0,.86),(1.02,0,.52),(.58,0,.45)],[.055]*4,7,14,'porcelain',.5),lathe([(0,.04),(.4,.05),(.8,.1),(1.1,.2),(1.12,.17),(.8,.05),(.4,.0),(0,0)],28,'porcelain',1),T(lathe([(.66,.8),(0,.805)],18,'copper',.8),.6,.3,.15)]
    return o+[T(tube([(.752*math.sin(a),-.752*math.cos(a),.93) for a in [i*2*pi/28 for i in range(29)]],[.02]*29,4,mat='capblue',ts=.4,raw=True,cap=False),.6,.8,1.5)]
@p3(aod=.8)
def books(): R.seed(41); return [T(box(m,(ru(-.1,.1),ru(-.08,.08),.2+i*.36),(2.6-.2*i,1.9-.12*i,.34),(0,0,ru(-.25,.25)),ts=1.4,bv=.03),*c) for i,(m,c) in enumerate((('cloth',(1.1,.3,.25)),('cloth',(.3,.6,.4)),('cloth',(.35,.35,.9)),('cloth',(1.1,.8,.3))))]
@p3(aod=.7)
def yarnball():
    R.seed(42); o=[T(prim('sph','straw',(0,0,.8),(1.56,1.56,1.56),ts=.2,seg=20),1.5,.95,.35)]
    for i in range(14): e=Euler((ru(0,6),ru(0,6),ru(0,6))).to_matrix(); o.append(T(tube([tuple(e@V((.79*math.cos(a),.79*math.sin(a),.12*math.sin(a*2)))+V((0,0,.8))) for a in [j*2*pi/18 for j in range(19)]],[.05]*19,5,mat='straw',ts=.2,raw=True,cap=False),1.6,1.05,.42))
    return o
@p3(aod=.6)
def cheese(): o=mk('ch',[(-1,-.8,0),(1,-.8,0),(0,1.3,0),(-1,-.8,.9),(1,-.8,.9),(0,1.3,.9)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],'wax'); boxuv(o,1.2); sharp(o,30); return [T(o,1.6,1.15,.4)]+[T(prim('sph','wax',p,(s,s*.3,s),ts=.4,seg=9),1.0,.6,.15) for p,s in(((-.4,-.8,.5),.36),((.35,-.8,.3),.28),((.1,-.8,.7),.2))]
@p3(aod=1.0)
def slipper(): o=blob([caps((0,.9,.32),(0,-.6,.3),.44,.42),sph((0,-1.0,.3),.46,(1.1,1.2,.75)),caps((0,.9,.45),(0,.6,.8),.4,.4)],.06,1200,'quilt',1.1,2); return [T(o,.9,.35,.3),T(ring(.42,1.08,.1,'hair',18,1.0,0,.55),1.3,1.2,1.0),T(prim('ico','hair',(0,-1.0,.72),(.42,.42,.36),ts=.3,sub=2),1.5,1.3,1.0)]
@p3(aod=.9)
def sewingbox(): return [T(box('planks',(0,0,.7),(3.0,2.0,1.3),ts=1.6,bv=.04),1.0,.55,.45),T(box('beam',(0,0,.08),(3.15,2.15,.16),ts=1),.8,.5,.4),T(box('planks',(0,1.05,2.0),(3.0,.16,1.6),(-.25,0,0),ts=1.6,bv=.03),1.0,.55,.45),T(box('quilt',(0,0,1.36),(2.8,1.8,.06),ts=1.6),1.1,.5,.5),box('brass',(0,-1.02,1.1),(.4,.06,.3),ts=.4),T(prim('ico','velvet',(-.9,.4,1.6),(.7,.7,.55),ts=.4,sub=2),1.2,.2,.25)]+[tube([(-.9+.2*math.sin(i*2.1),.4+.2*math.cos(i*2.1),1.75),(-.9+.36*math.sin(i*2.1),.4+.36*math.cos(i*2.1),2.35)],[.018,.022],4,2,'iron',.2) for i in range(5)]
@p3(aod=.5)
def thimble(): o=lathe([(.42,0),(.43,.05),(.4,.08),(.36,.5),(.3,.72),(.16,.82),(0,.84)],22,'brass',.35,lambda a,t,r,z:(r*(1+.015*math.sin(a*22)*math.sin(z*40)),z)); return [o]
# ---------------- eleven: the undercroft
@p3(aod=.8)
def speaker(): # a cabinet somebody cut with a sword; front -Y
    o=[T(box('planks',(0,0,1.3),(1.5,1.1,2.6),ts=1.2,bv=.04),.5,.35,.45)]+[box('iron',(sx*.72,-.52,z),(.12,.12,.2),ts=.3) for sx in(-1,1) for z in(.12,2.48)]
    for z,r in((.8,.52),(1.85,.4)): o+=[xf(lathe([(r*1.12,.0),(r*1.1,.06),(r,.07)],24,'iron',.4),(0,-.56,z),(pi/2,0,0)),xf(T(lathe([(r,.05),(r*.6,-.12),(r*.25,-.2)],24,'velvet',.5,face='up'),.12,.1,.2),(0,-.56,z),(pi/2,0,0)),xf(prim('sph','copper',(0,0,-.13),(r*.6,r*.6,r*.4),ts=.3,seg=14),(0,-.56,z),(pi/2,0,0))]
    return o+[xf(q,(0,-.5,2.36),(0,0,0),.4) for q in horn(.4,.5,.05)]
@p3(aod=.7)
def deck(): # his altar: two turntables and a lot of brass
    o=[box('wall',(0,0,.5),(3.6,1.3,1.0),ts=2,bv=.05),T(box('planks',(0,0,1.06),(3.9,1.5,.12),ts=1.2),.6,.4,.45),T(box('tapestry',(0,-.68,.5),(2.6,.04,.86),ts=1.3,bv=0),1,.6,1)]
    for s in(-1,1): o+=[xf(q,(s*1.1,0,1.12)) for q in [T(cyl('velvet',(0,0,.07),(1.06,1.06,.06),ts=.5,seg=28),.05,.05,.08),T(cyl('paper',(0,0,.105),(.34,.34,.02),ts=.4,seg=18),*((1,.3,.1) if s>0 else (.3,.6,1))),cyl('brass',(0,0,.03),(1.16,1.16,.05),ts=.6,seg=28),tube([(.62,.5,.1),(.62,.5,.24),(.3,.1,.16)],[.03,.025,.018],6,8,'brass',.3)]]
    return o+[box('iron',(0,0,1.18),(.7,.8,.14),ts=.5)]+[cyl('brass',(-.22+.15*i,-.2+.2*j,1.28),(.07,.07,.07),ts=.2,seg=8) for i in range(4) for j in range(3)]+[prim('sph',('glow_green','glow_red','glow_amber')[i%3],(-.26+.13*i,.36,1.28),(.07,.07,.05),ts=.1,seg=7) for i in range(5)]
@p3(aod=.2)
def record(): return [T(cyl('velvet',(0,0,.02),(1,1,.03),ts=.4,seg=30),.05,.05,.08),T(cyl('paper',(0,0,.035),(.34,.34,.02),ts=.4,seg=18),1.4,1.0,.3)]+[tube([(r*math.cos(a),r*math.sin(a),.037) for a in [i*2*pi/30 for i in range(31)]],[.004]*31,3,mat='iron',ts=.3,raw=True,cap=False) for r in(.24,.33,.42)]
@p3(aod=.3)
def drumstone(): return [rough(lathe([(1.15,-.3),(1.12,0),(1.0,.16),(.9,.18)],20,'wall',1.4),.02,3,1),lathe([(.9,.17),(.6,.19),(0,.2)],20,'handstone',1.0)]+[tube([(r*math.cos(a+r*2),r*math.sin(a+r*2),.205) for a,r in [(i*.42,.08+i*.042) for i in range(18)]],[.02]*18,4,mat='brass',ts=.3,raw=True)]
@p3(aod=.6,ground=False)
def skullball(): # they could not get a glass one
    o=lathe([(0,-1),(.5,-.86),(.86,-.5),(1,0),(.86,.5),(.5,.86),(0,1)],20,'porcelain',.5); R.seed(3); return [T(o,.8,.85,1.0)]+[xf(prim('box','glow_blue' if i%4==0 else 'porcelain',(0,0,0),(.2,.2,.05),ts=.3,bevel=.01),tuple(1.0*V((math.cos(p)*math.cos(q),math.sin(p)*math.cos(q),math.sin(q)))),(0,pi/2-q,p)) for i,(p,q) in enumerate([(a*.52+b*.2,b*.36) for b in range(-3,4) for a in range(12)])]+[tube([(0,0,1),(0,0,2.4)],[.03,.03],5,3,'iron',.3)]
# ---------------- thirteen: a very tall door
@p3(aod=3,cut=0)
def tallcastle(): # the front of it: narrow, wet, and mostly spire. door hole 4.35 wide at the origin, front -Y
    R.seed(51); o=[]; W='wall'
    def tw(x,y,r,h,sp,sd=14): return [xf(lathe([(r*1.2,-3),(r*1.08,0),(r,h*.3),(r*.94,h*.93),(r*1.24,h*.97),(r*1.24,h+.8)],sd,W,3),(x,y,0)),xf(T(lathe([(r*1.5,h+.5),(r*1.02,h+sp*.16),(r*.55,h+sp*.42),(r*.2,h+sp*.74),(.03,h+sp)],sd,'shingle',2.6),.8,.95,1),(x,y,0))]+[xf(q,(x+r*1.0*math.sin(a),y-r*1.0*math.cos(a),z),(0,0,a)) for z in(h*.42,h*.62,h*.82) for a in(-.5,.5) for q in slit(.7,2.0,frame=False)]
    g=archwall(4.35,6.36,.62,W=11,H=15,D=2.2); o+=g; o+=tw(-7.2,.4,2.3,22,17)+tw(7.2,.4,2.3,20,15)+tw(-11.6,3,1.9,15,12)+tw(11.4,3.4,2.0,17,13)+tw(-3.6,4.4,2.1,33,21)+tw(3.8,5.2,1.8,29,24)+tw(0,9,3.0,42,26)
    o+=[box(W,(0,4.2,12),(18,5,25),ts=3,bv=.05),box(W,(0,9,17),(13,8,34),ts=3,bv=.05)]+[q for i in range(3) for q in archwin(-2.6+2.6*i,-1.2,9.4,1.5,3.6,glow='win_amber',fr='wall',k=.5)]+[q for x in(-6.2,6.2) for q in []]
    for i in range(7): o.append(box(W,(-4.8+1.6*i,-.7,15.4),(.8,.7,1.1),ts=2,bv=.05))
    for x,y,z,l in((-5.2,-1.4,14.6,5),(5.0,-1.5,13.8,6),(-2.6,-1.5,15.2,3.4),(3.4,-1.5,15,3)): # moss, coming down
        for k in range(7): a=x+ru(-1.1,1.1); L=l*ru(.4,1); o.append(T(tube([(a,y,z),(a+ru(-.1,.1),y-.12,z-L*.5),(a+ru(-.2,.2),y-.05,z-L)],[.12,.2,.02],5,6,'moss',.8,.4),.6,1.0,.95))
    return o
@p3(aod=.6)
def moonmirror(): # a shield on a stand, polished until it gives up. origin at the foot, face -Y
    s=lathe([(0,.0),(.45,.02),(.8,.09),(.98,.2),(1.02,.24)],28,'porcelain',1.4,face='down'); bk=lathe([(1.0,.27),(.8,.16),(0,.08)],28,'iron',1,face='up'); o=[xf(T(s,.85,1.0,1.35),(0,-.12,1.9),(pi/2,0,0)),xf(bk,(0,-.12,1.9),(pi/2,0,0)),xf(ring(1.0,.24,.07,'brass',28),(0,-.12,1.9),(pi/2,0,0))]
    return o+[tube([(0,.2,0),(0,.16,1.0),(0,.1,1.9)],[.09,.07,.06],8,6,'iron',.6),lathe([(.55,0),(.5,.08),(.2,.16),(.1,.3)],14,'iron',.6)]
@p3(aod=.8,ground=False)
def chandelier(): # hangs from its ring at the origin
    o=[xf(ring(.18,0,.04,'brass',12),(0,0,-.1),(pi/2,0,0))]
    for r,z,n in((1.7,-2.4,12),(1.0,-1.7,8)):
        o+=[ring(r,z,.07,'brass',32)]
        for i in range(n): a=i*2*pi/n; x,y=r*math.cos(a),r*math.sin(a); o+=[T(cyl('wax',(x,y,z+.24),(.11,.11,.38),ts=.3,seg=8),1.2,1.1,.9),lathe([(.12,0),(.13,.05),(.05,.03)],8,'brass',.2)]; xf(o[-1],(x,y,z+.02))
        for i in range(4): a=i*pi/2; o.append(tube([(r*math.cos(a),r*math.sin(a),z),(r*.4*math.cos(a),r*.4*math.sin(a),z+.8),(0,0,-.3)],[.03]*3,5,8,'iron',.4))
    return o
@p3(aod=.4,ground=False)
def bigchain(): # one metre of it
    o=[]
    for i in range(4): L=tube([(.1*math.cos(a),0,.17*math.sin(a)-.12-.25*i) for a in [j*2*pi/14 for j in range(15)]],[.035]*15,6,mat='iron',ts=.3,raw=True,cap=False); o.append(xf(L,(0,0,0),(0,0,pi/2*(i%2))))
    return o
@p3(aod=.6)
def portrait(): return [T(box('beam',(0,0,2.6),(2.2,.14,3.0),ts=1,bv=.05),1.3,.9,.5),T(box('tapestry',(0,-.08,2.6),(1.8,.04,2.6),ts=3,bv=0),.4,.35,.5),T(blob([sph((0,-.1,2.95),.3,(1,.2,1.15)),caps((0,-.1,2.3),(0,-.1,2.0),.55,.7,)],.05,300,'velvet',.8,1),.25,.2,.35)]
# ---------------- fourteen: the wood
@p3(aod=2.5,cut=0)
def redwood():
    R.seed(61); o=[trunk([(0,0,-.6),(.05,0,2.5),(.1,.05,10),(.0,.1,20),(.1,0,31)],[2.5,1.55,1.3,1.12,.9],'bark',2.6,20,22,2,.08)]; rootsof(o,1.45,9,'bark',2.2,1.7)
    for i in range(7): a=i*1.7; z=17+i*2; L=ru(3,5); o.append(tube([(.9*math.cos(a),.9*math.sin(a),z),(L*.6*math.cos(a),L*.6*math.sin(a),z+.5),(L*math.cos(a),L*math.sin(a),z-.4)],[.24,.13,.03],6,6,'bark',1.4)); c=(L*.8*math.cos(a),L*.8*math.sin(a),z+.1); o.append(T(rough(prim('ico','moss',c,(4.2,4.2,1.5),sub=2,ts=1.6),.35,.9,i),.42,.7,.6))
    return o
def spir(cx,cz,r,y,turns=2.6,rr=.045,n=44):
    return tube([(cx+r*(1-i/n)*math.cos(i/n*turns*2*pi),y,cz+r*(1-i/n)*math.sin(i/n*turns*2*pi)) for i in range(n+1)],[rr]*(n+1),5,mat='handstone',ts=.6,raw=True)
@p3(aod=1.0)
def spiralstone(): # taller than you, and it has been listening. front -Y
    o=[rough(blob([caps((0,0,-.4),(0,0,1.8),1.05,.95),caps((0,0,1.8),(.05,0,4.4),.95,.32)],.13,1500,'handstone',1.6,2),.05,1.4,4)]; xf(o[0],(0,0,0),(0,0,0),(1,.42,1)); return o+[T(spir(0,2.2,.62,-.45),1.6,1.6,1.7),T(spir(.05,3.55,.3,-.3,2.2,.035),1.6,1.6,1.7)]+[T(tube([(-.6+.2*i,-.47,.95+.1*math.sin(i*1.9)) for i in range(7)],[.04]*7,5,13,'handstone',.5),1.6,1.6,1.7)]
@p3(aod=.8)
def oldwell():
    R.seed(62); o=[T(lathe([(1.2,.35),(0,.3)],18,'velvet',1),.02,.03,.08)]
    for j in range(3):
        for i in range(11): a=(i+.5*(j%2))*2*pi/11; o.append(rough(prim('box','rock',(1.42*math.cos(a),1.42*math.sin(a),.18+.32*j),(.5+ru(-.05,.05),.86,.34),(ru(-.05,.05),ru(-.05,.05),a),1.0,.07),.025,2,i+j*11))
    return o
@p3(aod=.5)
def steppingstone(): return [T(rough(lathe([(1.0,-.6),(1.05,-.1),(.95,.05),(.7,.08),(0,.1)],14,'rock',1.2,lambda a,t,r,z:(r*(1+.09*math.sin(a*3)),z)),.03,2,3),1,1,1)]
# ---------------- fifteen: the Other Hand, open
@p3(aod=6,cut=0,floor=.3)
def openhand(): # palm up in the river, palm top at z=0, palm about 34 across; fingers -Y, thumb +X
    S=[sph((0,2,-5.4),14,(1.12,1.18,.42)),sph((-9,-7,-4.2),7.4,(1,1,.62)),sph((9,-7,-4.2),7.4,(1,1,.62)),sph((11,8,-3.4),8,(1,1.1,.62)),caps((0,18,-7),(0,44,-14),9,12)]
    for x0,x1,y1,z1,x2,y2,z2,r in((-11.5,-15.5,-22,1.5,-15,-29,9.5,2.9),(-4,-5.5,-26,1.5,-5.4,-34.5,10.5,3.1),(4,5.2,-26,1.5,5.2,-34,11,3.1),(11.4,15,-21,1.5,15,-28,9,2.7)):
        S+=[caps((x0,-10,-3.6),(x1,y1,z1),r*1.18,r),sph((x1,y1,z1),r*1.08),caps((x1,y1,z1),(x2,y2,z2),r,r*.86),sph((x2,y2,z2),r*.92),caps((x2,y2,z2),(x2*.96,y2+2.6,z2+7),r*.86,r*.55)]
    S+=[caps((13,9,-3),(24,2,2.4),5.2,3.8),sph((24,2,2.4),4.1),caps((24,2,2.4),(28,-5,8.6),3.7,3.0),caps((28,-5,8.6),(27,-9,14),3.0,1.7)]
    o=blob(S,.75,7200,'handstone',6,3,noise_=.42,nf=.22); return [o]
# ---------------- sixteen: the weather
@p3(aod=3)
def skyrock(): # a piece of a hill that went up and did not come down. top flat at z=0, radius 6
    R.seed(71); o=[rough(lathe([(0,-9),(1.4,-6.6),(2.9,-4.2),(4.6,-1.9),(5.8,-.7),(6.0,-.15)],22,'rock',3,lambda a,t,r,z:(r*(1+.13*math.sin(a*3+t*4)+.07*math.sin(a*7)),z-.5*math.sin(a*4)*(1-t))),.5,.32,5),lathe([(6.0,-.15),(5.4,.0),(0,.02)],22,'moss',2.2,lambda a,t,r,z:(r*(1+.13*math.sin(a*3+4*(1-0))*(r/6)+.07*math.sin(a*7)*(r/6)),z))]
    for i in range(6): a=i*1.05; o.append(tube([(4.6*math.cos(a),4.6*math.sin(a),-1.2),(4.3*math.cos(a),4.3*math.sin(a),-3.6),(3.6*math.cos(a+.2),3.6*math.sin(a+.2),-6-ru(0,2))],[.18,.12,.02],5,8,'bark',1.2))
    return o
@p3(aod=1.0)
def windvane(): return [tube([(0,0,0),(0,0,3)],[.08,.05],7,4,'iron',.6),lathe([(.5,0),(.4,.12),(.12,.3)],12,'iron',.6),xf(horn(.55,.9,.08)[0],(0,0,2.8),(0,0,0))]
# ---------------- seventeen: the last lamp, in the parts it came in
@p3(aod=.8)
def bl_stand(): # iron foot and neck; the lamp sits at z=1.5
    return [lathe([(1.5,0),(1.55,.12),(1.1,.3),(.5,.55),(.3,.9),(.34,1.2),(.7,1.42),(.75,1.5),(0,1.5)],26,'iron',1.2)]+[tube([(1.2*math.cos(a),1.2*math.sin(a),.15),(1.75*math.cos(a),1.75*math.sin(a),.22),(1.9*math.cos(a),1.9*math.sin(a),0)],[.12,.1,.08],7,7,'iron',.6) for a in [i*pi/3 for i in range(6)]]
@p3(aod=.6)
def bl_font(): # the oil
    return [lathe([(.5,1.5),(1.0,1.62),(1.32,1.95),(1.3,2.3),(.95,2.6),(.5,2.72)],28,'copper',1.0),T(lathe([(1.335,1.98),(1.35,2.08),(1.335,2.18)],28,'brass',.5),1,1,1)]
@p3(aod=.4)
def bl_crown(): 
    return [lathe([(.5,2.7),(.62,2.76),(.6,2.95),(.5,3.0)],24,'brass',.6)]+[tube([(.56*math.cos(a),.56*math.sin(a),2.9),(.86*math.cos(a),.86*math.sin(a),3.25),(.78*math.cos(a),.78*math.sin(a),3.6),(.9*math.cos(a),.9*math.sin(a),3.78)],[.07,.055,.045,.015],6,9,'brass',.4) for a in [i*pi/4 for i in range(8)]]
@p3(aod=.3)
def bl_wick(): return [T(tube([(0,0,2.7),(.03,0,3.2),(-.03,.02,3.55),(.04,0,3.75)],[.17,.15,.13,.05],10,10,'straw',.25,mod=lambda a,t:1+.12*math.sin(a*5+t*30)),1.6,1.05,.42)]
@p3(aod=0,ground=False)
def bl_glass(): return [lathe([(.72,3.0),(1.15,3.5),(1.25,4.1),(.95,4.8),(.6,5.3),(.55,5.8)],28,'jar',1.4),tube([(.55*math.cos(a),.55*math.sin(a),5.8) for a in [i*2*pi/28 for i in range(29)]],[.04]*29,6,mat='brass',ts=.4,raw=True,cap=False)]
@p3(aod=.4)
def bl_draught(): # the cap that lets it breathe
    return [lathe([(.62,5.85),(1.05,6.0),(1.0,6.1),(.5,6.3),(.3,6.7),(.12,6.85),(0,6.9)],22,'copper',.8)]+[box('iron',(.62*math.cos(a),.62*math.sin(a),5.86),(.08,.16,.22),(0,0,a),ts=.3) for a in [i*pi/3 for i in range(6)]]
@p3(aod=.5)
def bl_horn(): return [xf(q,(0,-1.15,2.0),(-.45,0,0)) for q in horn(.62,.95,.09,ts=.7)]
@p3(aod=2,cut=0)
def seatower(): # one of the round ones, far out
    return [lathe([(3.4,-8),(3.1,0),(2.9,14),(2.9,30),(3.3,31),(3.3,33)],18,'wall',4),T(lathe([(3.7,32.6),(2.0,37),(.06,45)],18,'shingle',4),.7,.75,.95)]+[xf(q,(2.95*math.sin(a),-2.95*math.cos(a),z),(0,0,a)) for z in(9,17,25) for a in(-.6,.7) for q in slit(.7,2.2,frame=False)]
@p3(aod=4,cut=0)
def greatring(): # it stood round her when she had somewhere to be. centre at the origin, 40 across, faces -Y
    R.seed(81); n=30; o=[]
    for i in range(n): a=i*2*pi/n; o.append(xf(rough(prim('box','handstone',(0,0,0),(4.5,3.0,4.6),(0,0,0),3.4,.22),.1,.6,i),(20*math.cos(a),0,20*math.sin(a)),(0,-a,0)))
    return o+[T(tube([(17.4*math.cos(a),-1.55,17.4*math.sin(a)) for a in [i*2*pi/60 for i in range(61)]],[.16]*61,5,mat='brass',ts=1,raw=True,cap=False),1,1,1),T(tube([(22.4*math.cos(a),-1.55,22.4*math.sin(a)) for a in [i*2*pi/60 for i in range(61)]],[.16]*61,5,mat='brass',ts=1,raw=True,cap=False),1,1,1)]
@p3(aod=.2)
def thelist(): return [T(box('paper',(0,0,0),(.62,.02,.9),(0,.03,0),ts=.8,bv=0),1.2,1.1,.9),T(cyl('brass',(0,-.02,.4),(.05,.05,.03),(pi/2,0,0),ts=.1,seg=8),1,1,1)]+[T(box('velvet',(-.02+ru(-.03,.03),-.013,.28-i*.075),(.4+ru(-.08,.05),.004,.012),ts=.2,bv=0),.08,.06,.12) for i in range(9)]
if __name__=='__main__':
    import traceback
    for n in (sys.argv[1:] or P3):
        f,o=P3[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
