import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from synth import *
F={}
def fx(f): F[f.__name__.rstrip('_')]=f; return f
def nz(n): return rg.standard_normal(n)
def E(t,a,d): return np.minimum(1,t/a)*np.exp(-t/d)
def sweep(t,f0,f1,k=None): f=f1+(f0-f1)*np.exp(-t*(k or 3/t[-1])); return np.sin(2*np.pi*np.cumsum(f)/SR)
def vbp(x,fc,q=.35): # time-varying bandpass by crossfading blocks
    n=len(x); B=512; y=np.zeros(n+B*2); w=np.hanning(B*2)
    for i in range(0,n,B): c=x[i:i+2*B]; c=np.pad(c,(0,2*B-len(c))); f=fc[min(i,n-1)]; y[i:i+2*B]+=bp(c*1.0,f*(1-q),f*(1+q))*w
    return y[:n]
def whoosh(d,f0,f1,f2,peak=.4,q=.4): t=T(d); fc=np.interp(t,[0,d*peak,d],[f0,f1,f2]); e=np.interp(t,[0,d*peak,d],[0,1,0])**1.6; return vbp(nz(len(t)),fc,q)*e*3
def modal(d,ms,noise=0,nf=3000): t=T(d); y=sum(a*np.sin(2*np.pi*f*t+rg.uniform(0,6))*np.exp(-t*k) for f,a,k in ms); return y+noise*lp(nz(len(t)),nf)*np.exp(-t*70)
def mix(*L):
    n=max(int(o*SR)+len(y) for y,o,g in L); z=np.zeros(n)
    for y,o,g in L: i=int(o*SR); z[i:i+len(y)]+=y*g
    return z
