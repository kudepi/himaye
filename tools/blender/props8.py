# Snow, part three: him, from the outside; and where he keeps them.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props7 import *
P8={}
def p8(**o):
    def d(f): P8[f.__name__]=(f,o); return f
    return d
NAVY=(.3,.38,.86); DARK=(.42,.46,.72); RED=(.95,.16,.18)
def ell(prof,seg,mat,ts,flat=.8,fold=0,nf=9,sd=0,cy=0): return lathe(prof,seg,mat,ts,lambda a,t,r,z:((r*(1+fold*(1-t)*math.sin(a*nf+sd+z*.3)))*math.sin(a),cy-(r*(1+fold*(1-t)*math.sin(a*nf+sd+z*.3)))*math.cos(a)*flat,z))
# ---------------------------------------------------------------- General Winter, on his round. Twenty-nine metres with the hat on
@p8(aod=2.4,floor=.34,cut=0)
def ds_gboot(): # four and a half metres, heel to toe. Hobnailed. He has walked here from January
    r=random.Random(3); o=[]
    def last(t): # along the foot, heel 0 .. toe 1: half width, height, y
        y=1.5-4.7*t; w=.78+.2*math.sin(t*pi*.9)+.16*ssf(.45,.75,t)-.62*ssf(.86,1.02,t)**1.6; h=2.3-1.05*ssf(.18,.62,t)-.34*ssf(.84,1.0,t); return w,h,y
    n,m=26,22; vs=[];uv=[];fs=[]
    for i in range(n+1):
        t=i/n; w,h,y=last(t); y-=.0
        for j in range(m+1):
            a=pi*j/m; c=math.cos(a); s=math.sin(a)**.62; wr=.035*math.sin(t*34+math.sin(a*3))*ssf(.3,.42,t)*(1-ssf(.62,.72,t))*s; vs.append((w*c*(1+.06*s),y,.34+(h-.34)*s+wr)); uv.append((j/m*2.6,t*4))
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; fs.append((a,a+1,a+m+2,a+m+1))
    q=mk('up',vs,fs,'boot' if 'boot' in globals() else 'velvet',uv); q.data.update()
    if sum(p.normal.z*p.area for p in q.data.polygons)<0: flip(q)
    o.append(T(q,.34,.32,.44)); sole=[(last(i/20)[0]*1.09,last(i/20)[2]) for i in range(21)]; ring=[(w,y) for w,y in sole]+[(-w,y) for w,y in sole[::-1]]
    for z0,z1,k in((0,.2,1.0),(.2,.38,1.05)):
        vs=[(x*k,y*1.02-.03,z) for z in(z0,z1) for x,y in ring]; L=len(ring); e=mk('sole',vs,[(i,(i+1)%L,L+(i+1)%L,L+i) for i in range(L)]+[tuple(range(L))[::-1],tuple(range(L,2*L))],'velvet' if z0 else 'bark'); fixn(e); boxuv(e,.8); sharp(e,40); o.append(T(e,*((.62,.42,.3) if z0 else (.42,.36,.4))))
    o.append(T(box('bark',(0,.98,.1),(1.7,1.15,.36),ts=.8,bv=.05),.5,.42,.46))
    # the leg of it, and two straps with buckles the size of a door
    leg=ell([(1.0,1.2),(1.02,2.2),(1.06,3.2),(1.16,5.0),(1.3,7.0),(1.38,8.0)],26,'velvet',1.4,1.0,.05,5,cy=.55); o.append(T(leg,.34,.32,.44)); cuff=ell([(1.36,7.1),(1.62,7.3),(1.7,8.5),(1.5,8.7),(1.3,8.6)],28,'velvet',1.2,1.0,.04,6,1,.55); o.append(T(cuff,.72,.5,.38))
    for z,R_ in((2.55,1.1),(4.7,1.2)): o+=[T(tube([(R_*math.sin(a),.55-R_*math.cos(a),z+.05*math.sin(a*2)) for a in [i*pi/12 for i in range(25)]],[.16]*25,6,40,'velvet',.6,.35),.62,.44,.34),T(xf(lathe([(.26,.0),(.3,.05),(.42,.05),(.46,.0)],4,'brass',.4),(0,.55-R_-.12,z),(pi/2,0,0)),1,1,1),T(box('brass',(0,.55-R_-.2,z),(.07,.06,.62),ts=.3),1,1,1)]
    for i in range(9): t=.3+.05*i; w,h,y=last(t); o+=[T(tube([(-.42,y,h*.93+.02),(0,y-.03,h+.1),(.42,y+.12,h*.93+.02)],[.055]*3,5,8,'straw',.2),1,.86,.66)]+[T(prim('sph','brass',(s*.46,y,h*.92),(.17,.17,.12),ts=.2,seg=8),1,1,1) for s in(-1,1)]
    for i in range(30): a=i/30*2*pi; k=int((i/30)*len(ring))%len(ring); x,y=ring[k]; o.append(T(prim('sph','iron',(x*1.06,y*1.03-.03,.3),(.12,.12,.12),ts=.2,seg=6),1,1,1.1))
    # what he has trodden in
    o+=[T(blob([sph((0,-2.5,.86),.62,(1.15,1.0,.5)),sph((.3,-1.7,1.36),.5,(1.3,1.1,.36)),sph((-.35,-1.2,1.55),.45,(1.2,1.2,.36)),sph((0,1.5,1.0),.4,(1.6,.6,.8))],.075,700,'snow',.9,2,noise_=.03,nf=2),*SNOW),drift([(s*.95,-.8,.34,1.7,.3) for s in(-1,1)]+[(0,-3.0,.9,.36,.3)],.09,320,.04,.9,3)]+icicles(-1.3,1.3,-1.0,7.2,14,1.5,4)+[ice_((1.62*math.sin(a),.55-1.62*math.cos(a),7.3),(1.64*math.sin(a),.55-1.64*math.cos(a),7.3-.4-1.0*abs(math.sin(a*3.3))),.09,seg=5,n=3) for a in [i*.42 for i in range(15)]]
    return o
