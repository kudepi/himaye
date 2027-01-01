# Snow, part six: what he had in his hand, and the inside of somebody.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props10 import *
P11={}
def p11(**o):
    def d(f): P11[f.__name__]=(f,o); return f
    return d
STN=(.66,.68,.92); SLT=(.42,.46,.8); HAY=(1.05,.84,.46)
def icic(x,y,z,L,r,k=0,m='ice'): # one of them, with the lumps that a night puts on it
    n=7; return T(tube([(x+.05*r*math.sin(k+i*1.3),y+.05*r*math.cos(k*2+i),z-L*i/n) for i in range(n+1)],[r*(1-(i/n)**1.15)*(1+.13*math.sin(k*3+i*2.4))+.004 for i in range(n+1)],9,16,m,.9,cap=True),1,1,1)
def bars(seed,n,w):
    R=random.Random(seed); o=[]
    for i in range(n): x=(i-(n-1)/2)*w/n+R.uniform(-.12,.12); L=R.uniform(3.4,5.6)*(1-.22*abs(i-(n-1)/2)/n); r=R.uniform(.24,.36); o+=[icic(x,R.uniform(-.15,.15),.3,L,r,i+seed)]+[icic(x+R.uniform(-.3,.3),R.uniform(-.3,.3),.2,L*R.uniform(.25,.5),r*.45,i*2+seed) for _ in range(2)]
    g_=blob([sph((x*w/2*.9,.05*math.sin(x*5),.35+.12*math.sin(x*7+seed)),.46,(1.1,1,.7)) for x in(-1,-.6,-.2,.2,.6,1)],.09,700,'snow',.9,2,noise_=.05,nf=3); o.append(T(g_,*SNOW)); return o
