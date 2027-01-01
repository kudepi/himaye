# Snow, part five: a very long room, a very long stair, and the morning after.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props9 import *
P10={}
def p10(**o):
    def d(f): P10[f.__name__]=(f,o); return f
    return d
GS=(.72,.78,1.05); GD=(.5,.56,.86); GOLD=(1.1,.95,.68)
def pz(t,a,rise): # a pointed arch: height at t from the middle, half width a
    t=min(abs(t),a); c=.5*a; R_=1.5*a; return rise*math.sqrt(max(0,R_*R_-(t+c)**2))/math.sqrt(R_*R_-c*c)
def grid(f,n,m,mat,ts,c,down=False,uvf=None):
    vs=[];uv=[];fs=[]
    for j in range(m+1):
        for i in range(n+1): p=f(i/n,j/m); vs.append(p); uv.append(uvf(i/n,j/m,p) if uvf else (p[0]/ts,p[1]/ts))
    for j in range(m):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
    o=mk('g',vs,fs,mat,uv); return T(o,*c)
def facing(o,d): # make it look this way
    o.data.update(); k=sum(p.normal.dot(V(d))*p.area for p in o.data.polygons)
    if k<0: flip(o)
    return o
L_=5.2; HW=3.3; S_=4.2; RISE=4.6
# ---------------------------------------------------------------- the Long Gallery
@p10(aod=1.6,ground=False,floor=.26,rays=30,cut=0)
def ds_bay(): # one of a great many. 5.2 along Y, 6.6 clear, the point is at 8.8. The piers are at the near end
    o=[]; zx=lambda x:pz(x,HW,RISE); zy=lambda y:pz(y,L_/2,RISE)
    v=grid(lambda u,w:(-HW+2*HW*u,-L_/2+L_*w,S_+max(zx(-HW+2*HW*u),zy(-L_/2+L_*w))),22,18,'wall',2.5,(.42,.5,.95),uvf=lambda u,w,p:((p[1] if zx(p[0])>zy(p[1]) else p[0])/2.5,(p[2]+(abs(p[0]) if zx(p[0])>zy(p[1]) else abs(p[1]))*.4)/2.5)); o.append(facing(v,(0,0,-1)))
    nw,nd,ns,nr=1.3,1.0,2.5,2.3; az=lambda y:ns+pz(y,nw,nr)
    for s in(-1,1):
        X=s*HW; IN=(-s,0,0)
        for y0,y1 in((-L_/2,-nw),(nw,L_/2)): o.append(facing(grid(lambda u,w:(X,y0+(y1-y0)*u,S_*w),2,5,'wall',2.5,GD,uvf=lambda u,w,p:(p[1]/2.5,p[2]/2.5)),IN))
        o.append(facing(grid(lambda u,w:(X,-nw+2*nw*u,az(-nw+2*nw*u)+(max(S_,S_+zy(-nw+2*nw*u))-az(-nw+2*nw*u))*w),14,3,'wall',2.5,GD,uvf=lambda u,w,p:(p[1]/2.5,p[2]/2.5)),IN))
        for y0,y1 in((-L_/2,-nw),(nw,L_/2)): o.append(facing(grid(lambda u,w:(X,y0+(y1-y0)*u,S_+zy(y0+(y1-y0)*u)*w),4,2,'wall',2.5,GD,uvf=lambda u,w,p:(p[1]/2.5,p[2]/2.5)),IN))
        # the niche: back, sides, step
        o.append(facing(grid(lambda u,w:(X+s*nd,-nw+2*nw*u,.3+(az(-nw+2*nw*u)-.3)*w),12,6,'wall',2.0,(.3,.36,.7),uvf=lambda u,w,p:(p[1]/2.0,p[2]/2.0)),IN)); P=[(-nw,.3)]+[(-nw+2*nw*i/14,az(-nw+2*nw*i/14)) for i in range(15)]+[(nw,.3)]
        q=grid(lambda u,w:(X+s*nd*w,P[int(round(u*16))][0],P[int(round(u*16))][1]),16,2,'handstone',1.4,GD,uvf=lambda u,w,p:(p[0]/1.4,p[2]/1.4)); o.append(q); cy=0
        for p in q.data.polygons: pass
        bm=bmesh.new(); bm.from_mesh(q.data)
        for f in bm.faces:
            c=f.calc_center_median(); 
            if f.normal.y*(-c.y)+f.normal.z*(2.4-c.z)<0: f.normal_flip()
        bm.to_mesh(q.data); bm.free(); q.data.update()
        o.append(T(box('handstone',(X+s*.4,0,.15),(1.3,2*nw+.16,.3),ts=1.2,bv=.04),*GS)); A=[(X-s*.03,y,z) for y,z in P]; o.append(T(tube(A,[.12]*len(A),7,mat='handstone',ts=.9,raw=True),*GS)); A=[(X-s*.02,y*1.17,z+(.2 if abs(y)<nw*.99 else (.12 if z>1 else 0))) for y,z in P]; o.append(T(tube(A,[.075]*len(A),6,mat='handstone',ts=.9,raw=True),*GD))
        o.append(T(box('handstone',(X-s*.06,-1.95,.2),(.3,1.3,.4),ts=1.2,bv=.03),*GD)); o.append(T(box('handstone',(X-s*.06,1.95,.2),(.3,1.3,.4),ts=1.2,bv=.03),*GD))
        # a pier: one large shaft and the small ones that keep it company
        cx,cy=s*(HW-.28),-L_/2; o.append(T(xf(lathe([(.52,0),(.54,.22),(.46,.3),(.48,.38),(.4,.46),(.34,.5),(.335,3.5),(.35,3.56),(.33,3.62),(.4,3.8),(.5,4.02),(.52,4.2)],16,'handstone',1.2),(cx,cy,0)),*GS))
        for a in(0,.9,-.9,1.75,-1.75): dx,dy=-s*math.cos(a)*.4,math.sin(a)*.4; o.append(T(xf(lathe([(.17,0),(.18,.2),(.13,.3),(.115,.46),(.11,3.6),(.13,3.68),(.12,3.74),(.19,4.0),(.2,4.18)],9,'handstone',.9),(cx+dx,cy+dy,0)),*GD))
    # ribs: across, and corner to corner; and what holds the middle together
    N=22; A=[(-HW+2*HW*i/N,-L_/2,S_+zx(-HW+2*HW*i/N)-.06) for i in range(N+1)]; o.append(T(tube(A,[.21]*(N+1),8,mat='handstone',ts=1,raw=True,cap=False),*GS)); o.append(T(tube([(x,y+.26,z+.05) for x,y,z in A],[.1]*(N+1),6,mat='handstone',ts=1,raw=True,cap=False),*GD)); o.append(T(tube([(x,y-.26,z+.05) for x,y,z in A],[.1]*(N+1),6,mat='handstone',ts=1,raw=True,cap=False),*GD))
    for s in(-1,1): A=[(-HW+2*HW*i/N,s*(-L_/2+L_*i/N),S_+zx(-HW+2*HW*i/N)-.03) for i in range(N+1)]; o.append(T(tube(A,[.13]*(N+1),7,mat='handstone',ts=1,raw=True,cap=False),*GS))
    o.append(T(xf(lathe([(0,-.3),(.22,-.28),(.34,-.16),(.36,-.02),(.3,.1)],16,'handstone',.8),(0,0,S_+RISE-.03)),*GS)); c=V((0,0,S_+RISE-.36))
    for k in range(6): a=k*pi/3; e=V((math.cos(a),math.sin(a),0)); o.append(T(tube([tuple(c),tuple(c+e*.42)],[.045,.018],5,2,'ice',.3),1,1,1)); o+=[T(tube([tuple(c+e*.24),tuple(c+e*.24+V((math.cos(a+q),math.sin(a+q),0))*.14)],[.022,.008],4,2,'ice',.3),1,1,1) for q in(-.9,.9)]
    f=grid(lambda u,w:(-HW-.1+(2*HW+.2)*u,-L_/2+L_*w,0),6,5,'flag',2.0,(.7,.76,1.05)); o.append(facing(f,(0,0,1))); o+=icicles(-1.7,1.7,-L_/2,S_+RISE-1.0,7,.9,3,lo=.1); return o
