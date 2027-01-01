import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
def hbones(h=1.8,sw=.2,arm=1.0,leg=1.0,hem=.22,hemz=.2,hat=0,extra=None):
    k=h/1.8; z=lambda v:v*k; b={}
    b['root']=((0,0,0),(0,0,.1),None); b['hips']=((0,0,z(.93)),(0,0,z(1.05)),'root'); b['spine']=((0,0,z(1.05)),(0,0,z(1.22)),'hips'); b['chest']=((0,0,z(1.22)),(0,0,z(1.45)),'spine'); b['neck']=((0,0,z(1.45)),(0,-.01,z(1.54)),'chest'); b['head']=((0,-.01,z(1.54)),(0,-.02,z(1.8)),'neck')
    for s,n in ((1,'L'),(-1,'R')):
        x=sw*k; a=arm*k
        p0=(s*x,0,z(1.43)); p1=(s*(x+.09*a),.015*a,z(1.43)-.29*a); p2=(s*(x+.14*a),-.03*a,z(1.43)-.57*a); p3=(s*(x+.15*a),-.05*a,z(1.43)-.74*a)
        b['clav'+n]=((s*.03,0,z(1.42)),p0,'chest'); b['arm'+n]=(p0,p1,'clav'+n); b['fore'+n]=(p1,p2,'arm'+n); b['hand'+n]=(p2,p3,'fore'+n)
        b['leg'+n]=((s*.09*k,0,z(.92)),(s*.1*k,-.01,z(.5)),'hips'); b['shin'+n]=((s*.1*k,-.01,z(.5)),(s*.1*k,0.01,z(.09)),'leg'+n); b['foot'+n]=((s*.1*k,.01,z(.09)),(s*.1*k,-.17*k,z(.03)),'shin'+n)
    if hem:
        for n,d in (('F',(0,-1)),('B',(0,1)),('L',(1,0)),('R',(-1,0))): b['hem'+n]=((d[0]*.12*k,d[1]*.1*k,z(.9)),(d[0]*hem*k*1.3,d[1]*hem*k*1.2,z(hemz)),'hips')
    if hat: b['hat1']=((0,0,z(1.76)),(0,.03,z(1.76)+hat*.5),'head'); b['hat2']=((0,.03,z(1.76)+hat*.5),(0,.1,z(1.76)+hat),'hat1')
    if extra: b.update(extra)
    return b
def hand(b,n,mat='skin',s=1.0,ts=.18,claw=0,curl=.35,tintc=None,thin=1.0):
    p,q=V(b['hand'+n][0]),V(b['hand'+n][1]); d=(q-p).normalized(); side=1 if n=='L' else -1; fw=V((0,-1,0)); inw=V((-side,0,0)); out=[]
    palm=prim('sph',mat,tuple(p+d*.05*s),(.045*s,.085*s*thin,.12*s),(0,0,0),ts=ts,seg=8); out.append(palm)
    for i in range(4):
        a=p+d*.09*s+fw*(.036-.024*i)*s; L=(.085,.095,.09,.07)[i]*s*(1+claw*.6); e1=a+d*L*.55+inw*.01*s; e2=e1+(d*(1-curl)+inw*curl).normalized()*L*.6
        out.append(tube([a,e1,e2],[.0125*s*thin,.0115*s*thin,(.003 if claw else .007)*s],5,5,mat,ts))
    a=p+d*.04*s+fw*.04*s; out.append(tube([a,a+(d*.7+fw*.7)*.05*s,a+(d*1.0+fw*.5+inw*.4)*.085*s],[.014*s*thin,.013*s*thin,.007*s],5,4,mat,ts))
    for o in out: B(o,'hand'+n); 
    if tintc: [tint(o,tintc) for o in out]
    return out
def sleeve(b,n,mat='velvet',r=(.075,.07,.075,.11),ts=.5,cuff=True,seg=10,tintc=None,fold=.07):
    A=b['arm'+n]; F=b['fore'+n]; r0=random.Random(len(n)+ord(n)); ph=r0.uniform(0,6)
    o=tube([V(A[0])+V((0,0,.03)),A[1],F[1]],list(r),seg,9,mat,ts,mod=lambda a,t:1+fold*math.sin(a*3+t*17+ph)+fold*.6*math.sin(t*31)); B(o,'clav'+n,'arm'+n,'fore'+n)
    if tintc: tint(o,tintc)
    return [o]
def robe(prof,mat='velvet',seg=26,ts=.7,folds=9,amt=.13,start=.35,front=0,tintc=None,flat=.82,seed=0,noise_=.012):
    zt=prof[-1][1]; zb=prof[0][1]
    def m(a,t,r,z):
        k=max(0,(1-t)-start*0)*1.0; w=max(0,1-t/ (1-start)); f=1+amt*w*(math.sin(a*folds+seed)+.5*math.sin(a*folds*1.7+seed*2+t*4)); 
        if front: 
            d=abs(((a+pi)%(2*pi))-pi); f*=1-front*w*max(0,1-d/.35)
        return (r*f*math.sin(a),-r*f*flat*math.cos(a),z+ (.02*w*math.sin(a*5+seed)))
    o=lathe(prof,seg,mat,ts,m); 
    if noise_: rough(o,noise_,4,seed+1)
    if tintc: tint(o,tintc)
    return o
def cutz(o,z):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<z],context='VERTS'); bm.to_mesh(o.data); bm.free(); return o
def elder_head(z,s=1.0,nose=1.0,jaw=1.0,mat='skin',tris=1100,ts=.22,wide=1.0,noisy=.006,lip=True):
    P=lambda x,y,zz:(x*s*wide,y*s,z+zz*s); S=[sph(P(0,.012,.17),.1*s,(.9*wide,1.08,1.05)),sph(P(0,-.03,.075),.068*s,(1*wide,.9*jaw,.95*jaw)),sph(P(0,-.05,.03),.034*s*jaw)]
    S+=[caps(P(0,-.1,.15),P(0,-.165*(.6+.4*nose),.085),.017*s,.03*s*nose),caps(P(-.05,-.092,.168),P(.05,-.092,.168),.017*s,.017*s)]
    for x in (-1,1): S+=[sph(P(x*.05,-.07,.1),.03*s),sph(P(x*.095,.0,.13),.03*s,(.4,.8,1.35)),caps(P(x*.03,-.1,.16),P(x*.066,-.075,.178),.013*s,.01*s)]
    if lip: S+=[caps(P(-.026,-.092,.047),P(.026,-.092,.047),.011*s,.011*s)]
    o=blob(S,.0095*s,tris,mat,ts,2,noise_=noisy,nf=22,seed=3); return o
def eyes(z,s=1.0,mat='eye_amber',r=.0125,x=.036,y=-.094,zz=.142):
    return [B(prim('sph',mat,(sx*x*s,y*s,z+zz*s),(2*r*s,)*3,ts=.1,seg=8),'head') for sx in (-1,1)]
def hat(z,b,brim=.4,h=.62,mat='velvet',tintc=(.2,.22,.3),droop=.09,band='copper',tip=(.1,.16),seed=0,bandtint=(.8,.6,.45),head_r=.118,crush=.1):
    def bm(a,t,r,zz): 
        w=max(0,(r-.12)/brim); return (r*math.sin(a)*(1+.05*math.sin(a*3+seed)*w),-r*math.cos(a)*(1+.04*math.sin(a*2+1+seed)*w),zz+w*(.05*math.sin(a*2+seed)+.035*math.sin(a*5+seed*2)))
    br=lathe([(head_r*.9,z+.01),(head_r+.03,z+.018),(brim*.62,z+.0),(brim*.9,z-droop*.55),(brim,z-droop),(brim*.98,z-droop-.012),(brim*.62,z-.022),(head_r,z-.012)],30,mat,.6,bm); B(br,'head'); 
    pts=[(0,.005,z),(0,.0,z+h*.22),(.01,.012,z+h*.45),(tip[0]*.35,tip[1]*.4,z+h*.68),(tip[0]*.8,tip[1]*.9,z+h*.82),(tip[0]*1.5,tip[1]*1.35,z+h*.86)]
    cr=tube(pts,[head_r+.012,head_r*.93,head_r*.72,head_r*.5,head_r*.27,.006],16,15,mat,.6,mod=lambda a,t:1+crush*math.sin(t*26+a)*.6+crush*.5*math.sin(a*3+t*9)); B(cr,'head','hat1','hat2',p=5)
    bd=lathe([(head_r+.02,z+.012),(head_r+.024,z+.03),(head_r+.018,z+.062),(head_r+.006,z+.066)],20,'cloth',.4); B(bd,'head'); tint(bd,bandtint); tint(br,tintc); tint(cr,tintc)
    bk=prim('box','brass',(0,-head_r-.028,z+.04),(.06,.012,.05),(-.1,0,0),.2,.006); B(bk,'head'); bk2=prim('box','velvet',(0,-head_r-.035,z+.04),(.032,.008,.024),(-.1,0,0),.2); tint(bk2,(.05,.05,.06)); B(bk2,'head'); return [br,cr,bd,bk,bk2]
def beard(z,L=.36,w=.07,s=1.0,tintc=(1,1,1),stache=True,back=True):
    out=[]; o=tube([(0,-.055*s,z+.075*s),(0,-.105*s,z+.01),(0,-.135*s,z-L*.35),(0,-.12*s,z-L*.75),(.01,-.1*s,z-L)],[.055*s,w*s*1.05,w*s,w*s*.55,.004],14,12,'hair',.22,.6,mod=lambda a,t:1+.13*math.sin(a*7+t*5)*(t*.8+.2)); B(o,'head','chest',p=3); out.append(o)
    if stache:
        for x in (-1,1): out.append(B(tube([(x*.006*s,-.118*s,z+.068*s),(x*.045*s,-.118*s,z+.055*s),(x*.078*s,-.105*s,z+.005*s),(x*.085*s,-.1*s,z-.07*s)],[.013*s,.02*s,.014*s,.002],7,8,'hair',.15),'head'))
    if back:
        for x in (-1,0,1): out.append(B(tube([(x*.07*s,.05*s,z+.19*s),(x*.095*s,.075*s,z+.08*s),(x*.1*s,.09*s,z-.06*s),(x*.09*s,.1*s,z-.17*s)],[.03*s,.042*s,.034*s,.004],8,8,'hair',.2,.55),'head','chest',p=3))
    for o in out: tint(o,tintc)
    return out
def boots(b,mat='velvet',s=1.0,tintc=(.2,.15,.13),L=1.0):
    out=[]
    for n in 'LR':
        a=V(b['shin'+n][0]); f=V(b['foot'+n][0]); t=V(b['foot'+n][1]); o=blob([caps(a+V((0,0,.02)),f,.058*s,.05*s),caps(f+V((0,.02,-.03)),t+V((0,.02*L,.035)),.052*s,.045*s)],.017*s,260,mat,.3); tint(o,tintc); out.append(B(o,'shin'+n,'foot'+n))
        so=prim('box','beam',(f.x,(f.y+t.y)/2-.0,.014),(.1*s,abs(t.y-f.y)*1.45,.028),(0,0,0),.3,.008); tint(so,(.4,.35,.35)); out.append(B(so,'foot'+n))
    return out
def legs(b,mat='cloth',r=.06,tintc=(.3,.28,.32)):
    return [tint(B(tube([b['leg'+n][0],b['leg'+n][1],V(b['shin'+n][1])+V((0,0,.08))],[r*1.3,r,r*.85],8,7,mat,.4,mod=lambda a,t:1+.05*math.sin(t*20)),'leg'+n,'shin'+n),tintc) for n in 'LR']

def latch():
    b=hbones(1.8,.19,1.02,hat=.62,extra={'scarf':((.06,-.1,1.46),(.1,-.18,1.1),'chest')}); C=(.17,.21,.25); p=[]
    p.append(B(cutz(robe([(.30,.6),(.225,.88),(.185,1.06),(.205,1.22),(.225,1.36),(.17,1.46),(.085,1.52)],folds=8,amt=.06,tintc=C,seed=2),.9),'hips','spine','chest',p=3.4))
    # shoulder cape of the oilskin
    p.append(B(robe([(.31,1.13),(.30,1.2),(.262,1.34),(.19,1.45),(.09,1.53)],folds=7,amt=.1,start=.1,tintc=(.22,.27,.32),seed=9,flat=.86),'chest','clavL','clavR','armL','armR',p=3))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.085,.074,.072,.1),tintc=C); p+=hand(b,n,'skin',1.12)
    # belt, buckle, bag, strap
    bl=lathe([(.193,1.02),(.2,1.04),(.2,1.075),(.193,1.095)],22,'velvet',.4,lambda a,t,r,z:(r*1.0*math.sin(a),-r*.85*math.cos(a),z)); p.append(B(tint(bl,(.3,.17,.1)),'spine','hips')); p.append(B(prim('box','brass',(0,-.178,1.057),(.075,.02,.07),(0,0,0),.2,.008),'spine'))
    bag=prim('box','quilt',(.235,.07,.86),(.09,.2,.2),(0,.1,0),1.1,.03); p.append(B(bag,'hips')); fl=prim('box','velvet',(.248,.07,.93),(.085,.215,.1),(0,.1,0),.4,.02); p.append(B(tint(fl,(.34,.2,.12)),'hips'))
    p.append(B(tint(tube([(.24,.07,.98),(.1,-.17,1.2),(-.12,-.13,1.44),(-.16,.05,1.46),(0,.2,1.25),(.22,.12,.98)],[.018]*6,5,18,'velvet',.3,.4),(.32,.18,.1)),'spine','chest','hips'))
    # scarf
    sc=tube([(.0,-.115,1.5),(.105,-.03,1.515),(.07,.09,1.525),(-.07,.09,1.525),(-.105,-.03,1.515),(0,-.125,1.49),(.06,-.14,1.45)],[.045,.055,.052,.052,.055,.05,.04],9,24,'cloth',.3,1.0,mod=lambda a,t:1+.12*math.sin(t*40+a*2)); p.append(B(tint(sc,(.62,.12,.1)),'neck','chest'))
    st=tube([(.06,-.14,1.47),(.09,-.185,1.38),(.1,-.2,1.24),(.115,-.215,1.06)],[.035,.05,.052,.058],8,9,'cloth',.3,.28); p.append(B(tint(st,(.62,.12,.1)),'chest','scarf'))
    h=elder_head(1.545,1.08,1.35); p.append(B(h,'head')); p+=eyes(1.545,1.08); p+=beard(1.545,.24,.055,1.08,(.86,.86,.95))
    p+=hat(1.765,b,.37,.66,tintc=(.15,.17,.22),bandtint=(.62,.14,.1),seed=1); p+=boots(b); p+=legs(b); finish_char('latch',p,b)

