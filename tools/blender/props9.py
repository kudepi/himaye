# Snow, part four: who is asleep, and where he keeps the ones who are not allowed to be.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props8 import *
P9={}
def p9(**o):
    def d(f): P9[f.__name__]=(f,o); return f
    return d
ST=(.62,.68,.95); STD=(.44,.5,.78); IR=(.8,.85,1.1); LW=(1.0,.5,.4)
def bx(mat,loc,sc,rot=(0,0,0),ts=.9,bv=.03,c=(1,1,1),ru=.02,sd=0): return T(rough(box(mat,loc,sc,rot,ts=ts,bv=bv),ru,2.4,sd),*c) if ru else T(box(mat,loc,sc,rot,ts=ts,bv=bv),*c)
# ---------------------------------------------------------------- where spring sleeps
def flower_(o,tip,k,seed=0): # six petals that nearly meet. Lit from inside, brown at the top and pale at the hem
    r=random.Random(seed); G=[(0,(.10,.055,.03)),(.22,(.30,.17,.04)),(.46,(.26,.36,.07)),(.68,(.26,.68,.16)),(.86,(.55,.98,.34)),(1,(.92,1.0,.62))]
    def col(u):
        for (a,c0),(b,c1) in zip(G,G[1:]):
            if u<=b: q=(u-a)/(b-a); return [c0[i]+(c1[i]-c0[i])*q for i in range(3)]
        return G[-1][1]
    for j in range(6):
        q=j*pi/3+.2; e=V((math.cos(q),math.sin(q),0)); w=k*(1 if j%2 else .9); si=V((-e.y,e.x,0)); C=catmull([tip+e*.015*w,tip+e*.115*w+V((0,0,-.09*w)),tip+e*.155*w+V((0,0,-.23*w)),tip+e*.118*w+V((0,0,-.38*w)),tip+e*.135*w+V((0,0,-.46*w)),tip+e*(.2+r.uniform(-.02,.03))*w+V((0,0,-.55*w))],10); vs=[];uv=[];fs=[];cs=[]; N=4
        for m,c in enumerate(C):
            u=m/9; rr=.092*w*max(.03,math.sin(pi*min(1,u*.9+.1)))**.7
            for g in range(N+1): s=(g-N/2)/(N/2); vs.append(c+si*s*rr+e*(-.3*rr*s*s)); uv.append((s*.5+.5,u)); h=col(u); v=.72+.28*(1-abs(s))+(.16 if g%2==0 else 0); cs.append([x*v for x in h]+[1])
        for m in range(9):
            for g in range(N): b=m*(N+1)+g; fs.append((b,b+1,b+N+2,b+N+1))
        p=mk('pt',vs,fs,'glow_petal',uv); a=p.data.color_attributes.new('Pre','FLOAT_COLOR','POINT')
        for i_,c in enumerate(cs): a.data[i_].color=c
        mod(p,'SOLIDIFY',thickness=.007,offset=0); o.append(p)
    o.append(T(lathe([(0,.045),(.05*k,.04),(.085*k,.0),(.095*k,-.06)],12,'leaf',.2,lambda q,u,R_,z:(R_*(1+.18*math.sin(q*5)*u),z-.02*abs(math.sin(q*2.5))*u)),.5,.62,.4)); xf(o[-1],tuple(tip))
    o.append(prim('sph','glow_sun',tuple(tip+V((0,0,-.22*k))),(.1*k,.1*k,.2*k),ts=.1,seg=8)); o+=[tube([tuple(tip+V((0,0,-.22*k))),tuple(tip+V((.035*math.cos(q),.035*math.sin(q),-.42*k))),tuple(tip+V((.05*math.cos(q),.05*math.sin(q),-.56*k)))],[.005,.004,.011],4,3,'glow_sun',.1) for q in(0,2.1,4.2)]
def stalk_(o,t,h,a,k,seed=0):
    d=V((math.sin(a),-math.cos(a),0)); P=[t,t+V((0,0,h*.45))-d*.05,t+V((0,0,h*.86))+d*.02,t+V((0,0,h))+d*.2*k,t+V((0,0,h*.965))+d*.4*k,t+V((0,0,h*.85))+d*.47*k]; o.append(T(tube(P,[.036,.029,.022,.018,.013,.011],7,18,'stem',.2,mod=lambda q,u:1+.08*math.sin(q*3+u*30)),.34,.5,.44)); flower_(o,P[-1],k,seed)
    for s in(-1,1): q=a+s*1.2+seed; e=V((math.sin(q),math.cos(q),0)); o.append(T(tube([t,t+e*.12+V((0,0,.4*h**.5)),t+e*.42+V((0,0,.5*h**.5)),t+e*.72+V((0,0,.16))],[.02,.06,.055,.004],5,9,'leaf',.3,.14),.34,.62,.5))
@p9(aod=.5,floor=.4,cut=0)
def ds_lily(): # they hang their heads. They are not sad, they are listening. Four of them, up to 1.9 high
    o=[]
    for i,(x,y,h,a,k) in enumerate(((0,0,1.9,.4,1.1),(.34,.16,1.35,1.9,.9),(-.36,.1,1.6,-1.1,1.0),(.08,-.34,.95,2.9,.76))): stalk_(o,V((x,y,0)),h,a,k,i)
    return o
@p9(aod=.5,floor=.4,cut=0)
def ds_lily1(): o=[]; stalk_(o,V((0,0,0)),1.25,.2,.92,7); return o
def door_(z,r,c,num=None): # a round one. y=0 is its face
    o=[]; n=7
    for i in range(n):
        x0=-r+2*r*i/n; x1=-r+2*r*(i+1)/n; xm=(x0+x1)/2; h=math.sqrt(max(0,r*r-xm*xm)); o.append(T(box('planks',(xm,.03,z),(2*r/n-.008,.06,2*h),ts=.5,bv=.006),*[k*(1 if i%2 else .88) for k in c]))
    o.append(T(tube([((r+.045)*math.cos(a),0,z+(r+.045)*math.sin(a)) for a in [i*2*pi/30 for i in range(31)]],[.062]*31,8,mat='beam',ts=.4,raw=True),*OAK)); 
    for q in(-.45,.45): o.append(T(box('iron',(-.2*r,-.008,z+q*r),(1.3*r,.02,.04),ts=.2,bv=.004),*IR))
    o+=[T(prim('sph','brass',(r*.62,-.035,z-.02),(.05,.05,.05),ts=.1,seg=10),1.2,1,.7),prim('cyl','win_amber',(0,-.006,z+r*.42),(r*.44,r*.44,.02),(pi/2,0,0),.1,seg=16),T(tube([(r*.23*math.cos(a),-.02,z+r*.42+r*.23*math.sin(a)) for a in [i*2*pi/16 for i in range(17)]],[.017]*17,6,mat='brass',ts=.2,raw=True),1.1,.95,.7),T(box('beam',(0,-.018,z+r*.42),(.014,.014,r*.44),ts=.2),.5,.4,.4),T(box('beam',(0,-.018,z+r*.42),(r*.44,.014,.014),ts=.2),.5,.4,.4),T(box('brass',(0,-.012,z-r*.1),(.16,.014,.035),ts=.1,bv=.003),1.1,.95,.7)]
    return o
