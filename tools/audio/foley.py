"""Recorded sound effects. Layers CC0 recordings (rubberduck, artisticdude, Kenney, StarNinjas, kdd and others on OpenGameArt) into the game's effects.
usage: foley.py <folder with the unpacked packs>"""
import subprocess,sys,os,numpy as np
from scipy import signal
SRC=sys.argv[1]; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/audio'); SR=44100; rg=np.random.default_rng(5); C={}
def ld(p,ch=1):
    k=(p,ch)
    if k in C: return C[k].copy()
    d,n=p.split('/',1); D=os.path.join(SRC,d,'x'); f=next((os.path.join(D,x) for x in sorted(os.listdir(D)) if os.path.splitext(x)[0]==n or os.path.splitext(x)[0].endswith('__'+n)),None)
    if not f: raise SystemExit('missing '+p)
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32).astype(np.float64).reshape(-1,ch); m=np.abs(x).max(1); i=np.argmax(m>.02*m.max()+1e-6); x=x[max(0,i-60):]; x=x/(np.abs(x).max()+1e-9)
    C[k]=x; return x.copy()
def lp(x,f): return signal.sosfilt(signal.butter(3,min(f,SR*.45),'low',fs=SR,output='sos'),x,axis=0)
def hp(x,f): return signal.sosfilt(signal.butter(2,f,'high',fs=SR,output='sos'),x,axis=0)
def L(p,g=1.,rate=1.,at=0.,lo=0,hi=0,d=0,fade=.06,rev=False,ch=1,start=0):
    x=ld(p,ch); x=x[int(start*SR):]
    if rate!=1: n=int(len(x)/rate); x=np.stack([np.interp(np.arange(n)*rate,np.arange(len(x)),x[:,c]) for c in range(ch)],1)
    if d: x=x[:int(d*SR)]
    if rev: x=x[::-1].copy()
    if lo: x=lp(x,lo)
    if hi: x=hp(x,hi)
    k=min(len(x),int(fade*SR)); x[-k:]*=np.linspace(1,0,k)[:,None]; return np.concatenate([np.zeros((int(at*SR),ch)),x*g])
def mix(*a): n=max(len(x) for x in a); y=np.zeros((n,a[0].shape[1])); [y.__setitem__(slice(0,len(x)),y[:len(x)]+x) for x in a]; return y
IR={}
def room(y,w=.25,T=1.2,dark=4200):
    k=(T,dark,y.shape[1])
    if k not in IR: n=int(T*SR); t=np.arange(n)/SR; ir=rg.standard_normal((n,y.shape[1]))*np.exp(-t*6.2/T)[:,None]; ir=lp(ir,dark); ir[:int(.008*SR)]=0; IR[k]=ir/np.sqrt((ir**2).sum(0))
    ir=IR[k]; W=np.stack([signal.fftconvolve(y[:,c],ir[:,c]) for c in range(y.shape[1])],1); W*=np.abs(y).max()/(np.abs(W).max()+1e-9); W[:len(y)]=W[:len(y)]*w+y; W[len(y):]*=w; return W
def loud(x): m=x.mean(1) if x.ndim>1 else x; n=int(.05*SR); e=signal.sosfilt(signal.butter(1,[300,6000],'band',fs=SR,output='sos'),m)**2; c=np.convolve(e,np.ones(n)/n,'same'); return np.sqrt(c.max())
REF={}
def ref(n):
    f=os.path.join(OUT,n+'.mp3'); r=subprocess.run(['git','show','2e5e154:assets/audio/'+n+'.mp3'],capture_output=True,cwd=os.path.join(OUT,'../..')).stdout
    if not r: return .16
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-ac','1','-ar',str(SR),'-f','f32le','-'],input=r,capture_output=True).stdout,np.float32); return loud(x)
def save(n,y,q='5',level=None):
    y=y*(level or ref(n.split('~')[0]))/(loud(y)+1e-9); pk=np.abs(y).max(); y=np.tanh(y/.9)*.9 if pk>.9 else y; f=os.path.join(OUT,n.replace('~','_')+'.mp3'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(y.shape[1]),'-i','pipe:0','-c:a','libmp3lame','-q:a',q,f],input=y.astype(np.float32).tobytes(),check=True)