def split_(o,f):
    a=dup(o); b=o
    for q,keep in ((a,True),(b,False)):
        bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[x for x in bm.faces if f(x.calc_center_median())!=keep],context='FACES'); bm.to_mesh(q.data); bm.free()
    return a,b
def tuppence():
    b=hbones(1.04,.185,.95,hem=.2,hemz=.3,extra={'braid1':((0,.12,.86),(0,.17,.74),'head'),'braid2':((0,.17,.74),(0,.18,.58),'braid1'),'capeB':((0,.1,.8),(0,.2,.36),'chest'),'scarf':((.078,-.125,.78),(.086,-.146,.45),'chest')}); p=[]
    p.append(B(cutz(robe([(.165,.5),(.13,.64),(.125,.74),(.11,.81),(.055,.86)],'cloth',22,.35,7,.05,tintc=(.92,.88,.86),seed=1,noise_=.004),.57),'hips','spine','chest',p=3.4))
    # collar of the quilt
    ql=lathe([(.155,.735),(.145,.77),(.108,.845),(.075,.875)],20,'quilt',.62,lambda a,t,r,z:(r*math.sin(a),-r*math.cos(a),z),arc=(pi*.3,pi*1.7)); mod(ql,'SOLIDIFY',thickness=.014,offset=0); p.append(B(ql,'chest','clavL','clavR',p=3))
    p.append(B(prim('sph','brass',(0,-.09,.845),(.03,.02,.03),ts=.1,seg=8),'chest'))
    for n in 'LR': p+=sleeve(b,n,'cloth',(.044,.042,.044,.054),.3,tintc=(.92,.88,.86)); p+=hand(b,n,'skin',.62,.3,tintc=(1.15,1.05,1.02))
    z=.862; s=1.12; H=[sph((0,.005,z+.12),.112,(1,1,1.02)),sph((0,-.03,z+.062),.082,(1.12,.92,.8)),sph((0,-.108,z+.083),.0165)]; H+=[sph((x*.05,-.066,z+.06),.036) for x in (-1,1)]+[sph((x*.112,.01,z+.09),.026,(.4,.8,1.2)) for x in (-1,1)]
    hd=blob(H,.0105,900,'skin',.5,3); p.append(B(tint(hd,(1.18,1.06,1.03)),'head'))
    for x in (-1,1):
        p.append(B(prim('sph','eye_white',(x*.043,-.0925,z+.108),(.042,.026,.05),ts=.1,seg=10),'head')); p.append(B(prim('sph','eye_dark',(x*.041,-.1045,z+.106),(.024,.014,.032),ts=.1,seg=8),'head')); p.append(B(prim('sph','eye_white',(x*.041-.005,-.1115,z+.114),(.007,.005,.008),ts=.1,seg=6),'head'))
        p.append(B(tint(caps((x*.022,-.104,z+.143),(x*.062,-.094,z+.15),.0045,.004,3,5),(.5,.24,.1)),'head')); p[-1].data.materials.clear(); p[-1].data.materials.append(material('hair')); boxuv(p[-1],.1)
    mo=caps((-.014,-.112,z+.045),(.014,-.112,z+.045),.0042,.0042,3,5); mo.data.materials.clear(); mo.data.materials.append(material('velvet')); boxuv(mo,.1); p.append(B(tint(mo,(.5,.12,.12)),'head'))
    hc=(1.0,.5,.22); r=random.Random(4)
    for i in range(9): 
        a=-pi*.95+i*pi*1.9/8+pi/2+pi; x,y=math.cos(a),math.sin(a); L=.07+.05*r.random(); 
        if y<-.75: L=.035
        p.append(B(tint(tube([(x*.1,y*.1+.005,z+.17),(x*.122,y*.118+.005,z+.12),(x*.128,y*.125+.008,z+.12-L)],[.035,.03,.005],6,5,'hair',.16,.7),hc),'head'))
    p.append(B(tint(tube([(0,.1,z+.05),(0,.15,z-.03),(0,.17,z-.12),(0,.175,z-.21),(0,.17,z-.27)],[.034,.036,.032,.026,.006],8,16,'hair',.12,1,mod=lambda a,t:1+.24*math.sin(t*34+a)),hc),'head','braid1','braid2')); p.append(B(tint(prim('sph','cloth',(0,.175,z-.215),(.055,.05,.022),ts=.1,seg=8),(.9,.15,.12)),'braid2'))
    # under whatever she has on today: hair
    p.append(B(tint(lathe([(.121,z+.13),(.1195,z+.17),(.102,z+.212),(.06,z+.24),(.0,z+.248)],22,'hair',.14,lambda a,t,r,q:(r*(1+.035*math.sin(a*9+t*2)*(1-t)),q)),hc),'head'))
    zz=z+.155; X={}
    # saucepan
    pan=lathe([(.128,zz),(.134,zz+.004),(.13,zz+.012),(.126,zz+.06),(.121,zz+.105),(.112,zz+.12),(.0,zz+.128)],24,'copper',.3); inn=lathe([(.122,zz+.002),(.12,zz+.06),(.0,zz+.1)],20,'copper',.3); X['x_pan']=[B(pan,'head'),B(tint(inn,(.4,.35,.35)),'head'),
        B(tube([(-.02,.12,zz+.05),(-.03,.19,zz+.056),(-.035,.3,zz+.075)],[.013,.0115,.016],7,6,'iron',.2),'head'),B(prim('sph','copper',(-.035,.3,zz+.075),(.036,.036,.036),ts=.1,seg=8),'head'),B(prim('cyl','brass',(-.02,.125,zz+.05),(.04,.012,.04),(pi/2,0,0),.1,seg=8),'head')]
    # colander: two ears, three feet, a great many holes
    cp=[(.142,zz-.004),(.15,zz),(.15,zz+.008),(.138,zz+.014),(.134,zz+.05),(.116,zz+.092),(.076,zz+.12),(.0,zz+.13)]; c=[B(tint(lathe(cp,26,'iron',.3),(1.5,1.55,1.7)),'head')]
    for rr,zq,n,ph in ((.1365,zz+.034,18,0),(.128,zz+.066,15,.2),(.105,zz+.1,11,.1)): c+=[B(prim('sph','eye_dark',(rr*math.sin(ph+k*2*pi/n),-rr*math.cos(ph+k*2*pi/n),zq),(.013,.013,.013),ts=.1,seg=5),'head') for k in range(n)]
    for sx in (-1,1): c.append(B(tint(tube([(sx*.148,-.035,zz+.006),(sx*.195,-.03,zz+.012),(sx*.2,0,zz+.014),(sx*.195,.03,zz+.012),(sx*.148,.035,zz+.006)],[.007]*5,6,12,'iron',.2),(1.5,1.55,1.7)),'head'))
    for k in range(3): a=k*2*pi/3; c.append(B(tint(prim('sph','iron',(.055*math.sin(a),.055*math.cos(a),zz+.128),(.026,.026,.034),ts=.1,seg=6),(1.5,1.55,1.7)),'head'))
    X['x_colander']=c
    # bucket, with the handle under her chin
    X['x_bucket']=[B(lathe([(.136,zz-.012),(.146,zz-.012),(.15,zz-.008),(.134,zz+.15),(.128,zz+.152),(.0,zz+.146)],20,'planks',.34),'head')]+[B(lathe([(r+.001,q),(r+.006,q+.002),(r+.005,q+.016),(r,q+.018)],20,'iron',.3),'head') for r,q in ((.148,zz+.004),(.137,zz+.112))]+[B(tube([(-.146,.0,zz+.012),(-.15,-.03,zz-.06),(-.1,-.09,z-.012),(0,-.108,z-.03),(.1,-.09,z-.012),(.15,-.03,zz-.06),(.146,0,zz+.012)],[.006]*7,5,20,'straw',.1),'head')]
    # teapot, the wrong way up
    tp=[B(tint(lathe([(.088,zz-.004),(.1,zz-.002),(.128,zz+.022),(.147,zz+.066),(.14,zz+.11),(.105,zz+.146),(.07,zz+.152),(.066,zz+.166),(.0,zz+.166)],26,'porcelain',.4),(1.05,1.05,1.1)),'head'),B(tint(lathe([(.1475,zz+.052),(.1505,zz+.056),(.1505,zz+.076),(.1475,zz+.08)],26,'porcelain',.4),(.3,.42,1.0)),'head')]
    tp.append(B(tint(tube([(.12,-.03,zz+.06),(.185,-.045,zz+.07),(.215,-.052,zz+.025),(.25,-.06,zz-.01)],[.034,.024,.017,.018],9,12,'porcelain',.2),(1.05,1.05,1.1)),'head')); tp.append(B(tint(tube([(-.125,.03,zz+.112),(-.195,.045,zz+.116),(-.22,.052,zz+.066),(-.19,.045,zz+.022),(-.125,.03,zz+.026)],[.013]*5,7,16,'porcelain',.2),(.3,.42,1.0)),'head')); X['x_teapot']=tp
    # a flowerpot that is still being used
    fl=[B(tint(lathe([(.112,zz-.006),(.12,zz),(.14,zz+.1),(.156,zz+.102),(.158,zz+.13),(.146,zz+.132),(.142,zz+.12),(.0,zz+.118)],22,'brick',.5),(1.25,.72,.5)),'head'),B(prim('sph','leaf',(0,0,zz+.118),(.27,.27,.03),ts=.2,seg=14),'head')]
    fl.append(B(tube([(.02,.02,zz+.12),(.03,.03,zz+.24),(-.01,.02,zz+.335),(-.075,-.01,zz+.325)],[.008,.0065,.005,.004],6,16,'stem',.1),'head','hat1' if 'hat1' in b else 'head')); fl.append(B(tint(lathe([(.0,zz+.335),(.018,zz+.33),(.034,zz+.3),(.05,zz+.262),(.06,zz+.246),(.05,zz+.25),(.0,zz+.31)],14,'capblue',.1,lambda a,t,r,q:(r*math.sin(a)*(1+.1*math.sin(a*6)*t)-.078,-r*math.cos(a)*(1+.1*math.sin(a*6)*t)-.012,q)),(.7,1.6,1.0)),'head'))
    for a,l in ((.6,.12),(2.6,.1),(4.4,.13)): fl.append(B(tube([(0,0,zz+.12),(l*.6*math.sin(a),l*.6*math.cos(a),zz+.17),(l*1.3*math.sin(a),l*1.3*math.cos(a),zz+.15)],[.004,.016,.002],5,8,'stem',.1,.35),'head'))
    X['x_flowerpot']=fl
    # a paper crown
    n=30; vs=[];fs=[];uv=[]
    for k in range(n+1):
        a=k*2*pi/n; h=.128 if k%6==3 else (.062 if k%6==0 else .062+.066*(1-abs(k%6-3)/3)); 
        for q,r in ((0,.1285),(h,.137)): vs.append((r*math.sin(a),-r*math.cos(a)+.004,zz-.004+q)); uv.append((k/n*2.4,q*3))
    for k in range(n): fs.append((2*k,2*k+2,2*k+3,2*k+1))
    cr=mk('crown',vs,fs,'paper',uv); mod(cr,'SOLIDIFY',thickness=.004,offset=0); X['x_crown']=[B(tint(cr,(1.35,.92,.2)),'head')]+[B(tint(prim('sph','velvet',(.139*math.sin(k*2*pi/5+pi/5),-.139*math.cos(k*2*pi/5+pi/5)+.004,zz+.034),(.026,.026,.026),ts=.1,seg=8),c),'head') for k,c in enumerate(((1.,.1,.12),(.2,.4,1.3),(.15,.9,.3),(1.,.1,.12),(.8,.2,1.1)))]
    # a lampshade, silk, with bobbles: the quiet one's
    sh=[B(tint(lathe([(.2,zz-.012),(.203,zz-.01),(.186,zz+.03),(.15,zz+.085),(.108,zz+.15),(.104,zz+.152),(.146,zz+.084),(.182,zz+.029),(.198,zz-.012)],28,'cloth',.3,lambda a,t,r,q:(r*(1+.022*math.cos(a*14)),q)),(.42,.62,1.5)),'head')]
    for r,q,w in ((.2005,zz-.012,.0075),(.1065,zz+.151,.006)): sh.append(B(tint(tube([(r*math.sin(k*2*pi/16),r*math.cos(k*2*pi/16),q) for k in range(17)],[w]*17,6,32,'velvet',.1),(1.25,.72,.22)),'head'))
    for k in range(3): a=k*2*pi/3; sh.append(B(tube([(.106*math.sin(a),.106*math.cos(a),zz+.15),(0,0,zz+.142)],[.004,.004],5,4,'brass',.1),'head'))
    sh.append(B(lathe([(.0,zz+.134),(.02,zz+.136),(.02,zz+.156),(.0,zz+.17)],10,'brass',.1),'head'))
    for k in range(22): a=k*2*pi/22; sh.append(B(tint(prim('sph','velvet',(.2*math.sin(a),.2*math.cos(a),zz-.033),(.02,.02,.026),ts=.1,seg=6),(1.25,.72,.22)),'head'))
    X['x_shade']=sh
    # a snuffer's cone. He was not using it
    X['x_cone']=[B(lathe([(.132,zz-.012),(.15,zz-.014),(.154,zz-.006),(.142,zz+.004),(.112,zz+.1),(.066,zz+.24),(.026,zz+.345),(.0,zz+.352)],22,'brass',.3),'head'),B(lathe([(.1445,zz+.01),(.15,zz+.013),(.1465,zz+.03),(.14,zz+.03)],22,'copper',.3),'head'),B(tube([(-.0,.0,zz+.35),(-.03,0,zz+.385),(0,0,zz+.42),(.03,0,zz+.385),(0,0,zz+.35)],[.006]*5,6,14,'brass',.1),'head')]
    # a nightcap, for people who are up
    nc=[B(tint(tube([(0,.004,zz-.012),(0,.006,zz+.05),(.004,.012,zz+.125),(.03,.035,zz+.19),(.085,.07,zz+.2),(.15,.095,zz+.13),(.178,.1,zz+.02),(.18,.1,zz-.05)],[.141,.138,.118,.086,.066,.05,.036,.022],16,22,'cloth',.24,mod=lambda a,t:1+.05*math.sin(t*46+a)*(1-t*.4)),(.62,.78,1.7)),'head')]
    nc.append(B(tint(lathe([(.138,zz-.02),(.152,zz-.022),(.157,zz-.002),(.152,zz+.018),(.138,zz+.022)],22,'hair',.07,lambda a,t,r,q:(r*(1+.03*math.sin(a*13)),q)),(1.7,1.65,1.6)),'head')); nc.append(B(tint(rough(prim('ico','hair',(.181,.1,zz-.085),(.078,.078,.078),ts=.08,sub=2),.009,30,2),(1.7,1.65,1.6)),'head')); X['x_nightcap']=nc
    # a lighthouse. It is a small one
    lh=[B(tint(lathe([(.138,zz-.014),(.146,zz-.012),(.144,zz+.012),(.126,zz+.014),(.112,zz+.07)],20,'rock',.2),(1.0,1.0,1.15)),'head')]
    for k in range(5): z0=zz+.055+k*.052; r0=.108-k*.0095; lh.append(B(tint(lathe([(r0,z0),(r0-.0095,z0+.052)],20,'plaster',.4),(1.5,.24,.18) if k%2==0 else (1.5,1.45,1.4)),'head'))
    lh+=[B(lathe([(.055,zz+.314),(.092,zz+.312),(.094,zz+.322),(.05,zz+.324)],18,'iron',.2),'head'),B(prim('cyl','glow_amber',(0,0,zz+.352),(.078,.078,.056),(0,0,0),.1,seg=10),'head'),B(tint(lathe([(.062,zz+.378),(.058,zz+.386),(.024,zz+.42),(.008,zz+.432),(.0,zz+.45)],14,'copper',.2),(1.2,.4,.3)),'head')]
    for k in range(8): a=k*pi/4; lh.append(B(tube([(.041*math.sin(a),.041*math.cos(a),zz+.322),(.041*math.sin(a),.041*math.cos(a),zz+.382)],[.004,.004],4,2,'iron',.1),'head')); lh.append(B(tube([(.088*math.sin(a),.088*math.cos(a),zz+.32),(.088*math.sin(a),.088*math.cos(a),zz+.352)],[.003,.003],4,2,'iron',.1),'head'))
    lh.append(B(tube([(.088*math.sin(k*pi/8),.088*math.cos(k*pi/8),zz+.352) for k in range(17)],[.0034]*17,4,32,'iron',.1),'head')); lh+=[B(prim('box','eye_dark',(0,-.108+.0095*2,zz+.17),(.02,.012,.03),(0,0,0),.1),'head'),B(tint(prim('box','planks',(.0,-.117,zz+.05),(.04,.02,.062),(0,0,0),.1),(.3,.5,1.1)),'head')]; X['x_beacon']=lh
    # the moon, on a band. She says she is minding it
    n=26; vs=[];fs=[]
    for y,sg in ((-.017,0),(.017,1)):
        for k in range(n+1): a=-pi*.72+k*pi*1.44/n; vs.append((.135*math.sin(a)*1.0-.012,y*(1-.0*k),.135*-math.cos(a)))
        for k in range(n+1): a=-pi*.72+k*pi*1.44/n; vs.append((.118*math.sin(a)*.93-.012,y,-.118*math.cos(a)*.86+.036*(1)))
    m1=n+1
    for k in range(n):
        fs+=[(k,k+1,m1+k+1,m1+k),(2*m1+k+1,2*m1+k,3*m1+k,3*m1+k+1),(k+1,k,2*m1+k,2*m1+k+1),(m1+k,m1+k+1,3*m1+k+1,3*m1+k)]
    mo=mk('moon',vs,fs,'glow_moon',smooth=False); fixn(mo); boxuv(mo,.2); mo=xf(mo,(0,.0,0),(0,-pi/2-.35,0)); X['x_moon']=[B(xf(mo,(0,.006,zz+.262)),'head'),B(tint(lathe([(.128,zz+.01),(.1335,zz+.012),(.1335,zz+.034),(.128,zz+.036)],22,'velvet',.2),(.35,.3,1.2)),'head'),B(tube([(0,.006,zz+.1),(0,.006,zz+.15)],[.007,.006],6,3,'brass',.1),'head'),B(tint(lathe([(.126,zz+.02),(.11,zz+.075),(.06,zz+.112),(.0,zz+.12)],20,'velvet',.3),(.22,.2,.75)),'head')]+[B(prim('ico','glow_moon',(sx,-.133+abs(sx)*.42,zz+zq),(q,q*.4,q),(0,pi/4,0),.1,sub=0),'head') for sx,zq,q in ((.062,.066,.02),(-.05,.08,.016),(.004,.058,.013))]
    # a kitten. It was there when she woke up
    kc=(1.5,1.42,1.3); kd=(.62,.6,.66); kb=blob([sph((.0,.03,zz+.128),.088,(1.22,1.05,.62)),sph((.058,-.052,zz+.122),.05,(1.1,1,.92)),caps((-.05,-.03,zz+.11),(.02,-.09,zz+.102),.024,.02),caps((.062,-.05,zz+.15),(.044,-.05,zz+.178),.02,.006),caps((.088,-.046,zz+.148),(.1,-.04,zz+.176),.02,.006)],.0085,900,'hair',.16,2,noise_=.002)
    sp=lambda q:math.sin(q.x*70+q.y*22)>.42 and q.z>zz+.12; ka,kk=split_(kb,sp); X['x_kitten']=[B(tint(ka,kd),'head'),B(tint(kk,kc),'head'),B(tint(tube([(-.085,.05,zz+.115),(-.118,-.0,zz+.1),(-.09,-.075,zz+.092),(-.02,-.108,zz+.09),(.04,-.112,zz+.092)],[.02,.02,.019,.017,.01],8,16,'hair',.12),kd),'head'),B(tint(prim('sph','skin',(.066,-.103,zz+.117),(.013,.009,.009),ts=.1,seg=6),(1.4,.6,.6)),'head')]+[B(tint(tube([(.066+sx*.013,-.1,zz+.133),(.066+sx*.022,-.101,zz+.129),(.066+sx*.031,-.094,zz+.133)],[.0018]*3,4,6,'hair',.1),(.12,.08,.1)),'head') for sx in (-1,1)]
    # the top of a diving helmet
    dv=[B(lathe([(.14,zz-.012),(.158,zz-.012),(.16,zz-.002),(.15,zz+.008),(.148,zz+.05),(.138,zz+.1),(.105,zz+.15),(.055,zz+.174),(.0,zz+.18)],26,'copper',.3),'head'),B(tint(lathe([(.136,zz-.01),(.134,zz+.05),(.0,zz+.15)],18,'copper',.3,face='in'),(.35,.3,.3)),'head')]+[B(prim('sph','brass',(.157*math.sin(k*pi/6),-.157*math.cos(k*pi/6),zz-.005),(.016,.016,.016),ts=.1,seg=6),'head') for k in range(12)]
    for a in (0,pi*.5,-pi*.5): c,si=math.cos(a),math.sin(a); q=lathe([(.03,0),(.05,.004),(.052,.02),(.042,.026),(.036,.018)],16,'brass',.1); dv.append(B(xf(xf(q,(0,0,.128),(pi*.36,0,0)) if False else xf(q,(0,0,0),(pi/2-.35,0,0)),(.136*si,-.136*c,zz+.078),(0,0,a)),'head')); g_=prim('sph','glow_ice',(0,0,0),(.074,.03,.074),(0,0,0),.1,seg=12); dv.append(B(xf(xf(g_,(0,0,0),(-.35,0,0)),(.137*si,-.137*c,zz+.08),(0,0,a)),'head'))
    dv+=[B(tube([(0,.0,zz+.175),(0,.0,zz+.215)],[.016,.013],8,3,'brass',.1),'head'),B(prim('cyl','brass',(0,0,zz+.218),(.05,.05,.01),(0,0,0),.1,seg=8),'head'),B(tint(tube([(.03,.12,zz+.12),(.06,.185,zz+.12),(.08,.22,zz+.02),(.07,.21,zz-.1),(.06,.2,zz-.2)],[.017,.0155,.0155,.0155,.014],7,20,'velvet',.1,mod=lambda a,t:1+.1*math.sin(t*120)),(.5,.16,.12)),'head')]; X['x_diver']=dv
    # a railway cap
    rc=[B(tint(lathe([(.128,zz-.006),(.134,zz-.004),(.133,zz+.045),(.14,zz+.075),(.152,zz+.098),(.146,zz+.108),(.0,zz+.116)],26,'velvet',.3,lambda a,t,r,q:(r,q+.022*math.cos(a)*min(1,max(0,(q-zz-.03)/.05)))),(.26,.36,.95)),'head'),B(tint(lathe([(.1345,zz+.004),(.1385,zz+.006),(.1385,zz+.036),(.1345,zz+.038)],26,'cloth',.2),(1.3,.18,.14)),'head'),B(tube([(.137*math.sin(a),-.137*math.cos(a),zz+.043-.004*math.cos(a*2)) for a in [-1.5+i*.25 for i in range(13)]],[.006]*13,5,26,'brass',.1),'head')]
    vz=[];vf=[];uvz=[]
    for i in range(15):
        a=-1.0+i*2.0/14
        for j,(r,dz) in enumerate(((.131,.006),(.165,-.004),(.197,-.026))): k=1-.32*(abs(a)/1.0)**2; rr=.131+(r-.131)*k; vz.append((rr*math.sin(a),-rr*math.cos(a),zz+dz)); uvz.append((i*.05,j*.05))
    for i in range(14):
        for j in range(2): q=i*3+j; vf.append((q,q+3,q+4,q+1))
    vv=mk('peak',vz,vf,'velvet',uvz); mod(vv,'SOLIDIFY',thickness=.008,offset=0); rc+=[B(tint(vv,(.1,.1,.14)),'head'),B(prim('sph','brass',(0,-.147,zz+.066),(.05,.014,.04),(-.25,0,0),.1,seg=12),'head'),B(tint(prim('box','glow_amber',(0,-.154,zz+.067),(.012,.008,.02),(-.25,0,0),.1),(1,1,1)),'head')]+[B(prim('sph','brass',(sx*.134,-.04,zz+.028),(.02,.02,.02),ts=.1,seg=8),'head') for sx in (-1,1)]; X['x_guard']=rc
    # somebody knitted this
    wb=[B(tint(lathe([(.126,zz+.018),(.1385,zz+.022),(.141,zz+.07),(.128,zz+.118),(.09,zz+.158),(.04,zz+.178),(.0,zz+.182)],36,'cloth',.13,lambda a,t,r,q:(r*(1+.026*math.sin(a*18)),q)),(1.35,.2,.17)),'head'),B(tint(lathe([(.128,zz-.03),(.15,zz-.032),(.156,zz-.004),(.152,zz+.03),(.136,zz+.034)],36,'cloth',.1,lambda a,t,r,q:(r*(1+.034*math.sin(a*18)),q)),(1.6,1.5,1.35)),'head'),B(tint(lathe([(.1425,zz+.058),(.1455,zz+.064),(.1425,zz+.086),(.1385,zz+.09)],36,'cloth',.1,lambda a,t,r,q:(r*(1+.026*math.sin(a*18)),q)),(1.6,1.5,1.35)),'head'),B(tint(rough(prim('ico','hair',(0,.004,zz+.215),(.11,.11,.1),ts=.1,sub=3),.012,34,5),(1.7,1.6,1.45)),'head')]
    for sx in (-1,1): wb+=[B(tint(tube([(sx*.139,.005,zz-.02),(sx*.137,-.0,z+.07),(sx*.118,-.02,z+.02)],[.042,.036,.014],8,8,'cloth',.1,.42),(1.35,.2,.17)),'head'),B(tint(tube([(sx*.119,-.02,z+.026),(sx*.122,-.05,z-.07),(sx*.105,-.085,z-.15)],[.007,.0065,.006],5,10,'cloth',.05),(1.6,1.5,1.35)),'head'),B(tint(rough(prim('ico','hair',(sx*.104,-.087,z-.165),(.036,.036,.036),ts=.08,sub=2),.004,40,sx+2),(1.7,1.6,1.45)),'head')]
    X['x_bobble']=wb
    # a top hat with an opinion
    th=[B(tint(lathe([(.122,zz-.006),(.15,zz+.0),(.2,zz+.006),(.214,zz+.018),(.21,zz+.022),(.15,zz+.012),(.127,zz+.014)],30,'velvet',.3,lambda a,t,r,q:(r,q+.03*abs(math.sin(a))*max(0,(r-.13)/.08))),(.17,.15,.26)),'head'),B(tint(lathe([(.127,zz+.01),(.122,zz+.05),(.116,zz+.13),(.119,zz+.21),(.131,zz+.258),(.124,zz+.266),(.0,zz+.262)],28,'velvet',.3,lambda a,t,r,q:(r*math.sin(a)+.05*max(0,(q-zz)/.26)**2,-r*math.cos(a),q+.012*math.sin(a*2)*t)),(.17,.15,.26)),'head'),B(tint(lathe([(.1265,zz+.016),(.131,zz+.018),(.127,zz+.062),(.1225,zz+.064)],28,'cloth',.2,lambda a,t,r,q:(r*math.sin(a)+.05*max(0,(q-zz)/.26)**2,-r*math.cos(a),q)),(1.3,.16,.22)),'head')]
    th+=[B(tint(tube([(.118,-.05,zz+.04),(.142,-.06,zz+.13),(.165,-.045,zz+.21),(.215,-.01,zz+.245)],[.006,.03,.034,.004],6,14,'hair',.1,.25),(1.6,1.5,1.7)),'head'),B(prim('sph','brass',(.121,-.056,zz+.042),(.03,.03,.03),ts=.1,seg=8),'head'),B(tint(prim('box','paper',(-.08,-.1,zz+.075),(.062,.004,.044),(.0,.12,-.66),.1),(1.3,1.25,1.1)),'head')]; X['x_topper']=th
    # one boot too big, one sock
    for n,sx in (('L',1),('R',-1)): p.append(B(tint(tube([b['leg'+n][0],b['leg'+n][1],V(b['shin'+n][1])],[.042,.034,.028],7,6,'skin',.2),(1.15,1.05,1.02)),'leg'+n,'shin'+n))
    f=V(b['footR'][0]); bt=blob([caps((f.x,f.y,.17),(f.x,f.y+.01,.05),.05,.046),caps((f.x,f.y+.02,.035),(f.x,f.y-.12,.04),.044,.052)],.014,260,'velvet',.25); p.append(B(tint(bt,(.36,.2,.12)),'shinR','footR'))
    f=V(b['footL'][0]); sk=blob([caps((f.x,f.y,.16),(f.x,f.y+.005,.04),.034,.034),caps((f.x,f.y+.01,.03),(f.x,f.y-.085,.026),.03,.026)],.011,220,'cloth',.12); p.append(B(tint(sk,(.95,.35,.3)),'shinL','footL'))
    # what one wears in the snow, if one has got it from three different people: his boots, his scarf, and mittens on a string
    wbt=[]
    for n in 'LR':
        f=V(b['foot'+n][0]); o=blob([caps((f.x,f.y+.006,.235),(f.x,f.y+.01,.07),.061,.058),caps((f.x,f.y+.03,.052),(f.x,f.y-.135,.05),.052,.06),sph((f.x,f.y+.035,.045),.05)],.0115,520,'velvet',.24,2,noise_=.003,nf=20); wbt.append(B(tint(o,(.44,.26,.16)),'shin'+n,'foot'+n))
        wbt+=[B(tint(tube([(f.x+.066*math.sin(k*pi/7),f.y+.006+.066*math.cos(k*pi/7),.238+.006*math.sin(k*2.1)) for k in range(15)],[.017]*15,7,28,'hair',.08,mod=lambda a,t:1+.16*math.sin(t*90+a*3)),(1.35,1.2,1.0)),'shin'+n),B(tint(prim('box','beam',(f.x,f.y-.045,.012),(.118,.262,.026),(0,0,0),.2,.008),(.3,.25,.25)),'foot'+n)]
        for k in range(4): zq=.085+k*.034; wbt.append(B(tint(tube([(f.x-.03,f.y-.058+.006*k,zq),(f.x,f.y-.067+.006*k,zq+.007),(f.x+.03,f.y-.058+.006*k,zq)],[.0042]*3,4,6,'straw',.1),(1.1,.8,.5)),'shin'+n))
        wbt.append(B(tint(tube([(f.x-.045,f.y-.045,.205),(f.x-.02,f.y-.075,.225),(f.x,f.y-.062,.2),(f.x+.02,f.y-.075,.225),(f.x+.045,f.y-.045,.205)],[.004]*5,4,16,'straw',.1),(1.1,.8,.5)),'shin'+n))
    X['x_wboots']=wbt
    RD=(1.15,.2,.16); sc_=tube([(.066*q*math.sin(k*.52),.004-.062*q*math.cos(k*.52),.79+.0034*k+.006*math.sin(k*1.7)) for k in range(31) for q in(1.18+.16*math.sin(k*.9)*.4-.006*k,)],[.024]+[.031]*29+[.024],9,96,'knit',.09,.8,mod=lambda a,t:1+.07*math.sin(t*120+a*2)); X['x_wscarf']=[B(tint(sc_,RD),'chest','neck')]
    tl=tube([(.05,-.085,.83),(.078,-.125,.78),(.088,-.14,.66),(.09,-.15,.52),(.086,-.146,.43)],[.024,.032,.036,.038,.036],9,18,'knit',.09,.26,mod=lambda a,t:1+.04*math.sin(t*60)); X['x_wscarf']+=[B(tint(tl,RD),'chest','scarf',p=3)]+[B(tint(tube([(.086+(k-2.5)*.012,-.146,.435),(.086+(k-2.5)*.014,-.15,.39)],[.005,.002],4,3,'hair',.05),RD),'scarf') for k in range(6)]+[B(tint(tube([(.054+k*.012,-.146-.001*k,.47),(.055+k*.012,-.158-.001*k,.47)],[.004]*2,4,2,'knit',.05),(1.7,1.5,1.2)),'scarf') for k in range(6)]
    wm=[]
    for n,sg in(('L',1),('R',-1)):
        h0,h1=V(b['hand'+n][0]),V(b['hand'+n][1]); d=(h1-h0).normalized(); wm.append(B(tint(blob([sph(tuple(h0+d*.04),.036,(.72,1.1,1.1)),sph(tuple(h0+d*.075),.034,(.62,1.06,1.1)),caps(tuple(h0+d*.03+V((0,-.022,0))),tuple(h0+d*.062+V((0,-.05,.002))),.0155,.0145)],.0075,360,'knit',.075,1),RD if n=='L' else (.25,.42,1.25)),'hand'+n)); wm.append(B(tint(prim('cyl','knit',tuple(h0+V((0,0,.004))),(.066,.07,.036),(0,sg*-.12,0),.05,seg=14),(1.6,1.5,1.3)),'fore'+n,'hand'+n))
    A_=[V(b['foreL'][1])+V((.018,.02,0)),V(b['foreL'][0])+V((.03,.04,0)),V(b['armL'][0])+V((.03,.05,.02)),V((0,.085,.835)),V(b['armR'][0])+V((-.03,.05,.02)),V(b['foreR'][0])+V((-.03,.04,0)),V(b['foreR'][1])+V((-.018,.02,0))]; wm.append(B(tint(tube([tuple(q) for q in A_],[.0045]*7,4,34,'hair',.05),(1.5,1.4,1.2)),'foreL','armL','chest','armR','foreR',p=6)); X['x_wmitts']=wm
    finish_char('tuppence',p,b,X,aod=.3)

