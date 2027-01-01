# Snow, part seven: the Late House from the outside. All of it, and all the way round. And what she keeps in the garden.
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from props11 import *
P12={}
def p12(**o):
    def d(f): P12[f.__name__]=(f,o); return f
    return d
W,D,KN,RG=3.7,3.3,3.1,6.9; JT=.24 # half width, half depth, where the roof starts, where it ends, how far the gable leans out
DARK=(.66,.45,.4); DARK2=(.5,.34,.34); LIME=(1.55,1.42,1.24); THAT=(.84,.66,.46); STONE=(.78,.76,.86); NIGHT=(.03,.02,.05)
def jit(r,c,a=.14): k=r.uniform(1-a,1+a*.5); return tuple(q*k for q in c)
# ---------------------------------------------------------------- carpentry
def hewn(a,b,w=.2,d=.16,bend=0,seed=0,c=DARK,mat='beam',ts=.75,n=None,taper=1,up=None): # a timber from a to b in the plane of a wall (x,z), d thick, standing out by half of it. Cut with an axe
    r=random.Random(seed*31+int(a[0]*97)+int(a[2]*53)); a,b=V(a),V(b); L=(b-a).length; t=(b-a)/L; f=V(up) if up else V((0,-1,0)); s=t.cross(f).normalized(); n=n or max(3,int(L/.28)); vs=[];uv=[];fs=[]; ch=.022
    prof=[(-w/2+ch,-d/2),(w/2-ch,-d/2),(w/2,-d/2+ch),(w/2,d/2-ch),(w/2-ch,d/2),(-w/2+ch,d/2),(-w/2,d/2-ch),(-w/2,-d/2+ch),(-w/2+ch,-d/2)]; per=[0]
    for p,q in zip(prof,prof[1:]): per.append(per[-1]+math.hypot(q[0]-p[0],q[1]-p[1]))
    o0=r.random()*3
    for j in range(n+1):
        u=j/n; k=1+(taper-1)*u; c0=a+t*L*u+s*(bend*math.sin(pi*u)+(r.uniform(-.008,.008) if 0<j<n else 0));
        for i,(x,y) in enumerate(prof): q=(i%8); e=.006*math.sin(q*2.1+j*1.7+seed); vs.append(c0+s*(x*k+e)-f*(y+e)); uv.append((per[i]/ts+o0,L*u/ts+o0))
    for j in range(n):
        for i in range(8): p=j*9+i; fs.append((p,p+1,p+10,p+9))
    for j,rv in((0,1),(n,0)): q=[j*9+i for i in range(8)]; fs.append(tuple(q[::-1]) if rv else tuple(q))
    o=mk('hw',vs,fs,mat,uv); weld(o,1e-5); fixn(o); sharp(o,32); return T(o,*jit(r,c))
def peg(x,y,z,s=.026): return T(cyl('beam',(x,y,z),(s*2,s*2,.05),(pi/2,0,0),ts=.2,seg=7),.95,.72,.55)
def onwall(L,side): # a wall is drawn as if it were the front, with y=0 its face, and then hung where it belongs
    loc,rot={'f':((0,-D,0),0),'g':((0,-D-JT,0),0),'b':((0,D,0),pi),'r':((W,0,0),pi/2),'l':((-W,0,0),-pi/2)}[side]; return [xf(q,loc,(0,0,rot)) for q in L if q]
