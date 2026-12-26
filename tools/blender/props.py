import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
R=random.Random(7)
def ru(a,b): return R.uniform(a,b)
P={}
def prop(**o):
    def d(f): P[f.__name__]=(f,o); return f
    return d
def T(o,*c): return tint(o,c if len(c)==3 else (c[0],)*3)
def box(mat,loc,size,rot=(0,0,0),ts=1.0,bv=.02): return prim('box',mat,loc,size,rot,ts,bv)
def cyl(mat,loc,size,rot=(0,0,0),ts=1.0,seg=12,bv=0,**k): return prim('cyl',mat,loc,size,rot,ts,bv,seg,**k)
# ================= fungus
def mushroom(h,cr,sr,capm='capblue',lean=(.0,.0),dome=.42,seed=0,seg=26,roots=5,lip=.12,flat=False,ts=2.2):
    lx,ly=lean; o=[]
    st=tube([(0,0,-.3),(lx*.1,ly*.1,h*.12),(lx*.5,ly*.5,h*.5),(lx,ly,h*.93)],[sr*2.0,sr*1.25,sr*.82,sr*.95],16,14,'stem',ts,mod=lambda a,t:1+.1*math.sin(a*4+t*3+seed)+.05*math.sin(a*9+seed)); rough(st,sr*.12,.9/sr*.6,seed); o.append(st)
    for i in range(roots):
        a=i/roots*2*pi+seed; d=V((math.cos(a),math.sin(a),0)); L=sr*(1.9+.8*math.sin(i*2.3+seed)); o.append(tube([d*sr*.7+V((0,0,h*.12)),d*sr*1.25+V((0,0,h*.035)),d*(sr*1.1+L*.6)+V((0,0,.05)),d*(sr*1.1+L)+V((0,0,-.25))],[sr*.36,sr*.33,sr*.2,sr*.06],8,8,'stem',ts*.7))
    zc=h*.92; ch=cr*dome
    def cm(a,t,r,z): k=(r/cr); w=1+.07*math.sin(a*3+seed)+.035*math.sin(a*7+seed*2); return (lx+r*w*math.sin(a),ly-r*w*math.cos(a),z+cr*.07*k*k*math.sin(a*2+seed)+cr*.025*k*k*math.sin(a*5+seed))
    prof=[(cr*.97,zc-cr*lip),(cr,zc-cr*lip*.4),(cr*.95,zc+ch*.22),(cr*.8,zc+ch*.52),(cr*.58,zc+ch*.79),(cr*.32,zc+ch*.95),(0,zc+ch)]
    cap=lathe(prof,seg,capm,ts*(1.0 if capm=='capblue' else .9),cm,face='up'); rough(cap,cr*.035,1.6/cr,seed+4); o.append(cap)
    un=lathe([(cr*.97,zc-cr*lip),(cr*.8,zc-cr*lip*.1),(cr*.5,zc+ch*.12),(sr*.8,zc+ch*.05)],seg,'gill',1.0,cm,face='down'); me=un.data; l=me.uv_layers['UV']
    for p in me.polygons:
        a0=math.atan2(p.center.y-ly,p.center.x-lx)
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co; a=math.atan2(v.y-ly,v.x-lx)
            while a-a0>pi:a-=2*pi
            while a-a0<-pi:a+=2*pi
            l.data[li].uv=(a/(2*pi)*max(2,round(cr*1.6)),math.hypot(v.x-lx,v.y-ly)/3)
    o.append(un); return o
@prop(aod=2.5,cut=0)
def mush_a(): return mushroom(9,4.6,.85,lean=(.7,-.2),seed=1,ts=2.6)
@prop(aod=2.5,cut=0)
def mush_b(): return mushroom(6.6,4.0,.66,lean=(-1.1,.5),dome=.3,seed=2.4,lip=.2,ts=2.3)
@prop(aod=1.5)
def mush_c(): return mushroom(3.6,1.9,.36,lean=(.3,.3),dome=.55,seed=4,seg=20,ts=1.4,roots=4)
@prop(aod=3,cut=0)
def mush_t(): return mushroom(15,6.2,1.25,lean=(-1.2,-.6),dome=.5,seed=6,ts=3.4,roots=6)
@prop(aod=.8)
def mush_red():
    o=mushroom(1.25,.62,.13,'capred',(.08,.0),.62,1,18,0,.1,ts=.7)
    for i,(x,y,h,c) in enumerate(((.6,.25,.75,.36),(-.42,.4,.5,.28),(.15,-.5,.36,.2))): o+=[xf(q,(x,y,0)) for q in mushroom(h,c,c*.24,'capred',(.04,-.03),.66,i*2+3,14,0,.1,ts=.6)]
    return o
@prop(aod=.5)
def mush_s():
    o=[]
    for i,(x,y,h,c) in enumerate(((0,0,.5,.2),(.24,.1,.34,.15),(-.2,.15,.28,.13),(.07,-.22,.22,.1),(-.17,-.14,.4,.12))): o+=[xf(q,(x,y,0)) for q in mushroom(h,c,c*.2,'capblue',(.04*(-1)**i,.03),.7,i*2+3,12,0,.1,ts=.5)]
    return o
# ================= trees, rocks, flowers
def branch(o,a,d,L,r,dep,mat,ts,bend=.35,up=.15,seg=7,gn=.62,cnt=(2,3)):
    p=V(a); pts=[p.copy()]; dd=V(d).normalized()
    for i in range(3): dd=(dd+V((ru(-bend,bend),ru(-bend,bend),ru(-bend*.5,bend*.5)+up))).normalized(); p=p+dd*L/3; pts.append(p.copy())
    o.append(tube(pts,[r,r*.82,r*.68,r*(.5 if dep else .08)],max(4,seg),5 if dep>1 else 4,mat,ts))
    if dep>0:
        for _ in range(R.randint(*cnt)): t=ru(.45,1); q=pts[int(t*3)] if t<1 else pts[3]; e=V((ru(-1,1),ru(-1,1),ru(-.1,.8))).normalized(); branch(o,q,(dd+e*.95),L*ru(.55,.8),r*.52,dep-1,mat,ts,bend,up,seg-2,gn,cnt)
def rootsof(o,r,n,mat,ts,L=2.2,s=0):
    for i in range(n):
        a=i/n*2*pi+s+ru(-.2,.2); d=V((math.cos(a),math.sin(a),0)); l=r*L*ru(.8,1.4); sd=V((-d.y,d.x,0))*ru(-.5,.5)*l*.5; o.append(tube([d*r*.5+V((0,0,r*1.6)),d*r*1.05+V((0,0,r*.55)),d*(r+l*.55)+sd*.5+V((0,0,r*.16)),d*(r+l)+sd+V((0,0,-.2))],[r*.5,r*.46,r*.26,r*.07],8,9,mat,ts))
def trunk(pts,rs,mat='bark',ts=1.6,seg=14,n=14,s=0,g=.13): return rough(tube(pts,rs,seg,n,mat,ts,mod=lambda a,t:1+g*math.sin(a*3+t*4+s)+g*.6*math.sin(a*7-t*6+s)),rs[0]*.1,1.6,int(s*3))
@prop(aod=1.8,cut=0)
def tree_a():
    R.seed(3); o=[trunk([(0,0,-.3),(.1,0,1.2),(.5,.2,3),(.2,.5,4.6)],[.85,.58,.46,.4],s=1)]; rootsof(o,.6,7,'bark',1.4)
    for d in ((1,.2,.7),(-1,.3,.8),(.1,-1,.9),(-.2,1,1.1),(.5,.4,1.3)): branch(o,(.2,.45,4.4),d,2.9,.3,3,'bark',1.4)
    return o
@prop(aod=1.8,cut=0)
def tree_b(): # weeping, skirted
    R.seed(9); o=[trunk([(0,0,-.3),(-.3,0,1.0),(.2,.3,2.6),(.9,.1,4.0),(1.9,-.2,4.9)],[1.1,.7,.52,.42,.3],s=2.2,g=.18)]; rootsof(o,.75,8,'bark',1.4,2.6)
    tips=[]
    for d in ((1,.3,.35),(1,-.8,.4),(-.7,.6,.7),(-1,-.4,.6),(0,1,.5),(.2,-1,.6)):
        a=V((.9,.1,4.0)) if d[0]>0 else V((.3,.3,3.0)); e=a+V(d).normalized()*3.2; m=a.lerp(e,.5)+V((0,0,.7)); o.append(tube([a,m,e],[.26,.16,.05],7,7,'bark',1.4)); tips+=catmull([a,m,e],8)[2:]
    for q in tips:
        for _ in range(4): L=ru(1.3,2.9); s=q+V((ru(-.4,.4),ru(-.4,.4),0)); o.append(T(tube([s,s+V((ru(-.15,.15),ru(-.15,.15),-L*.5)),s+V((ru(-.25,.25),ru(-.25,.25),-L))],[.05,.1,.015],4,4,'moss',1.2,.25,cap=False),.8,1.1,1.0))
    return o
@prop(aod=1.8,cut=0)
def tree_c(): # tall dead pine
    R.seed(4); o=[trunk([(0,0,-.3),(.05,0,5),(-.1,.1,10),(.15,0,15)],[.42,.3,.2,.04],n=12,seg=9,s=.5)]; rootsof(o,.32,5,'bark',1.4,1.8)
    for i in range(24): z=3.5+i*.46; a=i*2.4; L=ru(.7,2.0)*(1-i/34); d=V((math.cos(a),math.sin(a),0)); o.append(tube([V((0,0,z)),d*L*.5+V((0,0,z-.1)),d*L+V((0,0,z-ru(.1,.5)))],[.055,.035,.008],4,4,'bark',1.2))
    return o
@prop(aod=1.8,cut=0)
def tree_t(): # colossal forest trunk that leaves the top of the frame
    R.seed(6); o=[trunk([(0,0,-.5),(.1,0,3),(-.2,.2,12),(.2,.1,26)],[1.9,1.25,1.0,.7],ts=2.6,seg=20,n=16,s=3,g=.09)]; rootsof(o,1.3,8,'bark',2.2,1.8)
    for i in range(7): branch(o,(0,.1,13+i*1.7),(math.cos(i*2.2),math.sin(i*2.2),.25),4.2,.26,1,'bark',2)
    return o
