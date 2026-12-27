# The second half of the road: taller, thinner, steeper. Everything here is new to chapters eight to seventeen, plus the gates and walls for the first seven.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props import *
import props as _p
P2={}
def prop2(**o):
    def d(f): P2[f.__name__]=(f,o); return f
    return d
# ---------------- shared pieces
def se(a,k=.42): # rounded square
    c,s=math.cos(a),math.sin(a); return (math.copysign(abs(c)**k,c),math.copysign(abs(s)**k,s))
def hat(w,d,z,h,over=.55,lean=(0,0),n=9,seg=28,sag=.40,k=.42,tip=.05,mat='shingle',ts=1.9,tc=(1,1,1),fin=True,seed=0,flare=.10):
    """a roof like a hat somebody sat on once: courses of shingles, concave, with a bent point"""
    o=[]; H=lambda t:(1-t)*(1-sag*math.sin(pi*min(1,t*1.02)))+tip*t; W0,D0=w/2+over,d/2+over
    L=lambda t:(lean[0]*t**2.2,lean[1]*t**2.2); per=2*(W0+D0)
    vs=[];uv=[];fs=[]
    for j in range(n):
        t0,t1=j/n,(j+1)/n
        for q,(t,e) in enumerate(((t0,flare*(1-t0)+.015),(t1,-.02))):
            hh=H(t); lx,ly=L(t)
            for i in range(seg+1):
                a=i/seg*2*pi+pi/4; cx,cy=se(a,k); wb=1+.018*math.sin(i*2.7+j*1.9+seed)*(q==0); zz=z+h*t+(-.05*math.sin(i*3.1+j*2.3+seed) if q==0 else 0)-(over*.5*(1-t) if j==0 and q==0 else 0)
                vs.append((lx+cx*(W0*hh+e)*wb,ly+cy*(D0*hh+e)*wb,zz)); uv.append((i/seg*per/ts,(t*h*1.15)/ts+j*.13))
        b=j*2*(seg+1)
        for i in range(seg): fs.append((b+i,b+i+1,b+i+seg+2,b+i+seg+1))
        if j: # underside lip of this course
            p=(j*2-1)*(seg+1)
            for i in range(seg): fs.append((p+i,p+i+1,b+i+1,b+i))
    q=mk('hat',vs,fs,mat,uv); q.data.update()
    k0=sum(f.area*(f.normal.x*f.center.x+f.normal.y*f.center.y) for f in q.data.polygons)
    if k0<0: flip(q)
    sharp(q,48); T(q,*tc); o.append(q)
    c=len(se.__name__); und=mk('und',[(se(i/seg*2*pi+pi/4,k)[0]*(W0+flare*.9),se(i/seg*2*pi+pi/4,k)[1]*(D0+flare*.9),z-over*.5) for i in range(seg)],[tuple(range(seg))],'beam'); boxuv(und,1.0); 
    if und.data.polygons[0].normal.z>0: flip(und)
    T(und,.5,.45,.5); o.append(und)
    if fin: lx,ly=lean; o.append(tube([(lx*.86,ly*.86,z+h*.93),(lx*1.02,ly*1.02,z+h*1.04),(lx*1.32+.05,ly*1.3,z+h*1.13),(lx*1.7+.22,ly*1.55,z+h*1.17)],[tip*(w/2+over)*1.5+.05,.075,.045,.012],6,9,'beam',.8))
    return o
def archwin(x,y,z,w=.8,h=1.3,rot=0,glow='win_amber',fr='beam',sill=True,k=.4,bars=2,dp=.1):
    g=gothic(w,h,10,k); pts=[q for i,q in enumerate(g) if not i or math.hypot(q[0]-g[i-1][0],q[1]-g[i-1][1])>1e-3]; pan=mk('pan',[(a,-.015,b) for a,b in pts],[tuple(range(len(pts)))],glow); boxuv(pan,1)
    if pan.data.polygons[0].normal.y>0: flip(pan)
    o=[pan,tube([(a,-.05,b) for a,b in g],[dp*.62]*len(g),5,mat=fr,ts=.7,raw=True),box(fr,(0,-.04,h*.47),(.045,.05,h*.92),ts=.6,bv=0)]+[box(fr,(0,-.04,h*(.3+.3*i)),(w*.94,.05,.045),ts=.6,bv=0) for i in range(bars)]
    if sill: o.append(box(fr if fr!='beam' else 'beam',(0,-.1,-.05),(w*1.3,.26,.11),ts=.7))
    return [xf(q,(x,y,z),(0,0,rot)) for q in o]
