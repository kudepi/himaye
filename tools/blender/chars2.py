# Who you meet on the second half of the road.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from chars import *
def ring(r,z,rr,mat,seg=16,y=1.0,cx=0,cy=0,ts=.4,tc=None,rs=6):
    o=tube([(cx+r*math.sin(i*2*pi/seg),cy-r*y*math.cos(i*2*pi/seg),z(i*2*pi/seg) if callable(z) else z) for i in range(seg+1)],[rr]*(seg+1),rs,mat=mat,ts=ts,raw=True,cap=False); return tint(o,tc) if tc else o
def split(o,fn):
    """two objects out of one: the faces fn(center) says yes to, and the rest"""
    out=[]
    for want in (True,False):
        c=dup(o); bm=bmesh.new(); bm.from_mesh(c.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if bool(fn(f.calc_center_median()))!=want],context='FACES'); bm.to_mesh(c.data); bm.free(); out.append(c)
    bpy.data.objects.remove(o); return out
def redcap():
    b=hbones(1.14,.2,1.05,hem=.21,hemz=.28); p=[]; z=.82
    S=[sph((0,0,z+.13),.135,(1.12,1,.95)),sph((0,-.03,z+.06),.105,(1.3,1,.8)),sph((0,-.155,z+.105),.043,(1.1,1,1))]+[sph((x*.085,-.085,z+.07),.052) for x in(-1,1)]
    p.append(B(tint(blob(S,.012,900,'skin',.3,2,noise_=.004,nf=18),(1.05,.8,.74)),'head'))
    for x in(-1,1):
        p.append(B(prim('sph','eye_dark',(x*.055,-.128,z+.145),(.03,.024,.036),ts=.1,seg=8),'head')); p.append(B(prim('sph','eye_white',(x*.05,-.141,z+.153),(.009,.007,.009),ts=.1,seg=5),'head'))
        p.append(B(tint(tube([(x*.02,-.14,z+.176),(x*.06,-.15,z+.196),(x*.12,-.118,z+.17)],[.012,.02,.004],6,6,'hair',.15),(1.1,1.1,1.0)),'head'))
        p.append(B(tube([(x*.01,-.165,z+.07),(x*.07,-.17,z+.05),(x*.13,-.13,z-.01),(x*.15,-.13,z-.11)],[.016,.03,.024,.003],7,8,'moss',.25),'head'))
    p.append(B(tube([(0,-.1,z+.05),(0,-.17,z-.02),(.01,-.19,z-.16),(-.02,-.16,z-.32),(.03,-.15,z-.4)],[.09,.115,.1,.055,.006],11,10,'moss',.3,.6,mod=lambda a,t:1+.16*math.sin(a*6+t*6)*(t+.15)),'head','chest',p=3))
    # a cap that has been rained on for a hundred years: wide, flat, a bit sorry at the edges
    dr=lambda a,t,r,zz:(r*math.sin(a)*(1+.05*math.sin(a*3+1)),-r*math.cos(a)*(1+.05*math.sin(a*2)),zz-(.07+.05*math.sin(a*3+.6))*(r/.5)**2)
    p.append(B(lathe([(.49,z+.215),(.505,z+.235),(.47,z+.29),(.36,z+.35),(.2,z+.4),(.08,z+.425),(0,z+.43)],26,'capred',.8,dr),'head')); p.append(B(lathe([(.485,z+.215),(.3,z+.235),(.12,z+.2),(.1,z+.12)],26,'gill',.6,dr,face='down'),'head'))
    J=(.75,.42,.95); p.append(B(robe([(.25,.17),(.275,.26),(.29,.42),(.275,.58),(.22,.72),(.13,.82),(.1,.85)],'quilt',24,.55,8,.07,tintc=J,seed=4,noise_=.012),'hips','spine','chest','hemF','hemB','hemL','hemR')); p.append(B(tint(ring(.275,.44,.026,'cloth',18,.86),(.35,.2,.14)),'hips','spine')); p.append(B(prim('box','brass',(0,-.245,.44),(.085,.03,.075),ts=.2,bevel=.008),'hips','spine'))
    for n in 'LR': p+=sleeve(b,n,'quilt',(.078,.08,.085,.1),tintc=J,fold=.1); p+=hand(b,n,'skin',1.0,.2,tintc=(1.05,.8,.74))
    p+=legs(b,'cloth',.055,(.5,.3,.22)); p+=boots(b,s=1.0,tintc=(.32,.2,.14),L=1.35)
    zc=z+.4; cr=[lathe([(.2,zc),(.215,zc+.015),(.21,zc+.075),(.195,zc+.085)],20,'brass',.3),lathe([(.19,zc),(.185,zc+.08)],20,'brass',.3,face='in')]
    for i in range(8): a=i*pi/4; c,s=math.sin(a),-math.cos(a); cr.append(tube([(c*.205,s*.205,zc+.06),(c*.235,s*.235,zc+.15),(c*.2,s*.2,zc+.24),(c*.225,s*.225,zc+.3)],[.02,.017,.013,.004],5,7,'brass',.2)); cr.append(prim('sph','brass',(c*.236,s*.236,zc+.15),(.045,.045,.045),ts=.1,seg=7))
    cp=robe([(.44,.06),(.4,.2),(.35,.42),(.3,.6),(.24,.75),(.16,.84)],'velvet',30,.7,11,.13,seed=2,tintc=(.12,.5,.22),flat=.95); cp,_=split(cp,lambda c:c.y>-.1 or c.z>.8); bpy.data.objects.remove(_); mod(cp,'SOLIDIFY',thickness=.02,offset=-1); col=robe([(.33,.66),(.31,.74),(.22,.84),(.15,.875)],'hair',22,.5,9,.12,seed=1,tintc=(1.2,1.15,1.0))
    finish_char('redcap',p,b,{'x_burner':[B(o,'head') for o in cr],'x_cape':[B(tint(cp,(.12,.5,.22)),'chest','spine','hips','hemB','hemL','hemR'),B(col,'chest','clavL','clavR')]},aod=.35)