@prop(aod=.8)
def stump(): R.seed(2); o=[trunk([(0,0,-.2),(0,0,.4),(.03,0,.72)],[.62,.46,.42],n=7,s=2)]; rootsof(o,.42,6,'bark',1.2,1.6); o.append(cyl('beam',(.03,0,.73),(.82,.8,.05),ts=.5,seg=14)); return o
def boulder(r,sc,seed,mat='rock',ts=2,sub=3,amt=.28): o=prim('ico',mat,(0,0,0),tuple(2*r*s for s in sc),sub=sub,ts=ts); rough(o,r*amt,1.1/r,seed); rough(o,r*.06,4/r,seed+9); boxuv(o,ts); return o
@prop(aod=1.5)
def rock_a(): return [xf(boulder(1.0,(1.2,.9,.8),1),(0,0,.35))]
@prop(aod=1)
def rock_b(): return [xf(boulder(.55,(1.1,1,.8),5,ts=1.3),(0,0,.2)),xf(boulder(.32,(1,1.1,.8),6,ts=1.3),(.7,.2,.1))]
@prop(aod=2.5,cut=0)
def rock_c(): return [xf(boulder(2.3,(1,.85,1.5),11,ts=3),(0,0,1.6)),xf(boulder(1.1,(1.2,.9,.7),12,ts=2.4),(2.0,.4,.3))]
@prop(aod=5,cut=0)
def cliff(): return [xf(boulder(5,(1.5,.75,1.3),21,ts=5,sub=4,amt=.34),(0,0,2.6))]
@prop(aod=1.2)
def menhir():
    o=boulder(1.0,(.7,.42,2.0),31,ts=2,sub=3,amt=.16); xf(o,(0,0,1.6)); r=[tube([(.36*math.cos(a),-.44,2.1+.36*math.sin(a)) for a in [i*2*pi/20 for i in range(21)]],[.06]*21,6,mat='rock',ts=1,raw=True,cap=False),prim('sph','glow_blue',(0,-.4,2.1),(.24,.14,.24),seg=10)]
    for i in range(4): r.append(tube([(-.5,-.36,1.0-i*.16),(-.17,-.46,1.08-i*.16),(.17,-.46,.95-i*.16),(.5,-.36,1.03-i*.16)],[.035]*4,5,8,'rock',1))
    return [o]+r
def bellf(h,s,a=0,mat='glow_green',lean=.5):
    d=V((math.cos(a),math.sin(a),0)); top=d*lean*.55+V((0,0,h)); e=d*(lean+.12*s)+V((0,0,h-.22*s)); o=[T(tube([(0,0,-.05),d*.06*h+V((0,0,h*.55)),top,e],[.022*s,.02*s,.017*s,.014*s],6,14,'stem',.6),.4,.55,.4)]
    def pm(ang,t,r,z): f=1+.0*t; k=abs(math.sin(ang*2.5)); return (r*(1-.0*k)*math.sin(ang),-r*math.cos(ang),z-(1-t)*.16*s*(1-k)*0+ (.13*s*(k)*(1-t)**1.5))
    fl=lathe([(.20*s,-.42*s),(.17*s,-.30*s),(.15*s,-.17*s),(.105*s,-.05*s),(.03*s,.02*s)],20,'gill',.5,pm); xf(fl,tuple(e)); T(fl,.75,1.35,.55); inn=lathe([(.185*s,-.40*s),(.155*s,-.28*s),(.13*s,-.17*s),(.0,-.07*s)],14,mat,.5,pm); xf(inn,tuple(e)); return o+[fl,inn]
@prop(aod=.7)
def bellflower(): R.seed(1); return sum([xf_all(bellf(h,s,a,lean=l),(x,y,0)) for h,s,a,l,x,y in ((2.3,1.25,.3,.7,0,0),(1.7,1.0,2.6,.5,.2,.2),(1.35,.85,4.6,.45,-.25,.1))],[])
@prop(aod=.5)
def bellflower_s(): R.seed(2); return sum([xf_all(bellf(h,s,a,lean=.25),(x,y,0)) for h,s,a,x,y in ((.75,.5,.3,0,0),(.6,.42,2.2,.25,.15),(.5,.4,4.3,-.2,.2),(.68,.42,5.4,.1,-.28))],[])
def xf_all(os_,loc=(0,0,0),rot=(0,0,0),scale=1): return [xf(o,loc,rot,scale) for o in os_]
# ================= village
def window(x,y,z,w,h,rot=0,mat='win_amber',arch=False):
    o=[box(mat,(0,0,0),(w,.05,h),bv=0),box('beam',(0,-.04,h/2+.05),(w+.22,.12,.1),ts=.6),box('beam',(0,-.05,-h/2-.05),(w+.26,.17,.1),ts=.6)]+[box('beam',(s*(w/2+.05),-.03,0),(.1,.1,h),ts=.6) for s in (-1,1)]+[box('beam',(0,-.03,0),(.045,.05,h),ts=.6,bv=0),box('beam',(0,-.03,h*.08),(w,.05,.045),ts=.6,bv=0)]
    return [xf(q,(x,y,z),(0,0,rot)) for q in o]
def slit(w,h,mat='win_red',frame=True): # a tall narrow light with a pointed head, bars and a stone lip, front -Y
    z0=-h/2; z1=h*.14; P=[(-w/2,z0),(w/2,z0),(w/2,z1)]+[(w/2*(1-t)**.72*1.0,z1+(h/2-z1)*math.sin(t*pi/2)) for t in (.25,.5,.75,1)]+[(-w/2*(1-t)**.72,z1+(h/2-z1)*math.sin(t*pi/2)) for t in (.75,.5,.25)]+[(-w/2,z1)]
    o=[mk('lancet',[(x,-.05,z) for x,z in P],[tuple(range(len(P)))],mat,smooth=False)]
    if frame: Q=[(-w/2-.05,z0),(-w/2-.05,z1)]+[(-(w/2+.05)*(1-t)**.72,z1+(h/2+.09-z1)*math.sin(t*pi/2)) for t in (.3,.65,1)]+[((w/2+.05)*(1-t)**.72,z1+(h/2+.09-z1)*math.sin(t*pi/2)) for t in (.65,.3)]+[(w/2+.05,z1),(w/2+.05,z0)]; o+=[tube([(x,-.06,z) for x,z in Q],[.075]*len(Q),5,mat='wall',ts=1.0,raw=True),box('wall',(0,-.1,z0-.06),(w+.34,.3,.13),ts=1.2),box('iron',(0,-.1,-h*.06),(.05,.05,h*.9),bv=0,ts=.4)]+[box('iron',(0,-.1,h*k),(w,.045,.045),bv=0,ts=.4) for k in (-.27,-.02)]
    return o
def door(x,y,z,w=1.0,h=2.0,rot=0,mat='planks',tc=(.55,.4,.45)):
    o=[T(box(mat,(0,0,h/2),(w,.1,h),ts=.9),*tc)]+[box('beam',(s*(w/2+.07),-.02,h/2),(.15,.2,h+.1),ts=.7) for s in (-1,1)]+[box('beam',(0,-.02,h+.08),(w+.36,.22,.17),ts=.7),prim('sph','brass',(w*.34,-.09,h*.47),(.09,.09,.09),seg=8,ts=.2)]+[box('iron',(-w*.12,-.06,h*k),(w*.7,.03,.07),ts=.4,bv=0) for k in (.22,.78)]
    return [xf(q,(x,y,z),(0,0,rot)) for q in o]
def gable(w,d,z,h,over=.45,bend=.25,mat='shingle',seg=10,tc=(1,1,1)):
    # curved, sagging roof
    vs=[];uv=[];fs=[]; hw=w/2+over; n=seg; ts=2.0
    for s in (-1,1):
        b=len(vs)
        for j in range(n+1):
            y=-(d/2+over)+(d+2*over)*j/n; sag=-.22*math.sin(j/n*pi)
            for i in range(7):
                t=i/6; x=s*hw*(1-t); zz=z-over*.55+(h+over*.55)*(t**(1+bend)); vs.append((x,y,zz+sag*t+.05*math.sin(j*1.3+i)*(1-t))); uv.append((y/ts,t*math.hypot(hw,h)/ts))
        for j in range(n):
            for i in range(6): a=b+j*7+i; fs.append((a,a+1,a+8,a+7) if s<0 else (a,a+7,a+8,a+1))
    o=mk('roof',vs,fs,mat,uv); mod(o,'SOLIDIFY',thickness=.12,offset=-1); sharp(o,50); o.data.materials.clear(); o.data.materials.append(material(mat)); T(o,*tc)
    tri=[]
    for y,sg in ((-d/2,-1),(d/2,1)):
        pr=[(-w/2,z)]+[(-hw*(1-t/6)*(w/2/hw),z+(h)*((t/6)**(1+bend))) for t in range(1,7)]+[(hw*(1-t/6)*(w/2/hw),z+h*((t/6)**(1+bend))) for t in range(5,0,-1)]+[(w/2,z)]; vs=[(a,y,b) for a,b in pr]; q=mk('gab',vs,[tuple(range(len(vs)))],'plaster'); boxuv(q,2.0); fixn(q)
        if (q.data.polygons[0].normal.y*sg)<0: flip(q)
        tri.append(q); tri+=[box('beam',(0,y+sg*.05,z+h*.42),(.16,.12,h*.84),ts=.8),box('beam',(0,y+sg*.05,z+.06),(w+.1,.16,.2),ts=.8)]
        for s in (-1,1): tri.append(tube([(s*hw*.99,y+sg*(over-.04),z-over*.5),(s*hw*.5,y+sg*(over-.04),z+h*.5**(1+bend)-.02),(0,y+sg*(over-.04),z+h-.06)],[.1,.1,.1],4,7,'beam',.8))
    return [o]+tri