@p8(aod=4,ground=False,floor=.36,cut=0)
def ds_gcoat(): # the rest of him, up to the collar. Hands behind his back
    o=[]; P=[(4.9,6.4),(4.5,8.6),(3.75,11.6),(3.05,14.4),(2.95,15.2),(3.25,17.0),(3.75,19.2),(3.95,20.8),(3.5,22.0),(2.2,22.9),(1.5,23.3)]; split=lambda a,z,k=.034:(lambda q:q+a*(1-q/pi))(max(0,(13.6-z)*k)) # it opens down the front, so that he can step over churches
    def coat(k,flat,fold):
        def f(a,t,r,z): a=split(a,z); R_=r*k*(1+fold*(1-t)*math.sin(a*9+.6+z*.3)); return (R_*math.sin(a),-R_*math.cos(a)*flat,z)
        return f
    fine=[]
    for (r0,z0),(r1,z1) in zip(P,P[1:]):
        for q in range(4): fine.append((r0+(r1-r0)*q/4,z0+(z1-z0)*q/4))
    fine.append(P[-1]); o.append(T(lathe(fine,84,'velvet',2.4,coat(1,.76,.085)),*NAVY)); ln=lathe([p for p in fine if p[1]<15],84,'velvet',2.0,coat(.955,.76,.085)); flip(ln); o.append(T(ln,.9,.14,.2))
    # the edges of it, and the frost that has climbed up him from the ground
    for s in(-1,1): o.append(T(tube([(lambda a,R_:(s*R_*math.sin(a)*1.01,-R_*math.cos(a)*.77-.02,z))(split(0,z),(4.9+(3.3-4.9)*(z-6.4)/7.2)*(1+.085*math.sin(split(0,z)*9+.6+z*.3))) for z in [6.45+.55*q for q in range(14)]],[.13]*14,6,26,'velvet',.5),*RED))
    def hem(a,t,r,z): a=split(a,z); u=(z-6.36)/1.0; top=7.35+.75*math.sin(a*5+.7)+.32*math.sin(a*13)+.16*math.sin(a*29); zz=6.36+(top-6.36)*u; R0=4.9+(3.75-4.9)*max(0,(zz-6.4))/5.2; R_=(R0+.12*math.sin(pi*min(1,u*.9+.1))**.6*(1-u)+.012)*(1+.085*(1-t*.2)*math.sin(a*9+.6+zz*.3)); return (R_*math.sin(a),-R_*math.cos(a)*.763,zz)
    o.append(T(lathe([(1,6.36+q/8) for q in range(9)],168,'snow',1.4,hem),*SNOW))
    for i in range(54): a=.28+i*(2*pi-.56)/54; R_=4.86; L=.6+1.5*abs(math.sin(i*1.9))**2; x,y=R_*math.sin(a),-R_*.76*math.cos(a); o.append(ice_((x,y,6.6),(x*1.005,y*1.005,6.6-L),.12+.05*L,seg=5,n=3))
    # belt, sash, two rows of buttons, and medals, which are all icicles
    o+=[T(ell([(3.1,14.1),(3.2,14.3),(3.16,15.0),(3.04,15.2)],60,'velvet',1.0,.78),.3,.26,.36),T(xf(lathe([(.3,.0),(.34,.1),(.62,.1),(.68,.0)],4,'brass',.5),(0,-2.52,14.62),(pi/2,0,0)),1,1,1),T(prim('ico','glow_ice',(0,-2.56,14.62),(.5,.24,.5),sub=1),1,1,1)]
    for s in(-1,1):
        for i in range(5): z=20.6-1.2*i; R_=3.86-.17*i-.03*i*i; x=s*(1.0-.07*i); o.append(T(prim('sph','brass',(x,-math.sqrt(max(0,R_*R_-x*x))*.76-.08,z),(.52,.28,.52),ts=.3,seg=12),1,1,1))
        o+=[T(prim('sph','brass',(s*3.5,0,21.9),(2.5,2.3,.6),(0,s*.32,0),.6,seg=22),1,1,1)]+[T(tube([(s*(3.55+1.2*math.sin(a)),-1.12*math.cos(a),21.6-.34*abs(math.sin(a))),(s*(3.7+1.3*math.sin(a)),-1.24*math.cos(a),21.6-1.5-.6*(k%2))],[.11,.02 if k%2 else .1],5,3,'ice' if k%2 else 'brass',.4),1,1,1) for k,a in enumerate([i*pi/13-.25 for i in range(16)])]
        # sleeves: down, and round to the back
        A=[(s*3.6,.1,21.4),(s*4.7,.6,19.0),(s*4.75,1.5,16.6),(s*3.4,2.75,14.7),(s*1.7,3.35,13.9)]; o+=[T(tube(A,[1.25,1.22,1.08,.98,1.0],18,34,'velvet',1.8,mod=lambda q,t:1+.05*math.sin(q*3+t*26)+.03*math.sin(t*50)),*NAVY),T(tube([(s*2.25,3.18,14.15),(s*1.5,3.4,13.82)],[1.18,1.22],20,5,'velvet',1.0),*RED),T(rough(tube([(s*1.62,3.36,13.88),(s*1.36,3.44,13.76)],[1.3,1.3],20,4,'hair',.7),.08,2,4),.95,.98,1.0)]
    hd=blob([sph((0,3.6,13.4),.72,(1.4,.8,1.0)),sph((.5,3.7,13.1),.5),sph((-.5,3.6,13.3),.55)]+[caps((.6-.34*k,4.1,13.7),(.35-.34*k,4.35,12.9),.2,.17) for k in range(5)],.13,900,'skin',1.2,2); o.append(T(hd,.62,.72,.95))
    o.append(T(tube([(-3.7,.2,21.0),(-2.3,-2.55,19.2),(.2,-2.95,16.9),(2.7,-1.7,15.2),(3.0,0,14.7),(2.3,2.0,15.8),(-1.4,2.8,19.0),(-3.4,1.6,20.8)],[.62]*8,8,60,'velvet',1.2,.2),*RED))
    for i,c in enumerate(((1,.25,.2),(.3,.5,1),(.4,.9,.45),(1,.8,.3))): x=1.3+.62*i; y=-math.sqrt(max(0,3.78**2-x*x))*.76-.16; o+=[T(box('cloth',(x,y,19.2),(.46,.1,.7),(0,0,x*.32),ts=.5),*c),ice_((x,y-.05,18.85),(x,y-.05,17.7-.3*(i%2)),.2,seg=6,n=4)]
    # a collar of something that was very cold
    o.append(T(rough(tube([(2.35*math.sin(a),.1-2.0*math.cos(a),22.75-.5*math.cos(a)) for a in [k*2*pi/26 for k in range(27)]],[.95]*27,11,52,'hair',1.0,.85),.18,1.4,5),.95,.98,1.0)); o.append(T(blob([sph((s*3.5,.1,22.2),1.0,(1.35,1.1,.34)) for s in(-1,1)]+[sph((0,1.9,23.3),.9,(1.8,.7,.4))],.16,800,'snow',1.4,2,noise_=.06,nf=1.2),*SNOW)); return o