def archdoor(x,y,z,w=1.05,h=2.15,rot=0,tc=(.6,.42,.45),fr='wall'):
    g=gothic(w,h,12,.34); g=[q for i,q in enumerate(g) if not i or math.hypot(q[0]-g[i-1][0],q[1]-g[i-1][1])>1e-3]; q=mk('dr',[(a,-.02,b) for a,b in g],[tuple(range(len(g)))],'planks'); boxuv(q,.9)
    if q.data.polygons[0].normal.y>0: flip(q)
    o=[T(q,*tc),tube([(a*1.06,-.04,b) for a,b in g],[.12]*len(g),6,mat=fr,ts=1.2,raw=True)]+[box('iron',(-w*.1,-.05,h*k_),(w*.72,.03,.07),ts=.4,bv=0) for k_ in (.22,.66)]+[prim('sph','brass',(w*.32,-.09,h*.45),(.09,.09,.09),seg=8,ts=.2),box('flag',(0,-.42,.04),(w*1.5,.8,.2),ts=1.4,bv=.03)]
    return [xf(q,(x,y,z),(0,0,rot)) for q in o]
def stack(x,y,z0,z1,r=.3,bend=.25,seed=0): # chimney that has given up on straight
    o=[tube([(x,y,z0),(x+bend*.2,y,z0+(z1-z0)*.4),(x+bend,y+.05,z0+(z1-z0)*.72),(x+bend*.75,y,z1)],[r*1.15,r,r*.92,r],8,8,'brick',1.4),tube([(x+bend*.75,y,z1-.05),(x+bend*.75,y,z1+.16)],[r*1.3,r*1.3],8,2,'brick',1.2),cyl('brick',(x+bend*.75,y,z1+.36),(r*1.0,r*1.0,.5),ts=.8,seg=8)]; return o
def braces(w,d,z0,z1): 
    o=[]
    for s in(-1,1): o+=[tube([(s*w/2,-d/2-.02,z0+(z1-z0)*.55),(s*w*.3,-d/2-.14,z1-.05)],[.07,.07],5,3,'beam',.7)]
    return o
# ---------------- gates that are part of something
def merlons(cx,cy,z,w,d,n=3,s=.55,h=.8,miss=()):
    o=[]; k=0
    for i in range(n):
        for (x,y) in ((cx-w/2+s/2+(w-s)*i/(n-1),cy-d/2+s/2),(cx-w/2+s/2+(w-s)*i/(n-1),cy+d/2-s/2)):
            k+=1
            if k in miss: continue
            o.append(box('wall',(x,y,z+h/2),(s,s,h*(1 if k%3 else .6)),(0,0,ru(-.05,.05)),ts=2.2,bv=.05))
    for i in range(1,n-1):
        for x in (cx-w/2+s/2,cx+w/2-s/2): o.append(box('wall',(x,cy-d/2+s/2+(d-s)*i/(n-1),z+h/2),(s,s,h),(0,0,ru(-.05,.05)),ts=2.2,bv=.05))
    return o