@p11(aod=.6,ground=False,floor=.5,cut=0)
def ds_bars1(): return bars(3,5,2.9)
@p11(aod=.6,ground=False,floor=.5,cut=0)
def ds_bars2(): return bars(8,4,2.5)
@p11(aod=1.0,floor=.3,cut=1.4)
def ds_steeple(): # it was on a church on Wednesday. The clock has gone on, out of habit
    o=[]; H=2.9; W_=1.42
    b=prim('box','wall',(0,0,H/2-.6),(2*W_,2*W_,H+1.2),ts=1.5,bevel=.03); tess(b,.42); rough(b,.02,3,4); o.append(T(b,*STN))
    for sx in(-1,1):
        for sy in(-1,1): # quoins
            for k in range(8): o.append(T(prim('box','handstone',(sx*(W_-.1),sy*(W_-.1),-.2+k*.4),(.34 if k%2 else .5,.5 if k%2 else .34,.37),ts=.7,bevel=.04),STN[0]*1.12,STN[1]*1.12,STN[2]*1.1))
    o.append(T(prim('box','handstone',(0,0,H+.02),(2*W_+.36,2*W_+.36,.2),ts=.9,bevel=.05),*STN)); o.append(T(prim('box','handstone',(0,0,1.02),(2*W_+.2,2*W_+.2,.13),ts=.9,bevel=.04),*STN))
    for q in range(4): # a clock to each side, and the louvres under it
        a=q*pi/2; L=[]
        L.append(T(lathe([(0,.0),(.62,.0),(.66,.02),(.72,.07),(.74,.0)],36,'plaster',.8),1.1,1.05,.95)); L.append(T(lathe([(.68,.0),(.72,.09),(.79,.09),(.83,.0)],36,'brass',.4),1,1,1))
        for h in range(12): c=h*pi/6; L.append(T(prim('box','iron',(.54*math.sin(c),.54*math.cos(c),.03),(.035 if h%3 else .06,.13 if h%3 else .17,.02),(0,0,-c),.2),.2,.2,.3))
        for c,l,w in((.62,.44,.045),(2.5,.3,.065)): L.append(T(prim('box','iron',(.5*l*math.sin(c),.5*l*math.cos(c),.055),(w,l,.02),(0,0,-c),.2),.16,.15,.25))
        L.append(prim('sph','brass',(0,0,.06),(.1,.1,.06),ts=.2,seg=10))
        for e in L: xf(e,(0,0,0),(pi/2,0,0)); xf(e,(0,-W_-.015,2.05),(0,0,0)); xf(e,(0,0,0),(0,0,a)); o.append(e)
        M=[T(prim('box','eye_dark',(0,-W_+.02,.42),(.9,.1,.8),ts=1),1,1,1)]+[T(prim('box','wood',(0,-W_-.02,.12+k*.13),(.9,.16,.03),(.6,0,0),.5),.6,.55,.62) for k in range(6)]+[T(tube([(-.52,-W_-.03,.0),(-.52,-W_-.03,.55),(0,-W_-.03,.93),(.52,-W_-.03,.55),(.52,-W_-.03,.0)],[.075]*5,7,20,'handstone',.5,up=(0,1,0)),*STN)]
        for e in M: xf(e,(0,0,0),(0,0,a)); o.append(e)
    # the spire: shingles, and a good many of them have been to sea
    n=8; Z0=H+.12; Zt=H+4.9; rr=lambda z:lerpz(z,Z0,Zt,1.62,.05)
    core=lathe([(1.6,Z0),(.05,Zt)],8,'wood',.8); o.append(T(core,.2,.2,.36))
    R=random.Random(4)
    for row in range(23):
        z=Z0+row*.205; r=rr(z); m=max(5,int(r*2*pi/.21))
        for i in range(m):
            a=(i+.5*(row%2))*2*pi/m; f=math.cos(pi/n)/math.cos((a%(2*pi/n))-pi/n); x,y=r*f*math.sin(a),-r*f*math.cos(a)
            if R.random()<.035: continue
            k=R.uniform(.72,1.12); o.append(T(prim('box','wood',(x,y,z+.1),(.2,.035,.285),(-.31+R.uniform(-.05,.05),R.uniform(-.05,.05),a),.4),SLT[0]*k,SLT[1]*k,SLT[2]*k))
    o+=[T(prim('sph','brass',(0,0,Zt+.02),(.24,.24,.2),ts=.2,seg=12),1,1,1),B0(tube([(0,0,Zt),(.02,.01,Zt+.6),(.13,.02,Zt+1.02)],[.035,.028,.02],6,8,'iron',.3),(.3,.3,.4))]
    for a in range(4): c=a*pi/2; o.append(B0(tube([(.02,.01,Zt+.42),(.02+.3*math.cos(c),.01+.3*math.sin(c),Zt+.42)],[.016,.012],5,3,'iron',.2),(.3,.3,.4)))
    # the cock, who has not been told which way
    ck=[prim('sph','brass',(.13,.02,Zt+1.2),(.42,.09,.26),ts=.2,seg=14),tube([(.28,.02,Zt+1.24),(.38,.02,Zt+1.42),(.4,.02,Zt+1.5)],[.1,.06,.045],7,6,'brass',.2,flat=.4),prim('cone','brass',(.49,.02,Zt+1.49),(.06,.04,.12),(0,1.57,0),.1,seg=6)]+[tube([(-.02,.02,Zt+1.22),(-.18-.04*k,.02,Zt+1.42+.06*k),(-.34-.02*k,.02,Zt+1.34+.1*k),(-.4,.02,Zt+1.18+.12*k)],[.05,.045,.03,.006],5,10,'brass',.2,flat=.3) for k in range(4)]+[prim('sph','brass',(.36+.03*k,.02,Zt+1.57+.012*(1-abs(k-1))),(.045,.02,.07),ts=.1,seg=6) for k in range(3)]
    o+=[T(e,1.05,.92,.7) for e in ck]; return o
