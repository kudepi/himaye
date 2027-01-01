# Everybody the winter brought.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from chars5 import *
C6={}
def T(o,*c): return tint(o,c)
def c6(f): C6[f.__name__]=f; return f
SNOW=(1.06,1.08,1.12); COAL=(.17,.16,.22)
# ---------------------------------------------------------------- how to make one
def snowball_(c,r,seed=0,tris=900,flat=.93,pats=7,bits=5): # patted by small hands. You can see where
    R=random.Random(seed); o=prim('ico','snow',(0,0,0),(2*r,2*r,2*r*flat),(R.uniform(0,3),R.uniform(0,3),0),sub=4); rough(o,r*.05,2.2/r*.5,seed); rough(o,r*.016,9/r*.3,seed+5)
    for k in range(pats): # a mitten's worth, pressed in
        a=R.uniform(0,6.28); e=R.uniform(-.5,.8); d=V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)*flat)); q=d*r
        for v in o.data.vertices:
            l=(v.co-q).length; w=r*.34
            if l<w*1.35: k_=l/w; v.co-=d*r*(.045*(1-ssf(.5,1,k_))-.022*ssf(.75,1,k_)*(1-ssf(1,1.35,k_)))
    o.data.update(); n=len(o.data.polygons)
    if n>tris: mod(o,'DECIMATE',ratio=tris/n)
    boxuv(o,1.15); o.data.shade_smooth(); xf(o,c); L=[tint(o,SNOW)]
    for k in range(bits): # grass, a leaf, half a twig: it was rolled across a yard
        a=R.uniform(0,6.28); e=R.uniform(-.9,.7); d=V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)*flat)); q=V(c)+d*r*.985; t=d.cross(V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))).normalized()
        if k%4: L.append(tint(tube([q-t*r*.13,q+d*.008,q+t*r*.16],[.004,.0045,.0015],4,4,'straw',.1),(.8,.75,.5)))
        else: lf=prim('sph','leaf',tuple(q),(r*.17,r*.1,.006),tuple(d.to_track_quat('Z','Y').to_euler()),.08,seg=8); L.append(tint(lf,(3.4,1.7,.7)))
    return L