@prop2(aod=2.2)
def gatefort(): # opening 4 x 4.7, the raised portcullis goes up inside the block
    R.seed(11); o=[]
    for s in (-1,1):
        x=s*3.55; o+=[rough(prim('box','wall',(x,0,4.4),(2.5,3.0,10.0),(0,0,0),2.6,.08),.03,1.2,2+s),box('wall',(x,0,.5),(3.0,3.5,1.6),ts=2.6,bv=.12),box('wall',(x,0,1.6),(2.75,3.25,.8),ts=2.6,bv=.12),box('wall',(x,0,9.2),(3.05,3.55,.6),ts=2.4,bv=.06)]+[box('wall',(x+(i-1)*.95,-1.62,8.75),(.34,.5,.5),ts=1.4,bv=.04) for i in range(3)]+merlons(x,0,9.5,3.05,3.55,3,.72,.95,miss=(2,) if s<0 else (5,))
        o+=[xf(q,(x,-1.53,z)) for z in (3.4,6.5) for q in slit(.5,1.5)]+[box('wall',(s*2.18,0,2.3),(.42,2.3,4.8),ts=2.2,bv=.05)]
    g=gothic(4.05,5.0,16,.5); face=[]
    # the block over the arch, cut to the arch
    for sy in (-1,1):
        n=len(g); top=[(x if abs(x)<2.0 else math.copysign(2.42,x),9.0) for x,z in g]; vs=[(x,sy*1.05,z) for x,z in g]+[(x*1.18,sy*1.05,z2) for (x,_),(_,z2) in zip(g,top)]; q=mk('f',vs,[(i,i+1,n+i+1,n+i) for i in range(n-1)],'wall'); boxuv(q,2.6); fixn(q); q.data.update()
        if sum(p.normal.y*p.area for p in q.data.polygons)*sy<0: flip(q)
        face.append(q)
    o+=face; vs=[(x,sy*1.05,z) for x,z in g for sy in (-1,1)]; n=len(g); q=mk('in',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],'wall'); boxuv(q,2.2); fixn(q); q.data.update()
    if sum(p.normal.z*(p.center.z-3)*p.area for p in q.data.polygons)>0: flip(q)
    o.append(q); o.append(box('wall',(0,0,9.05),(4.9,2.5,.5),ts=2.4,bv=.05)); 
    for sy in(-1,1): o.append(tube([(x*1.05,sy*1.1,z+.06) for x,z in g],[.27]*len(g),7,mat='wall',ts=1.6,raw=True))
    for i in range(9): # what is left of a ring
        a=pi*(.06+i*.11)
        if i in (3,7): continue
        o.append(rough(box('wall',(1.75*math.cos(a),0,9.35+1.75*math.sin(a)),(.95,1.0,.52),(0,-a,0),ts=1.6,bv=.06),.03,2,i))
    return o
def archwall(ow,oh,k,W=9.4,H=12,D=1.3): # a whole wall with one hole in it, the size of what hangs there
    g=[q for i,q in enumerate(gothic(ow,oh,18,k)) if i==0 or True]; g=[q for i,q in enumerate(g) if not i or math.hypot(q[0]-g[i-1][0],q[1]-g[i-1][1])>1e-3]; n=len(g); o=[]
    def out(x,z):
        a=math.atan2(max(z,0)-oh*.35,x) if z>0 else (0 if x>0 else pi); 
        if z<=0: return (math.copysign(W/2,x),0)
        c,s_=math.cos(a),math.sin(a); t=min((W/2)/max(abs(c),1e-6),(H-oh*.35)/max(s_,1e-6) if s_>0 else 1e9); return (c*t,min(H,max(0,oh*.35+s_*t)))
    Q=[out(x,z) for x,z in g]
    # keep the two top corners square
    i0=min(range(n),key=lambda i:math.hypot(Q[i][0]+W/2,Q[i][1]-H)); i1=min(range(n),key=lambda i:math.hypot(Q[i][0]-W/2,Q[i][1]-H)); Q[i0]=(-W/2,H); Q[i1]=(W/2,H)
    for sy in(-1,1):
        q=mk('f',[(x,sy*D/2,z) for x,z in g]+[(x,sy*D/2,z) for x,z in Q],[(i,i+1,n+i+1,n+i) for i in range(n-1)],'wall'); tess(q,1.6); boxuv(q,2.4); fixn(q); q.data.update()
        if sum(p.normal.y*p.area for p in q.data.polygons)*sy<0: flip(q)
        sharp(q,30); o.append(q); o.append(tube([(x*1.04,sy*(D/2+.05),z*1.015) for x,z in g],[.24]*n,7,mat='wall',ts=1.6,raw=True))
    vs=[(x,sy*D/2,z) for x,z in g for sy in(-1,1)]; q=mk('in',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],'wall'); boxuv(q,2.0); fixn(q); q.data.update()
    if sum(((-p.center.x)*p.normal.x+(oh*.3-p.center.z)*p.normal.z)*p.area for p in q.data.polygons)<0: flip(q)
    return o+[q,box('wall',(0,0,H),(W,D*1.05,.3),ts=2.4,bv=0)]+[box('wall',(s*(ow/2+.55),0,.35),(.95,D+.5,.8),ts=2,bv=.05) for s in(-1,1)]