def bottle_(x,y,z=0): return [xf(q,(x,y,z)) for q in [T(lathe([(0,.0),(.042,.004),(.044,.02),(.044,.13),(.026,.18),(.022,.215),(.026,.225),(.0,.226)],14,'porcelain',.1),.96,1,1.06),T(lathe([(.027,.222),(.028,.232),(0,.236)],12,'tin' if 0 else 'brass',.1),1.3,1.2,1.1)]]
def note_(x,y,z,ry=0,s=1.0,n=4): return [T(box('paper',(x,y,z),(.13*s,.004,.17*s),(0,ry,0),ts=.3,bv=0),1.5,1.45,1.3)]+[T(box('velvet',(x-.008*(i%2),y-.004,z+.05*s-.028*s*i),(.09*s-.02*(i%2),.002,.007),(0,ry,0),ts=.1,bv=0),.2,.18,.3) for i in range(n)]
@p9(aod=.55,floor=.3,rays=26)
def ds_burrow1(): # somebody has gone to bed until further notice. 3.4 wide, front is -Y
    r=random.Random(8); m=lathe([(1.75,-.1),(1.68,.3),(1.48,.8),(1.1,1.28),(.6,1.56),(0,1.64)],34,'redmud',1.1,lambda a,t,R_,z:(R_*(1+.05*math.sin(a*3+1)+.03*math.sin(a*7)),z*(1+.05*math.sin(a*2)))); tess(m,.4); rough(m,.05,1.8,3); warp(m,lambda v:V((v.x,max(v.y,-1.22-.1*abs(v.x)),v.z)) if abs(v.x)<.85 and v.z<1.25 else v); fixn(m); boxuv(m,1.1); o=[T(m,.62,.5,.62)]
    o+=[xf(q,(0,-1.36,0)) for q in door_(.56,.46,(.42,.62,.95))]
    # roots, over the door like eyebrows, and down both sides
    for k,(a,b,c,d,w) in enumerate((((-1.75,-1.0,-.1),(-1.2,-1.4,.62),(-.55,-1.46,1.16),(.5,-1.34,1.5),.13),((1.8,-.9,-.1),(1.2,-1.42,.5),(.72,-1.44,1.06),(-.2,-1.36,1.42),.12),((-1.3,-1.5,-.1),(-.86,-1.56,.3),(-.72,-1.44,.8),(-.9,-1.1,1.3),.085),((1.25,-1.6,-.1),(.8,-1.6,.26),(.68,-1.46,.66),(1.0,-1.1,1.2),.08),((-1.9,.4,-.1),(-1.5,.2,.7),(-.8,-.1,1.42),(.2,.2,1.7),.11),((1.7,.9,-.1),(1.3,.6,.8),(.6,.2,1.52),(-.3,-.2,1.68),.1))):
        o.append(T(tube([a,b,c,d],[w,w*1.1,w*.8,w*.3],9,24,'bark',.7,mod=lambda q,t,k=k:1+.14*math.sin(q*3+t*18+k)),.86,.74,.8))
    # a step, a scraper, two very small boots, a chimney, and what the milkman has been told
    o+=[bx('handstone',(0,-1.72,.03),(.9,.46,.12),ts=.6,bv=.03,c=ST),bx('handstone',(.05,-2.05,-.02),(1.1,.34,.1),ts=.6,bv=.03,c=ST,sd=4),T(tube([(.62,-1.8,-.05),(.62,-1.8,.17),(.62,-1.8,.17),(.86,-1.8,.17),(.86,-1.8,-.05)],[.014]*5,6,14,'iron',.2),*IR),T(box('iron',(.74,-1.8,.1),(.24,.012,.05),ts=.2),*IR)]
    for s in(-1,1): o.append(T(blob([caps((-.72+s*.07,-1.66,.04),(-.72+s*.075,-1.8,.032),.036,.042),caps((-.72+s*.07,-1.655,.05),(-.715+s*.07,-1.65,.17),.036,.04)],.012,160,'velvet',.2,1),.5,.3,.26))
    o+=bottle_(-.42,-1.78,.09)+bottle_(-.3,-1.7,.09)+note_(-.36,-1.84,.22,.1,1.0)+note_(-.02,-1.42,.5,-.08,1.25,5)
    o+=[T(lathe([(.14,1.45),(.13,1.98),(.17,2.0),(.17,2.06),(.1,2.07),(.09,1.9)],14,'brick',.4),.7,.6,.72),T(lathe([(.2,2.2),(.1,2.3),(0,2.33)],12,'copper',.2),.8,.9,1.1)]+[xf(T(tube([(.15*math.cos(a),.15*math.sin(a),2.04),(.17*math.cos(a),.17*math.sin(a),2.22)],[.008]*2,4,2,'iron',.2),*IR),(0,0,0)) for a in(.5,2.6,4.7)]; o[-5:]=[xf(q,(.62,.2,-.14)) for q in o[-5:]]
    # a lamp on a hook, gone out
    o+=[T(tube([(-.72,-1.46,1.0),(-.82,-1.62,1.1),(-.86,-1.74,1.02)],[.016,.014,.01],6,10,'iron',.2),*IR),T(lathe([(.0,.95),(.05,.93),(.06,.9),(.04,.88),(.055,.76),(.06,.75),(.0,.74)],10,'brass',.1),1,.9,.7)]; xf(o[-1],(-.86,-1.74,0))
    o+=icicles(-.55,.55,-1.5,1.16,7,.16,4); return o
def zzz_(p,s,L): # a nightcap with somebody in it
    e=V(p); return [T(tube([e,e+V((.0,.02,.05))*s,e+V((.05,.05,.1))*s,e+V((.13,.04,.07))*s],[.062*s,.056*s,.034*s,.008*s],10,14,'knit',.06),*L),T(tube([tuple(e+V((.064*s*math.cos(a),.064*s*math.sin(a),-.002))) for a in [i*2*pi/14 for i in range(15)]],[.013*s]*15,5,mat='knit',ts=.05,raw=True),1.4,1.35,1.2),T(rough(prim('ico','hair',tuple(e+V((.142,.04,.064))*s),(.045*s,)*3,ts=.05,sub=2),.004,40,2),1.4,1.35,1.2)]
@p9(aod=.34,floor=.32,rays=26)
def ds_burrow2(): # and this one never got as far as a door
    o=[]; r=random.Random(2); st=lathe([(1.15,-.1),(.95,.2),(.82,.7),(.78,1.15),(.84,1.5)],30,'bark',.9,lambda a,t,R_,z:(R_*(1+.1*math.sin(a*5+t*3)+.05*math.sin(a*11)),z*(1+.1*math.sin(a*3)*t)),arc=(.62,2*pi-.62)); o.append(T(st,.86,.74,.8)); back=lathe([(.86,-.05),(.72,.5),(.66,1.4)],24,'beam',.6,lambda a,t,R_,z:(R_*(1+.05*math.sin(a*6)),z),arc=(.6,2*pi-.6),face='in'); o.append(T(back,.4,.27,.26))
    for s in(-1,1): o.append(T(tube([(s*.95,-1.0,-.1),(s*.62,-.82,.35),(s*.52,-.72,.9),(s*.2,-.66,1.38),(0,-.62,1.44)],[.14,.12,.1,.09,.08],9,20,'bark',.7,mod=lambda q,t:1+.13*math.sin(q*3+t*17)),.9,.78,.84))
    o.append(T(lathe([(.8,1.46),(.5,1.52),(0,1.5)],24,'beam',.5),.9,.72,.6)); o.append(T(lathe([(0,-.0),(.7,.0)],20,'straw',.4,face='up'),.8,.62,.4)); xf(o[-1],(0,-.15,.03))
    # the nest: bracken, a stocking, and most of a quilt
    for i in range(34): a=r.uniform(0,6.28); R_=.36+.07*r.random(); z=.06+.16*r.random(); b=a+r.uniform(.5,1.1); o.append(T(tube([(R_*math.cos(a),-.2+R_*math.sin(a),z),((R_+.05)*math.cos((a+b)/2),-.2+(R_+.05)*math.sin((a+b)/2),z+.05),(R_*math.cos(b),-.2+R_*math.sin(b),z+.02)],[.012,.016,.006],4,5,'straw' if i%3 else 'leaf',.1,.5),*((1.1,.85,.5) if i%3 else (.8,.55,.3))))
    bl=blob([sph((0,-.2,.12),.3,(1.05,1.0,.55)),sph((.1,-.3,.2),.16,(1.2,.9,.7))],.03,700,'quilt',.32,2,noise_=.012,nf=6); o.append(T(bl,1.0,.95,1.1))
    # her. A dormouse, on her side, with her tail over her nose
    F=(1.0,.62,.34); h=V((-.1,-.36,.3)); S=[sph(tuple(h),.105,(1.0,1.05,.92)),caps(tuple(h+V((-.02,-.07,-.01))),tuple(h+V((-.03,-.14,-.025))),.05,.026),sph(tuple(h+V((.14,.1,-.02))),.13,(1.2,1,.8))]; o.append(T(blob(S,.014,900,'hair',.14,2,noise_=.003,nf=24),*F))
    for s in(-1,1): e=h+V((s*.075,.02,.075)); o.append(T(prim('sph','skin',tuple(e),(.07,.022,.075),(.2,s*.5,0),.1,seg=12),.95,.6,.56)); o.append(T(tube([tuple(h+V((s*.052-.02,-.082,.022))),tuple(h+V((s*.066-.02,-.074,.012))),tuple(h+V((s*.078-.02,-.06,.02)))],[.0045]*3,4,6,'velvet',.05),.08,.05,.08))
    o.append(prim('sph','eye_dark',tuple(h+V((-.032,-.165,-.022))),(.018,.014,.014),ts=.1,seg=8)); o.append(T(tube([(.22,-.3,.26),(.12,-.46,.24),(-.06,-.52,.25),(-.2,-.44,.27),(-.22,-.36,.3)],[.03,.05,.055,.05,.02],8,20,'hair',.12),.95,.58,.32)); o+=zzz_(tuple(h+V((.02,.02,.085))),1.15,(.95,.18,.2))
    # an alarm clock, and what it is set for; a candle; a saucer for the first one up
    c=(.46,-.42,.13); o+=[T(prim('cyl','brass',c,(.2,.2,.09),(pi/2,0,.35),.1,seg=22),1.1,.95,.65),T(prim('cyl','porcelain',(c[0]-.016,c[1]-.045,c[2]),(.17,.17,.01),(pi/2,0,.35),.1,seg=22),1.2,1.2,1.1)]+[T(prim('sph','brass',(c[0]+s*.062,c[1]+s*.02,c[2]+.115),(.075,.075,.06),ts=.1,seg=10),1.1,.95,.65) for s in(-1,1)]+[T(box('velvet',(c[0]-.018,c[1]-.054,c[2]+.03),(.008,.004,.06),(0,.3,.35),ts=.1,bv=0),.1,.08,.12),T(box('velvet',(c[0]-.0,c[1]-.05,c[2]),(.045,.004,.008),(0,.3,.35),ts=.1,bv=0),.1,.08,.12)]
    o+=[T(lathe([(0,0),(.05,.0),(.075,.018),(.072,.022),(.045,.008),(0,.008)],16,'porcelain',.1),1.1,1.1,1.1),T(lathe([(.018,.0),(.018,.06),(.01,.066),(0,.062)],10,'wax',.1),1.1,1.02,.8)]; xf(o[-1],(-.44,-.5,.05)); xf(o[-2],(-.44,-.5,.04)); o+=note_(.0,-.79,1.12,.12,1.3,3); return o