@p10(aod=.3,ground=False,floor=.6,cut=0)
def ds_runner(): # 5.2 of it. Somebody unrolls it in front of him and somebody rolls it up behind
    w=1.28; q=grid(lambda u,t:(-w+2*w*u,-L_/2+L_*t,.024+.006*math.sin(t*9+u*4)),8,12,'carpet',1,(1.25,1.0,1.0),uvf=lambda u,t,p:(u,t*2)); facing(q,(0,0,1)); e=[T(box('cloth',(s*(w+.01),0,.012),(.03,L_,.026),ts=.4,bv=0),.9,.62,.2) for s in(-1,1)]; return [q]+e
@p10(aod=.6,floor=.3,cut=0)
def ds_vtorch(): # an iron cup, on an iron stalk, with something violet in it. 1.86 high
    o=[T(lathe([(0,1.36),(.08,1.36),(.13,1.4),(.24,1.52),(.33,1.66),(.36,1.76),(.345,1.78),(.3,1.68),(.2,1.55),(0,1.5)],22,'iron',.3),*IR)]+[T(tube([(q*math.cos(a),q*math.sin(a),z) for a in [k*2*pi/26 for k in range(27)]],[r_]*27,6,mat='iron',ts=.2,raw=True),*IR) for q,z,r_ in((.36,1.76,.026),(.3,1.6,.018),(.42,1.68,.014))]
    for k in range(8): a=k*pi/4; d=V((math.cos(a),math.sin(a),0)); o.append(T(tube([d*.12+V((0,0,1.38)),d*.3+V((0,0,1.5)),d*.41+V((0,0,1.68)),d*.44+V((0,0,1.86))],[.016,.018,.016,.004],5,7,'iron',.2),*IR))
    o+=[T(lathe([(.045,.2),(.06,.5),(.04,.9),(.055,1.0),(.04,1.06),(.05,1.3),(.09,1.38)],12,'iron',.3),*IR)]+[T(lathe([(.075,z-.02),(.09,z),(.075,z+.02)],12,'iron',.2),*IR) for z in(.52,1.02,1.2)]
    for k in range(3): a=k*2*pi/3+.5; d=V((math.cos(a),math.sin(a),0)); o.append(T(tube([d*.03+V((0,0,.42)),d*.2+V((0,0,.3)),d*.34+V((0,0,.06)),d*.42+V((0,0,.04)),d*.44+V((0,0,.1))],[.034,.032,.028,.022,.008],7,14,'iron',.2),*IR))
    for i in range(7): a=i*.9; o.append(T(rough(prim('ico','coal' if 0 else 'rock',(.16*math.cos(a)*(i%3)*.6,.16*math.sin(a)*(i%3)*.6,1.6+.02*(i%2)),(.12,.11,.09),(a,a,0),ts=.1,sub=1),.01,9,i),.3,.2,.5))
    return o