FX={}
def V(n,*vs,level=None): FX[n]=(vs,level)
k='kenney/'; r='rpg80/'; a='rpgpack/'; s='sfx100/'; s2='sfx2/sfx100v2_'; m='metalwood/'; w='water/'
# ---- feet
V('step_stone',*[lambda i=i:mix(L(f'{k}footstep0{i}',1,.92),L(f'{r}stones_0{1+i%4}',.12,1.5,.01,d=.12)) for i in (0,1,2,3,4,5)])
V('step_wood',*[lambda i=i:mix(L(f'{s2}footstep_wood_0{i}',1,.9),L(f'{k}footstep0{i+4}',.3,.7,lo=900)) for i in (1,2,3,4)])
V('step_water',*[lambda i=i:mix(L(f'{s2}footstep_wet_0{i}',1),L(f'{w}splash_0{i+2}',.45,1.2,.01,d=.4)) for i in (1,2,3)])
V('step_mud',lambda:L('steps/mud02',1,.95,d=.45),lambda:mix(L(f'{s2}footstep_wet_01',.8,.75,lo=2600),L(f'{k}footstep06',.5,.7,lo=1500)),lambda:mix(L(f'{s2}footstep_wet_02',.8,.7,lo=2400),L(f'{k}footstep07',.5,.7,lo=1500)))
V('step_leaf',lambda:L('steps/leaves01',1,d=.42),lambda:L('steps/leaves02',1,d=.42),lambda:L('steps/leaves01',1,1.12,d=.4),lambda:L('steps/gravel',1,1.05,d=.4),level=.07)
V('step_cloth',*[lambda i=i:mix(L(f'{k}footstep0{i}',1,.8,lo=1300),L(f'{k}cloth{1+i%4}',.25,1.3,d=.18)) for i in (2,5,8)])
V('step_ice',*[lambda i=i:mix(L(f'{k}footstep0{i}',1,1.15,hi=500),L(f'{s2}glass_0{i}',.22,1.7,.01,d=.2)) for i in (1,3,4)])
# ---- pole, bodies
V('swing1',lambda:L(a+'battle__swing',1,1.05),lambda:L(a+'battle__swing2',1,1.05),lambda:L(a+'battle__swing3',1,1.05))
V('swing2',lambda:mix(L(a+'battle__swing',1,.72),L(a+'inventory__cloth-heavy',.35)),lambda:mix(L(a+'battle__swing3',1,.7),L(a+'inventory__cloth',.35)))
V('swing_big',lambda:mix(L(a+'battle__swing',1,.45),L(s2+'air_01',.5,.8)),lambda:mix(L(a+'battle__swing2',1,.42),L(s2+'air_02',.5,.8)))
V('throw',lambda:mix(L(a+'battle__swing2',1,.85),L(k+'cloth2',.4)))
V('hit1',*[lambda i=i:mix(L(f'{s}hit_0{i}',1),L(f'{m}wood_hit_0{i}',.75,.9)) for i in (1,2,3,4)])
V('hit2',*[lambda i=i:mix(L(f'{s2}hit_0{i}',1,.8),L(f'{m}wood_slam_0{i}',.9,.9),L(f'{s}slam_0{i}',.5,.7,lo=700)) for i in (1,2,3)])
V('hurt',lambda:mix(L(s+'hit_02',1,.8),L(a+'inventory__cloth-heavy',.5),L(a+'ogre__ogre2',.3,1.25,.03,d=.4)),lambda:mix(L(s+'hit_03',1,.8),L(a+'inventory__cloth-heavy',.5),L(a+'ogre__ogre4',.3,1.25,.03,d=.4)))
V('stab',lambda:mix(L(k+'knifeSlice',1),L('sword1/sword.3' if False else m+'metal_hit_02',.4,1.2)),lambda:mix(L(k+'knifeSlice2',1),L(m+'metal_hit_03',.4,1.2)))
V('roll',lambda:mix(L(a+'inventory__cloth-heavy',1,.9),L(k+'footstep03',.5,.7,.16,lo=1600)),lambda:mix(L(k+'cloth3',1,.8),L(k+'footstep05',.5,.7,.18,lo=1600)))
V('cloak',lambda:mix(L(k+'cloth1',1,.7),L(k+'cloth4',.8,.8,.18)),lambda:mix(L(a+'inventory__cloth-heavy',1,.75),L(k+'cloth2',.7,.8,.2)))
V('flap',lambda:mix(*[L(f'{k}cloth{1+i}',.9-.15*i,1.5,.085*i,d=.12) for i in range(4)]))
V('fall',lambda:room(mix(L(s+'slam_03',1,.7),L(r+'stones_02',.6,.8,.1),L(a+'inventory__cloth-heavy',.5)),.2,.9))
# ---- lamp and ward
V('light',lambda:room(mix(L(r+'spell_fire_01',1),L(a+'inventory__metal-ringing',.14,1.1,.02)),.3,1.6),lambda:room(mix(L(r+'spell_fire_03',1),L(a+'inventory__metal-ringing',.14,1.25,.02)),.3,1.6))
V('flare',lambda:mix(L(r+'spell_fire_04',1,.85),L(s2+'air_01',.4,.7)),lambda:mix(L(r+'spell_fire_06',1,.85),L(s2+'air_02',.4,.7)))
V('morning_f',lambda:room(mix(L(s+'explosion',1,.7,lo=3000),L(r+'spell_fire_05',.9,.6),L(r+'spell_fire_02',.6,.5,.2)),.35,2.6))
V('rime',lambda:room(mix(L(s2+'air_03',1,1.1),L(s2+'glass_02',.35,1.3,.05),L(s2+'glass_05',.3,1.6,.18),L(r+'stones_03',.4,1.6,.08)),.35,1.8))
V('ice',lambda:room(mix(L(s+'glass_03',.8,.7),L(r+'stones_01',.8,1.4,.05),L(s2+'glass_04',.4,.8,.25),L(m+'wood_cracking_02',.6,1.3,.1)),.3,1.5),lambda:room(mix(L(s+'glass_05',.8,.7),L(r+'stones_04',.8,1.4,.05),L(m+'wood_cracking_03',.6,1.3,.1)),.3,1.5))
V('ice_break',lambda:mix(L(s2+'glass_01',1,.85),L(r+'stones_02',.7,1.3)),lambda:mix(L(s2+'glass_03',1,.85),L(r+'stones_03',.7,1.3)))
V('ward_on',lambda:room(mix(L(a+'battle__magic1',.8,.8),L(r+'spell_fire_01',.5,.7,rev=False),L(a+'inventory__metal-ringing',.3,.6)),.3,1.4))
V('ward_off',lambda:room(mix(L(r+'spell_fire_07',.7,.8),L(s2+'air_02',.6,.8)),.25,1))
V('block',*[lambda i=i:room(mix(L(f'sword2/sword_clash.{i}',.6,.62,lo=5200),L(a+'inventory__metal-ringing',.5,.8+.05*i),L(f'{s}hit_0{i}',.8,.7)),.25,1.1) for i in (1,2,3)])
V('perfect',lambda:room(mix(L('sword2/sword_clash.5',.7,.8),L(a+'inventory__metal-ringing',.9,1.35),L(r+'item_gem_02',.6,1,.03),L(s+'hit_04',.7,.6)),.4,2.2))
V('snuff',lambda:mix(L(s2+'air_03',1,1.3,d=.6),L(m+'metal_close_01',.4,1.1)))
V('snuff_in',lambda:room(mix(L(s2+'air_01',1,.7,rev=True),L(a+'inventory__metal-ringing',.3,.4)),.4,2.2))
V('dry',lambda:mix(L(k+'metalClick',1),L(k+'metalClick',.8,1.1,.1)))
V('cycle',lambda:mix(L(k+'metalLatch',1,1.25),L(a+'inventory__bottle',.35,1.3,.04)))
V('oil',lambda:mix(L(a+'inventory__bottle',1),L(a+'inventory__bubble2',.6,1,.08)),lambda:mix(L(a+'inventory__bottle',1,1.1),L(a+'inventory__bubble3',.6,1,.08)))
# ---- things
V('door',lambda:room(mix(L(k+'creak1',.9,.75),L(k+'doorOpen_1',1,.8,.02),L(k+'creak3',.5,.7,.6),L(s+'door_close_02',.8,.7,1.25)),.3,1.5),lambda:room(mix(L(k+'creak2',.9,.75),L(k+'doorOpen_2',1,.8,.02),L(m+'wood_squeak_01',.4,.7,.6),L(s+'door_close_03',.8,.7,1.25)),.3,1.5))
V('lid',lambda:mix(L(s+'wooded_box_open',1,.9),L(m+'wood_close_01',.8,.8,.28)))
V('latch',lambda:mix(L(k+'metalLatch',1,.9),L(m+'lock_open_01',.8,1,.14)))
V('knock',lambda:room(mix(*[L('metalwood/wood_hit_05',g,.9,t) for t,g in ((0,1),(.19,.8),(.4,1))]),.25,.9))
V('page',*[lambda i=i:L(f'{k}bookFlip{i}',1,1.05,d=.5) for i in (1,2,3)])
V('use',lambda:mix(L(k+'metalClick',.8,.9),L(k+'handleSmallLeather',.7)),lambda:mix(L(k+'metalClick',.8,1),L(k+'handleSmallLeather2',.7)))
V('tallow',*[lambda i=i:L(f'{r}item_stone_0{i}',1,1.5,d=.2) for i in (1,2,3,4)])
V('port',lambda:room(mix(L(r+'chain_01',1,.8),L(r+'chain_02',.9,.8,.5),L(r+'chain_03',.9,.75,1.1),L(m+'metal_slam_01',1,.7,1.8),L('loops/rolling',.5,.6,d=1.9)),.3,1.8))
V('winch',lambda:room(mix(*[L(f'{r}chain_0{1+i%3}',.8,.75+.03*(i%4),i*.48) for i in range(12)],*[L(f'{k}creak{1+i%3}',.35,.6,.3+i*1.3) for i in range(4)],L('loops/rolling',.45,.5,d=5.6)),.25,1.5))
V('clang',lambda:room(mix(L(m+'metal_hit_04',1,.8),L(m+'metal_sheet_02',.5,.8)),.35,1.6),lambda:room(mix(L(m+'metal_hit_05',1,.8),L(m+'metal_sheet_04',.5,.8)),.35,1.6))
V('clank',lambda:room(mix(L(a+'inventory__chainmail1',1,.85),L(m+'metal_hit_01',.5,.9,.05)),.2,1),lambda:room(mix(L(a+'inventory__chainmail2',1,.85),L(m+'metal_hit_03',.5,.9,.05)),.2,1))
V('slam',lambda:room(mix(L(s+'slam_01',1,.6),L(s+'explosion',.7,.8,lo=900),L(r+'stones_01',.7,.8,.04),L(r+'stones_04',.5,.7,.2)),.3,1.9),lambda:room(mix(L(s+'slam_05',1,.6),L(s+'explosion',.7,.75,lo=900),L(r+'stones_02',.7,.8,.04),L(r+'stones_03',.5,.7,.2)),.3,1.9))
V('melt',lambda:mix(L(w+'slime_03',1,.7),L(w+'slime_08',.8,.6,.35),L('loops/water_boiling',.5,1,d=1.7),L(r+'spell_fire_02',.4,.8)))
V('keep',lambda:room(mix(L(a+'inventory__beads',.8),L(r+'item_gem_01',.7,.9,.1),L(k+'bookPlace1',.4)),.4,2))
V('upgrade',lambda:room(mix(L(m+'hammer_02',.7),L(m+'hammer_02',.7,1.05,.24),L(r+'spell_fire_03',.8,.9,.42),L(a+'inventory__metal-ringing',.4,1,.42)),.35,1.6))
V('goal',lambda:room(mix(L(s+'bell_01',1,.8,lo=3500)),.35,1.8))
# ---- creatures
V('die_snuffer',*[lambda i=i:room(mix(L(f'{a}shade__shade{i}',1,.85),L(s2+'air_01',.6,.8),L(a+'inventory__cloth-heavy',.6,.7,.2),L(m+'metal_falling_01',.3,.8,.45)),.35,1.8) for i in (2,5,9)])
V('scream',*[lambda i=i:room(L(f'{a}shade__shade{i}',1,1.35),.3,1.3) for i in (1,4,11)])
V('snore',lambda:L(a+'ogre__ogre5',1,.7,lo=1500))
V('goblin',lambda:mix(L(a+'gutteral beast__mnstr3',1,1.5),L(r+'creature_misc_03',.4,1.2,.3)),lambda:mix(L(a+'gutteral beast__mnstr6',1,1.5),L(r+'creature_misc_05',.4,1.2,.3)))
V('die_drip',*[lambda i=i:mix(L(f'{w}slime_0{i}',1,.9),L(f'{a}slime__slime{i}',.6)) for i in (1,4,6)])
V('drip',*[lambda i=i:L(f'{w}slime_1{i}',1,1.15,d=.35) for i in (0,2,5)])
V('die_moth',lambda:mix(L(k+'cloth3',1,1.8),L(a+'beetle__bite-small2',.6,1.2)))
V('bones',lambda:mix(*[L(f'{r}wood_0{1+i}',.8,1.5,.07*i,d=.16) for i in range(5)]),lambda:mix(*[L(f'{r}wood_0{5-i}',.8,1.45,.08*i,d=.16) for i in range(5)]))
V('die_bones',lambda:room(mix(*[L(f'{r}wood_0{1+i%5}',.9,1.2+.08*(i%4),.09*i,d=.25) for i in range(8)],L(m+'wood_falling_02',.8,1.1,.1)),.2,.9))
V('die_armor',lambda:room(mix(L(m+'metal_falling_01',1,.85),L(a+'inventory__chainmail1',.7,.8,.1),L(m+'metal_falling_02',.8,.8,.35)),.3,1.6))
V('bird_cry',lambda:room(mix(L(r+'creature_roar_02',1,1.35),L(r+'creature_roar_01',.6,1.8,.1)),.4,2.4,5200),lambda:room(mix(L(r+'creature_roar_03',1,1.35),L(r+'creature_roar_02',.5,1.7,.15)),.4,2.4,5200))
V('bird_wind',lambda:room(mix(L(r+'creature_monster_02',1,1.2),L(s2+'air_02',.6,.6,.1)),.35,1.6))
V('ram',lambda:room(mix(L(a+'giant__giant2',1,.8),L(r+'creature_roar_01',.5,.7)),.4,2.2),lambda:room(mix(L(a+'giant__giant4',1,.8),L(r+'creature_roar_03',.5,.7)),.4,2.2))
V('grasp',lambda:mix(L(s+'slam_04',1,.7,lo=2200),L(r+'stones_03',.8),L(a+'gutteral beast__mnstr9',.4,.7)))
V('vanish',lambda:room(mix(L(a+'shade__shade13',.8,.7),L(s2+'air_03',1,.6)),.45,2.4))
V('reveal',lambda:room(mix(L(s2+'air_01',.9,.8,rev=True),L(r+'spell_01',.7,.9,.3)),.4,2.2))
V('gust',lambda:mix(L('wind1/w1',1,1.3,d=1.5,fade=.5,start=6),L(s2+'air_02',.8,.6)))
V('wind_heavy',lambda:L(s2+'air_01',1,.55)); V('wind_light',lambda:L(s2+'air_03',1,1.1,d=.5))
V('boss_down',lambda:room(mix(L(s+'explosion',1,.45),L(s+'gong_01',.9,.5,.1),L(s+'slam_06',.8,.5,.02),L(r+'stones_01',.6,.6,.5),L(r+'stones_04',.6,.55,1.1),L(s2+'thunder_01',.5,.7,.3)),.4,3.4))
# ---- played notes (recorded instruments, FluidR3)
def N(i,n,g=1.,at=0.,rate=1.,d=0,fade=.3): return L(f'inst/{i}__{n}',g,rate,at,d=d,fade=fade)
def arp(i,ns,dt,g=1.,at=0.,d=2.6): return mix(*[N(i,n,g*(.8+.2*(j%2)),at+j*dt,d=d,fade=.8) for j,n in enumerate(ns)])
hp_,mb,ce,tb,cho='orchestral_harp','music_box','celesta','tubular_bells','choir_aahs'
V('rest',lambda:room(mix(arp(hp_,['D3','A3','D4','F4','A4','D5'],.13),*[N(cho,n,.16,.2,d=2.6,fade=1.2) for n in ('D3','A3','F4')]),.4,2.4))
V('rescue',lambda:room(arp(hp_,['A4','D5','Gb5','A5'],.075,d=1.8),.35,1.6))
V('keep',lambda:room(mix(arp(mb,['D5','A5','F5','D6'],.17),L(k+'bookPlace1',.25)),.4,2.2))
V('fail',lambda:room(mix(arp(hp_,['D5','Bb4','G4','D4','D3'],.34,d=3),*[N(cho,n,.3,.2,d=2.8,fade=1.6) for n in ('D3','A3')]),.45,3))
V('flame_get',lambda:room(mix(L(r+'spell_fire_05',.5,.7),*[N(cho,n,.4,.1,d=2.9,fade=1.4) for n in ('D3','A3','D4','F4','A4')],arp(hp_,['D4','F4','A4','D5','F5','A5','D6'],.11,.8,.5)),.45,3))
V('dawn',lambda:room(mix(*[N(cho,n,.4,.0+.25*i,d=2.9,fade=1.6) for i,n in enumerate(('D3','A3','D4','Gb4','A4'))],arp(hp_,['D3','A3','D4','Gb4','A4','D5','Gb5','A5','D6'],.2,.8,.4,3)),.5,3.4))
V('vesper',lambda:room(mix(N(tb,'A4',.7,rate=.75,d=2.6),N(ce,'F5',.4,.05),N(ce,'A5',.35,.12),N(ce,'E5',.3,.2),L(s2+'air_03',.6,.6)),.6,3.2))
V('upgrade',lambda:room(mix(L(m+'hammer_02',.7),L(m+'hammer_02',.7,1.05,.24),L(r+'spell_fire_03',.7,.9,.42),arp(hp_,['D4','A4','D5','F5'],.07,.8,.45,1.8)),.35,1.6))
V('goal',lambda:room(mix(N(ce,'A4',.8,d=1.6),N(ce,'E5',.7,.13,d=1.6)),.4,1.8))
V('note1',lambda:room(N(tb,'D4',1,d=2.9,fade=1.2),.4,2.4)); V('note2',lambda:room(N(tb,'G4',1,d=2.9,fade=1.2),.4,2.4)); V('note3',lambda:room(N(tb,'C5',1,d=2.9,fade=1.2),.4,2.4))
def great(r0=1.): return mix(N(tb,'C4',1,rate=.42*r0,d=6.5,fade=3),N(tb,'G4',.45,rate=.42*r0,d=6,fade=3),L(s+'gong_01',.35,.6*r0,lo=1800),L(m+'metal_hit_05',.25,.5*r0,lo=2400))
V('bell',lambda:room(great(),.45,4)); V('bell_far',lambda:room(lp(great(),1100),1.1,4.5,1600))
# ---- places (stereo loops)
def loop(y,x=2.0): n=int(x*SR); f=np.linspace(0,1,n)[:,None]; h=y[:n]*np.sqrt(f)+y[-n:]*np.sqrt(1-f); return np.concatenate([h,y[n:-n]])
def bed(d,*ls):
    y=np.zeros((int(d*SR),2))
    for x in ls: reps=int(np.ceil(len(y)/len(x))); 
    for x in ls: q=loop(x) if len(x)>5*SR else x; q=np.concatenate([q]*int(np.ceil(len(y)/len(q))+1)); y+=q[:len(y)]
    return y
