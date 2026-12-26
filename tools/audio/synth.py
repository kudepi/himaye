"""A small sampler-less synth with the manners of a 1996 sound module: additive voices, a big dark hall, a little wow and grit."""
import numpy as np, subprocess, os
from scipy.signal import fftconvolve, butter, sosfilt, lfilter
SR=32000; OUT='assets/audio'; os.makedirs(OUT,exist_ok=True); rg=np.random.default_rng(7)
N2={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def hz(n):
    if isinstance(n,(int,float)): return 440*2**((n-69)/12)
    p=N2[n[0].lower()]; i=1
    while i<len(n) and n[i] in '#b': p+=1 if n[i]=='#' else -1; i+=1
    return 440*2**((p+12*(int(n[i:])+1)-69)/12)
def midi(n): 
    p=N2[n[0].lower()]; i=1
    while i<len(n) and n[i] in '#b': p+=1 if n[i]=='#' else -1; i+=1
    return p+12*(int(n[i:])+1)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[max(20,lo),min(hi,SR*.49)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,min(f,SR*.49),'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def env(n,a,d,s,r,hold):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4)); e=np.where(t>a,s+(1-s)*np.exp(-(t-a)/max(d,1e-3)),e); rel=np.clip(1-(t-hold)/max(r,1e-3),0,1); return e*np.where(t>hold,rel**1.6,1)
def T(d): return np.arange(int(d*SR))/SR
def partials(f,t,amps,vib=0,vr=5,det=0,ph=None):
    y=np.zeros(len(t)); fm=2*np.pi*f*(1+det)*t+ (vib*f/vr)*np.sin(2*np.pi*vr*t+rg.uniform(0,6))*np.minimum(1,t/.6)
    for k,a in amps:
        if f*k<SR*.46 and abs(a)>1e-4: y+=a*np.sin(k*fm+(ph if ph is not None else rg.uniform(0,6)))
    return y
def formant(f,k,F): 
    x=f*k; return sum(g*np.exp(-((x-c)/w)**2) for c,w,g in F)
AH=[(650,160,1),(1080,180,.6),(2650,320,.22),(200,150,.5)]; OO=[(320,120,1),(800,160,.35),(2300,300,.06)]; EE=[(280,110,1),(2200,300,.35),(2900,300,.2)]
def choir(f,d,v=1,F=AH):
    t=T(d+.9); y=np.zeros((2,len(t))); A=[(k,formant(f,k,F)/k**.35) for k in range(1,40) if f*k<5200]
    for i in range(4): s=partials(f,t,A,.007,rg.uniform(4.6,5.8),rg.uniform(-.0045,.0045)); p=(i+.5)/4; y+=np.stack([s*np.cos(p*1.57),s*np.sin(p*1.57)])
    br=bp(rg.standard_normal(len(t)),500,2600)*.05; return (y/5+br)*env(len(t),.35,2,.85,.8,d)*v*.55
def strings(f,d,v=1,bright=1.0,a=.22):
    t=T(d+.6); y=np.zeros((2,len(t))); A=[(k,1/k*np.exp(-(f*k/(2300*bright))**1.2)) for k in range(1,36) if f*k<7500]
    for i in range(5): s=partials(f,t,A,.004,rg.uniform(4.8,6.2),rg.uniform(-.006,.006)); p=(i+.5)/5; y+=np.stack([s*np.cos(p*1.57),s*np.sin(p*1.57)])
    return y/4.5*env(len(t),a,1.4,.8,.5,d)*v*.5
def pluck(f,d,v=1,dec=1.4,br=1.0,body=1): # lute / harp
    L=min(max(d,.4)+1.2,3.2); t=T(L); y=np.zeros(len(t))
    for k in range(1,22):
        fk=f*k*np.sqrt(1+.00035*k*k)
        if fk>SR*.45: break
        y+=np.sin(2*np.pi*fk*t+rg.uniform(0,.4))*abs(np.sin(k*.43))/k**.75*np.exp(-t*(1.0+k*.55/br)/dec*(f/220)**.35)
    y+=lp(rg.standard_normal(len(t)),2600)*np.exp(-t*160)*.35; return st(y*np.minimum(1,t/.0015)*v*.5)
def harpsi(f,d,v=1): 
    L=min(d+.5,2.6); t=T(L); y=sum(np.sin(2*np.pi*f*k*t)*(.9 if k%2 else .7)/k**.35*np.exp(-t*(1.6+k*.22)) for k in range(1,26) if f*k<SR*.45); y+=.4*sum(np.sin(2*np.pi*f*2*k*t)/k**.5*np.exp(-t*(2.2+k*.3)) for k in range(1,12) if f*2*k<SR*.45); return st(y*np.where(t>d,np.exp(-(t-d)*14),1)*np.minimum(1,t/.001)*v*.17)
def musicbox(f,d,v=1): t=T(3.0); y=sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t*dc) for r,a,dc,p in ((1,1,1.7,0),(2.0,.25,2.6,1),(3.98,.35,5,2),(6.1,.18,9,.3),(9.7,.1,16,.9))); y+=hp(rg.standard_normal(len(t)),3000)*np.exp(-t*220)*.12; return st(y*np.minimum(1,t/.0012)*v*.42,rg.uniform(-.35,.35))
def bell(f,d,v=1,L=6.5): t=T(L); y=sum(a*np.sin(2*np.pi*f*r*t+rg.uniform(0,6))*np.exp(-t*dc) for r,a,dc in ((.5,.7,.35),(1,1,.6),(1.19,.6,.75),(1.5,.35,1.0),(2,.6,1.2),(2.52,.3,1.9),(3.01,.25,2.5),(4.1,.18,3.6),(5.4,.1,5.5))); return st(y*np.minimum(1,t/.002)*v*.33)
def organ(f,d,v=1,st_=((.5,.5),(1,1),(2,.7),(3,.35),(4,.4),(6,.15),(8,.2))): t=T(d+.25); y=sum(a*np.sin(2*np.pi*f*k*t+.003*np.sin(2*np.pi*6*t)*k) for k,a in st_ if f*k<SR*.45); y+=bp(rg.standard_normal(len(t)),f,f*3+300)*.04; return st(y*env(len(t),.05,9,1,.22,d)*v*.22)
def flute(f,d,v=1): t=T(d+.25); y=partials(f,t,[(1,1),(2,.22),(3,.10),(4,.03)],.006,5.1); br=bp(rg.standard_normal(len(t)),f*.9,f*2.6)*.22; return st((y+br*(.4+.6*np.exp(-t*7)))*env(len(t),.07,1.2,.85,.22,d)*v*.42)
def horn(f,d,v=1): 
    t=T(d+.5); e=env(len(t),.16,2.5,.8,.4,d); y=np.zeros(len(t)); ph=2*np.pi*f*t+.012*np.sin(2*np.pi*4.7*t)*np.minimum(1,t/.8)*f/40
    for k in range(1,14):
        if f*k<7000: y+=np.sin(k*ph+k)*np.exp(-((k-1)/(1.2+3.6*e))**1.1)/k**.3
    return st(lp(y,2600)*e*v*.27)