def frame(w,d,z0,z1,mat='plaster',ts=2.0,skew=0):
    o=[box(mat,(0,0,(z0+z1)/2),(w,d,z1-z0),ts=ts,bv=0)]
    for sx in (-1,1):
        for sy in (-1,1): o.append(box('beam',(sx*w/2,sy*d/2,(z0+z1)/2),(.24,.24,z1-z0),ts=.8))
    h=z1-z0
    for sy in (-1,1):
        for k in (-.25,.25): o.append(box('beam',(k*w,sy*(d/2+.02),(z0+z1)/2),(.14,.1,h),ts=.8))
        o+=[box('beam',(0,sy*(d/2+.03),z1-.08),(w+.2,.14,.18),ts=.8),box('beam',(0,sy*(d/2+.03),z0+.08),(w+.2,.14,.18),ts=.8)]
        for s in (-1,1): o.append(box('beam',(s*w*.375,sy*(d/2+.015),(z0+z1)/2),(.12,.08,h*1.05),(0,s*.32,0),ts=.8))
    for sx in (-1,1):
        o+=[box('beam',(sx*(w/2+.03),0,z1-.08),(.14,d+.2,.18),ts=.8),box('beam',(sx*(w/2+.03),0,z0+.08),(.14,d+.2,.18),ts=.8),box('beam',(sx*(w/2+.02),0,(z0+z1)/2),(.1,.14,h),ts=.8)]
        for s in (-1,1): o.append(box('beam',(sx*(w/2+.015),s*d*.27,(z0+z1)/2),(.08,.12,h*1.04),(s*.4,0,0),ts=.8))
    return o
def chimney(x,y,z0,z1,s=.6): 
    o=[box('brick',(x,y,(z0+z1)/2),(s,s,z1-z0),ts=1.6),box('brick',(x,y,z1),(s*1.25,s*1.25,.18),ts=1.6)]+[cyl('brick',(x+dx,y,z1+.25),(.22,.22,.4),ts=.8,seg=8) for dx in (-.14,.14)]; return o
def crook(objs,ax=.05,tw=.03,z0=0):
    for o in objs: warp(o,lambda c:(c.x*math.cos(tw*c.z)-c.y*math.sin(tw*c.z)+ax*max(0,c.z-z0)**1.35*.35,c.x*math.sin(tw*c.z)+c.y*math.cos(tw*c.z)+.03*math.sin(c.z*1.1),c.z+.03*math.sin(c.x*1.3)))
    return objs
@prop(aod=1.4)
def house_a():
    o=[box('wall',(0,0,.35),(4.7,4.3,.9),ts=2.2)]+frame(4.4,4,.8,3.0)+[xf(q,(0,-.25,0)) for q in frame(5.1,4.6,3.0,5.2)]+[xf(q,(0,-.25,0)) for q in gable(5.1,4.6,5.2,3.6)]+chimney(1.5,.8,5.5,9.0)
    o+=door(-.9,-2.05,.35,1.05,2.05)+window(1.15,-2.06,2.0,1.0,.95)+window(-1.2,-2.62,4.1,.95,1.05)+window(1.2,-2.62,4.1,.95,1.05)+window(0,-2.62,6.3,.7,.8)+window(2.24,.2,2.0,.9,.9,pi/2)+window(-2.24,.4,2.0,.9,.9,-pi/2)+window(2.6,-.2,4.1,.9,.95,pi/2)+[box('flag',(-.9,-2.5,.15),(1.6,.9,.34),ts=1.6)]; return crook(o,.05,.02,1)
@prop(aod=1.4)
def house_b():
    o=[box('wall',(0,0,.3),(4.1,3.7,.8),ts=2.2)]+frame(3.8,3.4,.7,2.9)+gable(3.8,3.4,2.9,3.4,.55,.35)+chimney(-1.2,.6,3.2,6.6,.7)+door(.8,-1.75,.3,1.0,1.95,tc=(.3,.45,.6))+window(-.85,-1.76,1.85,1.0,.95)+window(0,-1.8,3.9,.7,.75)+window(1.94,.3,1.85,.9,.9,pi/2)+window(-1.94,.3,1.85,.9,.9,-pi/2)+[box('flag',(.8,-2.2,.12),(1.5,.9,.3),ts=1.6)]; return crook(o,-.07,-.025,1)
@prop(aod=1.4)
def house_c():
    o=[box('wall',(0,0,.4),(3.2,3.2,1.0),ts=2.2)]+frame(2.9,2.9,.9,3.2)+[xf(q,(.1,-.15,0)) for q in frame(3.3,3.2,3.2,5.4)]+[xf(q,(.0,-.3,0)) for q in frame(3.7,3.6,5.4,7.4)]+[xf(q,(0,-.3,0)) for q in gable(3.7,3.6,7.4,4.6,.5,.4)]+door(0,-1.5,.4,1.0,2.0,tc=(.6,.25,.3))+window(.6,-1.82,4.3,.8,1.0)+window(-.7,-1.82,4.3,.8,1.0)+window(0,-2.12,6.4,1.1,1.0)+window(0,-2.12,8.6,.6,.8)+window(1.76,0,4.3,.8,.9,pi/2)+window(-1.6,0,4.3,.8,.9,-pi/2)+[box('flag',(0,-1.95,.18),(1.5,.9,.4),ts=1.6)]; return crook(o,.085,.03,1)
@prop(aod=1.2)
def tollbooth():
    o=[box('planks',(0,0,.15),(2.6,2.2,.3),ts=1.4)]+[box('beam',(x,y,1.5),(.16,.16,2.6),ts=.8) for x in(-1.1,1.1) for y in(-.9,.9)]+[box('planks',(0,.9,1.4),(2.2,.1,2.4),ts=1.4),box('planks',(-1.1,0,1.0),(.1,1.8,1.5),ts=1.4),box('planks',(1.1,0,1.0),(.1,1.8,1.5),ts=1.4),box('beam',(0,-.95,.95),(2.4,.5,.12),ts=.8),box('planks',(0,-.95,.5),(2.2,.1,.85),ts=1.4)]+gable(2.6,2.2,2.8,1.6,.35)+[xf(q,(0,-1.2,2.45)) for q in [box('planks',(0,0,0),(1.5,.07,.4),(0,.04,0),ts=1.2)]]; return crook(o,.06,.02)
@prop(aod=1)
def well():
    o=[lathe([(.95,0),(1.0,.1),(.98,.85),(1.02,.95),(.8,1.0),(.76,.9),(.76,.1)],18,'wall',1.6),T(lathe([(.77,.35),(0,.35)],14,'velvet',1),.05,.06,.15)]+[box('beam',(s*1.0,0,1.5),(.15,.18,2.2),ts=.8) for s in (-1,1)]+[cyl('beam',(0,0,2.1),(.18,.18,2.1),(0,pi/2,0),ts=.8,seg=8),tube([(.1,0,2.1),(.1,0,1.25)],[.02,.02],5,2,'straw',.3),lathe([(.13,1.0),(.17,1.28),(.15,1.28),(.12,1.02)],10,'planks',.6)]+gable(2.5,1.7,2.5,1.0,.2); xf(o[-0-1],(0,0,0)); return o
@prop(aod=.5)
def fence(): R.seed(3); o=[box('beam',(0,0,z),(2.1,.07,.13),(0,ru(-.03,.03),0),ts=.8) for z in (.45,.9)]; o+=[box('planks',((i-3)*.31,-.06,.6+ru(-.05,.08)),(.2,.045,1.25+ru(-.1,.12)),(ru(-.05,.05),ru(-.08,.08),0),ts=.8) for i in range(7)]; return o+[box('beam',(-1.02,0,.65),(.16,.16,1.5),ts=.8)]
@prop(aod=.8)
def stonewall(): R.seed(5); o=[]; [o.append(rough(box('wall',(ru(-.08,.08)+(i-1.5)*.76+(.38 if r%2 else 0),0,.17+r*.3),(ru(.68,.8),.5+ru(-.06,.06),.3),(0,ru(-.03,.03),ru(-.05,.05)),ts=2.4,bv=.05),.02,3,i+r*5)) for r in range(3) for i in range(4)]; return o
@prop(aod=.5)
def signpost(): return [tube([(0,0,-.2),(.03,0,1.2),(-.02,0,2.5)],[.08,.075,.06],7,6,'beam',.7),box('planks',(.45,-.08,2.1),(1.1,.06,.26),(0,.06,.1),ts=.8),box('planks',(-.42,-.08,1.75),(1.0,.06,.26),(0,-.05,-.15),ts=.8),box('planks',(.3,-.08,1.4),(.8,.06,.22),(0,-.12,.25),ts=.8)]
@prop(aod=.5)
def barrel(): return [lathe([(.3,0),(.36,.18),(.385,.45),(.36,.72),(.3,.9)],16,'planks',.7),cyl('planks',(0,0,.87),(.58,.58,.04),ts=.7,seg=16)]+[lathe([(r-.004,z-.03),(r+.012,z-.025),(r+.012,z+.025),(r-.004,z+.03)],16,'iron',.5) for z,r in ((.14,.352),(.76,.352),(.38,.388),(.52,.388))]
@prop(aod=.5)
def crate(): return [box('planks',(0,0,.35),(.66,.66,.66),ts=.8)]+[box('beam',(x,y,.35),(.09,.09,.7),ts=.6) for x in(-.33,.33) for y in(-.33,.33)]+[box('beam',(0,y,z),(.7,.08,.08),ts=.6) for y in(-.34,.34) for z in(.04,.66)]+[box('beam',(0,-.345,.35),(.08,.05,.85),(0,.8,0),ts=.6)]
@prop(aod=.8)
def cart():
    o=[box('planks',(0,0,.75),(1.3,2.2,.1),ts=1.2)]+[box('planks',(s*.65,0,1.0),(.07,2.2,.45),(0,s*.15,0),ts=1.2) for s in(-1,1)]+[box('planks',(0,1.08,1.0),(1.3,.07,.45),ts=1.2)]+[tube([(s*.4,-1.0,.75),(s*.38,-2.4,.5)],[.05,.04],6,3,'beam',.7) for s in (-1,1)]
    for s in (-1,1):
        o.append(tube([(s*.82,.1+.6*math.cos(a),.62+.6*math.sin(a)) for a in [i*2*pi/18 for i in range(19)]],[.055]*19,6,mat='beam',ts=.6,raw=True,cap=False)); o+=[tube([(s*.82,.1,.62),(s*.82,.1+.58*math.cos(a),.62+.58*math.sin(a))],[.035,.03],5,2,'beam',.6) for a in [i*pi/4 for i in range(8)]]; o.append(cyl('iron',(s*.82,.1,.62),(.2,.2,.18),(0,pi/2,0),ts=.4,seg=10))
    return o