def door_arch(w,ns,nr,n=14): return [(-w,0)]+[(-w+2*w*i/n,ns+pz(-w+2*w*i/n,w,nr)) for i in range(n+1)]+[(w,0)]
@p10(aod=1.4,ground=False,floor=.26,rays=28,cut=0)
def ds_gend(): # and both ends of it are the same. Front is -Y. The doorway is 3.2 clear and 4.9 to the point
    o=[]; w,ns,nr=1.6,2.9,2.0; top=lambda x:S_+pz(x,HW,RISE); az=lambda x:ns+pz(x,w,nr); U=lambda u,t,p:(p[0]/2.5,p[2]/2.5)
    for a,b in((-HW-.1,-w),(w,HW+.1)): o.append(facing(grid(lambda u,t:(a+(b-a)*u,0,(top(a+(b-a)*u)+.1)*t),5,8,'wall',2.5,GD,uvf=U),(0,-1,0)))
    o.append(facing(grid(lambda u,t:(-w+2*w*u,0,az(-w+2*w*u)+(top(-w+2*w*u)+.1-az(-w+2*w*u))*t),16,5,'wall',2.5,GD,uvf=U),(0,-1,0))); P=door_arch(w,ns,nr,16)
    q=grid(lambda u,t:(P[int(round(u*18))][0],.7*t,P[int(round(u*18))][1]),18,1,'handstone',1.4,GD,uvf=lambda u,t,p:(p[1]/1.4,p[2]/1.4)); bm=bmesh.new(); bm.from_mesh(q.data)
    for f in bm.faces:
        c=f.calc_center_median()
        if f.normal.x*(-c.x)+f.normal.z*(2.2-c.z)<0: f.normal_flip()
    bm.to_mesh(q.data); bm.free(); o.append(q)
    for r_,k,y in((.17,1.0,-.04),(.13,1.13,-.1),(.1,1.24,-.05)): A=[(x*k,y,z+(k-1)*1.9 if z>.1 else 0) for x,z in P]; o.append(T(tube(A,[r_]*len(A),8,mat='handstone',ts=.9,raw=True),*(GS if k!=1.13 else GD)))
    # a round window, with his badge for tracery
    c=V((0,-.02,6.5)); R_=1.02; o.append(xf(prim('cyl','glow_violet',(0,0,0),(2*R_,2*R_,.04),(pi/2,0,0),.4,seg=30),tuple(c))); o+=[T(tube([tuple(c+V((q*math.cos(a),-.05,q*math.sin(a)))) for a in [i*2*pi/32 for i in range(33)]],[r_]*33,8,mat='handstone',ts=.8,raw=True),*GS) for q,r_ in((R_+.05,.14),(.36,.05))]
    for k in range(6):
        a=k*pi/3+pi/6; e=V((math.cos(a),0,math.sin(a))); o.append(T(tube([tuple(c+V((0,-.05,0))),tuple(c+e*R_+V((0,-.05,0)))],[.06,.05],6,3,'handstone',.5),*GS))
        for t in(.45,.72): o+=[T(tube([tuple(c+e*R_*t+V((0,-.05,0))),tuple(c+e*R_*t+V((math.cos(a+s*.95)*.3,-.05,math.sin(a+s*.95)*.3)))],[.04,.03],5,2,'handstone',.5),*GS) for s in(-1,1)]
    for s in(-1,1): o.append(T(xf(lathe([(.2,0),(.21,.2),(.15,.3),(.13,.46),(.125,2.6),(.15,2.7),(.22,2.95),(.23,3.05)],12,'handstone',.9),(s*2.15,-.18,0)),*GS))
    return o
@p10(aod=.5,ground=False,floor=.34,cut=0)
def ds_gleaf(): # half a door. Hinge at x=0, 1.6 wide, taller at the free side. Front is -Y
    w=1.6; f=lambda x:2.9+pz(x-w,w,2.0); o=[]; n=6
    for i in range(n):
        x0=w*i/n+.004; x1=w*(i+1)/n-.004; vs=[(x,y,z) for y in(-.05,.05) for x,z in((x0,.02),(x1,.02),(x1,f(x1)),(x0,f(x0)))]; q=mk('p',vs,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'beam'); fixn(q); boxuv(q,1.1); sharp(q,30); k=.8+.2*((i*7)%5)/4; o.append(T(q,.62*k,.5*k,.72*k))
    for z,l in((.5,1.5),(1.9,1.5),(3.05,1.42)):
        o.append(T(box('iron',(l/2,-.062,z),(l,.03,.12),ts=.4,bv=.008),*IR)); o+=[T(prim('sph','iron',(.12+.26*i,-.085,z),(.07,.05,.07),ts=.1,seg=7),1.2,1.25,1.5) for i in range(6)]
        for s in(-1,1): o.append(T(tube([(l-.05,-.065,z),(l+.02,-.065,z+s*.1),(l-.08,-.065,z+s*.2),(l-.17,-.065,z+s*.16)],[.03,.026,.02,.008],5,10,'iron',.2,.5),*IR))
    o+=[T(tube([(w-.2+.11*math.sin(a),-.1,1.35-.11*math.cos(a)) for a in [i*2*pi/18 for i in range(19)]],[.018]*19,6,mat='brass',ts=.1,raw=True),*GOLD),T(prim('sph','brass',(w-.2,-.09,1.47),(.09,.07,.09),ts=.1,seg=10),*GOLD),T(box('iron',(w-.2,-.065,1.42),(.16,.02,.3),ts=.2,bv=.006),*IR)]; return o
@p10(aod=.4,floor=.34,cut=0)
def ds_plinth(): # it says what it is. Front is -Y
    o=[T(rough(box('handstone',(0,0,.06),(1.24,1.02,.14),ts=.9,bv=.03),.01,3,1),*GD),T(rough(box('handstone',(0,0,.28),(1.06,.84,.34),ts=.9,bv=.02),.01,3,2),*GS),T(rough(box('handstone',(0,0,.48),(1.2,.98,.1),ts=.9,bv=.03),.01,3,3),*GS)]; p=[T(box('brass',(0,0,0),(.62,.018,.2),ts=.2,bv=.006),*GOLD)]+[T(box('velvet',(0,-.012,.045-.045*i),(.46-.12*(i%2),.004,.014),ts=.1,bv=0),.1,.07,.12) for i in range(3)]+[T(prim('sph','iron',(sx*.28,-.012,sz*.075),(.022,.014,.022),ts=.1,seg=6),*IR) for sx in(-1,1) for sz in(-1,1)]; return o+[xf(q,(0,-.5,.3),(-.3,0,0)) for q in p]