def sheet(x0,x1,z0,ztop,holes=(),step=.3,bulge=.035,seed=0,mat='plaster',ts=2.0,c=LIME): # lime and horsehair, with holes left for the windows
    hz=[h for h in holes]; zt=ztop if callable(ztop) else (lambda x:ztop); zm=max(zt(x0+(x1-x0)*i/20) for i in range(21)); sd=V((seed*3.1,seed*1.7,0))
    def cuts(a,b,ks):
        k=sorted({a,b,*[q for q in ks if a<q<b]}); o=[]
        for p,q in zip(k,k[1:]): n=max(1,round((q-p)/step)); o+=[p+(q-p)*i/n for i in range(n)]
        return o+[b]
    X=cuts(x0,x1,[q for h in hz for q in(h[0]-h[1]/2,h[0]+h[1]/2)]); Z=cuts(z0,zm,[q for h in hz for q in(h[2],h[2]+h[3])]); idx={}; vs=[];uv=[];fs=[]
    def vt(i,j):
        if (i,j) not in idx:
            x,z=X[i],min(Z[j],zt(X[i])); e=min(1,min([max(abs(x-h[0])-h[1]/2,(h[2]-z if z<h[2] else z-h[2]-h[3]),0)/.35 for h in hz] or [1])); y=-bulge*e*(.5+noise.fractal(V((x*.8,z*.8,seed))+sd,1.0,2.0,3)*1.5); idx[(i,j)]=len(vs); vs.append((x,y,z)); uv.append((x/ts+seed*.37,z/ts))
        return idx[(i,j)]
    for j in range(len(Z)-1):
        for i in range(len(X)-1):
            cx,cz=(X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2
            if any(abs(cx-h[0])<h[1]/2 and h[2]<cz<h[2]+h[3] for h in hz) or Z[j]>=max(zt(X[i]),zt(X[i+1])): continue
            fs.append((vt(i,j),vt(i+1,j),vt(i+1,j+1),vt(i,j+1)))
    o=mk('sh',vs,fs,mat,uv); weld(o,1e-5); o.data.update();
    if sum(p.normal.y*p.area for p in o.data.polygons)>0: flip(o)
    return T(o,*c)
def stones(x0,x1,z0,z1,rows,seed,y=0,dp=.22,mat='wall',c=STONE,w=(.34,.74)): # field stones, each one picked up by somebody
    r=random.Random(seed); o=[]; zc=z0
    for k in range(rows):
        h=(z1-z0)/rows*r.uniform(.9,1.1) if k<rows-1 else z1-zc; x=x0-(r.uniform(0,.25) if k%2 else 0)
        while x<x1-.06:
            q=min(r.uniform(*w),x1-x+.05); g=rough(box(mat,(0,0,0),(q-.018,dp+r.uniform(-.05,.07),h-.016),ts=1.7,bv=min(.05,h*.2)),.028,3.2,r.randrange(99)); o.append(T(xf(g,(x+q/2,y-.02+r.uniform(-.025,.015),zc+h/2),(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(-.04,.04))),*jit(r,c,.2))); x+=q
        zc+=h
    return o
def curtain(cx,z0,w,h,y,c=(1.1,.3,.26),k=.3): # one each side, tied back, and a frill along the top
    o=[]
    for s in(-1,1):
        vs=[];uv=[];fs=[]; nx,nz=9,9
        for j in range(nz+1):
            v=j/nz; wd=w*k*(.55+.45*abs(v-.36)**.8*1.9 if v>.0 else .9);
            for i in range(nx+1): u=i/nx; vs.append((cx+s*(w/2-wd*u),y-.022*math.sin(u*pi*5+v*2)*(.4+.6*v),z0+h*v)); uv.append((u*.8,v*1.4))
        for j in range(nz):
            for i in range(nx): p=j*(nx+1)+i; fs.append((p,p+1,p+nx+2,p+nx+1))
        q=mk('cu',vs,fs,'flag' if 0 else 'cloth',uv); q.data.update();
        if sum(p.normal.y*p.area for p in q.data.polygons)>0: flip(q)
        o+=[T(q,*c),T(tube([(cx+s*(w/2),y-.02,z0+h*.36),(cx+s*(w/2-w*k*.62),y-.045,z0+h*.34)],[.014,.014],5,2,'brass',.1),1,.85,.5)]
    vs=[];uv=[];fs=[]; n=26
    for j in(0,1):
        for i in range(n+1): u=i/n; vs.append((cx+w*(u-.5),y-.03-.018*math.sin(u*40),z0+h-(0 if j else .13+.03*abs(math.sin(u*pi*6))))); uv.append((u*2,j*.3))
    for i in range(n): fs.append((i,i+1,i+n+2,i+n+1))
    q=mk('fr',vs,fs,'cloth',uv); q.data.update();
    if sum(p.normal.y*p.area for p in q.data.polygons)>0: flip(q)
    return o+[T(q,*[a*1.12 for a in c])]
def shutter(x,z0,w,h,s,seed,c=(.34,.5,.66),cut='moon'): # folded back on the wall. s: which side of the window it is on
    r=random.Random(seed); o=[T(box('planks',(x+(i-1)*w/3,-.055,z0+h/2+r.uniform(-.008,.008)),(w/3-.008,.035,h+r.uniform(-.02,.01)),(0,r.uniform(-.006,.006),0),ts=.7,bv=.006),*jit(r,c,.2)) for i in range(3)]
    o+=[T(box('planks',(x,-.085,z0+h*k),(w*.94,.028,.085),ts=.7,bv=.006),*jit(r,c)) for k in(.14,.86)]
    for k in(.14,.86): o+=[T(tube([(x+s*-w*.54,-.11,z0+h*k),(x-s*w*.1,-.11,z0+h*k),(x+s*w*.22,-.108,z0+h*k),(x+s*w*.33,-.108,z0+h*k+.045),(x+s*w*.25,-.108,z0+h*k+.065)],[.016,.014,.012,.01,.006],5,12,'iron',.2,.5),.9,.9,1.0),T(cyl('iron',(x-s*w*.54,-.07,z0+h*k),(.04,.04,.11),ts=.2,seg=7),.9,.9,1)]
    if cut=='moon': P=[(x+.075*math.cos(a),z0+h*.6+.095*math.sin(a)) for a in [pi*.5+pi*i/9 for i in range(10)]]+[(x+.035*math.cos(a)-.0,z0+h*.6+.095*math.sin(a)) for a in [pi*1.5-pi*i/9 for i in range(1,9)]]
    else: P=[(x+.006*(16*math.sin(t)**3),z0+h*.6+.0066*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in [2*pi*i/20 for i in range(20)]]
    q=mk('mo',[(a,-.0765,b) for a,b in P],[tuple(range(len(P)))],'velvet',smooth=False); q.data.update();
    if q.data.polygons[0].normal.y>0: flip(q)
    boxuv(q,.3); return o+[T(q,*NIGHT),T(tube([(x+s*w*.36,-.03,z0-.02),(x+s*w*.38,-.1,z0-.05),(x+s*w*.34,-.12,z0+.03)],[.011]*3,5,7,'iron',.15),.9,.9,1)]
def sillbox(x,z,w,seed): # what used to be geraniums
    r=random.Random(seed); o=[T(box('planks',(x,-.3,z),(w,.03,.2),(-.08,0,0),ts=.7,bv=.006),*jit(r,(.6,.34,.3))),T(box('planks',(x,-.08,z),(w,.03,.2),ts=.7,bv=.006),.5,.3,.28)]+[T(box('planks',(x+s*w/2,-.19,z),(.03,.24,.2),ts=.7,bv=.006),.55,.32,.3) for s in(-1,1)]
    o+=[T(rough(tube([(x-w/2+.02,-.19,z+.09),(x-w*.2,-.2,z+.12),(x+w*.2,-.19,z+.125),(x+w/2-.02,-.19,z+.09)],[.085,.115,.115,.085],9,14,'snow',.6,.7),.014,6,seed),*SNOW)]+icicles(x-w/2,x+w/2,-.325,z-.09,7,.2,seed)
    for i in range(8):
        a=x+w*(i+.5)/8-w/2+r.uniform(-.03,.03); h=r.uniform(.1,.28); q=V((a+r.uniform(-.06,.06),-.2+r.uniform(-.08,.03),z+.13+h)); o.append(T(tube([(a,-.19,z+.08),(a+r.uniform(-.02,.02),-.2,z+.13+h*.5),q],[.007,.005,.002],4,5,'bark',.2),.8,.62,.55))
        if i%2: o+=[T(prim('sph','wax',tuple(q+V((r.uniform(-.02,.02),-.01,r.uniform(-.03,.01)))),(.034,.034,.034),ts=.1,seg=7),1.2,.12,.12) for _ in range(2)]
    for s in(-1,1): o.append(T(tube([(x+s*w*.34,-.02,z-.26),(x+s*w*.34,-.2,z-.2),(x+s*w*.34,-.3,z-.1)],[.014,.013,.01],5,7,'iron',.2),.9,.9,1))
    return o
def pane(cx,z0,w,h,cols=2,rows=3,y=.13,lead=False): # the light, and what holds the glass
    o=[prim('box','win_amber',(cx,y,z0+h/2),(w,.01,h),ts=.5)]
    o+=[T(box('beam',(cx+s*(w/2-.03),y-.035,z0+h/2),(.06,.06,h),ts=.5,bv=.006),*DARK) for s in(-1,1)]+[T(box('beam',(cx,y-.035,z0+e),(w,.06,.065),ts=.5,bv=.006),*DARK) for e in(.03,h-.03)]
    o+=[T(box('beam',(cx+w*(i/cols-.5),y-.03,z0+h/2),(.055 if i*2==cols else .026,.045 if i*2==cols else .026,h),ts=.5,bv=.004),*DARK) for i in range(1,cols)]+[T(box('beam',(cx,y-.03,z0+h*i/rows),(w,.026,.026),ts=.5,bv=.004),*DARK) for i in range(1,rows)]
    return o
def win(cx,z0,w,h,seed,cols=2,rows=3,shut=None,box_=True,cur=(1.1,.3,.26),glass=True,sill=True,extra=None,cut='moon'): # a hole in the wall and everything round it
    o=[T(box('plaster',(cx+s*(w/2+.005),.1,z0+h/2),(.03,.24,h),ts=1.5,bv=0),.72,.62,.55) for s in(-1,1)]+[T(box('plaster',(cx,.1,z0+h+.005),(w,.24,.03),ts=1.5,bv=0),.6,.52,.48)]
    if glass: o+=pane(cx,z0,w,h,cols,rows)+(curtain(cx,z0+.03,w-.1,h-.06,.07,cur) if cur else [])
    o+=[hewn((cx-w/2-.2,-.03,z0+h+.085),(cx+w/2+.2,-.03,z0+h+.085),.19,.18,.05,seed),hewn((cx-w/2-.075,-.02,z0-.02),(cx-w/2-.06,-.02,z0+h+.02),.13,.14,0,seed+1),hewn((cx+w/2+.075,-.02,z0-.02),(cx+w/2+.06,-.02,z0+h+.02),.13,.14,0,seed+2)]
    if sill: o.append(T(rough(box('flag',(cx,-.07,z0-.045),(w+.36,.36,.09),ts=1.2,bv=.02),.008,4,seed),.85,.82,.92)); o.append(T(rough(tube([(cx-w/2-.1,-.12,z0+.01),(cx,-.13,z0+.02),(cx+w/2+.1,-.12,z0+.01)],[.06,.075,.06],9,12,'snow',.6,.6),.01,6,seed),*SNOW)) if not box_ else None
    o.append(T(rough(tube([(cx-w/2-.2,-.11,z0+h+.19),(cx-w*.2,-.12,z0+h+.235),(cx+w*.2,-.12,z0+h+.235),(cx+w/2+.2,-.11,z0+h+.19)],[.04,.068,.068,.04],9,18,'snow',.6,.9),.009,6,seed+3),*SNOW)); o+=icicles(cx-w/2-.15,cx+w/2+.15,-.135,z0+h+.15,10,.24,seed)
    if shut: o+=shutter(cx-w/2-.17-w*.29,z0-.02,w*.54,h+.06,-1,seed,shut,cut)+shutter(cx+w/2+.17+w*.29,z0-.02,w*.54,h+.06,1,seed+1,shut,cut)
    if box_: o+=sillbox(cx,z0-.14,w+.06,seed)
    return o+(extra or [])
# ---------------------------------------------------------------- the hat it wears
def rp(u,v,s,k=0,off=0): # a point on the roof. u: eaves to ridge, v: front to back. k: on top of the snow. off: below it
    y=-D-.6+(2*D+1.2)*v; x=(W+.62)*(1-u); z=KN-.25+(RG-KN+.25)*u-.34*math.sin(pi*u)*(1-.25*u)+.22*math.sin(v*pi)*-1*u+.09*math.sin(v*9+s)-off
    if k: q=.36*(1-(1-min(1,min(u*9,(1-v)*11,v*11)))**2)**.5*(1+.22*math.sin(v*7+u*5+s)); z+=q*.92; x+=q*.3+(.1*(1-min(1,u*6)) if u<.17 else 0)
    return (s*x,y,z)
def slab(f,g,nx,ny,mat,ts,c,uvf=None): # between two sheets, closed all round
    vs=[];uv=[];fs=[]
    for h in(f,g):
        for j in range(ny+1):
            for i in range(nx+1): q=h(i/nx,j/ny); vs.append(q); uv.append(uvf(q) if uvf else (q[1]/ts,(q[2]+abs(q[0]))/ts))
    m=(nx+1)*(ny+1)
    for k in(0,1):
        for j in range(ny):
            for i in range(nx): a=k*m+j*(nx+1)+i; e=(a,a+1,a+nx+2,a+nx+1); fs.append(e if k==0 else e[::-1])
    for j in range(ny):
        for a in(j*(nx+1),j*(nx+1)+nx): fs.append((a,a+nx+1,m+a+nx+1,m+a))
    for i in range(nx):
        for a in(i,ny*(nx+1)+i): fs.append((a,a+1,m+a+1,m+a))
    o=mk('sl',vs,fs,mat,uv); weld(o,1e-5); fixn(o); return T(o,*c)
def gz(x,v=.07): # how high the gable goes at x before it is inside the straw
    u=max(0,1-abs(x)/(W+.62)); return rp(u,v,1 if x>=0 else -1)[2]-.13
def thatch():
    r=random.Random(12); o=[]
    for s in(-1,1):
        o.append(rough(slab(lambda u,v:rp(u,v,s,0,-.02),lambda u,v:rp(min(1,u+.012),min(.994,max(.006,v)),s,0,.36-.1*u),14,30,'straw',.9,THAT),.02,2.2,3+s))
        for i in range(96): # the cut edge at the eaves
            v=(i+.5)/96; a=V(rp(0,v,s,0,.02)); L=r.uniform(.3,.46); o.append(T(tube([a+V((s*-.1,0,.02)),a+V((s*(.02+r.uniform(-.02,.03)),r.uniform(-.03,.03),-L*.55)),a+V((s*(.0+r.uniform(-.05,.05)),r.uniform(-.05,.05),-L))],[.05,.045,.012],5,4,'straw',.35),*jit(r,THAT,.3)))
        for g in(0,1): # and up the gables
            for i in range(44): u=(i+.5)/44; a=V(rp(u,g,s,0,.02)); sg=-1 if g==0 else 1; o.append(T(tube([a+V((0,-sg*.1,0)),a+V((0,sg*.03,-.14)),a+V((r.uniform(-.03,.03),sg*r.uniform(-.02,.04),-r.uniform(.24,.34)))],[.05,.044,.014],5,4,'straw',.35),*jit(r,THAT,.3)))
        # split hazel, pegged down in a zigzag where the snow has slid off the edge of it
        for k in range(16): v0,v1=k/16,(k+1)/16; A,B_,C_=[V(rp(u,v,s,0,-.035)) for u,v in((.0,v0),(.05,(v0+v1)/2),(.0,v1))]; o.append(T(tube([A,B_,C_],[.016]*3,5,6,'beam',.3),.9,.62,.45))
    return o
def verge(y,sg): # boards up the gable with a pattern cut along the edge, and a hand at the top of them
    o=[]
    for s in(-1,1):
        vs=[];uv=[];fs=[]; n=44
        for i in range(n+1): u=i/n; q=rp(u,0 if sg<0 else 1,s,0,.2); w=.2+.075*abs(math.sin(u*pi*9)); vs+=[(q[0],y,q[2]+.1),(q[0],y,q[2]-w)]; uv+=[(u*6,0),(u*6,.35)]
        for i in range(n): a=2*i; fs.append((a,a+2,a+3,a+1))
        b=mk('vb',vs,fs,'beam',uv); mod(b,'SOLIDIFY',thickness=.06,offset=0); fixn(b); o.append(T(sharp(b,40),*DARK2))
        for i in range(9): u=(i+.5)/9; q=rp(u,0 if sg<0 else 1,s,0,.2); o.append(T(cyl('beam',(q[0],y+sg*.035,q[2]-.07),(.085,.085,.03),(pi/2,0,0),ts=.2,seg=10),.95,.62,.45))
    z=rp(1,0 if sg<0 else 1,1)[2]; o+=[T(lathe([(.0,-.34),(.05,-.3),(.085,-.2),(.05,-.1),(.06,.02),(.1,.1),(.07,.2),(.04,.3),(.05,.42)],14,'beam',.4),*DARK2)]; xf(o[-1],(0,y+sg*.02,z+.08))
    h=[T(blob([sph((0,0,.52),.075,(1,.7,1.1))]+[caps((.028*(i-1.5),0,.57),(.05*(i-1.5),-.02*sg*0,.7-.02*abs(i-1.5)),.021,.014) for i in range(4)]+[caps((.06,0,.5),(.115,0,.6),.022,.015)],.014,420,'beam',.3),.9,.62,.5)]; return o+[xf(q,(0,y+sg*.02,z+.1)) for q in h]
def stack(): # bricks laid by somebody who would not be hurried, going round as they go up
    x,y=1.9,.8; o=[T(box('brick',(x,y,4.45),(.9,.9,1.6),ts=1.3,bv=.02),.95,.72,.68),T(box('brick',(x,y,5.28),(1.02,1.02,.12),ts=1.3,bv=.02),1.0,.78,.72)]
    o.append(T(xf(lathe([(.36,5.3),(.36,5.6),(.345,5.9),(.34,6.2),(.35,6.42)],40,'brick',1.1,mod=lambda a,t,r,z:(r*(1+.13*abs(math.cos(2*(a+(z-5.3)*1.5)))-.05),z)),(x,y,0)),1.0,.72,.66)); o+=[T(xf(lathe([(.34,z-.04),(r_,z-.035),(r_+.012,z),(r_,z+.035),(.34,z+.04)],26,'brick',1.1),(x,y,0)),1.05,.78,.7) for r_,z in((.4,5.36),(.42,6.44),(.47,6.52),(.5,6.61))]
    for k,(a,b,h) in enumerate(((-.17,-.06,.42),(.18,.08,.54))): o.append(T(xf(lathe([(.14,0),(.15,.05),(.12,.1),(.115,h-.08),(.145,h-.05),(.145,h),(.11,h),(.1,h-.2)],16,'brick',.5),(x+a,y+b,6.64)),1.15,.62,.5))
    # something for the Glass to hear with. It has been leant on by the wind
    o+=[T(tube([(x+.42,y+.3,5.5),(x+.46,y+.34,7.0),(x+.58,y+.4,8.25)],[.018,.016,.012],6,10,'iron',.3),.85,.88,1)]+[T(tube([(x+.58-L,y+.4-.3*L,z),(x+.58,y+.4,z+.01),(x+.58+L,y+.4+.3*L,z-.03)],[.008,.01,.008],5,5,'iron',.3),.85,.88,1) for L,z in((.52,8.18),(.42,7.98),(.33,7.8))]+[T(tube([(x+.5,y+.1,7.62),(x+.56,y+.38,7.64),(x+.6,y+.72,7.66)],[.008]*3,5,4,'iron',.3),.85,.88,1)]+[T(xf(lathe([(.465+.01*i,0),(.475+.01*i,.03)],20,'iron',.3),(x,y,z)),.8,.8,.95) for i,z in((0,5.75),(0,6.25))]
    o+=[T(rough(tube([(x+.42*math.sin(a),y+.42*math.cos(a),6.7) for a in [i*pi/8 for i in range(17)]],[.12]*17,9,34,'snow',.7),.02,5,2),*SNOW),T(rough(tube([(x+.62*math.sin(a)*(1+.12*math.cos(4*a)),y+.62*math.cos(a)*(1+.12*math.cos(4*a)),5.3) for a in [i*pi/8 for i in range(17)]],[.13]*17,8,34,'snow',.7),.03,5,4),*SNOW)]+icicles(x-.3,x+.3,y-.5,6.6,9,.42,4); return o
def dormer(s,y,seed): # somebody looking out from under a fringe. s: which side of the roof
    xf0=3.36; z0=4.0; w,h=.78,.72; L=[]; L+=[sheet(-w/2-.16,w/2+.16,z0-.7,lambda x:z0+h+.46-.78*abs(x),[(0,w,z0,h)],.25,.01,seed)]+win(0,z0,w,h,seed,2,2,None,False,(.5,.62,1.1))
    L+=[T(box('plaster',(q*(w/2+.16),.9,z0+.1),(.05,1.8,1.5),ts=2,bv=0),*[a*.9 for a in LIME]) for q in(-1,1)]+[hewn((q*(w/2+.16),-.01,z0-.3),(q*(w/2+.16),-.01,z0+h+.24),.11,.1,0,seed+9) for q in(-1,1)]
    def f(u,v,q,t,lift): b=w/2+.42; x=q*b*(1-u); return (x,-.34+2.3*v,z0+h+.06+.5*u-.07*math.sin(pi*u)+lift*(1 if t else 0)*(min(1,(u*5+.15)*1)*min(1,(v*12+.1)))**.5+(0 if t else -.14))
    for q in(-1,1): L+=[slab(lambda u,v:f(u,v,q,0,0) if 0 else (f(u,v,q,0,0)[0],f(u,v,q,0,0)[1],f(u,v,q,0,0)[2]+.14),lambda u,v:f(u,v,q,0,0),6,10,'straw',.9,THAT),rough(slab(lambda u,v:f(u,v,q,1,.24),lambda u,v:f(u,v,q,1,0),8,14,'snow',1.1,SNOW,uvf=lambda c:(c[0]/1.3,c[1]/1.3)),.012,3,seed)]+[T(x,1,1,1) for x in []]
    L+=icicles(-w/2-.3,w/2+.3,-.34,z0+h+.0,12,.3,seed); rot=pi/2 if s>0 else -pi/2; return [xf(q,(s*xf0,y,0),(0,0,rot)) for q in L]
# ---------------------------------------------------------------- who is in
def mrbrack(cx,z0,y): # in the kitchen window, with the paper. He has got to page four
    k=lambda o:T(o,*NIGHT); o=[k(prim('sph','velvet',(cx+.02,y,z0+.60),(.25,.05,.29),ts=.3,seg=14)),k(prim('sph','velvet',(cx+.11,y,z0+.6),(.07,.04,.055),ts=.3,seg=8)),k(box('velvet',(cx,y,z0+.735),(.3,.04,.05),ts=.3,bv=.01)),k(box('velvet',(cx+.13,y,z0+.715),(.14,.04,.02),ts=.3,bv=.004)),k(blob([sph((cx-.02,y,z0+.1),.27,(1,.16,.95)),sph((cx-.03,y,z0+.32),.2,(1,.18,.9))],.02,300,'velvet',.3)),k(tube([(cx+.1,y-.01,z0+.3),(cx+.24,y-.02,z0+.2),(cx+.36,y-.02,z0+.33)],[.055,.05,.035],7,8,'velvet',.3,.6))]
    o+=[T(mk('pp',[(cx+.3,y-.03,z0+.16),(cx+.62,y-.05,z0+.2),(cx+.6,y-.05,z0+.62),(cx+.3,y-.03,z0+.6)],[(0,1,2,3)],'paper',[(0,0),(1,0),(1,1),(0,1)],False),1.15,.72,.36)];
    if o[-1].data.polygons[0].normal.y>0: flip(o[-1])
    o+=[k(box('velvet',(cx+.45,y-.052,z0+.56-.05*i),(.2,.003,.014),(0,-.1,0),ts=.1,bv=0)) for i in range(7)]+[k(box('velvet',(cx-.27,y+.01,z0+.35),(.045,.03,.85),ts=.3,bv=.01))]
    # the kettle is on. It is always on
    x=cx-.66; o+=[k(xf(lathe([(.0,0),(.12,0),(.15,.06),(.13,.16),(.05,.21),(.0,.215)],14,'velvet',.3),(x,y,z0+.05),(0,0,0),(1,.3,1))),k(tube([(x+.12,y,z0+.1),(x+.2,y,z0+.15),(x+.23,y,z0+.22)],[.025,.018,.014],6,5,'velvet',.3,.5)),k(tube([(x-.1,y,z0+.2),(x-.06,y,z0+.32),(x+.06,y,z0+.32),(x+.1,y,z0+.2)],[.01]*4,5,10,'velvet',.3)),k(box('velvet',(cx-.5,y,z0+.02),(.75,.03,.06),ts=.3,bv=0))]
    return o
def catsil(x,z,y): k=lambda o:T(o,*NIGHT); return [k(blob([sph((x,y,z+.13),.12,(.85,.2,1.05)),sph((x+.02,y,z+.3),.075,(1,.3,.95))],.014,260,'velvet',.3))]+[k(mk('ear',[(x+.02+s*.07,y,z+.33),(x+.02+s*.015,y,z+.36),(x+.02+s*.062,y,z+.42)],[(0,1,2),(2,1,0)],'velvet',[(0,0),(1,0),(0,1)],False)) for s in(-1,1)]+[k(tube([(x-.08,y,z+.04),(x-.19,y,z+.02),(x-.22,y,z+.1),(x-.17,y,z+.16)],[.02,.02,.018,.012],6,10,'velvet',.3,.5))]
def tipsy(L): # nobody had a level
    for o in L: warp(o,lambda c:(c.x+.03*max(0,c.z-2.4)**1.25+.02*math.sin(c.z*1.3+c.y*.5)*min(1,c.z/2),c.y+.02*math.sin(c.z*1.1+c.x*.7)*min(1,c.z/2),c.z+.035*math.sin(c.x*.85+.6)*min(1,max(0,c.z)/2.5)+.025*math.sin(c.y*.9)*min(1,max(0,c.z)/2.5)))
    return L
def oven(): # the bread oven, from behind. It is the warmest thing in the garden, so nothing has settled on it but the cat
    x,y=W+.12,-1.95; r=random.Random(8); o=[T(rough(blob([sph((x,y,.72),.84,(.98,.95,1.0)),sph((x-.25,y,.5),.9,(.7,.95,1.1))],.06,900,'plaster',1.4,2),.03,1.6,4),1.0,.84,.7)]
    for k in range(3): o+=[T(xf(rough(box('wall',(0,0,0),(.34,.2,.2),ts=1.5,bv=.035),.015,3,k*9+i),(x+math.sin(a)*(.9-.02*k),y-math.cos(a)*(.88-.02*k),.1+.205*k),(0,0,a),1),*jit(r,STONE,.2)) for i,a in enumerate([pi*(j+.5*(k%2)+.25)/9 for j in range(9)])]
    o+=[T(tube([(x+.34,y,1.45),(x+.36,y,1.9),(x+.34,y,2.35)],[.085,.08,.08],12,6,'iron',.4),.85,.85,1),T(xf(lathe([(.0,.16),(.15,.02),(.16,0),(.0,.0)],14,'iron',.3),(x+.34,y,2.42)),.85,.85,1)]+[T(tube([(x+.34+.07*math.sin(a),y+.07*math.cos(a),2.33),(x+.34+.07*math.sin(a),y+.07*math.cos(a),2.44)],[.008,.008],4,2,'iron',.2),.85,.85,1) for a in(0,2.1,4.2)]
    return o+[T(box('flag',(x+.1,y,1.5),(.5,.42,.05),(.0,.12,.1),ts=.8,bv=.015),.7,.6,.6)]
def vane(): # somebody asked the smith for a cockerel, and he had only ever had a cat
    z=rp(1,1,1)[2]+.95; y=D+.66; P=[(-.34,0),(-.3,.1),(-.18,.17),(.06,.17),(.14,.24),(.15,.34),(.2,.28),(.26,.33),(.29,.22),(.26,.13),(.2,.1),(.2,-.06),(.15,-.06),(.14,.04),(-.14,.04),(-.17,-.06),(-.22,-.06),(-.22,.06),(-.28,.0),(-.42,.12),(-.44,.3),(-.48,.3),(-.47,.1)]
    b=mk('cat',[(a,0,b_) for a,b_ in P],[tuple(range(len(P)))],'iron',smooth=False); mod(b,'SOLIDIFY',thickness=.022,offset=0); boxuv(b,.4); bm=bmesh.new(); bm.from_mesh(b.data); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(b.data); bm.free(); fixn(b); sharp(b,30)
    o=[T(xf(b,(0,0,z+.28),(0,0,.5)),.6,.62,.75),T(tube([(0,0,z-.5),(0,0,z+.26)],[.016,.012],6,3,'iron',.3),.8,.8,.95)]+[T(tube([(-.26*c,-.26*s_,z),(.26*c,.26*s_,z)],[.009,.009],5,2,'iron',.3),.8,.8,.95) for c,s_ in((1,0),(0,1))]+[T(prim('sph','brass',(0,0,z+.12),(.09,.09,.09),ts=.2,seg=10),1,.85,.5)]
    return [xf(q,(0,y,0)) for q in o]
@p12(aod=.95,ground=True,floor=.34,cut=.75,rays=20)
def ds_house():
    R_=random.Random(5); o=[]; WH=1.25
    # what it stands on
    for side,x1,sd in(('f',W,1),('b',W,2),('r',D,3),('l',D,4)): o+=onwall(stones(-x1-.1,x1+.1,-.35,.72,3,sd,y=-.04),side)
    o+=[T(box('wall',(0,0,.15),(2*W-.05,2*D-.05,1.1),ts=2,bv=0),.5,.5,.6)]
    # the walls
    F=[(-2.35,1.1,1.05,WH),(2.35,1.1,1.05,WH)]; o+=onwall([sheet(-W,W,.62,3.06,F,.3,.03,1)],'f')
    RT=[(.9,1.0,1.05,1.2)]; o+=onwall([sheet(-D,D,.62,3.2,RT,.3,.04,2)],'r'); LT=[(.6,1.0,1.05,1.2)]; o+=onwall([sheet(-D,D,.62,3.2,LT,.3,.04,3)],'l')
    BK=[(1.25,1.9,1.0,1.3),(-.35,.42,1.5,.5)]; o+=onwall([sheet(-W,W,.62,3.06,BK,.3,.04,4)],'b')
    # the gables. The front one leans out to see who it is
    G=[(0,1.2,3.75,1.35),(-1.48,.62,3.62,.86),(1.48,.62,3.62,.86)]; o+=onwall([sheet(-W-.06,W+.06,2.98,lambda x:gz(x,.05),G,.3,.03,5)],'g'); GB=[(0,.9,3.7,1.0)]; o+=onwall([sheet(-W,W,2.98,lambda x:gz(x,.93),GB,.3,.03,6)],'b')
    o+=[T(box('planks',(0,-D-JT/2+.02,2.99),(2*W+.1,JT+.06,.05),ts=1,bv=0),.45,.34,.34)]
    # the frame of it
    for side,hw,mid in(('f',W,(-1.36,-.78,.78,1.36)),('b',W,(-2.6,-1.06,.12,2.42)),('r',D,(-.1,1.9,-1.6)),('l',D,(-.3,1.5,-1.7))):
        q=[hewn((s*(hw-.02),-.03,.66),(s*(hw-.02),-.03,3.12),.27,.24,.0,3+k,DARK) for k,s in enumerate((-1,1))]+[hewn((x,-.02,.7),(x+R_.uniform(-.04,.04),-.02,3.05),.17,.15,R_.uniform(-.03,.03),7+i) for i,x in enumerate(mid)]
        q+=[hewn((-hw-.05,-.03,.74),(hw+.05,-.03,.74),.2,.2,0,11),hewn((-hw-.05,-.04,2.98),(hw+.05,-.04,2.98),.24,.24,-.02,12)]
        for s in(-1,1): q+=[hewn((s*(hw-.16),-.01,1.95),(s*(hw-.82),-.01,2.9),.14,.12,s*.09,13+s)]
        q+=[peg(x+d_,-.1,z) for x in mid for z in(.78,2.94) for d_ in(-.03,.035)]; o+=onwall(q,side)
    o+=onwall([hewn((-3.5,-.01,.84),(-2.98,-.01,1.0),.11,.1,0,90) if 0 else None,hewn((.9,-.01,.86),(1.32,-.01,2.9),.13,.11,.05,21),hewn((-.9,-.01,.86),(-1.32,-.01,2.9),.13,.11,-.05,22)],'f')
    # gable timbers
    def gab(hs,v,side,king):
        q=[hewn((-W-.16,-.03,3.1),(W+.16,-.03,3.1),.26,.22,0,31),hewn((-1.52,-.02,5.22),(1.52,-.02,5.22),.19,.17,.03,32) if side=='g' else hewn((-1.78,-.02,4.92),(1.78,-.02,4.92),.19,.17,.03,32),hewn((0,-.02,5.25 if side=='g' else 4.95),(0,-.02,gz(0,v)+.02),.19,.17,0,33)]
        for s in(-1,1):
            q+=[hewn((s*.78,-.02,3.2),(s*.78,-.02,5.16 if side=='g' else 4.88),.15,.15,0,34),hewn((s*(W-.55),-.01,3.2),(s*2.06,-.01,4.3),.15,.13,s*.1,36+s),hewn((s*1.5,-.01,5.3 if side=='g' else 5.0),(s*.12,-.01,6.15),.13,.12,-s*.12,38+s)]
            q+=[hewn((s*2.3,-.01,3.2),(s*2.3,-.01,gz(2.3,v)),.14,.13,0,40+s),hewn((s*(W-.3),-.01,3.24),(s*(W-.32),-.01,gz(W-.32,v)),.13,.12,0,44+s)]
            n=9;
            for i in range(n): a=rp(.06+.9*i/n,v,s,0,.36); b=rp(.06+.9*(i+1)/n,v,s,0,.36); q.append(hewn((a[0],-.03,a[2]),(b[0],-.03,b[2]),.17,.16,0,50+i,n=2))
        q+=[peg(s*.78+d_,-.1,z) for s in(-1,1) for z in(3.14,) for d_ in(-.035,.035)]; return q
    o+=onwall(gab(W,.05,'g',1),'g')+onwall(gab(W,.95,'b',0),'b')
    # joists, with their ends showing, and a bracket under every other one
    for i in range(11): x=-W+.16+(2*W-.32)*i/10; o.append(T(box('beam',(x,-D-JT/2-.06,2.9),(.15,JT+.2,.16),ts=.6,bv=.02),*jit(R_,DARK)))
    for x in(-W+.1,-1.42,1.42,W-.1): o.append(T(tube([(x,-D-.02,2.36),(x,-D-.07,2.56),(x,-D-.16,2.74),(x,-D-JT-.05,2.84)],[.075,.07,.07,.08],8,12,'beam',.5),*DARK2)); o.append(T(prim('sph','beam',(x,-D-.07,2.32),(.15,.13,.15),ts=.3,seg=10),*DARK2))
    # windows
    sh=(.55,1.05,1.25); o+=onwall(win(-2.35,1.05,1.1,WH,61,2,3,sh,True,extra=catsil(-2.14,1.11,.03))+win(2.35,1.05,1.1,WH,64,2,3,sh,True,extra=[T(cyl('wax',(2.62,.03,1.17),(.045,.045,.15),ts=.2,seg=8),1,.9,.7),T(prim('sph','glow_amber',(2.62,.03,1.28),(.035,.03,.07),ts=.1,seg=7),1,1,1)]),'f')
    o+=onwall(win(.9,1.05,1.0,1.2,71,2,3,(1.15,.5,.5),True,(.45,.6,1.0),cut='heart'),'r')+onwall(win(.6,1.05,1.0,1.2,74,2,3,(1.15,.5,.5),True,(.9,.75,.4),cut='heart'),'l')
    o+=onwall(win(1.25,1.0,1.9,1.3,77,4,3,None,True,(.95,.9,.8),extra=mrbrack(1.3,1.03,.045))+win(-.35,1.5,.42,.5,79,1,1,None,False,None),'b')+onwall(win(0,3.7,.9,1.0,81,2,2,None,False,(1.0,.5,.3)),'b')
    o+=onwall([q for s in(-1,1) for q in win(s*1.48,3.62,.62,.86,83+s,2,3,None,False,(1.1,.3,.26))]+win(0,3.75,1.2,1.35,88,2,3,None,False,glass=False),'g')
    # the room behind the one in the middle, for when it is open
    y0=-D-JT; o+=[T(box('wallpaper',(s*.72,y0+.72,4.45),(.06,1.1,1.7),ts=1.2,bv=0),.9,.62,.46) for s in(-1,1)]+[T(box('planks',(0,y0+.72,z),(1.5,1.1,.06),ts=1,bv=0),.6,.4,.3) for z in(3.66,5.2)]+[prim('box','win_amber',(0,y0+1.26,4.45),(1.46,.03,1.6),ts=.6)]
    # a light at the very top, for the owls
    o+=onwall([T(xf(lathe([(.17,0),(.25,-.01),(.27,.05),(.25,.1),(.17,.11)],20,'beam',.4),(0,-.0,5.72),(pi/2,0,0)),*DARK2),xf(prim('cyl','win_amber',(0,0,0),(.34,.34,.02),(pi/2,0,0),.3,seg=20),(0,-.03,5.72)),T(box('beam',(0,-.05,5.72),(.03,.03,.36),ts=.3,bv=0),*DARK2),T(box('beam',(0,-.05,5.72),(.36,.03,.03),ts=.3,bv=0),*DARK2)],'g') if 0 else []
    o+=thatch()+verge(-D-.66,-1)+verge(D+.66,1)+stack()+dormer(-1,.35,91)+dormer(1,-1.3,95)
    o+=oven()+vane()
    # and the snow on it, which is how anybody knew it was there
    for s in(-1,1): o.append(slab(lambda u,v:rp(u,v,s,1),lambda u,v:rp(u,v,s,0,-.02),26,30,'snow',1.1,SNOW,uvf=lambda q:((.82*(q[2]-abs(q[0]))*.71+.57*q[1])/1.5,(.82*q[1]-.57*(q[2]-abs(q[0]))*.71)/1.5))); o+=icicles(-D-.5,D+.5,s*(W+.66),KN-.34,40,.66,2+s,'y')
    o.append(T(rough(tube([(0,-D-.75,RG+.05),(0,-1.5,RG-.2),(0,1.5,RG-.24),(0,D+.7,RG+.02)],[.2,.26,.26,.18],12,30,'snow',1.0,.8),.04,1.6,3),*SNOW))
    for y in(-D-.7,D+.7):
        for s in(-1,1): o.append(T(rough(tube([rp(.02+.96*i/12,0 if y<0 else 1,s,0,-.02) for i in range(13)],[.1+.02*math.sin(i*2) for i in range(13)],8,30,'snow',.8),.018,3,5),*SNOW))
    o+=[T(rough(tube([(-W-.1,-D-JT-.16,3.26),(-1.9,-D-JT-.18,3.27),(-.9,-D-JT-.15,3.26)],[.05,.07,.05],8,16,'snow',.8,.8),.01,5,8),*SNOW),T(rough(tube([(.9,-D-JT-.15,3.26),(1.9,-D-JT-.18,3.27),(W+.1,-D-JT-.16,3.26)],[.05,.07,.05],8,16,'snow',.8,.8),.01,5,9),*SNOW)]+icicles(-W,W,-D-JT-.17,3.0,34,.3,9)
    # where it has blown up against the stones
    def ring_(x0,y0,x1,y1,n,sd,h=.4): q=random.Random(sd); return [(x0+(x1-x0)*(i+.5)/n+q.uniform(-.06,.06),y0+(y1-y0)*(i+.5)/n+q.uniform(-.06,.06),.5*q.uniform(.8,1.3),.5*q.uniform(.8,1.3),h*q.uniform(.5,1.35)) for i in range(n)]
    o+=[drift(L,.075,t,.03) for L,t in((ring_(-W,-D-.16,-1.25,-D-.16,6,1,.34),620),(ring_(1.25,-D-.16,W,-D-.16,6,2,.34),620),(ring_(W+.12,-D,W+.12,D,13,3),1100),(ring_(-W-.12,-D,-W-.12,D,13,4),1100),(ring_(-W,D+.12,.9,D+.12,10,5),900),(ring_(2.5,D+.12,W,D+.12,4,6),420))]
    return tipsy([q for q in o if q])
# ---------------------------------------------------------------- the window in the middle: shut, and open
@p12(aod=.4,ground=False,floor=.5,cut=.6)
def ds_hsash(): return tipsy([xf(q,(0,-D-JT,0)) for q in pane(0,3.75,1.2,1.35,2,3)+curtain(0,3.78,1.1,1.29,.07)])
@p12(aod=.4,ground=False,floor=.5,cut=.6)
def ds_hopen():
    o=[]
    for s in(-1,1): L=pane(0,0,.6,1.33,1,3,0)[1:]+[T(box('ice',(0,.005,.665),(.52,.008,1.25),ts=.8,bv=0),.8,.8,.9)] if 0 else pane(0,0,.6,1.33,1,3,0)[1:]; [xf(q,(-s*.3,0,0),(0,0,0)) for q in L]; o+=[xf(q,(s*.62,-.02,3.76),(0,0,s*1.95)) for q in L]
    return tipsy([xf(q,(0,-D-JT,0)) for q in o+curtain(0,3.78,1.1,1.29,.07,k=.2)])
# ---------------------------------------------------------------- what leans against it, hangs on it and is stacked up by it. Snow is laid on these by snowcaps.py
def shingles(x0,x1,z0,z1,y0,y1,seed,rows=7,axis='y',c=(.6,.46,.5)): # a lean-to roof from (x0,z0) at the wall down to (x1,z1)
    r=random.Random(seed); o=[]; n=rows; L=math.hypot(x1-x0,z1-z0); a=math.atan2(z1-z0,x1-x0)
    for k in range(n):
        u=(k+.5)/n; y=y0-(.09 if k%2 else 0)
        while y<y1: w=r.uniform(.15,.26); o.append(T(xf(box('shingle',(0,0,0),(L/n*1.45,w-.012,.028),ts=.8,bv=.005),(x0+(x1-x0)*u,y+w/2,z0+(z1-z0)*u+.03+r.uniform(0,.012)),(r.uniform(-.03,.03),-a-.07*(1 if x1>x0 else -1),0)),*jit(r,c,.3))); y+=w
    return o
def logs(x,y0,y1,z0,rows,seed,L=.78,d=.215,ax='x'): # split and stacked, the round side down
    r=random.Random(seed); o=[]; 
    for j in range(rows):
        n=int((y1-y0)/d)-(j%2)
        for i in range(n):
            k=r.uniform(.078,.112); y=y0+d*(i+.5+.5*(j%2))+r.uniform(-.015,.015); z=z0+.09+j*.186+r.uniform(-.01,.01); half=r.random()<.45; q=cyl('beam',(0,0,0),(2*k,2*k,L*r.uniform(.94,1.04)),ts=.34,seg=9)
            if half: bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(math.cos(i*2.1),math.sin(i*2.1),0),clear_outer=True); bmesh.ops.holes_fill(bm,edges=bm.edges[:]); bm.to_mesh(q.data); bm.free(); boxuv(q,.34); sharp(q,35)
            q=xf(q,(x+r.uniform(-.04,.04),y,z) if ax=='x' else (y,x+r.uniform(-.04,.04),z),(0,pi/2,r.uniform(-.04,.04)) if ax=='x' else (pi/2,0,r.uniform(-.04,.04))); o.append(T(q,*jit(r,(.98,.74,.56),.28)))
    return o
def broom(x,y,a=(0,0,0)): r=random.Random(3); q=[T(tube([(0,0,.3),(.01,0,.9),(0,0,1.55)],[.017,.016,.015],6,5,'beam',.3),.95,.7,.5)]+[T(tube([(0,0,.5),(.06*math.cos(i*.7),.06*math.sin(i*.7),.28),(.1*math.cos(i*.7)*r.uniform(.7,1.2),.1*math.sin(i*.7)*r.uniform(.7,1.2),.0)],[.012,.01,.003],4,4,'bark',.2),.75,.55,.45) for i in range(18)]+[T(lathe([(.05,.42),(.058,.46),(.05,.5)],10,'straw',.1),1,.8,.5)]; return [xf(e,(x,y,0),a) for e in q]
def shovel(x,y,a=(0,0,0)): q=[T(tube([(0,0,.3),(0,0,1.0),(0,0,1.4)],[.018,.017,.017],6,4,'beam',.3),.95,.7,.5),T(box('beam',(0,0,1.42),(.2,.035,.035),ts=.3,bv=.01),.95,.7,.5),T(rough(box('planks',(0,-.02,.18),(.36,.03,.4),(.08,0,0),ts=.5,bv=.008),.004,5,1),.8,.58,.46),T(box('iron',(0,-.012,-.015),(.37,.04,.05),(.08,0,0),ts=.3,bv=.008),.9,.9,1)]; return [xf(e,(x,y,.03),a) for e in q]
@p12(aod=.8,floor=.34,cut=.9,rays=20)
def ds_hbits():
    r=random.Random(17); o=[]
    # the log store, round the side
    X=-W-.06; o+=[hewn((X-1.22,y,-.1),(X-1.24,y,1.98),.13,.13,0,3+i,up=(-1,0,0)) for i,y in enumerate((1.0,2.02,3.04))]+[hewn((X-1.24,.86,1.98),(X-1.24,3.18,1.98),.13,.13,0,8,up=(-1,0,0)),hewn((X-.02,.86,2.5),(X-.02,3.18,2.5),.12,.12,0,9,up=(-1,0,0))]+[hewn((X-.04,y,2.52),(X-1.42,y,1.98),.09,.1,0,20+i,up=(0,-1,0)) for i,y in enumerate((.95,1.66,2.38,3.1))]
    o+=shingles(X+.02,X-1.5,2.62,2.02,.8,3.24,5,8)+logs(X-.62,1.08,1.98,.02,8,1)+logs(X-.62,2.06,2.98,.02,6,2)+[T(box('planks',(X-.62,y,.02),(.95,.08,.06),ts=.7),.6,.45,.42) for y in(1.1,1.9,2.1,2.9)]
    # an old basket of kindling on top of the short end
    o+=[T(xf(lathe([(.15,0),(.2,.03),(.24,.24),(.225,.25),(.19,.05)],16,'straw',.3),(X-.6,2.5,1.24)),.85,.62,.42)]+[T(tube([(X-.6+.1*math.cos(i*1.3),2.5+.1*math.sin(i*1.3),1.27),(X-.6+.2*math.cos(i*1.3+.3),2.5+.2*math.sin(i*1.3+.3),1.62+.04*(i%3))],[.012,.008],5,2,'bark',.2),.8,.6,.5) for i in range(11)]
    # the butt under the downpipe. It went on filling for a while after it was ice
    bx,by=-W-.5,-D+.2; o+=[T(xf(q,(bx,by,.12)),.72,.55,.5) for q in [lathe([(.28,0),(.34,.2),(.36,.47),(.335,.76),(.3,.92),(.27,.92),(.27,.8)],20,'planks',.6)]]+[T(xf(lathe([(a-.004,z-.03),(a+.012,z-.026),(a+.012,z+.026),(a-.004,z+.03)],20,'iron',.4),(bx,by,.12)),.9,.9,1) for a,z in((.325,.14),(.358,.44),(.326,.8))]+[T(box('wall',(bx+sx*.2,by,.05),(.18,.5,.16),ts=1.2,bv=.03),*STONE) for sx in(-1,1)]
    o+=[T(rough(cyl('ice',(bx,by,1.0),(.58,.58,.1),ts=.5,seg=18,bv=.03),.012,5,2),1,1,1)]+[T(tube([(bx+.27*math.sin(a),by-.27*math.cos(a),1.03),(bx+.36*math.sin(a),by-.36*math.cos(a),.95),(bx+.4*math.sin(a),by-.4*math.cos(a),.62),(bx+.385*math.sin(a),by-.385*math.cos(a),1.0-l)],[.05,.055,.045,.004],6,9,'ice',.3),1,1,1) for a,l in((-.5,.62),(-.15,.95),(.25,.8),(.6,.5),(-.95,.4))]
    o+=[T(tube([(-W-.52,by+.02,2.78),(-W-.36,by,2.55),(-W-.16,by,2.35),(-W-.14,by,1.9),(-W-.16,by,1.45),(bx+.16,by,1.28),(bx+.1,by,1.2)],[.045]*7,9,26,'iron',.4),.75,.78,.95)]+[T(lathe([(.05,-.02),(.062,-.015),(.062,.015),(.05,.02)],10,'iron',.2),.9,.9,1)]; xf(o[-1],(-W-.14,by,1.9)); o+=[ice_((bx+.1,by,1.2),(bx+.08,by,1.03),.03,.02,7,4)]
    # by the door: two lamps, a bell, something for boots, and the things everybody has just used
    for s in(-1,1): o+=[T(tube([(s*1.06,-D-.02,2.02),(s*1.06,-D-.2,2.16),(s*1.06,-D-.34,2.14),(s*1.06,-D-.36,2.05)],[.018,.016,.014,.01],6,10,'iron',.2),.85,.88,1),T(tube([(s*1.06,-D-.02,1.86),(s*1.06,-D-.16,1.98),(s*1.06,-D-.2,2.14)],[.012,.012,.01],5,7,'iron',.2),.85,.88,1)]+lantern(1.72,.9,x=s*1.06,y=-D-.36,mat='iron')
    o+=[T(box('iron',(.9,-D-.03,1.5),(.06,.02,.14),ts=.2,bv=.006),.9,.9,1),T(tube([(.9,-D-.04,1.5),(.905,-D-.07,1.3),(.9,-D-.06,1.12)],[.006]*3,4,5,'iron',.2),.9,.9,1),T(prim('sph','brass',(.9,-D-.06,1.1),(.045,.045,.06),ts=.1,seg=8),1,.85,.5)]
    o+=broom(1.42,-D-.3,(-.16,.05,.3))+shovel(-1.38,-D-.34,(-.2,-.05,.1))+[T(box('iron',(-.98,-D-.62,.17),(.3,.02,.05),ts=.2,bv=.004),.9,.9,1)]+[T(tube([(-.98+s*.15,-D-.62,0),(-.98+s*.15,-D-.62,.2),(-.98+s*.2,-D-.62,.24)],[.014,.014,.01],6,5,'iron',.2),.9,.9,1) for s in(-1,1)]
    # a horseshoe the right way up, over the left-hand window, and a wreath somebody has made on the beam
    o+=[T(tube([(-.0+.1*math.cos(a),-D-.2,2.62+.12*math.sin(a)) for a in [pi*.78+pi*1.44*i/12 for i in range(13)]],[.02]*13,6,20,'iron',.2,.5),.85,.88,1)] if 0 else []
    o+=[T(rough(tube([(.33*math.cos(a),-D-JT-.24,5.76+.33*math.sin(a)) for a in [2*pi*i/24 for i in range(25)]],[.06]*25,7,40,'bark',.3,mod=lambda a,t:1+.3*math.sin(a*3+t*90)),.02,7,1),.6,.5,.45)]+[T(tube([(.33*math.cos(a),-D-JT-.28,5.76+.33*math.sin(a)),(.33*math.cos(a)+.11*math.cos(a+k),-D-JT-.33,5.76+.33*math.sin(a)+.11*math.sin(a+k))],[.022,.003],4,3,'fir',.1),1,1,1) for i in range(34) for a,k in [(2*pi*i/34,1.1*(-1)**i)]]+[T(prim('sph','wax',(.33*math.cos(a),-D-JT-.33,5.76+.33*math.sin(a)),(.05,.05,.05),ts=.1,seg=8),1.25,.14,.12) for a in(.3,.5,1.5,2.2,2.4,3.7,4.5,4.7,5.6)]+[xf(q,(0,-D-JT-.33,5.43)) for q in bow(0,0,0,.11,(1.2,.2,.2))]
    # a rose that went up the front and then thought better of it
    def stem(P,a,b,n,k): 
        L=[T(tube(P,[a,(a+b)/2,b],6,n,'bark',.25),.62,.48,.46)]; C=catmull(P,n*2)
        for i in range(2,n*2-1,2): q=C[i]; L.append(T(tube([q,q+V((r.uniform(-.13,.13),-r.uniform(.02,.1),r.uniform(-.03,.14)))],[.007,.001],4,3,'bark',.2),.7,.5,.45))
        for i in range(3,n*2-1,5): q=C[i]+V((r.uniform(-.06,.06),-.06,r.uniform(-.05,.05))); L.append(T(prim('sph','wax',tuple(q),(.036,.036,.045),ts=.1,seg=7),1.2,.2,.1))
        return L
    y=-D-.13; o+=stem([(3.62,y-.08,0),(3.56,y-.03,1.1),(3.5,y,2.1),(3.3,y-.04,2.72)],.045,.022,14,1)+stem([(3.5,y,1.9),(3.1,y-.06,2.56),(2.3,y-.1,2.68),(1.55,y-.06,2.6)],.028,.008,14,2)+stem([(3.56,y-.02,1.3),(3.34,y-.05,1.7),(3.42,y-.04,2.3)],.022,.008,8,3)+stem([(3.3,y-.04,2.72),(3.5,y-.16,3.1),(3.3,y-.2,3.6),(2.7,y-.2,3.72)],.02,.006,12,4)
    # coal goes in here, at the kitchen end
    cx,cy=W+.48,2.55; o+=[T(box('brick',(cx,cy+s*.56,.16),(.95,.12,.42),ts=1,bv=.02),.85,.66,.66) for s in(-1,1)]+[T(box('brick',(cx+.45,cy,.1),(.1,1.2,.3),ts=1,bv=.02),.85,.66,.66)]+[T(box('planks',(cx,cy+s*.27,.42),(1.02,.52,.05),(0,.34,0),ts=.9,bv=.008),*jit(r,(.5,.52,.42))) for s in(-1,1)]+[T(box('iron',(cx+.1,cy+s*.27,.43),(.6,.05,.03),(0,.34,0),ts=.3,bv=.004),.85,.88,1) for s in(-1,1)]+[T(tube([(cx+.3,cy+s*.08,.37),(cx+.34,cy+s*.08,.42),(cx+.4,cy+s*.08,.34)],[.012]*3,5,6,'iron',.2),.85,.88,1) for s in(-1,1)]
    # ---- and round the back. The kitchen door
    B=[]; dx=-1.86; B+=[T(box('planks',(dx+(i-1.5)*.235,-.05,z),(.225,.06,h),ts=.8,bv=.008),*jit(r,(.36,.56,.5),.16)) for i in range(4) for z,h in((.78,.96),(1.78,.98))]+[T(box('planks',(dx,-.1,z),(.9,.035,.1),ts=.7,bv=.006),.3,.46,.42) for z in(.48,1.08,1.48,2.06)]
    B+=[hewn((dx+s*.55,-.05,.2),(dx+s*.55,-.05,2.36),.15,.2,0,60+s) for s in(-1,1)]+[hewn((dx-.72,-.05,2.42),(dx+.72,-.05,2.42),.18,.22,.03,62),T(prim('sph','brass',(dx+.33,-.13,1.2),(.07,.07,.07),ts=.1,seg=9),1,.85,.5),T(box('wall',(dx,-.4,.06),(1.3,.72,.22),ts=1.4,bv=.03),*STONE),T(box('wall',(dx,-.86,-.02),(1.0,.34,.16),ts=1.4,bv=.03),*STONE)]
    B+=[T(tube([(dx+s*.62,-.06,2.1),(dx+s*.62,-.3,2.3),(dx+s*.62,-.62,2.5)],[.045,.04,.04],6,8,'beam',.4),*DARK) for s in(-1,1)]; 
    h_=[xf(q,(0,0,0)) for q in shingles(0,.85,2.86,2.5,-.85,.85,9,5)]; B+=[xf(q,(dx,-.02,0),(0,0,-pi/2)) for q in h_]
    for i,x in enumerate((dx+.38,dx+.5,dx+.43)): y_=-.62-.1*(i%2); B+=[T(xf(lathe([(.0,0),(.045,0),(.048,.02),(.048,.16),(.03,.21),(.026,.26),(.032,.27),(.0,.27)],14,'porcelain',.2),(x,y_,.17)),1,1.0,1.05),T(tube([(x,y_,.43),(x+.004,y_,.5)],[.024,.022],8,2,'snow',.1),1,1,1),T(prim('cyl','brass',(x+.008,y_,.51),(.058,.058,.008),(.3,.2,0),.1,seg=10),1,.8,.5)]
    B+=[T(xf(lathe([(.42,0),(.46,.16),(.45,.17),(.4,.03),(0,.03)],26,'iron',.5),(-3.16,-.06,1.75),(pi/2,0,0)),.8,.84,1.05)]+[T(tube([(-3.16,-.05,2.36),(-3.16,-.12,2.28),(-3.16,-.09,2.19)],[.012]*3,5,5,'iron',.2),.9,.9,1)]
    for k,x in enumerate((dx-.68,dx-.78)): B+=[T(tube([(x,-.5,2.5),(x+.01,-.48,2.1),(x,-.47,1.62)],[.01,.012,.006],5,6,'straw',.1),.9,.7,.4)]+[T(xf(lathe([(.0,-.05),(.035,-.04),(.05,0),(.03,.04),(.008,.07)],10,'wax',.1),(x+.045*math.cos(i*2.2),-.47+.045*math.sin(i*2.2),1.68+i*.085)),1.0,.62,.32) for i in range(8)]
    o+=onwall(B,'b'); return tipsy([q for q in o if q])
@p12(aod=.3,floor=.45,cut=0)
def ds_hladder():
    B=[]
    # a ladder up to the roof, from the last time anybody swept the chimney
    for s in(-1,1): B.append(T(tube([(3.05+s*.2,-1.32,0),(3.05+s*.19,-.8,1.6),(3.05+s*.18,-.3,3.16)],[.034,.032,.03],6,8,'beam',.4),.95,.7,.52))
    for i in range(9): u=(i+.7)/9.4; B.append(T(tube([(2.83,-1.32+1.02*u,3.16*u),(3.27,-1.32+1.02*u,3.16*u)],[.02,.02],6,2,'beam',.3),.9,.66,.5))
    for i in(1,3,4,7): u=(i+.7)/9.4; B.append(T(rough(tube([(2.9,-1.33+1.02*u,3.16*u+.035),(3.05,-1.33+1.02*u,3.16*u+.045),(3.2,-1.33+1.02*u,3.16*u+.035)],[.02,.03,.02],7,6,'snow',.4,.6),.004,5,i),*SNOW))
    return tipsy(onwall(B,'b'))
# ---------------------------------------------------------------- the garden
def ivy_(q,r,k=None): # five points and a bend in the middle
    k=k or r.uniform(.03,.05); P=[(0,-.9),(.55,-.55),(.95,-.1),(.45,.1),(.4,.55),(0,1.15),(-.4,.55),(-.45,.1),(-.95,-.1),(-.55,-.55)]; a=r.uniform(-.7,.7); o=mk('iv',[(0,-.012,0)]+[(x*k,.006*abs(x)*2,z*k) for x,z in P],[(0,i+1,(i+1)%10+1) for i in range(10)],'leaf',[(.5,.5)]+[(.5+x*.4,.5+z*.4) for x,z in P]); o.data.update()
    if o.data.polygons[0].normal.y>0: flip(o)
    return xf(o,tuple(q),(r.uniform(-.5,.3),a,r.uniform(-.5,.5)))
def gwall_(seed,ivy=0): # dry stone, two metres of it, with a row of them stood on edge along the top
    r=random.Random(seed); o=[T(box('wall',(0,.05,.36),(2.0,.34,.86),ts=1.6,bv=0),.42,.42,.52)]+[xf(q,(0,-.2,0)) for q in stones(-1.0,1.0,-.12,.8,4,seed,dp=.2,w=(.24,.56))]+[xf(q,(0,.26,0),(0,0,pi)) for q in stones(-1.0,1.0,-.12,.8,3,seed+7,dp=.16,w=(.34,.66))]
    x=-.98
    while x<.94: w=r.uniform(.1,.2); o.append(T(xf(rough(box('wall',(0,0,0),(w,.5+r.uniform(-.05,.06),.27+r.uniform(-.03,.05)),ts=1.5,bv=.035),.02,4,r.randrange(99)),(x+w/2,.02,.92),(r.uniform(-.05,.05),r.uniform(-.14,.2),r.uniform(-.05,.05))),*jit(r,STONE,.22))); x+=w+.012
    if ivy:
        for k in range(7): x0=r.uniform(-.8,.8); P=[(x0,-.34,0),(x0+r.uniform(-.2,.2),-.36,.45),(x0+r.uniform(-.4,.4),-.34,.9),(x0+r.uniform(-.5,.5),-.05,1.12)]; o.append(T(tube(P,[.016,.012,.01,.004],5,9,'bark',.2),.6,.5,.45)); o+=[T(ivy_(q,r),*jit(r,(.3,.56,.42),.3)) for q in [v+V((r.uniform(-.07,.07),-.035,r.uniform(-.04,.04))) for v in catmull(P,17)[2:]]]
    return o
@p12(aod=.45,floor=.32,cut=0)
def ds_gwall1(): return gwall_(3)
@p12(aod=.45,floor=.32,cut=0)
def ds_gwall2(): return gwall_(11)
@p12(aod=.45,floor=.32,cut=0)
def ds_gwall3(): return gwall_(23,1)
def slabs_(seed): # somebody has been along with a broom, and it has snowed since
    r=random.Random(seed); o=[]
    for i,(x,y,a,b) in enumerate(((-.42,-.45,.86,.66),(.42,-.5,.72,.6),(-.05,.1,.74,.58),(.64,.22,.5,.5),(-.68,.28,.56,.6),(.22,.7,.8,.56),(-.46,.84,.52,.46))):
        n=r.choice((5,6,7)); ph=r.uniform(0,6); P=[(a*.5*r.uniform(.84,1.08)*math.cos(ph+2*pi*k/n),b*.5*r.uniform(.84,1.08)*math.sin(ph+2*pi*k/n)) for k in range(n)]; z=r.uniform(-.012,.012)
        q=flat('rock',P,0,.1,(1,1,1),1.5); q=xf(q,(0,0,0),(-pi/2,0,0)); mod(q,'BEVEL',width=.018,segments=1); q=rough(q,.006,5,i+seed); o.append(T(xf(q,(x,y,-.018+z),(r.uniform(-.03,.03),r.uniform(-.03,.03),0)),*jit(r,(1.15,1.08,1.25),.22)))
        if r.random()<.62: t=r.uniform(.35,.75); o.append(T(rough(tube([(x+(P[0][0]+P[k_][0])/2*t,y+(P[0][1]+P[k_][1])/2*t,.026+z) for k_ in(0,1,2)],[.05,.11,.05],8,6,'snow',.5,.22),.012,5,i),*SNOW))
    return o
@p12(aod=.2,floor=.5,cut=0)
def ds_slabs1(): return slabs_(1)
@p12(aod=.2,floor=.5,cut=0)
def ds_slabs2(): return slabs_(6)
@p12(aod=.7,floor=.34)
def ds_coop(): # four of them, and one is sitting on a potato
    r=random.Random(4); o=[hewn((x,y,-.1),(x,y,.62),.1,.1,0,i) for i,(x,y) in enumerate(((-.62,-.42),(.62,-.42),(-.62,.42),(.62,.42)))]+[T(box('planks',(0,0,.62),(1.5,1.1,.07),ts=1),.6,.45,.42)]
    for s in(-1,1): o+=[T(box('planks',(-.64+.16*i,s*.48,1.03),(.152,.04,.8+.0*i),ts=.8,bv=.006),*jit(r,(.86,.4,.34),.2)) for i in range(9) if not(s<0 and i in(4,))]
    o+=[T(box('planks',(.0,-.48,1.3),(.16,.04,.26),ts=.8,bv=.006),.86,.4,.34),prim('box','win_amber',(0,-.44,.9),(.2,.02,.5),ts=.4)]+[T(box('planks',(s*.72,-.4+.16*i,1.05+(.3-.3*abs(i-2.5)/2.5)*.5),(.04,.152,.85+.3-.3*abs(i-2.5)/2.5),ts=.8,bv=.006),*jit(r,(.86,.4,.34),.2)) for s in(-1,1) for i in range(6)]
    for s in(-1,1): q=shingles(0,.78,1.86,1.4,-.9,.9,4+s,5); o+=[xf(e,(0,0,0),(0,0,s*pi/2)) for e in q]
    o+=[hewn((-.92,0,1.87),(.92,0,1.87),.1,.1,0,9)]+[T(box('planks',(0,-1.02,.32),(.26,1.2,.04),(.58,0,0),ts=.8,bv=.005),.75,.55,.45)]+[T(box('beam',(0,-.62-.17*i,.56-.105*i),(.28,.03,.03),(.58,0,0),ts=.4,bv=.004),.9,.66,.5) for i in range(6)]
    o+=[T(box('planks',(.98,0,.86),(.44,.7,.4),ts=.8,bv=.01),.7,.36,.32),T(box('planks',(1.0,0,1.1),(.54,.8,.04),(0,.2,0),ts=.8,bv=.008),.55,.42,.44)]+[T(tube([(-.1,-.53,1.5),(0,-.56,1.44),(.1,-.53,1.5)],[.012]*3,5,7,'iron',.2),.9,.9,1)]
    o+=[T(tube([(-.3,-.52,1.05),(-.3,-.58,1.05)],[.03,.03],8,2,'brass',.2),1,.85,.5)]; return o
@p12(aod=.6,floor=.36)
def ds_skeps(): # you can hear them if you put your ear on
    r=random.Random(9); o=[T(box('planks',(0,0,.5),(2.1,.62,.07),ts=.9),.62,.46,.42)]+[hewn((x,y,-.05),(x*.97,y,.5),.09,.09,0,i) for i,(x,y) in enumerate(((-.9,-.22),(.9,-.22),(-.9,.22),(.9,.22)))]
    for k,x in enumerate((-.68,0,.68)): o+=[T(xf(rough(lathe([(.25,0)]+[(.26*math.cos(a*.5*pi*.94)**.62*(1+.05*(i%2)),.44*math.sin(a*.5*pi)) for i,a in enumerate([j/16 for j in range(17)])],18,'straw',.3),.006,5,k),(x,0,.54)),*jit(r,(1.0,.78,.46))),T(prim('sph','velvet',(x,-.245,.59),(.11,.05,.08),ts=.2,seg=10),*NIGHT),T(box('planks',(x,-.34,.545),(.18,.16,.02),ts=.5,bv=.004),.8,.6,.46)]
    o+=[hewn((s*1.12,.3,-.05),(s*1.12,.3,1.62),.1,.1,0,7+s) for s in(-1,1)]+[hewn((s*1.12,-.34,-.05),(s*1.12,-.34,1.32),.1,.1,0,17+s) for s in(-1,1)]; o+=lantern(.98,.72,x=1.12,y=-.52,mat='iron')+[T(tube([(1.12,-.36,1.22),(1.12,-.46,1.3),(1.12,-.52,1.24)],[.011]*3,5,7,'iron',.2),.9,.9,1)]; q=shingles(0,.95,1.72,1.36,-1.28,1.28,7,5); return o+[xf(e,(0,.42,0),(0,0,-pi/2)) for e in q]
@p12(aod=.5,floor=.36)
def ds_chop(): # where the logs come from
    r=random.Random(5); o=[T(rough(cyl('beam',(0,0,.22),(.62,.58,.5),ts=.6,seg=18,bv=.02),.014,4,2),.9,.66,.52)]+[T(tube([(.06,-.02,.46),(-.2,.06,.86),(-.44,.14,1.06)],[.019,.02,.024],7,8,'beam',.25),1,.74,.5)]
    ax=flat('iron',[(-.05,-.1),(.05,-.1),(.07,.06),(.13,.13),(-.13,.13),(-.07,.06)],0,.04); o.append(T(xf(ax,(.08,-.025,.52),(pi,0,.3)),1,1,1.1))
    for i,(x,y,z,a) in enumerate(((.62,.1,.07,.3),(.7,-.18,.07,1.1),(.55,-.42,.06,2.2),(-.5,-.4,.07,.8),(-.64,-.1,.07,2.6),(.3,.52,.07,1.9),(-.15,.56,.06,.2),(.66,-.05,.2,.7),(-.55,-.28,.2,1.7))):
        q=cyl('beam',(0,0,0),(.2,.2,.42),ts=.34,seg=9); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(math.cos(i),math.sin(i),0),clear_outer=True); bmesh.ops.holes_fill(bm,edges=bm.edges[:]); bm.to_mesh(q.data); bm.free(); boxuv(q,.34); sharp(q,35); o.append(T(xf(q,(x,y,z),(pi/2,r.uniform(-.2,.2),a)),*jit(r,(1.05,.8,.58),.2)))
    return o+[T(box('beam',(r.uniform(-.9,.9),r.uniform(-.8,.8),.012),(.06,.02,.008),(0,0,r.uniform(0,3)),ts=.2,bv=0),1.15,.9,.6) for _ in range(26)]