def bass(f,d,v=1): t=T(d+.3); y=partials(f,t,[(1,1),(2,.5),(3,.25),(4,.12)],0); return st(y*env(len(t),.012,.7,.45,.25,d)*v*.6)
def drone(f,d,v=1): t=T(d+2); y=np.stack([sum(np.sin(2*np.pi*f*k*(1+q*.0007*s)*t+s*k)*a*(1+.4*np.sin(2*np.pi*(.05+.03*k)*t+k*s)) for q,(k,a) in enumerate(((1,1),(1.5,.35),(2,.4),(3,.18),(4,.08)))) for s in (1,-1)]); return y*env(y.shape[1],1.8,9,1,1.8,d)*v*.28
def timp(f,d,v=1): t=T(1.8); fr=f*(1+.12*np.exp(-t*26)); ph=np.cumsum(fr)/SR*2*np.pi; y=np.sin(ph)*np.exp(-t*2.6)+.5*np.sin(ph*1.5+1)*np.exp(-t*4)+.3*np.sin(ph*1.98)*np.exp(-t*5)+lp(rg.standard_normal(len(t)),900)*np.exp(-t*40)*.8; return st(y*v*.8)
def kick(v=1): t=T(.5); y=np.sin(2*np.pi*np.cumsum(46+110*np.exp(-t*34))/SR)*np.exp(-t*9)+lp(rg.standard_normal(len(t)),1500)*np.exp(-t*90)*.3; return st(y*v)
def frame(v=1,f=150): t=T(.6); y=np.sin(2*np.pi*np.cumsum(f*(1+.4*np.exp(-t*40)))/SR)*np.exp(-t*11)*.8+bp(rg.standard_normal(len(t)),300,2500)*np.exp(-t*34)*.6; return st(y*v*.8)
def snare(v=1): t=T(.4); y=bp(rg.standard_normal(len(t)),900,7000)*np.exp(-t*17)+np.sin(2*np.pi*185*t)*np.exp(-t*24)*.7; return st(y*v*.6)
def tick(v=1): t=T(.09); return st(hp(rg.standard_normal(len(t)),5200)*np.exp(-t*60)*v*.35,.3)
def anvil(v=1): t=T(1.4); y=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in ((820,1,5),(1310,.8,6),(2230,.6,8),(3170,.5,11),(4710,.3,16))); return st(y*v*.22,-.3)
def st(y,pan=0): 
    if y.ndim==2: return y
    a=(pan+1)*np.pi/4; return np.stack([y*np.cos(a),y*np.sin(a)])*1.2
