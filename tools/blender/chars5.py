# Everybody on the last train.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from chars4 import *
C5={}
def c5(f): C5[f.__name__]=f; return f
def TB(o,c,*bones,**k): return B(tint(o,c),*bones,**k)
FUR=(.62,.52,.72); NAVY=(.2,.24,.62)
@c5
def halt(): # Mr Halt, the guard. He has never seen the train, but he has a very clear idea of it
    b=hbones(1.56,.23,.98,hem=.25,hemz=.24); p=[]; z=1.3
    # a mole's head is mostly the front of it
    S=[sph((0,.03,z+.1),.165,(1.08,1.05,1)),sph((0,.0,z-.02),.17,(1.1,.95,.8)),caps((0,-.06,z+.06),(0,-.27,z+.03),.125,.055),sph((-.08,-.08,z+.02),.09),sph((.08,-.08,z+.02),.09)]
    p.append(TB(blob(S,.013,1300,'hair',.24,2,noise_=.005,nf=22),FUR,'head'))
    n=blob([sph((0,-.325,z+.035),.045,(1.15,1,1)),*[sph((.045*math.cos(a),-.345,z+.035+.045*math.sin(a)),.021) for a in [i*pi/4 for i in range(8)]]],.009,260,'skin',.1,1); p.append(TB(n,(1.7,.85,.95),'head'))
    for s in(-1,1):
        # little round glasses: he was told they would help
        p+=[B(q,'head') for q in [tube([(s*.075+.047*math.cos(a),-.166,z+.115+.047*math.sin(a)) for a in [i*pi/8 for i in range(17)]],[.0075]*17,5,mat='brass',ts=.1,raw=True,cap=False),xf(lathe([(.0,.004),(.045,.0)],16,'eye_dark',.1),(s*.075,-.165,z+.115),(pi/2,0,0)),tube([(s*.122,-.166,z+.12),(s*.165,-.08,z+.13),(s*.168,.05,z+.12)],[.006]*3,4,8,'brass',.1)]]
        p.append(B(prim('sph','eye_white',(s*.062,-.174,z+.132),(.014,.006,.014),ts=.1,seg=6),'head'))
        for i in range(4): p.append(TB(tube([(s*.04,-.27,z+.03-.012*i),(s*.15,-.3,z+.05-.035*i),(s*.25,-.25,z+.05-.055*i)],[.0045,.004,.001],3,6,'hair',.2),(1.7,1.6,1.7),'head'))
    p.append(B(tube([(-.03,-.17,z+.125),(0,-.18,z+.137),(.03,-.17,z+.125)],[.006]*3,4,6,'brass',.1),'head'))
    # moustache, regulation
    for s in(-1,1): p.append(TB(tube([(s*.01,-.3,z-.012),(s*.07,-.295,z-.03),(s*.13,-.25,z-.02),(s*.165,-.215,z+.01)],[.02,.032,.024,.004],7,10,'hair',.12,.7,mod=lambda a,t:1+.14*math.sin(a*4+t*16)),(1.35,1.25,1.35),'head'))
    # the coat: long, blue, two rows of buttons, and let out twice
    ct=robe([(.36,.13),(.345,.3),(.325,.52),(.315,.72),(.3,.9),(.265,1.06),(.2,1.18),(.13,1.25)],'velvet',30,.6,9,.075,tintc=NAVY,seed=3,flat=.9); p.append(B(ct,'hips','spine','chest','hemF','hemB','hemL','hemR'))
    p.append(TB(ring(.128,1.235,.05,'velvet',20,.95,ts=.3),NAVY,'chest','neck')); p.append(TB(ring(.31,.76,.028,'velvet',22,.9,ts=.2),(.12,.1,.14),'hips','spine')); p.append(B(prim('box','brass',(0,-.292,.76),(.1,.03,.075),ts=.2,bevel=.008),'hips','spine'))
    for s in(-1,1):
        for i in range(5): zz=1.1-i*.13; r_=.262+.022*i; x=s*(.075-.006*i); p.append(B(prim('sph','brass',(x,-math.sqrt(max(0,r_*r_-x*x))*.9-.012,zz),(.042,.024,.042),ts=.1,seg=8),'chest' if i<2 else 'spine','hips'))
        p.append(TB(tube([(s*.06,-.16,1.2),(s*.13,-.17,1.17),(s*.2,-.1,1.16),(s*.23,.0,1.15)],[.012]*4,5,10,'brass',.1),(1,1,1),'chest'))
        p.append(B(tube([(s*.17,0,1.185),(s*.23,0,1.165),(s*.285,0,1.12)],[.05,.045,.03],7,6,'brass',.15,.4),'chest','clav'+('L' if s>0 else 'R')))
    for n in 'LR':
        s=1 if n=='L' else -1; p+=sleeve(b,n,'velvet',(.095,.088,.085,.1),tintc=NAVY,fold=.07); w=V(b['fore'+n][1]); p.append(TB(prim('cyl','cloth',tuple(w+V((0,.0,.045))),(.2,.18,.04),(.1,s*-.1,0),.2,seg=14),(1.6,.3,.25),'fore'+n))
        # spades. They were for something else originally
        h0,h1=V(b['hand'+n][0]),V(b['hand'+n][1]); S=[sph(tuple(h0.lerp(h1,.35)),.075,(.6,1.05,1.1)),caps(tuple(h0),tuple(h0.lerp(h1,.5)),.045,.07)]+[caps(tuple(h0.lerp(h1,.5)+V((0,(i-1.5)*.036,0))),tuple(h1+V((s*.004,(i-1.5)*.05,-.02))),.024,.018) for i in range(4)]; p.append(TB(blob(S,.011,520,'skin',.2,1),(1.55,.85,.9),'hand'+n))
        for i in range(4): q=h1+V((s*.004,(i-1.5)*.05,-.02)); p.append(TB(tube([tuple(q),tuple(q+V((0,-.004,-.05)))],[.014,.002],5,3,'bone',.1),(1.5,1.35,1.2),'hand'+n))
    p+=legs(b,'cloth',.075,(.16,.18,.4)); p+=boots(b,s=1.12,tintc=(.12,.1,.12),L=1.2)
    # watch chain, a whistle, a satchel for the tickets, the punch
    p.append(B(tube([(-.13,-.3,.84),(-.05,-.325,.79),(.05,-.322,.8),(.12,-.3,.86)],[.007]*4,4,14,'brass',.05,mod=lambda a,t:1+.5*math.sin(t*90)),'spine')); p.append(B(tube([(.03,-.27,1.04),(.035,-.3,.97)],[.014,.016],6,3,'brass',.1),'chest'))
    sl=[(-.19,-.12,1.17),(-.05,-.275,1.02),(.13,-.27,.86),(.3,-.09,.72)]; p.append(TB(tube(sl,[.02]*4,5,16,'velvet',.2,.35),(.5,.28,.16),'chest','spine','hips')); p.append(TB(prim('box','velvet',(.345,-.02,.62),(.09,.24,.2),(0,-.06,0),.3,.02),(.6,.34,.2),'hips')); p.append(TB(prim('box','velvet',(.392,-.02,.67),(.012,.25,.11),(0,-.06,0),.3,.004),(.5,.28,.16),'hips'))
    for i in range(4): p.append(TB(prim('box','paper',(.345,-.08+i*.04,.735),(.05,.03,.05),(0,.1*(i-1.5),0),.2),((1.6,1.4,1.0),(.6,1.0,1.5),(1.6,.7,.6),(1.4,1.5,.7))[i],'hips'))
    # the cap: brass on the front, nothing much under it
    zc=z+.215; q=[TB(lathe([(.155,zc-.03),(.165,zc),(.16,zc+.045),(.215,zc+.1),(.212,zc+.125),(.12,zc+.14),(0,zc+.142)],26,'velvet',.4,lambda a,t,r,zz:(r*math.sin(a),-r*1.06*math.cos(a)+.01,zz+.03*math.cos(a)*(1 if t>.45 else 0))),NAVY,'head'),TB(lathe([(.166,zc-.02),(.172,zc),(.168,zc+.03)],26,'cloth',.3,lambda a,t,r,zz:(r*math.sin(a),-r*1.06*math.cos(a)+.01,zz)),(1.6,.3,.25),'head'),TB(blob([sph((0,-.19,zc-.025),.115,(1.15,.8,.15))],.012,240,'velvet',.1,1),(.07,.06,.09),'head'),B(tube([(-.13,-.135,zc-.012),(-.07,-.186,zc-.012),(0,-.198,zc-.01),(.07,-.186,zc-.012),(.13,-.135,zc-.012)],[.0075]*5,5,14,'brass',.05),'head')]
    q+=[B(prim('sph','brass',(0,-.188,zc+.07),(.075,.03,.085),ts=.1,seg=12),'head')]+[B(tube([(s*.03,-.18,zc+.07),(s*.085,-.17,zc+.085),(s*.12,-.145,zc+.11)],[.014,.018,.003],5,7,'brass',.1,.5),'head') for s in(-1,1)]
    finish_char('halt',p,b,{'x_gcap':q},aod=.35)
