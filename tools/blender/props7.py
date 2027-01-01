# Snow, part two: the village, the way down, the lake, and the place where it is warm.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props6 import *
P7={}
def p7(**o):
    def d(f): P7[f.__name__]=(f,o); return f
    return d
FT=(.85,.88,1.0); LOG=(.7,.5,.44)
def snowtop(pts,r,seed=0,ts=.8,fl=.75,n=None): return T(rough(tube(pts,r,9,n or max(8,len(pts)*4),'snow',ts,fl),(r[0] if hasattr(r,'__len__') else r)*.16,3.2,seed),*SNOW)
# ---------------------------------------------------------------- the village
@p7(aod=.9,floor=.32,rays=26)
def ds_fountain(): # it was in the middle of something. So was the toad
    o=[T(lathe([(2.3,-.05),(2.3,.12),(2.05,.14),(2.05,.2)],40,'flag',1.0),*FT),T(lathe([(1.9,.1),(1.95,.2),(1.86,.3),(1.88,.62),(2.0,.7),(2.0,.8),(1.72,.82),(1.68,.6),(1.66,.3)],44,'wall',.9,lambda a,t,r,z:(r*(1+.012*math.sin(a*8)),z)),*FT),T(cyl('ice',(0,0,.56),(3.4,3.4,.06),ts=1.1,seg=40),1,1,1)]
    o+=[T(lathe([(.5,.3),(.42,.5),(.26,.8),(.24,1.3),(.34,1.44),(.9,1.62),(1.0,1.74),(.96,1.8),(.6,1.7),(.2,1.66),(0,1.66)],34,'wall',.8,lambda a,t,r,z:(r*(1+.02*math.sin(a*8)),z)),*FT),T(cyl('ice',(0,0,1.73),(1.72,1.72,.05),ts=.8,seg=30),1,1,1)]
    # on top: a stone toad with a coin in its mouth, blowing a trumpet of water that has stopped
    td=blob([sph((0,.05,2.02),.3,(1.15,1.05,.85)),sph((0,-.17,2.2),.21,(1.2,.95,.8)),sph((.13,-.22,2.34),.07),sph((-.13,-.22,2.34),.07),caps((.26,-.1,1.98),(.32,-.32,1.78),.09,.07),caps((-.26,-.1,1.98),(-.32,-.32,1.78),.09,.07),caps((.25,.2,1.95),(.36,.0,1.8),.11,.08),caps((-.25,.2,1.95),(-.36,.0,1.8),.11,.08)],.026,1200,'handstone',.5,2,noise_=.012,nf=8); o.append(T(td,.8,.85,1))
    r=random.Random(5)
    for i in range(9): # jets, caught going up and over
        a=i*2*pi/9+.2; R_=1.25+.18*math.sin(i*2.2); h=2.55+.18*math.cos(i*1.7); s,c=math.sin(a),math.cos(a); o.append(T(tube([(.1*s,-.3-.1*c+.1,2.2),(.42*s,.42*c-.2,h),(R_*.8*s,R_*.8*c-.08,h-.35),(R_*s,R_*c,1.0),(R_*1.02*s,R_*1.02*c,.55)],[.03,.045,.055,.07,.13],7,22,'ice',.4,mod=lambda q,t:1+.22*math.sin(t*26+q*2+i)),1,1,1))
        for k in range(3): t=.45+.16*k; q=V((R_*(.6+.14*k)*s,R_*(.6+.14*k)*c-.1,h-.1-.5*k)); o.append(ice_(q,q+V((0,0,-.25-.15*r.random())),.028,seg=4,n=3))
    for i in range(26): a=i*2*pi/26; L=.12+.4*abs(math.sin(i*1.4)); o.append(ice_((.96*math.sin(a),.96*math.cos(a),1.72),(.97*math.sin(a),.97*math.cos(a),1.72-L),.026+L*.03,seg=5,n=4))
    o+=[snowtop([(1.87*math.sin(a),1.87*math.cos(a),.84) for a in [i*pi/16 for i in range(33)]],.15,3),snowtop([(.92*math.sin(a),.92*math.cos(a),1.84) for a in [i*pi/12 for i in range(25)]],.1,5),T(blob([sph((0,.1,2.3),.2,(1.1,1,.35)),sph((0,-.17,2.4),.15,(1.2,.9,.4))],.024,220,'snow',.5,1),*SNOW)]; return o
@p7(aod=.7,floor=.5,cut=0)
def ds_wall1(): # a fort. It took all day, and it has got a password. Three metres, front is -Y
    r=random.Random(7); o=[]
    for j in range(4):
        n=6-(j==3)*0
        for i in range(n):
            if j==3 and i%2: continue
            x=-1.5+.5*(i+.5)+(.25 if j%2 and j<3 else 0)*(1 if i<n-1 else 0); w=.52 if not(j%2 and i==n-1) else .3
            q=box('snow',(x+r.uniform(-.02,.02),r.uniform(-.03,.03),.17+.31*j),(w,.52-.05*j,.33),(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(-.04,.04)),ts=.9,bv=.05); tess(q,.24); rough(q,.018,5,i+j*7); o.append(T(q,*[k*(1-.05*((i+j)%2)) for k in SNOW]))
    o.append(drift([(-1.1,-.3,.6,.4,.2),(0,-.34,.8,.42,.24),(1.1,-.28,.6,.42,.18),(.2,.32,1.3,.4,.2)],.06,420,.03,.9,3)); return o
@p7(aod=.4,floor=.4,cut=0)
def ds_ammo(): return [xf(q,(x,y,z),(x*7,y*9,0)) for x,y,z in ((0,0,.1),(.21,.03,.1),(.1,.2,.1),(.11,.07,.27),(-.2,.05,.1),(-.1,.22,.1),(-.05,.1,.27),(.32,.2,.1)) for q in [T(rough(prim('ico','snow',(0,0,0),(.22,.22,.21),sub=2,ts=.4),.008,14,int(x*30)),*SNOW)]]
@p7(aod=.5,floor=.35,cut=0)
def ds_flag(): # somebody's best petticoat
    o=[T(tube([(0,0,-.3),(.02,0,1.4),(0,0,2.9)],[.04,.034,.024],8,8,'beam',.4),*OAK),prim('sph','brass',(0,0,2.94),(.09,.09,.09),ts=.1,seg=10)]; n,m=16,9; vs=[];uv=[];fs=[]
    for i in range(n+1):
        for j in range(m+1): u=i/n; vs.append((.03+1.25*u,-.12*math.sin(u*7+j*.25)*u,2.8-.8*j/m*(1-.0*u)-.12*u*u+.03*math.sin(u*9))); uv.append((u*2.4,j/m*1.6))
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; fs.append((a,a+1,a+m+2,a+m+1))
    q=mk('fl',vs,fs,'cloth',uv); mod(q,'SOLIDIFY',thickness=.012,offset=0); o.append(T(q,1,.3,.26)); o+=[T(tube([(.5+.13*math.cos(a),-.085,2.42+.13*math.sin(a)) for a in [i*pi/8 for i in range(17)]],[.02]*17,5,mat='cloth',ts=.1,raw=True,flat=.4),1,.95,.85)]; return o