def ssf(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def coal_(c,r,seed): return tint(sharp(rough(prim('ico','rock',c,(2*r,1.7*r,1.9*r),(seed,seed*2.1,0),ts=.06,sub=1),r*.28,1.2/r,seed),22),COAL)
def stick(pts,r,seed=0,twigs=3): # an arm. It was a branch this morning
    R=random.Random(seed); P=[V(p) for p in pts]; o=[tube(pts,[r*1.15,r,r*.82],7,9,'bark',.12,mod=lambda a,t:1+.16*math.sin(a*2+t*22+seed))]; e=P[-1]; d=(P[-1]-P[-2]).normalized(); s=d.cross(V((0,1,0))).normalized(); f=[]
    for k in range(twigs): u=(k-(twigs-1)/2); q=e+(d*1.0+s*u*.62+V((0,-.22+.1*abs(u),.1*u))).normalized()*(.105-.014*abs(u)); f.append(tube([tuple(e-d*.012),tuple(e.lerp(q,.5)+s*u*.012+V((0,0,.006))),tuple(q)],[r*.66,r*.46,r*.16],5,5,'bark',.1))
    return o,f
# a face, sitting at the origin: the middle of the head is (0,0,0) and he looks along -Y
def till_eyes(r): return [coal_((s*r*.36,-r*.9,r*.2),r*.135,3+s) for s in(-1,1)]+[prim('ico','eye_white',(s*r*.36-r*.035,-r*1.012,r*.255),(r*.05,r*.03,r*.05),sub=1) for s in(-1,1)]
def till_mouth(r,k):
    if k=='1': A=[(-.42,-.2),(-.3,-.34),(-.13,-.42),(.05,-.43),(.23,-.37),(.39,-.23)]
    elif k=='2': A=[(-.3,-.31),(-.16,-.34),(-.01,-.35),(.14,-.33),(.29,-.27)]
    elif k=='3': A=[(-.13,-.27),(.02,-.24),(.15,-.31),(.12,-.44),(-.03,-.47),(-.15,-.39)]
    else: A=[(-.18,-.27),(0,-.21),(.18,-.27),(.24,-.4),(.14,-.52),(-.02,-.56),(-.17,-.51),(-.24,-.39)]
    out=[]
    for i,(x,z) in enumerate(A): y=-math.sqrt(max(.05,1-x*x-z*z))*.985; out.append(coal_((x*r,y*r,z*r),r*(.062 if k!='o' else .055),i+7))
    if k=='o': out.append(prim('sph','eye_dark',(0,-r*.86,-r*.39),(r*.3,r*.1,r*.26),(.35,0,0),.1,seg=10))
    return out
def till_nose(r,k):
    if k=='carrot': o=tube([(0,-r*.8,-r*.02),(r*.02,-r*1.3,r*.01),(r*.06,-r*1.72,-r*.03),(r*.03,-r*2.05,-r*.08)],[r*.155,r*.135,r*.085,r*.012],10,18,'wax',.12,mod=lambda a,t:1+.07*abs(math.sin(t*31+math.sin(a)*.7))-.04); return [T(o,1.5,.62,.2)]+[T(tube([(r*.1*math.sin(a),-r*(1.1+k_*.2),r*.02+r*.1*math.cos(a)),(r*.14*math.sin(a+.4),-r*(1.13+k_*.2),r*.02+r*.15*math.cos(a+.4))],[.0028,.0008],4,2,'straw',.05),1.2,.7,.4) for k_,a in enumerate((.4,2.2,4.3))]
    if k=='peg':
        o=[]
        for s in(-1,1): o.append(T(xf(prim('box','planks',(0,-r*.72,0),(r*.17,r*1.4,r*.13),(0,0,0),.12,.006),(s*r*.0,-r*.62,s*r*.085),(s*.075,0,0)),1.5,1.2,.8))
        o+=[tube([(-r*.12,-r*1.05,0),(0,-r*1.05,r*.17),(r*.12,-r*1.05,0),(0,-r*1.05,-r*.17),(-r*.12,-r*1.05,0)],[r*.018]*5,5,16,'iron',.05),tube([(-r*.12,-r*1.09,0),(0,-r*1.09,r*.17),(r*.12,-r*1.09,0),(0,-r*1.09,-r*.17),(-r*.12,-r*1.09,0)],[r*.018]*5,5,16,'iron',.05)]; return o
    c=lathe([(r*.0,0),(r*.15,0),(r*.16,r*.1),(r*.145,r*.5),(r*.15,r*.62),(r*.12,r*.68),(r*.05,r*.64),(0,r*.62)],14,'wax',.1,lambda a,t,q,h:(q*(1+.07*math.sin(a*3+t*7)),h)); xf(c,(0,-r*.82,0),(pi/2,0,0)); return [T(c,1.5,1.4,1.15),T(tube([(0,-r*1.42,0),(r*.03,-r*1.56,r*.03)],[r*.022,r*.016],5,3,'velvet',.03),.12,.1,.1)]+[T(tube([(r*.12*sx,-r*(1.1+.1*i),-r*.08),(r*.15*sx,-r*(1.1+.1*i),-r*.26-.02*i)],[r*.03,r*.045],6,4,'wax',.1),1.5,1.4,1.15) for i,sx in enumerate((-1,.4,1))]
def till_hat(r,k):
    z=r*.74
    if k=='bucket':
        b=[lathe([(r*.98,z-r*.1),(r*1.03,z-r*.09),(r*.86,z+r*.86),(r*.82,z+r*.88),(r*.8,z+r*.82),(0,z+r*.82)],22,'planks',.24)]+[T(lathe([(q+.002,h),(q+.007,h+.003),(q+.005,h+.022),(q,h+.025)],22,'iron',.2),1.1,1.1,1.25) for q,h in((r*1.005,z+.004),(r*.885,z+r*.66))]
        b+=[tube([(-r*1.02,0,z+.012),(-r*1.08,-r*.35,z-r*.42),(-r*.72,-r*.72,z-r*.98),(0,-r*.86,z-r*1.2),(r*.72,-r*.72,z-r*.98),(r*1.08,-r*.35,z-r*.42),(r*1.02,0,z+.012)],[.0055]*7,5,26,'iron',.1)]+[prim('sph','iron',(s*r*1.02,0,z+.012),(.03,.03,.03),ts=.1,seg=8) for s in(-1,1)]; 
        for e in b: xf(e,(0,0,-z)); xf(e,(0,0,z),(.09,.2,0))
        return b
    if k=='top':
        b=[T(lathe([(r*.8,z-.01),(r*1.1,z-.002),(r*1.38,z+.01),(r*1.46,z+.028),(r*1.42,z+.034),(r*1.1,z+.016),(r*.82,z+.018)],32,'velvet',.24,lambda a,t,q,h:(q,h+.045*abs(math.sin(a))*max(0,(q-r)/(r*.4)))),.3,.26,.46),T(lathe([(r*.84,z+.01),(r*.8,z+r*.35),(r*.76,z+r*.95),(r*.84,z+r*1.5),(r*.8,z+r*1.54),(0,z+r*1.5)],30,'velvet',.24,lambda a,t,q,h:(q*math.sin(a)*(1+.03*math.sin(a*2+t*4)),-q*math.cos(a)+.03*t*t,h+.016*math.sin(a*2)*t)),.3,.26,.46),T(lathe([(r*.835,z+.02),(r*.865,z+.024),(r*.84,z+r*.36),(r*.8,z+r*.37)],30,'cloth',.14),1.4,.95,.25)]
        b+=[T(tube([(r*.8,-r*.3,z+r*.2),(r*.98,-r*.36,z+r*.75),(r*1.12,-r*.2,z+r*1.25),(r*1.45,.05,z+r*1.4)],[.007,.036,.04,.005],7,16,'hair',.1,.22),.5,1.0,1.5)]; 
        for e in b: xf(e,(0,0,-z)); xf(e,(0,.01,z),(-.05,-.16,0))
        return b
    c=[T(lathe([(r*.86,z-r*.34),(r*1.02,z-r*.3),(r*1.05,z+r*.1),(r*.94,z+r*.55),(r*.6,z+r*.86),(r*.2,z+r*.98),(0,z+r)],40,'knit',.12,lambda a,t,q,h:(q*(1+.045*math.sin(a*10)*(1-t*.5)),h)),1.0,.55,1.5),T(lathe([(r*.9,z-r*.38),(r*1.09,z-r*.4),(r*1.12,z-r*.28),(r*1.08,z-r*.16),(r*.98,z-r*.14)],40,'knit',.1,lambda a,t,q,h:(q*(1+.03*math.sin(a*20)),h)),1.6,1.5,1.2),T(rough(prim('ico','hair',(0,0,z+r*1.12),(r*.52,r*.52,r*.46),ts=.09,sub=3),.014,36,3),1.6,1.2,.35)]
    for s in(-1,1): c.append(T(tube([(s*r*1.0,r*.12,z+r*.3),(s*r*1.1,0,z+r*.12),(s*r*1.0,-r*.12,z+r*.3)] if s>0 else [(-r*.98,.05,z+r*.05),(-r*1.12,0,z+r*.25),(-r*.98,-.03,z+r*.4)],[.012,.016,.012],6,8,'knit',.06),1.6,1.5,1.2)) # holes for a spout and a handle, darned round
    for e in c: xf(e,(0,0,-z)); xf(e,(0,0,z),(-.07,.1,0))
    return c
def till_scarf(z,r,c,y=0,tail=(.09,.1)): # round once, and one end left over
    n=30; o=[T(tube([(r*math.sin(k*2*pi/n),y-r*math.cos(k*2*pi/n),z+.012*math.sin(k*1.3)) for k in range(n+1)],[.042]*(n+1),10,72,'knit',.1,.78,mod=lambda a,t:1+.08*math.sin(t*90+a*2)),*c)]
    x=tail[0]; t=[T(tube([(x*.5,y-r-.02,z+.01),(x,y-r-.062,z-.05),(x*1.12,y-r-.09,z-.2),(x*1.25,y-r-.08,z-.38),(x*1.3,y-r-.055,z-.47)],[.03,.044,.047,.05,.048],9,20,'knit',.1,.26,mod=lambda a,t:1+.04*math.sin(t*70)),*c)]+[T(tube([(x*1.3+(k-3)*.013,y-r-.055,z-.465),(x*1.3+(k-3)*.0155,y-r-.06,z-.52)],[.006,.002],4,3,'hair',.05),*c) for k in range(7)]+[T(tube([(x*1.26-.045+.0*k,y-r-.104,z-.36-.03*k),(x*1.26+.047,y-r-.104,z-.362-.03*k)],[.007]*2,5,4,'knit',.05),1.7,1.5,1.15) for k in(0,2)]
    return o,t
TB_={'root':((0,0,0),(0,0,.1),None),'hips':((0,0,.02),(0,0,.4),'root'),'chest':((0,0,.58),(0,0,.84),'hips'),'head':((0,0,.985),(0,0,1.2),'chest'),'hat1':((0,0,1.3),(0,.0,1.5),'head'),'tail':((.1,-.2,.95),(.12,-.24,.55),'chest')}
def tbones(k=1):
    b=dict(TB_)
    for s,n in((1,'L'),(-1,'R')): b['arm'+n]=((s*.235,0,.87),(s*.42,-.05,.83),'chest'); b['fore'+n]=((s*.42,-.05,.83),(s*.6,-.13,.97),'arm'+n)
    return b
ZB,ZM,ZH=.335,.795,1.155; RB,RM,RH=.355,.262,.196
def arms_(b,seed=2,r=.0165,c=None):
    out=[]
    for s,n in((1,'L'),(-1,'R')):
        o,f=stick([(s*.19,0,.88),(s*.3,-.03,.835),tuple(b['fore'+n][0])],r,seed+s,0); out+=[B(e,'arm'+n) for e in o]; o,f=stick([tuple(b['fore'+n][0]),(s*.51,-.1,.88),tuple(b['fore'+n][1])],r*.9,seed+2+s,3); out+=[B(e,'fore'+n) for e in o+f]
        out.append(B(prim('sph','bark',tuple(b['fore'+n][0]),(r*2.5,)*3,ts=.1,seg=8),'arm'+n,'fore'+n)); q=V(b['arm'+n][1]).lerp(V(b['arm'+n][0]),.45); out.append(B(tube([tuple(q),tuple(q+V((s*.03,.03,.075)))],[r*.5,r*.16],5,4,'bark',.1),'arm'+n))
    return out
def on(L,z,*bn): return [B(xf(e,(0,0,z)),*bn) for e in L]
@c6
def till(): # "How long are you staying?"
    b=tbones(); p=[B(e,'hips') for e in snowball_((0,0,ZB),RB,11,1300,.93,9,9)]+[B(e,'chest') for e in snowball_((0,0,ZM),RM,12,1000,.93,8,5)]+[B(e,'head') for e in snowball_((0,0,ZH),RH,13,900,.96,5,2)]
    # a collar of loose snow where the balls sit on each other
    for z,r,bn in((.6,.225,('hips','chest')),(1.0,.165,('chest','head'))): p.append(TB(rough(tube([(r*math.sin(k*pi/8),-r*math.cos(k*pi/8),z+.006*math.sin(k*2.3)) for k in range(17)],[.034]*17,7,34,'snow',.4,.8),.008,14,5),SNOW,*bn))
    X={'x_eyes':on(till_eyes(RH),ZH,'head'),'x_arms':arms_(b)}
    for k in '123o': X['x_m'+k]=on(till_mouth(RH,k),ZH,'head')
    for k in('carrot','peg','candle'): X['x_n'+k]=on(till_nose(RH,k),ZH,'head')
    for k in('bucket','top','cosy'): X['x_h'+k]=on(till_hat(RH,k),ZH,'head','hat1') if k!='bucket' else on(till_hat(RH,k),ZH,'head')
    r_,t_=till_scarf(1.0,.178,(1.15,.2,.16)); X['x_scarf']=[B(e,'chest','head') for e in r_]+[B(e,'chest','tail',p=3) for e in t_]
    bt=[]
    for i,(z,m,c,kk) in enumerate(((.92,'brass',(1,1,1),4),(.8,'porcelain',(1.0,.4,.35),2),(.675,'porcelain',(.35,.6,1.4),4))):
        y=-math.sqrt(max(0,RM*RM-((z-ZM)/.93)**2))-.004; q=[T(lathe([(.0,.004),(.024,.004),(.03,.01),(.036,.008),(.038,.0),(.0,-.004)],18,m,.1),*c)]+[prim('sph','eye_dark',(.011*math.cos(a),.011*math.sin(a),.0055),(.008,.008,.004),ts=.1,seg=6) for a in [j*2*pi/kk+.4 for j in range(kk)]]; bt+=[B(xf(e,(.006*(i-1),y,z),(pi/2-(z-ZM)*1.4,0,0)),'chest') for e in q]
    X['x_buttons']=bt; finish_char('till',p,b,X,aod=.24)
# ---------------------------------------------------------------- the garrison: every one that was ever made
@c6
def soldier(): # stood to attention since whenever it was
    b=tbones(); p=[B(e,'hips') for e in snowball_((0,0,ZB+.01),RB*1.02,31,1000,.96,4,3)]+[B(e,'chest') for e in snowball_((0,0,ZM+.02),RM*1.06,32,800,.96,3,2)]+[B(e,'head') for e in snowball_((0,0,ZH+.02),RH*1.04,33,700,.98,3,0)]
    H=ZH+.02; R=RH*1.04; p+=on([coal_((s*R*.36,-R*.9,R*.18),R*.125,5+s) for s in(-1,1)],H,'head')
    # rimed over: he has not moved for a long time
    q=random.Random(5)
    for k in range(26):
        a=q.uniform(0,6.28); z,r,bn=((ZB-.1,RB,'hips'),(ZM-.05,RM,'chest'))[k%2]; x,y=r*.97*math.sin(a),-r*.97*math.cos(a); L=q.uniform(.03,.1); p.append(TB(tube([(x*.98,y*.98,z),(x,y,z-L*.5),(x*.985,y*.985,z-L)],[.009,.006,.001],4,3,'ice',.1),(1,1,1),bn))
    X={'x_arms':arms_(b,8,.018)}; r_,t_=till_scarf(1.02,.186,(1,1,1)); 
    for nm,c in(('red',(1.1,.2,.18)),('blue',(.25,.42,1.3)),('green',(.25,.85,.45)),('gold',(1.5,1.0,.22)),('violet',(.8,.35,1.4))): X['x_s'+nm]=[B(T(dup(e),*c),'chest','head') for e in r_]+[B(T(dup(e),*c),'chest','tail',p=3) for e in t_]
    for e in r_+t_: bpy.data.objects.remove(e)
    for nm,k in(('carrot','carrot'),('candle','candle'),('peg','peg')): X['x_n'+nm]=on(till_nose(R,k),H,'head')
    X['x_ncone']=on([T(xf(lathe([(.0,0),(.034,.0),(.036,.02),(.03,.05),(.018,.075),(0,.09)],12,'shingle',.05,lambda a,t,r,h:(r*(1+.12*math.sin(a*6+t*22)),h)),(0,-R*.86,0),(pi/2,0,0)),1.2,.75,.5)],H,'head'); X['x_nicicle']=on([tube([(0,-R*.85,0),(0,-R*1.35,-R*.1),(0,-R*1.5,-R*.62)],[.026,.017,.001],7,7,'ice',.1)],H,'head')
    for k in '12o': X['x_m'+k]=on(till_mouth(R,k),H,'head')
    z=H+R*.72; N=(.2,.26,.8)
    def badge(y,zz,s=1): return [prim('sph','brass',(0,y,zz),(.05*s,.02,.06*s),ts=.1,seg=12),prim('ico','glow_ice',(0,y-.012*s,zz),(.02*s,.012,.02*s),sub=1)]
    X['x_hshako']=[B(e,'head') for e in [T(lathe([(R*.86,z-.02),(R*.9,z),(R*.84,z+.12),(R*.98,z+.25),(R*.96,z+.262),(0,z+.255)],24,'velvet',.24),*N),T(lathe([(R*.905,z+.004),(R*.93,z+.008),(R*.91,z+.034),(R*.88,z+.036)],24,'brass',.1),1,1,1),T(blob([sph((0,-R*.95,z-.005),R*.62,(1.15,.8,.14))],.012,200,'velvet',.1,1),.12,.1,.16),T(tube([(0,-R*.72,z+.22),(0,-R*.82,z+.32),(.01,-R*.78,z+.42)],[.012,.034,.004],7,10,'hair',.08,mod=lambda a,t:1+.2*math.sin(t*40+a*3)),1.5,1.4,1.3)]+badge(-R*.92,z+.13)]
    bs=T(rough(lathe([(R*.9,z-.05),(R*1.1,z-.02),(R*1.16,z+.12),(R*1.06,z+.28),(R*.7,z+.36),(0,z+.385)],24,'hair',.1),.016,16,4),.2,.18,.28); X['x_hbear']=[B(bs,'head'),B(T(tube([(-R*.95,-.02,z-.03),(-R*.72,-R*.7,z-.15),(0,-R*1.02,z-.23),(R*.72,-R*.7,z-.15),(R*.95,-.02,z-.03)],[.007]*5,5,20,'brass',.05),1,1,1),'head')]+[B(T(tube([(R*.95,-.06,z+.1),(R*1.28,-.08,z+.18),(R*1.25,-.06,z+.3)],[.012,.03,.006],6,9,'hair',.08),1.5,.3,.25),'head')]
    X['x_hpot']=[B(e,'head') for e in [T(lathe([(R*.94,z-.05),(R*.98,z-.045),(R*.95,z+.13),(R*.9,z+.15),(0,z+.156)],22,'iron',.2),1.1,1.1,1.3),tube([(R*.9,0,z+.02),(R*1.5,.02,z+.03),(R*2.2,.03,z+.05)],[.013,.012,.016],6,6,'iron',.1),prim('box','iron',(-R*.98,0,z+.04),(.03,.06,.05),(0,0,0),.1,.006)]]
    X['x_htri']=[B(e,'head') for e in [T(lathe([(R*.8,z-.01),(R*1.2,z+.0),(R*1.72,z+.02),(R*1.76,z+.034),(R*1.2,z+.02),(R*.84,z+.02)],36,'velvet',.24,lambda a,t,q,h:(q*(1-.16*(1+math.cos(a*3))*max(0,(q-R)/(R*.7))),h+.15*(1+math.cos(a*3))*.5*max(0,(q-R)/(R*.7))**1.2)),*N),T(lathe([(R*.84,z+.0),(R*.8,z+.09),(R*.6,z+.15),(0,z+.165)],24,'velvet',.24),*N)]]+[B(T(tube([(R*1.62*math.sin(k*pi/24)*(1-.16*(1+math.cos(k*pi/8))),-R*1.62*math.cos(k*pi/24)*(1-.16*(1+math.cos(k*pi/8))),z+.03+.13*(1+math.cos(k*pi/8))*.5) for k in range(49)],[.007]*49,5,96,'brass',.05),1,1,1),'head')]
    # epaulettes, a sash, and something to hold
    ep=[]
    for s in(-1,1): ep+=[B(T(prim('sph','brass',(s*.2,0,.99),(.13,.12,.035),(0,s*.35,0),.1,seg=12),1,1,1),'chest')]+[B(tube([(s*(.2+.062*math.sin(a)),-.058*math.cos(a),.975-.02*abs(math.sin(a))),(s*(.21+.07*math.sin(a)),-.066*math.cos(a),.925)],[.007,.006],5,3,'brass',.05),'chest') for a in [i*pi/6-.2 for i in range(8)]]
    X['x_ep']=ep; X['x_sash']=[B(T(tube([(-.2,.02,.99),(-.13,-.2,.93),(.03,-.272,.8),(.19,-.2,.66),(.24,.0,.6),(.15,.2,.66),(-.05,.272,.84),(-.17,.17,.97),(-.2,.02,.99)],[.034]*9,8,44,'velvet',.2,.3),1.5,.28,.24),'chest')]
    h=V(b['foreR'][1]); X['x_broom']=[B(e,'foreR') for e in [T(tube([(h.x,h.y,.1),(h.x-.01,h.y,.9),(h.x,h.y+.01,1.62)],[.015]*3,7,10,'beam',.2),1.2,.9,.6),T(lathe([(.026,1.6),(.05,1.66),(.105,1.92),(.09,1.95),(0,1.93)],16,'straw',.14,lambda a,t,r,zz:(r*(1+.14*math.sin(a*9)*t),zz)),1.2,.9,.5),tube([(.034*math.cos(a),.034*math.sin(a),1.65+.003*a) for a in [i*.5 for i in range(26)]],[.005]*26,5,40,'velvet',.05)]]
    for e in X['x_broom'][1:]: xf(e,(h.x,h.y,0))
    X['x_pike']=[B(e,'foreR') for e in [T(tube([(h.x,h.y,.05),(h.x,h.y,1.0),(h.x,h.y,1.75)],[.014]*3,7,10,'beam',.2),.7,.6,.8),tube([(h.x,h.y,1.7),(h.x+.015,h.y,1.95),(h.x,h.y,2.25)],[.03,.045,.002],6,9,'ice',.1)]]
    finish_char('soldier',p,b,X,aod=.24)
def goodhat_(R,z): # what makes it a summer one
    o=[B(T(lathe([(R*.93,z+.297),(R*.965,z+.31),(R*.95,z+.35),(R*.9,z+.352)],30,'velvet',.2),.95,.2,.24),'head')]
    for i,(a,r,h) in enumerate(((.5,1.02,.33),(.72,1.06,.315),(.6,1.12,.345))): o+=[B(T(prim('sph','skin',(R*r*math.sin(a),-R*r*math.cos(a),z+h),(.05,.05,.05),ts=.1,seg=10),1.2,.12,.1),'head'),B(T(tube([(R*r*math.sin(a),-R*r*math.cos(a),z+h+.02),(R*1.0*math.sin(.45),-R*1.0*math.cos(.45),z+.40)],[.004,.003],4,3,'bark',.1),.5,.7,.3),'head')]
    for s in(-1,1): o.append(B(T(tube([(R*.96*math.sin(-.5),-R*.96*math.cos(-.5),z+.33),(R*1.2*math.sin(-.5+s*.18),-R*1.25*math.cos(-.5+s*.18),z+.34+.02*s),(R*1.42*math.sin(-.5+s*.3),-R*1.5*math.cos(-.5+s*.3),z+.3)],[.012,.022,.012],6,6,'velvet',.1,flat=.35),.95,.2,.24),'head'))
    return o
@c6
def sergeant(): # "She said wait there."
    b=tbones(); H=ZH+.05; R=RH*1.12; p=[B(e,'hips') for e in snowball_((0,0,ZB+.02),RB*1.1,41,1300,.97,3,2)]+[B(e,'chest') for e in snowball_((0,0,ZM+.045),RM*1.16,42,1000,.97,3,0)]+[B(e,'head') for e in snowball_((0,0,H),R,43,900,.98,2,0)]; p+=on([coal_((s*R*.36,-R*.9,R*.16),R*.12,5+s) for s in(-1,1)],H,'head')
    # a moustache that has been out in all of it
    for s in(-1,1):
        p.append(TB(tube([(s*R*.06,-R*1.0,H-R*.2),(s*R*.4,-R*.98,H-R*.32),(s*R*.86,-R*.72,H-R*.26),(s*R*1.12,-R*.46,H-R*.02)],[.024,.036,.028,.004],8,16,'snow',.14,.8,mod=lambda a,t:1+.12*math.sin(a*4+t*22)),(1,1,1.1),'head'))
        for k in range(5): x=s*R*(.16+.15*k); p.append(TB(tube([(x,-R*(1.0-.06*k),H-R*.36),(x,-R*(1.0-.06*k),H-R*(.55+.12*(k%2))-.03)],[.008,.001],4,3,'ice',.05),(1,1,1),'head'))
        p.append(TB(tube([(s*R*.16,-R*.98,H+R*.33),(s*R*.4,-R*1.02,H+R*.42),(s*R*.62,-R*.84,H+R*.34)],[.012,.019,.006],6,8,'snow',.1),(1,1,1.1),'head'))
    # one eyeglass, frosted
    p+=[B(tube([(R*.36+R*.2*math.cos(a),-R*1.06,H+R*.16+R*.2*math.sin(a)) for a in [i*pi/10 for i in range(21)]],[.0055]*21,5,mat='brass',ts=.05,raw=True,cap=False),'head'),B(tube([(R*.55,-R*1.02,H+R*.06),(R*.8,-R*.9,H-R*.5),(R*.66,-R*.8,H-R*1.05)],[.003]*3,4,12,'brass',.05),'head','chest')]
    p+=on(till_nose(R,'carrot'),H,'head'); p+=[B(e,*(['chest','head'] if i==0 else ['chest','tail'])) for i,e in enumerate(sum(till_scarf(1.05,.205,(1.5,1.02,.2),tail=(-.1,.1)),[]))]
    # and there is the mistake: one row that goes the other way
    p.append(TB(tube([(-.18,-.33,.83),(-.085,-.335,.832)],[.012]*2,6,6,'knit',.05),(.3,.7,1.5),'chest','tail',p=3)); p+=arms_(b,14,.019)
    N=(.2,.24,.78); z=H+R*.7; q=[T(lathe([(R*.88,z-.02),(R*.93,z),(R*.88,z+.12),(R*1.06,z+.27),(R*1.04,z+.285),(0,z+.275)],26,'velvet',.24),*N),T(lathe([(R*.93,z+.004),(R*.96,z+.008),(R*.94,z+.05),(R*.9,z+.052)],26,'brass',.1),1,1,1),T(blob([sph((0,-R*.95,z-.008),R*.66,(1.15,.85,.14))],.012,240,'velvet',.1,1),.1,.09,.14),prim('sph','brass',(0,-R*.97,z+.15),(.075,.025,.085),ts=.1,seg=14),prim('ico','glow_ice',(0,-R*1.02,z+.15),(.028,.016,.028),sub=1),T(tube([(0,-R*.75,z+.24),(0,-R*.9,z+.38),(.02,-R*.8,z+.54)],[.014,.044,.005],8,12,'hair',.08,mod=lambda a,t:1+.2*math.sin(t*40+a*3)),1.5,.25,.2)]; SHAKO=[B(e,'head') for e in q]
    for s in(-1,1): p+=[B(prim('sph','brass',(s*.225,0,1.04),(.15,.14,.04),(0,s*.35,0),.1,seg=12),'chest')]+[B(tube([(s*(.225+.07*math.sin(a)),-.066*math.cos(a),1.02-.02*abs(math.sin(a))),(s*(.235+.08*math.sin(a)),-.075*math.cos(a),.955)],[.008,.007],5,3,'brass',.05),'chest') for a in [i*pi/6-.2 for i in range(8)]]
    for i,c in enumerate(((1.4,.3,.25),(.3,.5,1.4),(1.3,1.0,.3),(.4,1.1,.5))): x=.075+.052*(i%2)-.0; zz=.93-.1*(i//2); y=-math.sqrt(max(0,(RM*1.16)**2-x*x-((zz-ZM-.045)/.97)**2))-.006; p+=[TB(prim('box','cloth',(x,y,zz),(.034,.008,.045),(.1,0,x),.05),c,'chest'),B(prim('sph','brass',(x,y-.004,zz-.04),(.038,.012,.038),ts=.05,seg=10),'chest')]
    # a pace stick. He has measured the yard with it eleven thousand times
    h=V(b['foreR'][1]); p+=[TB(tube([(h.x+.1,h.y+.05,h.z-.1),(h.x-.22,h.y-.12,h.z+.17)],[.012,.012],7,8,'beam',.2),(1.0,.6,.35),'foreR'),B(prim('sph','brass',(h.x-.225,h.y-.122,h.z+.174),(.04,.04,.04),ts=.05,seg=8),'foreR'),B(prim('sph','brass',(h.x+.102,h.y+.051,h.z-.102),(.03,.03,.03),ts=.05,seg=8),'foreR')]
    q=random.Random(9)
    for k in range(22): a=q.uniform(0,6.28); zc,r,bn=((ZB-.08,RB*1.1,'hips'),(ZM,RM*1.16,'chest'))[k%2]; x,y=r*.97*math.sin(a),-r*.97*math.cos(a); L=q.uniform(.04,.13); p.append(TB(tube([(x*.98,y*.98,zc),(x,y,zc-L*.5),(x*.985,y*.985,zc-L)],[.01,.007,.001],4,3,'ice',.1),(1,1,1),bn))
    X={'x_m1':on(till_mouth(R,'2'),H,'head'),'x_mo':on(till_mouth(R,'o'),H,'head'),'x_shako':SHAKO}; z-=.262
    # what she went in to fetch
    X['x_goodhat']=[B(T(lathe([(R*1.0,z+.27),(R*1.2,z+.28),(R*1.75,z+.27),(R*1.8,z+.285),(R*1.2,z+.3),(R*.9,z+.3),(R*.86,z+.4),(R*.6,z+.45),(0,z+.455)],34,'straw',.16),1.25,1.0,.6),'head')]+goodhat_(R,z); finish_char('sergeant',p,b,X,aod=.24)
# ---------------------------------------------------------------- small, sharp, and very easily upset
@c6
def snap(): # a cold snap
    b={'root':((0,0,0),(0,0,.05),None),'hips':((0,0,.22),(0,0,.42),'root'),'head':((0,0,.5),(0,-.02,.78),'hips')}
    for s,n in((1,'L'),(-1,'R')): b['arm'+n]=((s*.1,0,.44),(s*.24,-.03,.26),'hips'); b['foot'+n]=((s*.06,0,.24),(s*.075,-.01,0),'hips')
    R=random.Random(6); p=[]; ic=lambda a,c,r0,r1,seg=5,k=(1,1,1):T(sharp(tube([a,V(a).lerp(V(c),.45)+V((R.uniform(-.01,.01),R.uniform(-.01,.01),0)),c],[r0,(r0*.62+r1*.38)*1.12,r1],seg,3,'ice',.22),30),*k)
    p+=[B(ic((0,0,.52),(0,.01,.17),.115,.03,6),'hips'),B(ic((.05,.03,.5),(.075,.05,.24),.06,.008),'hips'),B(ic((-.06,.02,.48),(-.08,.04,.25),.055,.008),'hips'),B(ic((0,-.05,.5),(.01,-.075,.27),.05,.006),'hips')]
    hd=sharp(rough(prim('ico','ice',(0,-.015,.63),(.3,.27,.27),(.3,.2,0),.25,sub=2),.018,6,3),24); p.append(B(hd,'head')); p.append(B(ic((0,-.02,.52),(0,-.06,.46),.07,.02),'head'))
    for i in range(9): a=-1.9+i*.475; p.append(B(ic((.09*math.sin(a),.02+.03*math.cos(a),.7),(.2*math.sin(a)*(1+.2*(i%2)),.07+.06*math.cos(a),.86+.13*math.cos(a*.8)+.05*(i%2)),.036,.002,4),'head'))
    for s in(-1,1):
        p+=[B(prim('sph','eye_white',(s*.066,-.135,.645),(.098,.05,.105),ts=.1,seg=12),'head'),B(prim('sph','eye_dark',(s*.06,-.162,.64),(.03,.016,.042),ts=.1,seg=8),'head'),B(prim('sph','glow_ice',(s*.066,-.128,.645),(.112,.036,.12),ts=.1,seg=12),'head'),B(ic((s*.022,-.152,.712),(s*.128,-.128,.752-.03),.016,.006,4),'head')]
        n='L' if s>0 else 'R'; p+=[B(ic(b['arm'+n][0],(s*.2,-.02,.36),.03,.024),'arm'+n),B(ic((s*.195,-.02,.375),b['arm'+n][1],.026,.014),'arm'+n)]+[B(ic(tuple(V(b['arm'+n][1])),(s*(.24+(k-1)*.045),-.06-.02*k,.14+.02*abs(k-1)),.013,.001,4),'arm'+n) for k in range(3)]
        p+=[B(ic(b['foot'+n][0],(s*.085,.03,.13),.034,.022),'foot'+n),B(ic((s*.085,.03,.145),(s*.078,-.01,0),.024,.004),'foot'+n)]
    # a mouth like a cracked plate
    for i in range(7): x=(i-3)*.024; p.append(B(T(prim('box','ice',(x,-.142+abs(i-3)*.006,.562+(.006 if i%2 else -.006)),(.021,.02,.03),(0,0,(i-3)*.1),.05),1.6,1.6,1.6),'head'))
    p.append(B(prim('box','eye_dark',(0,-.134,.562),(.17,.02,.034),(0,0,0),.1),'head')); finish_char('snap',p,b,aod=.2,ground=False)
# ---------------------------------------------------------------- the patient
@c6
def latchbed(): # without his hat. It turns out there is a top
    b=hbones(1.8,.19,1.02,hem=.2,hemz=.35); z=1.545; s_=1.08; p=[]; NS=(1.35,1.28,1.18)
    p.append(B(robe([(.27,.4),(.23,.75),(.2,1.02),(.21,1.2),(.215,1.34),(.17,1.45),(.09,1.515)],'cloth',30,.42,9,.1,tintc=NS,seed=4),'hips','spine','chest','hemF','hemB','hemL','hemR'))
    for k in range(3): p.append(TB(prim('cyl','bone',(0,-.168-.006*k,1.36-.09*k),(.026,.026,.01),(pi/2,0,0),.05,seg=10),(1.4,1.35,1.2),'chest' if k<2 else 'spine'))
    p.append(TB(tube([(-.13,-.05,1.44),(-.06,-.13,1.455),(0,-.165,1.4),(.06,-.13,1.455),(.13,-.05,1.44)],[.016,.03,.02,.03,.016],7,14,'cloth',.2,.4),NS,'chest','neck'))
    for n in 'LR': p+=sleeve(b,n,'cloth',(.08,.072,.07,.085),.4,tintc=NS,fold=.1); p+=hand(b,n,'skin',1.12)
    h=elder_head(z,s_,1.35,tris=1500); p.append(TB(h,(1.08,.96,.93),'head')); p+=beard(z,.24,.055,s_,(.86,.86,.95),back=False)
    # hair: what there is of it. A tuft over each ear and one that will not lie down
    W=(.95,.95,1.05); R=random.Random(8)
    for s in(-1,1):
        for k in range(7): a=.35+k*.3; x,y=s*.098*s_*math.sin(a),-.098*s_*math.cos(a)+.012; p.append(TB(tube([(x*.92,y*.95,z+.2),(x*1.12,y*1.1,z+.18+.01*(k%2)),(x*1.3+s*.012,y*1.22+.01,z+.13-.02*(k%3)),(x*1.32,y*1.3+.02,z+.085)],[.017,.024,.017,.002],6,8,'hair',.1,.6),W,'head'))
    for k in range(4): p.append(TB(tube([(-.01+k*.007,.02,z+.285),(.01+k*.012,.03,z+.33),(.05+k*.012,.01-.01*k,z+.35-.012*k)],[.008,.007,.001],5,6,'hair',.08),W,'head'))
    p+=[TB(prim('sph','skin',(s*.066,-.088,z+.092),(.05,.03,.045),ts=.1,seg=8),(1.5,.62,.55),'head') for s in(-1,1)] # two red spots
    X={'x_awake':eyes(z,s_),'x_shut':[TB(q,(1.0,.86,.82),'head') for s in(-1,1) for q in [prim('sph','skin',(s*.0389,-.1005,z+.1525),(.034,.024,.026),ts=.1,seg=10),tube([(s*.024,-.113,z+.148),(s*.039,-.1165,z+.143),(s*.055,-.109,z+.148)],[.0022]*3,4,6,'hair',.05)]]}
    X['x_half']=eyes(z,s_)+[TB(prim('sph','skin',(s*.0389,-.0998,z+.1595),(.036,.028,.021),ts=.1,seg=10),(1.0,.86,.82),'head') for s in(-1,1)]
    X['x_therm']=[TB(tube([(.012,-.122,z+.052),(.06,-.21,z+.085)],[.0052,.0045],7,3,'porcelain',.05),(1.4,1.4,1.5),'head'),B(tube([(.0135,-.127,z+.055),(.04,-.177,z+.0745)],[.0025,.0025],4,2,'glow_red',.05),'head')]
    X['x_flannel']=[TB(tube([(.075*math.sin(k*.45),.0-.07*math.cos(k*.45),1.5+.006*math.sin(k*1.4)) for k in range(16)],[.036]*16,8,40,'cloth',.12,.8,mod=lambda a,t:1+.1*math.sin(t*60+a)),(1.5,.35,.3),'neck','chest'),TB(prim('sph','cloth',(.0,-.1,1.49),(.05,.045,.045),ts=.1,seg=8),(1.5,.35,.3),'chest')]
    p+=[TB(tube([b['leg'+n][0],b['leg'+n][1],V(b['shin'+n][1])],[.06,.045,.036],8,7,'skin',.3),(1.1,.98,.95),'leg'+n,'shin'+n) for n in 'LR']+[TB(blob([caps(tuple(V(b['foot'+n][0])),tuple(V(b['foot'+n][1])+V((0,0,.01))),.045,.04)],.014,220,'cloth',.2,1),(1.1,.4,.35),'foot'+n) for n in 'LR']; finish_char('latchbed',p,b,X,aod=.3)
# ---------------------------------------------------------------- the keeper of the well, in his winter things
@c6
def keeper():
    b=hbones(2.6,.21,1.24,hem=.25,hemz=.05,extra={'antl':((0,.02,2.52),(0,.05,3.0),'head')}); z=2.25; F=(.36,.3,.34); p=[]; R=random.Random(12)
    p.append(B(robe([(.56,.02),(.5,.3),(.38,.85),(.31,1.4),(.31,1.75),(.27,2.0),(.15,2.17),(.11,2.22)],'moss',38,.8,11,.15,tintc=(.62,.85,1.0),seed=9,noise_=.035),'hips','spine','chest','neck','hemF','hemB','hemL','hemR'))
    p.append(B(robe([(.53,1.38),(.5,1.62),(.4,1.9),(.22,2.13),(.13,2.2)],'fir',34,.6,13,.2,tintc=(1.0,1.1,1.25),seed=2,noise_=.035),'chest','clavL','clavR','neck'))
    # what has settled on him while he has been sitting there
    sn=blob([sph((s*.2,.05,2.07),.2,(1.15,1.05,.42)) for s in(-1,1)]+[sph((0,.13,2.12),.22,(1.2,.9,.45))],.026,760,'snow',.8,2,noise_=.012,nf=7); p.append(TB(sn,SNOW,'chest','clavL','clavR'))
    for k in range(30): a=R.uniform(0,6.28); zz=R.uniform(1.42,1.6); r=.5; p.append(TB(tube([(r*math.sin(a),-r*.84*math.cos(a),zz),(r*1.03*math.sin(a),-r*.87*math.cos(a),zz-.16-.12*R.random()),(r*.98*math.sin(a),-r*.83*math.cos(a),zz-.36-.2*R.random())],[.024,.016,.003],5,5,'moss',.2),(.6,.85,1.1),'chest','spine'))
    # a long head: brow, cheek, muzzle, and breath
    S=[sph((0,.02,z+.21),.145,(.92,1.15,1.05)),caps((0,-.05,z+.2),(0,-.22,z+.13),.115,.085),caps((0,-.2,z+.135),(0,-.44,z+.02),.08,.056),sph((0,-.47,z+.01),.058,(1.25,.8,.95)),caps((0,.06,z+.14),(0,.07,z-.12),.115,.14)]+[sph((x*.075,-.1,z+.2),.058,(.8,1.2,.9)) for x in(-1,1)]+[caps((x*.05,-.02,z+.3),(x*.1,-.15,z+.27),.03,.026) for x in(-1,1)]
    p.append(B(tint(blob(S,.0125,2000,'hair',.24,2,noise_=.004,nf=18),F),'head','neck')); p.append(TB(blob([sph((0,-.512,z+.026),.04,(1.35,.7,.85))],.01,200,'velvet',.1,1),(.05,.04,.06),'head')); p+=[TB(tube([(x*.026,-.535,z+.035),(x*.044,-.524,z+.028)],[.009,.006],6,3,'velvet',.1),(.01,.01,.02),'head') for x in(-1,1)]+[TB(tube([(x*.012,-.5,z-.02),(x*.05,-.42,z-.028),(x*.06,-.32,z-.0)],[.005,.006,.002],5,7,'velvet',.1),(.02,.02,.03),'head') for x in(-1,1)]
    for x in(-1,1):
        p+=[B(prim('sph','eye_blue',(x*.106,-.165,z+.212),(.04,.052,.046),ts=.1,seg=10),'head'),TB(tube([(x*.07,-.215,z+.226),(x*.11,-.17,z+.243),(x*.128,-.115,z+.23)],[.012,.016,.008],6,8,'hair',.1),(.22,.19,.23),'head')]
        e=tube([(x*.12,.03,z+.25),(x*.26,.07,z+.31),(x*.4,.1,z+.27)],[.03,.055,.006],8,10,'hair',.15,.4); p.append(TB(e,F,'head')); p.append(TB(tube([(x*.15,.012,z+.265),(x*.26,.045,z+.312),(x*.36,.075,z+.28)],[.012,.03,.004],6,8,'skin',.1,.35),(.7,.5,.55),'head'))
        # antlers: a beam, five tines, two of those with tines of their own
        A=[(x*.075,.03,z+.3),(x*.2,.12,z+.55),(x*.44,.18,z+.82),(x*.58,.1,z+1.14),(x*.54,-.05,z+1.44),(x*.42,-.16,z+1.62)]; ant=[tube(A,[.047,.042,.037,.031,.022,.005],9,26,'bone',.28,mod=lambda a,t:1+.13*math.sin(a*3+t*34)+.06*math.sin(a*7))]
        TN=[[(x*.12,.06,z+.41),(x*.15,-.14,z+.55),(x*.1,-.3,z+.78)],[(x*.27,.15,z+.64),(x*.32,.0,z+.78),(x*.26,-.14,z+.99)],[(x*.47,.17,z+.88),(x*.68,.26,z+.98),(x*.86,.22,z+1.2)],[(x*.58,.09,z+1.16),(x*.76,.06,z+1.3),(x*.84,-.03,z+1.52)],[(x*.55,-.03,z+1.42),(x*.66,-.14,z+1.52),(x*.66,-.24,z+1.68)]]
        ant+=[tube(q,[.03,.023,.004],7,12,'bone',.28,mod=lambda a,t:1+.1*math.sin(a*3+t*22)) for q in TN]+[tube([(x*.7,.26,z+1.0),(x*.76,.36,z+1.1),(x*.78,.37,z+1.22)],[.017,.013,.002],6,7,'bone',.25),tube([(x*.31,.02,z+.76),(x*.4,-.1,z+.86),(x*.42,-.15,z+.97)],[.016,.012,.002],6,7,'bone',.25)]
        p+=[TB(q,(.95,.95,1.15),'antl') for q in ant]
        for q,r in((V(A[2]),.05),(V(TN[2][1]),.04),(V(A[3]),.044),(V(TN[1][1]),.03),(V(A[1])+V((x*.05,.02,.08)),.045)): p.append(TB(blob([caps(tuple(q+V((-x*.06,-.02,.035))),tuple(q+V((x*.06,.03,.04))),r*.7,r*.6)],.014,90,'snow',.3,1),SNOW,'antl'))
        for i,q in enumerate([V(A[2])+V((x*.04,0,-.03)),V(TN[2][1])+V((0,0,-.02)),V(TN[0][1]),V(TN[1][1]),V(A[4]),V(TN[3][1])]): L=.07+.05*(i%3); p.append(TB(tube([q,q+V((0,0,-L*.5)),q+V((0,0,-L))],[.012,.008,.001],5,4,'ice',.1),(1,1,1),'antl'))
        for q in((x*.15,-.17,z+.6),(x*.7,.26,z+.98),(x*.55,.05,z+1.2)): # somebody has hung lights on him. He has not remarked on it
            p+=[TB(tube([q,(q[0],q[1],q[2]-.17)],[.0035]*2,3,3,'iron',.2),(1,1,1),'antl'),B(prim('sph','glow_blue',(q[0],q[1],q[2]-.235),(.062,.062,.075),ts=.1,seg=10),'antl'),B(xf(lathe([(.048,q[2]-.195),(.034,q[2]-.178),(.01,q[2]-.165),(0,q[2]-.163)],10,'brass',.1),(q[0],q[1],0)),'antl')]+[B(tube([(q[0]+.036*math.sin(a),q[1]+.036*math.cos(a),q[2]-.195),(q[0]+.04*math.sin(a),q[1]+.04*math.cos(a),q[2]-.235),(q[0]+.03*math.sin(a),q[1]+.03*math.cos(a),q[2]-.28)],[.003]*3,3,4,'brass',.1),'antl') for a in(0,1.57,3.14,4.71)]
    for n in 'LR': p+=sleeve(b,n,'moss',(.115,.115,.12,.19),tintc=(.62,.85,1.0),fold=.15); p+=hand(b,n,'bark',1.75,.25,claw=.7,thin=.72,tintc=(.42,.4,.5))
    finish_char('keeper',p,b,aod=.6)
# ---------------------------------------------------------------- HIM, when he has got down
@c6
def ayaz(): # General Winter, off duty. There is a good deal less of him than one had thought
    b=hbones(1.92,.22,1.06,hem=.27,hemz=.16,hat=.5); z=1.65; s_=1.12; p=[]; CO=(.3,.38,.86); ICE=(.82,.9,1.0)
    ct=robe([(.44,.12),(.4,.34),(.33,.7),(.28,1.0),(.285,1.2),(.29,1.36),(.24,1.5),(.13,1.6)],'velvet',36,.6,9,.08,tintc=CO,seed=6,flat=.86); p.append(B(ct,'hips','spine','chest','hemF','hemB','hemL','hemR'))
    # frost has come up him from the ground, and hangs off the hem
    fr=robe([(.452-.002*i-.0006*i*i,.11+.036*i) for i in range(11)],'snow',108,.6,9,.08,tintc=(.8,.88,1.0),seed=6,flat=.86); hole(fr,lambda c:c.z>.2+.15*(.5+.5*math.sin(math.atan2(c.x,-c.y)*5+1))+.05*math.sin(math.atan2(c.x,-c.y)*13)+.03*math.sin(math.atan2(c.x,-c.y)*31)); p.append(B(fr,'hips','hemF','hemB','hemL','hemR'))
    for k in range(34): a=k*2*pi/34; r=.43; L=.05+.07*abs(math.sin(k*2.3)); p.append(TB(tube([(r*math.sin(a),-r*.86*math.cos(a),.15),(r*math.sin(a),-r*.86*math.cos(a),.15-L)],[.011,.001],4,3,'ice',.1),(1,1,1),'hemF','hemB','hemL','hemR'))
    cp=robe([(.44,1.06),(.415,1.2),(.36,1.4),(.24,1.55),(.13,1.62)],'velvet',32,.6,11,.09,tintc=(.24,.3,.72),seed=3,flat=.88); p.append(B(cp,'chest','clavL','clavR','spine'))
    fc=rough(tube([(.2*math.sin(k*2*pi/22),.02-.185*math.cos(k*2*pi/22),1.575-.045*math.cos(k*2*pi/22)) for k in range(23)],[.085]*23,10,44,'hair',.12,.85),.02,16,5); p.append(TB(fc,(.95,.98,1.0),'chest','neck'))
    for s in(-1,1):
        for i in range(5): zz=1.36-i*.15; p.append(B(prim('sph','brass',(s*(.1-.006*i),-math.sqrt(max(0,(.287+.012*max(0,i-2))**2-.01))*.86-.012,zz),(.048,.026,.048),ts=.1,seg=10),'chest' if i<2 else 'spine' if i<3 else 'hips'))
        p+=[B(prim('sph','brass',(s*.27,0,1.53),(.2,.19,.05),(0,s*.32,0),.1,seg=14),'clav'+('L' if s>0 else 'R'),'chest')]+[B(tube([(s*(.275+.098*math.sin(a)),-.092*math.cos(a),1.5-.03*abs(math.sin(a))),(s*(.29+.11*math.sin(a)),-.104*math.cos(a),1.5-.12-.05*(i%2))],[.0095,.0015 if i%2 else .008],5,3,'ice' if i%2 else 'brass',.05),'clav'+('L' if s>0 else 'R')) for i,a in enumerate([i*pi/9-.2 for i in range(12)])]
    p.append(B(T(tube([(-.28,.02,1.5),(-.17,-.24,1.36),(.03,-.3,1.16),(.22,-.23,.98),(.29,0,.92),(.17,.25,1.04),(-.08,.28,1.3),(-.26,.14,1.47)],[.048]*8,8,48,'velvet',.25,.24),.95,.16,.18),'chest','spine')); p.append(B(prim('sph','brass',(.19,-.262,1.0),(.11,.03,.11),ts=.1,seg=14),'spine')); p.append(B(prim('ico','glow_ice',(.19,-.28,1.0),(.04,.02,.04),sub=1),'spine'))
    for i,c in enumerate(((1,.25,.2),(.3,.5,1),(.4,.9,.45))): x=.1+.052*i; y=-math.sqrt(.29**2-x*x)*.88-.018; p+=[TB(prim('box','cloth',(x,y,1.3),(.036,.008,.05),(0,0,x),.05),c,'chest'),B(prim('sph','brass' if i else 'ice',(x,y-.004,1.255),(.042,.012,.042),ts=.05,seg=10),'chest')]
    for n in 'LR':
        s=1 if n=='L' else -1; p+=sleeve(b,n,'velvet',(.11,.1,.095,.125),.5,tintc=CO,fold=.07); w=V(b['fore'+n][1]); p.append(TB(prim('cyl','velvet',tuple(w+V((0,0,.05))),(.24,.22,.11),(.1,s*-.1,0),.3,seg=18),(.95,.16,.18),'fore'+n)); p.append(TB(rough(prim('cyl','hair',tuple(w+V((0,0,-.005))),(.25,.23,.045),(.1,s*-.1,0),.1,seg=18),.01,20,3),(.95,.98,1),'fore'+n)); p+=hand(b,n,'skin',1.3,.2,tintc=(.62,.72,.95))
    p+=legs(b,'cloth',.08,(.3,.32,.5)); ex={'x_boots':boots(b,s=1.2,tintc=(.13,.12,.18),L=1.15),'x_socks':[]}
    for n in 'LR': # knitted by somebody, once, and gone at the toe
        q0=V(b['shin'+n][0])+V((0,0,-.02)); q1=V(b['foot'+n][0])+V((0,.012,-.005)); q2=V(b['foot'+n][1])+V((0,.0,.03)); P=[q0.lerp(q1,k/6) for k in range(7)]+[q1.lerp(q2,k/4) for k in range(1,5)]; rs=[.082,.078,.074,.069,.064,.061,.066,.066,.063,.057,.036]
        for k in range(10): c=(.86,.2,.2) if k%2 else (.92,.9,.86); ex['x_socks'].append(TB(rough(tube([tuple(P[k]),tuple(P[k].lerp(P[k+1],.5)),tuple(P[k+1])],[rs[k]*1.02,(rs[k]+rs[k+1])/2*1.03,rs[k+1]*1.02],14,4,'wool',.12),.003,30,k),c,'shin'+n,'foot'+n))
        ex['x_socks']+=[TB(prim('sph','skin',tuple(q2+V((-.012 if n=='L' else .012,-.034,.004))),(.05,.05,.046),ts=.08,seg=10),(.62,.72,.95),'foot'+n),TB(tube([tuple(q0+V((.086*math.sin(a),-.086*math.cos(a),.0))) for a in [k*2*pi/14 for k in range(15)]],[.014]*15,6,28,'wool',.1),(.92,.9,.86),'shin'+n)]
    h=elder_head(z,s_,1.5,tris=1700,noisy=.008); p.append(TB(h,(.7,.8,1.0),'head'))
    for sx in(-1,1): p+=[B(prim('sph','glow_ice',(sx*.036*s_,-.094*s_,z+.142*s_),(.03,.03,.03),ts=.1,seg=8),'head'),TB(tube([(sx*.012,-.115,z+.182),(sx*.05,-.128,z+.206),(sx*.098,-.1,z+.198),(sx*.13,-.075,z+.224)],[.013,.024,.018,.002],7,12,'hair',.08,mod=lambda a,t:1+.16*math.sin(a*4+t*20)),(1,1,1),'head')]+[TB(tube([(sx*(.04+.022*k),-.124+.012*k,z+.192),(sx*(.042+.022*k),-.126+.012*k,z+.162-.02*(k%2))],[.006,.001],4,3,'ice',.05),(1,1,1),'head') for k in range(4)]
    # the beard: strands, and what has frozen on to them
    R=random.Random(4)
    for k in range(19):
        a=(k-9)/9*1.25; L=.5*(1-.42*abs(a)/1.25)+R.uniform(-.05,.06); x0=.085*math.sin(a)*s_; y0=-.045-.07*math.cos(a)*s_; x1=x0*2.0+R.uniform(-.02,.02); p.append(TB(tube([(x0,y0,z+.085),(x0*1.35,y0-.05,z-.02),(x1,y0-.075-.02*math.cos(k*2),z-L*.5),(x1*.9,y0-.06,z-L)],[.027,.036,.03,.002],7,16,'hair',.13,.75,mod=lambda q,t:1+.18*math.sin(q*3+t*18+k)),(.93,.97,1),'head','chest',p=3))
        if k%3==1: p.append(TB(tube([(x1,y0-.09,z-L*.55),(x1,y0-.088,z-L*.55-.12),(x1,y0-.08,z-L*.55-.24)],[.014,.009,.001],5,4,'ice',.1),(1,1,1),'chest','head',p=3))
    for sx in(-1,1): p.append(TB(tube([(sx*.006,-.137,z+.078),(sx*.07,-.145,z+.055),(sx*.14,-.12,z+.02),(sx*.2,-.09,z+.05),(sx*.225,-.085,z+.1)],[.017,.032,.026,.015,.002],8,16,'hair',.1,.8,mod=lambda a,t:1+.14*math.sin(a*4+t*20)),(1,1,1),'head'))
    # the hat: two points once. It has been slept in, by the wind
    zc=z+.215; q=hat(zc,b,.42,.72,tintc=(.2,.25,.62),bandtint=(.95,.16,.18),seed=5,head_r=.13,crush=.14,tip=(.2,.1),droop=.02); p+=q
    p+=[B(prim('sph','brass',(.1,-.14,zc+.1),(.1,.03,.1),(0,0,.6),.1,seg=14),'head'),B(prim('ico','glow_ice',(.106,-.152,zc+.1),(.036,.02,.036),(0,0,.6),sub=1),'head'),TB(tube([(.11,-.12,zc+.12),(.18,-.1,zc+.3),(.28,-.02,zc+.42),(.4,.06,zc+.4)],[.01,.05,.05,.005],8,16,'hair',.1,.22),(.96,.98,1),'head','hat1')]
    sn=blob([sph((.26*math.sin(a),-.26*math.cos(a),zc+.012),.09,(1.2,1.2,.36)) for a in [i*2*pi/11 for i in range(11)]],.017,620,'snow',.4,1,noise_=.006,nf=12); p.append(TB(sn,SNOW,'head'))
    for k in range(24): a=k*2*pi/24; r=.41; L=.05+.1*abs(math.sin(k*1.7)); p.append(TB(tube([(r*math.sin(a),-r*math.cos(a),zc-.02),(r*math.sin(a),-r*math.cos(a),zc-.02-L)],[.01,.001],4,3,'ice',.1),(1,1,1),'head'))
    finish_char('ayaz',p,b,ex,aod=.45)
# ---------------------------------------------------------------- and when he has not. One unit is about ten metres
@c6
def general():
    b={'root':((0,0,0),(0,0,.1),None),'head':((0,.2,0),(0,.2,1.0),'root'),'jaw':((0,.05,-.16),(0,-.5,-.42),'head'),'hat1':((0,.1,1.05),(.12,.12,1.9),'head'),'hat2':((.12,.12,1.9),(.5,.2,2.7),'hat1'),'beard1':((0,-.42,-.42),(0,-.5,-1.1),'jaw'),'beard2':((0,-.5,-1.1),(0,-.42,-1.9),'beard1')}
    for s,n in((1,'L'),(-1,'R')): b['brow'+n]=((s*.1,-.7,.44),(s*.5,-.6,.5),'head'); b['lid'+n]=((s*.27,-.56,.26),(s*.27,-.72,.26),'head'); b['low'+n]=((s*.27,-.56,.26),(s*.27,-.72,.2),'head'); b['eye'+n]=((s*.27,-.55,.25),(s*.27,-.7,.25),'head'); b['st'+n]=((s*.05,-.78,-.12),(s*.8,-.6,-.3),'head')
    p=[]; ST=(.62,.72,1.0); R=random.Random(2)
    S=[sph((0,.1,.42),.72,(.98,1.0,1.08)),sph((0,-.12,-.02),.6,(1.0,.92,.8)),caps((0,-.62,.36),(0,-.93,.02),.1,.19),sph((0,-.98,-.0),.17,(1.0,.9,.85)),caps((-.42,-.56,.44),(.42,-.56,.44),.13,.13)]+[sph((s*.12,-.9,-.05),.1) for s in(-1,1)]+[sph((s*.42,-.5,.02),.24,(1,.9,.8)) for s in(-1,1)]+[sph((s*.72,.08,.22),.17,(.45,.9,1.35)) for s in(-1,1)]
    hd=blob(S,.048,5200,'handstone',.7,2,noise_=.022,nf=3.2)
    def dig(v): # sockets, and what eleven winters do to a face
        for s in(-1,1):
            d=(V((v.x-s*.27,(v.y+.66)*.8,(v.z-.25)*1.15))).length
            if d<.24: v.y+=.2*(1-d/.24)**.8
        q=max(0,-v.y-.1); w=.014*math.sin(v.z*46+math.sin(v.x*5)*2)*(1 if v.z>.5 else .0)+.016*math.sin((abs(v.x)-.15)*38+v.z*9)*(1 if -.1<v.z<.2 and abs(v.x)>.3 else 0); v.y-=w*min(1,q*2); return v
    warp(hd,dig); hd.data.update(); p.append(TB(hd,ST,'head'))
    jw=blob([caps((-.3,-.32,-.36),(.3,-.32,-.36),.17,.17),sph((0,-.52,-.4),.2,(1.15,.8,.8))],.05,900,'handstone',.7,1,noise_=.015,nf=4); p.append(TB(jw,ST,'jaw')); p+=[TB(tube([(-.26,-.68,-.24),(0,-.78,-.21),(.26,-.68,-.24)],[.04,.06,.04],8,14,'handstone',.4),(.75,.62,.85),'jaw'),B(prim('sph','eye_dark',(0,-.52,-.18),(.6,.42,.17),ts=.3,seg=14),'head')]
    for s,n in((1,'L'),(-1,'R')):
        p+=[B(prim('sph','eye_dark',(s*.27,-.56,.25),(.31,.24,.29),ts=.2,seg=18),'head'),B(prim('sph','glow_ice',(s*.27,-.655,.25),(.115,.07,.115),ts=.1,seg=14),'eye'+n)]
        L=lathe([(.0,.0),(.1,.006),(.165,.04),(.19,.1)],20,'handstone',.3,lambda a,t,r,h:(r*math.sin(a),-r*math.cos(a),h),arc=(-pi/2,pi/2)); xf(L,(0,0,0),(-pi/2,0,0)); 
        up=blob([sph((s*.27,-.575,.262),.178,(1.0,.86,1.0))],.026,420,'handstone',.4,1); hole(up,lambda c:c.z<.262 or c.y>-.52); p.append(TB(up,(.6,.68,.95),'lid'+n)); lo=blob([sph((s*.27,-.57,.24),.176,(1.0,.84,1.0))],.026,420,'handstone',.4,1); hole(lo,lambda c:c.z>.205 or c.y>-.5); p.append(TB(lo,(.55,.62,.9),'low'+n)); bpy.data.objects.remove(L)
        # brows: drifts
        p.append(TB(rough(tube([(s*.05,-.74,.4),(s*.24,-.83,.5),(s*.46,-.74,.53),(s*.68,-.52,.6)],[.075,.125,.115,.02],11,24,'snow',.4,.8,mod=lambda a,t:1+.14*math.sin(a*3+t*22)),.02,6,4),SNOW,'brow'+n))
        for k in range(9): x=s*(.1+.055*k); y=-.8+.012*k*k*.35; L_=.1+.14*abs(math.sin(k*1.9)); p.append(TB(tube([(x,y,.42+.012*k),(x,y-.004,.42+.012*k-L_*.5),(x,y,.42+.012*k-L_)],[.026,.017,.002],5,4,'ice',.2),(1,1,1),'brow'+n))
        # moustache
        p.append(TB(tube([(s*.03,-.98,-.16),(s*.26,-.98,-.24),(s*.55,-.8,-.32),(s*.85,-.55,-.24),(s*1.06,-.4,.0)],[.09,.15,.12,.075,.006],12,34,'hair',.5,.8,mod=lambda a,t:1+.13*math.sin(a*5+t*18)+.05*math.sin(a*11+t*40)),(.95,.98,1),'st'+n))
        for k in range(8): x=s*(.14+.09*k); y=-1.0+.05*k*(.4+.08*k); L_=.12+.2*abs(math.sin(k*2.3+1)); p.append(TB(tube([(x,y,-.3),(x,y,-.3-L_*.5),(x,y+.01,-.3-L_)],[.03,.02,.002],5,4,'ice',.2),(1,1,1),'st'+n))
    # the beard: a frozen waterfall
    for k in range(37):
        a=(k-18)/18*1.55; row=k%3; L=1.75*(1-.45*(abs(a)/1.55)**1.5)*(1-.17*row)+R.uniform(-.12,.12); x0=.5*math.sin(a); y0=-.02-.52*math.cos(a)-.05*row; x1=x0*1.5+R.uniform(-.05,.05); w=R.uniform(.09,.14); m='ice' if k%6==4 else 'hair'
        p.append(TB(tube([(x0,y0,-.12-.1*math.cos(a)),(x0*1.2,y0-.14,-.5),(x1,y0-.2+.05*math.sin(k),-.3-L*.5),(x1*.94,y0-.13+.06*math.sin(k*2),-.3-L*.8),(x1*.86+.05*math.sin(k*3),y0-.06,-.3-L)],[w*.7,w*1.15,w,w*.62,.006],7,21,m,.55,.72,mod=lambda q,t:1+.17*math.sin(q*3+t*15+k)+.06*math.sin(q*7+t*34)),(.93,.97,1),'head' if False else 'jaw','beard1','beard2',p=3))
    # what the wind has left of the sides of it
    for s in(-1,1):
        for k in range(6): p.append(TB(tube([(s*.7,.1+.1*k,.4-.05*k),(s*(.88+.02*k),.12+.12*k,-.02),(s*(.86+.03*k),.1+.13*k,-.5-.1*k),(s*(.8+.03*k),.06+.13*k,-.95-.13*k)],[.09,.14,.11,.006],9,20,'hair',.5,.7,mod=lambda q,t:1+.16*math.sin(q*3+t*14+k)),(.9,.95,1),'head'))
    # the hat. Birds have wintered in it
    def bm(a,t,r,zz): w=max(0,(r-.8)/1.0); return (r*math.sin(a)*(1+.06*math.sin(a*3+1)*w),-r*math.cos(a)*(1+.05*math.sin(a*2)*w),zz+w*(.16*math.sin(a*2+.6)+.07*math.sin(a*5+2)))
    H=(.22,.27,.68); p.append(TB(lathe([(.74,.78),(.92,.8),(1.35,.78),(1.78,.7),(1.84,.68),(1.8,.65),(1.35,.7),(.9,.72),(.76,.72)],60,'velvet',1.0,bm),H,'head')); cr=tube([(0,.1,.72),(0,.1,1.15),(.06,.1,1.62),(.2,.12,2.05),(.5,.16,2.42),(.86,.22,2.62),(1.2,.26,2.52)],[.8,.74,.58,.42,.27,.14,.012],28,46,'velvet',1.0,mod=lambda a,t:1+.05*math.sin(t*30+a)+.045*math.sin(a*3+t*11)+.02*math.sin(a*7+t*50)); p.append(TB(cr,H,'head','hat1','hat2',p=5))
    p.append(TB(lathe([(.83,.8),(.86,.84),(.83,1.02),(.79,1.04)],44,'cloth',.6,lambda a,t,r,zz:(r*math.sin(a),.1-r*math.cos(a),zz)),(.95,.14,.16),'head')); p+=[B(xf(lathe([(.0,.05),(.1,.05),(.13,.03),(.24,.03),(.27,.0),(.0,-.02)],28,'brass',.3),(.3,-.72,1.02),(pi/2,0,.38)),'head'),B(prim('ico','glow_ice',(.32,-.785,1.02),(.13,.07,.13),(0,0,.38),sub=2),'head')]
    sn=blob([sph(((1.08+.42*math.sin(i*2.7))*math.sin(a),-(1.08+.42*math.sin(i*2.7))*math.cos(a),.8+.1*math.sin(a*2+.6)),.3,(1.35,1.35,.33)) for i,a in enumerate([i*2*pi/19 for i in range(19)])],.055,2200,'snow',1.3,2,noise_=.03,nf=3); p.append(TB(sn,SNOW,'head'))
    for k in range(44): a=k*2*pi/44; r=1.76*(1+.055*math.sin(a*3+1)); zz=.7+.16*math.sin(a*2+.6)+.07*math.sin(a*5+2); L=.12+.4*abs(math.sin(k*1.7))**2; p.append(TB(tube([(r*math.sin(a),-r*math.cos(a),zz),(r*math.sin(a),-r*math.cos(a),zz-L*.5),(r*math.sin(a),-r*math.cos(a),zz-L)],[.036,.024,.002],5,4,'ice',.3),(1,1,1),'head'))
    finish_char('general',p,b,aod=.4,ground=False)
# ---------------------------------------------------------------- two people in one coat
def tup_face(z,s=1.0): # Tuppence from the neck up, as she is in chars.py
    H=[sph((0,.005,z+.12),.112,(1,1,1.02)),sph((0,-.03,z+.062),.082,(1.12,.92,.8)),sph((0,-.108,z+.083),.0165)]+[sph((x*.05,-.066,z+.06),.036) for x in(-1,1)]+[sph((x*.112,.01,z+.09),.026,(.4,.8,1.2)) for x in(-1,1)]; p=[T(blob(H,.0105,900,'skin',.5,3),1.0,1.0,1.0)]; hc=(1.0,.5,.22)
    for x in(-1,1): p+=[prim('sph','eye_white',(x*.043,-.0925,z+.108),(.042,.026,.05),ts=.1,seg=10),prim('sph','eye_dark',(x*.041,-.1045,z+.106),(.024,.014,.032),ts=.1,seg=8),prim('sph','eye_white',(x*.041-.005,-.1115,z+.114),(.007,.005,.008),ts=.1,seg=6)]
    r=random.Random(4)
    for i in range(9):
        a=-pi*.95+i*pi*1.9/8+pi/2+pi; x,y=math.cos(a),math.sin(a); L=.035 if y<-.75 else .07+.05*r.random(); p.append(T(tube([(x*.1,y*.1+.005,z+.17),(x*.122,y*.118+.005,z+.12),(x*.128,y*.125+.008,z+.12-L)],[.035,.03,.005],6,5,'hair',.16,.7),*hc))
    p.append(T(lathe([(.121,z+.13),(.1195,z+.17),(.102,z+.212),(.06,z+.24),(0,z+.248)],22,'hair',.14),*hc)); return p
@c6
def twocoat(): # one soldier, very tall, with a cold nose half way down
    b={'root':((0,0,0),(0,0,.1),None),'hips':((0,0,.02),(0,0,.5),'root'),'chest':((0,0,.75),(0,0,1.2),'hips'),'head':((0,-.01,1.42),(0,-.02,1.66),'chest'),'hemB':((0,.2,.6),(0,.4,.1),'hips')}
    for s,n in((1,'L'),(-1,'R')): b['arm'+n]=((s*.2,0,1.3),(s*.36,-.02,1.05),'chest'); b['fore'+n]=((s*.36,-.02,1.05),(s*.44,-.12,.82),'arm'+n); b['hand'+n]=((s*.44,-.12,.82),(s*.45,-.16,.7),'fore'+n)
    p=[B(e,'hips') for e in snowball_((0,0,ZB-.02),RB*1.03,11,800,.9,5,4)]; CO=(.5,.52,.72)
    ct=robe([(.41,.1),(.42,.28),(.385,.55),(.33,.78),(.31,.98),(.29,1.14),(.225,1.28),(.12,1.39)],'velvet',40,.55,8,.06,tintc=CO,seed=8,flat=.96); p.append(B(ct,'hips','chest','hemB',p=3.5)); p.append(TB(lathe([(.105,1.35),(.16,1.4),(.175,1.47),(.165,1.475),(.1,1.42)],28,'velvet',.3,lambda a,t,r,h:(r*math.sin(a),-r*math.cos(a),h-.05*max(0,math.cos(a))*t)),CO,'chest','head',p=3))
    # it does not quite do up. There is somebody looking out
    F=ZH-.34; y0=-.32; gap=blob([sph((0,-.3,F),.125,(1.0,.5,1.05))],.017,320,'eye_dark',.1,1); p.append(B(gap,'chest','hips')); f=[prim('ico','snow',(0,-.262,F),(.3,.2,.3),ts=.3,sub=3)]+[coal_((s*.056,-.36,F+.045),.021,3+s) for s in(-1,1)]; p+=[B(T(f[0],*SNOW),'chest','hips')]+[B(e,'chest','hips') for e in f[1:]]
    for s in(-1,1): # the edges of the coat, held apart
        p.append(TB(tube([(s*.012,-.345,F-.3),(s*.05,-.372,F-.15),(s*.128,-.352,F),(s*.05,-.332,F+.15),(s*.01,-.29,F+.29)],[.017,.022,.024,.021,.016],8,24,'velvet',.2,.6),(.4,.42,.6),'chest','hips'))
        for i in range(5): zz=1.2-i*.215; x=s*.09; r_=.292+.035*i-.004*i*i; p.append(B(prim('sph','brass',(x+(s*.06 if i in(1,2) else 0),-math.sqrt(max(0,r_*r_-x*x))*.96-.014,zz),(.052,.028,.052),ts=.1,seg=10),'chest' if i<3 else 'hips'))
        n='L' if s>0 else 'R'; p.append(B(T(tube([V(b['arm'+n][0])+V((0,0,.03)),b['arm'+n][1],b['fore'+n][1]],[.1,.088,.1],12,12,'velvet',.4,mod=lambda a,t:1+.08*math.sin(a*3+t*17)+.05*math.sin(t*31)),*CO),'chest','arm'+n,'fore'+n)); w=V(b['fore'+n][1]); p.append(TB(prim('cyl','velvet',tuple(w+V((0,0,.05))),(.22,.21,.1),(.3,s*-.2,0),.3,seg=16),(.9,.2,.18),'fore'+n))
        # twigs, in mittens
        p.append(TB(blob([sph(tuple(w+V((s*.005,-.03,-.06))),.06,(.8,1.0,1.15)),caps(tuple(w+V((0,-.06,-.04))),tuple(w+V((0,-.11,-.05))),.025,.022)],.012,300,'knit',.09,1),(.25,.42,1) if s<0 else (1,.2,.16),'hand'+n)); p+=[B(prim('sph','brass',(s*.2,0,1.33),(.17,.16,.045),(0,s*.32,0),.1,seg=12),'chest')]+[B(tube([(s*(.205+.08*math.sin(a)),-.076*math.cos(a),1.31-.02*abs(math.sin(a))),(s*(.215+.09*math.sin(a)),-.086*math.cos(a),1.24)],[.008,.007],5,3,'brass',.05),'chest') for a in [i*pi/7-.2 for i in range(9)]]
    p.append(TB(tube([(-.33,-.02,.8),(0,-.36,.79),(.33,-.02,.8),(0,.36,.8),(-.33,-.02,.8)],[.03]*5,8,40,'velvet',.2,.3),(.9,.88,.85),'chest','hips'))
    p+=[B(e,'head') for e in tup_face(1.44)]; zz=1.44+.155
    # a bearskin. It comes down to where her eyebrows would be
    p.append(TB(rough(lathe([(.125,zz-.055),(.155,zz-.05),(.17,zz+.05),(.165,zz+.2),(.14,zz+.3),(.08,zz+.36),(0,zz+.375)],28,'hair',.1),.017,18,4),(.2,.17,.26),'head')); p.append(B(tube([(-.135,-.03,zz-.02),(-.118,-.075,1.5),(0,-.105,1.452),(.118,-.075,1.5),(.135,-.03,zz-.02)],[.006]*5,5,22,'brass',.05),'head')); p.append(B(prim('sph','brass',(0,-.165,zz+.1),(.08,.03,.09),ts=.1,seg=12),'head')); p.append(TB(tube([(.15,-.04,zz+.06),(.19,-.05,zz+.17),(.18,-.03,zz+.28)],[.01,.03,.004],6,9,'hair',.08),(1,.25,.2),'head'))
    X={'x_n'+k:[B(xf(e,(0,-.262,F-.012),(0,0,0),.86),'chest','hips') for e in till_nose(RH,k)] for k in('carrot','peg','candle')}; finish_char('twocoat',p,b,X,aod=.3)
if __name__=='__main__':
    import time,fnmatch
    for n,f in C6.items():
        if len(sys.argv)<2 or any(fnmatch.fnmatch(n,w) for w in sys.argv[1:]):
            t=time.time(); reset(); random.seed(1)
            try: f()
            except Exception as e:
                import traceback; traceback.print_exc(); print('FAILED',n)
            print(n,'%.1fs'%(time.time()-t))