@p8(aod=.4,floor=.36,cut=0)
def ds_shedleaf(): # hinge at x=0, opens towards -Y
    r=random.Random(4); o=[T(box('planks',(.13+.262*i,0,1.33),(.25,.055,2.5+r.uniform(-.03,.03)),(0,r.uniform(-.004,.004),0),ts=.9,bv=.006),*[k*r.uniform(.8,1) for k in(.86,.62,.56)]) for i in range(8)]+[T(box('planks',(1.05,-.05,z),(2.02,.05,.2),ts=.8,bv=.008),.8,.58,.5) for z in(.36,2.2)]; e=box('planks',(1.05,-.052,1.28),(.18,.046,2.36),(0,.82,0),ts=.8,bv=.008); o.append(T(e,.8,.58,.5))
    o+=[T(box('iron',(.42,-.085,z),(.86,.02,.07),ts=.3,bv=.004),1,1,1.1) for z in(.36,2.2)]+[prim('cyl','iron',(.02,-.06,z),(.09,.09,.16),ts=.2,seg=10) for z in(.36,2.2)]+[prim('sph','iron',(x,-.1,z),(.04,.03,.04),ts=.1,seg=6) for z in(.36,2.2) for x in(.2,.5,.78)]
    o+=[tube([(1.92,-.07,1.18),(1.92,-.15,1.24),(1.92,-.15,1.38),(1.92,-.07,1.44)],[.014]*4,6,10,'iron',.1)]+icicles(.15,1.95,-.08,2.09,9,.22,2); return o