@p7(aod=.9,floor=.3)
def ds_porch(): # somewhere to stand while something goes past. Open at the front (-Y), blind behind
    o=[T(rough(box('wall',(0,.75,1.25),(2.5,.36,2.6),ts=1.1,bv=.02),.012,4,2),*FT)]+[T(rough(box('wall',(s*1.12,.1,1.25),(.3,1.2,2.6),ts=1.1,bv=.02),.012,4,3),*FT) for s in(-1,1)]+[T(box('beam',(s*1.05,-.62,1.2),(.17,.17,2.4),ts=.7),.75,.52,.45) for s in(-1,1)]+[T(box('beam',(0,-.62,2.45),(2.5,.2,.2),ts=.7),.75,.52,.45)]
    for s in(-1,1): o.append(T(box('shingle',(s*.72,.02,2.95),(1.7,1.9,.09),(0,s*.62,0),ts=1.0,bv=.01),.9,.85,1))
    o+=[T(flat('planks',[(-1.15,2.5),(1.15,2.5),(0,3.3)],-.6,.05,(.75,.55,.5),.8),1,1,1),T(box('planks',(0,.5,.46),(1.9,.42,.07),ts=.8),.85,.6,.5),T(flat('planks',[(-1.2,2.5),(1.2,2.5),(0,3.32)],.8,.08,(.75,.55,.5),.8),1,1,1)]+[T(box('beam',(s*.8,.5,.22),(.08,.36,.44),ts=.5),.7,.5,.45) for s in(-1,1)]+[tube([(0,-.55,2.38),(0,-.55,2.1)],[.008]*2,4,2,'iron',.1)]+[xf(q,(0,-.55,1.86),(0,0,0),.8) for q in [T(lathe([(.0,.3),(.05,.28),(.13,.2),(.1,.19)],12,'brass',.2),1,1,1),prim('sph','glow_amber',(0,0,.1),(.15,.15,.18),ts=.1,seg=10),T(lathe([(.1,.0),(.11,.01),(.0,-.03)],12,'brass',.2),1,1,1)]]; return o
@p7(aod=1.2,floor=.3,cut=1.0)
def ds_clock(): # it is right about most things
    o=[T(rough(box('wall',(0,0,3.6),(2.9,2.9,7.4),ts=1.5,bv=.03),.02,2,1),*FT),T(box('flag',(0,0,.3),(3.3,3.3,.7),ts=1.2,bv=.04),*FT),T(box('flag',(0,0,7.35),(3.4,3.4,.34),ts=1.2,bv=.04),*FT)]+[T(box('flag',(s*1.45,q*1.45,3.6),(.34,.34,7.3),ts=1.1,bv=.03),*FT) for s in(-1,1) for q in(-1,1)]
    for k in range(4): # a face each way. They used not to agree. He looked at it, and it stood up straight
        a=k*pi/2; F=[lathe([(.0,.05),(.98,.05),(1.02,.0)],36,'porcelain',.5),T(lathe([(.98,.0),(1.0,.1),(1.16,.12),(1.2,.0)],36,'brass',.4),1,1,1)]+[box('eye_dark',(.82*math.sin(i*pi/6),.82*math.cos(i*pi/6),.062),(.05,.16 if i%3==0 else .09,.012),(0,0,-i*pi/6),bv=0) for i in range(12)]+[box('eye_dark',(0,-.2,.075),(.09,.56,.015),bv=0),box('eye_dark',(0,.3,.09),(.06,.88,.015),bv=0)]+[prim('sph','brass',(0,0,.1),(.12,.12,.05),ts=.1,seg=10)]
        o+=[xf(xf(q,(0,0,0),(pi/2,0,0)),(1.46*math.sin(a),-1.46*math.cos(a),5.9),(0,0,a)) for q in F]
    # the belfry, the roof, and a weathercock that has frozen pointing at whoever came past
    o+=[T(box('wall',(s*1.2,q*1.2,8.5),(.42,.42,2.0),ts=1,bv=.03),*FT) for s in(-1,1) for q in(-1,1)]+[T(box('flag',(0,0,9.6),(3.2,3.2,.26),ts=1.2,bv=.03),*FT),T(lathe([(.0,8.95),(.12,8.95),(.24,8.86),(.38,8.5),(.52,8.2),(.56,8.12),(.5,8.12),(.3,8.5),(.0,8.8)],22,'brass',.5),1,.95,.85)]
    rf=lathe([(2.05,9.6),(1.9,9.78),(1.3,10.9),(.75,12.3),(.3,13.6),(.05,14.5)],8,'shingle',1.2,lambda a,t,r,z:(r*(1+.02*math.sin(z*5)),z)); xf(rf,(0,0,0),(0,0,pi/8)); sharp(rf,30); o.append(T(rf,.85,.82,1)); o+=[tube([(0,0,14.4),(0,0,15.5)],[.03,.02],6,2,'iron',.2),T(flat('copper',[(-.5,15.3),(-.2,15.2),(.1,15.18),(.3,15.35),(.34,15.6),(.46,15.58),(.38,15.68),(.24,15.72),(.14,15.5),(-.14,15.45),(-.4,15.72),(-.56,15.62)],0,.03),1,.8,.6)]
    o+=xf_all(door(0,-1.5,0,1.1,2.1)) if False else [T(box('planks',(0,-1.47,1.35),(1.0,.08,2.0),ts=.8,bv=.01),.7,.5,.5),T(box('flag',(0,-1.6,.2),(1.7,.6,.4),ts=.8,bv=.03),*FT)]+[T(box('beam',(s*.6,-1.5,1.35),(.16,.16,2.1),ts=.6),.7,.5,.45) for s in(-1,1)]+[T(box('beam',(0,-1.5,2.45),(1.4,.18,.2),ts=.6),.7,.5,.45)]; return o