def olm():
    b=hbones(1.86,.19,1.0,hat=.7); C=(.36,.18,.62); p=[]
    p.append(B(cutz(robe([(.32,.55),(.235,.88),(.195,1.08),(.215,1.25),(.225,1.4),(.16,1.5),(.085,1.56)],folds=10,amt=.06,tintc=C,seed=4),.93),'hips','spine','chest',p=3.4))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.09,.085,.1,.17),tintc=C); p+=hand(b,n,'skin',1.15)
    p.append(B(tint(tube([(-.19,-.05,1.09),(0,-.17,1.05),(.19,-.05,1.09),(0,.17,1.1),(-.19,-.05,1.09)],[.02]*5,6,20,'brass',.2),(1,1,1)),'spine','hips')); p.append(B(tube([(.03,-.18,1.05),(.05,-.22,.9),(.05,-.26,.7)],[.018,.017,.02],6,6,'brass',.2),'hips','hemF'))
    p.append(B(elder_head(1.6,1.08,1.1),'head')); p+=eyes(1.6,1.08,'eye_blue'); p+=beard(1.6,.62,.09,1.08,(1.05,1.05,1.12)); p+=hat(1.83,b,.42,.82,tintc=(.3,.16,.6),bandtint=(.95,.75,.3),tip=(.16,.2),seed=3); p+=boots(b,tintc=(.3,.18,.4)); p+=legs(b,tintc=(.25,.18,.35)); finish_char('olm',p,b)