@c5
def inspector(): # what a rule looks like when nobody has asked it anything for thirty years
    b=hbones(2.66,.24,1.15,hem=.24,hemz=.12); p=[]; z=2.2; K=(.09,.09,.13)
    p.append(B(robe([(.5,.03),(.42,.25),(.34,.7),(.3,1.15),(.28,1.5),(.3,1.8),(.26,2.0),(.14,2.1),(.1,2.14)],'velvet',34,.8,11,.11,tintc=K,seed=6,flat=.8),'hips','spine','chest','hemF','hemB','hemL','hemR',p=5))
    # a short cape over it, and a collar that has been turned up since the weather was invented
    cp=robe([(.44,1.38),(.42,1.52),(.38,1.74),(.33,1.94),(.18,2.08)],'velvet',32,.7,12,.1,tintc=(.11,.11,.17),seed=9,flat=.84); p.append(B(cp,'chest','spine','clavL','clavR'))
    col=lathe([(.15,2.04),(.19,2.12),(.235,2.28),(.26,2.36)],26,'velvet',.5,lambda a,t,r,zz:(r*math.sin(a),-r*.9*math.cos(a)+.02,zz-.17*max(0,math.cos(a))**2*t)); mod(col,'SOLIDIFY',thickness=.014,offset=0); p.append(TB(col,(.13,.12,.19),'chest','neck'))
    for i in range(7): p.append(B(prim('sph','brass',(0,-.245-.012*i-(.02 if i>4 else 0),1.32-i*.17),(.05,.03,.05),ts=.1,seg=8),'spine' if i<2 else 'hips','hemF' if i>3 else 'spine' if i>=2 else 'hips'))
    p+=[B(tube([(-.04,-.3,1.5),(-.2,-.33,1.36),(-.27,-.24,1.5)],[.008]*3,4,14,'brass',.05,mod=lambda a,t:1+.5*math.sin(t*90)),'chest','spine')]
    # the head: a signal lamp with a hood over each eye. Only one of them is ever open
    p+=[TB(q,(.55,.5,.6),'head') for q in [prim('box','iron',(0,.0,z+.17),(.27,.25,.4),(0,0,0),.4,.03),lathe([(.19,z+.36),(.2,z+.39),(.12,z+.46),(.06,z+.52),(.07,z+.55),(.03,z+.6),(0,z+.61)],16,'iron',.4),prim('box','iron',(0,0,z-.03),(.31,.29,.05),(0,0,0),.4,.012)]]
    p+=[B(prim('cyl','iron',(0,0,z-.09),(.12,.12,.14),(0,0,0),.3,seg=10),'neck','head')]
    for zz in(z+.255,z+.085): p+=[TB(xf(lathe([(.082,.0),(.088,.13),(.1,.135),(.098,.0)],18,'iron',.3,lambda a,t,r,h:(r*math.sin(a),-r*math.cos(a),h*(1 if math.cos(a)<-.1 else .35))),(0,-.12,zz),(pi/2,0,0)),(.5,.45,.55),'head'),B(xf(lathe([(.0,.004),(.08,.0)],18,'eye_dark',.2),(0,-.127,zz),(pi/2,0,0)),'head'),B(tube([(.085*math.cos(a),-.13,zz+.085*math.sin(a)) for a in [i*pi/9 for i in range(19)]],[.009]*19,5,mat='brass',ts=.1,raw=True,cap=False),'head')]
    lens=lambda zz,m:[B(xf(lathe([(.0,.03),(.05,.022),(.077,.0)],18,m,.2),(0,-.13,zz),(pi/2,0,0)),'head')]
    # the arms: two planks. They have never held anything
    for s,n in((1,'L'),(-1,'R')):
        a0,a1,a2,a3=V(b['arm'+n][0]),V(b['arm'+n][1]),V(b['fore'+n][1]),V(b['hand'+n][1]); d=(a3-a0).normalized(); L=1.12; a=math.atan2(d.x,-d.z)
        for (u0,u1,c) in ((.0,.62,(2.3,.35,.25)),(.62,.8,(1.7,1.6,1.5)),(.8,1.0,(2.3,.35,.25))): m=a0+d*L*(u0+u1)/2; p.append(TB(prim('box','planks',tuple(m+V((s*.05,0,0))),(.036,.2+.06*u1,L*(u1-u0)+.004),(0,-a,0),.5,.006),c,'arm'+n))
        p+=[TB(prim('sph','iron',tuple(a0+V((s*.03,0,0))),(.2,.22,.2),ts=.3,seg=10),(.6,.55,.65),'arm'+n,'clav'+n),TB(blob([sph(tuple(a0+V((-s*.02,.0,.03))),.13,(1.1,.95,.8))],.02,220,'velvet',.4,1),K,'clav'+n,'chest')]
    # a book of rules on a chain, and a bell that says him before he does
    p+=[TB(prim('box','velvet',(.33,-.02,1.02),(.07,.22,.3),(0,0,0),.3,.012),(.5,.12,.1),'hips'),TB(prim('box','paper',(.33,-.035,1.02),(.05,.2,.27),(0,0,0),.2),(1.4,1.3,1.0),'hips'),B(tube([(.24,-.05,1.4),(.33,-.03,1.17)],[.008]*2,4,10,'brass',.05),'hips','spine')]
    p.append(B(xf(lathe([(.075,.0),(.078,.01),(.05,.07),(.03,.1),(0,.11)],14,'brass',.2),(-.31,-.03,.98)),'hips'))
    finish_char('inspector',p,b,{'x_red':lens(z+.255,'glow_red'),'x_green':lens(z+.085,'glow_green')},aod=.5)