def lampfish():
    b={'root':((0,0,0),(0,0,.2),None),'body':((0,.4,0),(0,-.6,0),'root'),'jaw':((0,-.5,-.25),(0,-1.7,-.35),'body'),'tail1':((0,.7,0),(0,1.6,.05),'body'),'tail2':((0,1.6,.05),(0,2.5,.1),'tail1'),'tail3':((0,2.5,.1),(0,3.5,.15),'tail2'),'lure1':((0,-.7,.75),(0,-1.2,1.75),'body'),'lure2':((0,-1.2,1.75),(0,-2.1,1.55),'lure1')}
    for s,n in((1,'L'),(-1,'R')): b['fin'+n]=((s*.75,-.1,-.1),(s*1.6,.3,-.2),'body')
    S=[sph((0,-.75,.1),.92,(1.05,1.0,.85)),sph((0,0,.08),.88,(.95,1.1,.95)),caps((0,.4,.08),(0,1.7,.06),.74,.42),caps((0,1.7,.06),(0,2.7,.1),.4,.17),sph((0,-1.3,.12),.62,(1.2,.9,.62))]+[sph((x*.52,-1.05,.52),.27) for x in(-1,1)]
    bd=blob(S,.055,3000,'toad',1.3,2,noise_=.035,nf=3.2); a,c=split(bd,lambda q:q.z<-.12+.1*math.sin(q.y*5)); p=[B(tint(a,(.95,1.1,.7)),'body','tail1','tail2','tail3',p=5),B(tint(c,(.18,.62,.6)),'body','tail1','tail2','tail3',p=5)]
    jw=blob([caps((-.55,-1.05,-.4),(-.2,-1.72,-.34),.2,.16),caps((.55,-1.05,-.4),(.2,-1.72,-.34),.2,.16),caps((-.2,-1.72,-.34),(.2,-1.72,-.34),.16,.16),sph((0,-1.05,-.5),.5,(1.1,1,.4))],.045,900,'toad',1.1,2,noise_=.02,nf=4); p.append(B(tint(jw,(.55,.85,.62)),'jaw'))
    for x in(-1,1):
        p.append(B(prim('sph','eye_white',(x*.6,-1.2,.58),(.34,.3,.36),ts=.3,seg=14),'body')); p.append(B(prim('sph','eye_dark',(x*.66,-1.31,.55),(.17,.14,.2),ts=.2,seg=10),'body')); lid=prim('sph','toad',(x*.6,-1.19,.63),(.4,.37,.36),(-.25,0,0),ts=.6,seg=14); k,_=split(lid,lambda q:q.z>.66); bpy.data.objects.remove(_); p.append(B(tint(k,(.15,.5,.5)),'body'))
        for i in range(6): t=i/5; p.append(B(tint(prim('cyl','bone',(x*(.62-.42*t),-1.02-.74*t,-.2),(.07,.07,.24+.1*math.sin(i*2)),(.12,0,0),.2,seg=6,r2=.03),(1.05,1,.85)),'jaw'))
        for i in range(5): t=i/4; p.append(B(tint(prim('cyl','bone',(x*(.6-.42*t),-1.2-.6*t,-.1),(.06,.06,.22),(pi,0,0),.2,seg=6,r2=.03),(1.05,1,.85)),'body'))
        fn=mk('f',[(x*.7,-.25,-.05),(x*.75,.25,-.15),(x*1.3,.75,-.3),(x*1.7,.5,-.3),(x*1.75,.1,-.25),(x*1.4,-.2,-.15)],[(0,1,2,3,4,5)],'wing'); boxuv(fn,1.2); mod(fn,'SOLIDIFY',thickness=.05); p.append(B(tint(fn,(.25,.75,.7)),'fin'+('L' if x>0 else 'R')))
    for pts,bn in (([(0,.1,.75),(0,.45,1.45),(0,.9,1.3),(0,1.3,1.35),(0,1.6,.45)],'body'),([(0,2.6,.05),(0,3.5,1.1),(0,3.3,.3),(0,3.6,-.7),(0,2.6,-.05)],'tail3')):
        f=mk('f',pts,[tuple(range(len(pts)))],'wing'); boxuv(f,1.4); mod(f,'SOLIDIFY',thickness=.06,offset=0); p.append(B(tint(f,(.22,.7,.68)),bn))
    p.append(B(tint(tube([(0,-.7,.8),(0,-.85,1.5),(0,-1.35,1.95),(0,-1.95,1.85),(0,-2.15,1.62)],[.11,.075,.055,.04,.03],7,14,'toad',.6),(.18,.6,.58)),'lure1','lure2')); L=(0,-2.16,1.34)
    p.append(B(prim('sph','glow_amber',L,(.3,.3,.36),ts=.3,seg=12),'lure2'))
    for i in range(6): a=i*pi/3; p.append(B(tube([(L[0],L[1],L[2]+.28),(L[0]+.21*math.sin(a),L[1]+.21*math.cos(a),L[2]),(L[0],L[1],L[2]-.26)],[.016]*3,4,8,'brass',.2),'lure2'))
    p.append(B(lathe([(.14,L[2]+.18),(.1,L[2]+.28),(.03,L[2]+.32)],10,'brass',.3),'lure2')); xf(p[-1],(0,L[1],0))
    ex={}
    for i,(at,bn,rz) in enumerate((((.45,-1.72,-.18),'jaw',0),((-.35,.35,.98),'body',1.2),((.2,1.75,.5),'tail1',2.2))):
        k=tube([(0,0,-.32),(.02,.12,-.4),(.0,.28,-.28),(0,.28,.0),(0,.26,.42)],[.012,.035,.045,.04,.035],6,16,'iron',.3); k2=ring(.07,0,.02,'iron',10); xf(k2,(0,.26,.5),(0,pi/2,0)); ln=tube([(0,.26,.55),(.15,.5,.9),(.5,.6,.75),(.8,.4,.3)],[.012]*4,4,14,'cloth',.4); ex[f'x_hook{i+1}']=[B(xf(q,at,(0,0,rz)),bn) for q in (k,k2,tint(ln,(.9,.85,.7)))]
    finish_char('lampfish',p,b,ex,aod=.9,ground=False)