def ledger():
    b=hbones(1.9,.18,1.05); C=(.3,.17,.12); p=[]
    p.append(B(cutz(robe([(.26,.7),(.2,1.0),(.185,1.2),(.2,1.38),(.16,1.52),(.08,1.6)],folds=9,amt=.05,tintc=C,seed=7),.96),'hips','spine','chest',p=3.4))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.08,.08,.1,.15),tintc=C); p+=hand(b,n,'skin',1.15,tintc=(.9,.9,1))
    p.append(B(elder_head(1.63,1.05,.8,.9),'head')); p+=eyes(1.63,1.05,'eye_dark'); 
    hood=blob([sph((0,.04,1.81),.155,(1,1.05,1.15)),caps((-.12,.03,1.63),(.12,.03,1.63),.1,.1),caps((0,.12,1.88),(0,.27,1.8),.1,.03)],.022,700,'velvet',.5); 
    bm=bmesh.new(); bm.from_mesh(hood.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-.045 and 1.62<v.co.z<1.93 and abs(v.co.x)<.12],context='VERTS'); bm.to_mesh(hood.data); bm.free(); mod(hood,'SOLIDIFY',thickness=.02,offset=-1); p.append(B(tint(hood,C),'head','neck','chest'))
    p+=boots(b,tintc=(.22,.14,.1)); p+=legs(b,tintc=(.2,.14,.12))
    # candles on the shoulders, wax run down, and quills
    for x,h in ((-.17,.12),(-.12,.07),(.15,.1),(.19,.05)): p.append(B(tube([(x,.02,1.47),(x,.02,1.5+h)],[.028,.022],8,3,'wax',.2),'chest')); p.append(B(prim('ico','eye_amber',(x,.02,1.53+h),(.018,.018,.04),sub=1),'chest'))
    for k in range(5): p.append(B(tint(tube([(.02*k-.04,-.13,1.62),(.04*k-.08,-.18,1.56),(.06*k-.12,-.2,1.44)],[.004,.014,.002],5,5,'hair',.1,.25),(1,.95,.85)),'head'))
    p.append(B(tint(tube([(-.18,-.05,1.07),(0,-.155,1.04),(.18,-.05,1.07),(0,.155,1.08),(-.18,-.05,1.07)],[.014]*5,5,20,'straw',.2),(1,.95,.8)),'spine','hips'))
    bk=[prim('box','velvet',(0,-.33,1.12),(.36,.26,.05),(.5,0,0),.4,.01),prim('box','paper',(0,-.337,1.14),(.33,.235,.045),(.5,0,0),.36,.008)]; tint(bk[0],(.6,.12,.1)); ex=[B(o,'chest') for o in bk]
    finish_char('ledger',p,b,{'x_book':ex})
def brack():
    b=hbones(1.5,.21,.9); C=(.5,.16,.2); p=[]
    p.append(B(robe([(.44,.02),(.43,.2),(.38,.45),(.31,.7),(.275,.86),(.29,1.02),(.24,1.16),(.12,1.25)],'cloth',28,.5,11,.09,tintc=(.36,.36,.5),seed=3),'hips','spine','chest','hemF','hemB','hemL','hemR',p=3.4))
    p.append(B(robe([(.36,.82),(.345,.93),(.29,1.08),(.2,1.21),(.1,1.29)],'quilt',22,.8,8,.08,seed=6,start=.1),'chest','spine','clavL','clavR','armL','armR',p=3))
    ap=robe([(.47,.12),(.42,.4),(.33,.7),(.292,.86)],'cloth',10,.4,5,.05,tintc=(.95,.9,.84),seed=2); 
    bm=bmesh.new(); bm.from_mesh(ap.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>-.12],context='VERTS'); bm.to_mesh(ap.data); bm.free(); p.append(B(ap,'hips','hemF','hemL','hemR'))
    for n in 'LR': p+=sleeve(b,n,'cloth',(.09,.08,.07,.075),tintc=(.36,.36,.5)); p+=hand(b,n,'skin',1.0)
    p.append(B(elder_head(1.29,1.12,1.15,1.1,wide=1.1),'head')); p+=eyes(1.29,1.12,'eye_dark',x=.039)
    hc=(.8,.76,.8); hr=blob([sph((0,.03,1.51),.125,(1.02,1.0,.85)),sph((0,.07,1.65),.075),caps((-.11,.02,1.45),(.11,.02,1.45),.04,.04)],.016,500,'hair',.2); p.append(B(tint(hr,hc),'head')); p.append(B(tube([(-.13,.07,1.68),(.13,.07,1.62)],[.006,.006],5,2,'brass',.1),'head'))
    for x in (-1,1): p.append(B(tube([(x*.04+.026*math.cos(a),-.118+.004*abs(math.cos(a)),1.453+.026*math.sin(a)) for a in [i*2*pi/12 for i in range(13)]],[.0035]*13,4,mat='brass',ts=.1,raw=True,cap=False),'head'))
    p+=boots(b); finish_char('brack',p,b)