# ---------------------------------------------------------------- Winter Quarters
def cone_(x,y,z,r,h,c=(.3,.36,.66),seg=10,mat='shingle',ts=1.6): return T(xf(lathe([(r*1.16,-.02*h),(r*1.08,.03*h),(r*.62,.42*h),(r*.26,.78*h),(.02,h)],seg,mat,ts),(x,y,z)),*c)
def tow_(x,y,z0,z1,r,roof,seg=10,win=((.0,.5),),mat='wall',c=STD,fl=1.14,ts=2.4,wr=.12,wh=.5,wm='win_red'):
    o=[T(xf(lathe([(r*1.1,z0),(r*1.0,z0+(z1-z0)*.08),(r*.96,z1-r*.9),(r*fl,z1-r*.35),(r*fl,z1)],seg,mat,ts),(x,y,0)),*c)]
    if roof: o.append(cone_(x,y,z1,r*fl,roof,seg=seg))
    else: o+=[T(box(mat,(x+r*fl*.92*math.cos(a),y+r*fl*.92*math.sin(a),z1+r*.16),(r*.34,r*.42,r*.42),(0,0,a),ts=ts,bv=0),*c) for a in [i*2*pi/7 for i in range(7)]]
    for a,k in win: z=z0+(z1-z0)*k; q=r*1.0; d=V((math.sin(a),-math.cos(a),0)); o.append(xf(prim('cyl',wm,(0,0,0),(wr*2,wr*2,.06),(pi/2,0,0),.3,seg=8),(x+d.x*q,y+d.y*q,z),(0,0,a),(1,1,wh/wr/2)))
    return o
@p9(aod=9,ground=False,floor=.24,rays=30,cut=0)
def ds_quarters(): # somebody very large was asked to hold it for a minute. Fifty metres, wrist to fingertip. Front is -Y
    S=[sph((0,3,2),12,(1.25,.85,.62)),sph((-9,-1,1),7,(1,.9,.8)),sph((9,0,1),7,(1,.9,.8)),caps((0,3,-14),(0,3,0),12.5,11),sph((0,-5,-1),8,(1.2,.8,.7))]; pm=blob(S,.75,3600,'handstone',4.5,3,noise_=.5,nf=.24); sharp(pm,50); o=[T(pm,*ST)]
    F=[((-13,5,4),[(-16.5,5,15),(-15.5,3.4,25),(-11.0,-.5,30.5)],3.2),((-5.6,8,6),[(-7.4,9.4,19),(-6.9,7.6,31),(-4.6,3.2,37.8)],3.4),((3.8,8,6),[(4.8,9.8,19.5),(5.2,7.8,32),(3.6,2.8,39)],3.4),((11.6,6,5),[(14.6,6.6,16),(15.2,4.6,26.5),(11.6,.4,33)],3.0),((15,-2,1),[(20.5,-4,8.5),(21.6,-6,16),(17.4,-7.6,22)],3.3)]
    for i,(a,L,r) in enumerate(F):
        P=[V(a)]+[V(q) for q in L]; S=[]
        for k in range(3): r0=r*(1-.14*k); r1=r*(1-.14*(k+1)); m=P[k].lerp(P[k+1],.5); S+=[caps(tuple(P[k]),tuple(m),r0,r0*.84),caps(tuple(m),tuple(P[k+1]),r0*.84,r1*.98),sph(tuple(P[k+1]+V((0,.4,0))),r1*1.12)]
        f=blob(S,.52,1500,'handstone',4,2,noise_=.24,nf=.4,seed=i); o.append(T(f,*ST)); e=(P[3]-P[2]).normalized(); q=prim('sph','handstone',tuple(P[3]+e*r*.34+V((0,r*.34,.2))),(r*1.0,r*.42,r*1.5),tuple(e.to_track_quat('Z','Y').to_euler()),3,seg=10); o.append(T(q,.95,1.0,1.25))
        for k in(1,2): o+=[T(tube([tuple(P[k]+V((-r*.7,-r*.46,j*.6))),tuple(P[k]+V((0,-r*.9,j*.62-.2))),tuple(P[k]+V((r*.7,-r*.46,j*.6)))],[.12,.3,.12],5,7,'handstone',3),*STD) for j in(-1,0,1)]
    # the hill it has got hold of, and the castle on that
    h=blob([sph((0,-1,8),8.6,(1.25,.95,.62)),sph((-5,-2,8),5,(1,1,.6)),sph((6,-1,8),5.4,(1,1,.62))],.6,1300,'rock',4,2,noise_=.5,nf=.5,seed=4); o.append(T(h,.55,.62,1.0)); z=11.6; W=lambda *a:a
    o+=[T(rough(box('wall',(0,-1.0,z+2.6),(9.2,6.4,6.4),ts=3,bv=.1),.05,1,1),*STD),T(box('wall',(0,-.6,z+7.0),(6.2,4.4,4.2),ts=3,bv=.08),*STD)]
    for (x,y,z1,r,rf,w) in ((0,-.6,z+13.2,1.7,6.6,((0,.62),(0,.8),(.9,.7),(-.9,.7))),(-3.4,-3.4,z+8.4,1.15,5.2,((0,.45),(0,.72))),(3.4,-3.4,z+9.2,1.15,5.4,((0,.5),(0,.76))),(-5.4,-1.2,z+6.0,1.35,4.6,((0,.6),(-.7,.6))),(5.6,-1.0,z+6.8,1.35,5.0,((0,.6),(.7,.66))),(-1.7,-4.4,z+5.4,.8,3.8,((0,.66),)),(1.8,-4.4,z+5.8,.8,3.9,((0,.66),)),(-7.4,-2.8,z+2.8,1.0,3.4,((0,.62),)),(7.6,-2.4,z+3.6,1.0,3.6,((0,.62),)),(-2.6,1.8,z+10.6,1.0,5.0,((-.3,.8),)),(2.9,1.8,z+11.6,.95,5.4,((.3,.8),))): o+=tow_(x,y,z-2.6,z1,r,rf,9,w,ts=2.2,wr=.24,wh=.95)
    for x,zz in((-2.6,z+3.2),(-1.3,z+3.6),(1.3,z+3.6),(2.6,z+3.2),(-1.5,z+7.2),(0,z+7.6),(1.5,z+7.2)): o.append(xf(prim('cyl','win_red',(0,0,0),(.44,.44,.1),(pi/2,0,0),.3,seg=8),(x,-4.22 if zz<z+5 else -2.82,zz),(0,0,0),(1,1,2.2)))
    o.append(xf(prim('cyl','eye_dark',(0,0,0),(1.7,1.7,.1),(pi/2,0,0),.3,seg=12),(0,-4.23,z+.9),(0,0,0),(1,1,1.5)))
    for i in range(11): x=-8.6+1.72*i; o.append(T(box('handstone',(x,-5.0-.5*math.cos(x*.2),z-.8+.35),(1.0,.8,1.0),ts=2,bv=0),*STD))
    o.append(T(box('wall',(0,-4.9,z-1.9),(18.0,1.2,2.2),ts=3,bv=.05),*STD)); 
    for i in range(12): a=-7.5+1.35*i; L=1.5+2.4*abs(math.sin(i*1.7)); o.append(T(tube([(a,-6.4-.5*math.cos(a*.2),6.2),(a,-6.5,6.2-L*.5),(a,-6.5,6.2-L)],[.26,.16,.02],5,4,'ice',2),1,1,1))
    return o