@p7(aod=.9,floor=.3,cut=.8)
def ds_lampshed(): # where he keeps the spare wicks. Open at the front
    r=random.Random(8); o=[T(box('planks',(0,0,.03),(4.6,3.4,.06),ts=1),.7,.52,.5)]+[T(box('planks',(-2.1+.3*i,1.65,1.35),(.29,.07,2.7),ts=1,bv=.006),*[k*r.uniform(.8,1) for k in(.8,.58,.54)]) for i in range(15)]+[T(box('planks',(s*2.25,-1.5+.3*i,1.35),(.07,.29,2.7),ts=1,bv=.006),*[k*r.uniform(.8,1) for k in(.8,.58,.54)]) for s in(-1,1) for i in range(11)]
    o+=[T(box('beam',(s*2.2,y,1.4),(.18,.18,2.85),ts=.7),.72,.5,.44) for s in(-1,1) for y in(-1.6,1.6)]+[T(box('beam',(0,-1.6,2.78),(4.7,.2,.22),ts=.7),.72,.5,.44)]
    for s in(-1,1): o.append(T(box('shingle',(s*1.28,-.05,3.42),(3.0,4.1,.1),(0,s*.55,0),ts=1.2,bv=.01),.85,.8,1))
    o+=[T(flat('planks',[(-2.35,2.7),(2.35,2.7),(0,4.12)],y,.06,(.72,.52,.5),.9),1,1,1) for y in(-1.62,1.66)]
    # inside: poles, tins, globes, a bench with a vice
    o+=[T(tube([(-1.95+.13*i,1.5,.05),(-1.85+.12*i,1.56,2.5)],[.022,.018],6,3,'beam',.4),1,.75,.55) for i in range(6)]+[T(tube([(-1.85+.12*i,1.56,2.5),(-1.85+.12*i,1.48,2.62),(-1.85+.12*i,1.38,2.54)],[.014,.014,.01],6,6,'brass',.2),1,1,1) for i in range(6)]
    o+=[T(box('planks',(.7,1.3,.86),(2.6,.6,.08),ts=.8),.95,.68,.55)]+[T(box('beam',(x,y,.42),(.1,.1,.84),ts=.5),.72,.5,.44) for x in(-.5,1.9) for y in(1.1,1.5)]+[T(box('planks',(.7,1.5,z),(2.7,.28,.05),ts=.8),.85,.6,.5) for z in(1.5,2.0)]
    for i in range(9): x=-.45+.29*i; o+=[T(xf(lathe([(0,0),(.08,.004),(.1,.06),(.09,.13),(.06,.19),(.0,.2)],14,'porcelain' if i%3 else 'copper',.2),(x,1.48,1.53)),*((1,1,1) if i%3 else (1,.9,.85)))]
    for i in range(7): x=-.4+.36*i; o.append(T(cyl(('copper','brass','iron')[i%3],(x,1.48,2.11),(.2,.2,.19),ts=.2,seg=12),1,1,1))
    o+=[T(box('iron',(1.6,1.12,.98),(.16,.26,.16),ts=.2),1,1,1),T(cyl('straw',(1.2,1.34,.97),(.24,.24,.14),ts=.2,seg=14),1,.9,.7),T(box('paper',(.6,1.15,.91),(.34,.24,.01),(0,0,.2),ts=.4,bv=0),1,1,1)]+[tube([(0,-1.2,3.3),(0,-1.2,2.75)],[.008]*2,4,2,'iron',.1),prim('sph','glow_amber',(0,-1.2,2.6),(.2,.2,.24),ts=.1,seg=10),T(xf(lathe([(.0,.2),(.06,.18),(.17,.08),(.14,.07)],12,'brass',.2),(0,-1.2,2.62)),1,1,1)]
    o+=[T(box('beam',(x,1.56,1.05),(.06,.2,.06),ts=.3),.72,.5,.44) for x in(-1.55,-.85)]; return o
def sledge_(): # long enough for two. Front is -Y
    o=[]
    for s in(-1,1): o+=[T(tube([(s*.27,.86,.045),(s*.27,.3,.03),(s*.27,-.55,.03),(s*.27,-.86,.1),(s*.265,-1.06,.3),(s*.25,-1.0,.48),(s*.24,-.86,.47)],[.03]*7,8,34,'beam',.4,1.5),1,.72,.5),T(tube([(s*.27,.88,.02),(s*.27,.3,.004),(s*.27,-.55,.004),(s*.27,-.88,.075),(s*.268,-1.085,.29)],[.017]*5,6,24,'iron',.2,.7),1,1,1.1)]+[T(tube([(s*.27,y,.05),(s*.25,y,.19),(s*.23,y,.31)],[.024,.022,.024],7,6,'beam',.3),.9,.62,.45) for y in(-.55,.0,.6)]+[T(tube([(s*.235,.82,.335),(s*.235,-.3,.335),(s*.24,-.8,.42)],[.022]*3,7,12,'beam',.4),.95,.66,.46)]
    o+=[T(box('beam',(0,y,.31),(.56,.055,.04),ts=.4),.9,.62,.45) for y in(-.55,.0,.6)]+[T(box('planks',(x,.08,.355),(.098,1.62,.026),ts=.7,bv=.008),*((1,.36,.3) if i==2 else (1,.76,.54))) for i,x in enumerate((-.212,-.106,0,.106,.212))]
    o+=[T(tube([(-.245,-.98,.46),(0,-1.0,.47),(.245,-.98,.46)],[.02]*3,7,8,'beam',.3),.9,.62,.45),T(tube([(-.2,-.98,.47),(-.12,-.7,.62),(0,-.42,.5),(.12,-.7,.62),(.2,-.98,.47)],[.012]*5,6,26,'straw',.1,mod=lambda a,t:1+.15*math.sin(t*120+a)),1,.8,.55)]
    o+=[tube([(.0,-1.0,.47),(0,-1.1,.62),(0,-1.2,.62)],[.012,.012,.01],6,8,'iron',.1),T(xf(lathe([(.045,.0),(.05,.01),(.035,.05),(.0,.065)],12,'brass',.1),(-.16,-1.0,.36)),1,1,1),T(xf(lathe([(.045,.0),(.05,.01),(.035,.05),(.0,.065)],12,'brass',.1),(.16,-1.0,.36)),1,1,1)]; return o
@p7(aod=.4,floor=.34)
def ds_sledge(): return sledge_()
@p7(aod=.4,ground=False,floor=.42)
def ds_sledgeu(): # the underneath, for reading. Hung on a wall: runners towards -Y
    L=[xf(xf(q,(0,0,-.2),(0,0,0)),(0,0,0),(pi/2,0,0)) for q in sledge_()]; return L
@p7(aod=.5,floor=.34)
def ds_chestnut(): # still warm. He has been stood over it the whole time
    o=[T(lathe([(.3,.0),(.34,.02),(.3,.1),(.26,.5),(.34,.62),(.42,.72),(.4,.74),(.3,.64)],22,'iron',.4),.9,.8,.85),prim('cyl','glow_amber',(0,0,.68),(.62,.62,.04),seg=18),T(cyl('iron',(0,0,.8),(.94,.94,.03),ts=.3,seg=24),1,1,1),T(lathe([(.45,.79),(.48,.8),(.48,.88),(.46,.88)],24,'iron',.3),1,1,1)]+[T(tube([(.47,0,.84),(.8,0,.9)],[.014,.018],6,3,'beam',.1),1,.7,.5)]; r=random.Random(3)
    for i in range(26): a=r.uniform(0,6.28); q=.38*r.random()**.6; o.append(T(prim('ico','wax',(q*math.sin(a),q*math.cos(a),.835+.02*r.random()),(.075,.065,.05),(r.random(),r.random(),a),.1,sub=1),.5,.24,.13))
    o+=[T(box('paper',(.3,-.36,.95),(.12,.12,.16),(.1,0,.4),ts=.2,bv=0),1,.95,.8)]; return o
@p7(aod=1.0,floor=.32,cut=1.0)
def ds_hump(): # a bridge with its back up. 8 long on x, 3.4 wide, top at 1.1
    n=22; o=[]; H=lambda x:1.1*math.cos(min(1,abs(x)/4.4)*pi/2)**1.15; vs=[];uv=[];fs=[]
    for i in range(n+1):
        x=-4.3+8.6*i/n
        for j in range(7): y=-1.55+3.1*j/6; vs.append((x,y,H(x)+.03*math.sin(x*7+j*2))); uv.append((x/1.3,y/1.3))
    for i in range(n):
        for j in range(6): a=i*7+j; fs.append((a,a+7,a+8,a+1))
    q=mk('d',vs,fs,'snowpath' if False else 'cobble',uv); q.data.update(); 
    if sum(p.normal.z*p.area for p in q.data.polygons)<0: flip(q)
    o.append(T(q,*FT))
    for s in(-1,1):
        vs=[];uv=[];fs=[]
        for i in range(n+1):
            x=-4.3+8.6*i/n; lo=max(-.6,1.0*math.sqrt(max(0,1-(x/2.0)**2))-.35) if abs(x)<2 else -.6
            for z in(lo,H(x)+.62): vs.append((x,s*1.62,z)); uv.append((x/1.2,z/1.2))
        for i in range(n): a=i*2; fs.append((a,a+1,a+3,a+2))
        w=mk('w',vs,fs,'wall',uv); mod(w,'SOLIDIFY',thickness=.34,offset=0); o.append(T(w,*FT)); o.append(T(tube([(x,s*1.62,H(x)+.68) for x in [-4.3+8.6*i/16 for i in range(17)]],[.2]*17,6,34,'flag',.8,.45),*FT)); o.append(snowtop([(x,s*1.62,H(x)+.78) for x in [-4.2+8.4*i/14 for i in range(15)]],.19,3+s,.8,.62)); o+=icicles(-1.9,1.9,s*1.82,.62,12,.45,3+s)
    return o