@p10(aod=.3,ground=False,floor=.8,cut=0)
def ds_icecase(): # as clear as it comes
    b=box('ice',(0,0,.86),(1.04,.86,1.72),ts=.7,bv=.07); tess(b,.42); rough(b,.02,2.3,4); sharp(b,30); return [b]
# ---------------------------------------------------------------- what is in them
def strip(o,pts,w,mat,ts,c,wd=(1,0,0),n=20,u=1):
    P=catmull(pts,n); W=V(wd); vs=[];uv=[];fs=[]
    for i,p in enumerate(P): vs+=[p-W*w,p+W*w]; uv+=[(0,i*.12/ts),(u,i*.12/ts)]
    for i in range(n-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    q=mk('st',vs,fs,mat,uv); mod(q,'SOLIDIFY',thickness=.012,offset=0); o.append(T(q,*c))
@p10(aod=.3,floor=.4,cut=0)
def ds_ex1(): # SATURDAY
    o=[]
    for s in(-1,1): o+=[T(tube([(s*.3,-.36,.03),(s*.3,.34,.92)],[.02,.02],6,2,'beam',.3),1.1,.85,.6),T(tube([(s*.265,.34,.03),(s*.265,-.3,.46)],[.018,.018],6,2,'beam',.3),1.1,.85,.6)]
    o+=[T(tube([(-.32,y,z),(.32,y,z)],[.018]*2,6,2,'beam',.3),1.1,.85,.6) for y,z in((-.36,.03),(.34,.92),(.34,.03),(-.3,.46))]
    for i in range(7): x=-.225+.075*i; strip(o,[(x,.34,.92),(x,.2,.6),(x,.0,.34),(x,-.16,.32),(x,-.3,.45)],.038,'cloth',.3,(1.5,1.4,1.2) if i%2 else (1.4,.25,.2),n=14)
    o+=[T(lathe([(.25,.0),(.25,.012),(.13,.03),(.12,.12),(.08,.15),(0,.155)],22,'straw',.2),1.3,1.1,.7),T(lathe([(.131,.035),(.13,.065)],22,'cloth',.1),.3,.5,1.3)]; [xf(q,(.12,.02,.42),(.5,.12,0)) for q in o[-2:]]
    bk=[T(box('paper',(s*.075,0,.012),(.15,.2,.02),(0,s*-.24,0),ts=.2,bv=0),1.4,1.35,1.2) for s in(-1,1)]+[T(box('cloth',(s*.078,0,.026),(.16,.21,.006),(0,s*-.24,0),ts=.2,bv=0),.3,.75,.5) for s in(-1,1)]; o+=[xf(q,(-.28,-.3,.02),(0,0,.4)) for q in bk]; return o
def ex2_(): # A WAVE, FROM A TRAIN
    a_=[T(box('planks',(sx*.4,.1,.72),(.16,.08,1.4),ts=.6,bv=.01),1.3,.3,.25) for sx in(-1,1)]+[T(box('planks',(0,.1,z),(.66,.08,h),ts=.6,bv=.01),1.3,.3,.25) for z,h in((.26,.48),(1.32,.2))]+[T(box('brass',(sx*.32,.06,.86),(.03,.05,.74),ts=.2,bv=.004),*GOLD) for sx in(-1,1)]+[T(box('brass',(0,.06,z),(.66,.05,.03),ts=.2,bv=.004),*GOLD) for z in(.5,1.22)]
    o=[]; o.append(T(tube([(.05,.1,.5),(.02,-.02,.62),(-.03,-.2,.86),(-.06,-.26,1.08)],[.085,.075,.06,.052],12,16,'velvet',.2,mod=lambda a,t:1+.05*math.sin(a*3+t*20)),.35,.5,1.0)); o.append(T(tube([(-.055,-.255,1.05),(-.062,-.262,1.1)],[.062,.062],12,2,'velvet',.1),1.3,1.25,1.2)); h=V((-.07,-.268,1.17)); S=[sph(tuple(h),.052,(1.05,.5,1.1))]+[caps(tuple(h+V((x,0,.03))),tuple(h+V((x*1.9,-.004,.125-abs(x)*.5))),.016,.012) for x in(-.036,-.012,.013,.036)]+[caps(tuple(h+V((.045,0,-.01))),tuple(h+V((.095,-.01,.045))),.016,.013)]; o.append(T(blob(S,.0085,700,'skin',.12,2),1.05,.8,.72))
    k=blanket(lambda x,y:(x,.03*math.sin(x*16+y*9),y-.1*x*x*3),0,.32,0,.22,14,10,'cloth',.3,(1.5,1.5,1.5),.004); o.append(xf(k,(-.05,-.27,1.2),(0,-.35,.2))); return a_,o
def ex3_(): # A PANCAKE. NOT LANDED YET
    p=[T(lathe([(0,.0),(.2,.0),(.24,.05),(.25,.052),(.235,.046),(.2,.012),(0,.012)],26,'iron',.3),*IR),T(tube([(.24,0,.04),(.4,0,.07),(.6,0,.08)],[.018,.02,.024],8,8,'iron',.2),*IR),T(tube([(.5,0,.075),(.66,0,.084)],[.03,.028],8,3,'beam',.2),*OAK)]; [xf(q,(-.18,0,.42),(0,-.12,.5)) for q in p]; o=p+[T(tube([(-.18,0,0),(-.18,0,.4)],[.02,.012],6,3,'iron',.2),*IR)]
    a_=o; o=[]; q=lathe([(0,.02),(.12,.022),(.19,.016),(.2,.0),(.19,-.014),(.1,-.018),(0,-.016)],26,'wax',.2,lambda a,t,r_,z:(r_*(1+.05*math.sin(a*3)+.03*math.sin(a*7)),z+.11*math.cos(a*1)*r_/.2*r_/.2+.05*math.sin(a*2)*(r_/.2)**2)); o.append(T(xf(q,(-.1,.0,1.12),(.5,.7,0)),1.2,.72,.32))
    for i in range(6): a=i*1.05; o.append(T(prim('sph','wax',(-.1+.1*math.cos(a),.1*math.sin(a),.62+.07*i),(.03,.03,.045),ts=.1,seg=7),1.3,.9,.45))
    for i in range(9): a=i*.7; r_=.12+.02*(i%3); o.append(T(prim('sph','wax',(-.1+r_*math.cos(a),r_*math.sin(a)*.8,1.12+.05*math.cos(a)),(.05,.045,.014),ts=.1,seg=7),.85,.42,.16))
    return a_,o
def ex4_(): # A PUDDLE, THE MOMENT AFTER
    c=lathe([(.0,.02),(.26,.03),(.3,.12),(.36,.34),(.43,.5),(.45,.54)],36,'ice',.3,lambda a,t,r_,z:(r_*(1+.06*math.sin(a*9)*t),z*(1+.42*abs(math.sin(a*4.5+.4))*t))); mod(c,'SOLIDIFY',thickness=.016,offset=0); o=[T(c,.8,.95,1.15)]
    r=random.Random(3)
    for i in range(26): a=r.uniform(0,6.28); q=r.uniform(.3,.46); z=r.uniform(.55,1.25); s=r.uniform(.02,.055); o.append(T(prim('sph','ice',(q*math.cos(a)*(.7+z*.3),q*math.sin(a)*.8,z),(s,s,s*1.5),ts=.1,seg=8),.85,1,1.2))
    b=[T(blob([caps((0,.05,.07),(0,-.13,.055),.07,.075),caps((0,.07,.08),(0,.075,.42),.068,.082)],.018,700,'velvet',.3,2),1.25,.14,.1),T(tube([(.085*math.cos(a),.075+.085*math.sin(a),.44) for a in [i*2*pi/20 for i in range(21)]],[.014]*21,6,mat='velvet',ts=.1,raw=True),1.4,1.3,1.1),T(box('velvet',(0,-.03,.012),(.15,.34,.03),ts=.2,bv=.01),.3,.12,.1)]; a_=[xf(q,(.02,.02,.2),(.16,-.1,.3)) for q in b]; o.append(T(lathe([(0,.015),(.46,.012),(.5,0)],30,'ice',.4,lambda a,t,r_,z:(r_*(1+.05*math.sin(a*5)),z)),.75,.9,1.15)); return a_,o
def ex5_(): # SEVEN, AND ABOUT TO BLOW
    o=[T(lathe([(0,.0),(.12,.0),(.05,.04),(.045,.3),(.1,.34),(.36,.36),(.37,.375),(0,.38)],24,'porcelain',.2),1.1,1.12,1.2),T(lathe([(0,.38),(.29,.38),(.295,.4),(.29,.56),(.27,.585),(0,.59)],30,'wax',.3,lambda a,t,r_,z:(r_,z+(.012*math.sin(a*11) if r_>.26 and z>.5 else 0))),1.5,1.35,1.35),T(lathe([(.297,.44),(.302,.46),(.297,.48)],30,'cloth',.1),1.4,.2,.3)]
    for i in range(16): a=i*2*pi/16; o.append(T(prim('sph','wax',(.27*math.cos(a),.27*math.sin(a),.6),(.055,.055,.05),ts=.1,seg=8),1.5,.55,.6))
    fl=[]
    for i in range(7):
        a=i*2*pi/7; x,y=.15*math.cos(a),.15*math.sin(a); o+=[T(tube([(x,y,.58),(x,y,.72)],[.011,.011],7,3,'wax',.05),*((1.4,.3,.3) if i%2 else (.4,.7,1.5)))]; fl.append(tube([(x,y,.722),(x+.012,y,.745),(x+.045,y,.775),(x+.085,y,.783)],[.004,.016,.012,.001],7,8,'glow_amber',.1))
    o+=[T(tube([(.1,.0,.6),(.0,-.05,.602),(-.08,.03,.6)],[.008]*3,5,12,'cloth',.1),.3,.6,1.3)]; return o,fl
def ex6_(): # MIND THAT C
    c=[T(lathe([(0,.0),(.055,.0),(.06,.012),(.09,.05),(.115,.12),(.12,.13),(.108,.12),(.082,.05),(.05,.018),(0,.016)],24,'porcelain',.1),1.1,1.12,1.2),T(lathe([(.119,.1),(.1215,.106),(.12,.112)],24,'cloth',.1),.3,.5,1.4),T(tube([(.112,0,.105),(.17,0,.1),(.165,0,.05),(.095,0,.045)],[.009]*4,6,14,'porcelain',.1),1.1,1.12,1.2)]; o=[xf(q,(-.12,0,.86),(.2,1.75,.3)) for q in c]
    o.append(T(tube([(.02,.0,.86),(.12,-.02,.8),(.2,-.02,.64),(.24,.0,.44),(.25,.01,.3)],[.075,.05,.032,.026,.012],10,20,'wax',.2,.6,mod=lambda a,t:1+.16*math.sin(a*3+t*15)),.95,.45,.14)); r=random.Random(4)
    for i in range(12): o.append(T(prim('sph','wax',(.05+.36*r.random(),r.uniform(-.14,.14),r.uniform(.2,.9)),(.026,.026,.036),ts=.1,seg=7),.95,.45,.14))
    s=T(lathe([(0,.0),(.07,.0),(.13,.018),(.14,.026),(.12,.02),(.06,.008),(0,.008)],24,'porcelain',.1),1.1,1.12,1.2); o.append(xf(s,(-.2,.1,.4),(.9,.4,0))); o.append(T(tube([(-.05,.2,.6),(.03,.22,.7),(.08,.23,.8)],[.006,.005,.016],6,6,'brass',.1,.5),*GOLD))
    a_=[T(box('beam',(.0,.3,.55),(.9,.16,.05),ts=.5,bv=.01),*OAK)]+[T(box('beam',(s_*.4,.3,.27),(.06,.12,.54),ts=.5,bv=.01),*OAK) for s_ in(-1,1)]; return a_,o
@p10(aod=.3,floor=.4,cut=0)
def ds_ex7(): # SOMEBODY'S HAT, ON ITS WAY
    h=[T(lathe([(.24,.02),(.23,.0),(.15,.0),(.145,.03),(.15,.1),(.13,.19),(.07,.235),(0,.245)],26,'velvet',.2,lambda a,t,r_,z:(r_,z+(.04*abs(math.sin(a)) if r_>.2 else 0))),.32,.24,.3),T(lathe([(.152,.02),(.154,.045),(.15,.07)],26,'cloth',.1),.6,.12,.12)]; o=[xf(q,(.08,0,1.0),(.3,-.5,.2)) for q in h]; strip(o,[(-.42,.05,.36),(-.25,-.04,.55),(-.05,.05,.5),(.14,-.02,.66),(.34,.04,.62)],.055,'knit',.1,(.3,.8,.55),wd=(0,.25,1),n=24); r=random.Random(6)
    for i in range(11): o.append(xf(T(tube([(-.05,0,0),(0,0,.012),(.06,0,0)],[.004,.032,.002],6,6,'leaf',.1,.2),*((1.5,.6,.15) if i%2 else (1.4,.95,.2))),(r.uniform(-.4,.4),r.uniform(-.25,.25),r.uniform(.12,1.35)),(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))))
    for z in(.3,.78,1.24): o.append(T(tube([(-.45,.1,z),(-.1,.12,z+.05),(.2,.1,z-.02),(.45,.12,z+.04)],[.004,.007,.006,.002],4,14,'ice',.2),1,1,1.1))
    return o
