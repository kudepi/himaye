# Snow, and what is under it. Part one: the room upstairs, and the yard.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props5 import *
from chars6 import snowball_,stick,till_eyes,till_mouth,till_nose,till_hat,till_scarf,coal_,RH,SNOW,ssf
P6={}
def p6(**o):
    def d(f): P6[f.__name__]=(f,o); return f
    return d
COLDW=(.82,.88,1.0); OAK=(.95,.66,.48); PALE=(1.0,.9,.78); INKY=(.3,.34,.7)
def ice_(a,b,r0,r1=.002,seg=6,n=6,c=(1,1,1),ts=.3): return T(tube([a,V(a).lerp(V(b),.45),b],[r0,r0*.62+r1*.2,r1],seg,n,'ice',ts,mod=lambda q,t:1+.1*math.sin(t*21+q*2)),*c)
def icicles(x0,x1,y,z,n,L=.3,seed=0,ax='x',lo=.04): # a row, in families
    r=random.Random(seed); o=[]
    for i in range(n):
        u=(i+.5+r.uniform(-.35,.35))/n; q=x0+(x1-x0)*u; l=lo+L*(.25+.75*abs(math.sin(i*1.1+seed)))*r.random()**.7; a=(q,y,z) if ax=='x' else (y,q,z); o.append(ice_(a,(a[0]+r.uniform(-.004,.004),a[1],z-l),.008+l*.042,seg=4,n=3))
    return o
def drift(pts,vox=.05,tris=900,amt=.03,ts=1.0,seed=0,cutz=-.03): # snow, lying as it was blown. pts: [(x,y,rx,ry,h)]
    o=blob([sph((x,y,0),1,(rx,ry,h)) for x,y,rx,ry,h in pts],vox,tris,'snow',ts,2,noise_=amt,nf=1.4,seed=seed)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<cutz],context='FACES'); bm.to_mesh(o.data); bm.free(); return T(o,*SNOW)
def blanket(f,x0,x1,y0,y1,nx,ny,mat,ts,c=(1,1,1),th=.03): # cloth over things: f(x,y)->z
    vs=[];uv=[];fs=[]
    for j in range(ny+1):
        for i in range(nx+1): x=x0+(x1-x0)*i/nx; y=y0+(y1-y0)*j/ny; q=f(x,y); vs.append(q if hasattr(q,'__len__') else (x,y,q)); uv.append((x/ts,y/ts))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    o=mk('bl',vs,fs,mat,uv); o.data.update()
    if sum(p.normal.z*p.area for p in o.data.polygons)<0: flip(o)
    mod(o,'SOLIDIFY',thickness=th,offset=-1); return T(o,*c)
SM=dict(aod=.16,rays=16,floor=.34,cut=0)
# ---------------------------------------------------------------- bits of him, before he was one
@p6(aod=.5,ground=False,floor=.6,cut=0)
def ds_ball(): return snowball_((0,0,0),1.0,3,1500,.985,10,12)
@p6(**SM)
def ds_coals(): return [coal_((s*.075,(.012*s),.045),.034,3+s) for s in(-1,1)]
@p6(**SM)
def ds_sticks(): o,f=stick([(-.34,0,.05),(-.08,.02,.06),(.22,-.02,.05)],.018,2,3); o2,f2=stick([(.34,.08,.045),(.05,.1,.05),(-.24,.09,.045)],.018,5,3); return o+f+o2+f2
@p6(**SM)
def ds_buttons(): return [xf(q,(x,y,z),(a,0,b)) for x,y,z,a,b,m,c,k in((-.05,0,.012,0,0,'brass',(1,1,1),4),(.03,-.03,.012,.1,.5,'porcelain',(1,.4,.35),2),(.045,.045,.02,-.5,1,'porcelain',(.35,.6,1),4)) for q in [T(lathe([(.0,.004),(.024,.004),(.03,.01),(.036,.008),(.038,.0),(.0,-.004)],18,m,.1),*c)]+[prim('sph','eye_dark',(.011*math.cos(j*2*pi/k+.4),.011*math.sin(j*2*pi/k+.4),.0055),(.008,.008,.004),ts=.1,seg=6) for j in range(k)]]
def standup(L,z): return [xf(q,(0,0,z)) for q in L]
@p6(**SM)
def ds_hbucket(): return till_hat(RH,'bucket')
@p6(**SM)
def ds_htop(): return till_hat(RH,'top')
@p6(**SM)
def ds_hcosy(): return till_hat(RH,'cosy')
@p6(**SM)
def ds_ncarrot(): return till_nose(RH,'carrot')
@p6(**SM)
def ds_npeg(): return till_nose(RH,'peg')
@p6(**SM)
def ds_ncandle(): return till_nose(RH,'candle')
for k_ in '123o': exec(f"@p6(**SM)\ndef ds_m{k_}(): return till_mouth(RH,'{k_}')")
@p6(aod=.3,ground=False,floor=.6,cut=0)
def ds_th(): return snowball_((0,0,0),RH,13,1000,.96,5,2)+till_eyes(RH)
@p6(**SM)
def ds_scarfpile(): # folded, the way a person folds who has only just learnt
    return [T(tube([(-.15+.02*i,-.09+.045*(i%2),.02+.034*i),(0,-.1+.05*(i%2),.024+.034*i),(.15-.01*i,-.08+.045*(i%2),.02+.034*i)],[.1,.105,.1],10,12,'knit',.1,.2,mod=lambda a,t:1+.05*math.sin(t*40)),1,.2,.16) for i in range(4)]+[T(tube([(.14+(k-3)*.004,-.12+k*.022,.15),(.2,-.125+k*.024,.13)],[.007,.002],4,3,'hair',.05),1,.2,.16) for k in range(8)]
# ---------------------------------------------------------------- ice on things
@p6(aod=.3,ground=False,floor=.7,cut=0)
def ds_iceshell(): # round anybody who was in the middle of something
    S=[sph((0,0,.55),.55,(1,.92,1.05)),sph((.04,0,1.2),.44,(1,.95,1.1)),sph((-.02,.02,1.72),.3,(1,1,1.1)),sph((.2,-.1,.25),.42,(1,1,.7)),sph((-.24,.1,.22),.4,(1,1,.7))]; o=blob(S,.05,900,'ice',.7,2,noise_=.05,nf=3); sharp(o,24); return [o]+[ice_((.36*math.sin(a),-.34*math.cos(a),1.25+.1*math.sin(a*3)),(.42*math.sin(a),-.4*math.cos(a),.8+.12*math.sin(a*5)),.05) for a in [i*.785 for i in range(8)]]
@p6(aod=.3,ground=False,floor=.7,cut=0)
def ds_iceshell2(): # the same, for people who are mostly hat
    S=[sph((0,0,.42),.5,(1,.95,1.0)),sph((0,0,1.02),.92,(1,1,.44)),sph((.05,.02,1.28),.62,(1,1,.5)),sph((.2,-.1,.18),.42,(1,1,.6)),sph((-.24,.1,.16),.4,(1,1,.6))]; o=blob(S,.055,900,'ice',.7,2,noise_=.045,nf=3); sharp(o,24); return [o]+[ice_((.84*math.sin(a),-.84*math.cos(a),.92),(.88*math.sin(a),-.88*math.cos(a),.92-.18-.34*abs(math.sin(a*2.7))),.05) for a in [i*.57 for i in range(11)]]
@p6(aod=.3,ground=False,floor=.7,cut=0)
def ds_lampice(): # a street lamp that has been breathed on by somebody
    S=[sph((0,0,3.3),.3,(1,1,1.25)),caps((0,0,2.9),(0,0,2.2),.16,.09),caps((0,0,2.2),(0,0,.5),.085,.12),sph((0,0,.2),.3,(1,1,.6))]; o=blob(S,.038,1000,'ice',.6,1,noise_=.03,nf=4.5); sharp(o,24); return [o]+[ice_((.22*math.sin(a),-.22*math.cos(a),3.1),(.24*math.sin(a),-.24*math.cos(a),2.55+.22*math.sin(a*3)),.036) for a in [i*.7 for i in range(9)]]+icicles(-.28,.28,0,2.42,7,.3,3)
