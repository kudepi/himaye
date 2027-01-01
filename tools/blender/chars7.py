# Two pairs of hands. One has been under the lake for as long as there has been a lake. The other belongs to the weather.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from chars6 import *
C7={}
def c7(f): C7[f.__name__]=f; return f
def bighand(name,skin_,c,claw,seed=1,snowy=0,cuff=0,fat=1.0): # a right hand, held up, palm towards -Y. Fingertips at about ten metres
    R=random.Random(seed); b={'root':((0,.1,-4.4),(0,.1,-2.4),None),'wr':((0,.05,-.5),(0,0,1.0),'root'),'pm':((0,0,1.0),(0,0,4.2),'wr')}; p=[]
    F=[('a',(1.62,.02,4.25),.13,(2.0,1.4,1.15),.46),('b',(.55,.0,4.6),.02,(2.25,1.6,1.25),.48),('c',(-.52,.0,4.42),-.09,(2.05,1.5,1.2),.45),('d',(-1.52,.04,3.9),-.23,(1.55,1.1,1.0),.38)]
    pts={}
    for n,(x,y,z),fan,L,r in F:
        q=V((x,y,z)); a=.10; P=[q.copy()]
        for i,l in enumerate(L): d=V((math.sin(fan)*math.cos(a),-math.sin(a),math.cos(fan)*math.cos(a))); q=q+d*l; P.append(q.copy()); a+=.17
        pts[n]=P; prev='pm'
        for i in range(3): b[f'{n}{i}']=(tuple(P[i]),tuple(P[i+1]),prev); prev=f'{n}{i}'
    t0=V((1.5,-.35,1.25)); d=V((.74,-.38,.62)).normalized(); P=[t0,t0+d*1.75]; d=V((.52,-.34,.8)).normalized(); P.append(P[-1]+d*1.45); d=V((.3,-.42,.86)).normalized(); P.append(P[-1]+d*1.15); pts['t']=P; prev='wr'
    for i in range(3): b[f't{i}']=(tuple(P[i]),tuple(P[i+1]),prev); prev=f't{i}'
    # the palm: heel, pads, a hollow to be stood in, and the bones along the back
    S=[sph((0,0,2.55),1.9,(1.0,.4,1.18)),sph((1.15,-.36,1.55),1.05,(.92,.62,1.25)),sph((-1.15,-.3,1.75),.98,(.85,.6,1.35)),sph((0,.0,.55),1.12,(1.05,.7,1.1)),caps((0,.02,.4),(0,.1,-4.4),1.02,1.42),sph((1.5,-.16,4.05),.66,(1,.8,.8)),sph((.52,-.2,4.32),.68,(1,.8,.8)),sph((-.5,-.18,4.16),.66,(1,.8,.8)),sph((-1.42,-.12,3.72),.58,(1,.8,.8)),caps((1.1,-.3,1.7),tuple(pts['t'][0]),.8,.62)]
    S+=[caps((x*.35,.42,.9),(x,.5,z),.16,.24) for x,z in((1.5,4.1),(.52,4.45),(-.5,4.28),(-1.4,3.8))]+[sph((x,.34,z),.42) for x,z in((1.6,4.25),(.55,4.6),(-.52,4.42),(-1.5,3.92))]
    pm=blob(S,.115,4600,skin_,1.5,2,noise_=.05,nf=1.4)
    def crease(v): # the lines in it. Somebody could tell you what they mean
        if v.y<.05:
            q=max(0,1-((v.x/1.25)**2+((v.z-2.75)/1.3)**2)); v.y+=.42*q
            for f in(lambda x:3.55-.16*x*x+.18*x,lambda x:2.95-.1*x*x-.25*x,lambda x:2.2+.9*max(0,1.1-x)*.6-.35*x): e=(v.z-f(v.x))/.085; v.y+=.075*math.exp(-e*e)*(1 if abs(v.x)<1.7 else 0)
        v.y+=.03*math.sin(v.z*7+math.sin(v.x*3)*2)*(1 if v.z<1.1 else .4); return v
    warp(pm,crease); pm.data.update(); p.append(TB(pm,c,'root','wr','pm',p=3))
    for n,P in pts.items():
        r={'a':.47,'b':.5,'c':.46,'d':.39,'t':.54}[n]*fat; S=[]
        for i in range(3): r0=r*(1-.13*i); r1=r*(1-.13*(i+1)); m=P[i].lerp(P[i+1],.5); S+=[caps(tuple(P[i]),tuple(m),r0*1.02,r0*.86),caps(tuple(m),tuple(P[i+1]),r0*.86,r1*1.0),sph(tuple(P[i]+V((0,.1,0))),r0*1.16,(1,.95,.8))]
        S.append(sph(tuple(P[3]-(P[3]-P[2]).normalized()*r*.35+V((0,-.06,0))),r*.66,(1,.95,1.15)))
        f=blob(S,.085,980,skin_,1.2,2,noise_=.03,nf=2.2,seed=len(n)+ord(n)); f=rough(f,.012,7,3); p.append(TB(f,c,*( [f'{n}{i}' for i in range(3)]+(['pm'] if n!='t' else ['wr'])),p=5))
        for i in(1,2): # wrinkles over the knuckles
            for k in(-1,0,1): q=P[i]+V((0,r*(.98-.1*i),.13*k)); p.append(TB(tube([tuple(q+V((-r*.62,-.12,0))),tuple(q+V((0,.05,0))),tuple(q+V((r*.62,-.12,0)))],[.03,.075,.03],5,6,skin_,.6),tuple(k_*.8 for k_ in c),f'{n}{i}',f'{n}{i-1}'))
        e=(P[3]-P[2]).normalized(); s=e.cross(V((0,1,0))).normalized(); up=s.cross(e).normalized(); up=up if up.y>0 else -up
        if claw: # and they have never been cut
            a=P[3]+up*r*.34-e*r*.5; q=tube([tuple(a),tuple(a+e*r*1.1+up*r*.16),tuple(a+e*r*2.3+up*r*.02),tuple(a+e*r*3.3-up*r*.5)],[r*.46,r*.42,r*.24,r*.02],9,14,'bone',.7,1.25,mod=lambda q_,t:1+.05*math.sin(q_*5+t*9)); p.append(TB(q,(.62,.66,.86),f'{n}2')); p.append(TB(tube([tuple(a-s*r*.5),tuple(a+up*r*.22-e*r*.1),tuple(a+s*r*.5)],[r*.14,r*.2,r*.14],6,8,skin_,.6),tuple(k_*.9 for k_ in c),f'{n}2'))
        else: a=P[3]+up*r*.42-e*r*.35; q=prim('sph','ice',tuple(a),(r*1.05,r*.34,r*1.35),tuple(e.to_track_quat('Z','Y').to_euler()),.4,seg=12); p.append(TB(q,(.95,1,1.05),f'{n}2'))
        if snowy: # what has settled on the ends of them
            for i in(1,2,3): q=P[i]+V((0,.12,.06)); sn=blob([sph(tuple(q+V((0,0,r*(.8-.12*i)))),r*.62,(1.15,1.1,.42)),sph(tuple(q+V((.12*math.sin(i*3),.12,r*(.72-.12*i)))),r*.5,(1.2,1.1,.4))],.07,150,'snow',.9,2,noise_=.02,nf=3); p.append(TB(sn,SNOW,f'{n}{min(2,i)}'))
            for k in range(5): u=R.random(); i=min(2,int(u*3)); q=P[i].lerp(P[i+1],u*3-i)+V((R.uniform(-.2,.2),-r*.7,-r*.1)); L=R.uniform(.3,1.1); p.append(TB(tube([tuple(q),tuple(q+V((0,0,-L*.5))),tuple(q+V((0,0,-L)))],[.07,.045,.004],5,3,'ice',.4),(1,1,1),f'{n}{i}'))
    if cuff: # a red one, with something very cold round it
        q=lathe([(1.55,-4.3),(1.75,-3.4),(1.85,-1.6),(1.95,-.4),(1.8,-.2),(1.4,-.3)],40,'velvet',1.4,lambda a,t,r_,z:(r_*(1+.04*math.sin(a*9+z)),z)); p.append(TB(q,(.3,.38,.86),'root','wr')); q=lathe([(2.0,-1.5),(2.12,-1.4),(2.14,-.5),(2.0,-.38)],40,'velvet',1.0); p.append(TB(q,(.95,.16,.18),'root','wr')); q=rough(tube([(2.05*math.sin(a),-1.95*math.cos(a),-.28+.08*math.sin(a*3)) for a in [k*2*pi/26 for k in range(27)]],[.5]*27,9,54,'hair',.8),.12,1.8,5); p.append(TB(q,(.95,.98,1.0),'wr','root'))
        for k in range(26): a=k*2*pi/26; L=.4+1.0*abs(math.sin(k*1.9))**2; q=V((2.3*math.sin(a),-2.2*math.cos(a),-.55)); p.append(TB(tube([tuple(q),tuple(q+V((0,0,-L*.5))),tuple(q+V((0,0,-L)))],[.09,.06,.005],5,3,'ice',.4),(1,1,1),'wr','root'))
        for i in range(3): p.append(B(prim('sph','brass',(2.08*math.sin(.5+.0*i),-2.0*math.cos(.5),-1.35+.42*i),(.34,.24,.34),ts=.3,seg=10),'wr','root'))
    finish_char(name,p,b,aod=1.3,ground=False)
@c7
def lakehand(): bighand('lakehand','handstone',(.62,.7,1.0),True,3,1)
@c7
def winterhand(): bighand('winterhand','handstone',(.72,.82,1.05),False,5,0,1,1.08)
if __name__=='__main__':
    import traceback,fnmatch
    for n,f in C7.items():
        if sys.argv[1:] and not any(fnmatch.fnmatch(n,a) for a in sys.argv[1:]): continue
        reset(); random.seed(1); R=None
        try: f()
        except Exception: traceback.print_exc(); print('FAILED',n)