def snuffer():
    b=hbones(2.45,.17,1.12,hem=.2,hemz=.08,extra=None); k=2.45/1.8; C=(.12,.12,.17); p=[]
    p.append(B(cutz(robe([(.32,.75),(.235,1.2),(.2,1.45),(.215,1.68),(.24,1.9),(.17,2.0),(.07,2.08)],folds=11,amt=.08,tintc=C,seed=8,ts=.9),1.26),'hips','spine','chest',p=3.4))
    p.append(B(robe([(.34,1.55),(.33,1.66),(.275,1.86),(.18,1.99),(.08,2.09)],folds=6,amt=.12,start=.1,tintc=(.17,.16,.24),seed=2),'chest','clavL','clavR','armL','armR',p=3))
    for i in range(6): p.append(B(prim('sph','brass',(.02,-.235+.0*i-.012*(i<3),1.72-i*.11),(.034,.02,.034),ts=.1,seg=7),'chest' if i<3 else 'spine'))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.075,.062,.058,.1),tintc=C); p+=hand(b,n,'cloth',1.45,.3,tintc=(1.05,1.05,1.1),thin=.8)
    z=2.03; bell=lathe([(.2,z-.02),(.215,z-.005),(.205,z+.02),(.185,z+.09),(.155,z+.24),(.115,z+.42),(.07,z+.58),(.035,z+.66),(.0,z+.68)],22,'iron',.45,lambda a,t,r,zz:(r*(1+.02*math.sin(a*3)),zz)); rough(bell,.006,7,2); p.append(B(bell,'head')); inn=lathe([(.198,z-.015),(.17,z+.1),(.1,z+.36),(.0,z+.4)],16,'velvet',.4); p.append(B(tint(inn,(.03,.03,.05)),'head'))
    for zz,r in ((z+.03,.206),(z+.2,.168)): p.append(B(lathe([(r-.006,zz-.012),(r+.006,zz-.006),(r+.006,zz+.008),(r-.008,zz+.014)],22,'brass',.3),'head'))
    p.append(B(prim('sph','brass',(0,0,z+.7),(.07,.07,.07),ts=.1,seg=9),'head')); p.append(B(lathe([(.035,z+.72),(.045,z+.76),(.035,z+.8)],10,'brass',.2),'head')); p.append(B(prim('ico','eye_blue',(0,-.04,z+.05),(.1,.1,.05),sub=1),'head'))
    for i in range(5): a=-.9+i*.45; p.append(B(prim('box','eye_blue',(.182*math.sin(a),-.182*math.cos(a),z+.115),(.012,.012,.055),(0,0,a),ts=.1),'head'))
    p+=[B(tube([(0,-.03,z-.1),(0,0,z+.08)],[.06,.055],8,3,'velvet',.3),'neck','head')]; tint(p[-1],(.1,.1,.14)); p+=boots(b,s=1.25,tintc=(.12,.11,.14),L=1.2); p+=legs(b,r=.055,tintc=(.12,.12,.16)); finish_char('snuffer',p,b,aod=.6)
def drip():
    b={'root':((0,0,0),(0,0,.1),None),'hips':((0,0,.06),(0,0,.2),'root'),'chest':((0,0,.2),(0,0,.42),'hips'),'head':((0,0,.42),(0,0,.66),'chest')}
    for s,n in ((1,'L'),(-1,'R')): b['arm'+n]=((s*.13,-.02,.36),(s*.24,-.06,.26),'chest'); b['fore'+n]=((s*.24,-.06,.26),(s*.28,-.16,.2),'arm'+n); b['foot'+n]=((s*.09,-.02,.1),(s*.1,-.12,.03),'hips')
    S=[caps((0,0,.12),(0,0,.4),.17,.13),sph((0,0,.5),.125,(1,.95,1.15)),sph((0,.02,.05),.2,(1.1,1.1,.4))]; r=random.Random(2)
    for i in range(12): a=r.uniform(0,2*pi); z=r.uniform(.2,.58); L=r.uniform(.08,.26); R=.14 if z<.42 else .115; S.append(caps((R*math.cos(a),R*math.sin(a),z),((R+.03)*math.cos(a),(R+.03)*math.sin(a),max(.03,z-L)),.022,.032))
    for s in (1,-1): S+=[caps((s*.12,-.02,.37),(s*.24,-.06,.26),.045,.036),caps((s*.24,-.06,.26),(s*.28,-.16,.2),.036,.042),caps((s*.09,.0,.08),(s*.1,-.1,.045),.06,.05)]
    S+=[sph((0,-.115,.47),.03,(1,1,.8))]; o=blob(S,.017,1500,'wax',.35,2); bones='hips,chest,head,armL,armR,foreL,foreR,footL,footR'; B(o,*bones.split(','),p=5); p=[o]
    for s in (1,-1): p.append(B(tint(prim('sph','velvet',(s*.05,-.108,.535),(.05,.03,.075),ts=.1,seg=8),(.02,.01,.02)),'head')); p.append(B(prim('ico','eye_amber',(s*.05,-.118,.525),(.014,.012,.014),sub=1),'head'))
    m=prim('sph','velvet',(0,-.118,.43),(.075,.03,.035),ts=.1,seg=8); p.append(B(tint(m,(.02,.01,.02)),'head')); p.append(B(tint(tube([(0,0,.62),(.01,0,.67),(.025,0,.71)],[.011,.01,.007],5,4,'velvet',.1),(.1,.08,.08)),'head')); finish_char('drip',p,b,aod=.25)
def bonelimb(a,c,r,mat='bone'):
    a,c=V(a),V(c); return tube([a,a.lerp(c,.12),a.lerp(c,.5),a.lerp(c,.88),c],[r*1.7,r*.95,r*.72,r*.95,r*1.6],7,9,mat,.25)
def skull(z,s=1.0,y=0,tris=900,jawb=None):
    P=lambda x,yy,zz:(x*s,yy*s+y,z+zz*s); S=[sph(P(0,.02,.17),.098*s,(.95,1.15,1.02)),sph(P(0,-.055,.1),.055*s,(1.05,.8,1.0)),caps(P(-.05,-.075,.158),P(.05,-.075,.158),.02*s,.02*s),caps(P(-.066,-.04,.105),P(-.045,-.08,.085),.018*s,.018*s),caps(P(.066,-.04,.105),P(.045,-.08,.085),.018*s,.018*s)]
    o=blob(S,.0095*s,tris,'bone',.22,1); out=[o]
    for x in (-1,1): out.append(tint(prim('sph','velvet',P(x*.036,-.088,.125),(.046*s,.04*s,.048*s),ts=.1,seg=9),(.015,.01,.02)))
    out.append(tint(prim('box','velvet',P(0,-.1,.09),(.018*s,.02*s,.032*s),(.3,0,0),.1,.004),(.015,.01,.02)))
    jw=blob([caps(P(-.055,-.01,.07),P(-.03,-.085,.03),.016*s,.017*s),caps(P(.055,-.01,.07),P(.03,-.085,.03),.016*s,.017*s),caps(P(-.03,-.085,.03),P(.03,-.085,.03),.019*s,.019*s)],.0085*s,300,'bone',.2,1); jaw=[jw]
    for i in range(7):
        x=(i-3)*.0135; out.append(prim('box','bone',P(x,-.101+.09*abs(x)*1.5,.062),(.0105*s,.011*s,.022*s),ts=.1,bevel=.002*s)); jaw.append(prim('box','bone',P(x,-.099+.09*abs(x)*1.5,.045),(.0105*s,.011*s,.018*s),ts=.1,bevel=.002*s))
    return out,jaw
def skel():
    b=hbones(1.78,.185,1.02,hem=0,extra={'jaw':((0,-.02,1.6),(0,-.1,1.55),'head')}); p=[]
    s,j=skull(1.52,1.08); p+=[B(o,'head') for o in s]+[B(o,'jaw') for o in j]
    for i in range(15): z=.98+i*.037; bn='spine' if z<1.2 else 'chest' if z<1.46 else 'neck'; p.append(B(prim('cyl','bone',(0,.045-.03*math.sin(i*.25),z),(.05,.052,.026),(0,0,0),.2,.006,seg=8),bn)); p.append(B(prim('box','bone',(0,.085-.03*math.sin(i*.25),z-.008),(.012,.05,.012),(-.5,0,0),.2),bn))
    for i in range(8):
        z=1.42-i*.042; w=.115+.035*math.sin((i+1)/8*pi); 
        for x in (-1,1): p.append(B(tube([(x*.02,.05,z),(x*w*.8,.06,z-.012),(x*w,-.01,z-.04),(x*w*.72,-.085,z-.055),(x*.02,-.112,z-.03-(.015*i if i>5 else 0))],[.0095,.0105,.0105,.0095,.008],5,10,'bone',.2,.65),'chest' if i<6 else 'spine','chest'))
    p.append(B(tube([(0,-.112,1.42),(0,-.12,1.28),(0,-.112,1.13)],[.018,.022,.012],6,5,'bone',.2,.5),'chest'))
    pv=blob([caps((x*.02,.05,.95),(x*.115,.0,1.0),.03,.028) for x in (-1,1)]+[caps((x*.115,.0,1.0),(x*.09,-.05,.92),.026,.028) for x in (-1,1)]+[caps((-.06,-.07,.89),(.06,-.07,.89),.02,.02),sph((0,.055,.95),.045)],.012,500,'bone',.25,1); p.append(B(pv,'hips'))
    for n,x in (('L',1),('R',-1)):
        A,F,H=b['arm'+n],b['fore'+n],b['hand'+n]; p.append(B(bonelimb((x*.02,-.09,1.43),(x*.18,.0,1.44),.013),'clav'+n)); p.append(B(prim('sph','bone',(x*.12,.065,1.34),(.1,.022,.15),(.1,x*.2,0),.2,seg=8),'clav'+n,'chest')); p.append(B(bonelimb(A[0],A[1],.02),'arm'+n))
        for o in (-.014,.014): p.append(B(bonelimb(V(F[0])+V((0,o,0)),V(F[1])+V((0,o,0)),.0115),'fore'+n))
        p+=hand(b,n,'bone',1.15,.2,thin=.62); L,S=b['leg'+n],b['shin'+n]; p.append(B(bonelimb(L[0],L[1],.026),'leg'+n))
        for o in (-.012,.014): p.append(B(bonelimb(V(S[0])+V((o*x,0,0)),V(S[1])+V((o*x,0,0)),.016 if o<0 else .01),'shin'+n))
        f=V(b['foot'+n][0]); p.append(B(blob([caps(f+V((0,.03,-.04)),f+V((0,-.07,-.05)),.028,.024)]+[caps(f+V((dx,-.07,-.05)),f+V((dx*1.5,-.17,-.075)),.011,.009) for dx in (-.026,-.009,.009,.026)],.009,300,'bone',.2,1),'foot'+n))
    # wearables
    def strawcape():
        o=[]
        r=random.Random(6)
        for lay,(z0,z1,R0,R1) in enumerate(((1.47,1.05,.1,.34),(1.44,.8,.12,.4))):
            for i in range(20):
                a=i/20*2*pi+lay*.16; L=r.uniform(-.08,.08); o.append(B(tint(tube([(R0*math.sin(a),-R0*math.cos(a),z0),((R0+R1)/2*1.15*math.sin(a),-(R0+R1)/2*1.15*math.cos(a),(z0+z1)/2+.05),(R1*math.sin(a),-R1*math.cos(a),z1+L)],[.035,.05,.008],4,4,'straw',.3,.2,cap=False),(.75,.7,.7)),'chest','spine','clavL','clavR'))
        return o
    sh=lathe([(.34,1.72),(.345,1.725),(.2,1.85),(.0,1.98),],20,'straw',.35); shi=lathe([(.335,1.72),(.0,1.93)],16,'straw',.35); tint(shi,(.25,.22,.25))
    sw=lathe([(.24,1.7),(.22,1.735),(.135,1.765),(.128,1.82),(.1,1.88),(.0,1.9)],20,'velvet',.4,lambda a,t,r,z:(r*math.sin(a),-r*math.cos(a)*(1.0 if math.cos(a)>0 else 1.35),z-(.05*max(0,-math.cos(a))*(1 if t<.2 else 0)))); tint(sw,(1.0,.72,.16))
    co=robe([(.27,.72),(.245,.95),(.225,1.2),(.235,1.38),(.12,1.47)],'velvet',18,.5,6,.08,tintc=(.95,.68,.16),seed=3); swt=robe([(.225,.9),(.215,1.05),(.222,1.3),(.22,1.4),(.09,1.48)],'cloth',18,.3,8,.05,tintc=(.2,.34,.6),seed=4)
    sl=sum([sleeve(b,n,'cloth',(.075,.065,.06,.06),.3,tintc=(.2,.34,.6)) for n in 'LR'],[])
    finish_char('skel',p,b,{'x_strawhat':[B(sh,'head'),B(shi,'head')],'x_strawcape':strawcape(),'x_souwester':[B(sw,'head')],'x_oilcoat':[B(co,'chest','spine','hips')],'x_jumper':[B(swt,'chest','spine')]+sl})