def ex8_(): # THE LAST ONE
    o=[T(tube([(.0,.05,.0),(.03,.02,.4),(-.05,.0,.8),(.04,-.03,1.12),(.14,-.04,1.3)],[.05,.042,.03,.02,.006],9,26,'bark',.3,mod=lambda a,t:1+.12*math.sin(a*3+t*18)),.8,.7,.75)]
    for a in(((.02,.02,.5),(.2,.0,.7),(.34,-.05,.98)),((-.05,.0,.76),(-.22,.03,.92),(-.36,.0,1.2)),((-.03,0,.86),(.1,.1,1.0),(.12,.2,1.2)),((-.26,.03,.98),(-.36,-.06,1.0),(-.42,-.12,1.08))): o.append(T(tube(a,[.02,.013,.003],6,10,'bark',.2),.8,.7,.75))
    l=[T(tube([(0,0,0),(.0,-.012,-.05),(.005,-.004,-.13),(0,.012,-.19)],[.004,.055,.05,.002],8,12,'leaf',.12,.12),1.8,.62,.14),T(tube([(0,0,.05),(0,0,0),(0,-.008,-.08),(0,.004,-.17)],[.005,.005,.004,.002],5,8,'stem',.1),1.2,.5,.2)]; return o,[xf(q,(.34,-.05,.93),(.15,.1,.3),1.35) for q in l]