@c5
def express(): # the postmaster. It will get there
    b={'root':((0,0,0),(0,0,.1),None),'hips':((0,.3,.2),(0,.0,.24),'root'),'spine':((0,.0,.24),(0,-.42,.3),'hips'),'chest':((0,-.42,.3),(0,-.62,.72),'spine'),'neck':((0,-.62,.72),(0,-.66,1.06),'chest'),'head':((0,-.66,1.06),(0,-.72,1.3),'neck'),'tail1':((0,.3,.16),(0,1.1,.06),'hips'),'shell':((0,.2,.3),(0,.3,1.2),'hips')}
    for s,n in((1,'L'),(-1,'R')): b['arm'+n]=((s*.09,-.7,1.28),(s*.16,-.74,1.52),'head'); b['fore'+n]=((s*.16,-.74,1.52),(s*.2,-.8,1.74),'arm'+n)
    S=[caps((0,1.0,.05),(0,.4,.13),.05,.2),caps((0,.4,.13),(0,-.4,.16),.24,.24),caps((0,-.4,.18),(0,-.62,.6),.25,.22),caps((0,-.62,.6),(0,-.66,1.06),.21,.19),sph((0,-.7,1.16),.2,(1.08,1.02,.95)),sph((0,-.83,1.08),.11,(1.4,.9,.8))]+[sph((s*.11,-.79,1.08),.075) for s in(-1,1)]
    for s in(-1,1): S+=[caps((s*.09,-.7,1.26),(s*.16,-.74,1.52),.045,.032),caps((s*.16,-.74,1.52),(s*.2,-.8,1.72),.032,.03),sph((s*.2,-.8,1.75),.062),caps((s*.1,-.86,.98),(s*.16,-.98,.9),.03,.02)]
    BN=['hips','spine','chest','neck','head','tail1','armL','armR','foreL','foreR']; bd=blob(S,.022,2600,'toad',.6,2,noise_=.01,nf=8); warp(bd,lambda v:V((v.x,v.y,max(0,v.z)))); p=[TB(bd,(1.25,.95,.7),*BN,p=6)]
    fr=[]; 
    for i in range(40):
        t=i/39; y=1.0-1.5*t; w=.06+.23*math.sin(pi*min(1,t*1.15+.05))**.6
        for s in(-1,1): fr.append(TB(prim('sph','toad',(s*w,y,.035),(.1,.08,.06),ts=.3,seg=6),(1.4,.95,.6),'tail1' if y>.4 else 'hips' if y>0 else 'spine'))
    p+=fr
    for s,n in((1,'L'),(-1,'R')): p+=[B(prim('sph','eye_white',(s*.205,-.835,1.76),(.105,.09,.105),ts=.1,seg=12),'fore'+n),B(prim('sph','eye_dark',(s*.21,-.878,1.755),(.045,.022,.05),ts=.1,seg=8),'fore'+n),TB(blob([sph((s*.202,-.812,1.79),.062,(1.05,1.1,.7))],.012,120,'toad',.2,1),(1.2,.9,.65),'fore'+n)]
    # a moustache of great length and very little speed
    for s in(-1,1): p.append(TB(tube([(s*.02,-.93,1.06),(s*.1,-.96,1.02),(s*.22,-.94,.96),(s*.3,-.9,1.03)],[.03,.045,.034,.004],7,12,'hair',.15,.7,mod=lambda a,t:1+.14*math.sin(a*4+t*16)),(1.6,1.5,1.3),'head'))
    p.append(TB(tube([(-.09,-.92,.965),(0,-.945,.95),(.09,-.92,.965)],[.012]*3,5,8,'velvet',.1),(.2,.1,.1),'head'))
    # the shell: striped like a stamp drawer, with the round on its back
    n_=74; pts=[]; rs=[]
    for i in range(n_): a=-.5+i*.27; q=.66*math.exp(-.047*i); pts.append((.30*(1-math.exp(-.06*i))*(1),.24-q*math.cos(a)*1.0,.86+q*math.sin(a))); rs.append(.43*math.exp(-.047*i))
    for s in(1,-1): sh=tube([(s*x,y,zz) for x,y,zz in pts],rs,14,mat='porcelain',ts=.5,raw=True,mod=lambda a,t:1+.03*math.sin(t*170)); p.append(TB(sh,(.85,.36,.2) if s>0 else (.8,.34,.19),'shell'))
    for s in(1,-1): p.append(TB(tube([(s*(x+rs[i]*.93),y,zz) for i,(x,y,zz) in enumerate(pts) if i>8],[.035*math.exp(-.03*i) for i in range(n_-9)],5,mat='porcelain',ts=.2,raw=True),(1.7,1.25,.7),'shell'))
    p.append(TB(blob([sph((0,.24,.86),.5,(.62,1,1))],.05,500,'porcelain',.5,1),(.8,.34,.2),'shell'))
    # strap, satchel, letters
    p+=[TB(tube([(-.33,-.05,.55),(-.42,.2,1.1),(-.2,.3,1.5),(.2,.3,1.5),(.44,.2,1.1),(.42,.05,.6)],[.028]*6,5,24,'velvet',.2,.35),(.5,.28,.16),'shell'),TB(prim('box','velvet',(.5,.12,.62),(.14,.42,.34),(0,0,0),.3,.03),(.62,.35,.2),'shell'),TB(prim('box','velvet',(.575,.12,.7),(.02,.43,.2),(0,0,0),.3,.006),(.5,.28,.16),'shell'),B(prim('box','brass',(.592,.12,.62),(.02,.07,.06),ts=.1),'shell')]
    R_=random.Random(4)
    for i in range(6): p.append(TB(prim('box','paper',(.5+R_.uniform(-.03,.03),-.03+i*.06,.84+R_.uniform(-.02,.03)),(.025,.2,.14),(R_.uniform(-.3,.3),0,R_.uniform(-.2,.2)),.2),((1.6,1.45,1.1),(1.3,1.35,1.6),(1.6,1.1,1.0))[i%3],'shell'))
    zc=1.33; q=[TB(lathe([(.15,zc-.03),(.158,zc),(.152,zc+.04),(.19,zc+.09),(.185,zc+.11),(.1,zc+.125),(0,zc+.127)],24,'velvet',.4,lambda a,t,r,zz:(r*.8*math.sin(a),-r*math.cos(a)-.71,zz+.03*math.cos(a)*(t>.45))),(.16,.2,.55),'head'),TB(blob([sph((0,-.87,zc-.02),.1,(1.05,.8,.15))],.012,200,'velvet',.1,1),(.06,.06,.09),'head'),B(prim('sph','brass',(0,-.872,zc+.055),(.07,.03,.06),ts=.1,seg=10),'head')]
    finish_char('express',p+q,b,aod=.5)