_ir={}
def reverb(x,wet=.35,L=2.8,dark=3200,pre=.02):
    k=(L,dark)
    if k not in _ir:
        n=int(L*SR); t=np.arange(n)/SR; r=np.random.default_rng(3); ir=np.stack([lp(r.standard_normal(n),dark) for _ in range(2)])*np.exp(-t*6.2/L)*np.minimum(1,t/.012); 
        for d,g in ((.013,.8),(.029,.6),(.041,.5),(.067,.4)): ir[:,int(d*SR)]+=g*6
        _ir[k]=ir/np.sqrt((ir**2).sum())
    ir=_ir[k]; w=np.stack([fftconvolve(x[i],ir[i]) for i in range(2)]); p=int(pre*SR); y=np.zeros((2,w.shape[1]+p)); y[:,:x.shape[1]]+=x*(1-wet*.4); y[:,p:]+=w*wet*1.5; return y
class Mix:
    def __init__(s,dur): s.dur=dur; s.n=int((dur+9)*SR); s.b={}
    def add(s,bus,y,t,g=1,pan=0): 
        b=s.b.setdefault(bus,np.zeros((2,s.n))); i=int(t*SR); 
        if i<0 or i>=s.n: return
        y=y if y.ndim==2 else st(y); 
        if pan: y=y*np.array([[1-max(0,pan)],[1+min(0,pan)]])
        m=min(y.shape[1],s.n-i); b[:,i:i+m]+=y[:,:m]*g
    def out(s,wets,name,loop=True,grit=True,gain=.9,kb=88):
        L=int(s.dur*SR); y=np.zeros((2,s.n+int(3.2*SR)))
        for k,b in s.b.items(): r=reverb(b,*wets.get(k,(.3,))); y[:,:r.shape[1]]+=r[:,:y.shape[1]]
        if loop: tail=y[:,L:]; y=y[:,:L].copy(); m=min(tail.shape[1],L); y[:,:m]+=tail[:,:m]
        y=y-.45*np.stack([lp(c,150) for c in y])+.5*np.stack([hp(c,1500) for c in y])
        if grit:
            t=np.arange(y.shape[1])/SR; w=(np.sin(2*np.pi*.55*t)*.0009+np.sin(2*np.pi*6.1*t)*.00009)*SR*.35 if not loop else 0
            y=np.round(y/np.abs(y).max()*1900)/1900 if True else y; y=np.stack([lp(c,11500) for c in y])
        save(name,y,gain,kb)
def save(name,y,gain=.9,kb=88,mono=False):
    y=y if y.ndim==2 else np.stack([y,y]); y=y-y.mean(1,keepdims=True); pk=np.abs(y).max()+1e-9; y=np.tanh(y/pk*1.35)/np.tanh(1.35)*gain; 
    if mono: y=y.mean(0,keepdims=True)
    raw=(np.clip(y.T,-1,1)*32767).astype('<i2').tobytes(); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1' if mono else '2','-i','-','-c:a','libmp3lame','-b:a',f'{kb}k',f'{OUT}/{name}.mp3'],input=raw,check=True)