@p9(aod=2.2,floor=.28,rays=26,cut=1.4)
def ds_qgate(): # it opens inwards. 14 across, 4.6 clear, the arch is 6 at the point. Front is -Y
    r=random.Random(6); o=[]; H=10.6
    for s in(-1,1):
        x=s*4.7; b=box('wall',(x,0,H/2),(4.2,4.0,H),ts=2.5,bv=.06); tess(b,.9); rough(b,.04,1.1,s+3); sharp(b,40); o.append(T(b,*STD)); o.append(T(rough(box('handstone',(x,0,.5),(4.8,4.6,1.0),ts=2,bv=.12),.04,1.4,s),*ST))
        for q in((-2.1,-2.0),(2.1,-2.0)): o.append(T(box('handstone',(x+q[0],q[1],H/2-.2),(.62,.62,H-.4),ts=1.6,bv=.06),*ST)) # buttresses, a little lighter
        # a table of corbels, the parapet they carry, and what you put your bow through
        for i in range(6): o.append(T(box('handstone',(x-2.05+.82*i,-2.24,H-.42),(.34,.62,.72),(.0,0,0),ts=1,bv=.05),*ST)); o.append(T(box('handstone',(x+s*2.36,-1.7+.7*i,H-.42),(.62,.34,.72),ts=1,bv=.05),*ST))
        o.append(T(box('handstone',(x,0,H+.24),(5.3,5.0,.6),ts=2,bv=.05),*ST)); o.append(T(lathe([(0,0),(3.5,0)],4,'flag',2,face='up'),*ST)); xf(o[-1],(x,0,H+.56),(0,0,pi/4),(1,.94,1))
        for i in range(4):
            for y in(-2.32,2.32): o.append(T(box('wall',(x-1.98+1.32*i,y,H+1.05),(.82,.42,1.05),(0,0,r.uniform(-.02,.02)),ts=2.5,bv=.05),*ST)); o.append(T(box('handstone',(x-1.98+1.32*i,y,H+1.62),(.94,.54,.14),ts=1.4,bv=.03),*ST))
            for q in(-2.46,2.46): 
                if i in(1,2): o.append(T(box('handstone',(x+q,-1.98+1.32*i,H+1.05),(.42,.82,1.05),ts=1.4,bv=.05),*STD))
        for zz,w in((3.4,.13),(6.8,.15)): o+=[T(tube([(x-.32,-2.03,zz-.75),(x-.32,-2.03,zz+.4),(x,-2.05,zz+.95),(x+.32,-2.03,zz+.4),(x+.32,-2.03,zz-.75),(x-.32,-2.03,zz-.75)],[.09]*6,6,26,'handstone',.8),*ST),xf(prim('cyl','win_red',(0,0,0),(2*w,2*w,.05),(pi/2,0,0),.3,seg=8),(x,-2.02,zz),(0,0,0),(1,1,4.6)),T(box('iron',(x,-2.06,zz),(.03,.03,1.4),ts=.3),*IR),T(box('iron',(x,-2.06,zz+.1),(.5,.03,.03),ts=.3),*IR)]
        o+=tow_(x+s*1.5,-1.5,H+.5,H+4.3,.72,3.6,10,((0,.6),(s*1.2,.5)),ts=1.4,wr=.1,wh=.5)
        # chains, for a bridge that has been down since before there were chains
        P=[V((s*2.5,-2.1,6.4)).lerp(V((s*2.2,-6.2,.35)),t/22)+V((0,0,-.7*math.sin(pi*t/22))) for t in range(23)]
        for i in range(22): a,b_=P[i],P[i+1]; o.append(T(tube([a+(b_-a)*-.12,a+(b_-a)*1.12],[.075,.075],5,2,'iron',.3,.36 if i%2 else 2.2),*IR))
    # the arch between them: pointed, three orders of it, and a wall on top with a face on
    def arch(w,z0,h,n=22): c=w*.55; R_=w+c; k=h/math.sqrt(R_*R_-c*c); L=[]; am=math.acos(c/R_); return [(w,0)]+[(R_*math.cos(am*i/n)-c,z0+k*R_*math.sin(am*i/n)) for i in range(n+1)]
    for w,h,y,rr in((2.3,3.0,-1.5,.2),(2.58,3.24,-1.75,.18),(2.9,3.5,-1.95,.2)):
        A=arch(w,2.9,h,10); L=[(x,y,z) for x,z in A]+[(-x,y,z) for x,z in A[::-1][1:]]; o.append(T(tube(L,[rr]*len(L),8,mat='handstone',ts=1,raw=True,cap=True),*ST))
    A=arch(2.3,2.9,3.0,9)[1:]; vs=[];fs=[]; top=8.6
    for y in(-1.7,1.7):
        for s in(1,-1):
            b0=len(vs)
            for x,z in A: vs+=[(s*x,y,z),(s*max(x,0) if x>.01 else 0,y,top)]
            n=len(A)
            for i in range(n-1): q=(b0+2*i,b0+2*i+1,b0+2*i+3,b0+2*i+2); fs.append(q)
    for s in(1,-1): # and the inside of it
        b0=len(vs)
        for x,z in [(2.3,0)]+A: vs+=[(s*x,-1.7,z),(s*x,1.7,z)]
        for i in range(len(A)): fs.append((b0+2*i,b0+2*i+1,b0+2*i+3,b0+2*i+2))
    w=mk('w',vs,fs,'wall'); fixn(w); boxuv(w,2.5)
    for p in w.data.polygons: pass
    bm=bmesh.new(); bm.from_mesh(w.data)
    for f in bm.faces:
        c=f.calc_center_median(); 
        if abs(c.y)>1.6: 
            if f.normal.y*c.y<0: f.normal_flip()
        elif f.normal.x*c.x>0 and abs(f.normal.x)>.2 or f.normal.z>0: f.normal_flip()
    bm.to_mesh(w.data); bm.free(); sharp(w,40); o.append(T(w,*STD))
    o.append(T(box('handstone',(0,0,top+.2),(5.4,3.9,.5),ts=2,bv=.05),*ST)); o+=[T(box('handstone',(-1.98+1.32*i,-1.72,top+.95),(.82,.42,1.0),ts=1.4,bv=.05),*STD) for i in range(4)]+[T(box('handstone',(-2.0+.8*i,-1.95,top-.32),(.32,.5,.6),ts=1,bv=.05),*ST) for i in range(6)]
    # his badge. Six points. No two of them agree
    for k in range(6):
        a=k*pi/3+pi/6; e=V((math.cos(a),0,math.sin(a))); c=V((0,-2.0,7.25)); L=.92+.06*math.sin(k*5); o.append(T(tube([tuple(c),tuple(c+e*L)],[.1,.035],6,4,'ice',.5),1,1,1))
        for t,l in((.42,.34),(.68,.26)):
            for s in(-1,1): b_=a+s*.95; o.append(T(tube([tuple(c+e*L*t),tuple(c+e*L*t+V((math.cos(b_),0,math.sin(b_)))*l)],[.05,.015],5,3,'ice',.5),1,1,1))
    o.append(T(tube([(1.22*math.cos(a),-1.9,7.25+1.22*math.sin(a)) for a in [i*2*pi/28 for i in range(29)]],[.1]*29,7,mat='iron',ts=.6,raw=True),*IR))
    o+=icicles(-2.2,2.2,-1.98,5.0,1,.01,1)+icicles(-6.9,-2.6,-2.55,H-.1,13,1.0,3,lo=.12)+icicles(2.6,6.9,-2.55,H-.1,13,1.0,8,lo=.12)+icicles(-2.4,2.4,-2.2,top-.05,10,.8,5,lo=.1)
    return o