@c5
def clinker(): # the fire. This is what it is wearing
    b=hbones(2.05,.3,1.12,hem=0); p=[]; z=1.62; R_=random.Random(3); K=(.17,.14,.16)
    core=blob([caps((0,0,.86),(0,0,1.15),.25,.3),caps((0,0,1.15),(0,0,1.45),.32,.27),sph((0,-.02,z+.12),.19,(1.05,1,1.1)),*[caps(tuple(V(b['arm'+n][0])),tuple(V(b['arm'+n][1])),.12,.1) for n in 'LR'],*[caps(tuple(V(b['fore'+n][0])),tuple(V(b['fore'+n][1])),.1,.11) for n in 'LR'],*[caps(tuple(V(b['leg'+n][0])),tuple(V(b['leg'+n][1])),.15,.12) for n in 'LR'],*[caps(tuple(V(b['shin'+n][0])),tuple(V(b['shin'+n][1])),.12,.11) for n in 'LR']],.04,1900,'lava_amber',.5,1)
    BN=['hips','spine','chest','neck','head']+[k+n for k in('arm','fore','leg','shin') for n in 'LR']; p.append(TB(core,(1,.55,.25),*BN,p=5))
    def lump(c,r,*bn): 
        o=sharp(rough(prim('ico','rock',c,(2*r*R_.uniform(.8,1.2),2*r*R_.uniform(.8,1.2),2*r*R_.uniform(.7,1.1)),(R_.uniform(0,3),R_.uniform(0,3),0),ts=.5,sub=1),r*.16,2.4/r*.2,R_.randint(0,99)),18); p.append(TB(o,K,*bn))
    for i in range(52): a=R_.uniform(0,6.28); zz=R_.uniform(.84,1.54); lump((.31*math.sin(a)*(1+.1*(zz-.9)),-.27*math.cos(a),zz),R_.uniform(.09,.15),'chest' if zz>1.25 else 'spine' if zz>1.02 else 'hips')
    for n in 'LR':
        for bn,r_,k in(('arm',.1,8),('fore',.11,9),('leg',.12,9),('shin',.115,8)):
            a0,a1=V(b[bn+n][0]),V(b[bn+n][1])
            for i in range(k): a=R_.uniform(0,6.28); q=a0.lerp(a1,(i+.5)/k); lump(tuple(q+V((.1*math.sin(a),.1*math.cos(a),0))),R_.uniform(.75,1.1)*r_*.8,bn+n)
        h=V(b['hand'+n][1]); 
        for i in range(4): lump(tuple(h+V((0,(i-1.5)*.07,.03*abs(i-1.5)))),.065,'hand'+n)
        lump(tuple(V(b['hand'+n][0])+V((0,0,-.04))),.11,'hand'+n); f=V(b['foot'+n][1]); lump((f.x,f.y+.12,.08),.13,'foot'+n); lump((f.x,f.y+.0,.06),.1,'foot'+n)
    for i in range(12): a=i*pi/6+.2; lump((.17*math.sin(a),-.15*math.cos(a)+.03,z+.0+R_.uniform(-.02,.03)),.065,'head') if math.cos(a)<.75 else None
    for i in range(9): a=i*2*pi/9; lump((.16*math.sin(a),-.13*math.cos(a)+.05,z+.21),.07,'head') if math.cos(a)<.6 else None
    p+=[TB(prim('sph','eye_dark',(s*.075,-.185,z+.15),(.07,.04,.09),ts=.1,seg=10),(1,1,1),'head') for s in(-1,1)]+[TB(prim('sph','eye_dark',(0,-.19,z+.02),(.1,.05,.06),ts=.1,seg=10),(1,1,1),'head')]
    # somebody's jacket, scorched, and somebody's cap
    j=robe([(.42,.72),(.4,.86),(.39,1.1),(.4,1.3),(.36,1.46),(.2,1.58)],'cloth',26,.5,9,.09,tintc=(.22,.26,.5),seed=5,flat=.88,front=.9); p.append(B(j,'hips','spine','chest'))
    cap=[TB(lathe([(.17,z+.24),(.175,z+.28),(.24,z+.34),(.23,z+.37),(.12,z+.4),(0,z+.4)],22,'cloth',.3,lambda a,t,r,zz:(r*math.sin(a),-r*1.08*math.cos(a)+.01,zz+.02*math.cos(a)*(t>.4))),(.2,.22,.42),'head'),TB(blob([sph((0,-.21,z+.25),.13,(1.1,.8,.14))],.015,160,'velvet',.1,1),(.08,.07,.1),'head'),B(prim('sph','brass',(0,-.2,z+.31),(.07,.03,.07),ts=.1,seg=8),'head')]
    finish_char('clinker',p,b,{'x_cap':cap},aod=.3)