def cat():
    b={'root':((0,0,0),(0,0,.2),None),'hips':((0,.72,1.15),(0,.2,1.2),'root'),'chest':((0,.2,1.2),(0,-.5,1.22),'hips'),'neck':((0,-.5,1.3),(0,-.82,1.55),'chest'),'head':((0,-.82,1.55),(0,-1.25,1.62),'neck'),'jaw':((0,-.98,1.5),(0,-1.24,1.46),'head'),'tail1':((0,.85,1.25),(0,1.25,1.3),'hips'),'tail2':((0,1.25,1.3),(0,1.62,1.45),'tail1'),'tail3':((0,1.62,1.45),(0,1.86,1.75),'tail2'),'tail4':((0,1.86,1.75),(0,1.9,2.1),'tail3')}
    for s,n in((1,'L'),(-1,'R')): b['ear'+n]=((s*.16,-.92,1.86),(s*.24,-.88,2.12),'head'); b['arm'+n]=((s*.2,-.48,1.08),(s*.2,-.46,.58),'chest'); b['fore'+n]=((s*.2,-.46,.58),(s*.2,-.5,.1),'arm'+n); b['hand'+n]=((s*.2,-.5,.1),(s*.2,-.72,.04),'fore'+n); b['leg'+n]=((s*.22,.72,1.05),(s*.25,.46,.62),'hips'); b['shin'+n]=((s*.25,.46,.62),(s*.25,.86,.3),'leg'+n); b['foot'+n]=((s*.25,.86,.3),(s*.25,.62,.03),'shin'+n)
    S=[caps((0,.62,1.14),(0,.1,1.12),.38,.36),caps((0,.1,1.12),(0,-.42,1.18),.36,.37),caps((0,-.42,1.25),(0,-.85,1.6),.32,.25),sph((0,-.98,1.66),.31,(1.08,.95,.92)),sph((0,-1.2,1.56),.14,(1.3,.9,.8))]
    for s in(-1,1): S+=[caps((s*.2,-.46,1.08),(s*.2,-.46,.58),.18,.105),caps((s*.2,-.46,.58),(s*.2,-.5,.12),.105,.085),sph((s*.2,-.62,.075),.115,(1,1.35,.65)),caps((s*.2,.66,1.02),(s*.25,.46,.62),.28,.15),caps((s*.25,.46,.62),(s*.25,.84,.3),.13,.085),caps((s*.25,.84,.3),(s*.25,.76,.1),.08,.08),sph((s*.25,.64,.075),.115,(1,1.4,.65)),caps((s*.18,-.95,1.84),(s*.25,-.9,2.08),.09,.025)]
    S+=[caps((0,.8,1.25),(0,1.25,1.3),.12,.1),caps((0,1.25,1.3),(0,1.62,1.45),.1,.095),caps((0,1.62,1.45),(0,1.86,1.75),.095,.09),caps((0,1.86,1.75),(0,1.9,2.06),.09,.07)]
    bd=blob(S,.035,4200,'hair',.55,2,noise_=.014,nf=7); st=lambda q:(q.z>.95+.1*math.sin(q.x*9) and math.sin(q.y*11+abs(q.x)*4+math.sin(q.z*5))>.35 and q.y>-.7) or (q.y<-.7 and q.z>1.76 and math.sin(q.x*26)>.35) or (q.z<.95 and q.z>.2 and math.sin(q.z*19)>.55 and q.y<.4)
    a,c=split(bd,st); w,c=split(c,lambda q:(q.z<.16) or (q.y<-1.12 and q.z<1.62) or (q.y<-.6 and q.z<1.35 and q.z>.9 and abs(q.x)<.2) or q.y>1.8 and q.z>1.95); BN=['hips','chest','neck','head','tail1','tail2','tail3','tail4','earL','earR']+[k+n for k in('arm','fore','hand','leg','shin','foot') for n in 'LR']
    p=[B(tint(a,(.72,.26,.08)),*BN,p=6),B(tint(c,(1.35,.62,.22)),*BN,p=6),B(tint(w,(1.5,1.4,1.25)),*BN,p=6)]
    jw=blob([sph((0,-1.13,1.47),.1,(1.25,1.2,.5))],.02,160,'hair',.3,1); p.append(B(tint(jw,(1.5,1.4,1.25)),'jaw')); p.append(B(tint(prim('sph','skin',(0,-1.335,1.6),(.085,.05,.055),ts=.1,seg=8),(1.3,.6,.6)),'head'))
    for s in(-1,1):
        p.append(B(prim('sph','eye_green',(s*.145,-1.2,1.73),(.15,.09,.14),(0,0,s*.35),ts=.2,seg=12),'head')); p.append(B(prim('sph','eye_dark',(s*.152,-1.242,1.73),(.036,.03,.115),(0,0,s*.35),ts=.1,seg=8),'head'))
        for i in range(3): p.append(B(tint(tube([(s*.1,-1.3,1.55-.03*i),(s*.4,-1.36,1.58-.08*i),(s*.66,-1.28,1.55-.13*i)],[.006,.005,.001],3,6,'hair',.2),(1.7,1.7,1.7)),'head'))
        p.append(B(tint(prim('sph','skin',(s*.215,-.955,1.95),(.07,.02,.16),(-.15,s*.28,0),ts=.1,seg=6),(1.2,.6,.55)),'ear'+('L' if s>0 else 'R')))
    finish_char('cat',p,b,aod=.8)