@p7(aod=.5,floor=.4,cut=0)
def ds_basket(): return [T(lathe([(.0,.0),(.17,.0),(.23,.2),(.24,.22),(.225,.22),(.16,.03),(0,.03)],22,'straw',.2,lambda a,t,r,z:(r*(1+.03*math.sin(a*22)*math.sin(z*90)),z)),1,.75,.5),T(tube([(-.23,0,.2),(-.2,0,.42),(0,0,.5),(.2,0,.42),(.23,0,.2)],[.014]*5,6,18,'straw',.1),1,.75,.5)]+[T(prim('sph','capred',(x,y,.2),(.13,.13,.1),ts=.2,seg=8),1,.7,.6) for x,y in((-.08,.02),(.07,.06),(.02,-.09))]
# ---------------------------------------------------------------- the way down
@p7(aod=1.0,floor=.4,cut=0)
def ds_ramp(): # a drift that has got ideas. You come at it from +Y and leave at -Y
    vs=[];uv=[];fs=[]; nx,ny=12,20; W=2.3
    for j in range(ny+1):
        t=j/ny; y=3.4-6.0*t; h=1.5*t**2.1
        for i in range(nx+1): u=i/nx*2-1; e=1-abs(u)**5; vs.append((u*W*(1+.1*(1-t)),y+.16*u*u*t,h*e+.05*math.sin(y*2+u*3)*e-.05)); uv.append((u*W/1.1,y/1.1))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    q=mk('r',vs,fs,'snow',uv); q.data.update()
    if sum(p.normal.z*p.area for p in q.data.polygons)<0: flip(q)
    fr=[(-W,-2.62,0),(-W*.8,-2.7,1.25),(0,-2.68,1.5),(W*.8,-2.7,1.25),(W,-2.62,0)]; fc=mk('f',[p for i in range(nx+1) for p in ((vs[ny*(nx+1)+i][0],vs[ny*(nx+1)+i][1]-.05,vs[ny*(nx+1)+i][2]+.02),(vs[ny*(nx+1)+i][0]*1.02,vs[ny*(nx+1)+i][1]+.35,-.2))],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(nx)],'snow'); boxuv(fc,1.1); fc.data.update()
    if sum(p.normal.y*p.area for p in fc.data.polygons)>0: flip(fc)
    tess(fc,.4); o=[T(fc,*[k*.8 for k in SNOW]),T(q,*SNOW),T(rough(tube(fr,[.2,.3,.34,.3,.2],10,22,'snow',.9),.05,2.4,3),*SNOW),T(rough(xf(cyl('bark',(0,0,0),(.62,.62,5.1),ts=1,seg=18),(0,-2.5,.42),(0,pi/2,0)),.05,2,4),.95,.9,1)]+[T(xf(cyl('wax',(0,0,0),(.52,.52,.02),ts=.4,seg=18),(s*2.56,-2.5,.42),(0,pi/2,0)),.95,.62,.42) for s in(-1,1)]+[T(tube([(s*1.6,-2.6,.3),(s*1.75,-3.0,.55),(s*1.7,-3.2,.95)],[.08,.05,.015],6,6,'bark',.4),.9,.85,.95) for s in(-1,1)]+icicles(-1.9,1.9,-2.95,1.32,14,.6,4); return o
@p7(aod=1.6,floor=.34,cut=0)
def ds_hollow(): # a redwood that lay down. You can drive a coach through it. 12 long on Y
    n=60; m=24; r=random.Random(4); L=12.0
    def rad(a,j): # bark comes in ropes; the ropes wander
        w=a*9+.7*math.sin(j*.22+a*2)+.4*math.sin(j*.11); return 3.35*(1+.045*abs(math.sin(w))**.6+.035*math.sin(a*3+j*.16)+.02*math.sin(a*21+j*.9))
    end=lambda a,s:.32*math.sin(a*3+s)+.2*math.sin(a*8+s*2)+.13*math.sin(a*19+s)
    def shell(k,mt,out,ts):
        vs=[];uv=[];fs=[]
        for j in range(m+1):
            t=j/m; y=-L/2+L*t
            for i in range(n+1): a=i/n*2*pi; R_=rad(a,j)*(k if k<1 else 1)*(1 if k==1 else 1+.03*math.sin(a*6+j*.5)); yy=y+(end(a,1)*(1-t)**6-end(a,4)*t**6); vs.append((R_*math.sin(a),yy,2.35-R_*math.cos(a)*.98)); uv.append((i/n*ts*8,y/ts))
        for j in range(m):
            for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
        q=mk('h',vs,fs,mt,uv); q.data.update(); d=sum(f.normal.dot(V((f.center.x,0,f.center.z-2.35)))*f.area for f in q.data.polygons)
        if (d>0)!=out: flip(q)
        for p in q.data.polygons: p.use_smooth=True
        return q
    A_=shell(1,'bark',True,1.6); B_=shell(.83,'beam',False,1.3); o=[T(A_,1,.92,1),T(B_,.95,.66,.52)]
    for s_,j in((-1,0),(1,m)): # the cut ends: rings, and splinters where it let go
        vs=[];uv=[];fs=[]; 
        for i in range(n+1):
            a=i/n*2*pi; R_=rad(a,j); yy=s_*L/2+(end(a,1) if s_<0 else -end(a,4)); c=(math.sin(a),-math.cos(a)*.98)
            for q_,k in enumerate((1,.94,.88,.83)): vs.append((R_*k*c[0],yy+s_*(0,.05,-.03,0)[q_],2.35+R_*k*c[1])); uv.append((i/n*16,q_*.22))
        for i in range(n):
            for q_ in range(3): a=i*4+q_; fs.append((a,a+1,a+5,a+4))
        e=mk('e',vs,fs,'wax',uv); e.data.update()
        if (sum(f.normal.y*f.area for f in e.data.polygons)<0)!=(s_<0): flip(e)
        o.append(T(e,.95,.62,.42))
        for i in range(34):
            a=r.uniform(0,2*pi); R_=rad(a,j)*r.uniform(.85,.98); yy=s_*L/2+(end(a,1) if s_<0 else -end(a,4)); p=V((R_*math.sin(a),yy-s_*.12,2.35-R_*math.cos(a)*.98)); h=r.uniform(.15,.6); o.append(T(tube([p,p+V((0,s_*h*.6,0)),p+V((.04*math.sin(i),s_*h,.03*math.cos(i)))],[.05,.035,.004],4,3,'beam',.3,.5),1,.7,.5))
    o.append(snowtop([(.3*math.sin(y),y,5.5+.1*math.sin(y*2)) for y in [-5.7+1.14*i for i in range(11)]],[.7,1.5,1.75,1.6,1.7,1.6,1.7,1.65,1.7,1.5,.7],4,1.3,.42)); o+=[drift([(s*3.25,-3.4+3.4*i,.95,1.9,.85) for i in range(3)],.12,360,.06,1.2,i+3) for s in(-1,1)]+[drift([(s*1.9,-3+2.2*i,.8,1.5,.24) for i in range(4)],.12,260,.05,1.2,7) for s in(-1,1)]; o+=icicles(-1.7,1.7,-6.05,4.75,14,1.1,2)+icicles(-1.7,1.7,6.05,4.75,14,1.1,5)
    for i in range(3): y=-3.2+3*i; o.append(T(tube([(.5*math.sin(i*2),y,5.4),(.6*math.sin(i*2)-.5,y+.2,7.0),(.9*math.sin(i*3)-.4,y+.5,8.4)],[.2,.13,.02],8,10,'bark',.6),.95,.9,1))
    # shelves of something that glows, up the inside, to see by
    for i in range(26):
        a=r.choice((-1,1))*r.uniform(.75,2.5); y=r.uniform(-5,5); R_=rad(a,int((y+6)/12*m))*.8; w=r.uniform(.16,.4); c=(math.sin(a),-math.cos(a)*.98); q=lathe([(0,.05),(.6,.04),(.95,0),(1.0,-.05),(.9,-.07),(0,-.03)],14,'capblue',.3); xf(q,(R_*c[0],y,2.35+R_*c[1]),(0,0,0),w); o.append(T(q,.8,1.1,1.2)); g_=prim('cyl','glow_ice',(R_*c[0]*.99,y,2.35+R_*c[1]-.065*w-.012),(1.5*w,1.5*w,.012),seg=12); o.append(g_)
    return o