def armour(name,extra=None,helm='key',h=1.95):
    k=h/1.8; b=hbones(h,.225,1.0,hem=.2,hemz=.45); z=lambda v:v*k; p=[]
    p.append(B(lathe([(.17,z(1.0)),(.19,z(1.05)),(.235,z(1.2)),(.265,z(1.33)),(.24,z(1.43)),(.13,z(1.49)),(.1,z(1.5))],20,'iron',.5,lambda a,t,r,zz:(r*math.sin(a),-r*.82*math.cos(a)*(1+.12*max(0,math.cos(a))**6),zz)),'chest','spine'))
    for i in range(3): zz=z(1.03)-i*.055; p.append(B(lathe([(.185+i*.022,zz-.06),(.198+i*.022,zz-.052),(.185+i*.012,zz+.02)],18,'iron',.4,lambda a,t,r,q:(r*math.sin(a),-r*.85*math.cos(a),q)),'hips'))
    for n,x in (('L',1),('R',-1)):
        A,F,H=b['arm'+n],b['fore'+n],b['hand'+n]; a0=V(A[0])
        for i in range(3): p.append(B(xf(lathe([(.125-i*.014,-.03),(.13-i*.014,-.018),(.105-i*.012,.04),(.05,.078),(0,.085)],14,'iron',.3),tuple(a0+V((x*(.03+i*.018),0,.015-i*.05))),(0,x*(.45+i*.12),0)),'clav'+n,'arm'+n,p=3))
        p.append(B(prim('sph','brass',tuple(a0+V((x*.1,-.1,.0))),(.035,.03,.035),ts=.1,seg=7),'clav'+n))
        p.append(B(tube([A[0],A[1]],[.062,.055],10,4,'iron',.3),'arm'+n)); p.append(B(prim('sph','iron',A[1],(.14,.15,.12),ts=.2,seg=10),'fore'+n,'arm'+n)); p.append(B(tube([F[0],V(F[0]).lerp(V(F[1]),.5),F[1]],[.05,.066,.052],10,5,'iron',.3),'fore'+n)); p.append(B(tube([V(F[1])+V((0,0,.05)),V(F[1])+V((0,-.01,-.02))],[.085,.056],10,2,'iron',.3),'fore'+n)); p+=hand(b,n,'iron',1.35,.2)
        L,S=b['leg'+n],b['shin'+n]; p.append(B(tube([V(L[0])-V((0,0,.05)),L[1]],[.1,.072],10,4,'iron',.35),'leg'+n)); p.append(B(prim('sph','iron',tuple(V(L[1])+V((0,-.02,0))),(.16,.17,.15),ts=.2,seg=10),'shin'+n,'leg'+n)); p.append(B(tube([S[0],V(S[0]).lerp(V(S[1]),.4),S[1]],[.066,.082,.055],10,5,'iron',.35),'shin'+n))
        f=V(b['foot'+n][0]); p.append(B(blob([caps(f+V((0,.03,-.02)),f+V((0,-.16,-.045)),.06,.04)],.015,260,'iron',.3,1),'foot'+n))
    Z=z(1.5)
    if helm=='key':
        p.append(B(lathe([(.115,Z-.02),(.15,Z+.02),(.155,Z+.12),(.145,Z+.26),(.115,Z+.37),(.06,Z+.44),(0,Z+.465)],20,'iron',.4,lambda a,t,r,q:(r*math.sin(a),-r*1.08*math.cos(a)*(1+.13*max(0,math.cos(a))**8),q)),'head'))
        kh=[prim('cyl','velvet',(0,-.176,Z+.215),(.062,.062,.03),(pi/2,0,0),.1,seg=12),prim('box','velvet',(0,-.18,Z+.145),(.03,.03,.1),(0,0,0),.1)]; [tint(o,(.01,.01,.02)) for o in kh]; p+=[B(o,'head') for o in kh]; p.append(B(prim('ico','eye_red',(0,-.187,Z+.215),(.026,.018,.026),sub=1),'head'))
        p.append(B(tube([(.045*math.cos(a),-.186,Z+.215+.045*math.sin(a)) for a in [i*2*pi/14 for i in range(15)]],[.007]*15,4,mat='brass',ts=.1,raw=True,cap=False),'head')); p.append(B(tube([(0,-.19,Z+.42),(0,-.1,Z+.475),(0,.08,Z+.46),(0,.17,Z+.3)],[.012,.02,.02,.008],6,10,'brass',.2),'head'))
    else:
        p.append(B(lathe([(.11,Z-.02),(.15,Z+.0),(.16,Z+.1),(.158,Z+.2),(.135,Z+.31),(.08,Z+.38),(0,Z+.4)],20,'iron',.4,lambda a,t,r,q:(r*math.sin(a),-r*1.05*math.cos(a),q)),'head')); vis=lathe([(.1,Z+.03),(.162,Z+.07),(.2,Z+.15),(.168,Z+.225)],14,'iron',.4,lambda a,t,r,q:(r*math.sin(a),-r*math.cos(a)*1.12-.01,q),arc=(-1.35,1.35)); mod(vis,'SOLIDIFY',thickness=.012); VZ=[B(vis,'head')]
        for i in range(5): VZ.append(B(tint(prim('box','velvet',((i-2)*.042,-.212+abs(i-2)*.013,Z+.13),(.012,.03,.06),(0,0,0),.1),(.01,.01,.02)),'head'))
        s=prim('box','velvet',(0,-.183,Z+.232),(.2,.05,.022),ts=.1); VZ.append(B(tint(s,(.01,.01,.02)),'head')); VZ+= [B(prim('ico','eye_amber',(x*.042,-.19,Z+.232),(.016,.02,.014),sub=1),'head') for x in (-1,1)]
        p.append(B(tint(tube([(0,.03,Z+.38),(0,.08,Z+.52),(0,.2,Z+.56),(0,.33,Z+.42),(0,.36,Z+.25)],[.02,.055,.06,.045,.006],9,14,'hair',.25,.6),(.9,.12,.12)),'head'))
    ex={}
    if helm!='key':
        ex['x_visor']=VZ; F=[] # and what was behind it all this time
        fc=blob([sph((0,-.062,Z+.165),.122,(1.0,1.0,1.22)),sph((0,-.165,Z+.045),.05,(1.3,.8,.8)),sph((0,-.19,Z+.15),.03,(1,1.1,1)),caps((0,-.172,Z+.2),(0,-.196,Z+.155),.017,.022),sph((-.062,-.128,Z+.125),.042),sph((.062,-.128,Z+.125),.042)],.009,1200,'skin',.3,2,noise_=.002,nf=20); F.append(tint(fc,(1.12,.96,.9)))
        for x in(-1,1):
            F+=[prim('sph','porcelain',(x*.046,-.158,Z+.2),(.021,.016,.017),ts=.1,seg=9),tint(prim('sph','velvet',(x*.044,-.172,Z+.199),(.009,.007,.01),ts=.1,seg=7),(.02,.02,.05)),tint(tube([(x*.018,-.176,Z+.236),(x*.05,-.176,Z+.25),(x*.09,-.14,Z+.234)],[.008,.012,.004],6,6,'hair',.1,.6),(.9,.84,.74)),tint(tube([(0,-.206,Z+.108),(x*.05,-.206,Z+.098),(x*.105,-.176,Z+.07),(x*.15,-.142,Z+.082),(x*.163,-.126,Z+.112)],[.02,.027,.021,.012,.004],8,10,'hair',.12,.55),(1.0,.92,.8))]
        F.append(tube([(.158*math.sin(a),-.166*math.cos(a)-.004,Z+.17+.125*math.sin(q)) for a,q in [(1.0*math.cos(t),t) for t in [i*2*pi/22 for i in range(23)]]],[.013]*23,6,mat='iron',ts=.1,raw=True,cap=False))
        up=lathe([(.1,Z+.03),(.162,Z+.07),(.2,Z+.15),(.168,Z+.225)],14,'iron',.4,lambda a,t,r,q:(r*math.sin(a),-r*math.cos(a)*1.12-.01,q),arc=(-1.35,1.35)); mod(up,'SOLIDIFY',thickness=.012); up=xf(up,(0,0,-(Z+.22))); up=xf(up,(0,.0,Z+.24),(-1.45,0,0)); F.append(up); ex['x_face']=[B(o,'head') for o in F]
    if extra=='prov':
        cr=[]
        for i in range(9):
            a=-1.9+i*.475; x,y=.15*math.sin(a),-.16*math.cos(a); cr.append(B(tube([(x,y,Z+.3),(x*1.25,y*1.25,Z+.5+.08*math.cos(a))],[.011,.009],5,3,'brass',.1),'head')); q=V((x*1.27,y*1.27,Z+.53+.08*math.cos(a))); cr.append(B(xf(tube([(.032*math.cos(t),0,.032*math.sin(t)) for t in [j*2*pi/10 for j in range(11)]],[.008]*11,4,mat='brass',ts=.1,raw=True,cap=False),tuple(q),(0,0,a)),'head'))
        ex['x_crown']=cr
    if extra=='dun':
        j=robe([(.265,z(.86)),(.262,z(1.05)),(.275,z(1.25)),(.285,z(1.38)),(.14,z(1.49))],'cloth',20,.3,9,.045,tintc=(.92,.85,.7),seed=4,flat=.92); ex['x_jumper']=[B(j,'chest','spine')]; sc=tube([(0,-.17,Z+.02),(.16,-.02,Z+.03),(0,.15,Z+.04),(-.16,-.02,Z+.03),(0,-.18,Z+.01),(-.05,-.26,Z-.2)],[.05,.05,.05,.05,.045,.05],8,26,'cloth',.25,.8); ex['x_scarf']=[B(tint(sc,(.2,.5,.35)),'neck','chest')]
    finish_char(name,p,b,ex)
def snib():
    b=hbones(1.05,.2,1.2,hem=.2,hemz=.3,extra={'earL':((.13,0,1.0),(.36,.06,1.06),'head'),'earR':((-.13,0,1.0),(-.36,.06,1.06),'head')}); p=[]; z=.88
    S=[sph((0,.01,z+.15),.125,(1.05,1.05,.95)),sph((0,-.05,z+.075),.09,(1.15,.9,.8)),caps((0,-.12,z+.13),(0,-.235,z+.07),.026,.02),sph((0,-.24,z+.066),.026),caps((-.06,-.105,z+.175),(.06,-.105,z+.175),.022,.022)]; S+=[sph((x*.065,-.08,z+.095),.035) for x in (-1,1)]
    for x in (-1,1): S+=[caps((x*.1,.0,z+.13),(x*.2,.03,z+.16),.045,.035),caps((x*.2,.03,z+.16),(x*.37,.07,z+.2),.03,.006)]
    hd=blob(S,.012,1300,'goblin',.3,2,noise_=.005,nf=20); p.append(B(hd,'head','earL','earR',p=5))
    for x in (-1,1): p.append(B(prim('sph','eye_orange',(x*.05,-.115,z+.142),(.044,.03,.038),ts=.1,seg=9),'head')); p.append(B(prim('sph','eye_dark',(x*.05,-.13,z+.142),(.01,.01,.03),ts=.1,seg=6),'head'))
    p.append(B(tint(tube([(-.075,-.115,z+.06),(-.03,-.135,z+.032),(.03,-.135,z+.032),(.075,-.115,z+.06)],[.008,.016,.016,.008],6,8,'velvet',.1),(.1,.02,.03)),'head'))
    for i in range(7): x=(i-3)*.02; p.append(B(tint(prim('cyl','bone',(x,-.142+abs(x)*.4,z+.045+abs(x)*.12),(.013,.013,.022),(pi if i%2 else 0,0,0),.1,seg=5,r2=.12),(1,1,.9)),'head'))
    J=(1.0,.42,.1); p.append(B(robe([(.24,.2),(.262,.3),(.27,.45),(.255,.62),(.215,.77),(.13,.86),(.1,.88)],'velvet',22,.5,9,.05,tintc=J,seed=2,noise_=.02),'hips','spine','chest','hemF','hemB','hemL','hemR')); p.append(B(tint(tube([(.12*math.sin(a),-.115*math.cos(a),.865+.01*math.cos(a)) for a in [i*2*pi/14 for i in range(15)]],[.035]*15,7,mat='velvet',ts=.3,raw=True,cap=False),J),'chest','neck'))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.08,.085,.09,.075),tintc=J,fold=.12); p+=hand(b,n,'goblin',1.05,.2,claw=1); p.append(B(tube([b['leg'+n][0],b['leg'+n][1],b['shin'+n][1]],[.05,.036,.032],7,6,'goblin',.2),'leg'+n,'shin'+n)); f=V(b['foot'+n][0]); p.append(B(blob([caps(f,f+V((0,-.13,-.02)),.036,.045)]+[caps(f+V((d,-.13,-.02)),f+V((d*1.5,-.2,-.03)),.02,.012) for d in (-.03,0,.03)],.012,260,'goblin',.2,1),'foot'+n))
    finish_char('snib',p,b,aod=.35)