@p12(aod=.45,floor=.42)
def ds_beds(): # cabbages, gone to sleep
    r=random.Random(6); o=[T(box('planks',(0,s*.56,.15),(2.5,.06,.34),ts=.9,bv=.01),.86,.62,.52) for s in(-1,1)]+[T(box('planks',(s*1.24,0,.15),(.06,1.1,.34),ts=.9,bv=.01),.8,.58,.5) for s in(-1,1)]+[hewn((sx*1.24,sy*.56,-.05),(sx*1.24,sy*.56,.42),.1,.1,0,sx+3*sy) for sx in(-1,1) for sy in(-1,1)]
    g=slab(lambda u,v:(1.21*(2*u-1),.53*(2*v-1),.27+.035*math.sin(u*17)*math.cos(v*6)+.02*math.sin(v*11+u*4)),lambda u,v:(1.21*(2*u-1),.53*(2*v-1),.1),22,10,'snow',1.0,SNOW); o.append(g)
    for i in range(8):
        x,y=-.9+.6*(i%4)+r.uniform(-.05,.05),-.25+.5*(i//4)+r.uniform(-.04,.04); s=r.uniform(.9,1.2); o.append(T(rough(prim('ico','leaf',(x,y,.42),(.27*s,.27*s,.25*s),ts=.4,sub=3),.014,9,i),1.15,2.1,1.6))
        for k in range(11): # the outside ones, holding on
            a=k*2.4+r.uniform(-.2,.2); up=.9-.06*k; L=.2*s; q=mk('lf',[(.05*s,-.05*s,0),(.05*s,.05*s,0),(.13*s,-.13*s,.09*s),(.145*s,0,.1*s),(.13*s,.13*s,.09*s),(.16*s,-.1*s,.2*s),(.185*s,0,.215*s),(.16*s,.1*s,.2*s),(.215*s,-.05*s,.25*s),(.22*s,.05*s,.25*s)],[(0,2,3),(0,3,1),(1,3,4),(2,5,6,3),(3,6,7,4),(5,8,6),(6,8,9),(6,9,7)],'leaf',[(.4,0),(.6,0),(.1,.4),(.5,.45),(.9,.4),(.15,.8),(.5,.85),(.85,.8),(.4,1),(.6,1)]); mod(q,'SOLIDIFY',thickness=.01,offset=0); o.append(T(xf(q,(x+.03*math.cos(a),y+.03*math.sin(a),.25),(0,.1+.035*k,a),(1+.02*k,1+.02*k,1-.02*k)),*jit(r,(.85,1.75,1.45),.25)))
        o.append(T(rough(prim('sph','snow',(x+.01,y,.54),(.24*s,.23*s,.085),ts=.5,seg=14),.012,6,i),*SNOW))
    for i in range(4): x=-1.0+.66*i; o+=[T(tube([(x,-.5,.25),(x+.01,-.5,.52)],[.012,.01],5,2,'beam',.2),1,.76,.55),T(box('paper',(x+.005,-.512,.5),(.1,.006,.07),(0,r.uniform(-.2,.2),0),ts=.2,bv=0),1,.92,.8)]
    return o
@p12(aod=.4,floor=.4)
def ds_beans(): # a wigwam for beans, and nobody in
    r=random.Random(7); o=[]; n=8
    for i in range(n): a=2*pi*i/n; o.append(T(tube([(.62*math.cos(a),.62*math.sin(a),-.05),(.3*math.cos(a),.3*math.sin(a),1.1),(-.1*math.cos(a),-.1*math.sin(a),2.42+.08*(i%3))],[.022,.019,.012],6,7,'beam',.3),.9,.68,.52))
    for i in range(6):
        a=2*pi*i/6; o.append(T(tube([((.6-.5*t)*math.cos(a+t*5),(.6-.5*t)*math.sin(a+t*5),2.2*t) for t in [k/9 for k in range(10)]],[.012]*9+[.003],5,26,'bark',.2),.75,.58,.48)); 
        for k in range(5): t=.25+.14*k; q=V(((.6-.5*t)*math.cos(a+t*5),(.6-.5*t)*math.sin(a+t*5),2.2*t)); o.append(T(tube([q,q+V((.02,0,-.08)),q+V((.03,.01,-.2))],[.006,.013,.004],5,4,'leaf',.1),.85,.62,.42))
    return o+[T(lathe([(.1,2.02),(.12,2.06),(.1,2.1)],12,'straw',.1),1,.8,.5)]
@p12(aod=.5,floor=.38)
def ds_scare(): # nobody has told him it is winter
    r=random.Random(8); o=[T(tube([(0,0,-.1),(.01,0,.9),(0,0,1.75)],[.04,.036,.03],7,6,'beam',.4),.9,.66,.5),T(tube([(-.82,0,1.36),(0,-.02,1.4),(.8,.02,1.3)],[.026,.032,.026],7,5,'beam',.4),.9,.66,.5)]
    o.append(T(rough(lathe([(.36,.52),(.33,.7),(.25,1.0),(.25,1.25),(.2,1.42),(.09,1.5)],20,'cloth',.5,mod=lambda a,t,r_,z:(r_*(1+.1*math.sin(a*5+t*3)),z+(.05*math.sin(a*7) if t<.1 else 0))),.02,4,3),.4,.5,.75)); mod(o[-1],'SOLIDIFY',thickness=.02,offset=-1)
    for s in(-1,1): o+=[T(tube([(s*.14,0,1.42),(s*.42,-.01,1.37),(s*.66,0,1.28+.03*s)],[.105,.095,.11],10,8,'cloth',.5,mod=lambda a,t:1+.1*math.sin(a*3+t*9)),.4,.5,.75)]+[T(tube([(s*.66,0,1.3),(s*(.78+r.uniform(0,.08)),r.uniform(-.07,.07),1.26+r.uniform(-.12,.08))],[.01,.003],4,3,'straw',.2),1.1,.85,.5) for _ in range(9)]
    o+=[T(rough(prim('ico','straw',(0,-.01,1.68),(.34,.32,.38),ts=.3,sub=3),.02,5,2),1.0,.8,.56)]+[T(prim('sph','eye_dark' if 0 else 'velvet',(s*.07,-.155,1.72),(.05,.03,.06),ts=.1,seg=8),*NIGHT) for s in(-1,1)]+[T(tube([(-.08,-.15,1.6),(0,-.17,1.565),(.085,-.15,1.61)],[.008]*3,4,7,'velvet',.1),*NIGHT)]
    o+=[T(xf(lathe([(.34,.0),(.33,.03),(.16,.05),(.15,.2),(.1,.3),(.0,.31)],20,'velvet',.4,mod=lambda a,t,r_,z:(r_,z+.04*math.sin(a*2)*(1-t))),(0,0,1.82),(.1,.12,0)),.5,.36,.34)]+[T(tube([(.2*math.sin(a),-.2*math.cos(a),1.5+.02*math.sin(a*2)) for a in [2*pi*i/16 for i in range(17)]],[.055]*17,8,26,'knit',.2),1.2,.36,.3),T(tube([(.1,-.19,1.5),(.14,-.3,1.3),(.12,-.34,1.05)],[.05,.045,.05],7,8,'knit',.2,.5),1.2,.36,.3)]
    return o+[T(prim('cyl','brass',(0,-.245+.0*i,1.3-.16*i),(.045,.045,.012),(pi/2,0,0),.1,seg=9),1,.85,.5) for i in range(4)]
@p12(aod=.5,floor=.38)
def ds_barrow():
    o=[T(box('planks',(s*.3,.05,.42),(.04,.9,.3),(0,s*.3,0),ts=.8,bv=.008),.5,.56,.42) for s in(-1,1)]+[T(box('planks',(0,.05,.29),(.52,.9,.04),ts=.8,bv=.008),.5,.5,.4),T(box('planks',(0,-.42,.42),(.62,.04,.34),(-.2,0,0),ts=.8,bv=.008),.5,.56,.42)]+[T(tube([(s*.12,-.82,.2),(s*.25,-.3,.3),(s*.28,.5,.4),(s*.29,1.12,.52)],[.03,.033,.032,.026],7,10,'beam',.4),.85,.62,.48) for s in(-1,1)]+[T(tube([(s*.27,.42,.38),(s*.29,.5,.0)],[.026,.024],6,3,'beam',.3),.8,.6,.48) for s in(-1,1)]
    w=[T(xf(lathe([(.18,-.03),(.21,-.032),(.215,0),(.21,.032),(.18,.03)],20,'iron',.3),(0,-.82,.2),(0,pi/2,0)),.9,.9,1)]+[T(tube([(0,-.82,.2),(0,-.82+.19*math.cos(a),.2+.19*math.sin(a))],[.016,.014],5,2,'beam',.2),.85,.62,.48) for a in [pi*i/3 for i in range(6)]]+[T(cyl('iron',(0,-.82,.2),(.06,.06,.3),(0,pi/2,0),ts=.2,seg=8),.9,.9,1)]; return o+w
@p12(aod=.6,floor=.4)
def ds_swing(): # Latch's knots. You can tell
    o=[]; 
    for s in(-1,1): o+=[T(tube([(s*1.25,y,-.15),(s*1.12,y*.5,1.2),(s*1.02,0,2.42)],[.062,.058,.05],8,8,'beam',.5),.82,.6,.48) for y in(-.72,.72)]+[T(tube([(s*1.19,-.46,.78),(s*1.19,.46,.78)],[.035,.035],6,2,'beam',.4),.8,.58,.46)]
    o.append(T(tube([(-1.32,0,2.4),(0,0,2.44),(1.32,0,2.4)],[.07,.075,.07],9,10,'beam',.5),.85,.62,.5))
    for s in(-1,1): o+=[T(tube([(s*.3,0,2.42),(s*.3,.03,1.5),(s*.29,.06,.58)],[.014]*3,6,9,'straw',.1,mod=lambda a,t:1+.16*math.sin(a*2+t*160)),1,.8,.52),T(rough(tube([(s*.3+.05*math.cos(a),.08*math.sin(a),2.42+.01*a) for a in [i*pi/4 for i in range(17)]],[.02]*17,6,30,'straw',.1),.003,9,1),1,.8,.52),T(prim('sph','straw',(s*.29,.06,.53),(.07,.07,.08),ts=.1,seg=8),1,.78,.5)]
    return o+[T(rough(box('planks',(0,.06,.585),(.78,.26,.045),(0,.03,0),ts=.7,bv=.01),.004,5,1),.85,.6,.46)]
@p12(aod=.4,floor=.4)
def ds_birdh(): # to let
    r=random.Random(2); o=[T(tube([(0,0,-.1),(.02,0,.9),(-.01,0,1.7)],[.045,.04,.036],7,7,'beam',.4),.85,.62,.5)]+[T(box('planks',(0,0,1.9),(.3,.28,.4),ts=.5,bv=.01),.44,.62,.74),T(prim('cyl','win_amber',(0,-.143,1.93),(.1,.1,.01),(pi/2,0,0),.2,seg=14),1,1,1),T(xf(lathe([(.05,-.01),(.068,0),(.05,.012)],14,'beam',.2),(0,-.145,1.93),(pi/2,0,0)),.9,.66,.5),T(tube([(0,-.14,1.8),(0,-.24,1.8)],[.012,.011],6,2,'beam',.2),.9,.66,.5)]
    g=mk('g',[(-.15,-.14,2.1),(.15,-.14,2.1),(0,-.14,2.26),(-.15,.14,2.1),(.15,.14,2.1),(0,.14,2.26)],[(0,1,2),(4,3,5)],'planks',smooth=False); boxuv(g,.5); o.append(T(g,.44,.62,.74))
    for s in(-1,1): o+=[xf(e,(0,0,0),(0,0,s*pi/2 if 0 else 0)) for e in shingles(0,s*.27,2.3,2.06,-.22,.2,3+s,3)]
    return o
@p12(aod=.4,floor=.4)
def ds_trough(): # it has got a lid on, same as the basin
    o=[T(rough(box('wall',(0,s*.25,.27),(1.35,.11,.5),ts=1.5,bv=.03),.014,3,3+s),*STONE) for s in(-1,1)]+[T(rough(box('wall',(s*.63,0,.27),(.11,.5,.5),ts=1.5,bv=.03),.014,3,8+s),*STONE) for s in(-1,1)]+[T(box('wall',(0,0,.1),(1.25,.48,.16),ts=1.5,bv=0),.5,.5,.6),T(rough(box('ice',(0,0,.44),(1.2,.44,.05),ts=.9,bv=.005),.006,4,1),1,1,1)]
    return o+[ice_((-.66-.03*i,-.2+.11*i,.5),(-.7,-.2+.11*i,.5-.16-.1*(i%3)),.022,.002) for i in range(4)]+[T(xf(lathe([(.13,0),(.17,.28),(.16,.285),(.12,.02),(0,.02)],16,'planks',.4),(.98,.05,0)),.7,.52,.46),T(tube([(.98-.165,.05,.27),(.98-.02,.05,.44),(.98+.165,.05,.27)],[.009]*3,5,10,'iron',.2),.9,.9,1)]
@p12(aod=.5,floor=.38)
def ds_rosearch(): # over the path. It is all roses in June, and the rest of the year it is all thorns
    r=random.Random(31); o=[]; h=1.95; w=1.2
    def A(u,y): a=pi*u; return (-w*math.cos(a),y,h+.72*math.sin(a))
    for y in(-.34,.34): o+=[T(tube([(s*w,y,-.1),(s*w,y,1.0),(s*w,y,h)],[.045,.042,.04],7,7,'beam',.4),.82,.72,.72) for s in(-1,1)]+[T(tube([A(i/12,y) for i in range(13)],[.038]*13,7,22,'beam',.4),.82,.72,.72)]
    o+=[T(tube([(s*w,-.34,z),(s*w,.34,z)],[.022,.022],5,2,'beam',.3),.82,.72,.72) for s in(-1,1) for z in(.35,.75,1.15,1.55)]+[T(tube([A(u,-.34),A(u,.34)],[.022,.022],5,2,'beam',.3),.82,.72,.72) for u in [(i+.5)/9 for i in range(9)]]
    for k in range(9):
        s=1 if k%2 else -1; y=r.uniform(-.3,.3); P=[(s*(w+.03),y,0),(s*(w+r.uniform(-.06,.1)),y+r.uniform(-.2,.2),.8),(s*(w+r.uniform(-.06,.1)),r.uniform(-.36,.36),1.6)]; U=r.uniform(.3,.62); P+=[tuple(V(A(.5+s*(.5-U*t),r.uniform(-.36,.36)))+V((0,0,.05))) for t in(.3,.65,1)]; o.append(T(tube(P,[.024,.02,.016,.013,.01,.004],5,26,'bark',.2),.6,.48,.46)); C=catmull(P,40)
        for i in range(3,39,2): q=C[i]; o.append(T(tube([q,q+V((r.uniform(-.12,.12),r.uniform(-.14,.14),r.uniform(-.05,.14)))],[.006,.001],3,3,'bark',.2),.68,.5,.45))
        for i in range(8,39,7): q=C[i]+V((r.uniform(-.05,.05),r.uniform(-.06,.06),-.03)); o.append(T(prim('sph','wax',tuple(q),(.04,.04,.05),ts=.1,seg=7),1.2,.2,.1))
    o+=[T(tube([(0,0,h+.7),(0,0,h+.46)],[.006,.006],4,2,'iron',.2),.9,.9,1)]+lantern(h+.12,.8,mat='iron'); return o
@p12(aod=.45,floor=.38)
def ds_post(): # letters come here. Mostly they have been waiting for somebody to have an outside
    o=[hewn((0,0,-.1),(.01,0,1.02),.12,.12,0,4),T(box('planks',(0,-.02,1.2),(.34,.44,.3),ts=.6,bv=.012),.9,.22,.2),T(box('iron',(0,-.245,1.23),(.24,.012,.035),ts=.2,bv=0),*NIGHT),T(tube([(.2,.1,1.14),(.2,.1,1.5)],[.01,.01],5,2,'iron',.2),.9,.9,1),T(box('flag',(.2,.02,1.45),(.012,.16,.1),ts=.3,bv=0),1.1,.3,.2),T(box('paper',(.05,-.26,1.235),(.16,.08,.012),(.2,0,.1),ts=.3,bv=0),1,.95,.85)]
    for s in(-1,1): o+=shingles(0,s*.27,1.52,1.34,-.3,.28,8+s,3,c=(.5,.4,.46))
    return o
@p12(aod=.45,floor=.38)
def ds_frames(): # lettuces, with the lids down
    r=random.Random(3); o=[]
    for k,x in enumerate((-.66,.66)):
        o+=[T(box('brick',(x,.42,.24),(1.22,.12,.56),ts=1.1,bv=.015),.9,.7,.68),T(box('brick',(x,-.46,.13),(1.22,.12,.34),ts=1.1,bv=.015),.9,.7,.68)]+[T(box('brick',(x+s*.58,0,.17),(.1,.9,.42),ts=1.1,bv=.015),.85,.66,.66) for s in(-1,1)]; a=.235
        L=[T(box('ice',(0,0,0),(1.16,.98,.014),ts=.8,bv=0),1,1,1)]+[T(box('beam',(sx*.58,0,.01),(.06,1.04,.05),ts=.4,bv=.005),.85,.8,.8) for sx in(-1,-.33,.33,1)]+[T(box('beam',(0,sy*.5,.01),(1.22,.06,.05),ts=.4,bv=.005),.85,.8,.8) for sy in(-1,0,1)]; o+=[xf(q,(x,-.02,.415),(a,0,0)) for q in L]
    return o
# what a shovel leaves down both sides of a road
def verge_(seed): r=random.Random(seed); L=[(-1.5+3.0*(i+.5)/7+r.uniform(-.06,.06),r.uniform(-.07,.07),r.uniform(.36,.5),r.uniform(.32,.42),r.uniform(.4,.62)*(.72 if i in(0,6) else 1)) for i in range(7)]; return [drift(L,.085,230,.035,1.0,seed)]
@p12(aod=.3,floor=.6,cut=0)
def ds_verge1(): return verge_(41)
@p12(aod=.3,floor=.6,cut=0)
def ds_verge2(): return verge_(52)
@p12(aod=.3,floor=.6,cut=0)
def ds_verge3(): return verge_(63)
if __name__=='__main__':
    import traceback,fnmatch
    for n,(f,o) in P12.items():
        if sys.argv[1:] and not any(fnmatch.fnmatch(n,a) for a in sys.argv[1:]): continue
        reset(); random.seed(1); R.seed(7)
        try: finish_prop(n,[q for q in f() if q],**o)
        except Exception: traceback.print_exc(); print('FAILED',n)