def lerpz(z,a,b,x,y): return x+(y-x)*(z-a)/(b-a)
def B0(o,c): return T(o,*c)
@p11(aod=.8,floor=.3,cut=1.2)
def ds_rick(): # half a winter's hay, with somebody's ladder against it
    R=random.Random(9); o=[]; pr=[(1.28,-.4),(1.36,.2),(1.5,.9),(1.58,1.5),(1.5,1.72)]
    b=lathe(pr,34,'thatch',.8,lambda a,t,r,z:(r*(1+.035*math.sin(a*5+z*2)),z)); rough(b,.05,5,2); o.append(T(b,*HAY))
    for k in range(260): # what sticks out of it
        a=R.uniform(0,2*pi); z=R.uniform(0,1.6); r=1.3+.17*z+R.uniform(-.02,.05); L=R.uniform(.16,.42); d=R.uniform(-.5,.5); x,y=r*math.sin(a),-r*math.cos(a); o.append(T(tube([(x,y,z),(x*1.05+.3*d*math.cos(a)*L,y*1.05+.3*d*math.sin(a)*L,z-L*.55),(x*1.07+.5*d*math.cos(a)*L,y*1.07+.5*d*math.sin(a)*L,z-L)],[.016,.012,.003],3,3,'thatch',.3),HAY[0]*R.uniform(.7,1.15),HAY[1]*R.uniform(.7,1.12),HAY[2]*R.uniform(.7,1.1)))
    for row,(r0,z0,r1,z1) in enumerate(((1.86,1.42,1.2,2.1),(1.45,1.85,.78,2.55),(.98,2.3,.3,3.0))): # the thatch on the top of it, in three coats
        t=lathe([(r0-.12,z0-.02),(r0,z0),(r0*.985,z0+.13),((r0+r1)/2+.1,(z0+z1)/2+.08),(r1,z1)],44,'thatch',.6,lambda a,t_,r,z:(r*(1+.018*math.sin(a*23)),z+.05*math.sin(a*11+row)*(1 if t_<.4 else 0))); rough(t,.025,9,row); o.append(T(t,HAY[0]*.8,HAY[1]*.76,HAY[2]*.8))
        for i in range(26): a=i*2*pi/26+row*.1; x,y=math.sin(a),-math.cos(a); o.append(T(tube([(r0*.99*x,r0*.99*y,z0+.05),(r0*1.02*x,r0*1.02*y,z0-.08-.12*abs(math.sin(i*2.1)))],[.05,.01],4,2,'thatch',.3),HAY[0]*.9,HAY[1]*.84,HAY[2]*.8))
        o.append(T(tube([((r0+.02-.2)*math.sin(a),-(r0+.02-.2)*math.cos(a),z0+.29+.012*math.sin(a*40)) for a in [i*2*pi/48 for i in range(49)]],[.022]*49,5,96,'rope',.2),.9,.74,.5))
    o.append(T(tube([(0,0,2.92),(.02,0,3.2),(.09,.02,3.42),(.2,.03,3.5)],[.16,.1,.07,.015],8,10,'thatch',.3,mod=lambda a,t:1+.14*math.sin(a*3+t*20)),*HAY)) # the finishing touch
    for s in(-1,1): o.append(T(tube([(s*.23-.7,-2.35,-.1),(s*.19-.7,-1.42,2.5)],[.04,.034],6,5,'wood',.4),.62,.5,.5))
    for k in range(7): t=.1+k*.135; o.append(T(tube([(-.7-.22,-2.35+.93*t,-.1+2.6*t),(-.7+.22,-2.35+.93*t,-.1+2.6*t)],[.024,.024],5,2,'wood',.3),.6,.48,.46))
    o.append(T(tube([(1.2,-1.75,-.1),(1.05,-1.15,1.62)],[.026,.024],6,4,'wood',.3),.72,.56,.46)); o+=[T(tube([(1.05,-1.15,1.62),(1.05+dx,-1.12,1.7),(1.035+dx*1.2,-1.02,2.0)],[.016,.014,.004],5,5,'iron',.2),.4,.4,.5) for dx in(-.1,0,.1)]
    return o