@c5
def smut(): # there is one in your eye
    b={'root':((0,0,0),(0,0,.1),None),'hips':((0,0,.06),(0,0,.2),'root'),'chest':((0,0,.2),(0,0,.42),'hips'),'head':((0,0,.42),(0,0,.66),'chest')}
    for s,n in ((1,'L'),(-1,'R')): b['arm'+n]=((s*.2,-.02,.34),(s*.32,-.06,.3),'chest'); b['fore'+n]=((s*.32,-.06,.3),(s*.4,-.14,.26),'arm'+n); b['foot'+n]=((s*.09,-.02,.1),(s*.1,-.12,.03),'hips')
    R_=random.Random(5); o=rough(prim('ico','hair',(0,0,.34),(.46,.44,.46),ts=.22,sub=3),.022,9,2); p=[TB(o,(.13,.12,.17),'chest','head','hips',p=4)]
    for i in range(70):
        u=R_.uniform(-1,1); a=R_.uniform(0,6.28); q=V((math.sqrt(1-u*u)*math.cos(a),math.sqrt(1-u*u)*math.sin(a),u)); 
        if q.y<-.72 and abs(q.z)<.5: continue
        c=V((0,0,.34))+q*.215; e=q+V((R_.uniform(-.5,.5),R_.uniform(-.5,.5),.35)); p.append(TB(tube([tuple(c),tuple(c+q*.06),tuple(c+q*.07+e*.055)],[.03,.018,.002],4,4,'hair',.15,.6),(.16,.14,.2),'head' if q.z>.2 else 'chest'))
    for s,n in((1,'L'),(-1,'R')): p+=[B(prim('sph','eye_white',(s*.082,-.205,.4),(.12,.07,.135),(0,0,s*.25),ts=.1,seg=12),'chest','head'),B(prim('sph','glow_amber',(s*.076,-.236,.395),(.062,.03,.075),(0,0,s*.25),ts=.1,seg=10),'chest','head'),B(prim('sph','eye_dark',(s*.073,-.25,.395),(.026,.014,.044),ts=.1,seg=8),'chest','head'),TB(tube([tuple(b['arm'+n][0]),tuple(b['arm'+n][1]),tuple(b['fore'+n][1])],[.026,.02,.03],5,7,'velvet',.1),(.12,.1,.15),'arm'+n,'fore'+n),TB(blob([caps((s*.09,.0,.1),(s*.1,-.08,.035),.03,.04)],.014,90,'velvet',.1,1),(.12,.1,.15),'foot'+n)]
    finish_char('smut',p,b,aod=.2)