def spot(d,items):
    y=np.zeros((int(d*SR)+SR*60,2))
    for f,t,g,rt,pan in items: x=L(f,g,rt); i=int(t*SR); y[i:i+len(x)]+=x*np.array([[1-max(0,pan),1+min(0,pan)]])
    return y[:int(d*SR)]
def amb(n,fn): FX[n]=((lambda:loop(fn()),),None)
amb('forest',lambda:mix(bed(34,L('wind2/w2',.5,.8,lo=900,ch=2)),bed(34,L('swamp/cricket_1',.22,.9,ch=2)),bed(34,L('swamp/cicada_2',.08,.8,lo=5000,ch=2)),room(spot(34,[('swamp/beast_1',7,.12,1.3,.6),('swamp/beast_2',19,.1,1.4,-.6),(k+'creak1',12,.05,.6,-.4),(k+'creak3',26,.05,.6,.5)]),.8,2.6)))
amb('marsh',lambda:mix(bed(34,L('swamp/atmosphere_1',.5,1,ch=2)),bed(34,L(w+'loop_water_02',.35,.8,lo=2600,ch=2)),bed(34,L('swamp/cricket_2',.16,.9,ch=2)),spot(34,[('swamp/bubbling_1',4,.3,.9,.5),('swamp/bubbling_3',13,.3,.9,-.5),('swamp/bubbling_4',22,.25,.9,.2),('swamp/bubbling_2',29,.25,.9,-.3)]),room(spot(34,[('swamp/beast_2',9,.14,1,.7),('swamp/beast_1',24,.12,1,-.7)]),.8,2.6)))
amb('cave',lambda:mix(bed(34,L('wind3/w3',.6,.6,lo=500,ch=2)),room(spot(34,[(w+f'bubble_0{1+i%3}',1.5+i*3.1+(i*7%5)*.3,.12,1.6,(-1)**i*.6) for i in range(10)]),1.2,3.2)))
amb('sea',lambda:mix(bed(40,L(w+'loop_water_03',.8,.6,lo=3000,ch=2)),bed(40,L(w+'loop_water_01',.5,.5,lo=1800,ch=2)),bed(40,L('wind1/w1',.4,.8,lo=1200,ch=2))))
amb('hearth',lambda:mix(bed(30,L('fire/fire',.9,1,ch=2)),bed(30,L('wind2/w2',.10,.6,lo=400,ch=2))))
amb('birds',lambda:mix(bed(30,L('birds/birds',.6,1,ch=2)),bed(30,L('wind2/w2',.2,.9,lo=1200,ch=2))))
amb('storm',lambda:mix(bed(34,L('wind1/w1',1,.9,ch=2)),bed(34,L('wind3/w3',.7,.7,ch=2)),room(spot(34,[(s2+'thunder_01',8,.4,.8,.4),(s2+'thunder_01',23,.3,.6,-.5)]),.5,3)))
# ---- under the sea
def glide(p,pts,g=1.,d=6,lo=0):
    """a held note, bent. pts: [(seconds, speed)]"""
    x=ld(p)[:,0]; n=int(d*SR); t=np.arange(n)/SR; r=np.interp(t,[a for a,_ in pts],[b for _,b in pts]); r=signal.sosfiltfilt(signal.butter(2,3,'low',fs=SR,output='sos'),r); i=np.cumsum(r); k0,k1=int(.5*SR),int(1.7*SR); i=np.where(i<k1,i,k0+np.abs((i-k0)%(2*(k1-k0))-(k1-k0))); y=np.interp(i,np.arange(len(x)),x); e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/1.4); y=(y*e*g)[:,None]; return lp(y,lo) if lo else y