@p7(aod=1.4,floor=.45,cut=0)
def ds_fall(): # a waterfall with its mind elsewhere. 9 wide, 9 high, faces -Y
    r=random.Random(9); o=[]
    for i in range(23):
        x=-4.4+8.8*i/22; h=9+1.2*math.sin(i*1.3); w=.34+.22*abs(math.sin(i*2.1)); y=.5+.4*math.sin(i*.9); o.append(T(tube([(x,y+.5,h),(x+.1*math.sin(i),y-.1,h*.8),(x+.15*math.sin(i*2),y-.25,h*.45),(x,y-.45,.0-.3)],[w*.9,w*1.1,w*.9,w*1.5],8,20,'ice',1.0,1,mod=lambda q,t:1+.2*math.sin(t*23+q*2+i)+.08*math.sin(q*3)),1,1,1))
    for i in range(30): x=r.uniform(-4.4,4.4); z=r.uniform(3,9); o.append(ice_((x,-.2,z),(x,-.4,z-r.uniform(.8,2.2)),r.uniform(.07,.15),seg=5,n=4))
    o+=[drift([(-3+2*i,-.8,1.4,.9,.7) for i in range(4)],.13,420,.06,1.2,6),snowtop([(-4.6,.7,9.4),(-2,.6,9.9),(1.5,.6,9.7),(4.6,.7,9.3)],[.6,.8,.8,.6],3,1.3,.6)]; return o
@p7(aod=1.4,floor=.42,cut=0)
def ds_icearch(): # and one that got half way across and stopped. 9 clear, along Y
    r=random.Random(11); o=[]; P=[(6.4*math.cos(a),0,6.6*math.sin(a)) for a in [pi*i/14 for i in range(15)]]; o.append(T(rough(tube(P,[1.7,1.4,1.2,1.05,.95,.9,.85,.85,.88,.92,1.0,1.1,1.25,1.4,1.7],11,44,'ice',1.2),.16,1.1,3),1,1,1)); o.append(T(rough(tube([(p[0],.9,p[2]*.95-.1) for p in P],[1.4,1.1,.9,.8,.7,.65,.6,.6,.65,.7,.8,.9,1.0,1.2,1.5],9,36,'icerock' if False else 'rock',1.6),.18,1.2,5),.7,.75,1))
    for i in range(34): u=r.uniform(.12,.88); a=pi*u; x=5.5*math.cos(a); z=5.7*math.sin(a); o.append(ice_((x,r.uniform(-.6,.6),z),(x,r.uniform(-.5,.5),z-r.uniform(.4,2.0)*math.sin(a)),r.uniform(.05,.14),seg=5,n=4))
    o+=[snowtop([(5.4*math.cos(a),0,7.7*math.sin(a)) for a in [pi*(.2+.6*i/10) for i in range(11)]],[.3,.6,.7,.75,.8,.8,.8,.75,.7,.6,.3],4,1.2,.5)]+[drift([(s*6.2,0,1.7,2.0,.9)],.14,200,.05,1.2,3) for s in(-1,1)]; return o
@p7(aod=1.2,floor=.4,cut=0)
def ds_glowcap(): # the road is made of these for a bit. Flat enough to ride over
    o=[]; n=40; prof=[(.02,1.22),(1.0,1.2),(2.0,1.08),(2.9,.84),(3.5,.5),(3.72,.22),(3.6,.06),(3.2,.12),(2.0,.3),(.6,.36)]; q=lathe(prof[:7],n,'capblue',1.5,lambda a,t,r,z:(r*(1+.035*math.sin(a*5+1)+.02*math.sin(a*9)),z)); o.append(T(q,.8,.95,1)); o.append(T(lathe(prof[6:],n,'gill',.8,lambda a,t,r,z:(r*(1+.035*math.sin(a*5+1)),z),face='down'),1,1,1)); o.append(T(tube([(0,0,-.6),(0,0,.2),(0,0,.5)],[.8,.62,.7],14,6,'stem',.8),1,1,1))
    r=random.Random(5)
    for i in range(26): a=r.uniform(0,6.28); d=r.uniform(.5,3.3); z=1.24-.075*d*d*.8+.02; w=r.uniform(.12,.34); o.append(prim('sph','glow_ice',(d*math.sin(a),d*math.cos(a),z-.02),(w,w,.07),(0,0,0),.2,seg=9))
    return o
@p7(aod=1.6,floor=.32,cut=1.8)
def ds_viad(): # one arch of a railway bridge, and it is a long way up. 14 on X between pier centres
    o=[]; H=15; 
    def bk(x0,x1,z0,z1,y=0,d=4.4): return T(box('brick',((x0+x1)/2,y,(z0+z1)/2),(x1-x0,d,z1-z0),ts=2.0,bv=0),.75,.68,.85)
    o+=[bk(5.6,8.4,-2,H-4.6),bk(-8.4,-5.6,-2,H-4.6)]; n=14
    for i in range(n): x0=-7+14*i/n; x1=x0+14/n; xm=(x0+x1)/2; z=H-4.6+4.0*math.sqrt(max(0,1-(xm/5.7)**2)) if abs(xm)<5.7 else H-4.6; o.append(bk(x0,x1,z,H))
    o+=[T(box('flag',(0,s*2.35,H+.25),(14.1,.5,.7),ts=1.6,bv=.04),*FT) for s in(-1,1)]+[T(box('flag',(0,0,H-.1),(14.1,4.6,.3),ts=1.6,bv=0),*FT)]+[snowtop([(-7,s*2.35,H+.68),(0,s*2.35,H+.74),(7,s*2.35,H+.68)],.3,3+s,1.2,.55) for s in(-1,1)]+icicles(-5.2,5.2,-2.3,H-.6,18,1.2,4); return o