def horn(R=.5,L=.8,r0=.05,mat='brass',seg=24,pet=8,ts=.6,inn=(.6,.1,.08)):
    """a morning-glory horn, throat at the origin, mouth along -Y"""
    pr=[(r0,0),(r0*1.25,L*.25),(r0*1.9,L*.5),(R*.36,L*.7),(R*.6,L*.86),(R*.86,L*.97),(R,L)]; m=lambda a,t,r,z:(r*math.sin(a)*(1+.07*t**3*math.cos(a*pet)),-(z-.12*R*t**4*abs(math.sin(a*pet/2))),r*math.cos(a)*(1+.07*t**3*math.cos(a*pet)))
    o=lathe(pr,seg,mat,ts,m); i=lathe([(q*.96,z+.012*R) for q,z in pr[1:]],seg,'copper',ts,m); 
    # which way is out: away from the axis
    for q,sg in((o,1),(i,-1)):
        q.data.update(); k=sum(f.area*(f.normal.x*f.center.x+f.normal.z*f.center.z) for f in q.data.polygons)
        if k*sg<0: flip(q)
    e=tube([(R*math.sin(a)*(1+.07*math.cos(a*pet)),-(L-.12*R*abs(math.sin(a*pet/2))),R*math.cos(a)*(1+.07*math.cos(a*pet))) for a in [j*2*pi/(seg*2) for j in range(seg*2+1)]],[.022*R+.006]*(seg*2+1),5,mat=mat,ts=.3,raw=True,cap=False)
    return [o,tint(i,inn),e]