def song(a,k=1.): return room(mix(glide('inst/choir_aahs__D4',[(t,r*.86*k) for t,r in a],.8,6.2,1300),glide('inst/cello__D3',[(t,r*k) for t,r in a],.55,6.2,900),glide('inst/cello__D2',[(t+.1,r*.98*k) for t,r in a],.6,6.2,500)),.34,3.4,1500)
V('whale',lambda:song([(0,.72),(.9,.8),(2.1,1.5),(3.0,1.42),(4.6,.8),(6.2,.62)]),lambda:song([(0,1.3),(1.3,.82),(2.6,.78),(4.2,1.28),(5.2,1.62),(6.2,1.5)],.92),level=.2)
V('bubbles',*[(lambda q:lambda:room(mix(*[L(w+f'bubble_0{1+(i+q)%3}',.8-.1*i,(.8+.17*((i*3+q)%4)),.0+i*.13+.05*((i+q)%2)) for i in range(5)]),.2,.8,3000))(q) for q in range(3)],level=.13)
amb('under',lambda:mix(bed(38,L('wind3/w3',.8,.45,lo=300,ch=2)),bed(38,L(w+'loop_water_03',.55,.45,lo=520,ch=2)),bed(38,L(w+'loop_bubbles_1',.10,.7,lo=1500,ch=2)),room(spot(38,[(w+f'bubble_0{1+i%3}',1.2+i*2.7+(i*7%5)*.3,.3,.7+.12*(i%4),(-1)**i*.7) for i in range(13)]+[(k+'creak1',9,.16,.42,-.6),(k+'creak3',21,.14,.38,.5),(k+'creak2',32,.12,.4,.1)]),1.0,3.0,2200)))
# ---- the last train: whistle, boiler, hisses, engine, sheep, sleepers and pages, all CC0 (see LICENSE-ASSETS.md)
t='train/'; hs='hiss/steam hisses - Marker #'
def joint(at,g=1.,pan=0.,r=1.): return [(m+'metal_hit_02',at,.30*g,.52*r,pan),(m+'wood_hit_03',at,.34*g,.5*r,pan),(m+'metal_hit_02',at+.17,.24*g,.5*r,pan),(m+'wood_hit_05',at+.17,.3*g,.48*r,pan)]
def rails(d,per,g=1.,r=1.): return [q for i in range(int(d/per)) for q in joint(i*per+.02*(i*7%3),g*(.85+.15*(i%2)),(-1)**i*.18,r)]
amb('train',lambda:mix(bed(36,L(t+'generator_loop',.5,.55,lo=420,ch=2)),bed(36,L('loops/rolling',.35,.6,lo=700,ch=2)),lp(room(spot(36,rails(36,1.5)),.35,1.1,1800),1500),room(spot(36,[(k+'creak1',3,.10,.6,-.5),(k+'creak3',11,.09,.55,.5),(k+'creak2',19,.10,.6,-.2),(k+'creak1',28,.08,.5,.6),(s+'glass_01',14.6,.05,.8,.3),(s+'glass_02',30.2,.05,.7,-.4)]),.5,1.4,2600)))
amb('roof',lambda:mix(bed(36,L('wind1/w1',.95,1.0,ch=2)),bed(36,L('wind3/w3',.55,.8,ch=2)),bed(36,L(t+'steamboat_engine',.5,1.15,lo=1500,ch=2)),room(spot(36,rails(36,1.1,.8)),.3,.9,2400)))
amb('engine',lambda:mix(bed(36,L('fire/fire',.9,.62,lo=2600,ch=2)),bed(36,L(t+'generator_loop',.6,.7,lo=900,ch=2)),bed(36,L(t+'steamboat_engine',.75,.72,lo=1200,ch=2)),room(spot(36,rails(36,1.8,.5,.8)+[(hs+'2',9,.12,.8,.6),(hs+'4',26,.12,.7,-.6)]),.5,1.8,2200)))
V('toot',lambda:room(mix(L(t+'steam_whistle',1,.8),L(t+'steamwhistle_0',.6,.62,.05)),.5,3.4,3600),level=.2)
V('toot_far',lambda:room(lp(mix(L(t+'steam_whistle',1,.72),L(t+'steamwhistle_0',.5,.56,.1)),1500),1.2,4.4,1600),level=.1)
V('steam',*[(lambda i:lambda:room(L(hs+str(i),1,.9,d=2.2,fade=.7),.2,1.0,5200))(i) for i in (1,3,5)],level=.15)
V('chuff',*[(lambda r0:lambda:mix(L(hs+'2',1,.7*r0,d=.42,fade=.3,lo=2600),L(s+'slam_04',.35,.5*r0,lo=500)))(r0) for r0 in (1.,.92,1.06)],level=.17)
V('brake',lambda:room(mix(L(m+'metal_sheet_02',.5,.4,d=2.6,fade=1.2,lo=5200),L('loops/saw',.28,.42,d=3.2,fade=1.6,hi=700,lo=4200),L(hs+'4',.7,.8,.5,d=2.6,fade=1)),.4,2.0,4200),level=.17)
V('punch',lambda:mix(L(m+'metal_close_01',.9,1.5,d=.3),L(s+'paper_02',.5,1.3,.02,d=.25)),level=.14)
V('baa',lambda:room(L(t+'sheep_baa',1,.92),.12,.8),lambda:room(L(t+'sheep_baa',1,1.16),.12,.8),lambda:room(L(t+'sheep_baa',1,.78),.12,.8),level=.13)
V('honk',lambda:room(mix(L('cre1/cute_05',1,.52),L(t+'sheep_baa',.5,1.7,.02,d=.3)),.12,.7),level=.14)
V('snore_in',lambda:room(L('cre1/snore',1,.36,lo=1500),.3,1.8,1500),level=.17)
V('snore_out',lambda:room(mix(L('cre2/snore_02',1,.4,lo=1300),L(s2+'air_01',.7,.45,.1)),.3,1.8,1700),level=.17)
V('teeth',*[(lambda q:lambda:mix(*[L(f'{r}wood_0{1+(i+q)%5}',.8-.06*i,1.9+.12*((i+q)%3),i*.075,d=.1) for i in range(6)]))(q) for q in range(3)],level=.14)
V('gnash',lambda:mix(L(m+'wood_hit_01',1,.8,d=.3),L(r+'item_stone_02',.8,.7),L(s+'dishes_02',.4,.8,.03,d=.4)),level=.2)
V('boing',lambda:room(mix(L(s+'spring_03',.7,.6),L(k+'cloth2',.8,.6),L(s2+'air_03',.3,.8)),.12,.7),lambda:room(mix(L(s+'spring_05',.7,.62),L(k+'cloth4',.8,.6)),.12,.7),level=.15)
V('letter',*[(lambda i:lambda:mix(L(f'flips/book_flip.{i}',1,1.25,d=.5),L(s+'paper_03',.3,1.4,.05,d=.3)))(i) for i in (1,4,7)],level=.12)
V('post',lambda:mix(L(s+'paper_01',.8,1.2,d=.3),L(m+'metal_slam_01',.35,1.5,.12,d=.4)),level=.14)
V('signal',lambda:room(mix(L(m+'metal_hit_04',.8,.7),L(r+'chain_02',.5,.8,.05),L(m+'metal_sheet_05',.4,.6,.02,d=.6)),.35,1.6),level=.17)
V('smut',*[(lambda i:lambda:mix(L(f'cre1/cute_0{i}',.8,1.35,d=.5),L(r+'spell_fire_02',.25,1.7,d=.3)))(i) for i in (1,3,6)],level=.1)
V('coal',lambda:mix(L(r+'stones_01',1,.9),L(r+'stones_03',.6,.7,.12)),lambda:mix(L(r+'stones_02',1,.85),L(r+'stones_04',.5,.7,.1)),level=.14)
V('tick',lambda:mix(L(k+'metalClick',.9,1.1,d=.12),L(r+'item_wood_01',.4,1.7,d=.1)),level=.07)
V('rocket',lambda:room(mix(L(s2+'air_02',.5,1.8,d=.8,fade=.3),L(s+'explosion',.8,.95,.95,lo=2600),L(r+'spell_fire_06',.35,1.5,1.05)),.6,3.0,3000),level=.15)
# ---- snow
V('step_snow',*[(lambda i:lambda:mix(L('steps/gravel',.75,.78+.05*(i%3),d=.30,start=.02*(i%2),hi=700,lo=6200),L(f'steps/leaves0{1+i%2}',.5,.66+.05*i,.03,d=.24,hi=1200,lo=5200),L(f'{k}footstep0{1+i}',.55,.62,lo=520)))(i) for i in range(6)],level=.085)
V('robin',lambda:room(L('birds/birds',1,1.18,start=11.2,d=1.5,fade=.4,hi=2200),.18,1.1,6500),lambda:room(L('birds/birds',1,1.22,start=16.05,d=1.3,fade=.4,hi=2200),.18,1.1,6500),lambda:room(L('birds/birds',1,1.15,start=3.55,d=1.4,fade=.4,hi=2200),.18,1.1,6500),level=.07)
V('cough',lambda:room(L('cre1/cough_01',1,.86,lo=5200),.14,.7,3200),lambda:room(L('cre1/cough_02',1,.86,lo=5200),.14,.7,3200),level=.12)
V('gasp',lambda:room(L('cre2/breath_02',1,1.25,d=.7,fade=.3),.12,.7,4200),level=.1)
V('groan',lambda:room(mix(L(k+'creak2',1,.36,lo=2400),L(r+'creature_monster_02',.5,.38,.05,lo=700),L(s+'slam_04',.35,.35,lo=220)),.55,2.8,1700),lambda:room(mix(L(k+'creak3',1,.33,lo=2400),L(r+'creature_monster_03',.45,.36,.1,lo=700)),.55,2.8,1700),level=.2)
V('purr',lambda:mix(*[L('cre1/snore',.8,1.9,i*.34,lo=700,d=.36,fade=.12) for i in range(5)]),level=.05)
V('sigh',lambda:room(mix(L(s2+'air_02',1,.3,lo=1900),L('cre2/breath_02',.6,.4,.1,lo=1500),L('wind1/w1',.5,.6,.0,d=3.6,fade=2.4,lo=900)),.6,3.4,1500),level=.17)
V('sledge',lambda:mix(L('loops/noise_02',.18,.9,d=3.2,fade=1.8,hi=900,lo=5200),L('steps/gravel',.5,.6,d=.5,hi=600),L('loops/rolling',.45,1.6,.1,d=3.0,fade=1.6,hi=500,lo=3800)),level=.12)
V('tock',lambda:L(r+'wood_03',1,.95,d=.16),lambda:L(r+'wood_04',1,.95,d=.16),level=.08)
V('wind_up',lambda:mix(*[L(k+'metalClick',.8-.03*i,1.0+.05*i,.075*i-.0016*i*i,d=.07) for i in range(12)]),level=.08)
V('snap',*[(lambda i:lambda:mix(L(s+f'glass_0{i}',.5,1.9,d=.16),L(f'cre1/cute_0{i+3}',.55,1.7,.03,d=.4),L(k+'metalClick',.35,1.7,.0,d=.05)))(i) for i in (1,2,3)],level=.09)
V('drum',lambda:room(mix(L(m+'wood_slam_02',.9,.42,lo=900),L(s+'slam_01',.9,.5,lo=260),L(k+'cloth3',.2,.8,lo=2400)),.35,1.7,1500),lambda:room(mix(L(m+'wood_slam_03',.9,.42,lo=900),L(s+'slam_02',.9,.5,lo=260)),.35,1.7,1500),level=.2)
amb('snowwind',lambda:mix(bed(38,L('wind2/w2',.62,.72,lo=1500,ch=2)),bed(38,L('wind1/w1',.24,.62,lo=700,ch=2)),room(spot(38,[(k+'creak1',9,.045,.5,-.6),(k+'creak3',24,.045,.46,.6),(s+'glass_03',15,.018,1.5,.4),(s+'glass_04',31,.018,1.6,-.5)]),.8,2.6,2600)))
if __name__=='__main__':
    only=sys.argv[2:]; var={}
    for n,(vs,lv) in FX.items():
        if only and n not in only: continue
        for i,f in enumerate(vs): save(n+(f'~{i+1}' if i else ''),f(),level=lv)
        var[n]=len(vs); print(n,len(vs),flush=True)
    if not only: open(os.path.join(OUT,'../../src/variants.js'),'w').write('// written by tools/audio/foley.py: how many takes each effect has\nexport const TAKES='+str({k:v for k,v in var.items() if v>1}).replace(' ','')+';\n')