@p11(aod=.9,ground=False,floor=.42,rays=30,cut=0)
def ds_den(): # the inside of somebody. 1.5 across. You can see where he has been rolled
    def wall(a,t,r,z): k=1+.028*math.sin(z*17+math.sin(a*2)*1.5)+.02*math.sin(a*9+z*5); return (r*k,z)
    w=lathe([(1.5,-.12),(1.56,.25),(1.52,.62),(1.36,1.0),(1.04,1.36),(.62,1.6),(.2,1.7),(0,1.71)],46,'snow',.8,wall,face='in'); rough(w,.03,4,7); o=[T(w,.9,.94,1.08)]
    f=lathe([(0,.03),(.7,.0),(1.3,.04),(1.62,.2)],40,'snow',.8,face='up'); rough(f,.03,3,2); o.append(T(f,.92,.95,1.06))
    R=random.Random(3)
    for k in range(17): # what got rolled up with it
        a=R.uniform(.5,5.8); z=R.uniform(.35,1.25); r=1.53-.35*max(0,z-.5)**1.3; x,y=r*math.sin(a),-r*math.cos(a); m=k%3
        if m==0: o.append(T(tube([(x,y,z),(x*.93+.05,y*.93,z-.08),(x*.9,y*.9+.06,z-.2)],[.012,.009,.003],4,5,'bark',.2),.7,.55,.5))
        elif m==1: # last year's. Oak
            nn=26; vs=[(0,-.012,0)]; 
            for j in range(nn): b=j*2*pi/nn; rr=.052*(1+.30*math.cos(b*7))*(1-.18*math.cos(b)); vs.append((rr*math.sin(b),.02*math.sin(b*2)*abs(math.sin(b)),1.55*rr*-math.cos(b)))
            e=mk('leaf',vs,[(0,1+j,1+(j+1)%nn) for j in range(nn)],'skin',[(.5+v[0]*6,.5+v[2]*5) for v in vs]); st=tube([(0,0,-.07),(.006,.004,-.105),(.016,.004,-.14)],[.004,.003,.003],4,4,'bark',.1); fc=R.uniform(-1,1)
            for q in(e,st): xf(q,(x*.955,y*.955,z),(R.uniform(-.1,.1),fc,a)); o.append(T(q,1.15,.52,.2))
            q=dup(e); flip(q); o.append(q)
        else: o.append(T(prim('ico','rock',(x*.985,y*.985,z),(.07,.06,.05),(a,a,a),.1,sub=1),.7,.7,.9))
    # roots, and where they come from: there is an onion in the roof
    o.append(T(lathe([(.0,1.42),(.07,1.44),(.115,1.5),(.12,1.56),(.08,1.63),(.0,1.69)],18,'skin',.2,lambda a,t,r,z:(r*(1+.03*math.sin(a*9)),z)),1.1,.72,.42))
    for k in range(11): a=k*2*pi/11; L=.16+.2*abs(math.sin(k*2.7)); o.append(T(tube([(.04*math.sin(a),-.04*math.cos(a),1.45),(.07*math.sin(a)+.02*math.sin(k*5),-.07*math.cos(a),1.45-L*.5),(.075*math.sin(a+.4),-.08*math.cos(a),1.45-L)],[.008,.006,.0015],4,6,'hair',.1),1.15,1.05,.85))
    for k in range(9): a=.6+k*.62; r=1.18-.1*(k%3); o.append(icic(r*math.sin(a),-r*math.cos(a),1.26+.07*(k%2),.1+.12*abs(math.sin(k*1.7)),.018,k))
    o.append(T(blob([sph((-.75,.55,.04),.34,(1.2,1,.55)),sph((-.95,.3,.02),.3,(1,1,.6))],.05,420,'snow',.7,2,noise_=.02,nf=4),.95,.97,1.06)) # something to put a lamp on
    return o