def grosgrain(lady=False):
    b={'root':((0,0,0),(0,0,.1),None),'hips':((0,.1,.2),(0,.05,.5),'root'),'chest':((0,.05,.5),(0,0,.95),'hips'),'head':((0,-.02,.98),(0,-.1,1.3),'chest'),'jaw':((0,-.05,1.02),(0,-.35,1.0),'head')}
    for s,n in ((1,'L'),(-1,'R')): b['arm'+n]=((s*.34,-.12,.78),(s*.46,-.24,.5),'chest'); b['fore'+n]=((s*.46,-.24,.5),(s*.4,-.42,.3),'arm'+n); b['hand'+n]=((s*.4,-.42,.3),(s*.38,-.54,.24),'fore'+n)
    S=[sph((0,.1,.45),.46,(1,.95,.98)),sph((0,.02,.78),.34,(1.05,.9,.8)),sph((0,-.05,1.14),.27,(1.25,1.05,.72)),sph((0,-.16,1.05),.22,(1.35,1,.6))]; 
    for x in (-1,1): S+=[sph((x*.17,-.08,1.32),.095),caps((x*.32,-.1,.8),(x*.46,-.24,.5),.1,.075),caps((x*.46,-.24,.5),(x*.4,-.42,.3),.075,.06),sph((x*.4,.05,.2),.24,(1,1.25,.8)),caps((x*.42,-.1,.07),(x*.5,-.4,.05),.09,.06)]+[caps((x*(.5+d),-.38,.05),(x*(.52+d*2.2),-.56,.03),.04,.025) for d in (-.06,0,.06)]+[caps((x*.4,-.42,.28),(x*(.38+d),-.56,.22),.035,.022) for d in (-.06,0,.06)]
    o=blob(S,.032,3000,'toad',.7,2,noise_=.012,nf=9); p=[B(o,'hips','chest','head','armL','armR','foreL','foreR','handL','handR',p=4)]
    for x in (-1,1): p.append(B(prim('sph','eye_orange',(x*.185,-.145,1.335),(.13,.1,.13),ts=.1,seg=12),'head')); p.append(B(prim('sph','eye_dark',(x*.19,-.188,1.335),(.08,.03,.026),ts=.1,seg=8),'head')); None if lady else p.append(B(tube([(x*.17+.085*math.cos(a),-.225,1.3+.085*math.sin(a)) for a in [i*2*pi/16 for i in range(17)]],[.009]*17,5,mat='brass',ts=.1,raw=True,cap=False),'head'))
    None if lady else p.append(B(tube([(-.085,-.225,1.31),(0,-.24,1.33),(.085,-.225,1.31)],[.008]*3,5,5,'brass',.1),'head')); p.append(B(tint(tube([(-.32,-.12,1.05),(-.2,-.33,1.06),(0,-.39,1.05),(.2,-.33,1.06),(.32,-.12,1.05)],[.005,.012,.014,.012,.005],5,14,'velvet',.1),(.05,.03,.03)),'head'))
    if lady:
        tint(p[0],(.55,.95,1.25))
        # shawl, tied in front, and a very wide hat with a ribbon
        sh=robe([(.60,.56),(.55,.68),(.45,.84),(.33,.97),(.22,1.03)],'quilt',26,.7,9,.1,start=.1,seed=4,flat=.95,tintc=(.8,.75,1.0)); p.append(B(sh,'chest','hips','armL','armR',p=3)); p.append(B(tint(tube([(-.09,-.34,.93),(0,-.42,.9),(.09,-.34,.93)],[.05,.075,.05],8,6,'quilt',.4),(1,.8,.85)),'chest'))
        for x in (-1,1): p.append(B(tint(tube([(0,-.41,.9),(x*.09,-.43,.8),(x*.12,-.41,.66)],[.045,.06,.012],7,7,'quilt',.4,.5),(1,.8,.85)),'chest'))
        ht=lathe([(.0,1.62),(.12,1.6),(.17,1.5),(.185,1.41),(.5,1.37),(.66,1.33),(.67,1.32),(.5,1.355),(.17,1.395)],34,'straw',.5,lambda a,t,r,z:(r*math.sin(a),-r*math.cos(a)*.94+.09,z+.1+.17*max(0,(r-.2)/.5)*max(0,math.cos(a))+.04*max(0,(r-.2)/.4)*math.sin(a*3+1))); p.append(B(tint(ht,(1.0,.86,.62)),'head')); rb=lathe([(.186,1.405),(.194,1.42),(.18,1.47),(.174,1.475)],26,'velvet',.4,lambda a,t,r,z:(r*math.sin(a),-r*math.cos(a)*.94+.09,z+.1)); p.append(B(tint(rb,(.75,.1,.2)),'head'))
        p.append(B(tint(tube([(.12,-.4,1.03),(.2,-.52,1.0),(.25,-.58,1.0)],[.011,.011,.012],6,5,'bone',.1),(.9,.85,.8)),'head')); p.append(B(tint(tube([(.25,-.58,.985),(.25,-.585,1.06)],[.03,.036],9,3,'bone',.1),(.9,.85,.8)),'head')); p.append(B(prim('ico','eye_orange',(.25,-.585,1.06),(.05,.05,.02),sub=1),'head'))
        finish_char('moire',p,b,aod=.5); return
    rf=lathe([(.24,.93),(.44,.95),(.47,.97),(.44,1.0),(.24,.985)],96,'cloth',.3,lambda a,t,r,z:(r*math.sin(a),-r*.92*math.cos(a)-.04,z+.045*math.sin(a*24)*min(1,(r-.2)/.2))); p.append(B(tint(rf,(1.08,1.05,1)),'chest','head'))
    w=lathe([(.44,.3),(.485,.42),(.47,.6),(.4,.8),(.3,.93)],24,'velvet',.6,lambda a,t,r,z:(r*math.sin(a),-r*math.cos(a)+.08-.04*t,z),arc=(-2.4,2.4)); p.append(B(tint(w,(.5,.1,.35)),'hips','chest')); p+=[B(prim('sph','brass',(0,-.415+.03*i,.4+i*.12),(.04,.03,.04),ts=.1,seg=7),'chest' if i>1 else 'hips') for i in range(4)]
    finish_char('grosgrain',p,b,aod=.5)
def moth():
    b={'root':((0,0,0),(0,0,.05),None),'body':((0,.0,0),(0,-.1,0),'root'),'wingL':((.04,0,.03),(.45,.03,.05),'body'),'wingR':((-.04,0,.03),(-.45,.03,.05),'body')}; bd=blob([caps((0,-.05,0),(0,.02,0),.06,.055),caps((0,.02,0),(0,.24,-.04),.05,.02),sph((0,-.12,.0),.045)],.012,360,'velvet',.12,1); p=[B(tint(bd,(.9,.8,.75)),'body')]
    for x in (-1,1):
        p.append(B(prim('sph','eye_red',(x*.03,-.145,.01),(.03,.03,.03),ts=.1,seg=7),'body')); p.append(B(tint(tube([(x*.015,-.15,.02),(x*.07,-.23,.06),(x*.15,-.27,.05)],[.004,.007,.002],4,6,'velvet',.1,.4),(.9,.8,.7)),'body'))
        for pts,s in (([(0,-.06),(.18,-.2),(.42,-.3),(.52,-.22),(.44,-.04),(.24,.06),(0,.05)],0),([(0,.0),(.22,.02),(.36,.12),(.3,.28),(.16,.34),(.04,.2)],1)):
            vs=[(x*(.03+a),c,.03-.01*s+.03*a) for a,c in pts]; cx=(x*.22,0.02 if not s else .14,.045-.01*s); vs.append(cx); n=len(pts); fs=[(i,(i+1)%n,n) for i in range(n)]; uv=[(v[0]*1.4+.5,v[1]*1.4+.5) for v in vs]; o=mk('w',vs,fs,'wing',uv,False); mod(o,'SUBSURF',levels=1); mod(o,'SOLIDIFY',thickness=.006); p.append(B(tint(o,(1,.86,.8)),'wing'+('L' if x>0 else 'R')))
    finish_char('moth',p,b,aod=.1,ground=False)
def gloom():
    # an arm of the dark: comes out of the ground
    b={'root':((0,0,0),(0,0,.1),None),'a1':((0,0,0),(0,0,.7),'root'),'a2':((0,0,.7),(0,-.1,1.35),'a1'),'hand':((0,-.1,1.35),(0,-.25,1.6),'a2')}; S=[]; F=[]
    for i,(x,L) in enumerate(((-.16,.42),(-.06,.52),(.05,.5),(.15,.42))): b[f'f{i}a']=((x*.8,-.2,1.56),(x*1.5,-.32,1.56+L*.5),'hand'); b[f'f{i}b']=((x*1.5,-.32,1.56+L*.5),(x*1.8,-.52,1.52+L*.75),f'f{i}a'); F+=[f'f{i}a',f'f{i}b']
    b['ta']=((.15,-.15,1.42),(.32,-.32,1.5),'hand'); F.append('ta'); o=[caps((0,0,-.1),(0,0,.7),.16,.085),caps((0,0,.7),(0,-.1,1.35),.085,.075),sph((0,-.17,1.48),.14,(1.15,.6,1.0)),caps((.12,-.14,1.4),(.32,-.32,1.5),.05,.012)]
    for f in F[:-1]: o.append(caps(b[f][0],b[f][1],.036 if f[-1]=='a' else .028,.028 if f[-1]=='a' else .005))
    m=blob(o,.02,1500,'handstone',.5,1,noise_=.012,nf=8); finish_char('gloom',[B(tint(m,(.35,.3,.6)),'a1','a2','hand',*F,p=5)],b,aod=.3,ground=False)
def bittern():
    # wading-bird skeleton, nine metres, with a nest and a ferry lantern in the ribs
    b={'root':((0,0,0),(0,0,.3),None),'body':((0,.6,5.0),(0,-1.0,5.4),'root'),'neck1':((0,-1.0,5.4),(0,-1.7,6.6),'body'),'neck2':((0,-1.7,6.6),(0,-1.3,7.8),'neck1'),'neck3':((0,-1.3,7.8),(0,-1.9,8.7),'neck2'),'head':((0,-1.9,8.7),(0,-2.7,8.8),'neck3'),'jaw':((0,-2.1,8.62),(0,-4.2,8.3),'head')}; p=[]
    for s,n in ((1,'L'),(-1,'R')): b['leg'+n]=((s*.55,.2,4.9),(s*.75,.9,2.7),'body'); b['shin'+n]=((s*.75,.9,2.7),(s*.7,.1,.25),'leg'+n); b['foot'+n]=((s*.7,.1,.25),(s*.7,-.7,.05),'shin'+n); b['wing'+n]=((s*.55,.0,5.5),(s*1.5,1.4,5.0),'body'); b['wtip'+n]=((s*1.5,1.4,5.0),(s*1.2,2.9,4.0),'wing'+n)
    ts=1.2; sp=[(0,1.9,4.7),(0,1.2,5.15),(0,.3,5.4),(0,-1.0,5.5)]; 
    for i,q in enumerate(catmull(sp,16)): p.append(B(prim('cyl','bone',tuple(q),(.3,.3,.13),(pi/2-.2,0,0),ts,.03,seg=8),'body')); p.append(B(prim('box','bone',tuple(q+V((0,.05,.2))),(.07,.13,.35),(.4,0,0),ts,.02),'body'))
    for i in range(9):
        t=i/8; y=1.3-2.1*t; z=5.15+.33*t; w=.85*math.sin(.6+t*2.0)
        for x in (-1,1): p.append(B(tube([(x*.1,y,z),(x*w,y-.1,z-.35),(x*w*1.02,y-.3,z-1.0),(x*.12,y-.5,z-1.55+.4*abs(t-.5))],[.06,.075,.07,.04],6,10,'bone',ts,.7),'body'))
    p.append(B(tube([(0,1.0,3.75),(0,0,3.5),(0,-1.1,3.95)],[.08,.17,.07],7,8,'bone',ts,.6),'body'))
    for nb in ('neck1','neck2','neck3'):
        for q in catmull([b[nb][0],V(b[nb][0]).lerp(V(b[nb][1]),.5),b[nb][1]],6)[:-1]: d=(V(b[nb][1])-V(b[nb][0])).normalized(); r=d.to_track_quat('Z','Y').to_euler(); p.append(B(prim('cyl','bone',tuple(q),(.25,.27,.23),tuple(r),ts,.04,seg=8,r2=.36),nb))
    sk=blob([sph((0,-2.0,8.85),.36,(.8,1.35,.85)),caps((0,-2.3,8.8),(0,-3.0,8.68),.2,.12),caps((0,-3.0,8.68),(0,-5.0,8.25),.12,.02),caps((-.2,-2.2,8.95),(-.1,-2.8,8.85),.07,.05),caps((.2,-2.2,8.95),(.1,-2.8,8.85),.07,.05)],.05,1300,'bone',ts,1); p.append(B(sk,'head')); jw=blob([caps((0,-2.1,8.62),(0,-3.0,8.5),.12,.08),caps((0,-3.0,8.5),(0,-4.7,8.15),.08,.018)],.04,400,'bone',ts,1); p.append(B(jw,'jaw'))
    for x in (-1,1): p.append(B(tint(prim('sph','velvet',(x*.23,-2.12,8.86),(.2,.3,.24),ts=.3,seg=10),(.01,.01,.02)),'head')); p.append(B(prim('ico','eye_blue',(x*.3,-2.14,8.86),(.09,.11,.09),sub=1),'head'))
    r=random.Random(5)
    for i in range(16): a=r.uniform(-.5,.5); L=r.uniform(.7,1.5); p.append(B(tint(tube([(a*.3,-1.8,9.05),(a*.7,-1.2,9.1),(a,-1.8+L*1.3,8.7-r.random()*.5)],[.03,.05,.004],4,5,'straw',ts,.3),(.5,.6,.8)),'head'))
    for n,s in (('L',1),('R',-1)):
        L,S,F=b['leg'+n],b['shin'+n],b['foot'+n]; p.append(B(bonelimb(L[0],L[1],.13),'leg'+n)); p.append(B(bonelimb(S[0],S[1],.1),'shin'+n)); f=V(F[0])
        for a in (-.55,0,.55,pi): d=V((math.sin(a),-math.cos(a),0)); p.append(B(tube([f,f+d*.55+V((0,0,.02)),f+d*(1.15 if a<3 else .7)+V((0,0,-.2))],[.1,.085,.02],6,6,'bone',ts),'foot'+n))
        W,T=b['wing'+n],b['wtip'+n]; p.append(B(bonelimb(W[0],W[1],.11),'wing'+n)); p.append(B(bonelimb(T[0],T[1],.08),'wtip'+n))
        for i in range(15):
            t=i/14; q=V(W[0]).lerp(V(W[1]),t*2) if t<.5 else V(T[0]).lerp(V(T[1]),t*2-1); L=1.3+1.2*t; bn='wing'+n if t<.5 else 'wtip'+n; p.append(B(tint(tube([q,q+V((s*.1,.35*L*.5,-L*.5)),q+V((s*.05+r.uniform(-.15,.15),.7*L*.6,-L))],[.06,.17,.02],4,5,'straw',ts*1.2,.12,cap=False),(.32,.36,.62)),bn))
    for i in range(46): a=r.uniform(0,2*pi); R=r.uniform(.3,.75); q=V((R*math.cos(a),.75+R*math.sin(a)*1.1,5.5+r.uniform(0,.35))); d=V((-math.sin(a),math.cos(a),r.uniform(-.25,.35))); p.append(B(tint(tube([q-d*.45,q+d*.45],[.03,.02],4,2,'straw',ts),(.55,.5,.5)),'body'))
    # lantern hanging inside the ribs
    p.append(B(tube([(0,.2,5.2),(0,.2,4.75)],[.02,.02],4,2,'iron',.4),'body')); p.append(B(lathe([(.05,4.78),(.22,4.7),(.2,4.66)],8,'iron',.4,lambda a,t,rr,z:(rr*math.sin(a),.2-rr*math.cos(a),z)),'body')); p.append(B(prim('cyl','eye_blue',(0,.2,4.48),(.3,.3,.36),seg=8),'body')); p.append(B(lathe([(.2,4.3),(.22,4.26),(.0,4.2)],8,'iron',.4,lambda a,t,rr,z:(rr*math.sin(a),.2-rr*math.cos(a),z)),'body'))
    finish_char('bittern',p,b,aod=1.4)