def abbot():
    b=hbones(1.92,.2,1.08,hem=.26,hemz=.1,extra={'horn':((0,-.02,1.78),(0,-.55,2.2),'head')}); C=(.24,.1,.42)
    p=[B(robe([(.34,.03),(.32,.2),(.27,.55),(.225,.95),(.215,1.2),(.2,1.42),(.12,1.56),(.075,1.62)],'velvet',30,.75,9,.12,tintc=C,seed=7),'hips','spine','chest','neck','hemF','hemB','hemL','hemR')]
    p.append(B(robe([(.33,1.2),(.31,1.32),(.24,1.47),(.12,1.6),(.09,1.64)],'velvet',24,.6,8,.1,tintc=(.5,.12,.2),seed=3),'chest','clavL','clavR','neck'))
    p.append(B(tube([(0,0,1.55),(0,.02,1.7),(0,-.01,1.84),(0,-.08,1.93)],[.07,.058,.052,.05],10,9,'brass',.4),'neck','head','horn')); p.append(B(prim('box','planks',(0,.03,1.72),(.2,.18,.2),ts=.4,bevel=.015),'head')); p.append(B(tube([(.1,.03,1.72),(.19,.03,1.72),(.2,.03,1.62),(.26,.03,1.62)],[.013]*4,5,10,'brass',.2),'head'))
    for o in horn(.46,.72,.05): p.append(B(xf(o,(0,-.07,1.92),(-.62,0,0)),'horn'))
    for n in 'LR': p+=sleeve(b,n,'velvet',(.095,.1,.11,.19),tintc=C,fold=.12); p+=hand(b,n,'bone',1.15,.2,thin=.8)
    p.append(B(ring(.19,lambda a:1.38-.17*(.5+.5*math.cos(a)),.014,'brass',24,.98),'chest')); d=prim('cyl','velvet',(0,-.235,1.12),(.27,.27,.018),(pi/2,0,0),ts=.3,seg=24); p.append(B(tint(d,(.06,.05,.08)),'chest','spine')); p.append(B(tint(prim('cyl','paper',(0,-.247,1.12),(.1,.1,.01),(pi/2,0,0),ts=.3,seg=16),(1,.5,.15)),'chest','spine'))
    p.append(B(tube([(.23*math.sin(a),-.2*math.cos(a),1.0) for a in [i*2*pi/16 for i in range(17)]],[.018]*17,6,mat='straw',ts=.3,raw=True,cap=False),'hips','spine')); p+=boots(b); finish_char('abbot',p,b,aod=.5)
def howl():
    b={'root':((0,0,0),(0,0,.2),None),'body':((0,0,.3),(0,0,1.6),'root'),'disc':((0,.05,2.42),(0,.05,2.6),'body'),'neck1':((0,.55,2.2),(0,.75,3.1),'body'),'neck2':((0,.75,3.1),(0,.25,3.9),'neck1'),'head':((0,.25,3.9),(0,-.9,4.1),'neck2')}
    for s,n in((1,'L'),(-1,'R')): b['arm'+n]=((s*.95,.2,1.8),(s*1.6,.1,2.3),'body'); b['fore'+n]=((s*1.6,.1,2.3),(s*1.8,-.5,2.1),'arm'+n)
    D=(.55,.32,.3); p=[prim('box','planks',(0,0,1.25),(1.9,1.35,1.8),ts=1.1,bevel=.05),prim('box','beam',(0,0,.3),(2.1,1.55,.22),ts=.9,bevel=.04),prim('box','beam',(0,0,2.2),(2.1,1.55,.2),ts=.9,bevel=.04)]
    for o in p: tint(o,D)
    g=prim('box','tapestry',(0,-.69,1.25),(1.35,.04,1.2),ts=.8); p.append(tint(g,(.9,.35,.3)))
    for i in range(7): x=(i-3)*.21; p.append(tint(tube([(x,-.72,.66),(x*.8,-.78,1.25),(x,-.72,1.84)],[.03,.04,.03],5,7,'beam',.4),(.8,.5,.4)))
    for s in(-1,1):
        p+=[prim('sph','eye_red',(s*.76,-.72,1.95),(.16,.12,.16),ts=.2,seg=10),ring(.1,0,.022,'brass',12)]; xf(p[-1],(s*.76,-.74,1.95),(pi/2,0,0))
        for y in(-1,1): p.append(tint(blob([caps((s*.85,y*.55,.28),(s*1.0,y*.68,.12),.14,.1)]+[caps((s*1.0,y*.68,.1),(s*(1.0+.18*math.cos(k)),y*.68+.2*math.sin(k)*y,.05),.07,.02) for k in(-.6,.2,1.0)],.03,300,'brass',.4,1),(.9,.75,.6)))
    for o in p: B(o,'body')
    p.append(B(tint(prim('cyl','velvet',(0,.05,2.36),(1.3,1.3,.05),ts=.6,seg=32),(.05,.05,.08)),'disc')); p.append(B(tint(prim('cyl','paper',(0,.05,2.39),(.42,.42,.03),ts=.5,seg=20),(1,.35,.1)),'disc'))
    p.append(B(tube([(0,.6,2.2),(0,.82,2.8),(0,.8,3.4),(0,.5,3.85),(0,.2,3.95)],[.2,.16,.13,.12,.12],10,16,'brass',.6),'neck1','neck2','head'))
    for o in horn(1.35,1.5,.12,ts=1.2): p.append(B(xf(o,(0,.25,3.95),(-.08,0,0)),'head'))
    for s,n in((1,'L'),(-1,'R')):
        p.append(B(tube([(s*.95,.2,1.75),(s*1.35,.25,1.95),(s*1.65,.1,2.35),(s*1.8,-.25,2.2)],[.1,.08,.07,.06],8,12,'brass',.5),'arm'+n,'fore'+n))
        for o in horn(.62,.8,.06,ts=.8): p.append(B(xf(o,(s*1.8,-.2,2.2),(-.05,0,s*.25)),'fore'+n))
    finish_char('howl',p,b,aod=1.0)