@prop2(aod=1.8)
def archwall_p(): return archwall(4.15,5.0,.5)
@prop2(aod=1.8)
def archwall_d(): return archwall(4.35,6.36,.62)
@prop2(aod=1.8)
def rampart(): # 6 long, 4.6 high, front -Y; sinks into whatever it stands on
    R.seed(12); o=[rough(prim('box','wall',(0,0,1.4),(6.1,1.15,6.2),(0,0,0),2.6,.05),.04,.9,3),box('wall',(0,-.12,-.2),(6.15,1.7,2.0),ts=2.6,bv=.1),box('wall',(0,-.06,4.45),(6.1,1.45,.32),ts=2.4,bv=.05)]
    for i in range(4): o.append(rough(box('wall',((i-1.5)*1.5,-.38,4.95),(.86,.6,(.95,.95,.45,.8)[i]),(0,0,ru(-.04,.04)),ts=2.2,bv=.05),.02,2,i))
    return o+[box('wall',(1.4,-.75,1.0),(.9,1.0,4.0),(-.16,0,0),ts=2.4,bv=.08)]
@prop2(aod=1.6)
def rampart_end(): # a squat round tower to stop a wall with
    R.seed(13); o=[lathe([(2.2,-2.5),(1.95,0),(1.7,1.2),(1.6,5.2),(1.95,5.8),(1.95,6.5)],18,'wall',2.6)]
    for i in range(8): a=i*pi/4; o.append(box('wall',(1.72*math.cos(a),1.72*math.sin(a),6.9),(.4,.75,(.9,.5,.9,.9,.3,.9,.9,.7)[i]),(0,0,a),ts=2.0,bv=.05))
    return o+[xf(q,(0,-1.66,3.1)) for q in slit(.45,1.3)]+[cyl('wall',(0,0,6.4),(3.7,3.7,.2),ts=2.4,seg=18)]
@prop2(aod=1)
def woodgate(): # round two gate_leaf
    R.seed(14); o=[]
    for s in(-1,1): o+=[rough(tube([(s*2.28,0,-.8),(s*2.24,0,2),(s*2.2,0,4.5)],[.32,.28,.26],10,7,'bark',1.2),.02,2,2+s),tube([(s*2.28,.95,-.4),(s*2.24,.1,2.5)],[.14,.12],7,4,'bark',1),tube([(s*2.24,-.05,3.0),(s*1.35,-.05,3.75)],[.11,.1],6,4,'beam',.8)]
    o+=[tube([(-3.0,0,3.95),(0,0,4.05),(3.0,0,3.92)],[.22,.24,.2],9,9,'bark',1.1),tube([(-2.6,0,3.12),(2.6,0,3.12)],[.15,.15],8,6,'beam',.9),box('planks',(0,0,3.52),(4.2,.1,.7),ts=1.2)]
    return o+gable(5.6,1.2,4.15,1.35,.4,.3)
@prop2(aod=.8)
def palisade(): # 4 long, 3.7 high
    R.seed(15); o=[]
    for i in range(10):
        x=-1.8+i*.4; h=ru(3.3,4.0); r=ru(.17,.23); lx=ru(-.06,.06); o.append(tube([(x,0,-1.2),(x+lx*.5,ru(-.03,.03),h*.5),(x+lx,0,h-.42),(x+lx,0,h)],[r,r*.96,r*.9,.02],7,6,'bark',1.0))
    return o+[tube([(-2.05,.22,z),(0,.24,z+.05),(2.05,.22,z)],[.1,.1],6,4,'beam',.9) for z in (1.0,2.5)]
@prop2(aod=.6)
def bellpost(): # the Snuffers' watch. Where there is one of these there is trouble, and nowhere else
    R.seed(16); o=[tube([(0,0,-.3),(.04,0,1.5),(-.05,0,3.2),(.02,0,4.3),(.42,0,4.85),(.95,0,4.78),(1.12,0,4.45)],[.12,.09,.08,.07,.06,.05,.035],8,18,'iron',.8),tube([(0,0,3.3),(.45,0,3.75),(.72,0,4.68)],[.04,.035,.03],5,6,'iron',.5)]
    o+=[tube([(1.12,0,4.5),(1.12,0,4.05)],[.02,.02],5,2,'iron',.3)]
    for i in range(6): a=i*pi/3; o.append(tube([(.12*math.cos(a),.12*math.sin(a),.75),(.42*math.cos(a),.42*math.sin(a),1.0),(.46*math.cos(a),.46*math.sin(a),1.42)],[.03,.028,.02],5,5,'iron',.4))
    o+=[tube([(.45*math.cos(i*pi/8),.45*math.sin(i*pi/8),1.3) for i in range(17)],[.03]*17,5,mat='iron',ts=.4,raw=True,cap=False)]+[xf(boulder(ru(.16,.3),(1,1,.75),i,'rock',.7,1),(ru(.35,.75)*math.cos(i*.8),ru(.35,.75)*math.sin(i*.8),.06)) for i in range(8)]
    return o+[tube([(x,y,0),(x,y,h)],[.09,.07],7,3,'wax',.4) for x,y,h in ((.62,-.5,.3),(-.55,-.5,.42),(-.7,.3,.22),(.5,.62,.36))]