@p9(aod=.8,ground=False,floor=.4,cut=0)
def ds_port(): # the portcullis. A good deal of it is ice. 4.5 wide, 5.9 high, spikes at 0
    o=[]
    for i in range(8): x=-1.98+.566*i; h=2.9+3.0*math.sqrt(max(0,1-(abs(x)/2.35)**1.7)); o.append(T(box('iron',(x,0,h/2+.24),(.1,.12,h-.1),ts=.5,bv=.012),*IR)); o.append(T(tube([(x,0,.34),(x,0,.16),(x,0,-.02)],[.075,.06,.004],4,3,'iron',.3),*IR))
    for j in range(8): z=.6+.62*j; w=2.2 if z<2.9 else 2.35*max(0,1-((z-2.9)/3.05)**1.7)**.6; o.append(T(box('iron',(0,-.03,z),(2*w,.07,.1),ts=.5,bv=.01),*IR)); o+=[T(prim('sph','iron',(-1.98+.566*i,-.075,z),(.1,.06,.1),ts=.2,seg=6),1.3,1.35,1.6) for i in range(8) if abs(-1.98+.566*i)<w]
    for j in range(1,8): z=.55+.62*j; w=(2.0 if z<2.9 else 2.2*max(0,1-((z-2.9)/3.05)**1.7)**.6); o+=icicles(-w,w,.02,z,7,.5,j,lo=.05) if w>.4 else []
    return o
@p9(aod=1.4,floor=.28,rays=22,cut=1.2)
def ds_rampart(): # six metres of it. 5.4 to the walk, front is -Y
    r=random.Random(2); b=box('wall',(0,0,2.7),(6.02,1.5,5.4),ts=2.4,bv=0); tess(b,.8); rough(b,.035,1.1,4); warp(b,lambda v:V((max(-3.0,min(3.0,v.x)),v.y,v.z))); sharp(b,40); o=[T(b,*STD),T(box('handstone',(0,-.12,.32),(6.0,1.9,.66),ts=2,bv=.0),*ST)]
    o+=[T(box('handstone',(-2.6+.866*i,-.92,4.92),(.32,.5,.6),ts=1,bv=.05),*ST) for i in range(7)]+[T(box('handstone',(0,-.5,5.42),(6.0,1.5,.34),ts=2,bv=0),*ST)]
    for i in range(4): x=-2.25+1.5*i; o+=[T(box('wall',(x,-1.02,6.1),(.92,.42,1.05),(0,0,r.uniform(-.02,.02)),ts=2.4,bv=.05),*ST),T(box('handstone',(x,-1.02,6.68),(1.04,.54,.14),ts=1.4,bv=.03),*ST)]
    for x in(-1.5,1.5): o+=[T(tube([(x-.2,-.77,2.1),(x-.2,-.77,3.1),(x,-.79,3.5),(x+.2,-.77,3.1),(x+.2,-.77,2.1),(x-.2,-.77,2.1)],[.06]*6,6,20,'handstone',.8),*ST),xf(prim('cyl','win_red',(0,0,0),(.2,.2,.05),(pi/2,0,0),.3,seg=8),(x,-.765,2.72),(0,0,0),(1,1,4.6))]
    o.append(T(rough(box('handstone',(0,-1.0,2.2),(.8,.9,4.4),ts=1.6,bv=.05),.04,1.4,2),*ST)); warp(o[-1],lambda v:V((v.x,v.y if v.y>-1.1 else v.y+.42*max(0,(v.z-1.6)/2.8),v.z))); o+=icicles(-2.9,2.9,-1.25,5.25,18,.9,4,lo=.1); return o
def willow_(o,cx,cy,z0,r0,n,L,seed,c=(.32,.52,.62)): # long green hair, frozen
    r=random.Random(seed)
    for i in range(n): a=i/n*6.283+r.uniform(-.2,.2); l=L*r.uniform(.45,1.0); q=r0*r.uniform(.9,1.2); d=V((math.cos(a),math.sin(a),0)); o.append(T(tube([V((cx,cy,z0+.25*r0))+d*q*.7,V((cx,cy,z0))+d*q*1.16,V((cx,cy,z0-l*.55))+d*q*1.28,V((cx,cy,z0-l))+d*q*1.22],[.05,.075,.05,.006],4,9,'moss',.7,.5),*[k*r.uniform(.75,1.15) for k in c]))
@p9(aod=1.6,floor=.3,rays=22,cut=0)
def ds_spire(): # far too thin for how tall it is. 26 high. It has got things growing down it
    o=tow_(0,0,-.2,15.6,1.55,0,14,(),ts=1.8,fl=1.22,c=STD); o=o[:1]; z=15.6
    o+=[T(lathe([(1.92,z-.2),(1.98,z),(1.9,z+.18),(1.62,z+.2),(1.62,z+2.2),(1.8,z+2.3),(1.8,z+2.5)],14,'handstone',1.6),*ST)]
    for i in range(7): a=i*2*pi/7+.2; d=V((math.sin(a),-math.cos(a),0)); o.append(xf(prim('cyl','win_red' if i%3 else 'win_amber',(0,0,0),(.44,.44,.06),(pi/2,0,0),.3,seg=8),(d.x*1.63,d.y*1.63,z+1.15),(0,0,a),(1,1,2.9))); o.append(T(tube([(d.x*1.66+d.y*-.3*s*-1,d.y*1.66+d.x*.3*s*-1*-1,z+.3) if 0 else tuple(d*1.7+V((-d.y,d.x,0))*s*.32+V((0,0,z+.35))) for s in(-1,)]+[tuple(d*1.7+V((-d.y,d.x,0))*-.32+V((0,0,z+1.5))),tuple(d*1.72+V((0,0,z+1.95))),tuple(d*1.7+V((-d.y,d.x,0))*.32+V((0,0,z+1.5))),tuple(d*1.7+V((-d.y,d.x,0))*.32+V((0,0,z+.35)))],[.06]*5,5,14,'handstone',.6),*ST))
    o.append(T(lathe([(2.2,z+2.44),(2.06,z+2.6),(1.2,z+5.0),(.55,z+7.8),(.16,z+10.6),(.02,z+11.2)],14,'shingle',1.5),.3,.38,.72)); o.append(T(tube([(0,0,z+11),(.05,0,z+12.6)],[.06,.012],5,3,'iron',.3),*IR)); o.append(T(prim('sph','iron',(0,0,z+11.5),(.34,.34,.3),ts=.3,seg=8),*IR))
    for zz in(3.6,7.4,11.4): o.append(T(lathe([(1.62,zz-.12),(1.74,zz),(1.62,zz+.12)],14,'handstone',1),*ST))
    for a,zz in((.25,5.4),(-.8,9.2),(1.2,12.6),(-.2,13.2),(2.6,6),(3.6,10.4)): d=V((math.sin(a),-math.cos(a),0)); o.append(xf(prim('cyl','win_red',(0,0,0),(.3,.3,.06),(pi/2,0,0),.3,seg=8),(d.x*1.53,d.y*1.53,zz),(0,0,a),(1,1,3.2)))
    willow_(o,0,0,z+.1,1.75,17,8.5,3); willow_(o,0,0,7.5,1.5,9,5.0,5); o+=[xf(q,(0,0,0)) for q in icicles(-1.6,1.6,-1.7,z-.2,8,1.2,2,lo=.15)]; return o
@p9(aod=.7,ground=False,floor=.4,cut=0)
def ds_bridge(): # three metres of a bad idea. Along Y, 2.7 wide. The stakes were straight when they went in
    r=random.Random(9); o=[]
    for i in range(10): w=2.75+r.uniform(-.2,.2); q=box('planks',(r.uniform(-.06,.06),-1.36+.302*i,r.uniform(-.015,.015)),(w,.27+r.uniform(-.02,.01),.085),(r.uniform(-.02,.02),r.uniform(-.018,.018),r.uniform(-.045,.045)),ts=.8,bv=.012); tess(q,.7); rough(q,.012,3,i); o.append(T(q,*[k*r.uniform(.72,1.05) for k in(.62,.7,.86)]))
    for i in range(10):
        for s in(-1,1): o.append(T(prim('sph','iron',(s*1.05,-1.36+.302*i,.05),(.04,.04,.02),ts=.1,seg=5),*IR))
    o+=[T(rough(box('beam',(s*1.0,0,-.16),(.2,3.02,.24),ts=.8,bv=0),.01,2,s),.42,.44,.6) for s in(-1,1)]
    for s in(-1,1):
        for y in(-1.15,.38): a=r.uniform(-.1,.12); h=1.35+r.uniform(-.25,.3); b=(s*1.36,y,-2.8); m_=(s*(1.42+a*.3),y+r.uniform(-.05,.05),-.1); t=(s*(1.5+a),y+r.uniform(-.1,.1),h); o.append(T(tube([b,m_,(t[0],t[1],t[2]-.32),t],[.13,.125,.12,.012],6,12,'beam',.7,mod=lambda q,u:1+.07*math.sin(q*3+u*9)),.62,.68,.86))
    return o