# ---------------------------------------------------------------- the lake
@p7(aod=.4,ground=False,floor=.5,cut=0)
def ds_lantern(): # somebody folded this, and wrote something inside it, and let it go
    s=.17; h=.42; o=[prim('box','glow_blue',(0,0,.2),(.26,.26,.3),ts=.1)]+[T(box('beam',(x*s,y*s,.21),(.026,.026,h),ts=.2,bv=.004),.5,.6,1) for x in(-1,1) for y in(-1,1)]+[T(box('beam',(x*s,0,z),(.024,2*s,.024),ts=.2,bv=0),.5,.6,1) for x in(-1,1) for z in(.02,.4)]+[T(box('beam',(0,y*s,z),(2*s,.024,.024),ts=.2,bv=0),.5,.6,1) for y in(-1,1) for z in(.02,.4)]
    for a in range(4): c,q=math.cos(a*pi/2),math.sin(a*pi/2); o+=[T(tube([((-.1)*c-(-s-.004)*q*-1*0+(-s-.006)*-q*0+(-.1*c+(s+.006)*q),(-.1*q-(s+.006)*c),.08),((.1*c+(s+.006)*q),(.1*q-(s+.006)*c),.34)],[.008,.008],4,2,'beam',.1),.4,.5,1),T(tube([((.1*c+(s+.006)*q),(.1*q-(s+.006)*c),.08),((-.1*c+(s+.006)*q),(-.1*q-(s+.006)*c),.34)],[.008,.008],4,2,'beam',.1),.4,.5,1)]
    rf=lathe([(.26,.42),(.27,.44),(.12,.54),(.03,.6),(0,.62)],4,'shingle',.2); xf(rf,(0,0,0),(0,0,pi/4)); sharp(rf,30); o.append(T(rf,.5,.6,1)); o.append(tube([(0,0,.6),(0,0,.68)],[.01,.008],5,2,'iron',.1)); o.append(T(box('beam',(0,0,0),(.42,.42,.035),ts=.2),.5,.6,1)); return o
@p7(aod=.6,floor=.45,cut=0)
def ds_icehole(): # radius about one. He has been keeping it open since Thursday
    r=random.Random(6); o=[]
    for i in range(18): a=i*2*pi/18; q=1.12+.1*math.sin(i*2.3); e=box('ice',(q*math.sin(a),q*math.cos(a),.04),(r.uniform(.26,.42),r.uniform(.18,.3),r.uniform(.1,.22)),(r.uniform(-.3,.3),r.uniform(-.3,.3),-a),ts=.6,bv=.02); o.append(T(e,1,1,1))
    o.append(rough(tube([(1.3*math.sin(a),1.3*math.cos(a),.02) for a in [i*pi/12 for i in range(25)]],[.16]*25,7,48,'snow',.6,.6),.03,3,4)); T(o[-1],*SNOW); return o
@p7(aod=.9,floor=.32,cut=.9)
def ds_fhut(): # on runners, so that you can move it. Nobody has
    r=random.Random(5); o=[T(box('beam',(s*.85,0,.1),(.16,2.9,.2),ts=.8),.7,.5,.45) for s in(-1,1)]+[T(box('planks',(0,0,.24),(2.0,2.3,.07),ts=.9),.8,.58,.5)]+[T(box('planks',(-.86+.245*i,1.1,1.2),(.235,.06,1.9),ts=.9,bv=.006),*[k*r.uniform(.75,1) for k in(.45,.62,.9)]) for i in range(8)]+[T(box('planks',(s*.97,-1.0+.25*i,1.2),(.06,.24,1.9),ts=.9,bv=.006),*[k*r.uniform(.75,1) for k in(.45,.62,.9)]) for s in(-1,1) for i in range(9)]
    o+=[T(box('planks',(s*.72,-1.1,1.2),(.52,.06,1.9),ts=.9,bv=.006),.42,.58,.85) for s in(-1,1)]+[T(box('planks',(0,-1.1,2.0),(1,.06,.32),ts=.9,bv=.006),.42,.58,.85)]
    for s in(-1,1): o.append(T(box('shingle',(s*.58,0,2.48),(1.36,2.7,.07),(0,s*.52,0),ts=.9,bv=.01),.85,.8,1))
    o+=[T(flat('planks',[(-1.0,2.12),(1.0,2.12),(0,2.74)],y,.05,(.42,.58,.85),.8),1,1,1) for y in(-1.08,1.1)]+[T(tube([(.5,.5,2.5),(.5,.5,3.2),(.55,.5,3.4)],[.07,.07,.07],9,6,'iron',.3),.8,.75,.85),T(box('planks',(-.55,.4,.6),(.5,1.0,.06),ts=.6),.85,.6,.5),T(blob([caps((.3,.2,.36),(.3,.7,.36),.16,.16)],.03,160,'quilt',.5,1),1,.9,.8),prim('box','win_amber',(1.005,.1,1.5),(.01,.5,.42),ts=.3),T(box('beam',(1.01,.1,1.5),(.02,.03,.46),ts=.3,bv=0),.7,.5,.45),T(box('beam',(1.01,.1,1.5),(.02,.54,.03),ts=.3,bv=0),.7,.5,.45)]; return o
@p7(aod=.5,floor=.35,cut=0)
def ds_book(): # left open, face up, in all that. One page is still being written on by the wet
    o=[]; 
    for s in(-1,1):
        n=10; vs=[];uv=[];fs=[]
        for j in range(3):
            for i in range(n+1): u=i/n; vs.append((s*(.03+1.1*u),-.8+.8*j,.22+.16*math.sin(min(1,u*2.6)*pi*.5)*(1-u*.55)-.02*j)); uv.append((u*1.3,j*.7))
        for j in range(2):
            for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
        q=mk('p',vs,fs,'paper',uv); q.data.update()
        if sum(p.normal.z*p.area for p in q.data.polygons)<0: flip(q)
        mod(q,'SOLIDIFY',thickness=.13,offset=-1); o.append(T(q,1,.96,.86)); o.append(T(box('velvet',(s*.6,0,.09),(1.24,1.72,.05),(0,s*-.06,0),ts=.6,bv=.02),.3,.14,.42)); o+=[scr(0,0,0)]
        for k in range(9): o.append(T(box('velvet',(s*.6,-.62+.15*k,.365-.0*k),(.78-.1*(k%3),.012,.004),(0,s*.1,0),ts=.2,bv=0),.16,.12,.26))
    o=[q for q in o if q]; o.append(T(tube([(0,-.86,.3),(.05,-1.1,.14),(.12,-1.3,.02)],[.02,.02,.016],5,8,'cloth',.1,.3),1,.2,.2)); return o