@p6(aod=.5,floor=.4,cut=0)
def ds_nest(): # cold, all in one place
    r=random.Random(3); o=[drift([(0,0,1.0,1.0,.22),(.5,.3,.5,.5,.16)],.05,420,.03)]
    for i in range(17): a=i*2.399; d=.12+.043*i; L=(1.35-.055*i)*r.uniform(.75,1.1); o.append(sharp(tube([(d*math.sin(a),d*math.cos(a),-.05),(d*1.5*math.sin(a),d*1.5*math.cos(a),L*.5),(d*2.3*math.sin(a),d*2.3*math.cos(a),L)],[.13-.004*i,.1-.004*i,.004],6,4,'ice',.4,mod=lambda q,t:1+.12*math.sin(q*3)),26))
    return o+[prim('ico','glow_ice',(0,0,.3),(.3,.3,.34),sub=1)]
@p6(**SM)
def ds_shard(): return [sharp(rough(prim('ico','ice',(0,0,0),(.17,.1,.09),(.3,.2,0),.2,sub=1),.02,8,4),20)]
# ---------------------------------------------------------------- upstairs
W_,D_,KN,RG=4.1,3.6,1.25,4.15 # half width, half depth, knee wall, ridge
SL=math.atan2(RG-KN,W_); SLL=math.hypot(RG-KN,W_)
def slope(m,s,u0,u1,y0,y1,t,off,**k): u=(u0+u1)/2; return box(m,(s*(W_-u*math.cos(SL)-off*math.sin(SL)),(y0+y1)/2,KN+u*math.sin(SL)-off*math.cos(SL)),((u1-u0),y1-y0,t),(0,s*SL,0),**k)
@p6(aod=1.1,floor=.3,cut=.62,rays=26)
def ds_attic(): # the Late House had an upstairs all along. Nobody had liked to say
    o=[]; r=random.Random(4)
    for i in range(20): x=-W_+.205+i*.41; o.append(T(box('planks',(x,0,-.03+r.uniform(-.004,.004)),(.4,2*D_,.06),ts=1.1,bv=.004),*[q*r.uniform(.8,1.05) for q in(.95,.68,.52)]))
    for s in(-1,1):
        o+=[T(box('wallpaper',(s*(W_+.05),0,KN/2),(.1,2*D_,KN),ts=1.15,bv=0),.88,.76,.76),T(box('planks',(s*(W_-.02),0,.42),(.05,2*D_,.84),ts=.9,bv=0),.62,.5,.6),T(box('beam',(s*(W_-.05),0,.86),(.1,2*D_,.07),ts=.8),*OAK),T(box('beam',(s*(W_-.04),0,.07),(.08,2*D_,.14),ts=.8),.5,.36,.34)]
        o.append(T(slope('wallpaper',s,-.1,SLL+.06,-D_,D_,.1,-.05,ts=1.4,bv=0),.80,.68,.73))
        for y in(-3.5,-1.75,0,1.75,3.5): o+=[T(rough(slope('beam',s,-.05,SLL,y-.1,y+.1,.2,.08,ts=.8,bv=.02),.012,3,int(y*4)+9),.72,.5,.42),T(rough(box('beam',(s*(W_-.1),y,KN/2),(.2,.2,KN),ts=.8),.01,3,2),.72,.5,.42)]
        for y in(-2.6,-.9,.9,2.6): o.append(T(box('beam',(s*(W_-1.3*math.cos(SL)-.05),y,KN+1.3*math.sin(SL)-.02),(.14,1.55,.14),(0,s*SL,0),ts=.8),.66,.46,.4))
    o.append(T(rough(box('beam',(0,0,RG-.2),(.3,2*D_,.32),ts=.9),.014,3,1),.7,.48,.4))
    for y in(-1.75,1.75): o+=[T(rough(box('beam',(0,y,2.98),(3.5,.17,.2),ts=.8),.012,3,5),.72,.5,.42),T(box('beam',(0,y,3.5),(.15,.15,.95),ts=.8),.7,.48,.4)]
    # the two ends: one has the window in it, the other has the stairs
    def end(y,hole): # a gable in strips, with a hole
        q=[]; n=20
        for i in range(n):
            x0=-W_+2*W_*i/n; x1=x0+2*W_/n; xm=(x0+x1)/2; h=KN+(RG-KN)*(1-abs(xm)/W_)+.1; a,b,z0,z1=hole
            if a<xm<b: q+=[T(box('wallpaper',(xm,y,(z1+h)/2),(x1-x0+.004,.12,h-z1),ts=1.15,bv=0),.88,.76,.76)]+([T(box('wallpaper',(xm,y,z0/2),(x1-x0+.004,.12,z0),ts=1.15,bv=0),.88,.76,.76)] if z0>.02 else [])
            else: q.append(T(box('wallpaper',(xm,y,h/2),(x1-x0+.004,.12,h),ts=1.15,bv=0),.88,.76,.76))
        return q
    o+=end(D_+.05,(-1.23,1.23,.95,3.0))+end(-D_-.05,(-3.29,-2.04,0,2.2))
    for y,s in((D_-.03,1),(-D_+.03,-1)): o+=[T(box('planks',((x0+x1)/2,y,.42),(x1-x0,.05,.84),ts=.9,bv=0),.62,.5,.6) for x0,x1 in(((-W_,W_),) if s>0 else ((-W_,-3.36),(-1.97,W_)))]+[T(box('beam',((x0+x1)/2,y-.02*s,.86),(x1-x0,.09,.07),ts=.8),*OAK) for x0,x1 in(((-W_,W_),) if s>0 else ((-W_,-3.36),(-1.97,W_)))]
    # door at the head of the stairs
    o+=[T(box('beam',(x,-D_+.02,1.12),(.13,.2,2.24),ts=.8),.72,.5,.42) for x in(-3.34,-1.99)]+[T(box('beam',(-2.665,-D_+.02,2.28),(1.5,.22,.16),ts=.8),.72,.5,.42)]+[T(box('planks',(-3.12+.3*i,-D_-.02,1.1),(.292,.05,2.2),ts=.9,bv=.006),.62,.44,.5) for i in range(4)]+[T(box('beam',(-2.665,-D_+.02,z),(1.16,.05,.13),ts=.8),.6,.42,.4) for z in(.4,1.75)]+[prim('sph','brass',(-2.2,-D_+.07,1.08),(.075,.075,.075),ts=.1,seg=10),box('iron',(-3.0,-D_+.05,.4),(.5,.02,.05),ts=.3),box('iron',(-3.0,-D_+.05,1.75),(.5,.02,.05),ts=.3)]
    return o
@p6(aod=.5,floor=.35,cut=.5)
def ds_dormer(): # the window. The frost has been at it since teatime. y=0 is the wall, glass a hand further out
    w,z0,z1=1.13,1.0,2.95; o=[T(box('beam',(s*(w+.05),0,1.98),(.14,.24,2.0),ts=.8),*OAK) for s in(-1,1)]+[T(box('beam',(0,-.1,.97),(2.6,.44,.08),ts=.8),*OAK),T(box('beam',(0,0,z1+.03),(2.5,.24,.14),ts=.8),*OAK)]
    o+=[T(box('planks',(x,.03,1.97),(.055,.06,1.94),ts=.6,bv=.006),.8,.72,.8) for x in(-.565,0,.565)]+[T(box('planks',(0,.03,z),(2.2,.06,.055),ts=.6,bv=.006),.8,.72,.8) for z in(1.6,2.25)]+[prim('box','glow_night' if False else 'win_ice',(0,.06,1.97),(2.2,.01,1.94),ts=1)]
    # ferns on the glass: they start at the corners of every pane and grow till they meet
    r=random.Random(11); L=[]
    for ix in range(4):
        for iz,(a,b) in enumerate(((1.03,1.57),(1.63,2.22),(2.28,2.9))):
            cx=-1.1+.5625*ix+.0; x0,x1=-1.09+.565*ix+.02,-1.09+.565*(ix+1)-.05
            for c in range(4 if iz==0 else 3):
                sx=x0 if c%2==0 else x1; sz=a if c<2 or iz==0 else b; an=math.atan2((a+b)/2-sz+r.uniform(-.16,.16),(x0+x1)/2-sx+r.uniform(-.2,.2)); l=r.uniform(.2,.4)*(1.15 if iz==0 else .8); e=(sx+math.cos(an)*l,.045,sz+math.sin(an)*l); L.append(tube([(sx,.045,sz),((sx+e[0])/2+r.uniform(-.02,.02),.045,(sz+e[2])/2),e],[.008,.006,.001],4,5,'ice',.1,.4))
                for k in range(7):
                    t=(k+1)/8.5; p=V((sx,.045,sz)).lerp(V(e),t)
                    for s in(-1,1): q=an+s*.95; m=l*.36*(1-t*.75); L.append(tube([p,p+V((math.cos(q)*m,0,math.sin(q)*m))],[.0045,.0008],3,2,'ice',.1,.4))
    o+=L; o+=[drift([(-.55,-.0,.66,.09,.12),(.5,.0,.75,.08,.09)],.022,360,.008,.6)]; [xf(q,(0,.07,1.01)) for q in o[-1:]]
    # curtains: one drawn back by somebody small, with a clothes peg
    o+=drape(-1.52,-.16,.95,3.05,.62,1,(.9,.24,.26),.5)+drape(1.52,-.16,.95,3.05,.62,-1,(.9,.24,.26),.42)+[rail_([(-1.7,-.18,3.07),(1.7,-.18,3.07)],.022)]+[prim('sph','brass',(s*1.72,-.18,3.07),(.09,.09,.09),ts=.1,seg=10) for s in(-1,1)]
    # a seat under it, and what is kept on it
    o+=[T(box('planks',(0,-.34,.23),(2.5,.5,.46),ts=.9,bv=.012),.72,.52,.5)]+panel(-.62,-.6,.22,.9,.3,(.8,.56,.5))+panel(.62,-.6,.22,.9,.3,(.8,.56,.5))+[T(box('velvet',(0,-.35,.52),(2.42,.46,.12),ts=.6,bv=.04),.35,.42,.95)]
    return o
