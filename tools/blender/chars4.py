# People from the side roads.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from chars2 import *
C4={}
def c4(f): C4[f.__name__]=f; return f
def hole(o,f): # take the faces out where f says so
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[x for x in bm.faces if f(x.calc_center_median())],context='FACES'); bm.to_mesh(o.data); bm.free(); return o
def trousers(b,mat,rs,c,fold=.06,top='hips'):
    out=[]
    for n in 'LR':
        a,k,f=V(b['leg'+n][0]),V(b['leg'+n][1]),V(b['shin'+n][1]); o=tube([a+V((0,0,.06)),a.lerp(k,.55),k,k.lerp(f,.5),f+V((0,0,.05))],list(rs),12,13,mat,.35,mod=lambda q,t:1+fold*math.sin(q*3+t*22+ord(n))+fold*.7*math.sin(t*46+q)); out.append(tint(B(o,'leg'+n,'shin'+n,top),c))
    return out
@c4
def plumb(): # copper hat, lead boots, and a mug of something hot in one of the pockets
    b=hbones(1.86,.23,1.0,hem=0); z=1.56; p=[]; CV=(1.05,.82,.55)
    body=blob([caps((0,.0,.98),(0,.0,1.16),.215,.225),caps((0,.0,1.16),(0,.0,1.38),.225,.21),sph((.15,0,1.4),.1),sph((-.15,0,1.4),.1),sph((0,-.06,1.02),.19)],.022,1100,'cloth',.42,2,noise_=.008,nf=9); p.append(tint(B(body,'hips','spine','chest',p=3.4),CV))
    p+=trousers(b,'cloth',(.155,.14,.115,.12,.105),CV)
    for n in 'LR':
        p+=sleeve(b,n,'cloth',(.115,.105,.09,.098),.42,tintc=CV,fold=.08); p+=hand(b,n,'velvet',1.22,.2,curl=.5,tintc=(.5,.3,.18)); f=V(b['fore'+n][1]); p.append(B(prim('cyl','copper',tuple(f),(.17,.15,.05),(0,0,0),.2,seg=14),'fore'+n))
    # collar with its bolts, and the chest it sits on
    cl=lathe([(.3,1.33),(.33,1.345),(.33,1.375),(.26,1.44),(.2,1.5),(.185,1.55)],30,'copper',.5,lambda a,t,r,q:(r*math.sin(a),-r*.86*math.cos(a),q-.05*(1-t)*abs(math.sin(a))**3)); p.append(B(cl,'chest'))
    for k in range(10): a=k*pi/5+.3; p.append(B(prim('sph','brass',(.305*math.sin(a),-.262*math.cos(a),1.385-.04*abs(math.sin(a))**3),(.036,.036,.03),ts=.1,seg=8),'chest'))
    p.append(B(lathe([(.19,1.525),(.215,1.53),(.215,1.575),(.19,1.58)],28,'brass',.3),'chest','head',p=2))
    # the hat
    hz=1.735; R=.235; sh=lathe([(.17,hz-.165),(.21,hz-.11),(.234,hz-.03),(.232,hz+.06),(.205,hz+.14),(.15,hz+.2),(.07,hz+.232),(.0,hz+.236)],36,'copper',.45); mod(sh,'SUBSURF',levels=1,subdivision_type='SIMPLE'); W=lambda q:q.y<-.1 and (q.x**2+(q.z-hz-.005)**2)<.128**2; hole(sh,W); p.append(B(sh,'head')); inn=lathe([(.2,hz-.11),(.222,hz-.03),(.22,hz+.06),(.195,hz+.135),(.0,hz+.22)],24,'copper',.45,face='in'); mod(inn,'SUBSURF',levels=1,subdivision_type='SIMPLE'); hole(inn,W); p.append(B(tint(inn,(.4,.32,.3)),'head'))
    rg=[xf(xf(q,(0,0,0),(pi/2,0,0)),(0,-.185,hz+.005)) for q in [lathe([(.118,-.02),(.15,-.015),(.158,.03),(.148,.062),(.12,.06),(.112,.02)],28,'brass',.3)]]; p+=[B(q,'head') for q in rg]
    for k in range(8): a=k*pi/4+.4; p.append(B(prim('sph','brass',(.136*math.sin(a),-.247,hz+.005+.136*math.cos(a)),(.026,.02,.026),ts=.1,seg=6),'head'))
    for s in(-1,1):
        for q in [lathe([(.05,-.01),(.075,-.005),(.078,.03),(.055,.04)],18,'brass',.2),T_(lathe([(.0,.022),(.056,.022)],18,'glow_amber',.2),1)]: p.append(B(xf(xf(q,(0,0,0),(0,s*pi/2,0)),(s*.222,-.01,hz+.02)),'head'))
        for i in (-1,0,1): p.append(B(tube([(s*.262,-.075,hz+.02+i*.03),(s*.27,-.01,hz+.02+i*.03),(s*.262,.055,hz+.02+i*.03)],[.006]*3,4,5,'brass',.1),'head'))
    p+=[B(tube([(0,.06,hz+.215),(0,.1,hz+.28),(0,.17,hz+.26),(0,.21,hz+.16),(.02,.24,hz-.05),(.03,.27,hz-.3)],[.03,.032,.03,.028,.028,.026],9,18,'velvet',.12,mod=lambda a,t:1+.09*math.sin(t*110)),'head','chest'),B(prim('cyl','brass',(0,.075,hz+.24),(.08,.08,.05),(.5,0,0),.1,seg=10),'head'),B(prim('sph','glow_sun',(0,-.0,hz+.165),(.07,.07,.05),ts=.1,seg=8),'head')]
    # and somebody in it: sixty, or thereabouts, and it is a long shift
    fc=elder_head(hz-.135,.92,.8,.95,tris=900); p.append(B(tint(fc,(1.15,1.02,.98)),'head')); p+=eyes(hz-.135,.92,'eye_blue')
    for x,y,q,r in ((-.05,-.03,.12,.04),(.05,-.03,.12,.04),(0,-.045,.135,.042),(-.085,.0,.085,.036),(.085,.0,.085,.036),(0,.02,.15,.05)): p.append(B(tint(rough(prim('ico','hair',(x,y,hz-.135+q+.07),(2*r,2*r,1.6*r),ts=.1,sub=2),.006,30,1),(1.6,1.55,1.6)),'head'))
    # belt of weights, a knife, a slate on a string, and the lamp hook that has not been empty in eleven years
    for a in(-2.6,-1.9,-1.1,-.4,.4,1.1,1.9,2.6): p.append(B(prim('box','iron',(.225*math.sin(a),-.2*math.cos(a),1.03),(.1,.05,.13),(0,0,a),.2,.012),'spine','hips'))
    p.append(B(tint(tube([(.205*math.sin(a),-.18*math.cos(a),1.03) for a in [i*pi/10 for i in range(21)]],[.03]*21,6,mat='velvet',ts=.2,raw=True,flat=.4),(.35,.2,.12)),'spine','hips'))
    p+=[B(xf(q,(.2,-.17,.86),(0,.12,-.6)),'hips') for q in [prim('box','rock',(0,0,0),(.17,.015,.2),(0,0,0),.2,.004),prim('box','planks',(0,0,.105),(.19,.022,.022),(0,0,0),.1),prim('box','planks',(0,0,-.105),(.19,.022,.022),(0,0,0),.1)]]
    # lead boots
    for n in 'LR':
        f=V(b['foot'+n][0]); t=V(b['foot'+n][1]); o=blob([caps((f.x,f.y,.22),(f.x,f.y,.1),.098,.095),caps((f.x,f.y+.02,.075),(f.x,t.y+.02,.075),.09,.088)],.02,360,'velvet',.3); p.append(B(tint(o,(.42,.24,.14)),'shin'+n,'foot'+n)); p.append(B(prim('box','iron',(f.x,(f.y+t.y)/2,.022),(.2,.36,.05),(0,0,0),.3,.012),'foot'+n)); p.append(B(prim('sph','copper',(f.x,t.y+.01,.085),(.17,.15,.12),ts=.2,seg=12),'foot'+n))
        for q in(.12,.19): p.append(B(tint(tube([(f.x+.1*math.sin(a),f.y-.1*math.cos(a),q) for a in [i*pi/6 for i in range(13)]],[.013]*13,5,mat='velvet',ts=.1,raw=True),(.2,.12,.08)),'shin'+n))
    finish_char('plumb',p,b,aod=.4)
def T_(o,k): return tint(o,(k,)*3)
if __name__=='__main__':
    import time
    for n in (sys.argv[1:] or C4):
        t=time.time(); reset(); random.seed(1)
        try: C4[n]()
        except Exception: import traceback; traceback.print_exc(); print('FAILED',n)
        print(n,'%.1fs'%(time.time()-t))