def hart():
    b=hbones(2.45,.19,1.18,hem=.22,hemz=.06); z=2.12; F=(.42,.34,.32); p=[]
    p.append(B(robe([(.46,.02),(.42,.3),(.33,.8),(.27,1.3),(.27,1.65),(.24,1.9),(.13,2.05),(.1,2.1)],'moss',32,.9,9,.14,tintc=(.75,.95,.9),seed=9,noise_=.03),'hips','spine','chest','neck','hemF','hemB','hemL','hemR'))
    p.append(B(robe([(.44,1.45),(.42,1.62),(.33,1.86),(.18,2.03),(.12,2.1)],'leaf',28,.6,11,.18,tintc=(.6,.8,1.0),seed=2,noise_=.03),'chest','clavL','clavR','neck'))
    S=[sph((0,.0,z+.2),.135,(.95,1.15,1.1)),caps((0,-.08,z+.17),(0,-.38,z+.04),.095,.058),sph((0,-.42,z+.035),.052,(1.2,.8,.9)),caps((0,.05,z+.12),(0,.06,z-.1),.1,.12)]+[caps((x*.1,.03,z+.24),(x*.3,.08,z+.3),.045,.02) for x in(-1,1)]
    p.append(B(tint(blob(S,.013,1300,'hair',.25,2,noise_=.004,nf=16),F),'head','neck')); p.append(B(tint(prim('sph','velvet',(0,-.465,z+.05),(.075,.04,.05),ts=.1,seg=8),(.06,.05,.07)),'head'))
    for x in(-1,1):
        p.append(B(prim('sph','eye_blue',(x*.093,-.135,z+.215),(.034,.04,.042),ts=.1,seg=8),'head'))
        A=[(x*.07,.02,z+.3),(x*.2,.1,z+.55),(x*.42,.12,z+.78),(x*.5,.02,z+1.08),(x*.4,-.08,z+1.3)]; p.append(B(tube(A,[.038,.034,.029,.022,.006],7,18,'bone',.3,mod=lambda a,t:1+.1*math.sin(a*3+t*30)),'head'))
        for a,c,e in(((x*.13,.055,z+.42),(x*.16,-.12,z+.56),(x*.12,-.24,z+.76)),((x*.32,.12,z+.68),(x*.5,.22,z+.78),(x*.68,.2,z+.95)),((x*.47,.06,z+.95),(x*.62,.02,z+1.08),(x*.7,-.06,z+1.26))):
            p.append(B(tube([a,c,e],[.024,.019,.004],6,9,'bone',.3),'head'))
        for q in((x*.13,-.2,z+.7),(x*.62,.21,z+.89),(x*.41,.12,z+.77)):
            p+=[B(tube([q,(q[0],q[1],q[2]-.2)],[.004,.004],3,2,'iron',.2),'head'),B(prim('sph','glow_blue',(q[0],q[1],q[2]-.25),(.062,.062,.08),ts=.1,seg=8),'head'),B(lathe([(.045,q[2]-.215),(.02,q[2]-.195),(0,q[2]-.19)],8,'brass',.1),'head')]; xf(p[-1],(q[0],q[1],0))
    for n in 'LR': p+=sleeve(b,n,'moss',(.1,.1,.105,.16),tintc=(.75,.95,.9),fold=.14); p+=hand(b,n,'bark',1.55,.25,claw=.5,thin=.75,tintc=(.5,.45,.5))
    finish_char('hart',p,b,aod=.6)