@prop(aod=.5)
def bench(): return [box('planks',(0,0,.45),(1.5,.4,.08),ts=.9)]+[box('beam',(s*.6,0,.22),(.1,.34,.44),(0,s*.08,0),ts=.6) for s in(-1,1)]
@prop(aod=.6)
def table(): return [cyl('planks',(0,0,.72),(1.3,1.3,.08),ts=1.0,seg=18,bv=.01),tube([(0,0,.7),(0,0,.3),(0,0,.1)],[.12,.08,.14],8,6,'beam',.6)]+[tube([(0,0,.15),(.4*math.cos(a),.4*math.sin(a),.02)],[.07,.05],6,3,'beam',.6) for a in (.4,2.5,4.6)]
# ================= lamps
def lantern(z,s=1.0,glass=None,x=0,y=0,mat='brass'):
    o=[lathe([(.0,z-.02*s),(.115*s,z-.015*s),(.13*s,z+.0),(.11*s,z+.035*s),(.095*s,z+.045*s)],12,mat,.4),lathe([(.105*s,z+.33*s),(.15*s,z+.34*s),(.13*s,z+.39*s),(.06*s,z+.46*s),(.05*s,z+.5*s),(.065*s,z+.52*s),(.0,z+.56*s)],12,mat,.4)]+[tube([(.1*s*math.cos(a),.1*s*math.sin(a),z+.03*s),(.125*s*math.cos(a),.125*s*math.sin(a),z+.19*s),(.105*s*math.cos(a),.105*s*math.sin(a),z+.35*s)],[.009*s]*3,4,5,mat,.3) for a in [i*pi/2+pi/4 for i in range(4)]]
    if glass: o.append(lathe([(.06*s,z+.04*s),(.1*s,z+.11*s),(.105*s,z+.2*s),(.08*s,z+.3*s),(.05*s,z+.34*s)],12,glass,.4))
    return [xf(q,(x,y,0)) for q in o]
@prop(aod=.3,ground=False)
def lamp(): # Latch's lamp, origin at the ring it hangs from; the lit blob is added in game
    o=lantern(-.72,1.15); o+=[tube([(.075*math.cos(a),0,-.03+.075*math.sin(a)) for a in [i*2*pi/14 for i in range(15)]],[.011]*15,5,mat='brass',ts=.2,raw=True,cap=False)]; o.append(lathe([(.045,-.66),(.02,-.7),(.05,-.73),(.03,-.76),(0,-.77)],10,'brass',.3)); return o
@prop(aod=.4,ground=False)
def pole(): # hooked lamplighter's pole, grip at origin, length along Z
    o=[tube([(0,0,-.95),(.012,0,0),(-.01,0,1.15)],[.021,.024,.02],8,8,'beam',.4),lathe([(.0,-.97),(.03,-.96),(.028,-.86),(.022,-.85)],8,'iron',.3),lathe([(.024,1.08),(.036,1.1),(.034,1.2),(.02,1.24),(.012,1.32),(0,1.33)],10,'brass',.3)]
    o.append(tube([(0,0,1.15),(0,-.08,1.22),(0,-.17,1.2),(0,-.2,1.1),(0,-.14,1.03)],[.02,.019,.017,.013,.003],7,12,'iron',.3)); o.append(tube([(0,.02,1.2),(0,.06,1.27),(0,.05,1.36)],[.013,.011,.008],6,5,'brass',.3)); o.append(tube([(.02*math.cos(i*.9),.02*math.sin(i*.9),-.1+i*.014) for i in range(26)],[.008]*26,4,mat='cloth',ts=.2,raw=True)); T(o[-1],.6,.15,.12); return o
@prop(aod=.4,ground=False)
def snufferpole(): return [tube([(0,0,-1.3),(0,0,0),(0,0,1.7)],[.02,.022,.018],7,6,'iron',.5),tube([(0,0,1.65),(0,-.1,1.8),(0,-.26,1.78),(0,-.3,1.68)],[.018,.017,.015,.014],6,9,'iron',.4),xf(lathe([(.15,-.3),(.155,-.28),(.1,-.12),(.03,0),(0,.02)],14,'brass',.35),(0,-.3,1.68)),T(xf(lathe([(.143,-.29),(.09,-.12),(0,-.02)],12,'velvet',.35),(0,-.3,1.68)),.05,.05,.08)]
@prop(aod=.4,ground=False)
def keyhalberd():
    o=[tube([(0,0,-1.1),(0,0,0),(0,0,1.75)],[.027,.03,.026],8,6,'iron',.5)]; o.append(tube([(0,.2*math.cos(a)*.9,1.98+.2*math.sin(a)) for a in [i*2*pi/18 for i in range(19)]],[.035]*19,7,mat='brass',ts=.4,raw=True,cap=False))
    o+=[box('iron',(0,-.22,1.5),(.045,.36,.12),ts=.4,bv=.012),box('iron',(0,-.26,1.27),(.045,.44,.13),ts=.4,bv=.012),box('iron',(0,-.42,1.39),(.045,.1,.32),ts=.4,bv=.012)]; o+=[lathe([(.03,z-.04),(.055,z),(.03,z+.04)],10,'brass',.3) for z in (1.12,1.66)]; return o
@prop(aod=.3,ground=False)
def gaff(): return [tube([(0,0,-.8),(0,0,.0),(.02,0,1.3)],[.022,.024,.018],7,6,'beam',.5),tube([(.02,0,1.25),(.02,-.05,1.45),(.02,-.2,1.5),(.02,-.27,1.36),(.02,-.18,1.27)],[.018,.018,.017,.012,.002],6,12,'iron',.3)]
@prop(aod=.3,ground=False)
def rod(): return [tube([(0,0,-.3),(0,-.5,.4),(0,-1.5,1.35),(0,-2.7,1.75),(0,-3.3,1.6)],[.022,.02,.014,.009,.005],6,14,'beam',.5),tube([(0,-3.3,1.6),(0,-3.4,.4),(0,-3.4,-1.1)],[.004,.004,.004],3,5,'cloth',.4),cyl('brass',(0,-.12,-.08),(.12,.12,.06),(0,pi/2,0),ts=.2,seg=10)]
@prop(aod=.6)
def streetlamp():
    o=[lathe([(.26,0),(.27,.08),(.2,.16),(.13,.3),(.1,.5),(.075,.6)],12,'iron',.7),tube([(0,0,.5),(.02,0,1.8),(0,0,3.0)],[.07,.05,.045],8,8,'iron',.7)]+lantern(3.0,1.9,mat='iron'); o.append(tube([(-.28,0,2.7),(.28,0,2.7)],[.022,.022],6,3,'iron',.4)); return o+[tube([(0,s*.02,2.2),(s*.18,0,2.45),(s*.1,0,2.75)],[.02,.02,.012],5,7,'iron',.4) for s in (-1,1)]
@prop(aod=.9)
def waylamp(): # shrine: a stone hand rising from a plinth, a lamp under the fingers
    o=[box('wall',(0,0,.12),(1.7,1.5,.3),ts=2,bv=.04),box('wall',(0,.05,.42),(1.3,1.1,.36),ts=2,bv=.04)]
    S=[caps((0,.42,.5),(0,.5,1.5),.24,.2),caps((0,.5,1.5),(0,.36,2.1),.21,.24),sph((0,.18,2.3),.3,(1.2,1.1,.55))]
    for i,(x,L) in enumerate(((-.27,.52),(-.09,.66),(.1,.64),(.28,.5))): a=V((x,-.02,2.32)); b_=V((x*1.25,-.28,2.24)); c=V((x*1.35,-.28-L*.3,2.24-L*.55)); S+=[caps(a,b_,.095,.085),caps(b_,c,.082,.05)]
    S+=[caps((.24,.3,2.1),(.48,.02,1.95),.1,.08),caps((.48,.02,1.95),(.46,-.18,1.75),.078,.045)]; o.append(blob(S,.034,1700,'handstone',1.0,2,noise_=.02,nf=5)); return o+lantern(.62,1.9,y=-.18)
@prop(aod=.4)
def hanglamp(): return [tube([(0,0,0),(0,0,-.5)],[.012,.012],5,2,'iron',.3)]+lantern(-1.05,1.0,mat='iron')
@prop(aod=.4)
def floatlamp(): return [cyl('planks',(0,0,.03),(.44,.44,.08),ts=.5,seg=8)]+[box('iron',(sx*.13,sy*.13,.3),(.025,.025,.44),ts=.3,bv=0) for sx in(-1,1) for sy in(-1,1)]+[box('glow_blue',(0,0,.29),(.22,.22,.38),bv=0),box('iron',(0,0,.53),(.34,.34,.04),ts=.3,bv=0),lathe([(.2,.55),(.08,.68),(.03,.72),(0,.73)],4,'iron',.3)]+[box('iron',(0,s*.118,.29),(.26,.012,.02),(0,k*.8,0),ts=.3,bv=0) for s in(-1,1) for k in(-1,1)]
@prop(aod=1)
def brazier():
    o=[lathe([(.0,1.05),(.2,1.07),(.42,1.2),(.52,1.36),(.56,1.42),(.5,1.42),(.38,1.28),(.0,1.2)],16,'iron',.7)]+[tube([(.3*math.cos(a),.3*math.sin(a),1.12),(.16*math.cos(a),.16*math.sin(a),.65),(.42*math.cos(a),.42*math.sin(a),.0)],[.04,.032,.045],6,10,'iron',.6) for a in (.5,2.6,4.7)]; o.append(tube([(.57*math.cos(a),.57*math.sin(a),1.42) for a in [i*2*pi/20 for i in range(21)]],[.035]*21,5,mat='iron',ts=.5,raw=True,cap=False)); o+= [prim('ico','glow_violet',(.22*math.cos(i*1.1),.22*math.sin(i*1.1),1.3),(.2,.2,.14),sub=1) for i in range(6)]; return o+[tube([(.16*math.cos(a),.16*math.sin(a),.65) for a in [i*2*pi/12 for i in range(13)]],[.022]*13,5,mat='iron',ts=.5,raw=True,cap=False)]