@p6(aod=.5,floor=.3,cut=.3,rays=26)
def ds_bed(): # brass, and about eleven quilts. The middle of it is him
    o=[]; W,Lb=.92,2.15
    for y,h in((Lb,1.42),(0,.98)):
        for s in(-1,1): o+=[tube([(s*W,y,0),(s*W,y,h)],[.038]*2,12,2,'brass',.3),prim('sph','brass',(s*W,y,h+.045),(.12,.12,.12),ts=.1,seg=14),lathe([(.05,h-.06),(.055,h-.04),(.04,h)],14,'brass',.1)]; xf(o[-1],(s*W,y,0)); o.append(prim('sph','iron',(s*W,y,.04),(.08,.08,.08),ts=.1,seg=8))
        o+=[tube([(-W,y,h-.1),(-W*.6,y,h+.06),(0,y,h+.13),(W*.6,y,h+.06),(W,y,h-.1)],[.028]*5,10,24,'brass',.3),tube([(-W,y,.5),(W,y,.5)],[.024]*2,8,2,'brass',.3)]
        for i in range(7): x=-W+W*2*(i+1)/8; zz=h-.1+.21*math.sin(pi*(i+1)/8)**.9; o+=[tube([(x,y,.5),(x,y,zz)],[.013]*2,8,2,'brass',.2),prim('sph','brass',(x,y,(.5+zz)/2),(.05,.05,.07),ts=.1,seg=10)]
        o+=[tube([(s*(.1+.05*math.cos(a)),y-.012,h-.22+.09*math.sin(a)) for a in [i*pi/6 for i in range(13)]],[.009]*13,6,mat='brass',ts=.1,raw=True) for s in(-1,1)]
    o+=[T(box('beam',(s*(W-.02),Lb/2,.36),(.06,Lb,.2),ts=.8),.6,.42,.38) for s in(-1,1)]+[T(box('cloth',(0,Lb/2,.5),(1.74,Lb-.06,.3),ts=.5,bv=.06),.95,.9,.85)]
    # pillows: one with the shape of a head in it
    for x,y,z,a,sc in((-.4,Lb-.3,.78,.5,1),(.4,Lb-.32,.77,.42,1),(.02,Lb-.46,.86,.62,1.1)):
        q=blob([sph((0,0,0),.3,(1.15,.72,.36))],.03,520,'cloth',.3,1,noise_=.012,nf=5); warp(q,lambda v:V((v.x,v.y,v.z-.05*math.exp(-(v.x**2+v.y**2)/.03)))); o.append(T(xf(q,(x,y,z),(a,0,0),sc),1,.97,.93))
    def hum(x,y): # the patient, seen from above
        b=.72+.02*math.sin(x*7+y*3); d=math.exp(-((x-.0)/.24)**2); t=max(0,min(1,(1.78-y)/.12)); b+=t*(.19*d*(1-.35*ssf(1.1,.55,y))+.1*math.exp(-((x-.11)**2+(y-.62)**2)/.016)*1.3+.1*math.exp(-((x+.12)**2+(y-.55)**2)/.014)*1.1+.13*math.exp(-((abs(x)-.1)**2+(y-.2)**2)/.012))
        return b+.016*math.sin(x*19+y*6)*math.sin(y*11)
    def over(w,h0,seed): # and hangs down the sides
        def f(x,y):
            q=hum(max(-.86,min(.86,x)),y)+h0; e=max(0,abs(x)-.86); 
            if e>0: return ((.86+.05+.02*math.sin(y*13+seed))*(1 if x>0 else -1)+(.05*math.sin(y*9+seed))*min(1,e*3)*(1 if x>0 else -1),y,q-e*1.02)
            return (x,y,q)
        return f
    o+=[blanket(over(0,0,1),-1.18,1.18,.04,1.62,46,34,'quilt',.62,(1,1,1),.035),blanket(over(0,.035,4),-1.08,1.08,.02,.92,40,18,'quilt',.8,(.75,.85,1.0),.035)]
    # the sheet, turned back over the top
    o.append(blanket(lambda x,y:(x,y,hum(max(-.86,min(.86,x)),y)+.045-max(0,abs(x)-.86)*.9),-.98,.98,1.42,1.74,36,8,'cloth',.4,(1,.97,.93),.02)); return o