@p8(aod=.1,ground=False,floor=.5,cut=0)
def ds_padlock(): return [T(box('brass',(0,0,0),(.17,.07,.15),ts=.15,bv=.02),1,1,1),tube([(-.055,0,.06),(-.055,0,.15),(0,0,.2),(.055,0,.15),(.055,0,.06)],[.013]*5,8,16,'iron',.1),prim('cyl','eye_dark',(0,-.037,.01),(.026,.01,.026),(pi/2,0,0),seg=10),box('eye_dark',(0,-.038,-.02),(.012,.008,.04),bv=0),T(blob([sph((0,0,.085),.08,(1.1,.6,.35))],.012,120,'snow',.2,1),*SNOW)]
@p8(aod=.5,floor=.36,cut=0)
def ds_log(): # three metres of something that fell over. Lies along X
    r=random.Random(6); b=tube([(-1.55,0,.3),(-.6,.03,.33),(.5,-.02,.32),(1.55,.02,.3)],[.33,.35,.34,.31],16,22,'bark',.9,mod=lambda q,t:1+.07*math.sin(q*4+t*9)+.04*math.sin(q*9)); o=[T(b,.95,.9,1.02)]+[T(xf(cyl('wax',(0,0,0),(.6,.6,.03),ts=.3,seg=18),(s*1.54,.0,.3),(0,pi/2,0)),.95,.62,.42) for s in(-1,1)]
    o+=[T(tube([(x,y*.2,.5),(x+dx,y*.4,.78),(x+dx*1.6,y*.6,1.05)],[.06,.04,.01],6,6,'bark',.4),.9,.85,.95) for x,y,dx in((-.8,-1,-.12),(.9,1,.16))]+[snowtop([(-1.5,0,.58),(-.7,.02,.64),(.2,0,.63),(1.0,.0,.62),(1.5,0,.57)],[.12,.24,.26,.24,.1],4,.8,.55)]+[drift([(-.9,-.34,.8,.3,.2),(.7,-.36,.9,.32,.24),(0,.38,1.3,.34,.24)],.06,300,.03,.9,3)]+icicles(-1.3,1.3,-.33,.3,9,.2,5); return o