# ================= gates
@prop(aod=1.2)
def gate_post(): return [box('wall',(0,0,1.6),(.9,.9,3.2),ts=2.2,bv=.05),box('wall',(0,0,3.3),(1.2,1.2,.25),ts=2.2,bv=.05),box('wall',(0,0,.15),(1.15,1.15,.35),ts=2.2,bv=.05),lathe([(.42,3.42),(.36,3.6),(.1,3.95),(0,4.0)],8,'wall',1.2)]
@prop(aod=.6)
def gate_leaf(): # hinge at x=0, 2 wide
    o=[box('planks',(1.0,0,1.5),(1.9,.1,2.7),ts=1.4)]+[box('beam',(1.0,-.08,z),(1.95,.09,.2),ts=.8) for z in (.45,1.5,2.55)]+[box('beam',(1.0,-.08,1.5),(.18,.08,2.6),(0,.62,0),ts=.8)]+[box('iron',(.45,-.14,z),(.9,.03,.1),ts=.5) for z in (.45,2.55)]; return o+[prim('sph','iron',(1.75,-.16,1.5),(.16,.1,.16),ts=.3,seg=8)]
@prop(aod=.8,ground=False)
def portcullis(): # 4 wide, 4.6 high
    o=[box('iron',((i-4)*.48,0,2.35),(.09,.09,4.5),ts=.6,bv=0) for i in range(9)]+[box('iron',(0,0,z*.62+.45),(4.0,.07,.09),ts=.6,bv=0) for z in range(7)]; return o+[lathe([(0,-.12),(.07,.1),(0,.14)],4,'iron',.4) if False else xf(lathe([(.0,-.18),(.07,.06),(.05,.1)],4,'iron',.4),((i-4)*.48,0,.08)) for i in range(9)]
def gothic(w,h,n=14,k=.62): # pointed arch outline from left foot to right foot
    s=h*k; r=[]
    for i in range(n+1):
        t=i/n
        if t<.5: q=t*2; x=-w/2*math.cos(q*pi/2)**.82; z=(h-s)*1+s*math.sin(q*pi/2)**1.05 
        else: q=(1-t)*2; x=w/2*math.cos(q*pi/2)**.82; z=(h-s)+s*math.sin(q*pi/2)**1.05
        r.append((x,z))
    return [(-w/2,0)]+r+[(w/2,0)]
@prop(aod=1.6)
def arch_stone(): # 5 wide opening
    g=gothic(5,6); return [tube([(x,0,z) for x,z in g],[.42]*len(g),8,mat='wall',ts=2.2,raw=True)]+[tube([(x*.93,-.3,z*.97) for x,z in g],[.12]*len(g),6,mat='wall',ts=1.4,raw=True)]+[box('wall',(s*2.55,0,.3),(1.2,1.2,.7),ts=2.2,bv=.06) for s in(-1,1)]
# ================= nave kit
@prop(aod=1.6)
def pillar(): # 10 high
    o=[lathe([(1.0,0),(1.02,.25),(.9,.32),(.88,.5),(.72,.62),(.62,.75)],16,'wall',2.2),lathe([(.5,.7),(.48,5),(.5,8.2)],14,'wall',2.2),lathe([(.55,8.1),(.62,8.25),(.7,8.6),(.95,8.95),(1.02,9.2),(.98,9.4)],16,'wall',2.2)]; return o+[tube([(.56*math.cos(a),.56*math.sin(a),.6),(.56*math.cos(a),.56*math.sin(a),8.2)],[.13,.13],7,2,'wall',2.2) for a in [i*pi/4 for i in range(8)]]
@prop(aod=2.2,ground=False)
def rib(): # spans 9, springs from 0, apex 5
    g=gothic(9,5.2,18,.98)[1:-1]; o=[tube([(x,0,z) for x,z in g],[.34]*len(g),8,mat='wall',ts=2.2,raw=True),tube([(x*.95,0,z*.94) for x,z in g],[.17]*len(g),6,mat='wall',ts=1.6,raw=True)]; return o+[prim('sph','wall',(0,0,4.9),(.9,.9,.7),ts=1.5,seg=10)]
@prop(aod=2.2)
def navewall(): # bay 6 wide, 11 high, wall plane y=0 facing -Y, blind arch
    o=[]; g=gothic(3.2,7.4,14,.42); 
    vs=[(x,0,z+1.2) for x,z in g]; n=len(vs); W=[(-3,0,0),(-3,0,11),(3,0,11),(3,0,0)]
    # wall with hole: ring strips to the outer rect
    outer=[]
    for x,z in g:
        if z<=0.01: outer.append((-3 if x<0 else 3,0,0))
        else:
            t=min(1,z/7.4); outer.append((-3,0,z*1.25) if x<-1.45 else (3,0,z*1.25) if x>1.45 else (x*1.875,0,11))
    m=len(g); V_=vs+outer; F=[(i,i+1,m+i+1,m+i) for i in range(m-1)]; w=mk('w',V_,F,'wall'); fixn(w); boxuv(w,2.4)
    if w.data.polygons[0].normal.y>0: flip(w)
    o.append(w); bk=mk('b',[(x*1.0,.55,z) for x,_,z in vs],[tuple(range(n))],'wall'); boxuv(bk,2.4); 
    if bk.data.polygons[0].normal.y>0: flip(bk)
    o.append(T(bk,.6)); jm=mk('j',vs+[(x,.55,z) for x,_,z in vs],[(i,n+i,n+i+1,i+1) for i in range(n-1)],'wall'); boxuv(jm,2.4); fixn(jm); c=jm.data.polygons[2]; 
    if c.normal.x*(-1)>0 and c.center.x<0: flip(jm)
    o.append(jm); o.append(box('wall',(0,-.12,.6),(6,.35,1.2),ts=2.4,bv=.04)); o.append(tube([(x*1.03,-.08,z+1.2) for x,z in g],[.14]*n,6,mat='wall',ts=1.6,raw=True)); o.append(box('wall',(0,-.15,9.4),(6,.4,.3),ts=2.4,bv=.04)); return o
@prop(aod=.6,ground=False)
def lancet(): # glowing stained window to sit in the blind arch
    g=gothic(2.7,6.6,14,.42); n=len(g); w=mk('w',[(x,0,z) for x,z in g],[tuple(range(n))],'stained'); boxuv(w,3.4,(.5,.2)); 
    if w.data.polygons[0].normal.y>0: flip(w)
    return [w]+[tube([(x,-.05,z) for x,z in g],[.09]*n,5,mat='wall',ts=1.2,raw=True),tube([(0,-.05,0),(0,-.05,6.2)],[.06,.06],5,2,'wall',1.2)]
@prop(aod=1)
def bigdoor(): # 4.2 x 6 double door in a stone frame, faces -Y; leaves separate
    g=gothic(4.4,6.4); return [tube([(x,0,z) for x,z in g],[.36]*len(g),8,mat='wall',ts=2.2,raw=True)]+[tube([(x*1.17,-.12,z*1.07) for x,z in g],[.2]*len(g),6,mat='wall',ts=1.6,raw=True)]
@prop(aod=.8)
def bigdoor_leaf(): # hinge x=0 -> 2.1 wide, right half of pointed arch
    pts=[(0,0),(2.12,0)]; g=[(x,z) for x,z in gothic(4.3,6.3) if x<=0.01]; prof=[(x+2.15,z) for x,z in g]; vs=[(x,0,z) for x,z in prof]+[(2.15,0,0)]; q=mk('d',vs,[tuple(range(len(vs)))],'planks'); boxuv(q,1.6); mod(q,'SOLIDIFY',thickness=.16,offset=0); sharp(q,30); T(q,.7,.6,.75)
    return [q]+[box('iron',(1.0,s*.1,z),(1.7,.03,.14),ts=.5) for z in (1.0,2.6,4.2) for s in (-1,1)]+[prim('sph','iron',(1.9,-.16,2.2),(.24,.14,.24),ts=.3,seg=8)]
@prop(aod=.6)
def pew(): return [box('planks',(0,0,.45),(2.6,.42,.07),ts=1.0),box('planks',(0,.24,.8),(2.6,.07,.75),(.12,0,0),ts=1.0)]+[box('beam',(s*1.32,.05,.55),(.1,.6,1.1),ts=.7) for s in (-1,1)]
@prop(aod=.6)
def candelabra():
    o=[lathe([(.28,0),(.26,.06),(.1,.14),(.05,.3)],12,'brass',.5),tube([(0,0,.2),(0,0,1.7)],[.03,.026],7,4,'brass',.4)]
    for i,x in enumerate((-.5,-.25,0,.25,.5)): z=1.7+.12*abs(x)*0; o+=[tube([(0,0,1.25),(x*.7,0,1.3),(x,0,1.7)],[.02,.02,.018],6,8,'brass',.4) if x else tube([(0,0,1.6),(0,0,1.7)],[.02,.02],6,2,'brass',.4),lathe([(.02,1.7),(.06,1.73),(.055,1.75)],8,'brass',.3)]; o=[*o[:-1],xf(o[-1],(x,0,0)),tube([(x,0,1.74),(x,0,2.0-.06*(i%2))],[.03,.026],7,3,'wax',.3),prim('ico','glow_amber',(x,0,2.06-.06*(i%2)),(.035,.035,.09),sub=1)]
    return o
@prop(aod=2)
def statue(): # hooded kneeling figure, hands cupped, 5 high
    S=[caps((0,.5,.6),(0,.35,2.4),1.0,.75),caps((-.6,-.3,.5),(-.6,.6,.6),.45,.55),caps((.6,-.3,.5),(.6,.6,.6),.45,.55),caps((0,.3,2.4),(0,.1,3.5),.75,.5),sph((0,-.05,4.15),.52,(1,1.1,1.15)),caps((0,.2,4.5),(0,.5,4.1),.3,.15)]
    for s in(-1,1): S+=[caps((s*.7,.2,3.4),(s*.95,-.3,2.5),.32,.26),caps((s*.95,-.3,2.5),(s*.25,-1.05,2.5),.25,.17),sph((s*.18,-1.2,2.55),.22,(.8,1.2,.5))]
    b_=blob(S,.075,2600,'handstone',2.2,2,noise_=.03,nf=2.5); return [b_,box('wall',(0,.2,.15),(2.9,2.9,.5),ts=2.4,bv=.06),T(prim('sph','velvet',(0,-.46,4.1),(.62,.4,.8),seg=12),.02,.02,.04)]