@p9(aod=.5,floor=.3,rays=24)
def ds_sentry(): # room for one, if he keeps his arms in
    o=[]; 
    for s in(-1,1):
        for i in range(5): o.append(T(box('planks',(s*.6,-.46+.23*i,1.12),(.07,.22,2.24),ts=.7,bv=.01),*((1.5,.24,.24) if (i%2==0) else (1.5,1.45,1.5))))
    for i in range(6): o.append(T(box('planks',(-.5+.2*i,.56,1.12),(.19,.06,2.24),ts=.7,bv=.01),*((1.5,.24,.24) if (i%2==0) else (1.5,1.45,1.5))))
    for s in(-1,1): o.append(T(box('beam',(s*.58,-.6,1.14),(.12,.12,2.28),ts=.5,bv=.02),.7,.62,.72))
    o+=[T(box('beam',(0,-.6,2.12),(1.1,.1,.34),ts=.5,bv=.02),1.4,1.36,1.42),T(box('planks',(0,0,.05),(1.3,1.24,.12),ts=.6,bv=.02),.6,.55,.66),T(lathe([(1.12,2.2),(1.06,2.3),(.62,2.75),(.12,3.2),(0,3.24)],4,'shingle',.8),.34,.4,.72),T(prim('sph','brass',(0,0,3.3),(.16,.16,.18),ts=.1,seg=10),1.1,.95,.7)]; xf(o[-2],(0,0,0),(0,0,pi/4))
    o+=[T(tube([(.68,-.5,1.7),(.86,-.6,1.82),(.9,-.72,1.72)],[.018,.016,.012],6,8,'iron',.2),*IR),T(lathe([(0,.0),(.075,.0),(.085,.03),(.085,.04),(.03,.05)],10,'iron',.1),*IR),prim('sph','glow_violet',(.9,-.72,1.52),(.12,.12,.17),ts=.1,seg=10),T(lathe([(.09,.21),(.085,.24),(.03,.3),(0,.31)],10,'iron',.1),*IR)]; xf(o[-3],(.9,-.72,1.39)); xf(o[-1],(.9,-.72,1.39)); o+=icicles(-.7,.7,-.78,2.24,8,.26,2)+note_(.0,.52,1.35,.03,1.8,5); return o
@p9(aod=.3,floor=.35,cut=0)
def ds_drum(): # nobody has the heart
    o=[T(lathe([(.33,.08),(.34,.1),(.34,.5),(.33,.52)],28,'planks',.4),1.5,.26,.26)]+[T(lathe([(.33,z-.035),(.36,z-.03),(.365,z+.03),(.33,z+.035)],28,'brass',.3),1.1,.95,.7) for z in(.09,.51)]+[T(lathe([(0,.535),(.33,.535)],24,'paper',.4,face='up'),1.4,1.35,1.2),T(lathe([(0,.06),(.33,.06)],24,'paper',.4,face='down'),1.2,1.1,1)]
    o+=[T(tube([(.348*math.sin(a),-.348*math.cos(a),.12 if i%2 else .48) for i,a in enumerate([k*2*pi/20 for k in range(21)])],[.009]*21,4,mat='straw',ts=.1,raw=True),1.4,1.35,1.2)]+[T(lathe([(.345,.27),(.348,.34)],28,'cloth',.3),.4,.5,1.4)]
    for s,a in((-1,.5),(1,-.3)): e=V((math.sin(a),math.cos(a),0)); c=V((s*.05,0,.556)); o+=[T(tube([c-e*.2,c+e*.17],[.013,.009],6,3,'beam',.2),1,.8,.6),T(prim('sph','beam',tuple(c+e*.19),(.035,.035,.03),ts=.1,seg=8),1,.8,.6)]
    return o
@p9(aod=.5,floor=.3,cut=0)
def ds_cannon(): # it fires the one thing they have got plenty of. Muzzle at -Y
    a=.3; o=[T(lathe([(0,-.86),(.1,-.86),(.13,-.8),(.1,-.72),(.26,-.66),(.29,-.6),(.27,-.3),(.29,-.27),(.27,-.24),(.24,.5),(.27,.53),(.24,.56),(.22,1.0),(.29,1.08),(.29,1.16),(.2,1.17),(.19,.9),(0,.88)],22,'iron',.6),*IR)]; xf(o[0],(0,0,.86),(pi/2-a,0,0)); o+=[T(tube([(-.42,0,.86),(.42,0,.86)],[.07,.07],8,2,'iron',.3),*IR)]
    for s in(-1,1): o+=[xf(q,(s*.5,0,.56)) for q in wheel_(.5,.05,10,(.85,.55,.45),.12,20)]; o.append(T(tube([(s*.3,-.3,.62),(s*.32,.1,.8),(s*.24,1.0,.3),(s*.14,1.7,.08)],[.085,.1,.085,.07],4,12,'beam',.5),*OAK))
    o+=[T(box('beam',(0,1.62,.12),(.4,.2,.14),ts=.4,bv=.02),*OAK)]+[xf(q,(.86+x,.5+y,.1+z)) for x,y,z in((0,0,0),(.2,.02,0),(.1,.18,0),(.1,.07,.16)) for q in snowball_((0,0,0),.11,2,90,.98,int(9+x*30),2)]; return o
@p9(aod=.8,floor=.35,cut=0)
def ds_flagp(): # nine metres, and it only ever blows one way
    o=[T(tube([(0,0,-.2),(.02,0,4.5),(0,0,9)],[.09,.07,.045],10,8,'planks',.7),.8,.84,1.05),T(prim('sph','brass',(0,0,9.08),(.2,.2,.2),ts=.2,seg=12),1.1,.95,.7),T(lathe([(.42,0),(.4,.24),(.3,.3),(.12,.34)],10,'handstone',.6),*ST)]
    f=blanket(lambda x,y:(x,.24*math.sin(x*2.2-.4)*x*.42+.05*math.sin(y*4+x*3)*x*.4,y-.09*x*x*.4),.05,2.9,6.6,8.8,18,10,'cloth',.8,(.3,.4,1.15),.012); o.append(f)
    for k in range(6): a=k*pi/3+pi/6; e=V((math.cos(a),0,math.sin(a))); c=V((1.35,0,7.66)); fy=lambda x,y:.24*math.sin(x*2.2-.4)*x*.42+.05*math.sin(y*4+x*3)*x*.4; o+=[T(tube([(lambda q:(q.x,fy(q.x,q.z)+s*.016,q.z))(c+e*.62*t) for t in(0,.5,1)],[.05,.045,.03],4,4,'cloth',.3,.3),1.6,1.6,1.7) for s in(-1,1)]
    o.append(T(tube([(.1,-.05,.9),(.13,-.05,5),(.06,-.02,8.9)],[.009]*3,4,6,'straw',.1),1.2,1.1,.9)); return o
@p9(aod=.35,floor=.32,cut=0)
def ds_rack(): # small arms
    o=[T(box('beam',(0,.12,.95),(2.3,.1,.12),ts=.6,bv=.02),*OAK),T(box('beam',(0,.0,.1),(2.3,.36,.12),ts=.6,bv=.02),*OAK)]+[T(box('beam',(s*1.12,.08,.6),(.12,.14,1.3),ts=.6,bv=.02),*OAK) for s in(-1,1)]; r=random.Random(4)
    for i in range(7):
        x=-.9+.3*i; a=r.uniform(-.04,.04); o.append(T(tube([(x,-.06,.16),(x+a,.03,.95),(x+a*1.6,.05,1.36)],[.018]*3,6,5,'beam',.3),.9,.7,.5)); t=V((x+a*1.6,.05,1.3)); o.append(T(lathe([(.02,0),(.045,.05),(.035,.12),(.075,.3),(.09,.52),(0,.54)],12,'straw',.2,lambda q,u,R_,z:(R_*(1+.12*math.sin(q*6)),z)),1.1,.82,.5)); xf(o[-1],tuple(t)); o+=[T(tube([tuple(t+V((.045*math.cos(q),.045*math.sin(q),z))) for q in [k*2*pi/8 for k in range(9)]],[.008]*9,4,mat='straw',ts=.05,raw=True),1.4,.4,.35) for z in(.07,.12)]
    return o