for n_ in (2,3,4,5,6,8):
    for i_,s_ in enumerate(('','b')): exec(f"@p10(aod=.3,floor=.42,cut=0,ground={'True' if not i_ else 'False'})\ndef ds_ex{n_}{s_}(): return ex{n_}_()[{i_}]")
# ---------------------------------------------------------------- and the ones he cares about
@p10(aod=.14,rays=14,floor=.45,cut=0)
def ds_first(): # a handful. The first handful. There is one for every year
    return [T(lathe([(0,0),(.15,0),(.155,.015),(.14,.035),(.125,.04),(0,.04)],12,'beam',.2),*OAK),T(blob([sph((0,0,.055),.075,(1.1,1,.55)),sph((.03,.02,.075),.045)],.02,60,'snow',.2,1),*SNOW),lathe([(.112,.04),(.114,.17),(.09,.25),(.045,.29),(0,.3)],12,'jar',.2),T(prim('sph','brass',(0,0,.31),(.03,.03,.03),ts=.05,seg=6),*GOLD),T(box('brass',(0,-.145,.02),(.09,.008,.026),(-.2,0,0),ts=.1,bv=0),*GOLD)]
@p10(aod=.7,ground=False,floor=.3,cut=0)
def ds_shelfw(): # 5.3 wide, 6.2 high, six shelves. Front is -Y
    o=[facing(grid(lambda u,t:(-2.65+5.3*u,.34,6.2*t),6,7,'wall',2.5,(.3,.36,.72),uvf=lambda u,t,p:(p[0]/2.5,p[2]/2.5)),(0,-1,0))]
    for s in(-1,1): o+=[T(xf(lathe([(.3,0),(.31,.2),(.24,.3),(.2,.42),(.19,5.4),(.24,5.6),(.32,5.9),(.33,6.2)],12,'handstone',1.0),(s*2.65,.16,0)),*GS)]
    for i in range(6): z=.42+.9*i; q=box('planks',(0,.1,z),(4.9,.48,.07),ts=1.0,bv=0); tess(q,1.2); o.append(T(q,*OAK)); o.append(T(box('beam',(0,-.12,z-.055),(4.9,.05,.1),ts=.8,bv=0),*OAK)); o+=[T(tube([(x,.26,z-.03),(x,.02,z-.05),(x,.24,z-.32)],[.025,.022,.012],5,6,'iron',.2),*IR) for x in(-1.2,1.2)]
    o+=[T(box('beam',(x,.1,3.05),(.07,.46,6.1),ts=.9,bv=0),*OAK) for x in(-2.42,-.8,.8,2.42)]+[T(box('handstone',(0,.1,6.12),(5.3,.56,.2),ts=1.2,bv=0),*GS)]; return o