@prop(aod=1,ground=False)
def bigbell(): return [lathe([(1.0,-1.75),(1.04,-1.68),(.95,-1.5),(.8,-1.0),(.7,-.5),(.55,-.2),(.25,-.05),(0,0)],24,'brass',1.4),lathe([(.97,-1.73),(.75,-1.0),(.5,-.25),(0,-.1)],18,'iron',1.4),tube([(0,0,-.2),(0,0,-1.75)],[.04,.05],6,3,'iron',.6),prim('sph','iron',(0,0,-1.8),(.34,.34,.34),ts=.6,seg=10),tube([(0,0,-.05),(0,0,.5)],[.1,.1],8,2,'iron',.6)]
@prop(aod=1)
def altar(): return [box('wall',(0,0,.5),(3.0,1.3,1.0),ts=2.2,bv=.05),box('wall',(0,0,1.08),(3.4,1.6,.2),ts=2.2,bv=.04),box('carpet',(0,-.82,.72),(1.2,.03,.85),ts=1.2,bv=0),box('carpet',(0,0,1.195),(1.2,1.63,.02),ts=1.2,bv=0)]
@prop(aod=1)
def tomb(): return [box('wall',(0,0,.35),(1.2,2.4,.7),ts=2,bv=.04),box('wall',(0,0,.78),(1.4,2.6,.18),ts=2,bv=.04),blob([caps((0,.75,1.0),(0,-.7,.95),.26,.16),sph((0,.95,1.02),.17)],.04,500,'handstone',1,2)]
@prop(aod=.6)
def grave(): R.seed(8); return [rough(box('wall',(0,0,.5),(.7,.18,1.1),(.08,.06,0),ts=1.6,bv=.05),.02,3,2),box('wall',(0,0,.06),(.95,.4,.18),ts=1.6,bv=.04)]
@prop(aod=.6)
def rubble(): R.seed(11); return [rough(box('wall',(ru(-1,1),ru(-.8,.8),ru(.1,.3)),(ru(.35,.8),ru(.3,.6),ru(.25,.45)),(ru(-.5,.5),ru(-.5,.5),ru(0,3)),ts=2.2,bv=.05),.03,3,i) for i in range(9)]
@prop(aod=.4,ground=False)
def banner(): # hangs from y=0 plane, 1.6 x 3.4
    vs=[];uv=[];n=8;m=6
    for j in range(n+1):
        for i in range(m+1): u=i/m; t=j/n; vs.append(((u-.5)*1.6,-.05-.07*math.sin(u*9+t*2)*t,-3.4*t+(.28*(1-abs(u-.5)*2) if j==n else 0)*-1)); uv.append((u,1-t))
    q=mk('b',vs,[(j*(m+1)+i,(j+1)*(m+1)+i,(j+1)*(m+1)+i+1,j*(m+1)+i+1) for j in range(n) for i in range(m)],'tapestry',uv); mod(q,'SOLIDIFY',thickness=.03); return [q,tube([(-.95,-.05,.02),(.95,-.05,.02)],[.035,.035],6,2,'brass',.4)]
# ================= marsh kit
@prop(aod=.6,ground=False)
def boardwalk(): # 3 long (y), 2.2 wide, top at z=0
    R.seed(12); o=[rough(box('planks',(ru(-.06,.06),-1.5+.16+i*.3,-.05+ru(-.012,.012)),(2.2+ru(-.18,.12),.26,.07),(ru(-.03,.03),ru(-.02,.02),ru(-.04,.04)),ts=1.0),.008,4,i) for i in range(10)]; return o+[box('beam',(s*.85,0,-.17),(.16,3.05,.18),ts=.8) for s in(-1,1)]