@prop2(aod=1)
def blackbell(): return [T(lathe([(.62,-1.16),(.6,-1.08),(.44,-.86),(.36,-.41),(.3,-.16),(.12,-.02),(0,0)],16,'iron',.8),.5,.5,.62),prim('sph','iron',(0,0,-1.16),(.16,.16,.2),seg=8,ts=.3)]
@prop2(aod=.4)
def potato(): return [rough(T(prim('sph','rock',(0,0,0),(.095,.07,.06),seg=10,ts=.3),1.15,.85,.5),.012,9,3)]
@prop2(aod=0)
def bobber(): return [lathe([(0,-.16),(.1,-.12),(.15,0),(.13,.08)],12,'porcelain',.4),lathe([(.13,.08),(.07,.17),(0,.19)],12,'capred',.4),tube([(0,0,.15),(0,0,.46)],[.018,.014],5,2,'beam',.3)]
# ---------------- houses, the way they ought to be: narrow, bent, and mostly roof
@prop2(aod=1.4)
def cot_a(): # one room and a great deal of hat
    R.seed(21); w,d=4.0,3.9; o=[rough(box('wall',(0,0,.35),(w+.35,d+.35,1.0),ts=2.0,bv=.06),.03,2,1)]+frame(w,d,.8,3.35)+hat(w,d,3.3,5.6,.72,(.75,.35),9,28,.42,seed=1)
    o+=[xf(q,(0,-1.75,0)) for q in hat(1.9,1.9,5.0,2.7,.3,(.16,-.2),6,20,.36,seed=4)]+[box('plaster',(0,-1.7,4.5),(1.7,1.9,1.5),ts=2,bv=0)]+[box('beam',(s*.85,-2.66,4.45),(.15,.13,1.5),ts=.8) for s in(-1,1)]+[box('beam',(0,-2.66,3.78),(1.8,.16,.16),ts=.8)]+archwin(0,-2.66,3.98,.72,.98,k=.45)
    o+=archdoor(-1.0,-2.0,.42,1.0,2.0)+archwin(.95,-2.0,1.35,.85,1.35)+archwin(2.05,.2,1.4,.8,1.3,pi/2)+archwin(-2.05,.3,1.4,.8,1.3,-pi/2)+archwin(.4,2.0,1.4,.8,1.3,pi)+stack(1.35,.95,4.2,7.6,.3,.35)
    return crook(o,.045,-.012,1)
@prop2(aod=1.5)
def cot_b(): # two storeys that do not agree
    R.seed(22); w,d=3.6,3.5; o=[rough(box('wall',(0,0,.4),(w+.3,d+.3,1.1),ts=2.0,bv=.06),.03,2,2)]+frame(w,d,.9,3.3)+[xf(q,(.12,-.25,0)) for q in frame(w+.7,d+.7,3.3,5.9)]+[xf(q,(.12,-.25,0)) for q in hat(w+.7,d+.7,5.85,6.4,.62,(-.95,.25),10,28,.44,seed=2)]+braces(w+.5,d+.5,2.2,3.3)
    o+=archdoor(.75,-1.8,.45,1.0,2.05,tc=(.35,.5,.62))+archwin(-.85,-1.8,1.35,.85,1.3)+archwin(-.75,-2.38,4.0,.8,1.35)+archwin(.95,-2.38,4.0,.8,1.35)+archwin(1.86,.1,1.4,.75,1.25,pi/2)+archwin(2.3,-.2,4.0,.75,1.3,pi/2)+archwin(-2.05,-.2,4.0,.75,1.3,-pi/2)+archwin(0,1.95,4.0,.75,1.3,pi)
    o+=[xf(q,(.95,-2.0,7.1)) for q in hat(1.2,1.2,.9,1.7,.22,(.05,-.1),5,16,.3,seed=6)+[box('plaster',(0,.1,.3),(1.1,1.2,1.3),ts=2,bv=0)]+archwin(0,-.51,.05,.55,.8)]+stack(-1.2,.9,6.4,10.4,.28,-.3)
    return crook(o,-.06,.016,1)