@p7(aod=.8,floor=.32)
def ds_jetty(): # three metres of it, on legs. Along Y. The posts lean away from one another
    r=random.Random(3); o=[T(box('planks',(r.uniform(-.03,.03),-1.38+.27*i,.0+r.uniform(-.012,.012)),(2.1+r.uniform(-.12,.12),.25,.07),(0,0,r.uniform(-.03,.03)),ts=.9,bv=.008),*[k*r.uniform(.75,1) for k in(.8,.6,.56)]) for i in range(11)]+[T(box('beam',(s*.8,0,-.12),(.14,3.0,.16),ts=.7),.62,.46,.46) for s in(-1,1)]
    for s in(-1,1): o+=[T(tube([(s*.98,-1.2,-2.6),(s*1.04,-1.2,-.1),(s*1.13,-1.22,1.02)],[.11,.1,.085],9,9,'bark',.7),.8,.72,.8),snowtop([(s*1.12,-1.22,1.0),(s*1.135,-1.22,1.1)],[.11,.05],4,.4,1,5)]+[T(tube([(s*1.1,-1.2,.8),(s*1.08,0,.6),(s*1.1,1.8,.8)],[.018]*3,5,12,'straw',.1),1,.8,.6)]
    o+=icicles(-1.4,1.4,1.05,-.05,10,.4,3,'y')+icicles(-1.4,1.4,-1.05,-.05,10,.4,6,'y'); return o