@p8(aod=.3,floor=.6,cut=0)
def ds_powder(): # the good kind. It has only just come down
    r=random.Random(2); return [drift([(0,0,.62,.6,.46),(.42,.1,.4,.42,.3),(-.4,-.1,.42,.4,.32),(.05,.4,.4,.36,.26),(.0,-.4,.44,.38,.26)],.05,520,.03,.8,2)]+[prim('ico','glow_ice',(.5*math.sin(a)*q,.5*math.cos(a)*q,.5-.34*q*q),(.035,.035,.035),sub=1) for a,q in [(r.uniform(0,6.28),r.uniform(.1,1.05)) for _ in range(13)]]
@p8(aod=.5,floor=.4,cut=0)
def ds_spike(): # ice, growing the wrong way up
    r=random.Random(9); o=[]
    for i in range(9): a=i*.7; d=.0 if i==0 else r.uniform(.2,.5); h=1.35 if i==0 else r.uniform(.4,.95); w=.2 if i==0 else r.uniform(.08,.14); x,y=d*math.sin(a),d*math.cos(a); o.append(ice_((x,y,-.1),(x*1.3+.05*math.sin(i),y*1.3,h),w,seg=6,n=5))
    o.append(drift([(0,0,.62,.58,.14),(.3,.2,.3,.3,.1)],.06,140,.02,.8,4)); return o
@p8(**SM)
def ds_dent(): # where somebody used to stand
    return [T(lathe([(.0,-.02),(.3,-.015),(.42,.0),(.5,.055),(.6,.05),(.74,.0)],26,'snow',.5,lambda a,t,r,z:(r*(1+.04*math.sin(a*5)),z)),*SNOW)]
def gm_(x,y,h,R_,lean=0,seed=0): # one that glows. Blue on top, white underneath
    a=seed*2.4; t=V((x+lean*math.sin(a),y+lean*math.cos(a),h)); o=[T(tube([(x,y,-.04),(x+lean*.3*math.sin(a),y+lean*.3*math.cos(a),h*.5),tuple(t)],[R_*.24,R_*.17,R_*.2],6,3,'stem',.2),.95,1.0,1.1)]
    cp=lathe([(.0,R_*.62),(R_*.34,R_*.58),(R_*.68,R_*.42),(R_*.92,R_*.16),(R_*.97,-R_*.05)],11,'glow_blue',.2,lambda q,u,r,z:(r*(1+.04*math.sin(q*3+seed)),z)); xf(cp,tuple(t)); o.append(cp); gl=lathe([(R_*.96,-R_*.06),(R_*.5,R_*.02),(R_*.16,.0)],11,'glow_ice',.2,face='down'); xf(gl,tuple(t)); o.append(gl)
    r=random.Random(seed+3)
    for k in range(3): q=r.uniform(0,6.28); d=R_*r.uniform(.15,.8); w=R_*r.uniform(.12,.22); o.append(prim('ico','glow_ice',(t.x+d*math.sin(q),t.y+d*math.cos(q),t.z+R_*.6*math.sqrt(max(0,1-(d/R_)**2))-.01),(w*2,w*2,w*.9),sub=1))
    return o