@p10(aod=2.2,ground=False,floor=.3,cut=0)
def ds_dome8(): # the lid of a round room, with a hole in it for looking out of. Sits on 6.2; the walls are 6.4 from the middle
    o=[]; A_=6.4; n=8; R0=A_/math.cos(pi/8); h=lambda t:5.2*math.sqrt(max(0,1-t*t)); 
    def f(u,t): # u round, t rim .. eye
        a=u*2*pi+pi/8; k=int(u*8-1e-9); am=(k+.5)*2*pi/8+pi/8; r=(1-.76*t); d=A_*r/max(.4,math.cos(a-am)); return (d*math.sin(a),-d*math.cos(a),6.2+h(r))
    q=grid(f,48,9,'wall',2.5,(.42,.5,.95),uvf=lambda u,t,p:(u*18,t*3.2)); facing(q,(0,0,-1)); o.append(q)
    for k in range(8): a=(k)*2*pi/8+pi/8; P=[(R0*r*math.sin(a),-R0*r*math.cos(a),6.2+h(r)-.05) for r in [1-.76*i/14 for i in range(15)]]; o.append(T(tube(P,[.17]*15,7,mat='handstone',ts=1,raw=True),*GS))
    r=.24; o.append(T(tube([(R0*r*1.0*math.sin(a),-R0*r*1.0*math.cos(a),6.2+h(r)-.06) for a in [i*2*pi/32 for i in range(33)]],[.22]*33,8,mat='handstone',ts=1,raw=True),*GS)); o+=icicles(-1.3,1.3,-1.5,6.2+h(r)-.1,8,1.3,4,lo=.15); return o
@p10(aod=.4,floor=.34,cut=.6)
def ds_dais(): # two steps, and a very soft place to be looked at. 1.7 across
    o=[T(lathe([(0,0),(1.72,0),(1.74,.03),(1.72,.15),(1.62,.17),(1.34,.17),(1.35,.3),(1.32,.32),(0,.32)],36,'handstone',.9),*GS),T(lathe([(0,.33),(1.12,.33),(1.2,.34),(1.18,.4),(1.1,.42),(0,.42)],36,'velvet',.5,lambda a,t,r_,z:(r_,z+(.012*math.sin(a*12) if r_>1 else 0))),.9,.14,.2)]
    for i in range(6): a=i*pi/3+.3; o+=[T(tube([(1.18*math.sin(a),-1.18*math.cos(a),.4),(1.2*math.sin(a+.52),-1.2*math.cos(a+.52),.36),(1.18*math.sin(a+1.047),-1.18*math.cos(a+1.047),.4)],[.014]*3,5,10,'brass',.1),*GOLD),T(prim('sph','brass',(1.19*math.sin(a),-1.19*math.cos(a),.41),(.07,.07,.07),ts=.1,seg=8),*GOLD)]
    return o
@p10(aod=.3,floor=.4,cut=0)
def ds_ropep(): # so that nobody touches
    return [T(lathe([(0,0),(.17,.0),(.18,.03),(.08,.06),(.03,.1),(.025,.8),(.045,.84),(.02,.87),(.05,.92),(.04,.97),(0,.99)],16,'brass',.2),*GOLD)]
# ---------------------------------------------------------------- the stair out of the sea
SY=(1.02,.92,.8)
@p10(aod=.3,ground=False,floor=.45,cut=0)
def ds_step(): # 3.5 across (X), .66 deep, .26 up. Worn in the middle by whoever has been up it
    q=box('wall',(0,0,-.16),(3.5,.72,.32),ts=1.5,bv=.035); tess(q,.36); warp(q,lambda v:V((v.x,v.y,v.z-(.035*math.exp(-(v.x/.9)**2) if v.z>-.05 else 0)))); rough(q,.012,3,2); sharp(q,36); return [T(q,*SY)]
@p10(aod=.4,ground=False,floor=.4,cut=0)
def ds_pw(): # the side of it. .72 along Y, .4 thick, about knee height for somebody large
    r=random.Random(5); o=[]; b=box('wall',(0,0,.2),(.38,.74,1.1),ts=1.3,bv=.02); rough(b,.012,3,1); sharp(b,36); o.append(T(b,*SY)); q=box('handstone',(0,0,.83),(.52,.7,.22),(r.uniform(-.03,.03),0,0),ts=.8,bv=.06); tess(q,.3); rough(q,.03,3,3); o.append(T(q,*SY)); return o
@p10(aod=.5,ground=False,floor=.4,cut=0)
def ds_pwl(): # and every so often a lamp, for the look of the thing
    o=[T(rough(box('wall',(0,0,.35),(.62,.62,1.4),ts=1.3,bv=.04),.012,3,1),*SY),T(rough(box('handstone',(0,0,1.1),(.76,.76,.16),ts=.8,bv=.04),.02,3,2),*SY)]+[T(lathe([(0,1.18),(.17,1.18),(.19,1.22),(.1,1.28),(.1,1.3)],12,'iron',.3),*IR),prim('cyl','glow_amber',(0,0,1.5),(.24,.24,.36),ts=.2,seg=10),T(lathe([(.2,1.68),(.22,1.7),(.12,1.86),(.03,1.95),(0,2.0)],12,'iron',.3),*IR)]+[T(tube([(.15*math.cos(a),.15*math.sin(a),1.28),(.18*math.cos(a),.18*math.sin(a),1.5),(.15*math.cos(a),.15*math.sin(a),1.72)],[.012]*3,4,6,'iron',.1),*IR) for a in [i*pi/3 for i in range(6)]]; return o