def rv(y,w=.3,L=1.4,d=3500): return reverb(st(y),w,L,d).mean(0)
def thud(f=70,d=.35,n=1): t=T(d); return sweep(t,f*2.2,f,30)*np.exp(-t*11)+n*lp(nz(len(t)),700)*np.exp(-t*28)
@fx
def swing1(): return whoosh(.24,500,1900,700)
@fx
def swing2(): return mix((whoosh(.34,260,1400,350),0,1),(thud(60,.2,.4),.13,.4))
@fx
def swing_big(): return mix((whoosh(.5,160,900,200,.5),0,1.2),(whoosh(.42,400,1600,500,.5),.02,.4))
@fx
def roll(): return mix((whoosh(.4,200,600,220,.3),0,.9),(lp(nz(int(.3*SR)),900)*E(T(.3),.02,.09),.12,.6))
@fx
def ward_on(): t=T(1.0); return rv(mix((sum(np.sin(2*np.pi*f*t*(1+.02*np.exp(-t*8))+i)*E(t,.09,.4)*a for i,(f,a) in enumerate(((294,.6),(440,.5),(587,.5),(880,.3),(1174,.16)))),0,.7),(whoosh(.5,300,2400,1200,.6),0,.4)),.35,1.6)
@fx
def ward_off(): t=T(.5); return rv(sweep(t,440,150,7)*E(t,.01,.16)+.3*lp(nz(len(t)),1200)*E(t,.01,.1),.25,1)
@fx
def cycle(): return rv(mix((modal(.4,((1760,1,14),(2637,.5,18))),0,.6),(modal(.4,((2349,1,14),(3520,.4,18))),.06,.5)),.25,.9)
@fx
def dry_(): return mix((modal(.16,((420,1,40),(980,.5,50)),.8),0,.7),(modal(.16,((380,1,40),(900,.5,50)),.8),.09,.5))
F['dry']=F.pop('dry') if 'dry' in F else dry_
@fx
def hurt(): t=T(.42); g=vbp(np.sign(np.sin(2*np.pi*np.cumsum(150*np.exp(-t*1.3)+20*np.sin(t*60))/SR))*.6+nz(len(t))*.2,np.interp(t,[0,.1,.42],[520,760,380]),.5)*E(t,.012,.14); return mix((g,0,1.4),(thud(80,.3,1),0,.9))
def step(lo,hi,d,g=1,tn=0): t=T(d); return (bp(nz(len(t)),lo,hi)*E(t,.003,d*.22)+.5*bp(nz(len(t)),lo*.6,hi*.6)*np.where(t>.05,E(np.maximum(t-.05,0),.004,d*.16),0)+tn*thud(90,d,.3)[:len(t)])*g
@fx
def step_stone(): return step(700,3600,.16,1,.5)
@fx
def step_wood(): return mix((modal(.18,((210,1,34),(390,.5,44),(640,.25,60)),.5,1800),0,1),(step(300,1500,.12),0,.3))
@fx
def step_mud(): return mix((step(180,900,.22,1,.5),0,1),(whoosh(.14,900,400,250,.2),.05,.4))
@fx
def step_water(): t=T(.4); return mix((bp(nz(len(t)),500,4200)*E(t,.012,.08),0,.7),*[(modal(.12,((rg.uniform(500,1500),1,34),)),rg.uniform(.03,.22),.35) for _ in range(5)])
@fx
def step_cloth(): return step(200,1100,.15,.8,.5)
@fx
def step_ice(): return mix((step(1800,7000,.13),0,.7),(modal(.2,((2100,.6,30),(3300,.4,40))),0,.4))
@fx
def light(): t=T(1.3); w=lp(nz(len(t)),1100)*np.interp(t,[0,.05,.25,1.3],[0,1,.5,0])*(1+.4*np.sin(t*70)); return rv(mix((w,0,1.6),(modal(1.2,((880,.4,3),(1318,.3,4),(1760,.2,5))),.05,.5),(modal(.05,((2600,1,90),),1,6000),0,.6)),.3,1.4)
@fx
def knock(): k=modal(.3,((165,1,22),(310,.6,30),(520,.3,42)),.9,1500); return mix((k,0,1),(k,.17,.8),(k,.33,1))
@fx
def lid(): return mix((whoosh(.3,300,700,300),0,.5),(modal(.5,((130,1,14),(260,.6,18),(470,.4,26)),1,1400),.26,1.1))
@fx
def bell(): t=T(5); f=98; return rv(sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*k) for i,(r,a,k) in enumerate(((.5,.8,.5),(1,1,.55),(1.19,.7,.8),(1.5,.5,.9),(2,.8,1.1),(2.51,.4,1.8),(3.01,.4,2.2),(4.1,.35,3),(5.43,.25,4.5),(6.8,.2,6))))*np.minimum(1,t/.002)+hp(nz(len(t)),1500)*np.exp(-t*60)*.6,.4,2.6,3600)
@fx
def bell_far(): return lp(F['bell'](),900)
@fx
def bell_wind(): t=T(1.1); return mix((whoosh(1.1,80,320,500,.9),0,1.1),(sweep(t,50,95,-0+2)*np.interp(t,[0,.9,1.1],[0,1,0]),0,.5))
@fx
def door(): t=T(1.3); cr=sum(np.sin(2*np.pi*np.cumsum(f*(1+.18*np.sin(t*7+i)+.05*lp(nz(len(t)),30)*8))/SR)*a for i,(f,a) in enumerate(((210,.6),(423,.5),(640,.35),(1290,.15)))); gate=(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.5,1.3],[22,38,14]))/SR)>.1); return rv(mix((lp(cr*gate*np.interp(t,[0,.1,.9,1.3],[0,.6,.5,0]),2600),0,.7),(thud(70,.5,1),1.0,1.1)),.35,1.8)
@fx
def port(): L=[(modal(.2,((420,1,26),(910,.7,34),(1650,.4,44)),.7,4000),i*.13+rg.uniform(0,.02),rg.uniform(.4,.7)) for i in range(15)]; t=T(2.1); return rv(mix(*L,(lp(nz(len(t)),300)*np.interp(t,[0,.2,1.8,2.1],[0,1,1,0]),0,1.4),(thud(55,.6,1),1.95,1.3)),.35,1.8)
@fx
def melt(): t=T(1.8); return mix((vbp(nz(len(t)),np.interp(t,[0,1.8],[2400,420]),.5)*np.interp(t,[0,.06,1.8],[0,1,0]),0,2),*[(modal(.12,((rg.uniform(160,480),1,30),)),rg.uniform(.2,1.5),.5) for _ in range(16)])
@fx
def hit1(): return mix((thud(120,.16,1.3),0,1),(modal(.14,((340,.8,40),(760,.5,55)),1.2,3800),0,.8),(bp(nz(int(.09*SR)),1200,5200)*E(T(.09),.001,.018),0,.7))
@fx
def hit2(): return mix((thud(72,.34,1.6),0,1.5),(modal(.24,((220,1,24),(510,.6,34),(1130,.4,50)),1.6,4200),0,.9),(bp(nz(int(.16*SR)),900,5600)*E(T(.16),.001,.035),0,.8))
@fx
def block(): return rv(mix((modal(.6,((523,.7,9),(784,.6,10),(1046,.5,12),(1568,.3,16)),.6),0,.8),(thud(95,.2,.8),0,.9)),.3,1.2)
@fx
def perfect(): return rv(mix((modal(1.6,((784,.8,3),(1174,.7,3.5),(1568,.6,4),(2349,.4,5),(3136,.25,7)),.8),0,.9),(modal(1.4,((1174,.6,3),(1760,.5,4))),.09,.6),(thud(60,.4,1),0,1)),.4,2)
@fx
def flare(): t=T(.9); return mix((vbp(nz(len(t)),np.interp(t,[0,.07,.9],[400,1500,240]),.6)*np.interp(t,[0,.04,.9],[0,1,0])**1.4,0,2.4),(thud(62,.4,1),0,1.1))
@fx
def rime(): t=T(1.3); return rv(mix((vbp(nz(len(t)),np.interp(t,[0,.1,1.3],[1500,5200,2600]),.4)*np.interp(t,[0,.04,1.3],[0,1,0])**1.6,0,1.1),*[(modal(.6,((rg.uniform(1800,5200),1,rg.uniform(6,14)),)),rg.uniform(0,.45),.2) for _ in range(22)]),.35,1.6,6000)
@fx
def vesper(): t=T(2.2); return rv(sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*(f*1.41)*t)*np.exp(-t*2.2))*E(t,.14,.75)*a for f,a in ((220,.6),(277,.5),(330,.45),(415,.4),(554,.3))),.5,2.6,3800)
@fx
def morning(): t=T(2.6); return rv(mix((lp(nz(len(t)),700)*np.interp(t,[0,.04,.5,2.6],[0,1,.35,0]),0,2.4),(thud(42,.9,1),0,1.6),(sum(np.sin(2*np.pi*f*t)*E(t,.05,.9)*a for f,a in ((294,.5),(370,.4),(440,.45),(587,.4),(740,.25),(880,.25))),.03,.8)),.45,2.6,4500)
F['morning_sfx']=F.pop('morning')
def vox(d,f0s,fm,q=.3,br=.15): t=T(d); f=np.interp(t,np.linspace(0,d,len(f0s)),f0s); ph=2*np.pi*np.cumsum(f)/SR; src=sum(np.sin(k*ph)/k**.7 for k in range(1,18))+nz(len(t))*br; c1=np.interp(t,np.linspace(0,d,len(fm)),[a for a,_ in fm]); c2=np.interp(t,np.linspace(0,d,len(fm)),[b for _,b in fm]); return (vbp(src,c1,q)+.55*vbp(src,c2,q*.7))*np.interp(t,[0,d*.12,d*.75,d],[0,1,.8,0])
@fx
def eek(): return vox(.28,[620,980,860],[(700,2300),(500,2600)])
@fx
def scream(): return rv(vox(.85,[560,1050,1120,820],[(900,2100),(980,2200),(800,1900)],.35,.3),.3,1.4)
@fx
def rescue(): return rv(mix(*[(modal(.9,((f,1,4),(f*2,.4,7))),i*.08,.55) for i,f in enumerate((587,740,880,1174))]),.35,1.6)
@fx
def voice(): return vox(.075,[205,180],[(560,1500),(480,1300)],.4,.1)
@fx
def voice_tup(): return mix((vox(.11,[430,520],[(600,2200),(450,2500)]),0,1),(vox(.13,[510,400],[(800,1700),(560,2100)]),.12,.9))
@fx
def voice_latch(): return mix((vox(.15,[118,104],[(520,1100),(420,950)]),0,1),(vox(.17,[108,88],[(600,1000),(380,900)]),.17,.9))
@fx
def whistle(): t=T(.55); f=np.interp(t,[0,.12,.2,.34,.55],[1100,1750,1500,2300,2250]); return rv((np.sin(2*np.pi*np.cumsum(f)/SR)+.05*nz(len(t)))*np.interp(t,[0,.03,.16,.2,.24,.5,.55],[0,1,.8,.2,1,.7,0]),.25,1)
@fx
def whistle2(): t=T(.32); f=np.interp(t,[0,.32],[1900,1250]); return rv((np.sin(2*np.pi*np.cumsum(f)/SR)+.05*nz(len(t)))*np.interp(t,[0,.03,.28,.32],[0,1,.7,0]),.25,1)
@fx
def snuff(): t=T(.7); return mix((modal(.6,((640,.6,9),(1010,.4,12),(1730,.25,16)),.4),0,.5),(hp(nz(len(t)),1500)*np.interp(t,[0,.03,.7],[0,1,0])**2,.04,1.1))
@fx
def snuff_in(): t=T(1.2); return rv(mix((modal(1.2,((310,.8,3),(497,.6,4),(845,.4,5),(1270,.25,8)),.4),0,.7),(vbp(nz(len(t)),np.interp(t,[0,1.2],[260,900]),.4)*np.interp(t,[0,.8,1.2],[0,1,0]),0,1.1)),.45,2)
@fx
def clank(): return rv(mix(*[(modal(.35,((rg.uniform(380,560),1,16),(rg.uniform(900,1300),.7,20),(rg.uniform(2000,3000),.4,28)),.8,5000),o,g) for o,g in ((0,1),(.09,.6),(.21,.8),(.27,.4))]),.25,1.1)
@fx
def clang(): return rv(modal(.9,((610,1,6),(1370,.8,8),(2290,.6,10),(3650,.4,14)),1.2,6000),.3,1.2)
@fx
def bones(): return mix(*[(modal(.1,((rg.uniform(700,1700),1,50),(rg.uniform(2000,3200),.5,70)),.6,5000),o,rg.uniform(.4,1)) for o in np.sort(rg.uniform(0,.42,11))])
@fx
def drip(): t=T(.22); return mix((sweep(t,300,900,-0+9)*E(t,.004,.05),0,.9),(whoosh(.2,200,700,300),0,.35),(modal(.12,((180,1,26),)),.04,.6))
@fx
def ice(): return rv(mix(*[(modal(.35,((rg.uniform(1400,4200),1,rg.uniform(10,24)),)),o,rg.uniform(.25,.7)) for o in np.sort(rg.uniform(0,.6,22))],(bp(nz(int(.7*SR)),2500,8000)*np.interp(T(.7),[0,.1,.7],[0,1,0]),0,.4)),.3,1.4,6500)
@fx
def ice_break(): return mix((bp(nz(int(.25*SR)),1800,8500)*E(T(.25),.001,.05),0,1),*[(modal(.3,((rg.uniform(1800,5200),1,rg.uniform(14,30)),)),rg.uniform(0,.22),.4) for _ in range(18)])
@fx
def wind_heavy(): t=T(.9); return mix((whoosh(.9,90,260,420,.85),0,1.4),(sweep(t,60,120,1.5)*np.interp(t,[0,.8,.9],[0,.6,0]),0,.5))
@fx
def wind_light(): return whoosh(.5,300,900,1300,.8)*.8
@fx
def throw(): return mix((whoosh(.36,500,1500,800,.3),0,1),(modal(.2,((520,.6,24),(880,.4,30))),0,.4))
@fx
def slam(): return rv(mix((thud(46,.8,1.8),0,2),(lp(nz(int(.7*SR)),1600)*E(T(.7),.002,.12),0,1.2),*[(modal(.1,((rg.uniform(300,1200),1,44),),.6),rg.uniform(.05,.5),.25) for _ in range(10)]),.35,1.6,2600)
@fx
def flap(): return mix(*[(whoosh(.07,250,700,300),i*.06,.8) for i in range(4)])
@fx
def bird_wind(): return rv(mix((vox(.5,[240,210,260],[(500,1200),(640,1500)],.35,.5),0,.8),(whoosh(.8,120,360,600,.9),.05,.9)),.35,1.6)
@fx
def bird_cry(): t=T(1.7); return rv(mix((vox(1.5,[520,930,760,880,420],[(900,2300),(1300,2800),(1000,2400),(700,1900)],.4,.9),0,1),(vox(1.5,[262,470,384,444,212],[(700,1700),(900,2100),(600,1500)],.4,.9),.01,.8),(bp(nz(len(t)),1400,4200)*np.interp(t,[0,.2,1.7],[0,1,0]),0,.35)),.5,2.6)
@fx
def gust(): t=T(1.4); return vbp(nz(len(t)),np.interp(t,[0,.25,1.4],[160,620,170]),.6)*np.interp(t,[0,.2,1.4],[0,1,0])*3
@fx
def ram(): return rv(vox(.9,[82,74,96,70],[(320,800),(460,1000),(300,700)],.5,.7),.4,2)
@fx
def vanish(): t=T(1.3); return rv(vbp(nz(len(t)),np.interp(t,[0,1.3],[2600,140]),.45)*np.interp(t,[0,.1,1.3],[0,1,0])*1.5+sweep(t,700,60,3)*E(t,.02,.4)*.4,.5,2.4)
@fx
def reveal(): t=T(1.1); return rv(mix((vbp(nz(len(t)),np.interp(t,[0,.6,1.1],[260,2600,2000]),.4)*np.interp(t,[0,.55,1.1],[0,1,0]),0,1),*[(modal(1,((f,1,4),)),.3+i*.06,.3) for i,f in enumerate((554,740,1108,1480))]),.45,2)
@fx
def grasp(): return mix((thud(58,.4,1.4),0,1.2),(whoosh(.35,150,500,200,.2),0,.9),(vox(.4,[70,58],[(260,700),(200,560)],.5,.8),.02,.7))
@fx
def cloak(): return mix((whoosh(.8,140,620,200,.4,.55),0,1.5),(whoosh(.5,300,1100,400,.3),.1,.5))
def note(f): return rv(modal(1.8,((f,1,2.2),(f*2,.4,3.4),(f*3.98,.2,6))),.5,2.2)
F['note1']=lambda:note(587); F['note2']=lambda:note(698); F['note3']=lambda:note(880)
@fx
def page(): t=T(.16); return bp(nz(len(t)),1800,6500)*np.interp(t,[0,.05,.16],[0,1,0])*.7
@fx
def use(): return mix((modal(.12,((560,1,40),(1120,.4,55)),.6,3000),0,.9),(modal(.12,((840,1,40),)),.045,.5))
@fx
def goal(): return rv(mix((modal(1.1,((440,1,4),(880,.3,6))),0,.6),(modal(1.1,((659,1,4),(1318,.3,6))),.11,.55)),.4,1.6)
@fx
def tallow(): return mix((modal(.14,((880,1,30),(1760,.3,44))),0,.8),(thud(200,.06,.5),0,.3))
@fx
def oil(): return mix(*[(modal(.16,((f,1,24),)),i*.07,.7) for i,f in enumerate((330,392,494,587))])
@fx
def keep(): return rv(mix(*[(modal(1.4,((f,1,3),(f*2,.3,5),(f*3.98,.15,9))),i*.13,.5) for i,f in enumerate((587,698,880,1174))]),.45,2)
@fx
def fail(): return rv(mix(*[(modal(2.4,((f,1,1.4),(f*1.19,.5,2),(f*2,.4,2.4))),i*.32,.6) for i,f in enumerate((294,233,196,147))]),.5,2.8,2400)
@fx
def upgrade(): return rv(mix((clang_(),0,.35),*[(modal(1.2,((f,1,3.4),(f*2,.3,6))),.1+i*.09,.45) for i,f in enumerate((440,587,740,880))]),.4,1.7)
def clang_(): return modal(.6,((820,1,8),(1510,.7,10),(2630,.5,14)),.6)
@fx
def rest(): return rv(mix(*[(modal(2,((f,1,1.8),(f*2,.25,3))),i*.2,.45) for i,f in enumerate((294,440,587,740,880))],(lp(nz(int(1.6*SR)),800)*np.interp(T(1.6),[0,.2,1.6],[0,1,0]),0,.4)),.5,2.4)
@fx
def latch(): return mix((modal(.14,((900,1,40),(2100,.6,55)),1,5000),0,.9),(modal(.2,((340,1,28),(720,.6,36)),1,2600),.13,1))
@fx
def flame_get(): t=T(3); return rv(mix((lp(nz(len(t)),1300)*np.interp(t,[0,.5,3],[0,1,0]),0,.8),*[(modal(2.6,((f,1,1.2),(f*2,.35,2),(f*3,.15,3))),.1+i*.16,.42) for i,f in enumerate((294,440,587,698,880,1174))]),.55,2.8,4500)
@fx
def goblin(): return rv(mix((vox(.35,[330,480,400],[(700,1900),(520,2200)],.35,.4),0,1),(vox(.45,[460,390,560],[(800,1700),(600,2100)],.35,.4),.4,1)),.3,1.4)
@fx
def snore(): return vox(1.3,[62,70,58],[(240,620),(330,800),(220,560)],.5,1.2)
@fx
def stab(): return mix((bp(nz(int(.12*SR)),2400,8800)*E(T(.12),.001,.02),0,1.2),(thud(64,.5,2),.02,1.8),(modal(.7,((1900,.5,7),(3100,.35,9))),0,.5))
@fx
def fall(): return mix((thud(70,.4,1.6),0,1.2),(thud(55,.5,1.4),.22,1.3),(clang_(),.3,.4))
@fx
def kids(): return rv(mix(*[(vox(rg.uniform(.16,.34),[rg.uniform(420,640),rg.uniform(480,820),rg.uniform(400,600)],[(rg.uniform(500,900),rg.uniform(1700,2600)),(rg.uniform(500,900),rg.uniform(1700,2600))],.35,.25),rg.uniform(0,1.6),rg.uniform(.3,.8)) for _ in range(14)]),.4,1.6)
@fx
def winch(): t=T(6); return rv(mix(*[(modal(.2,((300,1,26),(710,.6,34),(1500,.4,44)),.8,3400),i*.33+.02*rg.uniform(),.8) for i in range(18)],(lp(nz(len(t)),220)*np.interp(t,[0,1,5,6],[0,1,1,0]),0,2.2)),.35,2)
@fx
def dawn(): t=T(5); return rv(mix(*[(partials(f,t,[(1,1),(2,.4),(3,.2)],.004)*np.interp(t,[0,1.6+i*.2,5],[0,1,0]),i*.1,.3) for i,f in enumerate((147,220,294,370,440,587,740))],*[(modal(2,((f,1,2),(f*2,.3,3))),1+i*.17,.3) for i,f in enumerate((587,740,880,1174,1480))]),.55,3,5200)
@fx
def boss_down(): return rv(mix((thud(38,1.4,2),0,2.2),(F['bell'](),.05,.35),(lp(nz(int(2*SR)),900)*np.interp(T(2),[0,.05,2],[0,1,0])**1.5,0,1.2)),.5,3,2600)
@fx
def die_drip(): t=T(.5); return mix((sweep(t,700,90,9)*E(t,.005,.14),0,.8),(vbp(nz(len(t)),np.interp(t,[0,.5],[900,240]),.5)*E(t,.01,.16),0,1))
@fx
def die_moth(): return mix((whoosh(.3,900,1700,500,.2),0,.7),(hp(nz(int(.25*SR)),2500)*E(T(.25),.002,.05),0,.6))
@fx
def die_snuffer(): return rv(mix((modal(1.2,((262,1,3),(420,.7,4),(715,.5,6)),.8),0,.9),(vanish_(),.1,.7)),.4,1.8)
def vanish_(): t=T(.8); return vbp(nz(len(t)),np.interp(t,[0,.8],[1500,160]),.45)*np.interp(t,[0,.05,.8],[0,1,0])*1.4
F['die_bones']=lambda:mix((F['bones'](),0,1),(F['bones'](),.16,.8),(thud(80,.3,1),.05,.8))
F['die_armor']=lambda:rv(mix((F['clank'](),0,1),(F['clank'](),.24,.9),(thud(60,.5,1.4),.12,1.2)),.25,1.2)
# ---- ambience loops
def loopify(y,x=1.5): n=int(x*SR); a=y[:n]*np.linspace(0,1,n)**.5+y[-n:]*np.linspace(1,0,n)**.5; return np.concatenate([a,y[n:-n]])
def windy(d,lo,hi,sp=.12): t=T(d); m=lp(nz(len(t)),sp*2,1); m=(m-m.min())/(np.ptp(m)+1e-9); return vbp(nz(len(t)),lo+(hi-lo)*m,.55)*(.35+.65*m)*2
def scatter(d,fn,n): return mix(*[(fn(),rg.uniform(.2,d-2.5),rg.uniform(.2,1)) for _ in range(n)],(np.zeros(int(d*SR)),0,0))[:int(d*SR)]
A={}
A['forest']=lambda:windy(24,160,420)*.7+.10*scatter(24,lambda:modal(.05,((rg.uniform(3600,4400),1,60),)),160)+.16*rv(scatter(24,lambda:vox(.7,[330,390,330],[(400,900),(420,950)],.3,.2),4),.7,3)[:24*SR]
A['marsh']=lambda:windy(24,120,300)*.5+.22*scatter(24,lambda:vox(.16,[150,190],[(480,1300),(620,1500)],.4,.3),36)+.12*scatter(24,lambda:modal(.05,((rg.uniform(2900,3500),1,50),)),240)+.2*scatter(24,lambda:modal(.14,((rg.uniform(500,1200),1,30),)),26)
A['nave']=lambda:windy(24,70,190)*.8+.16*rv(scatter(24,lambda:modal(.5,((rg.uniform(900,2100),1,8),)),9),.8,3.2)[:24*SR]
A['sea']=lambda:(lambda t:lp(nz(len(t)),1700)*(.25+.75*np.maximum(0,np.sin(2*np.pi*t/6))**2)+.6*lp(nz(len(t)),500)*(.4+.6*np.maximum(0,np.sin(2*np.pi*t/8+1))**2))(T(24))+windy(24,150,380)*.3
A['cave']=lambda:lp(nz(24*SR),90)*3+.24*rv(scatter(24,lambda:modal(.3,((rg.uniform(700,1700),1,12),)),16),.8,3.2)[:24*SR]
A['storm']=lambda:windy(24,120,520,.2)*1.1+.5*rv(scatter(24,lambda:lp(nz(int(2*SR)),160)*np.interp(T(2),[0,.1,2],[0,1,0]),3),.5,3)[:24*SR]
A['hearth']=lambda:lp(nz(24*SR),260)*.7+.5*scatter(24,lambda:bp(nz(int(.03*SR)),1200,6000)*E(T(.03),.001,.006),170)+.18*scatter(24,lambda:lp(nz(int(.2*SR)),900)*E(T(.2),.01,.05),30)
A['birds']=lambda:windy(24,200,500)*.25+.3*rv(scatter(24,lambda:(lambda t:np.sin(2*np.pi*np.cumsum(rg.uniform(2400,3800)*(1+.18*np.sin(2*np.pi*rg.uniform(8,22)*t)))/SR)*np.interp(t,[0,.03,t[-1]*.8,t[-1]],[0,1,.6,0]))(T(rg.uniform(.12,.4))),60),.35,1.6)[:24*SR]
if __name__=='__main__':
    want=sys.argv[1:]
    for n,f in F.items():
        n2='morning_f' if n=='morning_sfx' else n
        if want and n2 not in want: continue
        y=f(); y=y*np.concatenate([np.ones(max(0,len(y)-int(.03*SR))),np.linspace(1,0,min(len(y),int(.03*SR)))]); save(n2,y,.85,56,True)
    for n,f in A.items():
        if want and n not in want: continue
        save(n,loopify(f()),.6,56,True)
    print(len(F),len(A))