@prop(aod=.6,ground=False)
def dockpost(): return [rough(tube([(0,0,-2.2),(.02,0,-.5),(0,.02,1.0)],[.15,.14,.12],9,7,'bark',.9),.02,4,1),cyl('beam',(0,.02,1.0),(.23,.23,.04),ts=.4,seg=9),tube([(.16*math.cos(i*.8),.16*math.sin(i*.8),.5+i*.012) for i in range(18)],[.022]*18,5,mat='straw',ts=.4,raw=True)]
@prop(aod=.7)
def boat():
    L=[];n=11;m=7
    vs=[];uv=[]
    for j in range(n):
        t=j/(n-1); y=(t-.5)*3.6; w=.68*math.sin(t*pi)**.55+.02; sh=.35*(2*abs(t-.5))**2.4
        for i in range(m): a=-pi/2+pi*i/(m-1); vs.append((w*math.sin(a),y,.5+sh-(.5+sh*.55)*math.cos(a)**.8)); uv.append((y/1.2,i/(m-1)*1.4))
    q=mk('b',vs,[(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(n-1) for i in range(m-1)],'planks',uv); mod(q,'SOLIDIFY',thickness=.06,offset=1); sharp(q,45); o=[T(q,.75,.7,.8)]
    return o+[box('beam',(0,y,.38),(1.15,.26,.05),ts=.8) for y in (-.7,.6)]+[tube([vs[j*m+k] for j in range(n)],[.045]*n,5,mat='beam',ts=.7,raw=True) for k in (0,m-1)]
@prop(aod=1.2)
def stilthut():
    o=[box('beam',(x,y,.6),(.18,.18,3.4),ts=.8) for x in(-1.6,1.6) for y in(-1.4,1.4)]+[box('planks',(0,-.3,1.6),(4,4.2,.14),ts=1.4)]+[xf(q,(0,.3,1.0)) for q in frame(3.1,2.6,.7,2.7,'planks',1.6)]+[xf(q,(0,.3,1.0)) for q in gable(3.1,2.6,2.7,2.2,.5,.3,'straw')]+window(.8,-1.02,2.7,.8,.8)+door(-.6,-1.0,1.68,.9,1.7); return crook(o,.05,.03,1)
@prop(aod=.5)
def netrack(): return [tube([(s*1.1,0,0),(s*1.0,0,1.9)],[.05,.04],6,3,'beam',.7) for s in(-1,1)]+[tube([(-1.2,0,1.8),(1.2,0,1.85)],[.04,.04],6,3,'beam',.7)]+[tube([(-1+i*.2,.02,1.8),(-1+i*.2+.12*math.sin(i),.12,1.0),(-1+i*.2,.05,.35)],[.012]*3,3,6,'straw',.5) for i in range(11)]+[tube([(-1.0,.04+.03*j,1.6-j*.28),(0,.13,1.45-j*.28),(1.0,.04,1.6-j*.28)],[.01]*3,3,7,'straw',.5) for j in range(5)]
@prop(aod=1.5)
def shiprib(): R.seed(3); o=[tube([(0,0,-.4),(s*1.5,0,.6),(s*2.1,0,2.2),(s*1.9,0,3.9)],[.2,.18,.14,.07],7,12,'bark',1.0) for s in(-1,1)]; return o
@prop(aod=.8)
def anchor(): return [tube([(0,0,.1),(0,0,2.2)],[.09,.07],8,4,'iron',.7),tube([(-.85,0,.75),(-.6,0,.2),(0,0,0),(.6,0,.2),(.85,0,.75)],[.03,.08,.1,.08,.03],7,16,'iron',.7),tube([(-.5,0,1.8),(.5,0,1.8)],[.05,.05],7,2,'beam',.5),tube([(.16*math.cos(a),0,2.35+.16*math.sin(a)) for a in [i*2*pi/12 for i in range(13)]],[.035]*13,5,mat='iron',ts=.4,raw=True,cap=False)]
@prop(aod=.5,ground=False)
def chainlink(): return [tube([(.32*math.cos(a)*(1),0,.6*math.sin(a)) for a in [i*2*pi/16 for i in range(17)]],[.1]*17,7,mat='iron',ts=.8,raw=True,cap=False)]
# ================= stairs and castle
@prop(aod=.6,ground=False)
def step(): R.seed(4); return [rough(box('ochre',(-.95,0,-.2),(1.9,.62,.42),ts=1.6,bv=.03),.012,3,1),rough(box('ochre',(.95,0,-.2),(1.9,.62,.42),ts=1.6,bv=.03),.012,3,2)]
@prop(aod=.8,ground=False)
def parapet(): R.seed(5); return [rough(box('ochre',(0,0,-.8),(.5,1.72,3.0),ts=2.0,bv=.03),.02,2,3),rough(box('ochre',(0,0,.78),(.66,.9,.32),ts=2.0,bv=.03),.02,2,4)]
@prop(aod=2.5)
def tower_ruin(): R.seed(6); o=lathe([(2.6,-2),(2.4,0),(2.2,6),(2.15,12),(2.3,12.6),(2.2,14.5)],22,'ochre',2.6,lambda a,t,r,z:(r*(1+.02*math.sin(a*5)),z-(1.9*max(0,math.sin(a*1.5+1)) if t>.95 else 0))); return [o,lathe([(2.45,12.3),(2.65,12.5),(2.45,12.8)],22,'ochre',2)]
def spire(r,h,z): return [lathe([(r*1.25,z-.25),(r*1.2,z),(r*.75,z+h*.35),(r*.36,z+h*.7),(.05,z+h)],14,'shingle',1.8),tube([(0,0,z+h-.2),(0,0,z+h+1.0)],[.06,.02],5,2,'iron',.6)]
@prop(aod=2.5)
def castle_tower():
    o=[lathe([(3.0,-1),(2.75,0),(2.5,1),(2.35,11),(2.45,12),(2.9,12.7),(2.9,14.4)],18,'wall',2.8)]+spire(2.9,8.5,14.4)
    for i in range(10): a=i*pi/5; o.append(box('wall',(2.75*math.cos(a),2.75*math.sin(a),12.35),(.3,.3,.8),(0,0,a),ts=1.4))
    for i,z in enumerate((4,8,13.4)):
        for k in range(3): a=-pi/2+(k-1)*1.1+(i*.4); r=2.44 if z<12 else 2.9; o+=[xf(q,(r*math.cos(a),r*math.sin(a),z),(0,0,a+pi/2)) for q in slit(.52,1.45)]
    return o
@prop(aod=2.2)
def castle_wall(): # 6 wide x 8 high, front -Y
    o=[box('wall',(0,0,4),(6,1.4,8),ts=2.8,bv=0),box('wall',(0,-.2,.5),(6,1.4,1.0),ts=2.8,bv=.05),box('wall',(0,-.15,7.6),(6,1.6,.4),ts=2.8,bv=.05)]+[box('wall',((i-1.5)*1.5,-.35,8.5),(.85,.6,1.3),ts=2.8,bv=.05) for i in range(4)]; return o
@prop(aod=2.4)
def gatehouse(): # opening 4 x 5
    o=[box('wall',(s*3.6,0,4.6),(3.2,3,9.4),ts=2.8,bv=.05) for s in (-1,1)]+[box('wall',(0,0,7.6),(4.2,3,3.4),ts=2.8,bv=.05)]; g=gothic(4.1,5.9); o.append(tube([(x,-1.5,z) for x,z in g],[.28]*len(g),7,mat='wall',ts=1.8,raw=True)); 
    for s in(-1,1): o+=[xf(q,(s*3.6,0,0)) for q in spire(2.0,5.5,9.4)]+[xf(q,(s*3.6,-1.5,z)) for z in (3.5,7) for q in slit(.6,1.7)]
    return o+[box('wall',((i-3.5)*.95,-1.5,9.6),(.6,.5,1.0),ts=2.4,bv=.04) for i in range(8)]+[box('wall',(0,-.2,5.65),(3.2,2.4,.8),ts=2.4,bv=0)]
@prop(aod=8,ground=False,rays=16,cut=5)
def castle_far(): # silhouette for skylines, front -Y, ~40 wide
    R.seed(9); o=[box('wall',(0,0,7),(26,9,18),ts=6,bv=0),box('wall',(0,2,16),(15,8,16),ts=6,bv=0)]
    for x,y,r,h,s in ((-13,-3,3.2,22,12),(13,-3,3.2,20,12),(-7,-1,2.6,30,13),(7,0,2.8,33,15),(0,3,3.6,44,20),(-3,-4,1.8,24,10),(4,-4,1.6,22,9)):
        o.append(xf(lathe([(r*1.08,-4),(r,0),(r*.94,h*.9),(r*1.2,h*.94),(r*1.2,h)],10,'wall',6),(x,y,0))); o+=[xf(q,(x,y,0)) for q in [lathe([(r*1.35,h-.4),(r*.6,h+s*.45),(.05,h+s)],10,'shingle',4)]]
        for k in range(5): z=ru(6,h*.9); a=-pi/2+ru(-.9,.9); o+=[xf(q,(x+r*1.02*math.cos(a),y+r*1.02*math.sin(a),z),(0,0,a+pi/2)) for q in slit(.6,1.7,frame=False)]
    for i in range(22): o+=[xf(q,(ru(-12,12),-4.52,ru(3,14))) for q in slit(.6,1.7,frame=False)]
    return o
@prop(aod=14,ground=False,rays=16,cut=0)
def hand(): # the Hand. Palm down over the House, fingers driven into the ground. ~110 wide, front -Y
    S=[caps((0,26,70),(0,60,40),17,15),caps((0,60,40),(0,95,-10),15,20),sph((0,8,66),24,(1.45,1.15,.5)),sph((-14,2,66),13,(1,1.2,.8)),sph((14,2,66),13,(1,1.2,.8))]
    for x0,x1,y1,x2,y2,k in ((-25,-39,-12,-43,-20,.9),(-9,-15,-27,-17,-38,1.05),(9,14,-28,17,-39,1.05),(24,37,-14,42,-22,.92)):
        a=V((x0,-4,68)); b_=V((x1,y1,60*k)); c=V((x2,y2,30)); d=V((x2*.96,y2+3,-6)); S+=[caps(a,b_,8.5,7.6),sph(tuple(b_),8.6),caps(b_,c,7.2,6.2),sph(tuple(c),7.0),caps(c,d,5.8,3.4)]
    S+=[caps((-26,22,62),(-46,14,46),9,8),sph((-46,14,46),8.6),caps((-46,14,46),(-50,2,20),7.6,6.2),caps((-50,2,20),(-47,-2,-6),6,3.6)]
    return [blob(S,1.7,6500,'handstone',11,3,noise_=1.1,nf=.09)]
# ================= the House
@prop(aod=.5)
def cradle(): 
    o=[lathe([(.0,.28),(.3,.3),(.42,.45),(.46,.68),(.42,.68),(.38,.48),(0,.36)],14,'planks',.8,lambda a,t,r,z:(r*.78*math.sin(a),-r*1.45*math.cos(a),z+.08*abs(math.cos(a))**4))]+[tube([(-.42,y,.12),(0,y,.03),(.42,y,.12)],[.04]*3,6,8,'beam',.6) for y in(-.42,.42)]+[tube([(s*.2,y,.08),(s*.24,y,.4)],[.03,.03],5,2,'beam',.5) for s in(-1,1) for y in(-.42,.42)]; return o+sleeperparts((0,.0,.5),.8)
def sleeperparts(loc=(0,0,0),s=1.0):
    b_=blob([caps((0,.12,.06),(0,-.42,.05),.16,.11),sph((0,-.1,.12),.13)],.024,460,'quilt',.7,2); h=blob([sph((0,.38,.1),.105),sph((0,.32,.15),.03)],.018,240,'skin',.4,2); T(h,1.15,1.05,1.02); hr=blob([sph((0,.43,.1),.108,(1.05,.9,1.0))],.024,160,'hair',.2,1); T(hr,.55,.36,.25); pl=prim('sph','cloth',(0,.4,.02),(.42,.3,.13),seg=10,ts=.4); return [xf(q,loc,(0,0,0),s) for q in (b_,h,hr,pl)]
@prop(aod=.5)
def sleeper(): return sleeperparts()
@prop(aod=.6)
def bed(): return [box('planks',(0,0,.35),(.95,1.9,.14),ts=1),box('cloth',(0,0,.5),(.88,1.8,.2),ts=.8,bv=.05),box('planks',(0,.97,.7),(1.0,.09,1.2),ts=1),box('planks',(0,-.97,.5),(1.0,.09,.75),ts=1)]+[lathe([(.05,1.3),(.07,1.36),(0,1.43)],8,'brass',.2) and prim('sph','brass',(s*.46,.97,1.35),(.12,.12,.12),seg=8,ts=.2) for s in(-1,1)]+sleeperparts((0,.25,.6),1.15)
@prop(aod=.4)
def belljar_base(): return [cyl('planks',(0,0,.12),(1.5,1.5,.24),ts=1,seg=20,bv=.03),lathe([(.7,.24),(.72,.27),(.68,.3)],20,'brass',.5)]+sleeperparts((0,0,.28),1.15)
@prop(aod=.3)
def belljar_glass(): return [lathe([(.66,.26),(.66,1.1),(.58,1.45),(.36,1.72),(.0,1.82)],18,'glow_blue',1),prim('sph','brass',(0,0,1.9),(.16,.16,.16),seg=8,ts=.3)]
@prop(aod=.5)
def toyhorse(): return [blob([caps((0,-.25,.5),(0,.25,.48),.13,.14),caps((0,-.28,.55),(0,-.42,.85),.09,.07),caps((0,-.42,.86),(0,-.62,.76),.075,.05)]+[caps((s*.08,y,.42),(s*.11,y*1.2,.14),.045,.035) for s in(-1,1) for y in(-.24,.24)],.026,700,'plaster',.7,1)]+[tube([(s*.14,-.6,.2),(s*.14,-.3,.08),(s*.14,.3,.08),(s*.14,.6,.2)],[.03]*4,5,10,'beam',.5) for s in(-1,1)]+[T(tube([(0,-.4,.95),(0,-.28,.8),(0,-.18,.6)],[.05,.05,.02],6,6,'hair',.2,.5),.9,.3,.2)]
@prop(aod=.4)
def blocks(): return [T(box('planks',(x,y,z+.14),(.28,.28,.28),(0,0,r),ts=.6,bv=.02),*c) for x,y,z,r,c in ((0,0,0,.2,(1.3,.4,.35)),(.34,.05,0,-.3,(.5,.7,1.4)),(.16,.03,.28,.5,(1.4,1.1,.4)),(-.4,.25,0,.9,(.5,1.1,.6)))]
@prop(aod=1)
def shelf(): 
    R.seed(20); o=[box('planks',(0,.2,1.2),(2.0,.05,2.4),ts=1)]+[box('planks',(0,0,z),(2.0,.42,.06),ts=1) for z in(.1,.7,1.3,1.9,2.4)]+[box('beam',(s*1.0,0,1.2),(.08,.44,2.45),ts=.7) for s in(-1,1)]
    for z in (.13,.73,1.33,1.93):
        x=-.9
        while x<.85: w=ru(.05,.12); h=ru(.28,.46); c=R.choice(((.7,.12,.12),(.15,.25,.7),(.15,.45,.25),(.5,.3,.12),(.4,.15,.5))); o.append(T(box('velvet',(x+w/2,.02,z+h/2),(w,.26,h),(0,ru(-.06,.06),0),ts=.4,bv=.004),*c)); x+=w+.012+(ru(.1,.3) if R.random()<.12 else 0)
    return o
@prop(aod=1)
def winch(): 
    o=[box('beam',(s*1.1,0,.9),(.25,.9,1.8),ts=.9) for s in(-1,1)]+[cyl('beam',(0,0,1.35),(.7,.7,2.1),(0,pi/2,0),ts=.9,seg=14),box('wall',(0,0,.1),(3,1.6,.3),ts=2,bv=.04)]+[tube([(-.8+i*.09,.38*math.cos(i*1.2),1.35+.38*math.sin(i*1.2)) for i in range(18)],[.05]*18,5,mat='iron',ts=.6,raw=True)]; return o
@prop(aod=.4,ground=False)
def winchwheel(): return [tube([(0,.75*math.cos(a),.75*math.sin(a)) for a in [i*2*pi/20 for i in range(21)]],[.055]*21,6,mat='beam',ts=.6,raw=True,cap=False)]+[tube([(0,0,0),(0,1.0*math.cos(a),1.0*math.sin(a))],[.05,.035],6,3,'beam',.6) for a in [i*pi/3 for i in range(6)]]+[cyl('iron',(0,0,0),(.26,.26,.2),(0,pi/2,0),ts=.4,seg=10)]
@prop(aod=5,ground=False,cut=0)
def bigsnuffer(): return [lathe([(8.0,0),(8.4,.3),(8.1,.9),(7.2,3),(5.6,7),(3.8,11),(2.0,14.5),(.9,16),(0,16.4)],32,'iron',4),lathe([(7.8,.2),(5.4,7),(1.8,14.3),(0,15.8)],26,'brass',4)]+[lathe([(r-.1,z-.35),(r+.25,z),(r-.2,z+.4)],32,'brass',2.5) for r,z in ((8.0,1.3),(6.3,5.4),(3.4,11.8))]+[tube([(1.0*math.cos(a),0,17.3+1.0*math.sin(a)) for a in [i*2*pi/18 for i in range(19)]],[.28]*19,7,mat='iron',ts=2,raw=True,cap=False)]
# ================= the Late House
@prop(aod=.8)
def sofa():
    o=[]; C=(.75,.1,.14); 
    o+=[T(rough(box('velvet',(0,0,.34),(2.5,.95,.3),ts=.8,bv=.07),.015,4,1),*C),T(rough(box('velvet',(0,.42,.8),(2.5,.28,.85),(-.14,0,0),ts=.8,bv=.1),.02,4,2),*C)]+[T(rough(box('velvet',(s*.61,-.05,.55),(1.18,.8,.2),(0,s*-.03,0),ts=.7,bv=.07),.02,4,3+s),.85,.13,.16) for s in(-1,1)]
    for s in(-1,1): o+=[T(rough(box('velvet',(s*1.3,0,.5),(.26,.98,.62),ts=.8,bv=.08),.012,4,5),*C),T(cyl('velvet',(s*1.32,-.02,.82),(.34,.34,1.02),(pi/2,0,0),ts=.6,seg=12,bv=.02),*C),tube([(s*1.32+.17*math.cos(a),-.54,.82+.17*math.sin(a)) for a in [i*2*pi/14 for i in range(15)]],[.018]*15,5,mat='brass',ts=.2,raw=True,cap=False)]
    return o+[prim('sph','beam',(sx*1.2,sy*.38,.09),(.16,.16,.18),seg=8,ts=.4) for sx in(-1,1) for sy in(-1,1)]+[box('quilt',(.75,.24,.86),(.62,.05,.7),(-.16,0,.02),ts=1.1,bv=.02),box('straw',(0,-.485,.22),(2.45,.03,.12),ts=.5,bv=0)]
@prop(aod=.7)
def armchair():
    C=(.2,.32,.2); o=[T(rough(box('velvet',(0,0,.36),(.95,.9,.34),ts=.8,bv=.07),.015,4,1),*C),T(rough(box('velvet',(0,.38,.95),(.95,.24,1.15),(-.16,0,0),ts=.8,bv=.1),.02,4,2),*C),T(rough(box('velvet',(0,-.05,.58),(.72,.75,.18),ts=.7,bv=.07),.02,4,3),.26,.4,.25)]+[T(rough(box('velvet',(s*.52,-.02,.62),(.22,.86,.5),ts=.8,bv=.09),.012,4,5),*C) for s in(-1,1)]; return o+[prim('sph','beam',(sx*.42,sy*.36,.09),(.14,.14,.18),seg=8,ts=.4) for sx in(-1,1) for sy in(-1,1)]
@prop(aod=.6)
def theglass(): # the box everyone watches
    o=[box('planks',(0,.1,.62),(1.35,.95,1.0),ts=.9,bv=.05),box('beam',(0,-.4,.62),(1.42,.09,1.08),ts=.7,bv=.03),box('glow_blue',(-.1,-.452,.68),(.92,.04,.72),ts=1,bv=0),box('brass',(.5,-.455,.68),(.2,.03,.72),ts=.4,bv=.01)]+[cyl('brass',(.5,-.49,.9-i*.17),(.1,.1,.06),(pi/2,0,0),ts=.2,seg=10) for i in range(3)]+[tube([(s*.1,.1,1.1),(s*.45,.15,1.85)],[.012,.006],5,3,'brass',.3) for s in(-1,1)]+[prim('sph','brass',(s*.45,.15,1.86),(.05,.05,.05),seg=6,ts=.1) for s in(-1,1)]+[box('beam',(sx*.5,.1+sy*.32,.06),(.1,.1,.14),ts=.4) for sx in(-1,1) for sy in(-1,1)]; return o
def lavab(z,h,r,gl): return [lathe([(r*.95,z),(r*1.05,z+.02),(r*.55,z+h*.2),(r*.72,z+h*.26)],14,'brass',.3),lathe([(r*.72,z+h*.26),(r*.92,z+h*.4),(r*.8,z+h*.62),(r*.5,z+h*.86)],14,gl,.3),lathe([(r*.52,z+h*.86),(r*.45,z+h*.97),(0,z+h)],14,'brass',.3)]
@prop(aod=.3)
def lava_o(): return lavab(0,.62,.15,'lava_amber')
@prop(aod=.3)
def lava_v(): return lavab(0,.62,.15,'lava_violet')
@prop(aod=.3)
def lava_p(): return lavab(0,.62,.15,'lava_pink')
def bott(gl,h=.42,r=.095): return [lathe([(0,.0),(r,.01),(r*1.05,h*.3),(r*.9,h*.5),(r*.35,h*.68),(r*.32,h*.9),(r*.42,h*.92)],12,gl,.3),lathe([(r*.36,h*.9),(r*.3,h*1.03),(0,h*1.05)],8,'beam',.2)]
@prop(aod=.2)
def bottle_g(): return bott('glow_green')
@prop(aod=.2)
def bottle_r(): return bott('glow_red',.5,.08)
@prop(aod=.2)
def bottle_b(): return bott('glow_blue',.34,.11)
@prop(aod=.2)
def mug(): return [lathe([(.0,.01),(.065,.0),(.07,.15),(.06,.15),(.055,.03)],12,'porcelain',.2),tube([(.068,0,.12),(.12,0,.1),(.115,0,.05),(.066,0,.03)],[.011]*4,5,8,'porcelain',.2),T(lathe([(.058,.12),(0,.12)],10,'velvet',.2),.2,.1,.05)]
@prop(aod=1)
def fireplace():
    o=[box('wall',(s*1.15,0,1.1),(.6,.8,2.2),ts=2,bv=.04) for s in(-1,1)]+[box('wall',(0,0,2.0),(2.9,.8,.5),ts=2,bv=.04),box('beam',(0,-.12,2.35),(3.2,1.0,.16),ts=.9),box('wall',(0,.1,3.6),(2.3,.6,2.4),ts=2,bv=.04),T(box('brick',(0,.38,.9),(1.8,.05,1.8),ts=1.4,bv=0),.4,.3,.35),box('flag',(0,-.35,.05),(3.0,1.5,.12),ts=1.6)]; return o+[tube([(x,-.05,.2),(x+.5*math.cos(a),.1,.3)],[.08,.07],7,3,'bark',.6) for x,a in((-.4,.1),(.1,2.8),(-.2,.6))]+[prim('ico','glow_red',(.12*i-.3,.02,.17),(.2,.2,.12),sub=1) for i in range(6)]
@prop(aod=.5)
def swords(): 
    o=[]
    for i,(x,r) in enumerate(((-.2,.1),(.0,-.06),(.2,-.14),(.36,.12))): q=[box('iron',(0,0,.85),(.085,.02,1.5),ts=.5,bv=.006),box('brass',(0,0,1.62),(.42,.05,.06),ts=.3,bv=.012),tube([(0,0,1.64),(0,0,1.92)],[.024,.022],7,3,'velvet',.2),prim('sph','brass',(0,0,1.96),(.08,.08,.08),seg=8,ts=.2)]; o+=[xf(k,(x,0,0),(-.14,r,0)) for k in q]
    return o+[box('beam',(.05,.02,.1),(1.0,.35,.2),ts=.6,bv=.03)]
@prop(aod=1)
def latedoor(): # stands on its own wherever it is needed
    o=door(0,0,.12,1.15,2.15,tc=(.95,.28,.2)); return o+[box('win_amber',(0,-.06,1.78),(.5,.05,.42),bv=0),box('beam',(0,-.09,1.78),(.05,.04,.42),bv=0),box('beam',(0,-.09,1.78),(.5,.04,.05),bv=0),box('flag',(0,-.35,.05),(1.9,1.2,.18),ts=1.4,bv=.03),box('win_amber',(0,-.055,.14),(1.1,.03,.05),bv=0)]+[xf(q,(0,.02,0)) for q in gable(1.7,.5,2.45,.8,.22,.2,seg=3)]+[xf(q,(.85,-.3,2.55)) for q in [tube([(0,.3,.05),(0,0,.1),(0,0,-.05)],[.018]*3,5,6,'iron',.3)]]
@prop(aod=.5)
def rug(): 
    q=box('carpet',(0,0,.015),(2.6,3.8,.03),bv=0); me=q.data; l=me.uv_layers['UV']
    for p in me.polygons:
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; l.data[li].uv=(c.x/2.6+.5,c.y/2.6)
    return [q]
# ================= pickups
@prop(aod=.2,ground=False)
def oilflask(): return [lathe([(0,-.13),(.09,-.125),(.105,-.05),(.09,.03),(.035,.08),(.032,.14),(.042,.15)],12,'copper',.25),lathe([(.034,.14),(.028,.18),(0,.185)],8,'beam',.15),tube([(.1,0,.0),(.15,0,.06),(.1,0,.1),(.036,0,.11)],[.01]*4,5,8,'brass',.2)]
@prop(aod=.2,ground=False)
def tallow(): return [blob([sph((0,0,0),.075),sph((.05,.02,-.02),.05),sph((-.04,-.03,-.02),.055)],.016,160,'wax',.3,1),tube([(0,0,.06),(.01,0,.11)],[.007,.005],4,2,'velvet',.1)]
@prop(aod=.3,ground=False)
def keepsake(): return [box('paper',(0,0,0),(.3,.22,.16),(0,0,.0),ts=.5,bv=.02),tube([(-.155,0,0),(0,0,.09),(.155,0,0),(0,0,-.09),(-.155,0,0)],[.009]*5,4,20,'cloth',.1),T(box('cloth',(0,0,.0),(.02,.235,.175),ts=.1,bv=0),.9,.15,.12),T(prim('sph','cloth',(0,0,.1),(.09,.05,.05),seg=8,ts=.1),.9,.15,.12),box('paper',(.14,-.1,.1),(.1,.01,.06),(0,.4,.3),ts=.4,bv=0)]
@prop(aod=.3,ground=False)
def coal(): return [prim('ico','glow_amber',(0,0,0),(.34,.3,.32),sub=1),*[xf(boulder(.09,(1,1,.8),i,'rock',.5,1),(.14*math.cos(i*1.6),.14*math.sin(i*1.6),.1*math.sin(i*2.3))) for i in range(5)]]
if __name__=='__main__':
    import time,traceback
    for n in (sys.argv[1:] or P):
        f,o=P[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