def bellwether():
    b=hbones(4.6,.3,1.0,hem=.26,hemz=.05,extra={'clap':((0,0,3.35),(0,-.05,2.6),'chest'),'jaw':((0,-.1,4.1),(0,-.6,3.95),'head')}); k=4.6/1.8; p=[]; C=(.2,.1,.12)
    # torso is a bell with a window broken in the front
    bl=lathe([(.72,2.32),(.75,2.38),(.69,2.5),(.6,2.85),(.53,3.25),(.42,3.55),(.24,3.72),(.1,3.76)],28,'brass',1.1); bm=bmesh.new(); bm.from_mesh(bl.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().y<-.35 and 2.55<f.calc_center_median().z<3.45 and abs(f.calc_center_median().x)<.33],context='FACES'); bm.to_mesh(bl.data); bm.free(); mod(bl,'SOLIDIFY',thickness=.05,offset=-1); p.append(B(bl,'chest'))
    for z,r in ((2.46,.725),(3.3,.535)): p.append(B(lathe([(r-.01,z-.03),(r+.025,z),(r-.01,z+.03)],28,'brass',.6),'chest'))
    p.append(B(tube([(0,0,3.5),(0,-.02,2.9)],[.03,.035],6,3,'iron',.6),'clap')); p.append(B(prim('sph','eye_violet',(0,-.03,2.75),(.34,.34,.4),ts=.4,seg=12),'clap'))
    for n,s in (('L',1),('R',-1)): 
        p+=sleeve(b,n,'velvet',(.27,.24,.22,.34),1.2,tintc=C); p+=hand(b,n,'bone',2.9,.6,claw=1); a0=V(b['arm'+n][0]); p.append(B(xf(lathe([(.34,-.1),(.36,-.04),(.26,.14),(.0,.24)],14,'brass',.8),tuple(a0+V((s*.05,0,.04))),(0,s*.4,0)),'clav'+n))
    z=3.95; H=[sph((0,.0,z+.38),.27,(.9,1.15,.95)),caps((0,-.2,z+.32),(0,-.72,z+.1),.2,.11),caps((-.15,-.18,z+.45),(.15,-.18,z+.45),.09,.09)]; hd=blob(H,.032,900,'bone',.7,1); p.append(B(hd,'head')); p.append(B(blob([caps((0,-.15,z+.12),(0,-.66,z-.02),.09,.06)],.03,240,'bone',.7,1),'jaw'))
    for x in (-1,1):
        p.append(B(tint(prim('sph','velvet',(x*.17,-.3,z+.36),(.16,.2,.14),ts=.3,seg=10),(.01,.01,.02)),'head')); p.append(B(prim('ico','eye_violet',(x*.205,-.33,z+.36),(.07,.08,.07),sub=1),'head')); p.append(B(tint(prim('box','velvet',(x*.05,-.76,z+.14),(.04,.06,.07),(.4,0,0),.3,.01),(.01,.01,.02)),'head'))
        pts=[]; 
        for i in range(26): t=i/25; a=t*4.6; R=.42*(1-.62*t); pts.append((x*(.15+.36*t+.06*math.sin(a)),-R*math.cos(a+.9)+.26,z+.24+R*math.sin(a+.9)))
        p.append(B(tube(pts,[.15*(1-i/25)**.7+.012 for i in range(26)],9,mat='bone',ts=.5,raw=True,mod=lambda a,t:1+.1*math.sin(t*95)),'head')); tint(p[-1],(.62,.52,.5))
    p.append(B(tint(tube([(0,-.05,3.7),(0,-.02,4.1)],[.2,.17],10,4,'velvet',.6),(.1,.06,.07)),'neck','chest')); 
    rf=robe([(.7,3.42),(.62,3.6),(.4,3.8),(.22,3.92)],'hair',24,.8,9,.12,seed=5,start=.1,tintc=(.5,.45,.5)); p.append(B(rf,'chest','clavL','clavR','neck',p=3)); finish_char('bellwether',p,b,aod=1.0)
def matron():
    h=4.6; k=h/1.8; b=hbones(h,.13,1.25,hem=.34,hemz=.03,extra={'hood':((0,.1,4.3),(0,.35,5.1),'head')}); C=(.13,.12,.26); p=[]
    for i,(x,z0) in enumerate(((.62,2.9),(-.62,2.9),(.72,2.2),(-.72,2.2))):
        s=1 if x>0 else -1; b[f'ex{i}a']=((s*.28,.0,z0),(x*1.35,-.35,z0+.05),'chest'); b[f'ex{i}b']=((x*1.35,-.35,z0+.05),(x*1.5,-1.0,z0-.15),f'ex{i}a'); b[f'ex{i}h']=((x*1.5,-1.0,z0-.15),(x*1.5,-1.35,z0-.2),f'ex{i}b')
    p.append(B(robe([(1.45,.02),(1.35,.35),(1.02,1.2),(.7,2.1),(.46,2.85),(.4,3.3),(.42,3.65),(.24,3.86),(.14,3.98)],folds=15,amt=.13,tintc=C,seed=2,ts=1.7,seg=44),'hips','spine','chest','hemF','hemB','hemL','hemR',p=3.2))
    p.append(B(robe([(.86,.06),(.7,.6),(.5,1.5),(.38,2.3),(.33,2.8)],'cloth',16,.9,5,.06,tintc=(.95,.92,.98),seed=1,flat=1.75),'hips','hemF','spine','hemL','hemR',p=3))
    cl=lathe([(.60,3.52),(.52,3.75),(.3,4.02)],36,'velvet',1.6,lambda a,t,r,z:(r*math.sin(a),-r*math.cos(a)+.05,z),arc=(pi*.2,pi*1.8)); mod(cl,'SOLIDIFY',thickness=.04,offset=0); p.append(B(tint(cl,(.16,.12,.36)),'chest','clavL','clavR',p=3)); p.append(B(tube([(.62*math.sin(q),-.62*math.cos(q)+.05,3.5) for q in [pi*(.2+1.6*i/20) for i in range(21)]],[.04]*21,6,mat='brass',ts=.5,raw=True),'chest','clavL','clavR',p=3))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.17,.14,.13,.24),1.2,tintc=C); p+=hand(b,n,'porcelain',2.5,.6,thin=.8)
    for i in range(4):
        a,c,d=b[f'ex{i}a'],b[f'ex{i}b'],b[f'ex{i}h']; p.append(B(tint(tube([a[0],a[1],c[1]],[.11,.085,.1],9,9,'velvet',1.0),C),f'ex{i}a',f'ex{i}b')); q=V(d[0]); dr=V((0,-1,-.15)).normalized(); p.append(B(prim('sph','porcelain',tuple(q+dr*.1),(.17,.26,.09),ts=.4,seg=9),f'ex{i}h'))
        for j in range(5): x=(j-2)*.045; p.append(B(tube([q+dr*.18+V((x,0,0)),q+dr*(.34-.02*abs(j-2))+V((x*1.6,0,-.03)),q+dr*.46+V((x*1.8,0,-.12))],[.024,.021,.008],5,5,'porcelain',.4),f'ex{i}h'))
    z=3.97; s=2.3
    f=blob([sph((0,-.02,z+.36),.25,(.86,.92,1.2)),sph((0,-.1,z+.18),.14,(.95,.8,.9)),caps((0,-.235,z+.38),(0,-.275,z+.28),.022,.032),caps((-.07,-.225,z+.45),(.07,-.225,z+.45),.026,.026)]+[sph((x*.095,-.17,z+.26),.06) for x in (-1,1)],.02,1300,'porcelain',.8,4); p.append(B(f,'head'))
    for x in (-1,1):
        lid=prim('sph','porcelain',(x*.088,-.212,z+.385),(.1,.06,.062),ts=.3,seg=10); p.append(B(tint(lid,(.62,.55,.66)),'head')); p.append(B(tint(tube([(x*.04,-.24,z+.375),(x*.088,-.25,z+.36),(x*.135,-.222,z+.375)],[.005,.008,.004],4,7,'velvet',.1),(.03,.02,.04)),'head'))
        p.append(B(tint(tube([(x*.045,-.246,z+.47),(x*.09,-.24,z+.495),(x*.15,-.2,z+.48)],[.004,.009,.003],4,7,'velvet',.1),(.05,.03,.05)),'head')); p.append(B(prim('ico','eye_amber',(x*.088,-.236,z+.33),(.008,.008,.05),sub=1),'head'))
    p.append(B(tint(tube([(-.045,-.225,z+.155),(0,-.24,z+.15),(.045,-.225,z+.155)],[.004,.016,.004],5,7,'velvet',.1),(.45,.06,.1)),'head'))
    hd=blob([sph((0,.1,z+.42),.4,(1,1.05,1.12)),caps((-.3,.08,z+.05),(.3,.08,z+.05),.24,.24),caps((0,.25,z+.7),(0,.55,z+.95),.26,.06)],.05,1300,'velvet',1.2,2); bm=bmesh.new(); bm.from_mesh(hd.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-.06 and z-.02<v.co.z<z+.8 and abs(v.co.x)<.31],context='VERTS'); bm.to_mesh(hd.data); bm.free(); mod(hd,'SOLIDIFY',thickness=.05,offset=-1); p.append(B(tint(hd,(.16,.12,.36)),'head','hood','chest',p=3))
    # chatelaine of keys and little snuffers
    for i in range(5): x=-.3+i*.12; p.append(B(tube([(x,-.62,2.45),(x*1.05,-.72,1.95-.12*(i%2))],[.012,.012],4,3,'brass',.3),'hips','hemF')); p.append(B(xf(tube([(.05*math.cos(t),0,.05*math.sin(t)) for t in [j*2*pi/10 for j in range(11)]],[.013]*11,4,mat='brass',ts=.2,raw=True,cap=False),(x*1.05,-.72,1.9-.12*(i%2)),(0,0,.3)),'hips','hemF')); p.append(B(prim('box','brass',(x*1.05,-.73,1.76-.12*(i%2)),(.022,.022,.2),ts=.2),'hips','hemF'))
    finish_char('matron',p,b,aod=1.0)
ALL=dict(latch=latch,tuppence=tuppence,olm=olm,ledger=ledger,brack=brack,snuffer=snuffer,drip=drip,skel=skel,proctor=lambda:armour('proctor','prov'),dunmore=lambda:armour('dunmore','dun','vis',1.9),snib=snib,grosgrain=grosgrain,moire=lambda:grosgrain(True),moth=moth,gloom=gloom,bittern=bittern,bellwether=bellwether,matron=matron)
if __name__=='__main__':
    import time
    for n in (sys.argv[1:] or ALL):
        t=time.time(); reset(); random.seed(1)
        try: ALL[n]()
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED',n)
        print(n,'%.1fs'%(time.time()-t))