@p11(aod=.7,floor=.4,cut=0)
def ds_hut(): # the outside of him, when he has let himself go
    from chars6 import snowball_,stick
    a=snowball_((0,0,.98),1.32,3,3400,.9,12,16); b=snowball_((.05,.02,2.45),.86,9,2200,.93,9,12); o=[*(a if isinstance(a,list) else [a]),*(b if isinstance(b,list) else [b])]
    o.append(T(rough(tube([(.98*math.sin(q),-.98*math.cos(q),2.0+.05*math.sin(q*3)) for q in [k*2*pi/22 for k in range(23)]],[.2]*23,9,46,'snow',.7),.05,3,2),*SNOW))
    for k in range(3): q=.05*math.sin(k*3); o.append(T(sharp(rough(prim('ico','rock',(q,-.86+.0*k-(.12 if k==0 else .02),2.75-.42*k),(.2,.14,.19),(k,k*2,0),ts=.1,sub=2),.03,6,k),28),.24,.22,.34))
    for s in(-1,1): o.append(T(tube([(s*.7,-.1,2.7),(s*1.35,-.75,2.35),(s*1.25,-1.42,1.75),(s*.62,-1.72,1.45)],[.075,.06,.05,.03],8,14,'bark',.4,mod=lambda q,t:1+.12*math.sin(q*3+t*17)),.8,.62,.56)); o+=[T(tube([(s*.62,-1.72,1.45),(s*(.62-.2*math.cos(f)),-1.76,1.45+.22*math.sin(f)),(s*(.62-.34*math.cos(f)),-1.72,1.45+.36*math.sin(f))],[.026,.02,.004],5,5,'bark',.2),.8,.62,.56) for f in(-.7,.05,.8)]
    return o
# ================================================================ for the shelf
KS=dict(aod=.12,rays=16,floor=.38,cut=0)
@p11(**KS)
def k_mitten2(): # the other one
    from props4 import k_mitten
    return [xf(q,(0,0,0),(0,0,0),(-1,1,1)) for q in k_mitten()] if False else k_mitten()+[T(tube([(-.05,-.0,.03),(-.1,.01,.05),(-.12,.015,.02),(-.09,.02,.004),(-.13,.03,.003)],[.0055,.006,.006,.0055,.003],6,16,'cloth',.03),1.5,1.35,1.2)]
@p11(**KS)
def k_carrot(): # there is a bite out of it
    from chars6 import hole
    o=[T(lathe([(.0,.0),(.006,.004),(.016,.05),(.026,.11),(.034,.16),(.03,.176),(.0,.18)],20,'skin',.06,lambda a,t,r,z:(r*(1+.05*math.sin(z*190)+.03*math.sin(a*3+z*40)),z)),1.6,.62,.18)]
    for k in range(6): a=k*pi/3; o.append(T(tube([(.012*math.cos(a),.012*math.sin(a),.172),(.03*math.cos(a),.03*math.sin(a),.21+.01*(k%2)),(.055*math.cos(a+.4),.055*math.sin(a+.4),.235+.016*(k%3))],[.004,.006,.002],5,6,'velvet',.05,flat=.6),.35,.75,.3))
    hole(o[0],lambda c:(c.x-.034)**2+(c.y+.012)**2+(c.z-.1)**2<.022**2); o.append(T(prim('sph','skin',(.0075,-.003,.1),(.036,.036,.04),ts=.05,seg=12),1.9,1.0,.42)); return [xf(q,(0,.02,.004),(-.42,.16,.0)) for q in o]