@p9(aod=.4,ground=False,floor=.34,cut=0)
def ds_hats(): # HATS OFF INDOORS. A wall of pegs, 3.2 wide, hung at 1.5
    o=[T(box('planks',(0,.03,0),(3.2,.06,.26),ts=.6,bv=.015),*OAK)]; K=['bucket','top','cosy','bucket','cosy','top','bucket']
    for i,k in enumerate(K):
        x=-1.35+.45*i; o.append(T(tube([(x,0,.0),(x,-.1,.0),(x,-.14,.05)],[.02,.018,.022],6,6,'beam',.2),*OAK)); L=till_hat(RH*1.05,k)
        for q in L: xf(q,(x,-.13,-.08+.02*(i%3)),(.34,.08*math.sin(i*4),0))
        o+=L
    for i in range(7): o.append(T(box('brass',(-1.35+.45*i,-.005,.085),(.13,.008,.04),ts=.1,bv=.002),1.1,.95,.7))
    return o
@p9(aod=.5,floor=.3)
def ds_mess(): # dinner is snow. It is quite good snow. 3.6 long on X, and a bench each side
    r=random.Random(3); o=[T(box('planks',(0,-.3+.2*i,.78),(3.6,.19,.07),(0,r.uniform(-.004,.004),0),ts=.9,bv=.012),*[k*r.uniform(.8,1) for k in OAK]) for i in range(4)]
    for s in(-1,1): o+=[T(tube([(s*1.4,-.38,0),(s*1.4,.34,.74)],[.05,.05],6,3,'beam',.5),*OAK),T(tube([(s*1.4,.38,0),(s*1.4,-.34,.74)],[.05,.05],6,3,'beam',.5),*OAK),T(box('planks',(0,s*.84,.42),(3.5,.28,.06),ts=.9,bv=.012),*OAK)]+[T(box('beam',(q*1.4,s*.84,.2),(.09,.24,.4),ts=.5,bv=.01),*OAK) for q in(-1,1)]
    o.append(T(box('beam',(0,0,.36),(2.8,.08,.1),ts=.5),*OAK))
    for i in range(4):
        for s in(-1,1):
            x=-1.3+.86*i+r.uniform(-.06,.06); y=s*.23; p=lathe([(0,.0),(.1,.0),(.15,.026),(.156,.03),(.15,.034),(.1,.008),(0,.008)],18,'porcelain',.2); o.append(T(xf(p,(x,y,.815)),1.05,1.08,1.2)); 
            if (i*2+s)%5: o.append(T(xf(blob([sph((0,0,.03),.075,(1.1,1,.6)),sph((.04,.02,.05),.04)],.014,120,'snow',.3,1),(x,y,.82)),*SNOW))
            o.append(T(tube([(x+.2,y-.06,.822),(x+.2,y+.09,.824)],[.006,.004],4,3,'iron',.1),1.4,1.45,1.7)); o+=[xf(q,(x-.22,y+.1*s,.815)) for q in [T(lathe([(.0,.0),(.045,.0),(.05,.02),(.05,.09),(.045,.092),(.042,.02),(0,.015)],14,'porcelain',.2),1.05,1.08,1.2),T(tube([(.048,0,.075),(.08,0,.07),(.078,0,.03),(.048,0,.02)],[.007]*4,5,9,'porcelain',.1),.5,.6,1.2)]]
    o+=[xf(q,(1.55,.05,.815)) for q in [T(lathe([(0,0),(.12,0),(.13,.03),(.12,.2),(.14,.22),(.13,.225),(.11,.2),(.11,.04),(0,.03)],18,'iron',.3),*IR),T(blob([sph((0,0,.2),.11,(1,1,.6)),sph((.03,.02,.26),.06)],.02,140,'snow',.3,1),*SNOW),T(tube([(.05,.03,.22),(.14,.09,.42)],[.012,.01],5,3,'beam',.2),*OAK)]]; return o
@p9(aod=.5,floor=.32,cut=.7)
def ds_icebox(): # what they have got instead of a fire. You draw your chair up to it
    o=[]; q=blob([sph((0,0,.62),1,(.62,.5,.42)),sph((.1,0,.92),.5,(.9,.8,.6)),sph((-.2,.05,.4),.5,(1,.9,.7))],.07,520,'ice',.7,1,noise_=.05,nf=2.4); sharp(q,24); o.append(q); o.append(prim('sph','glow_ice',(0,0,.62),(.5,.42,.5),ts=.1,seg=10))
    for a in range(10): t=a*pi/5; x,y=.82*math.cos(t),.7*math.sin(t); o.append(T(tube([(x,y,.06),(x*1.04,y*1.04,.5),(x*.98,y*.98,.86)],[.026]*3,6,5,'iron',.3),*IR))
    for z in(.22,.84): o.append(T(tube([(.83*math.cos(a),.71*math.sin(a),z) for a in [k*2*pi/26 for k in range(27)]],[.034]*27,6,mat='iron',ts=.3,raw=True),*IR))
    o+=[T(lathe([(0,.0),(1.02,.0),(1.02,.07),(.9,.1),(0,.1)],20,'handstone',.7),*ST)]+[ice_((.4*math.cos(a),.34*math.sin(a),1.12),(.62*math.cos(a),.5*math.sin(a),1.5+.2*math.sin(a*3)),.07) for a in(.2,1.5,2.7,4.0,5.2)]+icicles(-.8,.8,-.72,.82,9,.26,2); return o
@p9(aod=.7,floor=.28)
def ds_alcove(): # yours. It has got your number on. 1.9 wide, 2.9 high, front at y=0
    o=[]; P=[(-.72,0,0),(-.72,0,1.6),(-.5,0,2.2),(0,0,2.55),(.5,0,2.2),(.72,0,1.6),(.72,0,0)]; o.append(T(tube(P,[.15]*7,8,30,'handstone',.7),*ST)); o.append(T(tube([(x*1.24,.06,z*1.06) for x,y,z in P],[.12]*7,8,30,'handstone',.7),*STD))
    w=mk('b',[(-1.0,.78,0),(1.0,.78,0),(1.0,.78,2.8),(-1.0,.78,2.8)],[(0,1,2,3)],'handstone'); boxuv(w,1.4); flip(w) if w.data.polygons[0].normal.y>0 else 0; tess(w,.4); rough(w,.03,2,2); o.append(T(w,.3,.34,.6))
    for s in(-1,1): q=box('handstone',(s*.95,.4,1.35),(.42,.86,2.7),ts=1.4,bv=.03); o.append(T(rough(q,.02,2,s),*STD))
    o+=[T(rough(box('handstone',(0,.4,2.86),(2.32,.9,.36),ts=1.4,bv=.04),.02,2,5),*ST),T(box('handstone',(0,.36,.04),(1.5,.95,.1),ts=1,bv=.02),*ST),T(box('brass',(0,-.17,2.3-.1),(.46,.02,.16),ts=.2,bv=.006),1.1,.95,.7)]+[T(box('velvet',(-.13+.09*i,-.183,2.2),(.05,.004,.07),ts=.1,bv=0),.1,.08,.12) for i in range(4)]+icicles(-.6,.6,-.02,2.36,6,.24,6); return o
@p9(aod=.4,floor=.34,cut=0)
def ds_chair(): # for sitting at the ice in. They have not worked out sitting
    o=[T(box('planks',(0,0,.44),(.46,.44,.05),ts=.4,bv=.01),*OAK)]+[T(tube([(x*.19,y*.18,.42),(x*.22,y*.21,0)],[.024,.02],6,3,'beam',.3),*OAK) for x in(-1,1) for y in(-1,1)]+[T(tube([(x*.19,.2,.44),(x*.2,.25,.98)],[.022,.018],6,4,'beam',.3),*OAK) for x in(-1,1)]+[T(box('planks',(0,.232+.012*i,.66+.14*i),(.42,.02,.08),(-.1,0,0),ts=.3,bv=.005),*OAK) for i in range(3)]; return o