@p6(aod=.5,floor=.3)
def ds_stove(): # it is doing its best
    o=[T(lathe([(.0,.24),(.3,.24),(.34,.28),(.36,.34),(.31,.42),(.33,.62),(.35,.8),(.31,.92),(.26,.98),(.3,1.0),(.3,1.04),(0,1.05)],26,'iron',.5),.8,.75,.85)]+[T(tube([(.24*math.sin(a),.24*math.cos(a),.28),(.36*math.sin(a),.36*math.cos(a),.12),(.33*math.sin(a),.33*math.cos(a),0)],[.045,.035,.05],7,8,'iron',.3),.7,.65,.75) for a in(.785,2.356,3.927,5.498)]
    o+=[T(box('iron',(0,-.325,.6),(.3,.05,.26),ts=.3,bv=.015),.9,.85,.95),prim('box','glow_amber',(0,-.345,.6),(.22,.03,.17),ts=.2)]+[T(box('iron',(x,-.364,.6),(.016,.02,.2),ts=.2,bv=0),.6,.55,.65) for x in(-.08,-.03,.03,.08)]+[prim('sph','brass',(.13,-.37,.6),(.045,.045,.045),ts=.1,seg=8),T(tube([(0,.02,1.04),(0,.03,2.0),(.04,.02,3.1)],[.085,.08,.08],14,16,'iron',.5),.75,.7,.8)]+[T(lathe([(.1,z),(.115,z+.01),(.1,z+.05)],16,'iron',.3),.6,.55,.65) for z in(1.35,2.2)]
    o+=[xf(q,(0,.0,1.05)) for q in [T(lathe([(.1,.0),(.14,.02),(.15,.08),(.12,.15),(.07,.19),(.0,.2)],20,'copper',.3),1,1,1),tube([(.12,0,.09),(.19,-.0,.12),(.24,0,.19)],[.03,.022,.016],8,8,'copper',.2),tube([(-.1,0,.15),(-.08,0,.27),(.06,0,.27),(.08,0,.16)],[.01]*4,6,14,'iron',.1),prim('sph','brass',(0,0,.21),(.035,.035,.035),ts=.1,seg=8)]]
    o+=[T(box('flag',(0,-.1,.02),(1.1,1.2,.05),ts=1,bv=.01),.8,.7,.75)]+[T(cyl('beam',(.62+.0*i,.1-.13*(i%3),.1+.12*(i//3)),(.12,.12,.44),(pi/2,0,.1*i),ts=.3,seg=9),*OAK) for i in range(6)]+[T(tube([(-.5,-.2,0),(-.52,-.18,.75)],[.012,.012],6,2,'iron',.1),1,1,1)]
    return o
@p6(aod=.35,floor=.32)
def ds_nightstand(): # everything anybody has ever recommended for a cough
    o=[T(box('planks',(0,0,.66),(.62,.46,.05),ts=.6),.95,.66,.5),T(box('planks',(0,.0,.42),(.52,.38,.42),ts=.6),.78,.52,.42),T(box('planks',(0,-.2,.5),(.42,.03,.15),ts=.5),.95,.66,.5),prim('sph','brass',(0,-.23,.5),(.04,.04,.04),ts=.1,seg=8)]+[T(tube([(s*.22,q*.14,.24),(s*.26,q*.17,0)],[.03,.02],7,3,'beam',.3),.7,.48,.4) for s in(-1,1) for q in(-1,1)]
    def bot(x,y,h,r,m,c=(1,1,1)): return [xf(lathe([(0,0),(r,.004),(r*1.02,h*.55),(r*.5,h*.72),(r*.36,h*.78),(r*.4,h),(r*.42,h*1.02),(0,h*1.02)],14,m,.15),(x,y,.685)),T(xf(cyl('beam',(0,0,h*1.05),(r*.7,r*.7,h*.1),ts=.1,seg=8),(x,y,.685)),.9,.7,.5),T(box('paper',(x,y-r*1.0,.685+h*.3),(r*1.3,.006,h*.28),ts=.2,bv=0),1,.95,.8)]
    o+=bot(-.2,.08,.26,.05,'glow_green')+bot(-.08,.12,.2,.044,'glow_red')+bot(.05,.13,.3,.042,'glow_blue')+bot(-.22,-.07,.15,.04,'brass')
    o+=[T(xf(lathe([(0,0),(.075,.004),(.1,.05),(.105,.055),(.095,.05),(.07,.01),(0,.008)],18,'porcelain',.2),(.17,-.08,.685)),1,1,1),T(xf(prim('sph','quilt',(0,0,0),(.12,.12,.05),ts=.1,seg=8),(.17,-.08,.73)),1,.8,.3),tube([(.13,-.1,.74),(.26,-.02,.77)],[.006,.006],5,3,'iron',.1),prim('sph','iron',(.12,-.105,.74),(.04,.026,.01),ts=.1,seg=8)]
    o+=[T(xf(lathe([(0,0),(.05,.003),(.055,.012),(.02,.018),(.016,.05),(.026,.056),(.024,.15),(0,.152)],14,'brass',.1),(.2,.12,.685)),1,1,1)]; return o
@p6(aod=.4,floor=.32)
def ds_wash(): # jug, basin, towel. The water has got a skin on it
    o=[T(box('planks',(0,0,.78),(.8,.5,.05),ts=.7),.95,.66,.5),T(box('planks',(0,.24,.98),(.8,.03,.36),ts=.7),.8,.55,.45),T(box('planks',(0,0,.2),(.7,.42,.03),ts=.7),.8,.55,.45)]+[T(tube([(s*.34,q*.2,0),(s*.34,q*.2,.4),(s*.34,q*.2,.76)],[.026,.034,.026],8,8,'beam',.3,mod=lambda a,t:1+.25*math.sin(t*19)),.72,.48,.42) for s in(-1,1) for q in(-1,1)]
    o+=[xf(q,(-.08,-.02,.8)) for q in [T(lathe([(0,0),(.12,.004),(.2,.07),(.235,.12),(.24,.125),(.225,.12),(.19,.075),(.1,.02),(0,.018)],28,'porcelain',.3),1,1,1),T(lathe([(.232,.112),(.2415,.118),(.2415,.128),(.232,.13)],28,'porcelain',.3),.3,.45,1),T(cyl('ice',(0,0,.095),(.4,.4,.006),ts=.3,seg=20),.9,.95,1)]]
    o+=[xf(q,(.27,.04,.8)) for q in [T(lathe([(0,0),(.07,.003),(.1,.08),(.09,.16),(.055,.23),(.07,.27),(.06,.272),(0,.24)],22,'porcelain',.3),1,1,1),T(tube([(.07,0,.23),(.14,0,.22),(.135,0,.12),(.09,0,.08)],[.012]*4,7,14,'porcelain',.1),1,1,1),T(lathe([(.099,.06),(.103,.07),(.1,.09)],22,'porcelain',.3),.3,.45,1)]]
    o+=[T(blanket(lambda x,y:(x,-.27-.02*math.sin(x*30)*min(1,(.72-y)*3),y),-.34,-.08,.34,.72,12,10,'cloth',.3,(1,1,1),.012),1,.95,.88),rail_([(-.38,-.262,.72),(.38,-.262,.72)],.01)]; return o
@p6(aod=.4,floor=.3)
def ds_rocker(): # and it creaks on the back stroke
    o=[T(tube([(s*.27,-.55,.1),(s*.27,-.2,.02),(s*.27,.25,.03),(s*.27,.62,.16)],[.026]*4,8,18,'beam',.4),*OAK) for s in(-1,1)]+[T(tube([(s*.26,-.27,.03),(s*.27,-.27,.3),(s*.28,-.27,.66)],[.024,.03,.022],8,10,'beam',.3,mod=lambda a,t:1+.2*math.sin(t*22)),*OAK) for s in(-1,1)]+[T(tube([(s*.25,.27,.05),(s*.26,.3,.5),(s*.27,.44,1.28)],[.026,.03,.022],8,12,'beam',.3),*OAK) for s in(-1,1)]
    o+=[T(box('planks',(0,0,.42),(.58,.58,.04),(.05,0,0),ts=.6),.95,.66,.5),T(box('planks',(0,.44,1.27),(.62,.04,.17),(-.18,0,0),ts=.6,bv=.02),.95,.66,.5)]+[T(tube([(x,.29,.44),(x*1.05,.41,1.2)],[.012,.012],6,3,'beam',.2),*OAK) for x in(-.18,-.09,0,.09,.18)]+[T(tube([(s*.28,-.33,.66),(s*.31,0,.69),(s*.28,.33,.7)],[.026,.032,.026],8,10,'beam',.3),*OAK) for s in(-1,1)]
    o+=[T(blob([sph((0,-.02,.49),.27,(1,1,.28))],.026,420,'velvet',.4,1),.85,.24,.26),blanket(lambda x,y:(x,.36+.14*(y-.75)-.03*math.sin(x*9),y),-.3,.3,.72,1.24,14,12,'quilt',.5,(1,.9,.8),.02)]; return o
@p6(aod=.3,floor=.35,cut=0)
def ds_wool(): # it is going to be a hat. She has not said so
    o=[T(lathe([(.0,.0),(.17,.0),(.22,.08),(.25,.2),(.262,.205),(.25,.215),(.225,.2),(.2,.09),(.0,.03)],26,'straw',.2,lambda a,t,r,z:(r*(1+.03*math.sin(a*26)*math.sin(z*90)),z)),1,.75,.5)]
    for x,y,z,r,c in((-.08,.02,.2,.1,(1,.2,.16)),(.08,.05,.2,.095,(1,.95,.85)),(0,-.09,.21,.085,(.3,.45,1)),(.02,.03,.29,.08,(1,.2,.16))): o.append(T(prim('ico','knit',(x,y,z),(2*r,)*3,(x*9,y*9,0),.08,sub=3),*c)); o+=[T(tube([(x+r*1.01*math.sin(a)*math.cos(b),y+r*1.01*math.sin(a)*math.sin(b),z+r*1.01*math.cos(a)) for a in [i*pi/8 for i in range(17)]],[.0055]*17,4,mat='hair',ts=.05,raw=True),*c) for b in(.2,1.1,2.1,2.7)]
    o+=[tube([(-.12,-.1,.22),(.16,.1,.47)],[.0055,.005],6,3,'iron',.1),tube([(.14,-.12,.22),(-.12,.08,.46)],[.0055,.005],6,3,'iron',.1),T(lathe([(.11,.3),(.115,.31),(.112,.4),(.105,.41)],30,'knit',.09,lambda a,t,r,z:(r*(1+.03*math.sin(a*15)),z)),1,.2,.16)]; return o
@p6(**SM)
def ds_knitting(): # held in two hands, at the origin, needles crossing
    return [tube([(-.13,-.02,.05),(.06,.0,-.02)],[.0045,.004],6,3,'iron',.1),tube([(.13,-.02,.05),(-.06,.0,-.02)],[.0045,.004],6,3,'iron',.1)]+[prim('sph','iron',(s*.13,-.02,.05),(.013,.013,.013),ts=.05,seg=6) for s in(-1,1)]+[T(xf(lathe([(.085,-.13),(.092,-.12),(.088,-.03),(.08,-.02)],32,'knit',.08,lambda a,t,r,z:(r*math.sin(a)*(1+.03*math.sin(a*16)),-r*.55*math.cos(a),z)),(0,0,0)),1,.2,.16),T(xf(lathe([(.092,-.15),(.099,-.145),(.099,-.105),(.09,-.1)],32,'knit',.06,lambda a,t,r,z:(r*math.sin(a),-r*.55*math.cos(a),z)),(0,0,0)),1,.95,.85),T(tube([(.05,0,-.03),(.09,-.03,-.2),(.02,-.05,-.42),(-.1,-.04,-.5)],[.004]*4,4,16,'hair',.05),1,.2,.16)]
@p6(aod=.6,floor=.3)
def ds_chestd(): # drawers that have all been opened by somebody looking for a flannel
    o=[T(box('planks',(0,.0,.46),(1.1,.5,.84),ts=.8),.8,.54,.44),T(box('planks',(0,-.01,.91),(1.2,.58,.05),ts=.8),.95,.66,.5)]; 
    for i,(z,d) in enumerate(((.74,.1),(.52,.02),(.3,.2),(.12,.0))): o+=[T(box('planks',(0,-.25-d/2,z),(1.0,.03+d,.18),ts=.7,bv=.006),.95,.64,.48)]+[prim('sph','brass',(s*.28,-.28-d,z),(.05,.05,.05),ts=.1,seg=8) for s in(-1,1)]
    o+=[blanket(lambda x,y:(x,-.36-.05*math.sin(x*14)*(.44-y)-.03,y),-.3,.12,.2,.42,10,8,'cloth',.3,(1,.3,.26),.012),T(tube([(.2,-.4,.4),(.24,-.48,.36),(.25,-.49,.14)],[.045,.05,.04],8,8,'knit',.1,.4),.8,.8,1)]
    # on top: a clock that is right twice a night, a boat, a picture of nobody in particular
    o+=[T(box('beam',(-.3,.05,1.08),(.24,.14,.28),ts=.4,bv=.02),.7,.46,.4),xf(lathe([(0,.012),(.085,.012),(.1,.0)],22,'porcelain',.2),(-.3,-.022,1.1),(pi/2,0,0)),box('iron',(-.3,-.038,1.125),(.007,.005,.06),ts=.1,bv=0),box('iron',(-.28,-.038,1.1),(.045,.005,.007),ts=.1,bv=0),T(lathe([(.1,1.22),(.06,1.27),(0,1.3)],14,'beam',.2),.7,.46,.4)]; xf(o[-1],(-.3,.05,0))
    o+=[T(blob([caps((.12,.02,.965),(.38,.02,.965),.035,.02)],.014,160,'planks',.2,1),.9,.6,.45),tube([(.22,.02,.98),(.22,.02,1.2)],[.007,.005],5,2,'beam',.1),T(flat('cloth',[(.235,1.0),(.36,1.02),(.24,1.18)],.02,.004),1,.95,.85)]; return o
@p6(aod=.3,floor=.4,cut=0)
def ds_rug(): # rag: every shirt he ever had
    r=random.Random(5); o=[]; cs=((.95,.24,.22),(.3,.42,.95),(1,.9,.75),(.35,.6,.45),(.85,.55,.25),(.5,.35,.8)); 
    for i in range(13): a=.09+i*.095; o.append(T(tube([(a*1.45*math.sin(k*pi/20),a*math.cos(k*pi/20),.018) for k in range(41)],[.052]*41,5,48,'cloth',.12,.34,mod=lambda q,t:1+.1*math.sin(t*150)),*cs[(i*5+i//3)%6]))
    return o
@p6(aod=.3,floor=.35,cut=0)
def ds_slippers(): return [xf(q,(s*.12,s*.04,0),(0,0,s*.2+.1)) for s in(-1,1) for q in [T(blob([caps((0,.09,.04),(0,-.06,.035),.045,.05),sph((0,-.09,.05),.055,(1,1.1,.8))],.012,320,'quilt',.2,1),1,.8,.7),T(rough(tube([(.045*math.sin(a),.04+.075*math.cos(a),.075) for a in [i*pi/6 for i in range(13)]],[.016]*13,6,24,'hair',.06),.004,30),1,.95,.85)]]
@p6(aod=.3,floor=.3,cut=0)
def ds_lhat(): # his, on the bedpost. It looks as if it is waiting
    import chars; b=chars.hbones(1.8,.19); z=.03; q=chars.hat(z,b,.37,.62,tintc=(.15,.17,.22),bandtint=(.62,.14,.1),seed=1,crush=.13,tip=(.2,.05)); return q
@p6(aod=.3,floor=.35,cut=0)
def ds_boots(): # his. There is room in there for a family
    o=[]
    for s in(-1,1):
        L=[blob([caps((0,.01,.34),(0,.02,.09),.075,.068),caps((0,.04,.06),(0,-.17,.055),.06,.068),sph((0,.05,.05),.06)],.0135,560,'velvet',.26,2,noise_=.004,nf=16),T(box('beam',(0,-.055,.012),(.14,.33,.026),ts=.3),.3,.25,.25),T(tube([(.08*math.sin(a),.01+.08*math.cos(a),.345) for a in [i*pi/8 for i in range(17)]],[.014]*17,6,30,'velvet',.1),.3,.19,.12)]; T(L[0],.44,.26,.16); L+=[T(tube([(-.035,-.052+.006*k,.12+k*.042),(0,-.066+.006*k,.127+k*.042),(.035,-.052+.006*k,.12+k*.042)],[.005]*3,4,6,'straw',.1),1,.8,.5) for k in range(5)]
        o+=[xf(q,(s*.11,s*.03,0),(0,0,s*-.12+(.1 if s>0 else 0))) for q in L]
    return o
@p6(aod=.3,floor=.35,cut=0)
def ds_mitts(): return [xf(q,(s*.085,0,.0),(0,0,s*.35)) for s,c in((-1,(1,.2,.16)),(1,(.25,.42,1))) for q in [T(warp(blob([caps((0,0,.04),(0,-.05,.04),.036,.04),caps((0,-.06,.04),(0,-.13,.04),.042,.034),caps((s*-.035,-.05,.04),(s*-.066,-.085,.04),.018,.015)],.0085,420,'knit',.075,1),lambda v:V((v.x,v.y,v.z*.6))),*c),T(tube([(.034*math.sin(a),.022,.026+.022*math.cos(a)) for a in [i*pi/6 for i in range(13)]],[.011]*13,6,24,'knit',.05),1,.95,.85)]]+[T(tube([(-.085,.03,.02),(-.12,.16,.008),(.05,.2,.008),(.13,.12,.008),(.085,.03,.02)],[.0045]*5,4,28,'hair',.05),1,.95,.8)]
@p6(aod=.5,floor=.32)
def ds_peglist(): # the wall by the stairs: pegs, coats, a long shadow
    o=[T(box('planks',(0,.02,1.5),(1.9,.04,.16),ts=.8),.8,.55,.45)]+[tube([(x,0,1.5),(x,-.09,1.48),(x,-.12,1.53)],[.012,.012,.016],6,8,'brass',.1) for x in(-.75,-.25,.25,.75)]
    def coat(x,c,L,w): return T(tube([(x,-.09,1.5),(x,-.12,1.36),(x+.01,-.13,1.36-L*.5),(x,-.12,1.36-L)],[.04,w*.72,w,w*1.12],16,16,'velvet',.4,.42,mod=lambda a,t:1+.13*math.sin(a*5+t*3)*t),*c)
    o+=[coat(-.75,(.2,.24,.3),1.05,.2),coat(.25,(.42,.24,.2),.8,.18),T(tube([(.75,-.1,1.5),(.75,-.13,1.3),(.76,-.12,.85)],[.03,.06,.075],10,10,'cloth',.3,.4),.4,.5,.85)]+[T(tube([(-.25,-.1,1.52),(-.25,-.13,1.4),(-.24,-.13,1.16)],[.02,.05,.055],9,9,'knit',.1,.35),1,.85,.3)]; return o
# ---------------------------------------------------------------- the yard
@p6(aod=1.0,ground=True,floor=.5,cut=.8)
def ds_ghost(): # a house you can only see because it has snowed on it. Front is -Y, the door is somebody else's
    o=[]; W,D,KN_,RG_=3.7,3.3,3.1,6.9; r=random.Random(6); SL_=math.atan2(RG_-KN_,W+.55); LL=math.hypot(RG_-KN_,W+.55)
    def roof(s): # a slab with a sag and a bent ridge, the thickness of a mattress
        nx,ny=26,30; vs=[];uv=[];fs=[]
        def P(u,v,k):
            y=-D-.6+(2*D+1.2)*v; x=(W+.62)*(1-u); z=KN_-.25+(RG_-KN_+.25)*u-.34*math.sin(pi*u)*(1-.25*u)+.22*math.sin(v*pi)*-1*u+.09*math.sin(v*9+s); 
            if k: q=.36*(1-(1-min(1,min(u*9,(1-v)*11,v*11)))**2)**.5*(1+.22*math.sin(v*7+u*5+s)); z+=q*.92; x+=q*.3+(.1*(1-min(1,u*6)) if u<.17 else 0)
            return (s*x,y,z)
        for k in(1,0):
            for j in range(ny+1):
                for i in range(nx+1): q=P(i/nx,j/ny,k); vs.append(q); uv.append((q[1]/1.1,(q[2]+abs(q[0]))/1.1))
        m=(nx+1)*(ny+1)
        for k in(0,1):
            for j in range(ny):
                for i in range(nx): a=k*m+j*(nx+1)+i; f=(a,a+1,a+nx+2,a+nx+1); fs.append(f if (k==0)==(s>0) else f[::-1])
        for j in range(ny): a=j*(nx+1); fs.append((a,a+nx+1,m+a+nx+1,m+a) if s<0 else (a+nx+1,a,m+a,m+a+nx+1))
        for i in range(nx):
            for a,w in((i,0),(ny*(nx+1)+i,1)): f=(a,a+1,m+a+1,m+a); fs.append(f if (w==0)==(s<0) else f[::-1])
        q=mk('r',vs,fs,'snow',uv); fixn(q); return T(q,*SNOW)
    o+=[roof(1),roof(-1),T(rough(tube([(0,-D-.75,RG_+.05),(0,-1.5,RG_-.2),(0,1.5,RG_-.24),(0,D+.7,RG_+.02)],[.2,.26,.26,.18],12,30,'snow',1.0,.8),.04,1.6,3),*SNOW)]
    # what has caught on the gable: a line of snow on every ledge there must be
    for s in(-1,1):
        o+=icicles(-D-.5,D+.5,s*(W+.66),KN_-.3,34,.62,2+s,'y')
        o.append(T(rough(tube([(s*(W+.62),-D-.62,KN_-.1),(s*W*.5,-D-.7,(KN_+RG_)/2-.12),(0,-D-.8,RG_+.02)],[.1,.12,.12],8,24,'snow',.8),.02,3,5),*SNOW))
    # window ledges, front: two down, one up in the gable, and the lit panes hanging in them
    def win(x,y,z,w,h,rot=0):
        q=[T(rough(tube([(-w/2-.12,0,0),(0,-.02,.03),(w/2+.12,0,0)],[.07,.1,.07],10,14,'snow',.6,.8),.012,6,int(x*7)+4),*SNOW)]+[T(rough(tube([(-w/2-.05,0,h+.08),(-w*.25,-.02,h+.08+.18),(w*.25,-.02,h+.08+.18),(w/2+.05,0,h+.08)],[.035,.06,.06,.035],8,18,'snow',.6,.8),.008,6,3),*SNOW)]+icicles(-w/2,w/2,-.04,-.05,9,.2,int(abs(x)*5))
        for i in(0,1):
            for j in(0,1): cw,ch=w/2-.05,h/2-.05; cx=(i-.5)*(w/2); cz=.12+h/4+j*h/2-.04; q+=[prim('box','win_amber',(cx,.05,cz),(cw,.008,ch),ts=.4)]+[T(tube([(cx-cw/2,.03,cz-ch/2+.012),(cx,.025,cz-ch/2+.028),(cx+cw/2,.03,cz-ch/2+.012)],[.014,.03,.014],6,8,'snow',.2),*SNOW)]
        return [xf(e,(x,y,z),(0,0,rot)) for e in q]
    o+=win(-2.35,-D,1.05,1.1,1.25)+win(2.35,-D,1.05,1.1,1.25)+win(0,-D-.25,3.75,1.2,1.35)+win(W,.9,1.05,1.0,1.2,pi/2)+win(-W,-.6,1.05,1.0,1.2,-pi/2)
    # the ledge between the floors, the chimney's hat, and the drift against walls that are not there
    o+=[T(rough(tube([(-W-.1,-D-.05,3.12),(-1.2,-D-.1,3.16),(1.2,-D-.1,3.15),(W+.1,-D-.05,3.12)],[.06,.085,.085,.06],8,30,'snow',.8,.8),.014,5,8),*SNOW)]+icicles(-W,W,-D-.12,3.08,30,.34,9)
    o+=[T(rough(tube([(1.9+.42*math.sin(a),.8+.42*math.cos(a),6.75) for a in [i*pi/8 for i in range(17)]],[.13]*17,9,34,'snow',.7),.02,5,2),*SNOW),T(rough(tube([(1.9+.36*math.sin(a),.8+.36*math.cos(a),5.1) for a in [i*pi/8 for i in range(17)]],[.1]*17,8,34,'snow',.7),.02,5,4),*SNOW)]+icicles(1.6,2.2,.4,6.68,8,.4,4)
    def ring_(x0,y0,x1,y1,n,sd): # drift along a wall
        q=random.Random(sd); return [( x0+(x1-x0)*(i+.5)/n+q.uniform(-.1,.1),y0+(y1-y0)*(i+.5)/n+q.uniform(-.1,.1),.62*q.uniform(.8,1.3),.62*q.uniform(.8,1.3),.42*q.uniform(.5,1.35)) for i in range(n)]
    o+=[drift(ring_(-W,-D-.1,-1.5,-D-.1,5,1)+ring_(1.5,-D-.1,W,-D-.1,5,2)+ring_(W+.1,-D,W+.1,D,10,3)+ring_(-W-.1,-D,-W-.1,D,10,4)+ring_(-W,D+.1,W,D+.1,10,5),.085,2600,.04)]
    return o
@p6(aod=.9,floor=.35)
def ds_shed(): # three walls and an opinion. Front is -Y
    r=random.Random(3); o=[T(box('beam',(s*1.5,y,1.15),(.14,.14,2.3+(.3 if y<0 else 0)),ts=.7),.75,.52,.45) for s in(-1,1) for y in(-.75,.75)]+[T(box('planks',(-1.42+.285*i,.8,1.12+r.uniform(-.03,.03)),(.27,.05,2.25),(0,r.uniform(-.015,.015),0),ts=.9,bv=.006),*[q*r.uniform(.75,1) for q in(.8,.56,.5)]) for i in range(11)]
    for s in(-1,1): o+=[T(box('planks',(s*1.53,-.62+.25*i,1.12),(.05,.24,2.25),ts=.9,bv=.006),*[q*r.uniform(.75,1) for q in(.8,.56,.5)]) for i in range(6)]
    o+=[T(box('planks',(-1.7+.34*i,-.05,2.52),(.325,2.2,.05),(-.15,0,0),ts=.9,bv=.006),.7,.5,.5) for i in range(11)]
    for j in range(5):
        for i in range(8-(j%2)): rr=r.uniform(.085,.12); o.append(T(cyl('beam',(-1.15+.235*i+.12*(j%2)+r.uniform(-.02,.02),.42+r.uniform(-.05,.05),.13+j*.205),(2*rr,2*rr,.62),(pi/2,0,0),ts=.34,seg=9),*[q*r.uniform(.8,1) for q in(.95,.72,.55)]))
    o+=[T(cyl('beam',(.95,-.2,.24),(.52,.5,.48),ts=.5,seg=14,bv=.02),.8,.58,.5),T(tube([(.9,-.22,.42),(.72,-.32,1.05)],[.018,.02],7,3,'beam',.2),1,.75,.5),T(flat('iron',[(-.04,-.1),(.16,-.13),(.18,.06),(-.04,.03)],0,.03),1,1,1)]; xf(o[-1],(.86,-.23,.52),(0,-.3,.5)); return o
@p6(aod=.5,floor=.35)
def ds_pump(): # it has got a beard
    o=[T(tube([(0,0,-.1),(0,0,.6),(0,0,1.15)],[.11,.09,.1],14,12,'iron',.4),.7,.75,.95),T(lathe([(.12,1.12),(.14,1.15),(.13,1.3),(.07,1.36),(.03,1.44),(0,1.46)],16,'iron',.3),.7,.75,.95),T(tube([(0,-.08,1.0),(0,-.28,1.0),(0,-.36,.92),(0,-.36,.84)],[.045,.042,.04,.042],10,14,'iron',.2),.7,.75,.95),T(tube([(0,.05,1.24),(0,.22,1.38),(0,.5,1.22),(0,.62,.86)],[.024,.022,.02,.024],8,16,'iron',.2),.8,.85,1)]
    o+=[T(blob([caps((0,-.36,.86),(.01,-.37,.42),.045,.075),sph((0,-.37,.38),.11,(1,1,.7))],.02,360,'ice',.3,1,noise_=.012,nf=9),1,1,1)]+[ice_((.03*math.sin(a),-.36+.03*math.cos(a),.86),(.06*math.sin(a),-.36+.06*math.cos(a),.5+.06*math.sin(a*3)),.02,seg=5) for a in [i*1.05 for i in range(6)]]
    o+=[T(box('wall',(0,-.4,.14),(.9,.62,.3),ts=.9,bv=.03),.8,.8,.95),T(cyl('ice',(0,-.4,.3),(.68,.46,.02),ts=.4,seg=16),1,1,1),T(lathe([(.17,.44),(.18,.45),(.15,.3),(.13,.29)],18,'planks',.3),.8,.6,.5)]; xf(o[-1],(.0,-.38,-.0)); return o
FT_=dict(aod=1.1,floor=.32,cut=0)
def fir_(h,r0,rows,seed,ts=.9): # every bough with its own pillow on
    r=random.Random(seed); o=[T(tube([(0,0,-.2),(.02,0,h*.45),(0,0,h*.97)],[r0*.13,r0*.085,.02],9,8,'bark',.6),.8,.7,.75)]; g=[];s=[]
    for j in range(rows):
        t=j/(rows-1); z=h*(.13+.83*t); R_=r0*(1-t)**.86+.05; n=max(4,int(9*(1-t)+3)); ph=j*1.9
        for i in range(n):
            a=ph+i*2*pi/n+r.uniform(-.12,.12); L=R_*r.uniform(.86,1.1); d=V((math.sin(a),math.cos(a),0)); dr=.34+.12*(1-t); up=.12*h/rows; p0=V((0,0,z+up)); p1=p0+d*L*.55+V((0,0,-dr*L*.36)); p2=p0+d*L+V((0,0,-dr*L*.62)); w=L*.3/max(1,n/9)+.05
            g.append(tube([p0,p1,p2],[w*.35,w*1.15,w*.1],5,5,'fir',ts,.36,cap=False,mod=lambda q,t_:1+.2*math.sin(t_*30+q*2+i)))
            for k in range(2): u=.5+.26*k; q=p0.lerp(p2,u)+V((0,0,-.02)); e=q+d.cross(V((0,0,1)))*(w*1.25)*(1 if k%2 else -1)+d*w*.8+V((0,0,-w*.6)); g.append(tube([q,e],[w*.5,.012],3,2,'fir',ts,.4,cap=False))
            if r.random()<.86: s.append(tube([p0.lerp(p1,.5)+V((0,0,w*.24)),p1+V((0,0,w*.38)),p0.lerp(p2,.93)+V((0,0,w*.14))],[w*.42,w*.9,w*.18],5,5,'snow',1.0,.42,cap=False,mod=lambda q,t_:1+.13*math.sin(t_*17+i+q*2)))
    o+=[T(q,.92,1,1) for q in g]+[T(q,*SNOW) for q in s]+[T(blob([sph((0,0,h*.985),.1*r0**.5,(1,1,1.1))],.03,80,'snow',.5,1),*SNOW)]; return o
@p6(**FT_)
def ds_fir1(): return fir_(5.4,1.75,8,3)
@p6(**FT_)
def ds_fir2(): return fir_(8.6,2.5,10,7,1.2)
@p6(**FT_)
def ds_fir3(): return fir_(2.5,.95,5,5,.6)
@p6(aod=.8,floor=.55,cut=0)
def ds_drift1(): return [drift([(0,0,1.5,.8,.42),(.9,.25,1.0,.6,.3),(-1.0,-.1,.9,.6,.26)],.07,520,.04,1.1,1)]
@p6(aod=.8,floor=.55,cut=0)
def ds_drift2(): return [drift([(0,0,2.6,1.3,.8),(1.7,.5,1.5,1.0,.5),(-1.6,.2,1.7,1.0,.55),(.4,-.7,1.6,.8,.34)],.1,900,.07,1.3,4)]
@p6(aod=.8,floor=.55,cut=0)
def ds_drift3(): return [drift([(0,0,.75,.6,.2),(.4,.1,.5,.4,.13)],.045,260,.02,.9,7)]
@p6(aod=.8,floor=.5,cut=0)
def ds_bank(): # a drift with a lip on it, four metres long: what the wind leaves along a wall. The steep side is -Y
    vs=[];uv=[];fs=[]; nx,ny=24,14
    for i in range(nx+1):
        x=-2.1+4.2*i/nx; e=math.sin(pi*i/nx)**.5; h=.78*e*(1+.14*math.sin(x*2.1)); 
        for j in range(ny+1): t=j/ny; y=.95-1.55*t; z=h*(math.sin(min(1,t*1.18)*pi/2)**1.5 if t<.85 else max(0,1-((t-.85)/.15)**1.6)); y-=.12*math.sin(pi*max(0,min(1,(t-.6)/.4)))*e; vs.append((x,y+.05*math.sin(x*3),z-.04)); uv.append((x/1.1,t*1.6))
    for i in range(nx):
        for j in range(ny): a=i*(ny+1)+j; fs.append((a,a+1,a+ny+2,a+ny+1))
    q=mk('b',vs,fs,'snow',uv); q.data.update()
    if sum(p.normal.z*p.area for p in q.data.polygons)<0: flip(q)
    rough(q,.03,2.2,3); return [T(q,*SNOW)]
@p6(aod=.5,floor=.35)
def ds_line_(): pass
del P6['ds_line_']
@p6(aod=.6,floor=.4,cut=0)
def ds_wash2(): # it was hung out at three. By four you could have knocked on it
    o=[T(tube([(s*2.6,0,-.1),(s*2.62,0,2.0)],[.06,.05],8,4,'beam',.5),.75,.55,.5) for s in(-1,1)]+[T(tube([(-2.6,0,1.95),(0,0,1.78),(2.6,0,1.95)],[.009]*3,5,20,'straw',.1),1,.8,.6)]
    def board(x,pts,c,rot=0,mat='cloth',th=.035): q=flat(mat,pts,0,th,c,.4); return [xf(q,(x,0,1.79+.012*abs(x)),(rot,0,0))]
    shirt=[(-.14,0),(-.42,-.05),(-.62,-.42),(-.5,-.48),(-.34,-.24),(-.33,-.86),(.33,-.84),(.33,-.24),(.48,-.5),(.6,-.44),(.42,-.05),(.14,0)]; johns=[(-.25,0),(.25,0),(.3,-.42),(.28,-1.02),(.1,-1.04),(.02,-.46),(-.04,-.46),(-.14,-1.06),(-.31,-1.02),(-.31,-.42)]
    o+=board(-1.65,shirt,(1,.97,.92),.1)+board(-.35,johns,(1,.36,.32),-.16)+board(.85,[(-.4,0),(.4,0),(.42,-.72),(-.41,-.7)],(.55,.7,1),.06)+board(1.85,[(-.09,0),(.09,0),(.09,-.34),(.2,-.42),(.16,-.5),(-.02,-.47),(-.08,-.36)],(1,.85,.35),.2)+board(2.12,[(-.09,0),(.09,0),(.09,-.34),(.2,-.42),(.16,-.5),(-.02,-.47),(-.08,-.36)],(1,.85,.35),-.1)
    for x0,x1,z,sd in((-1.98,-1.33,.93,1),(-.66,-.05,.74,2),(.44,1.27,1.09,3)): o+=icicles(x0,x1,0,z,8,.26,sd)
    for x in(-1.8,-1.5,-.55,-.15,.5,1.2,1.85,2.12): o.append(T(box('planks',(x,0,1.83+.012*abs(x)),(.022,.03,.11),ts=.1,bv=.004),1,.8,.6))
    o+=[T(tube([(x0,0,1.8+.02*abs(x0)),((x0+x1)/2,0,1.83),(x1,0,1.8+.02*abs(x1))],[.02,.034,.02],7,10,'snow',.4,.8),*SNOW) for x0,x1 in((-2.0,-1.3),(-.6,-.1),(.45,1.25))]; return o
@p6(aod=.5,floor=.35)
def ds_gate(): # the garden gate, with eleven winters leaning on it. opens on x
    o=[]; 
    for s in(-1,1): o+=[T(rough(box('wall',(s*1.35,0,.75),(.6,.6,1.7),ts=1.0,bv=.03),.012,5,2),.85,.85,1),T(box('flag',(s*1.35,0,1.64),(.76,.76,.12),ts=.8,bv=.02),.9,.9,1),T(rough(prim('ico','rock',(s*1.35,0,1.92),(.44,.44,.44),ts=.4,sub=2),.012,9,1),.9,.9,1.05)]
    return o
@p6(aod=.4,floor=.35,cut=0)
def ds_gateleaf(): # one leaf, hinge at x=0, a metre wide
    return [T(box('planks',(.09+.165*i,0,.62+.1*math.sin(i*.62)),(.12,.04,1.1+.2*math.sin(i*.62)),ts=.7,bv=.012),.62,.72,.95) for i in range(6)]+[T(box('beam',(.5,.035,z),(1.0,.05,.1),ts=.6),.55,.64,.88) for z in(.3,.95)]+[T(box('beam',(.5,.04,.62),(.08,.04,1.05),(0,.92,0),ts=.6),.55,.64,.88)]
@p6(aod=.3,floor=.35,cut=0)
def ds_robin(): # it has got a great deal to say, and has been doing so since four
    o=[T(blob([sph((0,.0,.075),.05,(.95,1.15,.98)),sph((0,-.038,.125),.034),caps((0,.04,.075),(0,.085,.08),.03,.012)],.0065,620,'hair',.05,1),.62,.46,.36),T(blob([sph((0,-.032,.082),.041,(.92,.78,1.05)),sph((0,-.056,.118),.024,(1,.7,1))],.006,360,'hair',.04,1),1,.26,.08),T(blob([sph((0,-.012,.048),.034,(.95,1,.7))],.0065,160,'hair',.04,1),1,.97,.92)]
    o+=[T(tube([(0,-.07,.126),(0,-.088,.123)],[.0062,.0008],5,3,'velvet',.02),.12,.1,.1),T(flat('hair',[(-.012,0),(.012,0),(.015,.075),(-.015,.075)],0,.004),.5,.38,.3)]+[prim('sph','eye_dark',(s*.021,-.058,.134),(.0085,.0085,.0095),ts=.1,seg=8) for s in(-1,1)]+[prim('sph','eye_white',(s*.0235,-.0615,.1365),(.0026,)*3,ts=.1,seg=5) for s in(-1,1)]; xf(o[4],(0,.075,.078),(pi/2+.12,0,pi))
    o+=[T(tube([(s*.044,-.01,.092),(s*.052,.03,.078),(s*.034,.08,.07)],[.016,.02,.003],7,8,'hair',.04,.4),.5,.38,.3) for s in(-1,1)]+[T(tube([(s*.014,-.004,.036),(s*.016,-.008,.004)],[.0022]*2,4,3,'velvet',.02),.5,.26,.16) for s in(-1,1)]+[T(tube([(s*.016,-.006,.004),(s*.016+q,-.024 if q or 1 else 0,.002)],[.0018,.0008],4,2,'velvet',.02),.5,.26,.16) for s in(-1,1) for q in(-.009,0,.009)]; return o
@p6(aod=.4,floor=.35)
def ds_table2(): # somebody still puts something out
    return [T(tube([(0,0,-.1),(.01,0,1.1)],[.05,.045],8,4,'beam',.4),.8,.6,.5),T(box('planks',(0,0,1.14),(.6,.46,.04),ts=.5),.9,.66,.55)]+[T(box('beam',(x,y,1.18),(w,d,.05),ts=.4),.75,.52,.45) for x,y,w,d in((0,.23,.62,.03),(0,-.23,.62,.03),(.3,0,.03,.46),(-.3,0,.03,.46))]+[T(tube([(s*.05,0,.8),(s*.24,0,1.1)],[.025,.025],6,2,'beam',.3),.75,.52,.45) for s in(-1,1)]+[T(prim('sph','wax',(.1,.04,1.17),(.11,.09,.03),ts=.1,seg=8),1,.85,.5)]
@p6(aod=.4,floor=.35)
def ds_scuttle(): # coal, half gone
    r=random.Random(2); return [T(lathe([(.0,.02),(.15,.02),(.2,.3),(.235,.42),(.225,.42),(.19,.3),(.14,.05),(0,.05)],20,'copper',.4,lambda a,t,q,h:(q*math.sin(a),-q*math.cos(a),h+.1*max(0,math.cos(a))*(h/.42)**2)),.9,.8,.8),tube([(-.21,.0,.34),(-.16,.02,.56),(.16,.02,.56),(.21,0,.34)],[.011]*4,6,16,'iron',.1)]+[coal_((r.uniform(-.12,.12),r.uniform(-.12,.12),.27+r.uniform(0,.08)),r.uniform(.04,.065),i) for i in range(17)]+[coal_((.3+.09*i,-.14+.06*(i%2),.04),.045,i+4) for i in range(3)]
@p6(**KS)
def k_mitten2(): return [xf(q,(0,0,0),(0,0,0),(-1,1,1)) for q in k_mitten()]
@p6(**KS)
def k_carrot(): L=till_nose(.13,'carrot'); return lean([xf(q,(0,0,.27),(-pi/2+.0,0,0)) for q in L[:1]]+[T(prim('ico','wax',(.03,-.035,.17),(.04,.03,.045),ts=.1,sub=1),1,.8,.5)]+[T(tube([(0,0,.16),(s*.03,0,.215),(s*.07,.0,.23-.02*abs(s))],[.007,.005,.001],5,6,'leaf',.05),.5,1,.4) for s in(-1,0,.8)],-.1)
@p6(**KS)
def k_globe(): # there is a house in it with one window lit
    o=[T(lathe([(.0,0),(.082,0),(.088,.012),(.07,.034),(.074,.046),(.0,.05)],24,'beam',.15),.7,.46,.4),T(lathe([(.05,.05),(.078,.075),(.086,.125),(.07,.175),(.03,.2),(0,.204)],26,'jar',.2),1,1,1),drift([(0,0,.066,.066,.016),(.02,.02,.04,.03,.012)],.006,220,.002,.15)]; xf(o[-1],(0,0,.058)); o+=[T(box('plaster',(-.008,0,.088),(.044,.036,.034),ts=.1,bv=0),1,.9,.8),prim('box','win_amber',(-.008,-.019,.09),(.014,.002,.016),ts=.05)]+[T(box('snow',(-.008+s*.013,0,.112),(.036,.05,.008),(0,s*.75,0),ts=.1,bv=.002),*SNOW) for s in(-1,1)]+[T(lathe([(.016,.066),(.002,.11)],8,'fir',.05),1,1,1)]; xf(o[-1],(.04,.012,0)); return o
@p6(**KS)
def k_order(): return lean([box('paper',(0,0,.115),(.17,.004,.22),ts=.3,bv=0),T(prim('cyl','wax',(.045,-.006,.04),(.05,.05,.01),(pi/2,0,0),.05,seg=14),1,.18,.16)]+[scr(0,.195,.1,c=(.4,.1,.1))]+[scr(-.005*(i%3),.165-.018*i,.13-.03*(i%3)) for i in range(5)]+bow(.045,-.014,.02,.014,(.3,.4,1)),-.18)
@p6(**KS)
def k_rfeather(): return lean([T(tube([(0,0,.01),(.006,0,.09),(-.004,0,.2),(-.03,0,.25)],[.0035,.003,.002,.0006],5,10,'bone',.05),1,.95,.85)]+[T(tube([(.003*s,0,.07+.011*i),(s*(.018+.016*math.sin(pi*i/15)),0,.088+.011*i),(s*(.03+.026*math.sin(pi*i/15)),0,.112+.011*i)],[.0055,.005,.001],4,5,'hair',.03,.35),*((1,.24,.08) if i>5 else (.7,.5,.4))) for i in range(15) for s in(-1,1)],-.16)
if __name__=='__main__':
    import traceback,fnmatch
    names=[n for n in P6 if not sys.argv[1:] or any(fnmatch.fnmatch(n,a) for a in sys.argv[1:])]
    for n in names:
        f,o=P6[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