@p11(**KS)
def k_globe(): # there is a very small house in it, and somebody has left a light on
    o=[T(lathe([(.0,.0),(.078,.0),(.082,.012),(.07,.03),(.06,.046),(.05,.052),(.0,.052)],30,'beam',.08),.75,.5,.42),T(lathe([(.062,.044),(.066,.05),(.062,.056)],30,'brass',.05),1,1,1)]; C_=.118; r=.072
    o+=[T(lathe([(.0,.066),(.05,.064),(.058,.07)],26,'snow',.08,face='up'),1.0,1.04,1.15),T(prim('box','planks',(0,.004,.088),(.046,.034,.036),ts=.05),.75,.5,.42),T(prim('box','win_amber',(-.01,-.0135,.09),(.011,.002,.013),ts=.05),1,1,1),T(prim('box','win_amber',(.011,-.0135,.09),(.011,.002,.013),ts=.05),1,1,1)]
    for s in(-1,1): o.append(T(prim('box','snow',(s*.015,.004,.117),(.041,.044,.007),(0,s*.72,0),ts=.05),1.05,1.08,1.18))
    o.append(T(prim('box','brick',(.012,.01,.128),(.009,.009,.022),ts=.03),.8,.5,.45))
    for x,y,h in((-.04,.012,.045),(.041,.0,.036),(.03,.026,.05)):
        for k in range(3): o.append(T(prim('cone','velvet',(x,y,.07+h*(.32+.26*k)),(.026-.006*k,.026-.006*k,h*.44),ts=.05,seg=9),.2,.42,.38)); o.append(T(prim('cone','snow',(x,y,.07+h*(.43+.26*k)),(.015-.003*k,.015-.003*k,h*.2),ts=.05,seg=9),1.1,1.12,1.2))
    q=random.Random(3)
    for k in range(26):
        a,b_,rr=q.uniform(0,2*pi),q.uniform(-.5,1.3),q.uniform(.2,.88)*r; o.append(prim('ico','glow_white',(rr*math.cos(a)*math.cos(b_),rr*math.sin(a)*math.cos(b_),C_+rr*math.sin(b_)*.9),(.0032,.0032,.0032),sub=1))
    # the glass: only where it catches the light
    for a0,a1,z0,w in((2.2,3.1,.035,.006),(2.35,2.8,.047,.0035),(5.4,5.9,-.02,.004)): o.append(T(tube([(math.sqrt(max(0,r*r-z0*z0))*1.02*math.cos(a0+(a1-a0)*k/8)*-1,-abs(math.sqrt(max(0,r*r-z0*z0))*1.02*math.sin(a0+(a1-a0)*k/8)),C_+z0) for k in range(9)],[w*math.sin(pi*(k+.6)/9.4) for k in range(9)],5,9,'glow_white',.05,flat=.4),1,1,1))
    o.append(T(tube([(r*math.cos(t),0,C_+r*math.sin(t)) for t in [k*2*pi/40 for k in range(41)]],[.0016]*41,4,80,'ice',.1),1,1,1)); return o
@p11(**KS)
def k_order(): # it has got a hole in it where somebody has stopped holding still
    from props4 import lean,flat,scr
    P=[T(flat('paper',[(-.085,.0),(-.02,.004),(.0,.0),(.03,.006),(.085,.0),(.088,.11),(.08,.2),(.02,.214),(-.03,.208),(-.084,.212),(-.09,.1)],.0,.005,ts=.12),1.45,1.38,1.2)]+[scr(0,.182,.1),scr(-.012,.165,.07)]+[T(box('velvet',(x,-.006,.115),(w,.003,.034),ts=.1,bv=0),.1,.08,.2) for x,w in((-.052,.008),(-.03,.008),(-.041,.022),(-.004,.02),(.022,.008),(.03,.018),(.054,.016))]+[scr(0,.076,.12),scr(-.01,.06,.1),scr(.005,.044,.11)]
    P+=[T(lathe([(.0,.0),(.02,.0),(.021,.004),(.014,.008),(.0,.007)],18,'wax',.05),.35,.62,1.5)]; xf(P[-1],(.045,-.004,.026),(pi/2,0,0)); P.append(T(prim('ico','ice',(.045,-.012,.026),(.014,.006,.014),sub=1),1.1,1.2,1.3)); return lean(P,-.2)
@p11(**KS)
def k_rfeather(): # red at one end, and then it thinks better of it
    pts=[(0,.0,.0),(.004,0,.05),(.014,0,.11),(.034,0,.17),(.062,0,.215)]; o=[T(tube(pts,[.0032,.003,.0025,.0018,.0008],6,18,'bone',.04),1.2,1.1,1.0)]
    for k in range(46):
        t=.16+.82*k/46; i=min(3,int(t*4)); u_=t*4-i; c=V(pts[i]).lerp(V(pts[i+1]),u_); L=.038*math.sin(pi*min(1,(t-.1)*1.05))**.6*(1 if k%9 else .72)
        for s in(-1,1): d=V((s*.86,-.12,.62+.4*t)); q=c+d*L; m=(c+q)/2+V((0,-.006,.004)); f=(1.5,.42,.2) if t>.5 else (.72,.5,.42) if t>.34 else (1.1,1.0,.94); o.append(T(tube([tuple(c),tuple(m),tuple(q)],[.0026,.0024,.0006],4,4,'hair',.03,flat=.35),*f))
    return [xf(q,(-.02,.02,.004),(-.3,.0,.25)) for q in o]