@p10(aod=2.0,ground=False,floor=.3,rays=22,cut=0)
def ds_rtow(): # nobody has ever come out of one. The windows are lit, though. 30 high, from the water
    H=27; o=[T(lathe([(3.5,-6),(3.3,0),(3.0,3),(2.85,H-2.2),(3.4,H-1.2),(3.45,H)],26,'wall',2.6),*STD),T(lathe([(3.45,H),(3.0,H+.02),(2.9,H-.5),(0,H-.5)],26,'flag',2,face='up'),*STD)]
    for i in range(18): a=i*2*pi/18; o.append(T(box('handstone',(3.18*math.cos(a),3.18*math.sin(a),H-1.55),(.5,.36,.7),(0,0,a),ts=1,bv=0),*ST))
    for i in range(12): a=i*2*pi/12; o.append(T(box('wall',(3.2*math.cos(a),3.2*math.sin(a),H+.55),(.5,.95,1.15),(0,0,a),ts=2.4,bv=.04),*ST))
    for a,z in((.2,9),(1.4,14.5),(-.9,18),(2.7,20.5),(-2.2,12),(3.7,16),(.7,22.4),(-.2,5)): d=V((math.sin(a),-math.cos(a),0)); q=2.96-.004*z; o+=[xf(prim('cyl','win_amber',(0,0,0),(.44,.44,.1),(pi/2,0,0),.3,seg=8),(d.x*q,d.y*q,z),(0,0,a),(1,1,2.9)),xf(T(tube([(-.32,-.06,-.75),(-.32,-.06,.35),(0,-.08,.85),(.32,-.06,.35),(.32,-.06,-.75)],[.08]*5,5,14,'handstone',.6),*ST),(d.x*q,d.y*q,z),(0,0,a))]
    for z in(3.1,12.2,21.2): o.append(T(lathe([(3.0,z-.16),(3.14,z),(3.0,z+.16)],26,'handstone',1.2),*ST))
    return o
@p10(aod=1.4,ground=False,floor=.34,cut=0)
def ds_sup(): # what holds it up. Ten metres of it; they go one on top of another
    o=[T(lathe([(1.02,-10),(1.0,-9.6),(.94,-9.4),(.92,-.9),(1.0,-.7),(1.12,-.4),(1.5,-.05),(1.52,0)],20,'wall',2.2),*GS)]+[T(lathe([(.93,z-.14),(1.04,z),(.93,z+.14)],20,'handstone',1.2),*GS) for z in(-3.2,-6.4)]; return o
@p10(aod=.8,ground=False,floor=.32,cut=.8)
def ds_wfoot(): # a wide bit, for getting your breath. 7.6 across, with a beard of ice under it
    o=[T(lathe([(0,.0),(3.7,.0),(3.8,-.05),(3.8,-.42),(3.5,-.6),(3.3,-1.3),(2.4,-2.2),(1.5,-2.8),(1.0,-3.2)],34,'wall',1.8),*GS),T(lathe([(0,.012),(3.6,.012)],34,'flag',1.4,face='up'),*GS)]; 
    for i in range(22): a=i*2*pi/22; o.append(T(tube([(3.62*math.cos(a),3.62*math.sin(a),-.4),(3.6*math.cos(a),3.6*math.sin(a),-.4-.4-1.0*abs(math.sin(i*2.3))),(3.6*math.cos(a),3.6*math.sin(a),-.4-.9-2.0*abs(math.sin(i*2.3)))],[.13,.08,.006],5,4,'ice',.6),1,1,1))
    return o
# ---------------------------------------------------------------- and in the morning
@p10(aod=.1,floor=.8,cut=0)
def ds_puddle(): # what was left
    q=lathe([(0,.012),(.3,.012),(.42,.009),(.46,.0)],40,'ice',.7,lambda a,t,r_,z:(r_*(1+.12*math.sin(a*2+.6)+.07*math.sin(a*5)),z)); return [T(q,.7,.86,1.1)]
@p10(**SM)
def ds_bobhat(): # Marian's work. There is a mistake in it. There is always a mistake in it
    r=.13; o=[T(lathe([(r*1.0,.0),(r*1.1,.0),(r*1.13,.03),(r*1.06,.05),(r*.99,.05)],34,'knit',.08,lambda a,t,q,z:(q*(1+.03*math.sin(a*17)),z)),1.5,1.4,1.2),T(lathe([(r*1.0,.045),(r*1.04,.075),(r*.98,.12),(r*.7,.17),(r*.3,.195),(0,.2)],34,'knit',.09,lambda a,t,q,z:(q*(1+.03*math.sin(a*12)),z)),1.4,.25,.2),T(lathe([(r*1.046,.07),(r*1.05,.08),(r*1.036,.09)],34,'knit',.05),1.5,1.4,1.2),T(rough(prim('ico','hair',(0,0,.225),(.09,.09,.085),ts=.05,sub=3),.007,40,2),1.5,1.4,1.2)]; o.append(T(box('knit',(.06,-r*.86,.1),(.022,.006,.022),(0,.7,.4),ts=.05,bv=0),.3,.6,1.4)); return o
if __name__=='__main__':
    import traceback,fnmatch
    names=[n for n in P10 if not sys.argv[1:] or any(fnmatch.fnmatch(n,a) for a in sys.argv[1:])]
    for n in names:
        f,o=P10[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