def weathercock():
    b={'root':((0,0,0),(0,0,.2),None),'body':((0,0,2.0),(0,0,2.7),'root'),'neck':((0,-.5,2.75),(0,-.85,3.45),'body'),'head':((0,-.85,3.45),(0,-1.25,3.65),'neck'),'jaw':((0,-1.0,3.5),(0,-1.4,3.44),'head'),'tail':((0,.7,2.6),(0,1.6,3.4),'body')}
    for s,n in((1,'L'),(-1,'R')): b['wing'+n]=((s*.22,-.2,2.7),(s*.35,.75,2.6),'body')
    fl=lambda o:xf(o,(0,0,0),(0,0,0),(.42,1,1)); R=(.95,.55,.38); p=[]
    p.append(B(tint(fl(blob([sph((0,0,2.45),.72,(1,1.15,.85)),caps((0,-.4,2.65),(0,-.8,3.35),.45,.24),caps((0,.4,2.5),(0,.95,2.75),.45,.25)],.05,1300,'copper',1.0,2,noise_=.02,nf=4)),R),'body','neck','tail',p=5)); p.append(B(tint(fl(blob([sph((0,-.92,3.55),.29,(1,1.05,.95))],.03,420,'copper',.6,1)),R),'head'))
    p.append(B(tint(fl(tube([(0,-1.1,3.58),(0,-1.32,3.56),(0,-1.55,3.46)],[.15,.1,.005],7,6,'brass',.4)),(1,.8,.5)),'head')); p.append(B(tint(fl(tube([(0,-1.08,3.46),(0,-1.28,3.42),(0,-1.42,3.4)],[.09,.05,.005],7,5,'brass',.4)),(1,.8,.5)),'jaw'))
    for i in range(5): t=i/4; p.append(B(tint(fl(tube([(0,-1.12+.42*t,3.72+.08*math.sin(t*3)),(0,-1.1+.5*t,3.95+.12*math.sin(t*3)),(0,-1.0+.56*t,4.08+.1*math.sin(t*3))],[.12,.09,.02],7,6,'capred',.5)),(1.1,.5,.4)),'head'))
    for q in(-1.08,-.95): p.append(B(tint(fl(caps((0,q,3.33),(0,q-.02,3.12),.05,.1)),(1,.4,.3)),'head')); p[-1].data.materials.clear(); p[-1].data.materials.append(material('capred')); boxuv(p[-1],.4)
    for s in(-1,1): p.append(B(prim('sph','eye_amber',(s*.125,-1.02,3.62),(.05,.1,.1),ts=.1,seg=8),'head'))
    for i in range(6): a=.15+i*.26; ln=1.75-.16*abs(i-2.5); p.append(B(tint(fl(tube([(0,.75,2.7),(0,.75+math.cos(a)*ln*.6,2.7+math.sin(a)*ln*.75),(0,.75+math.cos(a)*ln*1.05-.1*i,2.7+math.sin(a)*ln*1.0)],[.13,.19,.03],7,9,'copper',.7)),(R[0]*(.8+.08*i),R[1]*(.8+.08*i),R[2])),'tail'))
    for s,n in((1,'L'),(-1,'R')):
        for i in range(4): p.append(B(tint(tube([(s*.3,-.25,2.75-.13*i),(s*.37,.25,2.62-.15*i),(s*.36,.85-.1*i,2.62-.17*i)],[.09,.14,.02],6,8,'iron',.6,.45),(.8,.62,.55)),'wing'+n))
    p.append(B(tube([(0,0,0),(0,0,1.0),(0,0,2.0)],[.1,.085,.08],9,6,'iron',.6),'root')); p.append(B(lathe([(.5,0),(.52,.12),(.3,.22),(.13,.5)],14,'iron',.6),'root')); p.append(B(prim('sph','brass',(0,0,1.15),(.42,.42,.42),ts=.5,seg=14),'root'))
    for a,L in((0,1.5),(pi/2,1.5)): p.append(B(tube([(-L*math.cos(a),-L*math.sin(a),1.15),(L*math.cos(a),L*math.sin(a),1.15)],[.04,.04],6,2,'iron',.5),'root'))
    p.append(B(tint(tube([(0,1.7,1.72),(0,-1.9,1.72)],[.05,.05],6,2,'iron',.5),(.9,.7,.6)),'body')); ar=mk('ar',[(0,-2.5,1.72),(0,-1.8,2.05),(0,-1.8,1.39)],[(0,1,2)],'copper'); boxuv(ar,.6); mod(ar,'SOLIDIFY',thickness=.08,offset=0); p.append(B(tint(ar,R),'body')); ft=mk('ft',[(0,1.3,1.72),(0,1.75,2.1),(0,2.2,2.1),(0,1.8,1.72),(0,2.2,1.34),(0,1.75,1.34)],[(0,1,2,3),(0,3,4,5)],'copper'); boxuv(ft,.6); mod(ft,'SOLIDIFY',thickness=.07,offset=0); p.append(B(tint(ft,R),'body'))
    p.append(B(fl(tube([(0,0,1.7),(0,0,2.1)],[.16,.2],8,3,'copper',.5)),'body')); finish_char('weathercock',p,b,aod=.8)