@p11(aod=.35,floor=.45)
def ds_tray(): # an egg, with something on its head
    o=[T(prim('box','wood',(0,0,.02),(.56,.38,.022),ts=.3,bevel=.008),.78,.58,.5)]+[T(prim('box','wood',(sx*.275,0,.045),(.02,.38,.05),ts=.3,bevel=.006),.7,.5,.44) for sx in(-1,1)]+[T(prim('box','wood',(0,sy*.185,.045),(.56,.02,.05),ts=.3,bevel=.006),.7,.5,.44) for sy in(-1,1)]
    o.append(T(lathe([(0,.034),(.075,.036),(.112,.05),(.118,.056),(.11,.054),(.07,.044),(0,.044)],28,'plaster',.2),1.1,1.08,1.05)); xf(o[-1],(-.1,.02,0))
    o.append(T(lathe([(0,.044),(.034,.046),(.02,.06),(.018,.07),(.036,.088),(.042,.105),(.038,.105),(.03,.088)],20,'plaster',.1),.5,.7,1.15)); xf(o[-1],(-.1,.02,0)); e=prim('sph','plaster',(-.1,.02,.125),(.062,.062,.08),ts=.1,seg=16); o.append(T(e,1.1,.86,.7))
    c=lathe([(.036,.135),(.039,.142),(.035,.158),(.022,.18),(.006,.192)],22,'wool',.05,lambda a,t,r,z:(r*(1+.05*math.sin(a*11)),z)); xf(c,(-.1,.02,0)); o.append(T(c,1.0,.3,.24)); o.append(T(rough(prim('ico','wool',(-.1,.02,.2),(.03,.03,.03),ts=.03,sub=2),.004,40,1),1.05,.95,.8))
    for i,(x,y,r) in enumerate(((.1,.07,.2),(.13,-.02,-.1),(.09,-.09,.4))): t=prim('box','bread' if False else 'plaster',(x,y,.055+.012*i),(.12,.045,.022),(0,.05,r),ts=.1,bevel=.008); o.append(T(t,1.0,.7,.38))
    o.append(T(lathe([(0,.034),(.032,.036),(.042,.06),(.044,.1),(.04,.1),(.037,.062),(0,.05)],20,'plaster',.1),.9,.92,1.1)); xf(o[-1],(.2,.11,0)); o.append(T(tube([(.243,.11,.09),(.268,.11,.085),(.265,.11,.06),(.242,.11,.055)],[.006]*4,5,8,'plaster',.1),.9,.92,1.1)); o.append(T(tube([(-.02,-.13,.037),(-.12,-.13,.037),(-.17,-.13,.042)],[.005,.004,.013],6,6,'brass',.1,flat=.4),1,1,1)); return o
@p11(aod=.2,ground=False,floor=.5,cut=0)
def ds_goodhat(): # it was on the hook
    from chars6 import goodhat_
    q=.19; o=[T(lathe([(q*1.0,.0),(q*1.2,.01),(q*1.75,.0),(q*1.8,.015),(q*1.2,.03),(q*.9,.03),(q*.86,.13),(q*.6,.18),(0,.185)],34,'straw',.16),1.25,1.0,.6)]
    for b in goodhat_(q,-.27): o.append(b[0] if isinstance(b,tuple) else b)
    return o
if __name__=='__main__':
    import traceback,fnmatch
    for n,(f,o) in P11.items():
        if sys.argv[1:] and not any(fnmatch.fnmatch(n,a) for a in sys.argv[1:]): continue
        reset(); random.seed(1)
        try: finish_prop(n,f(),**o)
        except Exception: traceback.print_exc(); print('FAILED',n)