@p7(aod=.6,floor=.5,cut=0)
def ds_slab1(): q=mk('s',[(-1.2,-.8,0),(.9,-1.0,0),(1.3,.4,0),(.2,1.1,0),(-1.1,.7,0),(-1.15,-.76,.3),(.86,-.96,.32),(1.24,.38,.3),(.18,1.04,.34),(-1.06,.66,.3)],[(4,3,2,1,0),(5,6,7,8,9),(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9)],'ice'); fixn(q); boxuv(q,1.2); sharp(q,30); tess(q,.7); return [T(q,1,1,1),drift([(.1,.0,.7,.5,.09)],.06,90,.01,.9,2)] if False else [T(q,1,1,1)]
@p7(aod=.6,floor=.5,cut=0)
def ds_slab2(): q=mk('s',[(-.6,-.5,0),(.5,-.6,0),(.75,.3,0),(-.2,.7,0),(-.56,-.46,.24),(.47,-.55,.26),(.7,.28,.24),(-.18,.65,.27)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'ice'); fixn(q); boxuv(q,1.0); sharp(q,30); tess(q,.5); return [T(q,1,1,1)]
# ---------------------------------------------------------------- where it is warm
def spiral_(cx,y,cz,R_,w,turns=2.6,n=70): return [(cx+R_*(1-i/n)**.85*math.cos(i/n*turns*2*pi),y,cz+R_*(1-i/n)**.85*math.sin(i/n*turns*2*pi)) for i in range(n+1)]
@p7(aod=.9,floor=.26,cut=.5,rays=28)
def ds_obel(): # it has been looking at the same thing for a very long time. Front is -Y
    H=8.6; r=random.Random(3); n=14; vs=[];fs=[]; 
    W=lambda z:(1.55-1.12*(z/H)**1.25,.85-.5*(z/H)**1.2)
    b=mk('b',[(sx*W(z)[0]*(1+.02*math.sin(z*3)),sy*W(z)[1],z) for z in [H*k/n for k in range(n+1)] for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[(4*k+i,4*k+(i+1)%4,4*k+4+(i+1)%4,4*k+4+i) for k in range(n) for i in range(4)]+[(4*n,4*n+1,4*n+2,4*n+3)],'handstone'); fixn(b); boxuv(b,1.6); tess(b,.5); rough(b,.04,2.2,3); sharp(b,42); o=[T(b,.95,.98,1.1)]
    f=lambda z:-W(z)[1]-.03
    # the eye: a spiral cut in it, with something at the bottom
    ez=5.3; o+=[T(tube([(x,f(z)-.05,z) for x,y,z in spiral_(0,0,ez,.86,.1)],[.085]*71,7,mat='handstone',ts=.4,raw=True),.8,.84,1),prim('sph','eye_dark',(0,f(ez)+.0,ez),(.34,.16,.34),ts=.1,seg=14),prim('sph','glow_blue',(0,f(ez)-.05,ez),(.17,.09,.17),ts=.1,seg=12)]
    o+=[T(tube([(1.02*math.cos(a),f(ez+1.02*math.sin(a))-.04,ez+1.02*math.sin(a)) for a in [i*pi/16 for i in range(33)]],[.075]*33,6,mat='handstone',ts=.4,raw=True),.9,.94,1.05)]
    # bands of rope that nobody could untie
    for z0,k in((3.35,1),(1.35,2)):
        w=W(z0)[0]*.94
        for ph in range(3): o.append(T(tube([(-w+2*w*i/36,f(z0+.2)-.045-.035*math.cos(i*.9+ph*2.094),z0+.2*math.sin(i*.9+ph*2.094)) for i in range(37)],[.06]*37,6,mat='handstone',ts=.3,raw=True),.85,.9,1.05))
        for q in(-.36,.36): o.append(T(box('handstone',(0,f(z0)-.02,z0+q),(2*w+.06,.12,.09),ts=.8,bv=.02),.9,.94,1.05))
    for i in range(5): z=2.35+(0); x=-.95+.475*i; o.append(T(tube([(x+.13*math.cos(a),f(2.35)-.035,2.35+.13*math.sin(a)) for a in [j*pi/6 for j in range(13)]],[.035]*13,5,mat='handstone',ts=.3,raw=True),.85,.9,1.05))
    for s in(-1,1): # slabs at its feet
        for i in range(4): o.append(T(rough(box('handstone',(s*(1.6+.3*i),-.4+.25*i,.35-.05*i),(1.4,1.0,.6-.08*i),(r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(-.4,.4)),ts=1.2,bv=.05),.03,2,i),.85,.88,1))
    return o
@p7(aod=.9,floor=.28,rays=26)
def ds_wellg(): # roots have been holding it together. There is something warm a long way down
    r=random.Random(4); o=[]
    for j in range(4):
        for i in range(13): a=(i+.5*(j%2))*2*pi/13; q=1.36+.05*r.uniform(-1,1)-.03*j; o.append(T(rough(box('handstone',(q*math.sin(a),q*math.cos(a),.16+.27*j),(.62,.46,.27),(r.uniform(-.05,.05),r.uniform(-.05,.05),-a),ts=.9,bv=.05),.025,3,i+j*13),*[k*r.uniform(.8,1) for k in(.95,.95,1)]))
    for i in range(11): a=i*2*pi/11+.2; q=1.4; o.append(T(rough(box('handstone',(q*math.sin(a),q*math.cos(a),1.18),(.82,.62,.18),(r.uniform(-.06,.06),r.uniform(-.06,.06),-a),ts=.9,bv=.06),.02,3,i),1,1,1.05))
    o+=[T(lathe([(1.12,1.15),(1.1,-1.6)],26,'handstone',1.0,face='in'),.9,.75,.5),prim('cyl','glow_amber',(0,0,-1.4),(2.2,2.2,.04),seg=24)]
    for i in range(8): a=i*.785+.3; d=V((math.sin(a),math.cos(a),0)); o.append(T(tube([d*3.6+V((.4*math.sin(i*3),.3*math.cos(i*5),-.15)),d*2.5+V((.2*math.sin(i*2),0,.16)),d*1.75+V((0,0,.5)),d*1.52+V((0,0,1.15)),d*1.1+V((.1*math.sin(i),0,1.25)),d*.98+V((0,0,.5))],[.04,.13,.15,.12,.1,.03],8,24,'bark',.8,mod=lambda q,t:1+.15*math.sin(q*3+t*22+i)),.9,.85,.9))
    return o
@p7(aod=.4,floor=.45,cut=0)
def ds_bells(): # blue ones. They came up yesterday, straight through
    r=random.Random(9); o=[]
    for i in range(9):
        x,y=r.uniform(-.55,.55),r.uniform(-.5,.5); h=r.uniform(.22,.5); a=r.uniform(0,6.28); d=V((math.sin(a),math.cos(a),0)); t=V((x,y,0)); top=t+V((0,0,h))+d*.05; tip=top+d*.09+V((0,0,-.02)); o.append(T(tube([t,t+V((0,0,h*.6)),top,tip],[.0085,.007,.005,.003],5,8,'stem',.1),.5,1,.7)); b=paint(lathe([(.0,.02),(.03,.012),(.052,-.03),(.056,-.06),(.062,-.085),(.084,-.115)],10,'glow_petal',.1,lambda q,t_,r_,z:(r_*(1+.2*math.sin(q*5)*t_*t_),z-.016*math.sin(q*5)*t_*t_)),lambda v:ramp([(0,(.015,.03,.16)),(.35,(.04,.16,.62)),(.7,(.12,.46,.95)),(1,(.55,.88,1.0))],(.02-v.z)/.135)); o.append(xf(b,tuple(tip),(.35*d.y,-.35*d.x,0)))
        for s in(-1,1): e=t+V((-d.y,d.x,0))*s*.12+V((0,0,h*.62)); o.append(T(tube([t,t.lerp(e,.6)+V((0,0,.05)),e+d*.04],[.004,.017,.001],5,6,'leaf',.1,.3),.6,1.2,1))
    return o
@p7(aod=.8,floor=.3,cut=.5)
def ds_turn(): # a standing stone with a foot under it. It has been turned before; you can see where
    o=[T(lathe([(1.05,.0),(1.05,.14),(.95,.2),(.9,.2)],28,'flag',.8),.9,.92,1.05),T(lathe([(.0,.2),(.86,.2),(.88,.26),(.0,.27)],28,'handstone',.6),.8,.84,1)]; b=mk('b',[(sx*(.82-.2*(z/3.3)**2),sy*(.2-.04*z/3.3),z+.2) for z in(0,.6,1.2,1.8,2.4,3.0,3.3) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[(4*k+i,4*k+(i+1)%4,4*k+4+(i+1)%4,4*k+4+i) for k in range(6) for i in range(4)]+[(24,25,26,27)],'handstone'); fixn(b); boxuv(b,1.0); tess(b,.4); rough(b,.03,2.6,5); sharp(b,42); o.append(T(b,.95,.98,1.1))
    for y in(-1,1): o.append(T(tube([(x,y*.235,z) for x,_,z in spiral_(0,0,2.2,.42,.05,2.1,40)],[.035]*41,6,mat='handstone',ts=.3,raw=True),.8,.84,1))
    o+=[T(tube([(s*.8,0,1.0),(s*1.12,0,1.05),(s*1.35,0,1.0)],[.05,.045,.05],8,6,'beam',.3),*OAK) for s in(-1,1)]; return o
@p7(**SM)
def ds_bulb(): # it is not an onion
    return [T(lathe([(.0,.0),(.03,.006),(.062,.03),(.07,.06),(.055,.095),(.024,.125),(.012,.15),(.0,.165)],16,'wax',.1,lambda a,t,r,z:(r*(1+.04*math.sin(a*7)),z)),.95,.72,.42)]+[T(tube([(.03*math.sin(a),.03*math.cos(a),.01),(.05*math.sin(a),.05*math.cos(a),-.03),(.045*math.sin(a+.4),.045*math.cos(a+.4),-.06)],[.0035,.003,.0008],4,5,'straw',.05),1,.9,.7) for a in [i*.7 for i in range(9)]]
def drop_(h,open_): # a snowdrop
    o=[T(tube([(0,0,0),(.005,0,h*.55),(0,0,h*.9),(.03,-.02,h),(.075,-.045,h*.955)],[.011,.0095,.008,.0065,.004],7,16,'stem',.1),.6,1,.62)]; tip=V((.082,-.05,h*.94))
    for s in(-1,1): o.append(T(tube([(s*.004,.004,0),(s*.03,.012,h*.42),(s*.055,.02,h*.7+.02*s)],[.008,.02,.003],6,10,'leaf',.1,.28),.62,1.3,.95))
    if open_>0:
        o.append(T(prim('sph','stem',tuple(tip+V((0,0,.006))),(.024,.024,.03),ts=.05,seg=8),.55,1,.5))
        for k in range(3): a=k*2.094+.3; d=V((math.sin(a),math.cos(a),0)); o.append(T(tube([tip,tip+d*(.03*open_)+V((0,0,-.035)),tip+d*(.052*open_)+V((0,0,-.082)),tip+d*(.03*open_+.004)+V((0,0,-.118))],[.005,.021,.025,.003],8,12,'porcelain',.1,.4),1,1,1))
        for k in range(3): a=k*2.094+1.35; d=V((math.sin(a),math.cos(a),0)); o.append(T(tube([tip,tip+d*.014+V((0,0,-.03)),tip+d*.018+V((0,0,-.058))],[.004,.014,.013],6,7,'porcelain',.1,.4),.8,1,.75))
    else: o.append(T(prim('sph','porcelain',tuple(tip+V((0,0,-.03))),(.026,.026,.06),ts=.05,seg=8),1,1,1))
    return o
@p7(**SM)
def ds_drop1(): return [T(tube([(0,0,-.02),(0,0,.05),(.003,0,.09)],[.012,.013,.003],7,6,'stem',.06),.6,1,.62)]
@p7(**SM)
def ds_drop2(): return drop_(.2,0)
@p7(**SM)
def ds_drop3(): return drop_(.3,1)
@p7(aod=1.2,floor=.3,cut=0)
def ds_rootarch(): # two of the big trees had an understanding. 5 clear, along Y
    o=[]
    for k in range(4): y=-.7+.45*k; o.append(T(tube([(-4.2-.3*k,y,-.4),(-3.0,y+.2*math.sin(k),2.2),(-1.2+.3*math.sin(k*2),y,3.9+.25*k),(1.2,y+.2,4.0-.2*k),(3.1,y-.1*k,2.1),(4.3+.2*k,y,-.4)],[.62-.09*k,.48-.06*k,.36-.04*k,.36-.04*k,.48-.06*k,.62-.09*k],10,38,'bark',1.2,mod=lambda q,t:1+.14*math.sin(q*3+t*16+k)+.05*math.sin(q*7)),.9,.84,.94))
    o+=[T(tube([(-2.4+.6*i,-.4+.2*(i%3),3.6+.4*math.sin(i)),(-2.4+.6*i+.1*math.sin(i*2),-.4+.2*(i%3),2.5+.5*math.sin(i*2.2))],[.05,.008],5,6,'bark',.5),.8,.76,.86) for i in range(9)]; o.append(snowtop([(-2.6,-.1,3.4),(-1.2,-.1,4.35),(0,0,4.7),(1.3,.1,4.4),(2.7,.1,3.1)],[.2,.4,.46,.4,.2],5,1.1,.5)); o+=icicles(-2.0,2.0,-.85,3.8,16,.6,7); return o
if __name__=='__main__':
    import traceback,fnmatch
    names=[n for n in P7 if not sys.argv[1:] or any(fnmatch.fnmatch(n,a) for a in sys.argv[1:])]
    for n in names:
        f,o=P7[n]; reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**{**dict(aod=.8),**o})
        except Exception as e: traceback.print_exc(); print('FAILED',n)