def sunface():
    b={'root':((0,0,0),(0,0,.2),None),'face':((0,0,0),(0,-1,0),'root'),'jaw':((0,-.9,-.25),(0,-1.55,-.55),'face'),'petA':((0,.2,0),(0,.5,0),'root'),'petB':((0,.35,0),(0,.7,0),'root')}
    for s,n in((1,'L'),(-1,'R')): b['lid'+n]=((s*.55,-1.0,.3),(s*.55,-1.6,.3),'face'); b['low'+n]=((s*.55,-1.0,.25),(s*.55,-1.6,.2),'face'); b['brow'+n]=((s*.3,-1.3,.68),(s*.9,-1.15,.75),'face'); b['eye'+n]=((s*.55,-1.0,.27),(s*.55,-1.5,.27),'face')
    O=(1.5,.72,.2); S=[sph((0,0,0),1.5,(1.04,.9,1)),sph((0,-1.28,-.02),.24,(1,1,1.1)),caps((0,-1.2,.45),(0,-1.36,.05),.14,.2),sph((0,-.98,-.92),.4,(1.2,.9,.8))]+[sph((x*.82,-.88,-.3),.42) for x in(-1,1)]+[caps((x*.24,-1.25,.62),(x*.95,-1.02,.66),.13,.1) for x in(-1,1)]
    fc=blob(S,.06,3400,'wax',1.1,2,noise_=.012,nf=5); p=[B(tint(fc,O),'face')]
    for x,n in((1,'L'),(-1,'R')):
        c=(x*.55,-1.04,.27); p.append(B(prim('sph','eye_white',c,(.5,.5,.46),ts=.4,seg=16),'face')); p.append(B(prim('sph','eye_dark',(c[0]*.98,c[1]-.2,c[2]-.02),(.2,.16,.22),ts=.2,seg=12),'eye'+n))
        up=prim('sph','wax',c,(.6,.6,.56),ts=.7,seg=18); u,_=split(up,lambda q:q.z>c[2]+.0); bpy.data.objects.remove(_); p.append(B(tint(u,(1.25,.55,.14)),'lid'+n)); lo=prim('sph','wax',c,(.58,.58,.54),ts=.7,seg=18); l,_=split(lo,lambda q:q.z<c[2]-.13); bpy.data.objects.remove(_); p.append(B(tint(l,(1.3,.58,.15)),'low'+n))
        p.append(B(tint(tube([(x*.28,-1.42,.62),(x*.6,-1.36,.78),(x*1.0,-1.08,.7)],[.05,.075,.02],7,9,'hair',.4),(1.6,.9,.3)),'brow'+n))
    lp=[tube([(-.42,-1.24,-.5),(-.2,-1.4,-.47),(0,-1.4,-.51),(.2,-1.4,-.47),(.42,-1.24,-.5)],[.02,.075,.07,.075,.02],8,14,'wax',.4),tube([(-.4,-1.24,-.54),(-.18,-1.38,-.61),(.18,-1.38,-.61),(.4,-1.24,-.54)],[.02,.08,.08,.02],8,12,'wax',.4)]; p.append(B(tint(lp[0],(1.3,.42,.12)),'face')); p.append(B(tint(lp[1],(1.3,.42,.12)),'jaw'))
    # she is a marigold: petals, two rows, none of them quite the same
    def petal(R,w,L,a,y,k,seed):
        r=random.Random(seed); L*=r.uniform(.86,1.14); vs=[];n=5
        for j in range(n+1):
            t=j/n; hw=w*(.62+1.0*t-.95*t**3)*(1 if j<n else .55); rr=R+L*t; yy=y+.22*math.sin(t*2.6)*k-.12*t*t
            for i in(-1,0,1): vs.append((i*hw,yy+(.09 if i==0 else 0)*(1-t*.5)+(.05*math.sin(a*7+j)),rr+(.05*L if i==0 and j==n else 0)))
        f=[]
        for j in range(n):
            for i in(0,1): q=j*3+i; f.append((q,q+1,q+4,q+3))
        o=mk('pt',vs,f,'wax'); boxuv(o,.9); mod(o,'SOLIDIFY',thickness=.05,offset=0); return xf(o,(0,0,0),(0,a,0))
    for i in range(18): p.append(B(tint(petal(1.3,.3,.95,i*2*pi/18,.15,1,i),(1.7,.78+.1*(i%3),.14)),'petA'))
    for i in range(18): p.append(B(tint(petal(1.25,.34,1.5,(i+.5)*2*pi/18,.42,-1,50+i),(1.6,.5+.08*(i%2),.08)),'petB'))
    finish_char('sunface',p,b,aod=1.0,ground=False)
ALL2=dict(redcap=redcap,lampfish=lampfish,cat=cat,abbot=abbot,howl=howl,hart=hart,weathercock=weathercock,sunface=sunface)
if __name__=='__main__':
    import time
    for n in (sys.argv[1:] or ALL2):
        t=time.time(); reset(); random.seed(1)
        try: ALL2[n]()
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED',n)
        print(n,'%.1fs'%(time.time()-t))
