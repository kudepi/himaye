"""Procedural tileable textures with the lit, embossed look of late-90s pre-rendered CGI.
Colour goes in RGB, height goes in alpha (96..255) so the shader can bump-map from one fetch."""
import numpy as np, cv2, os, sys
OUT='assets/tex'; os.makedirs(OUT,exist_ok=True)
N=512
def rng(s): return np.random.default_rng(s)
def noise(seed,beta=2.0,n=N,sx=1.0,sy=1.0,lo=0,hi=1e9):
    r=rng(seed); f=np.fft.fft2(r.standard_normal((n,n)))
    ky=np.fft.fftfreq(n)[:,None]*n*sy; kx=np.fft.fftfreq(n)[None,:]*n*sx
    k=np.sqrt(kx*kx+ky*ky); k[0,0]=1
    a=k**(-beta*0.82)*(k*k/(k*k+14.0)); a[k<lo]=0; a[k>hi]=0; a[0,0]=0
    x=np.fft.ifft2(f*a).real; x-=x.mean(); x/=x.std()+1e-9
    return x.astype(np.float32)
def u(x,lo=-2,hi=2): return np.clip((x-lo)/(hi-lo),0,1)
def ss(a,b,x): t=np.clip((x-a)/(b-a+1e-9),0,1); return t*t*(3-2*t)
def warp(img,dx,dy):
    n=img.shape[0]; yy,xx=np.mgrid[0:n,0:n].astype(np.float32)
    return cv2.remap(img,(xx+dx)%n,(yy+dy)%n,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def blur(x,s):
    n=x.shape[0]; p=int(min(n//2,s*3+2)); y=np.pad(x,((p,p),(p,p))+(((0,0),) if x.ndim==3 else ()),mode='wrap')
    return cv2.GaussianBlur(y,(0,0),s)[p:-p,p:-p]
def worley(seed,cells,n=N,jit=0.9,sx=1,sy=1):
    r=rng(seed); g=cells; pts=(np.stack(np.meshgrid(np.arange(g),np.arange(g),indexing='xy'),-1)+0.5+(r.random((g,g,2))-.5)*jit)/g
    ids=np.arange(g*g).reshape(g,g)
    yy,xx=np.mgrid[0:n,0:n]/n; ci=(xx*g).astype(int); cj=(yy*g).astype(int)
    d1=np.full((n,n),9.0); d2=np.full((n,n),9.0); idm=np.zeros((n,n),int)
    for dj in range(-2,3):
        for di in range(-2,3):
            i=(ci+di); j=(cj+dj); p=pts[j%g,i%g]; px=p[...,0]+np.floor(i/g); py=p[...,1]+np.floor(j/g)
            d=np.hypot((px-xx)*sx,(py-yy)*sy)*g; closer=d<d1
            d2=np.where(closer,d1,np.minimum(d2,d)); idm=np.where(closer,ids[j%g,i%g],idm); d1=np.where(closer,d,d1)
    return d1.astype(np.float32),d2.astype(np.float32),idm
def col(*c): return np.array(c,np.float32)/255.
def ramp(t,stops):
    t=np.clip(t,0,1); xs=[s[0] for s in stops]; cs=np.array([col(*s[1]) for s in stops])
    return np.stack([np.interp(t,xs,cs[:,i]) for i in range(3)],-1).astype(np.float32)
def shade(rgb,h,s=6.0,amb=.55,diff=.65,spec=.25,p=18,ao=1.6,aos=9,L=(-.45,-.6,.66)):
    n=h.shape[0]; k=s*n/512.
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    nz=1/np.sqrt(dx*dx+dy*dy+1); nx=-dx*nz; ny=-dy*nz
    L=np.array(L)/np.linalg.norm(L); d=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)
    H=L+np.array([0,0,1]); H/=np.linalg.norm(H); sp=np.clip(nx*H[0]+ny*H[1]+nz*H[2],0,1)**p
    a=np.clip(1+ao*(h-blur(h,aos)),.25,1.35)
    return np.clip(rgb*((amb+diff*d)*a)[...,None]+(spec*sp*a)[...,None]*(0.5+0.5*rgb/(rgb.max(-1,keepdims=True)+.05)),0,1)
def save(name,rgb,h=None,q=84,size=None):
    img=(np.clip(rgb,0,1)*255+.5).astype(np.uint8)[...,::-1]
    if h is not None:
        hh=h-h.min(); hh=hh/(hh.max()+1e-9); a=(96+hh*159).astype(np.uint8); img=np.dstack([img,a])
    if size: img=cv2.resize(img,(size,size),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{OUT}/{name}.webp',img,[cv2.IMWRITE_WEBP_QUALITY,q])
def contrast(x,g=1.3,p=.5): return np.clip((x-p)*g+p,0,1)
def flow(img,it=2,L=5,sig=3.0,sharp=.9):
    # coherence filter: smear along local structure then sharpen. gives the oily streaked CGI-upscale surface
    n=img.shape[0]; yy,xx=np.mgrid[0:n,0:n].astype(np.float32)
    for _ in range(it):
        g=blur(img.mean(-1),.8); gx=(np.roll(g,-1,1)-np.roll(g,1,1)); gy=(np.roll(g,-1,0)-np.roll(g,1,0))
        E,F,G=blur(gx*gx,sig),blur(gx*gy,sig),blur(gy*gy,sig); th=.5*np.arctan2(2*F,E-G)+np.pi/2; dx,dy=np.cos(th).astype(np.float32),np.sin(th).astype(np.float32)
        acc=img.copy(); W=1.0
        for t in range(1,L+1):
            w=np.exp(-(t/L)**2)
            for sg in (-1,1): acc+=w*cv2.remap(img,(xx+sg*t*dx)%n,(yy+sg*t*dy)%n,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); W+=w
        img=(acc/W).astype(np.float32); img=np.clip(img+sharp*(img-blur(img,1.6)),0,1)
    return img
FLOW=dict(cobble=(2,4),flag=(2,5),leaf=(1,3),moss=(3,7),rock=(3,8),handstone=(3,8),redmud=(3,8),purplesoil=(3,6),wall=(2,5),brick=(2,4),ochre=(2,4),plaster=(3,7),planks=(2,6),beam=(3,8),bark=(3,8),shingle=(2,4),velvet=(3,8),cloth=(1,3),quilt=(1,3),iron=(3,6),brass=(3,6),copper=(3,6),bone=(3,7),wax=(3,8),skin=(2,5),goblin=(2,5),toad=(2,5),capblue=(3,9),capred=(2,6),gill=(2,6),stem=(3,8),straw=(2,6),porcelain=(2,5),hair=(3,9),carpet=(1,3),tapestry=(1,3),stained=(1,3),wing=(2,5))
T={}
def tex(f): T[f.__name__]=f; return f

# ---------- ground
def stones(seed,cells,stops,mort,round_=.28,s=7,spec=.35,jit=.8,rough=.12):
    d1,d2,i=worley(seed,cells,jit=jit); wx,wy=noise(seed+1,2.4)*5,noise(seed+2,2.4)*5
    e=warp(d2-d1,wx,wy); idn=rng(seed+3).random(cells*cells)[i].astype(np.float32)
    idn=cv2.remap(idn,*[a.astype(np.float32) for a in ((np.mgrid[0:N,0:N][1]+wx)%N,(np.mgrid[0:N,0:N][0]+wy)%N)],cv2.INTER_NEAREST,borderMode=cv2.BORDER_WRAP)
    m=ss(.05,round_,e); n1=noise(seed+4,1.8); h=m*(.7+.3*idn)+rough*u(n1)*m+.05*u(noise(seed+5,1.0))
    c=ramp(contrast(.45*idn+.4*u(n1)+.15*u(noise(seed+6,1.2)),1.3),stops); c=c*m[...,None]+col(*mort)*(1-m)[...,None]*(.6+.8*u(noise(seed+7,1.4)))[...,None]
    return shade(c,h,s,spec=spec,p=14),h
@tex
def cobble(): return stones(11,9,[(0,(46,44,78)),(.45,(104,104,150)),(.8,(150,140,178)),(1,(196,186,206))],(10,9,22))
@tex
def flag(): # church floor: big worn slabs
    n=N; yy,xx=np.mgrid[0:n,0:n]/n; r=4; row=(yy*r).astype(int); off=(row%2)*.5; cx=(xx*3+off)%3
    fx=np.minimum(cx%1,1-cx%1)/3; fy=np.minimum(yy*r%1,1-yy*r%1)/r; e=np.minimum(fx,fy)+noise(31,2.2)*.0016
    idn=rng(5).random((r,3))[row,cx.astype(int)%3].astype(np.float32); m=ss(.002,.014,e.astype(np.float32)); n1=noise(32,2.1); n2=noise(33,1.3)
    h=m*(.75+.15*idn)+.12*u(n1)*m-.15*ss(1.1,1.6,n1)
    c=ramp(contrast(.35*idn+.5*u(n1)+.15*u(n2),1.4),[(0,(40,36,48)),(.5,(98,88,100)),(1,(170,150,148))]); c*= (.18+.82*m)[...,None]
    return shade(c,h,7,spec=.3),h
@tex
def leaf(): # forest floor litter
    h=np.zeros((N,N),np.float32); c=np.zeros((N,N,3),np.float32)+col(14,16,20); r=rng(41)
    pal=[col(38,52,40),col(58,44,34),col(30,60,58),col(84,50,34),col(44,40,64),col(22,42,34)]
    for k in range(1500):
        x,y=r.random(2)*N; L=r.uniform(9,20); W=L*r.uniform(.3,.5); a=r.uniform(0,180); cc=pal[r.integers(len(pal))]*r.uniform(.6,1.5); z=.2+.8*k/1500
        for ox in (-N,0,N):
            for oy in (-N,0,N):
                X,Y=x+ox,y+oy
                if -30<X<N+30 and -30<Y<N+30:
                    cv2.ellipse(c,(int(X),int(Y)),(int(L),int(W)),a,0,360,cc.tolist(),-1,cv2.LINE_AA); cv2.ellipse(h,(int(X),int(Y)),(int(L),int(W)),a,0,360,float(z),-1,cv2.LINE_AA)
                    dx,dy=np.cos(np.radians(a))*L,np.sin(np.radians(a))*L; cv2.line(c,(int(X-dx),int(Y-dy)),(int(X+dx),int(Y+dy)),(cc*1.7).tolist(),1,cv2.LINE_AA)
    h=blur(h,1.0)+.15*u(noise(42,1.5)); return shade(c,h,3.0,spec=.22,p=20,ao=1.1),h
@tex
def moss():
    n1=noise(51,2.2); n2=noise(52,1.1); n3=noise(53,.6); h=.5*u(n1)+.35*u(n2)+.2*u(n3)
    return shade(ramp(contrast(h/1.05,1.6),[(0,(8,16,26)),(.4,(20,50,52)),(.7,(44,92,74)),(1,(120,170,120))]),h,7,spec=.3,p=24),h
def rocky(seed,stops,stretch=3.0,s=9,spec=.3):
    a=noise(seed,2.3,sx=1,sy=stretch); b=noise(seed+1,1.8); a=warp(a,b*14,noise(seed+2,2.0)*14); rid=1-np.abs(np.clip(a,-2,2))/2
    h=.55*u(a)+.35*rid**3+.18*u(noise(seed+3,1.1)); h/=h.max(); return shade(ramp(contrast(h,1.7),stops),h,s,spec=spec,p=16),h
@tex
def rock(): return rocky(61,[(0,(14,12,26)),(.4,(56,52,84)),(.75,(112,106,146)),(1,(196,190,220))])
@tex
def handstone(): return rocky(71,[(0,(10,9,18)),(.45,(44,42,66)),(.8,(92,88,124)),(1,(176,172,210))],1.0,11,.4)
@tex
def redmud():
    a=noise(81,2.4,sx=1,sy=4); a=warp(a,noise(82,2)*8,noise(83,2)*8); h=.6*u(a)+.3*(1-np.abs(np.clip(a,-2,2))/2)**4+.2*u(noise(84,1.2)); h/=h.max()
    return shade(ramp(contrast(h,1.6),[(0,(18,8,12)),(.45,(74,36,34)),(.8,(136,74,56)),(1,(224,160,120))]),h,6,spec=.5,p=26),h
@tex
def purplesoil():
    n1=noise(91,1.7); n2=noise(92,.9); h=.6*u(n1)+.45*ss(.3,1.6,n2); h/=h.max()
    return shade(ramp(contrast(h,1.8),[(0,(10,8,22)),(.5,(42,36,80)),(.8,(96,88,150)),(1,(190,184,236))]),h,6,spec=.35,p=20),h

# ---------- built
def bricks(seed,rows,cols,stops,mort,jit=.004,s=8,edge=.016,spec=.28,worn=.22):
    n=N; yy,xx=np.mgrid[0:n,0:n]/n; yy=(yy+noise(seed,2.4)*jit)%1; xx=(xx+noise(seed+1,2.4)*jit)%1
    row=(yy*rows).astype(int)%rows; r=rng(seed+2); off=np.where(np.arange(rows)%2,.5,0)+r.uniform(-.12,.12,rows); cx=(xx*cols+off[row])%cols
    fx=np.minimum(cx%1,1-cx%1)/cols; fy=np.minimum(yy*rows%1,1-yy*rows%1)/rows; e=np.minimum(fx,fy).astype(np.float32)
    idn=r.random((rows,cols))[row,cx.astype(int)%cols].astype(np.float32); m=ss(.001,edge,e); n1=noise(seed+3,1.9); n2=noise(seed+4,1.2)
    h=m*(.62+.25*idn)+worn*u(n1)*m+.06*u(n2)-.12*ss(1.2,1.9,n1); c=ramp(contrast(.4*idn+.45*u(n1)+.15*u(n2),1.5),stops)*(.15+.85*m)[...,None]+col(*mort)*(1-m)[...,None]*.5
    return shade(c,h,s,spec=spec,p=14),h
@tex
def wall(): return bricks(101,5,3,[(0,(28,26,42)),(.45,(82,78,104)),(.8,(136,128,148)),(1,(206,196,204))],(8,7,14))
@tex
def brick(): return bricks(111,10,5,[(0,(40,20,24)),(.5,(108,54,48)),(.85,(158,92,72)),(1,(210,150,120))],(18,14,18),edge=.01)
@tex
def ochre(): return bricks(121,8,4,[(0,(48,36,26)),(.45,(122,98,62)),(.8,(180,152,98)),(1,(232,208,150))],(18,12,10),edge=.012)
@tex
def plaster():
    n1=noise(131,2.0); n2=noise(132,1.1); cr=np.abs(warp(noise(133,2.0),n1*6,n2*6)); crack=1-ss(0,.05,cr); h=.6+.2*u(n1)+.12*u(n2)-.5*crack; h=np.clip(h,0,1)
    return shade(ramp(contrast(.7*u(n1)+.3*u(n2)-.5*crack,1.2),[(0,(66,60,78)),(.4,(142,132,146)),(1,(214,204,196))]),h,5,spec=.12),h
def woodgrain(seed,stops,planks=0,s=6,spec=.25,stretch=14,vertical=True):
    g=noise(seed,1.6,sx=1,sy=stretch); w=noise(seed+1,2.6)*10; g=warp(g,w,w*.2); n1=noise(seed+2,2.2,sx=1,sy=4); h=.55*u(g)+.3*u(n1)+.15*(1-np.abs(np.clip(g,-2,2))/2)**4
    c=contrast(h,1.8); base=np.ones((N,N),np.float32); idn=np.zeros((N,N),np.float32)
    if planks:
        xx=np.arange(N)/N; k=(xx*planks); f=np.minimum(k%1,1-k%1); m=np.tile(ss(.01,.07,f.astype(np.float32)),(N,1)); r=rng(seed+3); idv=r.random(planks)[k.astype(int)]; idn=np.tile(idv.astype(np.float32),(N,1)); sh=(r.random(planks)*N).astype(int)
        for p in range(planks):
            sl=slice(int(p*N/planks),int((p+1)*N/planks)); h[:,sl]=np.roll(h[:,sl],sh[p],0)
        c=contrast(h*.8+.25*idn,1.7); h=h*.6*m+.4*m; base=.12+.88*m
        for p in range(planks):
            x=int((p+.5)*N/planks)
            for y in (18,N//2+18): 
                for dx in (-12,12): cv2.circle(base,(x+dx,(y+int(sh[p])%60)%N),4,.12,-1,cv2.LINE_AA)
    rgb=ramp(c,stops)*base[...,None]; rgb=shade(rgb,h,s,spec=spec,p=16)
    if not vertical: rgb=rgb.transpose(1,0,2).copy(); h=h.T.copy()
    return rgb,h
@tex
def planks(): return woodgrain(141,[(0,(20,12,14)),(.4,(74,48,38)),(.75,(130,90,62)),(1,(196,154,112))],6)
@tex
def beam(): return woodgrain(151,[(0,(12,8,12)),(.45,(52,34,34)),(.8,(98,68,54)),(1,(160,124,96))])
@tex
def bark():
    a=noise(161,2.1,sx=1,sy=6); a=warp(a,noise(162,2.4)*22,noise(163,2.4)*10); r1=(1-np.abs(np.clip(a,-2,2))/2)**2.2; b=noise(164,1.4,sx=1,sy=3); h=.7*r1+.3*u(b); h/=h.max()
    return shade(ramp(contrast(h,1.8,.45),[(0,(8,7,14)),(.4,(40,38,54)),(.75,(94,90,108)),(1,(188,182,196))]),h,12,spec=.35,p=14),h
@tex
def shingle():
    n=N; rows,cols=8,8; yy,xx=np.mgrid[0:n,0:n]/n; h=np.zeros((n,n),np.float32); c=np.zeros((n,n),np.float32); r=rng(171); idv=r.random((rows,cols)); bot=r.uniform(-.018,.018,(rows,cols))
    xw=(xx+noise(172,2.2)*.002)%1
    for j in range(rows):
        cx=(xw*cols+(j%2)*.5)%cols; ci=cx.astype(int)%cols; y0=j/rows; ly=((yy-y0+.25)%1)/(1/rows)-2*0; L=((yy-y0)%1)*rows  # 0..rows down
        f=np.minimum(cx%1,1-cx%1); rnd=1.32-.22*(1-np.clip(f/.5,0,1))**3+bot[j][ci]*rows; m=(L<rnd)&(f>.035)
        z=.35+.65*np.clip(L/rnd,0,1); h=np.where(m,z,h) if j==0 else np.where(m,np.maximum(z,0),h); c=np.where(m,idv[j][ci],c)
    j=0; cx=(xw*cols)%cols; ci=cx.astype(int)%cols; L=(yy%1)*rows; f=np.minimum(cx%1,1-cx%1); 
    n1=noise(173,1.8,sx=1,sy=3); h=h*.8+.2*u(n1); rgb=ramp(contrast(.45*c+.55*u(n1),1.4),[(0,(16,14,26)),(.5,(56,50,72)),(.85,(104,94,116)),(1,(168,156,176))])
    return shade(rgb,h.astype(np.float32),8,spec=.3,ao=2.0),h.astype(np.float32)

# ---------- snow. Eleven winters of it
def dunes(seed,sx,sy,w=16): a=noise(seed,2.6,sx=sx,sy=sy); return warp(a,noise(seed+1,2.4)*w,noise(seed+2,2.4)*w)
@tex
def snow(): # lying as it fell, with the wind's comb marks in it and a crust that catches the light
    a=dunes(701,1.0,2.6,22); rip=(1-np.abs(np.clip(a,-2,2))/2)**1.6; b=u(noise(705,2.0)); g=u(noise(706,.55)); pit=ss(1.25,2.3,noise(709,1.1)); h=.5*rip+.42*b+.05*g-.12*pit; h=blur(h.astype(np.float32),1.3); h=((h-h.min())/(h.max()-h.min())).astype(np.float32)
    c=ramp(np.clip(.25+.62*h+.13*u(a),0,1),[(0,(158,172,222)),(.35,(194,207,241)),(.65,(222,232,251)),(1,(251,253,255))]); r=rng(708); sp=(r.random((N,N))>.9982).astype(np.float32); sp=np.clip(cv2.GaussianBlur(sp,(0,0),.7)*3.2,0,1)
    return np.clip(shade(c,h,4.0,amb=.74,diff=.4,spec=.14,p=24,ao=.9)+sp[...,None]*.45,0,1),np.clip(h*.9+sp*.25,0,1).astype(np.float32)
@tex
def snowpath(): # and what is left of it after people have been to the shop and back
    a=u(noise(721,2.1)); g=u(noise(722,.8)); h=(.5+.26*a+.07*g).astype(np.float32); r=rng(723); dirt=u(noise(724,2.0)); T=np.zeros((N,N),np.float32)
    for k in range(17):
        x,y=r.random(2)*N; an=r.uniform(-28,28)+(180 if r.random()<.5 else 0); q=np.radians(an); L=r.uniform(24,29); z=float(r.uniform(.4,.85))
        m=np.zeros((N,N),np.uint8)
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                X,Y=x+ox,y+oy
                if not(-60<X<N+60 and -60<Y<N+60): continue
                f=lambda u_,v_:(int(X+np.cos(q)*u_+np.sin(q)*v_),int(Y+np.sin(q)*u_-np.cos(q)*v_))
                cv2.ellipse(m,f(0,L*.38),(int(L*.44),int(L*.72)),an,0,360,255,-1,cv2.LINE_AA); cv2.ellipse(m,f(0,-L*.78),(int(L*.36),int(L*.36)),an,0,360,255,-1,cv2.LINE_AA)
                for t in(-.12,.08,.28,.48,.68,.88): cv2.line(m,f(-L*.3,L*t),f(L*.3,L*t),150,2,cv2.LINE_AA)
        mf=blur(m.astype(np.float32)/255,1.4); rim=np.clip(blur(mf,5.5)-mf,0,1); h=h*(1-.5*mf*z)+rim*.3*z; T=np.maximum(T,mf*z)
    h=(h-h.min())/(h.max()-h.min()); c=ramp(np.clip(.16+.8*h+.08*g,0,1),[(0,(98,106,164)),(.35,(142,154,208)),(.7,(192,204,238)),(1,(240,245,255))]); k=(ss(.55,.95,dirt)*.42)[...,None]; c=c*(1-k)+c*col(214,176,150)*k
    return shade(c,h.astype(np.float32),5.2,amb=.68,diff=.46,spec=.24,p=24,ao=1.3),h.astype(np.float32)
@tex
def ice(): # you can see some way in
    a=noise(741,2.4); b=noise(742,1.9); f=u(warp(a,b*20,a*20)); cr=np.zeros((N,N),np.float32)
    for s,w,k in((743,.03,1.),(746,.02,.7),(749,.013,.5)): d1,d2,_=worley(s,{743:4,746:7,749:12}[s],jit=1.0); e=warp(d2-d1,noise(s+1,2.2)*7,noise(s+2,2.2)*7); cr=np.maximum(cr,(1-ss(0,w*2.4,e))*k)
    r=rng(752); bub=np.zeros((N,N),np.float32)
    for k in range(260):
        x,y=(r.random(2)*N).astype(int); R=int(r.integers(1,5)); 
        for ox in(-N,0,N):
            for oy in(-N,0,N): cv2.circle(bub,(int(x+ox),int(y+oy)),R,float(r.uniform(.3,.9)),1 if R>2 else -1,cv2.LINE_AA)
    h=np.clip(.45+.22*u(b)+.45*cr+.1*bub,0,1); c=ramp(contrast(.75*f+.25*u(b),1.5),[(0,(12,30,92)),(.4,(34,84,168)),(.75,(98,164,226)),(1,(190,228,250))]); c=c+(cr*.62)[...,None]*col(214,238,255)+(bub*.3)[...,None]*col(200,230,255)
    return shade(np.clip(c,0,1),h.astype(np.float32),5,amb=.62,diff=.45,spec=.75,p=34),h.astype(np.float32)
@tex
def fort(): # big dressed blocks, black with cold, with the frost standing in every joint
    n=N; yy,xx=np.mgrid[0:n,0:n]/n; yy=(yy+noise(761,2.4)*.0035)%1; xx=(xx+noise(762,2.4)*.0035)%1; R=[0,.22,.40,.62,.80,1.0]; row=np.digitize(yy,R)-1; row=np.clip(row,0,4); r=rng(763); Y0=np.array(R)[row]; Y1=np.array(R)[np.clip(row+1,0,5)]; cols=np.array([3,2,3,2,3])[row]; off=np.array([.1,.6,.35,.05,.7])[row]; cx=(xx*cols+off)%cols
    fx=np.minimum(cx%1,1-cx%1)/cols; fy=np.minimum(yy-Y0,Y1-yy); e=np.minimum(fx,fy).astype(np.float32); idn=r.random((5,4))[row,cx.astype(int)%4].astype(np.float32); m=ss(.002,.02,e); bev=ss(.0,.045,e); n1=noise(764,2.0); n2=noise(765,1.2); ch=ss(1.15,1.8,noise(766,1.5))
    h=(m*(.42+.16*idn+.2*bev)+.2*u(n1)*m+.05*u(n2)-.2*ch*m).astype(np.float32); c=ramp(contrast(.5*idn+.4*u(n1)+.1*u(n2),1.35),[(0,(22,24,50)),(.45,(56,60,104)),(.8,(96,102,152)),(1,(160,168,208))])*(.3+.7*m)[...,None]
    fr=np.clip((1-ss(.004,.03,e+noise(767,1.8)*.005))*ss(-1.0,.5,noise(768,2.0)),0,1); fr=np.maximum(fr,.55*ss(1.0,2.0,noise(769,1.9))); h=np.clip(h+.3*fr,0,1).astype(np.float32); c=c*(1-fr)[...,None]+col(178,204,244)*fr[...,None]
    return shade(c,h,8,spec=.36,p=16),h
@tex
def knit(): # stocking stitch
    g=26; yy,xx=np.mgrid[0:N,0:N]/N; X=xx*g; Y=yy*g*1.12; Y=yy*round(g*1.15); fx=X%1-.5; sk=np.abs(fx)*1.5; fy=(Y+sk)%1; a=np.clip(1-((np.abs(np.abs(fx)-.25))/.235)**2,0,1); b=np.clip(1-((fy-.5)/.52)**2,0,1); st=(np.sqrt(a)*b**.5).astype(np.float32); tw=.5+.5*np.sin((fy*3+np.sign(fx)*fx*7)*2*np.pi); n1=noise(781,2.4); f=noise(782,.5)
    h=(.76*st+.1*tw*st+.05*u(n1)+.08*u(f)).astype(np.float32); h/=h.max(); c=ramp(contrast(.88*h+.1*u(n1),1.35),[(0,(38,36,44)),(.4,(120,116,122)),(.75,(196,190,192)),(1,(250,246,244))]); return shade(c,h,6,spec=.1,p=8,ao=1.8),h
LIN=abs(float(np.ravel(col(128,128,128))[0])-.5)>.1 # does this painter work in linear light
@tex
def wallpaper(): # snowdrops. Nobody has ever noticed
    im=np.zeros((N,N,3),np.uint8); im[:]=(214,196,182); S=8; w=N//S; hh=np.full((N,N),150,np.uint8)
    for i in range(S):
        if i%2: im[:,i*w:(i+1)*w]=(188,164,156); hh[:,i*w:(i+1)*w]=142
        im[:,i*w:i*w+2]=(142,108,112); im[:,i*w+4:i*w+5]=(213,198,187)
    m=N//6; L=lambda pts,c,t: cv2.polylines(im,[np.array(pts,np.int32)],False,c,t,cv2.LINE_AA)
    for i in range(0,S,2):
        for j in range(-1,7):
            x=i*w+w//2; y=j*m+(m//2 if (i//2)%2 else 0)
            for s_ in(-1,1): L([(x,y+20),(x+s_*4,y+6),(x+s_*7,y-6)],(84,112,88),4)
            L([(x,y+20),(x,y-8),(x+3,y-16),(x+8,y-17)],(92,120,92),3); cv2.ellipse(im,(x+8,y-10),(6,8),0,0,360,(250,246,242),-1,cv2.LINE_AA); L([(x+8,y-14),(x+8,y-5)],(208,206,198),1); cv2.ellipse(hh,(x+8,y-10),(5,7),0,0,360,200,-1)
    c=im.astype(np.float32)/255; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32) if LIN else c; h=hh.astype(np.float32)/255; n1=noise(901,2.6); n2=noise(902,1.0); c=c*(1-.10*u(n1)-.05*u(n2))[...,None]; h=np.clip(h+.05*u(n2),0,1).astype(np.float32); return shade(c,h,1.6,spec=.06,p=8,ao=.6),h
@tex
def fir(): # needles
    h=np.zeros((N,N),np.float32); c=np.zeros((N,N,3),np.float32)+col(5,12,24); r=rng(791); pal=[col(14,44,56),col(22,62,66),col(34,84,80),col(16,36,60),col(52,104,98)]
    for k in range(5200):
        x,y=r.random(2)*N; L=r.uniform(14,30); a=np.pi/2+r.normal(0,.55); z=.15+.85*k/5200; cc=pal[r.integers(5)]*r.uniform(.6,1.5)*(.45+.75*z); dx,dy=np.cos(a)*L,np.sin(a)*L
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                X,Y=x+ox,y+oy
                if -40<X<N+40 and -40<Y<N+40: cv2.line(c,(int(X),int(Y)),(int(X+dx),int(Y+dy)),cc.tolist(),2,cv2.LINE_AA); cv2.line(h,(int(X),int(Y)),(int(X+dx),int(Y+dy)),float(z),2,cv2.LINE_AA)
    h=blur(h,.6); return shade(c,h,4.5,spec=.34,p=22,ao=1.3),h
FLOW.update(ice=(2,6),fort=(2,4),knit=(1,2),fir=(1,3))
# ---------- creature & cloth (neutral, tinted by material colour)
@tex
def velvet(): # crushed velvet / difference clouds
    a=noise(181,2.2); a=warp(a,noise(182,2.2)*26,noise(183,2.2)*26); d=np.abs(np.clip(a,-2.2,2.2))/2.2; d2=np.abs(np.clip(warp(noise(184,1.9),a*10,a*10),-2,2))/2; h=.6*d+.4*d2; h/=h.max()
    w=.03*u(noise(185,.2)); t=contrast(h,1.7,.42); return np.clip(shade(ramp(t,[(0,(48,46,54)),(.4,(116,112,120)),(.75,(182,178,184)),(1,(252,250,252))]),h,5,spec=.22,p=10)+w[...,None],0,1),h
@tex
def cloth(): # coarse weave with folds
    yy,xx=np.mgrid[0:N,0:N]; wv=.5+.25*np.sin(xx*2*np.pi*64/N)+.25*np.sin(yy*2*np.pi*64/N); f=noise(191,2.6,sx=1,sy=3); n1=noise(192,1.4); h=.6*u(f)+.16*wv+.24*u(n1)
    return shade(ramp(contrast(h,1.7),[(0,(52,50,56)),(.5,(142,138,142)),(1,(246,242,240))]),h.astype(np.float32),5,spec=.14,p=10),h.astype(np.float32)
@tex
def quilt():
    g=6; yy,xx=np.mgrid[0:N,0:N]/N; ci=(xx*g).astype(int); cj=(yy*g).astype(int); fx=xx*g%1; fy=yy*g%1; r=rng(201); pal=[col(150,38,40),col(188,142,74),col(60,72,130),col(196,184,160),col(76,104,82),col(116,52,96),col(168,86,44)]
    idm=r.integers(0,len(pal),(g,g)); c=np.array(pal)[idm[cj,ci]]; pt=r.integers(0,4,(g,g))[cj,ci]; pat=np.where(pt==1,(np.sin(fx*31)>.3),np.where(pt==2,((np.floor(fx*5)+np.floor(fy*5))%2)>0,np.where(pt==3,np.hypot((fx*4)%1-.5,(fy*4)%1-.5)<.2,0)))
    c=c*(1-.38*pat)[...,None]; e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy)); puff=ss(0,.35,e); st=(np.abs(e-.06)<.012)&(((np.maximum(fx,fy)*18)%1)>.4); n1=noise(202,1.8); h=(.7*puff+.3*u(n1)).astype(np.float32)
    c=np.where(st[...,None],col(230,220,190),c)*(.55+.75*u(n1))[...,None]; return shade(c.astype(np.float32),h,9,spec=.12),h
def metal(seed,stops,s=6,spec=.6):
    n1=noise(seed,1.6); n2=noise(seed+1,2.4); sc=noise(seed+2,1.2,sx=1,sy=16); pit=ss(1.1,2.0,noise(seed+3,1.0)); h=np.clip(.55+.2*u(n2)+.1*u(n1)+.12*u(sc)-.35*pit,0,1)
    return shade(ramp(contrast(.5*u(n2)+.3*u(n1)+.25*u(sc)-.4*pit,1.7),stops),h,s,spec=spec,p=22),h
@tex
def iron(): return metal(211,[(0,(14,13,20)),(.45,(58,58,74)),(.8,(124,126,148)),(1,(224,228,244))])
@tex
def brass(): return metal(221,[(0,(38,20,10)),(.4,(126,80,30)),(.75,(204,150,62)),(1,(255,232,160))])
@tex
def copper(): return metal(231,[(0,(40,14,12)),(.4,(140,62,40)),(.75,(214,120,78)),(1,(255,214,178))])
@tex
def bone():
    n1=noise(241,2.0,sx=1,sy=3); n2=noise(242,1.3); pit=ss(1.0,2.1,noise(243,1.1)); cr=1-ss(0,.045,np.abs(warp(noise(244,1.9),n1*8,n2*4))); h=np.clip(.65+.2*u(n1)+.1*u(n2)-.4*pit-.35*cr,0,1)
    return shade(ramp(contrast(.6*u(n1)+.4*u(n2)-.5*pit-.35*cr,1.4),[(0,(46,34,30)),(.35,(142,122,96)),(.7,(208,194,160)),(1,(252,246,222))]),h,6,spec=.4,p=26),h
@tex
def wax():
    n1=noise(251,2.6,sx=1,sy=5); n2=noise(252,2.0); h=.7*u(n1)+.3*u(n2)
    return shade(ramp(contrast(h,1.3),[(0,(150,112,74)),(.4,(218,186,134)),(1,(255,244,214))]),h,6,spec=.45,p=30),h
def skinny(seed,stops,s=6,spec=.35):
    d1,d2,_=worley(seed,26,jit=1); wr=noise(seed+1,2.0,sx=1,sy=.45); wr=warp(wr,noise(seed+2,2)*10,noise(seed+3,2)*10); rid=(1-np.abs(np.clip(wr,-2,2))/2)**3; n1=noise(seed+4,2.2); h=np.clip(.5+.18*ss(0,.4,d2-d1)-.3*rid+.2*u(n1),0,1)
    return shade(ramp(contrast(.55*u(n1)+.35*h+.1*u(noise(seed+5,1.0)),1.6),stops),h,s,spec=spec,p=22),h
@tex
def skin(): return skinny(261,[(0,(70,40,46)),(.4,(156,106,96)),(.75,(204,158,138)),(1,(246,216,196))])
@tex
def goblin(): return skinny(271,[(0,(14,34,16)),(.4,(48,96,42)),(.75,(98,154,66)),(1,(192,226,120))],7,.45)
@tex
def toad():
    r,h=skinny(281,[(0,(30,28,20)),(.4,(86,80,48)),(.75,(140,132,74)),(1,(214,206,140))],7,.5); d1,d2,_=worley(282,9,jit=1); w=1-ss(.1,.34,d1); h2=np.clip(h*.6+w*.6,0,1); return shade(r*(1-.45*w)[...,None]+col(120,60,40)*(.45*w)[...,None],h2,9,spec=.5,p=24),h2
@tex
def capblue(): # glowing dappled mushroom skin
    a=noise(291,1.7,sx=1,sy=3.2); a=warp(a,noise(292,2.3)*16,noise(293,2.3)*16); s=ss(.25,1.5,a); f=u(noise(294,1.2)); h=.45*u(a)+.4*s+.15*f
    c=ramp(contrast(.55*s+.3*u(a)+.15*f,1.5,.4),[(0,(8,10,44)),(.35,(24,34,140)),(.65,(60,96,250)),(.85,(130,186,255)),(1,(226,246,255))]); return shade(c,h,7,spec=.45,p=20),h
@tex
def capred():
    n1=noise(301,2.0); n2=noise(302,1.2,sx=1,sy=4); d1,d2,_=worley(303,8,jit=1); w=(1-ss(.18,.33,warp(d1,n1*7,n2*7))); h=np.clip(.3*u(n1)+.2*u(n2)+.6*w,0,1); c=ramp(contrast(.6*u(n1)+.4*u(n2),1.5),[(0,(56,4,16)),(.5,(168,18,24)),(1,(246,84,48))]); wc=ramp(u(n1),[(0,(150,140,170)),(1,(246,240,232))])
    return shade(c*(1-w)[...,None]+wc*w[...,None],h,9,spec=.5,p=22),h
@tex
def gill():
    xx=np.arange(N)/N; w=np.tile((.5+.5*np.sin(xx*2*np.pi*26)).astype(np.float32),(N,1)); n1=noise(311,1.8,sx=1,sy=6); w=warp(w,noise(312,2.5)*4,0*n1); h=.7*w**1.6+.3*u(n1)
    return shade(ramp(contrast(h,1.3),[(0,(16,16,48)),(.4,(64,74,150)),(.8,(150,180,236)),(1,(236,248,255))]),h,8,spec=.3),h
@tex
def stem():
    a=noise(321,1.9,sx=1,sy=7); a=warp(a,noise(322,2.4)*12,0*a); h=.6*u(a)+.4*(1-np.abs(np.clip(a,-2,2))/2)**2; return shade(ramp(contrast(h,1.5),[(0,(28,24,48)),(.4,(94,88,126)),(.75,(168,160,192)),(1,(240,234,246))]),h,8,spec=.3,p=18),h
@tex
def straw():
    a=noise(331,1.2,sx=1,sy=22); b=noise(332,1.4,sx=1,sy=10); a=warp(a,noise(333,2.5)*8,0*a); h=.6*u(a)+.4*u(b); return shade(ramp(contrast(h,1.9),[(0,(22,16,14)),(.4,(98,74,44)),(.75,(176,142,84)),(1,(240,216,150))]),h,8,spec=.25),h
@tex
def porcelain():
    n1=noise(341,2.4); cr=1-ss(0,.02,np.abs(warp(noise(342,2.2),n1*9,n1*5))); h=np.clip(.8+.1*u(n1)-.5*cr,0,1); return shade(ramp(u(n1)-.75*cr,[(0,(90,80,96)),(.3,(214,206,212)),(1,(255,250,246))]),h,4,spec=.4,p=40,ao=.8),h
@tex
def hair():
    a=noise(351,1.0,sx=1,sy=30); b=noise(352,1.6,sx=1,sy=9); a=warp(a,noise(353,2.6)*18,0*a); b=warp(b,noise(353,2.6)*18,0*b); h=.5*u(a)+.5*u(b); return shade(ramp(contrast(h,2.0),[(0,(30,30,42)),(.45,(128,126,142)),(.8,(206,206,216)),(1,(255,255,255))]),h,8,spec=.4,p=14),h
@tex
def paper():
    n1=noise(361,1.8); h=.5+.2*u(n1); c=ramp(u(n1),[(0,(150,122,84)),(1,(236,216,170))]); r=rng(362)
    for y in range(20,N-10,22):
        x=16
        while x<N-24:
            w=int(r.uniform(8,40)); cv2.line(c,(x,y+int(r.integers(-1,2))),(min(N-18,x+w),y+int(r.integers(-1,2))),(.24,.17,.14),2,cv2.LINE_AA); x+=w+9
    return shade(c,h.astype(np.float32),4,spec=.05),h.astype(np.float32)
# ---------- ornament
@tex
def carpet(): # long runner: border left/right, lattice in the middle, tiles along v
    n=N; c=np.zeros((n,n,3),np.float32)+col(74,10,16); g=np.zeros((n,n),np.float32); m=64
    def poly(p,cc,t): cv2.polylines(c,[np.array(p,np.int32)],True,cc,t,cv2.LINE_AA)
    gold=col(206,142,60).tolist(); dk=col(20,6,16).tolist(); blue=col(40,40,110).tolist(); cr=col(222,196,150).tolist()
    for oy in (-256,0,256,512):
        for ox in (160,352):
            X,Y=ox,oy+128
            for R,cc,t in ((108,gold,6),(88,dk,10),(66,gold,3),(44,blue,-1),(30,cr,3)):
                p=[(X,Y-R),(X+R*.86,Y),(X,Y+R),(X-R*.86,Y)]
                if t<0: cv2.fillPoly(c,[np.array(p,np.int32)],cc,cv2.LINE_AA)
                else: poly(p,cc,t)
            for a in range(4):
                cv2.circle(c,(int(X+66*np.cos(a*np.pi/2)),int(Y+76*np.sin(a*np.pi/2))),8,cr,-1,cv2.LINE_AA)
        cv2.circle(c,(256,oy+256),26,gold,4,cv2.LINE_AA); cv2.circle(c,(256,oy+256),12,blue,-1,cv2.LINE_AA)
    for x0,s in ((0,1),(n-1,-1)):
        a,b=sorted((x0,x0+s*46)); c[:,a:b]=col(22,8,20); 
        for k in range(16):
            y=k*32+16; p=np.array([(x0+s*10,y-12),(x0+s*36,y),(x0+s*10,y+12)],np.int32); cv2.polylines(c,[p],False,gold,3,cv2.LINE_AA)
        for xx in (4,48): cv2.line(c,(x0+s*xx,0),(x0+s*xx,n),gold,4)
    n1=noise(371,1.2); n2=noise(372,2.2); g=(c.mean(-1)*1.2+.3*u(n1)).astype(np.float32); c=c*(.45+.9*(.5*u(n1)+.5*u(n2)))[...,None]; return shade(c,g,4,spec=.06),g
@tex
def tapestry():
    n=N; c=np.zeros((n,n,3),np.float32)+col(26,24,74); gold=col(204,150,66).tolist(); red=col(140,24,30).tolist(); cr=col(214,196,160).tolist()
    cv2.rectangle(c,(14,14),(n-15,n-15),gold,8); cv2.rectangle(c,(34,34),(n-35,n-35),red,12); cv2.rectangle(c,(52,52),(n-53,n-53),gold,3)
    # an open hand over a small lamp
    hx,hy=256,190
    cv2.ellipse(c,(hx,hy),(92,58),0,180,360,cr,-1,cv2.LINE_AA); cv2.rectangle(c,(hx-92,hy),(hx+92,hy+16),cr,-1)
    for k,(dx,L) in enumerate(((-80,86),(-38,120),(4,128),(46,112),(84,70))): cv2.line(c,(hx+dx,hy),(hx+dx+(6 if dx>0 else -6),hy+L),cr,24,cv2.LINE_AA)
    cv2.circle(c,(256,390),30,col(255,190,70).tolist(),-1,cv2.LINE_AA)
    for a in range(12):
        t=a*np.pi/6; cv2.line(c,(int(256+40*np.cos(t)),int(390+40*np.sin(t))),(int(256+66*np.cos(t)),int(390+66*np.sin(t))),gold,5,cv2.LINE_AA)
    r=rng(381)
    for k in range(60): cv2.circle(c,tuple(int(v) for v in r.integers(70,n-70,2)),2,gold,-1,cv2.LINE_AA)
    n1=noise(382,1.2); n2=noise(383,2.0,sx=3,sy=1); g=(c.mean(-1)+.3*u(n1)).astype(np.float32); return shade(c*(.4+.9*(.5*u(n1)+.5*u(n2)))[...,None],g,4,spec=.08),g
@tex
def stained():
    d1,d2,i=worley(391,9,jit=1); pal=np.array([col(200,30,60),col(40,60,230),col(120,30,210),col(240,150,40),col(30,170,120),col(70,120,255),col(160,40,170)]); idv=rng(392).integers(0,len(pal),81); yy,xx=np.mgrid[0:N,0:N]/N-.5; R=np.hypot(xx,yy)
    c=pal[idv[i]]; ring=(np.abs(R-.22)<.012)|(np.abs(R-.4)<.012)|((np.abs((np.arctan2(yy,xx)*4/np.pi+.5)%1-.5)*R<.008)&(R<.4)); lead=(d2-d1<.09)|ring; lum=.55+.6*u(noise(393,2)); c=c*lum[...,None]*np.where(R<.22,1.35,1)[...,None]
    c=np.where(lead[...,None],col(6,5,10),c).astype(np.float32); h=np.where(lead,1.,.4).astype(np.float32); return np.clip(c*1.15,0,1),blur(h,1.2)
@tex
def wing():
    n1=noise(401,1.6); d1,d2,_=worley(402,7,jit=1); vein=1-ss(0,.06,d2-d1); sp=1-ss(.12,.2,np.abs(d1-.3)); h=.4*u(n1)+.6*vein; return shade(ramp(contrast(.6*u(n1)+.3*sp,1.3),[(0,(40,34,50)),(.5,(136,122,130)),(1,(236,224,206))])*(1-.6*vein)[...,None],h.astype(np.float32),5,spec=.15),h.astype(np.float32)

# ---------- sprites
def sprite(name,rgb,a,q=88):
    img=np.dstack([(np.clip(rgb,0,1)*255).astype(np.uint8)[...,::-1],(np.clip(a,0,1)*255).astype(np.uint8)]); cv2.imwrite(f'{OUT}/{name}.webp',img,[cv2.IMWRITE_WEBP_QUALITY,q])
def sprites():
    n=128; yy,xx=(np.mgrid[0:n,0:n]+.5)/n*2-1; R=np.hypot(xx,yy); w=np.ones((n,n,3))
    sprite('s_glow',w,np.clip(1-R,0,1)**2.4)
    a=np.clip(1-R,0,1)**3+np.clip(1-np.abs(xx)*26,0,1)*np.clip(1-np.abs(yy),0,1)**3*.8+np.clip(1-np.abs(yy)*26,0,1)*np.clip(1-np.abs(xx),0,1)**3*.8; sprite('s_star',w,a)
    # soft smoke puff
    n=256; yy,xx=(np.mgrid[0:n,0:n]+.5)/n*2-1; R=np.hypot(xx,yy); n1=noise(501,2.4,n); sprite('s_smoke',np.ones((n,n,3))*(.7+.3*u(n1))[...,None],np.clip(1-R**1.6,0,1)**1.3*u(n1,-1.6,1.8))
    # flame sheet 4x4
    S=128; sheet=np.zeros((S*4,S*4,3)); al=np.zeros((S*4,S*4)); big=noise(511,2.9,256); yy,xx=(np.mgrid[0:S,0:S]+.5)/S
    for f in range(16):
        ph=f/16; Y=1-yy; smp=lambda a,b,o:cv2.remap(big,((xx*a+o)%256).astype(np.float32),((yy*b+ph*256)%256).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); nx=smp(34,120,40)+.35*smp(90,230,10); cx=.5+nx*.075*Y**1.1; wd=.25*np.clip(1-Y*1.02,0,1)**.7*np.clip(Y*9,0,1)**.5*(1+.22*smp(20,200,120)*Y)+1e-3
        d=np.abs(xx-cx)/wd; v=np.clip(1.15-d,0,1)*np.clip((1-Y)*1.6+.25*nx,0,1); v=ss(0,.8,v); j,i=divmod(f,4); al[j*S:(j+1)*S,i*S:(i+1)*S]=v; sheet[j*S:(j+1)*S,i*S:(i+1)*S]=ss(.35,1.0,v)[...,None]*.75+.25
    sprite('s_flame',sheet,al)
    # slash arc
    n=256; yy,xx=(np.mgrid[0:n,0:n]+.5)/n*2-1; R=np.hypot(xx,yy); th=np.arctan2(yy,xx); k=np.clip((th+np.pi*.75)/(np.pi*1.5),0,1); a=np.exp(-((R-.8+.12*(1-k))/(.02+.11*k))**2)*k**1.4*(th>-np.pi*.75)*(th<np.pi*.75); a*=np.clip((np.pi*.75-th)*6,0,1); sprite('s_slash',np.ones((n,n,3)),a)
    # ward rune ring
    n=512; img=np.zeros((n,n),np.uint8); c=(n//2,n//2)
    for r,t in ((246,3),(226,1),(180,2),(96,2)): cv2.circle(img,c,r,255,t,cv2.LINE_AA)
    r=rng(521)
    for k in range(36):
        t=k*np.pi/18; R1,R2=184,222; p=lambda R,q:(int(c[0]+R*np.cos(q)),int(c[1]+R*np.sin(q)))
        ty=r.integers(0,5); cv2.line(img,p(190,t),p(218,t),255,2,cv2.LINE_AA)
        if ty==0: cv2.line(img,p(218,t),p(204,t+.06),255,2,cv2.LINE_AA)
        if ty==1: cv2.line(img,p(190,t),p(204,t+.06),255,2,cv2.LINE_AA); cv2.line(img,p(204,t+.06),p(218,t),255,2,cv2.LINE_AA)
        if ty==2: cv2.circle(img,p(204,t+.04),5,255,2,cv2.LINE_AA)
        if ty==3: cv2.line(img,p(204,t-.03),p(204,t+.05),255,2,cv2.LINE_AA)
    for k in range(5):
        t=-np.pi/2+(k-2)*.34; cv2.line(img,p(96,t+np.pi),p(176,t*1.0+np.pi),255,2,cv2.LINE_AA)
    for k in range(16):
        t=k*np.pi/8; cv2.line(img,p(100,t),p(176,t+np.pi/8),255,1,cv2.LINE_AA); cv2.line(img,p(100,t+np.pi/8),p(176,t),255,1,cv2.LINE_AA)
    a=img/255.; sprite('s_ward',np.ones((n,n,3)),np.clip(a+cv2.GaussianBlur(a,(0,0),5)*.8,0,1))
    # grass & reed cards
    for nm,cnt,seed,cols,ht,lean in (('c_grass',46,531,[(10,24,34),(26,70,66),(80,140,110)],(.35,.8),.35),('c_reed',30,532,[(12,10,18),(56,48,44),(130,112,80)],(.7,1.0),.12)):
        n=256; img=np.zeros((n,n,3),np.float32)+col(*cols[0]); al=np.zeros((n,n),np.float32); r=rng(seed)
        for k in range(cnt):
            x=r.uniform(.12,.88)*n; H=r.uniform(*ht)*n; L=r.uniform(-lean,lean)*H; w0=r.uniform(3,6) if nm=='c_grass' else r.uniform(2,4); m=14; b=r.uniform(.6,1.5)
            for s in range(m):
                t0,t1=s/m,(s+1)/m; p0=(int(x+L*t0*t0),int(n-H*t0)); p1=(int(x+L*t1*t1),int(n-H*t1)); cc=(col(*cols[0])*(1-t0)+col(*cols[1])*t0)*b+col(*cols[2])*t0**3*.7; cv2.line(img,p0,p1,cc.tolist(),max(1,int(w0*(1-t0*.8))),cv2.LINE_AA); cv2.line(al,p0,p1,1.,max(1,int(w0*(1-t0*.8))),cv2.LINE_AA)
            if nm=='c_reed' and k%3==0:
                p=(int(x+L),int(n-H+14)); cv2.ellipse(img,p,(5,15),0,0,360,col(74,44,30).tolist(),-1,cv2.LINE_AA); cv2.ellipse(al,p,(5,15),0,0,360,1.,-1,cv2.LINE_AA)
        sprite(nm,img,al)
    # twig canopy card
    n=512; img=np.zeros((n,n),np.uint8); r=rng(541)
    def br(x,y,a,L,w,d):
        x2,y2=x+np.cos(a)*L,y+np.sin(a)*L; cv2.line(img,(int(x),int(y)),(int(x2),int(y2)),255,max(1,int(w)),cv2.LINE_AA)
        if d>0:
            for _ in range(r.integers(2,4)): br(x2,y2,a+r.uniform(-.75,.75),L*r.uniform(.6,.85),w*.62,d-1)
    for k in range(5): br(n/2+r.uniform(-20,20),n-4,-np.pi/2+(k-2)*.32,92,11,6)
    a=img/255.; sprite('c_twig',np.ones((n,n,3))*(col(30,28,44))*(.6+.8*u(noise(542,1.6,n)))[...,None],a)
    # leaves clump
    n=256; img=np.zeros((n,n,3),np.float32)+col(8,14,22); al=np.zeros((n,n),np.float32); r=rng(551)
    for k in range(420):
        t=r.uniform(0,2*np.pi); R=r.random()**.6*.44*n; x,y=n/2+R*np.cos(t),n/2+R*np.sin(t); cc=col(*[(16,30,44),(24,52,60),(34,40,84),(20,40,40)][r.integers(4)])*r.uniform(.6,1.9)*(1.25-y/n); ax=(int(r.uniform(5,10)),int(r.uniform(2,4))); an=r.uniform(0,180); cv2.ellipse(img,(int(x),int(y)),ax,an,0,360,cc.tolist(),-1,cv2.LINE_AA); cv2.ellipse(al,(int(x),int(y)),ax,an,0,360,1.,-1,cv2.LINE_AA)
    sprite('c_leaf',img,al)
    # moon
    n=512; yy,xx=(np.mgrid[0:n,0:n]+.5)/n*2-1; xx/=.94; yy/=.94; R=np.hypot(xx,yy); z=np.sqrt(np.clip(1-R*R,0,1)); a=noise(561,2.6,n); b=noise(562,1.7,n); m=ss(-.4,1.0,a); h=.6*u(b)+.4*u(a); r=rng(563)
    for k in range(46):
        cx,cy=r.uniform(-.85,.85,2); rr=r.uniform(.02,.11); d=np.hypot(xx-cx,yy-cy)/rr; h+=.35*np.exp(-((d-1)/.22)**2)-.3*(d<1)*(1-d*d)
    c=ramp(.75-.45*m+.2*u(b),[(0,(52,58,110)),(.5,(140,150,206)),(1,(240,246,255))]); c=shade(c,h.astype(np.float32),5,spec=.1,ao=.8); lit=np.clip(xx*-.35+yy*-.3+z*.95,0,1)**.8; sprite('s_moon',c*lit[...,None]*1.2,1-ss(.985,1.0,R))
    # caustic web for water: periodic ridged
    n=256; a=noise(571,2.3,n); b=noise(572,2.3,n); w=(1-np.abs(np.clip(warp(a,b*12,a*8),-1.6,1.6))/1.6)**5; w2=(1-np.abs(np.clip(warp(b,a*10,b*10),-1.6,1.6))/1.6)**5; cl=u(noise(573,3.0,n)); cv2.imwrite(f'{OUT}/water.webp',(np.dstack([cl,w2,w])*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])

# ---------- skies (equirect, horizontally periodic)
def sky(name,seed,stops,neb,star=1.0,cloud=None,streak=1.0,W=2048,H=1024,q=80):
    def pn(s,beta,sx=1.,sy=1.):
        r=rng(s); f=np.fft.fft2(r.standard_normal((H*2,W))); ky=np.fft.fftfreq(H*2)[:,None]*H*2*sy; kx=np.fft.fftfreq(W)[None,:]*W*sx; k=np.hypot(kx,ky); k[0,0]=1; a=k**(-beta*.72)*(k*k/(k*k+10.0)); a[0,0]=0; x=np.fft.ifft2(f*a).real[:H]; return ((x-x.mean())/x.std()).astype(np.float32)
    v=np.linspace(1,0,H,dtype=np.float32)[:,None]*np.ones((1,W),np.float32) # 1 zenith .. 0 nadir
    el=(v-.5)*2; c=ramp(np.clip(el,0,1),stops)
    warpx,warpy=pn(seed+9,3.0)*60,pn(seed+8,3.0)*40; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    def w(x,k=1): return cv2.remap(x,(xx+warpx*k)%W,np.abs(yy+warpy*k),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    for i,(cc,lo,hi,amt,beta) in enumerate(neb):
        m=ss(lo,hi,w(pn(seed+20+i,beta)))*np.clip(el*3+.15,0,1); c+=(m*amt)[...,None]*col(*cc)
    if star>0:
        r=rng(seed+50); s=np.zeros((H,W),np.float32); cnt=int(5200*star); den=np.clip(.35+.5*w(pn(seed+20,3.0)),.05,1.2)
        for k in range(cnt):
            x=int(r.random()*W); y=int(H*.5*np.arccos(r.uniform(0,1))/(np.pi/2)); 
            if r.random()>den[min(y,H-1),x]: continue
            b=r.random()**5; 
            s[y,x]=min(1.,.3+b*1.4)
            if b>.6: s[y,(x+1)%W]=.5; s[y,x-1]=.5; s[min(H-1,y+1),x]=.5; s[max(0,y-1),x]=.5
        g=cv2.GaussianBlur(s,(0,0),1.6)*1.6+cv2.GaussianBlur(s,(0,0),6)*4; tint=np.stack([.72+.28*u(pn(seed+60,2.5)),.76+0*s,1.0+0*s],-1); c+=np.clip(s+g*.55,0,1.3)[...,None]*tint*np.clip(el*5,0,1)[...,None]
    if cloud:
        cc,dk,lo,hi,amt,sy=cloud; n1=w(pn(seed+70,2.3,1.,sy)); n2=w(pn(seed+71,1.9,1.,sy)); m=ss(lo,hi,n1+.35*n2)*amt; lit=u(n1-np.roll(n1,14,0)*1.0,-.5,.5)*.6+.4*u(n2); cl=ramp(contrast(lit,1.8),[(0,dk),(.55,tuple(int(.5*(a+b)) for a,b in zip(cc,dk))),(1,cc)]); m=m*np.clip(el*6+.3,0,1); c=c*(1-m)[...,None]+cl*m[...,None]
    cv2.imwrite(f'{OUT}/{name}.webp',(np.clip(c[:H//2+32],0,1)*255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q])
def skies():
    sky('sky_undercap',1000,[(0,(26,18,120)),(.18,(22,12,96)),(.5,(16,8,70)),(1,(6,4,34))],[((96,40,230),-.2,1.6,.75,2.7),((40,60,255),.2,1.9,.6,2.5),((190,60,220),.9,2.4,.5,2.4)],1.3)
    sky('sky_soak',1100,[(0,(34,24,88)),(.2,(22,16,66)),(.5,(10,10,40)),(1,(4,5,20))],[((90,50,170),0,2.0,.7,2.9),((50,60,170),.3,2.2,.5,2.4),((150,90,190),1.0,2.6,.45,2.3)],2.4)
    sky('sky_nave',1200,[(0,(16,24,92)),(.3,(10,14,58)),(1,(2,3,16))],[((30,70,230),0,1.8,.6,2.6)],.8)
    sky('sky_lowtide',1300,[(0,(188,44,16)),(.1,(128,22,14)),(.35,(60,10,20)),(1,(14,4,22))],[((210,60,20),.5,2.2,.35,2.8)],.25,((214,70,30),(26,5,14),-.3,.9,.9,4.0))
    sky('sky_hand',1400,[(0,(74,64,168)),(.2,(44,34,120)),(.5,(22,14,66)),(1,(8,5,26))],[((130,90,255),0,2,.5,2.6)],.7,((178,170,255),(14,10,34),-.35,1.1,.92,1.6))
    sky('sky_morrow',1700,[(0,(20,44,255)),(.1,(8,22,214)),(.26,(5,9,120)),(.5,(3,4,44)),(1,(1,1,14))],[((40,110,255),.3,2.2,.45,2.8),((90,40,255),.8,2.6,.4,2.4)],1.9)
    sky('sky_morning',1500,[(0,(255,206,140)),(.1,(255,170,120)),(.3,(210,130,170)),(.6,(96,110,200)),(1,(40,60,150))],[((255,200,160),.2,2,.3,2.8)],.12,((255,226,190),(180,96,140),.1,1.5,.75,2.6))
def skies2():
    sky('sky_fair',1800,[(0,(104,22,120)),(.14,(56,16,136)),(.45,(26,10,100)),(1,(8,4,46))],[((230,40,190),-.1,1.7,.55,2.7),((110,50,255),.0,1.8,.7,2.5),((60,60,255),.6,2.2,.4,2.4)],2.6)
    sky('sky_pond',1900,[(0,(186,40,10)),(.1,(136,26,8)),(.35,(88,14,10)),(1,(44,6,12))],[((220,70,20),.6,2.4,.3,2.8)],0,((132,28,14),(34,7,14),-.25,.9,.88,5.0))
    sky('sky_tall',2000,[(0,(12,74,128)),(.1,(8,40,100)),(.32,(3,10,42)),(1,(0,1,9))],[((20,110,170),.4,2.4,.35,2.8)],1.1)
    sky('sky_wood',2100,[(0,(24,60,190)),(.18,(12,30,128)),(.5,(5,10,60)),(1,(1,2,20))],[((40,90,255),0,2,.55,2.6),((90,60,220),.6,2.4,.35,2.4)],1.7)
    sky('sky_storm',2200,[(0,(140,128,206)),(.18,(84,72,150)),(.5,(38,30,88)),(1,(12,9,38))],[((150,120,255),0,2,.4,2.6)],.4,((226,220,255),(20,15,46),-.5,.85,.97,1.4))
    sky('sky_ring',2300,[(0,(58,18,96)),(.14,(60,15,104)),(.45,(26,7,64)),(1,(7,2,26))],[((150,40,210),.1,2.0,.5,2.7)],.5,((120,44,184),(13,4,32),-.2,1.0,.84,4.6))
def skies3():
    sky('sky_glass',2400,[(0,(255,70,150)),(.06,(214,44,160)),(.18,(120,26,160)),(.4,(48,16,116)),(.7,(18,8,66)),(1,(6,3,28))],[((90,60,255),.3,2.0,.4,2.6)],1.0,((255,120,190),(44,12,96),.35,1.2,.7,5.0))
def skies4(): # the side roads
    # looking up from the bottom: dark at the edges, and a long way overhead something that might be daylight
    sky('sky_deep',2500,[(0,(4,40,58)),(.2,(4,52,72)),(.5,(8,84,104)),(.8,(26,146,158)),(1,(120,226,214))],[((40,170,180),.0,2.0,.35,2.9),((10,60,120),.4,2.2,.4,2.6)],0,((150,240,226),(6,58,78),.15,1.3,.5,3.2))
    sky('sky_deepday',2600,[(0,(26,120,130)),(.2,(50,160,160)),(.5,(120,206,186)),(.8,(224,236,190)),(1,(255,250,214))],[((255,240,190),.0,2.0,.3,2.9)],0,((255,252,226),(70,176,170),.1,1.3,.6,3.0))
    sky('sky_kar',2700,[(0,(150,132,214)),(.1,(108,100,200)),(.3,(50,58,150)),(.6,(20,28,92)),(1,(6,10,44))],[((160,150,255),0,2,.4,2.6)],.6,((214,214,255),(58,60,132),-.1,1.2,.8,2.2))
    sky('sky_rail',2800,[(0,(92,40,130)),(.08,(66,32,128)),(.25,(28,22,96)),(.55,(10,12,54)),(1,(2,3,22))],[((120,70,220),.2,2.2,.4,2.8)],2.2,((150,120,220),(20,14,60),.1,1.3,.7,7.0))
def skies5(): # the last train
    # the ceiling of the sleeping car, if you are lying on your back and have nearly gone
    sky('sky_sleep',2900,[(0,(150,84,150)),(.1,(96,62,160)),(.32,(40,40,140)),(.65,(20,24,96)),(1,(8,10,56))],[((200,140,255),.0,2.0,.4,2.8),((90,120,255),.3,2.3,.4,2.6)],.9,((236,190,255),(48,36,120),-.1,1.2,.9,2.6))
    # the terminus: smoke, iron, and nobody has cleaned the glass
    sky('sky_iron',3000,[(0,(120,54,40)),(.1,(86,38,58)),(.3,(38,24,74)),(.6,(14,14,52)),(1,(4,5,24))],[((255,140,60),.0,1.6,.3,3.0)],.8,((190,110,90),(22,14,44),.0,1.4,.8,3.2))
def skies6(): # snow
    # over the big trees: so cold that there is nothing left in it but stars
    sky('sky_fir',3100,[(0,(38,66,190)),(.1,(24,44,168)),(.28,(12,22,116)),(.55,(6,10,62)),(1,(2,3,24))],[((60,110,255),.1,1.9,.5,2.8),((130,60,240),.5,2.3,.5,2.5),((40,190,200),1.0,2.7,.3,2.4)],3.0)
    # the lake
    sky('sky_mere',3200,[(0,(30,72,235)),(.08,(16,46,210)),(.24,(7,20,142)),(.5,(4,8,68)),(1,(1,2,22))],[((50,120,255),.2,2.1,.5,2.9),((90,60,255),.7,2.5,.4,2.4)],2.4,((90,130,255),(6,12,60),.5,1.7,.5,5.0))
    # behind the winter quarters: violet, and coming this way
    sky('sky_quart',3300,[(0,(96,76,196)),(.14,(66,48,160)),(.4,(32,20,96)),(1,(10,6,36))],[((150,100,255),.0,2.0,.5,2.7),((210,120,240),.9,2.4,.35,2.4)],.9,((206,186,255),(18,10,52),-.35,1.0,.9,1.7))
    # there is a ring round the moon
    sky('sky_halo',3400,[(0,(60,16,86)),(.1,(74,18,104)),(.3,(46,10,92)),(.6,(18,5,52)),(1,(5,2,20))],[((180,50,220),.0,1.9,.55,2.8),((230,90,60),1.1,2.6,.4,2.7)],1.1,((150,60,196),(16,4,38),-.1,1.1,.8,6.5))
    # HIS
    sky('sky_brow',3500,[(0,(70,76,150)),(.15,(46,48,118)),(.45,(22,20,68)),(1,(7,6,26))],[((130,120,230),-.2,1.6,.6,2.7)],.55,((214,216,255),(12,10,36),-.6,.75,.97,1.5))
    # and the morning after
    sky('sky_first',3600,[(0,(255,196,128)),(.05,(255,170,122)),(.14,(246,138,142)),(.3,(188,116,190)),(.55,(104,98,204)),(1,(44,58,158))],[((255,190,170),.2,2,.35,2.8)],.35,((255,214,176),(150,84,160),.15,1.4,.75,4.6))
def skies7(): # an hour before that. It has not come up, but it has been told
    sky('sky_dawn',3700,[(0,(255,158,112)),(.035,(236,128,124)),(.09,(184,98,152)),(.18,(116,78,176)),(.34,(52,52,158)),(.62,(20,26,104)),(1,(6,9,56))],[((255,150,170),-.1,1.8,.35,2.8),((120,110,255),.6,2.3,.4,2.5)],1.3,((255,170,170),(58,40,130),.05,1.3,.8,4.4))
if __name__=='__main__':
    want=sys.argv[1:]
    for k,f in T.items():
        if want and k not in want: continue
        r,h=f(); r=flow(r.astype(np.float32),*FLOW[k]) if k in FLOW else r; save(k,r,h)
    if not want or 'sprites' in want: sprites()
    if not want or 'skies' in want: skies()
    if not want or 'skies2' in want: skies2()
    if not want or 'skies3' in want: skies3()
    if not want or 'skies4' in want: skies4()
    if not want or 'skies5' in want: skies5()
    if not want or 'skies6' in want: skies6()
    if not want or 'skies7' in want: skies7()