import chars as CH
def borrow(f): # somebody who already exists, before they have been put away
    got={}; keep_=CH.finish_char; CH.finish_char=lambda name,p,b,ex=None,**k:got.update(p=p,b=b,ex=ex or {},k=k)
    try: f()
    finally: CH.finish_char=keep_
    return got
def drop_(ex):
    for ps in ex.values():
        for o in ps: bpy.data.objects.remove(o)
@c5
def clerk(): # of Ditto and Ditto. One of them is waiting for the other one to play
    g_=borrow(CH.skel); drop_(g_['ex']); p,b=g_['p'],g_['b']; z=1.74
    p+=[TB(lathe([(.118,z-.0),(.175,z-.016),(.192,z+.006),(.18,z+.018),(.124,z+.012),(.128,z+.05),(.125,z+.09),(.1,z+.135),(.045,z+.155),(0,z+.158)],26,'velvet',.2,lambda a,t,r,zz:(r*math.sin(a),-r*1.12*math.cos(a)-.015,zz+(.03*abs(math.sin(a))**2 if r>.14 else 0))),(.13,.12,.15),'head'),TB(lathe([(.126,z+.014),(.134,z+.016),(.134,z+.042),(.127,z+.044)],26,'cloth',.2,lambda a,t,r,zz:(r*math.sin(a),-r*1.12*math.cos(a)-.015,zz)),(.4,.2,.55),'head')]
    J=(.2,.2,.24); j=robe([(.25,.7),(.235,.86),(.225,1.05),(.24,1.25),(.2,1.42),(.1,1.5)],'cloth',26,.45,8,.05,tintc=J,seed=2,flat=.84,front=.8); p.append(B(j,'hips','spine','chest'))
    for n in 'LR': p+=sleeve(b,n,'cloth',(.07,.062,.055,.062),.35,tintc=J,fold=.06)
    p+=[TB(ring(.085,1.5,.022,'cloth',18,.95,ts=.2),(1.7,1.65,1.6),'neck','chest'),TB(tube([(0,-.1,1.485),(0,-.17,1.4),(0,-.185,1.2),(0,-.18,1.06)],[.02,.026,.034,.012],6,10,'cloth',.1,.35),(1.3,.3,.35),'chest','spine'),TB(prim('box','cloth',(-.13,-.185,1.33),(.06,.012,.04),(0,.1,0),.1),(1.6,1.6,1.7),'chest')]
    finish_char('clerk',p,b,aod=.35)