@p8(aod=.3,floor=.5,cut=0)
def ds_gm1(): return sum([gm_(x,y,h,R_,l,i) for i,(x,y,h,R_,l) in enumerate(((0,0,.52,.3,.05),(.36,.14,.34,.2,.06),(-.3,.2,.27,.17,.05),(.12,-.34,.2,.14,.04),(-.24,-.24,.38,.19,.07),(.44,-.2,.15,.1,.02)))],[])
@p8(aod=.3,floor=.5,cut=0)
def ds_gm2(): return sum([gm_(x,y,h,R_,l,i+7) for i,(x,y,h,R_,l) in enumerate(((0,0,1.25,.55,.16),(.6,.2,.72,.36,.1),(-.55,.3,.5,.27,.08),(.1,-.6,.34,.2,.05),(-.62,-.3,.22,.15,.03),(.72,-.42,.28,.16,.04)))],[])
# ---------------------------------------------------------------- willows, with the water still on them
def willow_(h,sp,n,seed,trunk=True):
    r=random.Random(seed); o=[]; top=V((.3,0,h*.62))
    if trunk: o+=[T(tube([(0,0,-.3),(.1,.05,h*.2),(-.05,0,h*.42),(.3,0,h*.62)],[.62,.44,.4,.36],14,22,'bark',1.0,mod=lambda q,t:1+.14*math.sin(q*3+t*11)+.06*math.sin(q*7)),.72,.7,.86)]+[T(tube([(0,0,.3),(.7*math.sin(a),.7*math.cos(a),.05),(1.3*math.sin(a+.2),1.3*math.cos(a+.2),-.15)],[.3,.18,.03],7,7,'bark',.8),.7,.68,.84) for a in [i*1.05 for i in range(6)]]
    for i in range(9):
        a=i*2*pi/9+r.uniform(-.2,.2); e=V((math.sin(a),math.cos(a),0)); R_=sp*r.uniform(.6,1.0); P=[top+V((0,0,r.uniform(-.4,.2))),top+e*R_*.35+V((0,0,h*.24)),top+e*R_*.75+V((0,0,h*.3)),top+e*R_+V((0,0,h*.18))]; o.append(T(tube([tuple(q) for q in P],[.2,.13,.08,.03],7,12,'bark',.7),.72,.7,.86)); o.append(snowtop([tuple(P[1]+V((0,0,.1))),tuple(P[2]+V((0,0,.08))),tuple(P[3]+V((0,0,.03)))],[.09,.1,.04],i,.7,.6,6))
        for k in range(n): # each of them hangs almost to the ground, and is made of about forty drips
            t=r.uniform(.3,1); q=P[1].lerp(P[2],min(1,t*1.4)) if t<.7 else P[2].lerp(P[3],(t-.7)/.3); q=q+V((r.uniform(-.25,.25),r.uniform(-.25,.25),-.02)); L=r.uniform(.45,.9)*q.z; w=V((r.uniform(-.25,.25),r.uniform(-.25,.25),0))+e*.2; ic=r.random()<.6; o.append(T(tube([tuple(q),tuple(q+w*.6+V((0,0,-L*.3))),tuple(q+w+V((0,0,-L*.7))),tuple(q+w*.9+V((0,0,-L)))],[.018,.026,.02,.003] if ic else [.012,.012,.009,.002],4,5,'ice' if ic else 'bark',.5),*((1,1,1) if ic else (.6,.6,.8))))
            if ic and k%3==0: o.append(prim('ico','glow_ice',tuple(q+w*.92+V((0,0,-L*.98))),(.03,.03,.05),sub=1))
    return o
@p8(aod=1.2,floor=.36,cut=0)
def ds_willow(): return willow_(6.4,3.4,9,4)
@p8(aod=1.2,floor=.36,cut=0)
def ds_willow2(): return willow_(4.6,2.6,8,11)
@p8(aod=.5,floor=.4)
def ds_nosign(): # NO SWIMMING, it says. It has been right all week
    return [T(tube([(0,0,-.3),(.03,0,.9),(0,0,1.6)],[.055,.05,.045],8,6,'beam',.5),.8,.58,.5),T(box('planks',(0,-.05,1.32),(1.0,.05,.5),(0,.07,0),ts=.6,bv=.012),.85,.85,.95)]+[T(prim('sph','iron',(x,-.085,1.32+z),(.04,.03,.04),ts=.1,seg=6),1,1,1) for x in(-.42,.42) for z in(-.17,.17)]+[snowtop([(-.5,-.05,1.62),(0,-.05,1.6),(.5,-.05,1.55)],[.04,.06,.04],3,.5,.9)]+icicles(-.45,.45,-.05,1.09,6,.18,3)
if __name__=='__main__':
    import traceback,fnmatch
    names=[n for n in P8 if not sys.argv[1:] or any(fnmatch.fnmatch(n,a) for a in sys.argv[1:])]
    for n in names:
        f,o=P8[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