@p9(aod=.2,ground=False,floor=.55,cut=0)
def ds_spread(): # her coat, held open as far as it goes, with somebody else in mind. Hands at (+-.5,0,.8)
    def f(u,v,off): # u -1..1 along, v 0 top .. 1 hem
        a=abs(u); x=u*(.53+.05*v+.04*math.sin(v*3)); z=.8-.035*(1-a)**2+.05*a*(1-v)-v*(.60-.13*a**2.2)+.018*v*math.cos(u*9.4); y=.055*(1-a*a)+.05*v*(1-a*.5)+.03*v*math.sin(u*13+.6)+off; return (x,y,z)
    o=[]
    for mat_,off,c,fl in(('quilt',0,(1.05,1.0,1.1),0),('cloth',-.012,(1.3,.35,.3),1)):
        n,m=36,12; vs=[f(-1+2*i/n,j/m,off) for j in range(m+1) for i in range(n+1)]; uv=[(i/n*2.6,j/m*1.4) for j in range(m+1) for i in range(n+1)]; fs=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]; q=mk('c',vs,fs,mat_,uv); q.data.update(); k=sum(p_.normal.y*p_.area for p_ in q.data.polygons)
        if (k<0)!=(fl==1): flip(q)
        o.append(T(q,*c))
    o.append(T(tube([f(-1+2*i/30,0,-.006) for i in range(31)],[.02]*31,6,mat='hair',ts=.1,raw=True),1.2,1.15,1.1)); o.append(T(tube([f(-1+2*i/30,1,-.006) for i in range(31)],[.012]*31,5,mat='cloth',ts=.1,raw=True),1.4,1.0,.3)); return o
@p9(aod=.5,floor=.32,cut=0)
def ds_coatpost(): # SPARE. Sign for it. 2.2 high, front is -Y
    CO=(.5,.52,.72); o=[T(tube([(0,.12,-.2),(.02,.12,1.1),(0,.12,2.0)],[.075,.065,.06],9,12,'beam',.4,mod=lambda q,t:1+.06*math.sin(q*3+t*11)),*OAK),T(box('beam',(0,.08,1.52),(.86,.09,.09),ts=.4,bv=.015),*OAK)]
    o.append(T(lathe([(.33,.28),(.36,.36),(.33,.7),(.29,1.0),(.27,1.24),(.3,1.4),(.22,1.52),(.1,1.6)],36,'velvet',.55,lambda a,t,r,z:((r*(1+.09*math.sin(a*8+z*2)*(1-t)))*math.sin(a),-(r*(1+.09*math.sin(a*8+z*2)*(1-t)))*math.cos(a)*.62-.05,z+(.03*math.sin(a*3) if t<.1 else 0))),*CO))
    for s in(-1,1): o+=[T(tube([(s*.3,-.05,1.46),(s*.42,-.07,1.2),(s*.4,-.12,.92),(s*.38,-.12,.72)],[.1,.095,.1,.1],11,16,'velvet',.4,.8,mod=lambda q,t:1+.07*math.sin(q*3+t*17)),*CO),T(tube([(s*.385,-.12,.8),(s*.38,-.12,.7)],[.118,.122],12,3,'velvet',.3),.9,.2,.18),T(prim('sph','brass',(s*.24,-.05,1.53),(.2,.18,.05),(0,s*.32,0),.1,seg=12),1,1,1)]
    for i in range(5):
        for s in(-1,1): o.append(T(prim('sph','brass',(s*(.1+.006*i),-.05-.62*(.275+.02*i)*.93,1.3-.2*i),(.05,.03,.05),ts=.1,seg=9),1,1,1))
    o.append(T(tube([(.01,-.25,1.46),(.0,-.235,1.0),(.02,-.27,.36)],[.012]*3,5,12,'velvet',.2,.5),.4,.42,.6)); z=1.86; o.append(T(rough(lathe([(.125,z-.06),(.155,z-.05),(.17,z+.05),(.165,z+.2),(.14,z+.3),(.08,z+.36),(0,z+.375)],28,'hair',.1),.017,18,4),.2,.17,.26)); xf(o[-1],(0,.08,0)); o+=[T(tube([(-.15,.05,z-.02),(-.12,-.06,z-.16),(0,-.1,z-.24),(.12,-.06,z-.16),(.15,.05,z-.02)],[.006]*5,5,20,'brass',.05),1,1,1),T(prim('sph','brass',(0,-.09,z+.1),(.08,.03,.09),ts=.1,seg=12),1,1,1)]
    o+=note_(.0,-.29,1.02,.06,1.5,2)+[T(tube([(-.36,.02,1.12),(-.5,-.02,1.0),(-.56,-.06,.8)],[.012,.01,.008],5,8,'straw',.1),1.2,1.1,.9)]; return o
# ---------------------------------------------------------------- the rank and file, for when there are a great many of them
import chars6 as C6_
def trooper_(look,sal):
    ZB,ZM,ZH,RB,RM=C6_.ZB,C6_.ZM,C6_.ZH,C6_.RB,C6_.RM; R_=RH*1.04; H=ZH+.02; o=list(C6_.snowball_((0,0,ZB+.01),RB*1.02,31+look,430,.96,3,2))+list(C6_.snowball_((0,0,ZM+.02),RM*1.06,32+look,320,.96,2,1))+list(C6_.snowball_((0,0,H),R_,33+look,300,.98,2,0)); up=lambda L:[xf(q,(0,0,H)) for q in L]
    o+=up([coal_((s*R_*.36,-R_*.9,R_*.18),R_*.125,5+s) for s in(-1,1)]); o+=up(till_nose(R_,('carrot','peg','carrot')[look]))+up(till_mouth(R_,'12o'[look])); c=((1.1,.2,.18),(.25,.42,1.3),(1.5,1.0,.22))[look]; r_,t_=till_scarf(1.02,.186,(1,1,1)); o+=[T(e,*c) for e in list(r_)+list(t_)]
    z=H+R_*.72; N=(.2,.26,.8)
    if look==0: o+=[T(lathe([(R_*.86,z-.02),(R_*.9,z),(R_*.84,z+.12),(R_*.98,z+.25),(R_*.96,z+.262),(0,z+.255)],18,'velvet',.24),*N),T(lathe([(R_*.905,z+.004),(R_*.93,z+.008),(R_*.91,z+.034),(R_*.88,z+.036)],18,'brass',.1),1,1,1),prim('sph','brass',(0,-R_*.93,z+.13),(.06,.02,.07),ts=.1,seg=10),T(tube([(0,-R_*.72,z+.22),(0,-R_*.82,z+.32),(.01,-R_*.78,z+.42)],[.012,.034,.004],6,8,'hair',.1),1.5,.3,.25)]
    elif look==1: o+=[T(rough(lathe([(R_*.9,z-.05),(R_*1.1,z-.02),(R_*1.16,z+.12),(R_*1.06,z+.28),(R_*.7,z+.36),(0,z+.385)],18,'hair',.1),.014,16,4),.2,.18,.28)]
    else: o+=[T(lathe([(R_*.94,z-.05),(R_*.98,z-.045),(R_*.95,z+.13),(R_*.9,z+.15),(0,z+.156)],18,'iron',.2),1.1,1.1,1.3),tube([(R_*.9,0,z+.02),(R_*1.5,.02,z+.03),(R_*2.2,.03,z+.05)],[.013,.012,.016],6,5,'iron',.1)]
    A=[(( .19,0,.98),(.36,-.02,.9),(.43,-.08,.72))]+([((-.19,0,1.0),(-.45,-.04,1.1),(-.155,-.13,z+.0))] if sal else [((-.19,0,.98),(-.36,-.02,.9),(-.43,-.08,.72))])
    for i,(a,b,c_) in enumerate(A):
        o.append(T(tube([a,b,c_],[.021,.017,.012],6,12,'bark',.2,mod=lambda q,t:1+.12*math.sin(q*3+t*20)),.8,.68,.7)); e=(V(c_)-V(b)).normalized()
        for k in(-1,0,1): d=(e+V((0,.35*k,.3*k))).normalized(); o.append(T(tube([V(c_)-e*.02,V(c_)+d*.055,V(c_)+d*.1],[.009,.007,.003],4,4,'bark',.1),.8,.68,.7))
    if look!=1: o+=[T(prim('sph','brass',(s*.2,0,.99),(.13,.12,.035),(0,s*.35,0),.1,seg=10),1,1,1) for s in(-1,1)]
    return o
for l_ in range(3):
    for s_ in range(2): exec(f"@p9(aod=.24,floor=.4,cut=0,rays=18)\ndef ds_trp{l_}{'ab'[s_]}(): return trooper_({l_},{s_})")
if __name__=='__main__':
    import traceback,fnmatch
    names=[n for n in P9 if not sys.argv[1:] or any(fnmatch.fnmatch(n,a) for a in sys.argv[1:])]
    for n in names:
        f,o=P9[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