@c5
def pell(): # Mrs Pell. The next one is hers
    g_=borrow(CH.brack); p,b=g_['p'],g_['b']; z=1.6
    for o in p[:2]: o['tint']=[.42,.62,.5]
    p[1]['tint']=[1.25,.8,1.5]
    p+=[TB(lathe([(.1,z+.03),(.2,z-.0),(.33,z-.03),(.34,z-.015),(.2,z+.03),(.14,z+.05),(.135,z+.13),(.11,z+.16),(0,z+.17)],28,'straw',.35,lambda a,t,r,zz:(r*(1+.04*math.sin(a*3))*math.sin(a),-r*math.cos(a)+.03,zz-.03*math.cos(a*2)*(r>.2))),(.8,.45,1.0),'head'),TB(lathe([(.142,z+.05),(.15,z+.055),(.148,z+.09),(.138,z+.095)],24,'cloth',.2,lambda a,t,r,zz:(r*math.sin(a),-r*math.cos(a)+.03,zz)),(1.4,.7,.25),'head')]
    # things on it: two roses, a plum, and a feather off somebody she is not going to mention in front of the goose
    for x,y,c in((.1,-.09,(1.7,.4,.5)),(.02,-.13,(1.8,1.3,.4)),(-.07,-.11,(.6,.3,1.3))): p.append(TB(rough(prim('ico','velvet',(x,y+.03,z+.085),(.075,.07,.07),ts=.1,sub=2),.012,30,3),c,'head'))
    p.append(TB(tube([(.12,.0,z+.08),(.2,.06,z+.24),(.16,.18,z+.36),(.02,.27,z+.36)],[.012,.045,.05,.008],6,14,'wing',.2,.2),(1.7,1.6,1.7),'head'))
    finish_char('pell',p,b,aod=.4)