@prop2(aod=1.5)
def cot_c(): # round, tall, and leaning on nothing
    R.seed(23); w=3.9; o=[rough(lathe([(2.25,-.6),(2.1,.2),(1.95,.6),(1.85,3.0),(1.8,6.2),(2.05,6.6),(2.2,7.2),(2.2,8.2)],22,'wall',2.2),.04,1.4,3)]+[xf(q,(0,0,0)) for q in hat(4.4,4.4,8.15,7.4,.55,(1.3,.5),11,26,.46,.62,seed=3)]
    o+=[tube([(2.08*math.cos(a),2.08*math.sin(a),6.75),(2.32*math.cos(a),2.32*math.sin(a),7.15)],[.08,.08],5,2,'beam',.7) for a in [i*2*pi/12 for i in range(12)]]+[xf(lathe([(2.22,7.15),(2.34,7.2),(2.34,7.38),(2.2,7.42)],22,'beam',1),(0,0,0))]
    o+=archdoor(0,-1.98,.2,1.05,2.15,tc=(.7,.3,.3))+[xf(q,(0,0,0),(0,0,a)) for a,z in ((.7,3.6),(-.8,4.6),(2.4,3.0)) for q in archwin(0,-1.86,z,.6,1.15)]+[xf(q,(0,0,0),(0,0,a)) for a in (-.5,.5,1.6,-1.6,3.1) for q in archwin(0,-2.24,7.35,.6,.8,sill=False,bars=1)]+stack(1.0,1.0,9.0,12.6,.26,.3)
    return crook(o,.03,.0,2)
@prop2(aod=1.6)
def inn(): # the big one: two hats and a sign
    R.seed(24); w,d=6.4,4.6; o=[rough(box('wall',(0,0,.35),(w+.4,d+.4,1.0),ts=2.0,bv=.06),.03,2,4)]+frame(w,d,.8,3.5)+[xf(q,(0,-.3,0)) for q in frame(w+.6,d+.7,3.5,6.2)]
    o+=[xf(q,(-1.55,-.3,0)) for q in hat(3.9,d+.7,6.15,6.2,.55,(-.6,.2),10,28,.42,seed=8)]+[xf(q,(1.75,-.3,0)) for q in hat(3.5,d+.5,6.15,4.9,.55,(.75,-.1),9,26,.4,seed=9)]+braces(w+.4,d+.5,2.4,3.5)
    o+=archdoor(-.3,-2.35,.42,1.35,2.35,tc=(.75,.32,.26))+[q for x in (-2.35,1.55,2.65) for q in archwin(x,-2.35,1.35,.85,1.45)]+[q for x in (-2.5,-1.1,.6,2.2) for q in archwin(x,-2.99,4.15,.8,1.4)]+[q for s in(-1,1) for q in archwin(s*3.25,0,1.4,.85,1.4,s*pi/2)+archwin(s*3.52,-.3,4.2,.85,1.4,s*pi/2)]+archwin(-1.55,-2.6,7.2,.6,.95)+stack(3.0,1.2,5,9.6,.36,.3)+stack(-3.0,1.2,6.4,11.4,.32,-.35)
    o+=[tube([(1.0,-2.95,3.6),(1.0,-4.1,3.75)],[.05,.04],6,4,'iron',.5),box('planks',(1.0,-3.75,3.1),(.08,1.0,.8),ts=.8),*[tube([(1.0,y,3.7),(1.0,y,3.5)],[.015,.015],4,2,'iron',.3) for y in(-3.4,-4.05)],box('beam',(1.0,-3.75,3.52),(.12,1.1,.08),ts=.6),box('beam',(1.0,-3.75,2.68),(.12,1.1,.08),ts=.6)]
    return crook(o,.02,.0,1)
if __name__=='__main__':
    import traceback
    for n in (sys.argv[1:] or P2):
        f,o=P2[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