@c5
def arthur(): # TO BE MET
    b=hbones(1.12,.185,.95,hem=.19,hemz=.42); p=[]; z=.86; SK=(1.45,1.08,.95); CO=(.42,.32,.22)
    h=blob([sph((0,0,z+.115),.125,(1.02,1,1.02)),sph((0,-.045,z+.06),.09,(1.12,.95,.8)),*[sph((s*.06,-.075,z+.062),.04) for s in(-1,1)],sph((0,-.127,z+.082),.021),*[sph((s*.128,.0,z+.09),.028,(.5,.9,1.15)) for s in(-1,1)],caps((0,.0,z-.03),(0,0,z+.04),.05,.055)],.011,1100,'skin',.25,2); p.append(TB(h,SK,'head','neck'))
    for s in(-1,1):
        p+=[B(prim('sph','eye_white',(s*.046,-.1,z+.113),(.046,.034,.054),ts=.1,seg=12),'head'),B(prim('sph','eye_dark',(s*.045,-.115,z+.111),(.026,.014,.034),ts=.1,seg=10),'head'),B(prim('sph','eye_white',(s*.039,-.1225,z+.12),(.008,.005,.008),ts=.1,seg=6),'head'),TB(tube([(s*.024,-.116,z+.158),(s*.05,-.122,z+.17),(s*.08,-.104,z+.16)],[.006,.009,.004],5,6,'hair',.1),(.5,.34,.24),'head')]
        for i in range(3): p.append(TB(prim('sph','skin',(s*(.052+i*.013),-.112+.006*i,z+.066+.009*(i%2)),(.007,.005,.007),ts=.1,seg=5),(.8,.45,.35),'head'))
    p.append(TB(tube([(-.028,-.121,z+.036),(0,-.126,z+.031),(.028,-.121,z+.037)],[.004,.0055,.004],5,6,'skin',.1),(.75,.35,.32),'head'))
    R_=random.Random(8)
    for i in range(20): a=R_.uniform(-2.3,2.3)+pi; x,y=.122*math.sin(a),-.12*math.cos(a); p.append(TB(tube([(x*.85,y*.85,z+.19),(x*1.05,y*1.05,z+.135),(x*1.08+R_.uniform(-.02,.02),y*1.08,z+.07+R_.uniform(-.02,.02))],[.022,.024,.004],5,6,'hair',.15,.6),(.6,.4,.26),'head'))
    # a cap somebody bought with room in it
    p+=[TB(lathe([(.126,z+.158),(.14,z+.175),(.178,z+.205),(.172,z+.24),(.11,z+.262),(0,z+.268)],24,'cloth',.16,lambda a,t,r,zz:(r*(1+.03*math.cos(a*8))*math.sin(a),-r*(1.06+.12*max(0,math.cos(a)))*math.cos(a),zz)),(.68,.62,.45),'head'),TB(blob([sph((0,-.155,z+.168),.088,(1.15,.8,.16))],.011,200,'cloth',.1,1),(.55,.5,.36),'head'),TB(prim('sph','cloth',(0,0,z+.27),(.03,.03,.02),ts=.1,seg=8),(.5,.45,.34),'head')]
    p.append(TB(robe([(.2,.34),(.19,.46),(.175,.6),(.16,.74),(.1,.84),(.07,.87)],'cloth',24,.35,8,.05,seed=2,flat=.88,noise_=.005),CO,'hips','spine','chest','hemF','hemB','hemL','hemR'))
    p.append(TB(ring(.085,.868,.026,'cloth',18,.95,ts=.2),(1.3,.35,.25),'neck','chest')); p.append(TB(tube([(.05,-.085,.86),(.085,-.15,.74),(.07,-.175,.58)],[.028,.032,.022],6,8,'cloth',.2,.5),(1.3,.35,.25),'chest','spine'))
    for i in range(3): p.append(TB(prim('sph','brass',(0,-.158-.012*i,.72-i*.1),(.026,.014,.026),ts=.1,seg=8),(1,1,1),'chest' if i<1 else 'spine','hips'))
    for n in 'LR': p+=sleeve(b,n,'cloth',(.062,.056,.054,.06),tintc=CO,fold=.06); p+=hand(b,n,'skin',.78,.2,tintc=SK)
    # one sock up
    for n in 'LR':
        f0,f1=V(b['shin'+n][0]),V(b['shin'+n][1]); p.append(TB(tube([V(b['leg'+n][0]),V(b['leg'+n][1])],[.062,.056],9,4,'cloth',.2),(.4,.36,.3),'leg'+n,'hips')); p.append(TB(tube([f0+V((0,0,.02)),f1],[.04,.034],8,4,'skin',.2),SK,'shin'+n,'leg'+n)); k=.18 if n=='L' else .62
        p.append(TB(tube([f0.lerp(f1,k),f1+V((0,0,-.02))],[.047,.042],8,5,'cloth',.1,mod=lambda a,t:1+.05*math.sin(t*40)),(.5,.52,.62),'shin'+n))
    p+=boots(b,s=.66,tintc=(.3,.18,.12),L=.9)
    # and the label. It is the only one he has got
    LB=[tube([(-.06,.05,.85),(-.045,-.13,.79),(0,-.182,.7),(.045,-.13,.79),(.06,.05,.85)],[.0045]*5,4,16,'straw',.05),flat_('paper',[(-.022,.69),(.022,.69),(.047,.665),(.047,.555),(-.047,.555),(-.047,.665)],-.19,.005)]
    p+=[TB(LB[0],(1.2,1,.7),'chest'),TB(LB[1],(1.7,1.5,1.05),'chest','spine')]+[TB(prim('box','velvet',(0,-.194,zz),(w,.003,.006),(0,0,0),.1),(.12,.1,.18),'chest','spine') for zz,w in((.645,.06),(.627,.036),(.61,.056),(.58,.066))]
    finish_char('arthur',p,b,aod=.3)
def flat_(mat,pts,y,th): 
    n=len(pts); vs=[(x,y-th/2,z) for x,z in pts]+[(x,y+th/2,z) for x,z in pts]; o=mk('flat',vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],mat); fixn(o); boxuv(o,.3); return sharp(o,40)
if __name__=='__main__':
    import time
    for n in (sys.argv[1:] or C5):
        t=time.time(); reset(); random.seed(1)
        try: C5[n]()
        except Exception: import traceback; traceback.print_exc(); print('FAILED',n)
        print(n,'%.1fs'%(time.time()-t))
