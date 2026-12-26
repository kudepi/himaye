import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from synth import *
CH={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'M7':(0,4,7,11),'sus':(0,5,7),'dim':(0,3,6),'5':(0,7),'6':(0,4,7,9),'m6':(0,3,7,9)}
def chord(s): 
    i=2 if len(s)>1 and s[1] in '#b' else 1; r=midi(s[:i]+'3'); return r%12,CH[s[i:]]
def voice2(s,lo=48):
    r,iv=chord(s); return sorted(next(k for k in range(lo,lo+12) if k%12==(r+i)%12) for i in iv)
def root(s,lo=36): r,_=chord(s); return next(k for k in range(lo,lo+12) if k%12==r)
def seq(s): # "D5:2 E5:1 r:3"
    out=[];t=0
    for w in s.split():
        n,b=w.split(':'); b=float(b)
        if n!='r': out.append((t,n,b))
        t+=b
    return out,t
# the lullaby. everyone in the game has some version of it
THEME="D5:2 E5:1 F5:2 E5:1 D5:2 A4:1 A4:3 Bb4:2 C5:1 D5:2 F5:1 E5:3 E5:3 F5:2 G5:1 A5:2 G5:1 F5:2 D5:1 C5:3 Bb4:2 D5:1 C#5:2 E5:1 D5:3 D5:3"
THC=['Dm','Dm','Bb','F','Gm','Bb','A','A','Dm','F','Bb','F','Gm','A','Dm','Dm']
THEME_M="D5:2 E5:1 F#5:2 E5:1 D5:2 A4:1 A4:3 B4:2 C#5:1 D5:2 F#5:1 E5:3 E5:3 F#5:2 G5:1 A5:2 G5:1 F#5:2 D5:1 B4:3 B4:2 D5:1 C#5:2 E5:1 D5:3 D5:3"
THM=['D','D','Bm','F#m','G','D','A','A','D','F#m','Bm','G','Em','A','D','D']
def tr(n,s): return hz(midi(n)+s)
def mel(M,bus,ins,s,t0,q,g=1,tp=0,leg=.95,hum=.012,**k):
    ev,_=seq(s)
    for t,n,b in ev: M.add(bus,ins(tr(n,tp),b*q*leg,g*rg.uniform(.88,1.05),**k),t0+t*q+rg.uniform(0,hum))
def pad(M,bus,ins,cs,t0,bar,g,lo=50,**k):
    for i,c in enumerate(cs):
        for m in voice2(c,lo): M.add(bus,ins(hz(m),bar*.98,g,**k),t0+i*bar)
def bassl(M,cs,t0,bar,g,lo=36,ins=bass,hit=(0,),frac=.9):
    for i,c in enumerate(cs):
        for h in hit: M.add('dry',ins(hz(root(c,lo)),bar*frac/len(hit),g),t0+i*bar+h*bar)
def arp(M,bus,ins,cs,t0,bar,pat,g,lo=57,**k):
    n=len(pat)
    for i,c in enumerate(cs):
        v=voice2(c,lo); v=v+[x+12 for x in v]+[x+24 for x in v]
        for j,p in enumerate(pat):
            if p is None: continue
            M.add(bus,ins(hz(v[p]),bar/n*1.6,g*(1.15 if j==0 else rg.uniform(.75,1))),t0+(i+j/n)*bar+rg.uniform(0,.008),1,rg.uniform(-.25,.25),**k)
W={}
def track(f): W[f.__name__]=f; return f
@track
def title():
    q=60/66; bar=3*q; M=Mix(bar*40); C=THC; pad(M,'hall',strings,C+C+['Bb','C','Dm','Dm','Gm','A','Dm','Dm'],0,bar,.24,48); pad(M,'hall',choir,C,16*bar,bar,.26,50); arp(M,'room',pluck,C+C+['Bb','C','Dm','Dm','Gm','A','Dm','Dm'],0,bar,[0,2,3,4,3,2],.34,50); mel(M,'hall',flute,THEME,0,q,.62); mel(M,'hall',horn,THEME,16*bar,q,.5,-12); mel(M,'hall',musicbox,THEME,16*bar,q,.3,12); bassl(M,C+C+['Bb','C','Dm','Dm','Gm','A','Dm','Dm'],0,bar,.42)
    for i in range(0,40,4): M.add('hall',bell(hz('D4' if i%8==0 else 'A3'),1,.22),i*bar)
    mel(M,'hall',musicbox,"F5:1 D5:1 A4:1 G5:2 E5:1 F5:3 D5:3 Bb4:1 D5:1 G5:1 E5:2 C#5:1 D5:3 D5:3",32*bar,q,.4); M.out(dict(hall=(.5,3.0,3400),room=(.3,1.6,4200),dry=(.15,1.2)),'title')
@track
def undercap():
    q=60/84; bar=3*q; A=['Dm','C','Bb','A','Dm','F','Gm','A']; B=['Bb','C','Dm','Dm','Gm','Dm','A','A7']; C=A+B+A+B+['Dm','Dm','Bb','F','Gm','A','Dm','Dm']; M=Mix(bar*len(C)); arp(M,'room',pluck,C,0,bar,[0,3,4,2,4,3],.40,50); pad(M,'hall',strings,C[8:],8*bar,bar,.17,52); bassl(M,C,0,bar,.36)
    m="r:3 A4:1 D5:1 E5:1 F5:2 D5:1 E5:3 r:1 F5:1 G5:1 A5:2 F5:1 G5:1 F5:1 D5:1 E5:3"; m2="D5:2 F5:1 E5:2 G5:1 F5:1 E5:1 D5:1 A4:3 Bb4:1 D5:1 G5:1 F5:2 D5:1 C#5:2 E5:1 A4:3"
    mel(M,'hall',flute,m,8*bar,q,.5); mel(M,'hall',flute,m2,16*bar+0,q,.5); mel(M,'hall',musicbox,m,16*bar,q,.32,12); mel(M,'hall',musicbox,m2,24*bar,q,.32,12); mel(M,'hall',flute,m2,24*bar,q,.4); mel(M,'hall',musicbox,"D5:2 E5:1 F5:2 E5:1 D5:2 A4:1 A4:3 Bb4:2 D5:1 C#5:2 E5:1 D5:3 D5:3",32*bar,q,.42)
    for i in range(len(C)): 
        if i>=8: M.add('room',frame(.26,120),i*bar); M.add('room',tick(.3),(i+1/3)*bar); M.add('room',tick(.22),(i+2/3)*bar)
    M.out(dict(hall=(.45,2.6),room=(.25,1.4,4200),dry=(.12,1.2)),'undercap')
@track
def soak():
    q=60/58; bar=4*q; C=['Am','Am','F','F','Dm','Dm','E','E','Am','C','F','Dm','Bb','Bb','E','E']; M=Mix(bar*len(C)); pad(M,'hall',choir,C,0,bar,.30,48,F=OO); 
    for i in range(0,16,4): M.add('hall',drone(hz('A1'),bar*4,.6),i*bar)
    r=np.random.default_rng(5)
    for i,c in enumerate(C):
        v=voice2(c,69); v+= [x+12 for x in v]
        for j in range(8):
            if r.random()<.55: M.add('wet',musicbox(hz(v[r.integers(len(v))]),1,.22*r.uniform(.5,1.1)),i*bar+j*bar/8+r.uniform(0,.03))
    mel(M,'hall',flute,"r:4 E5:3 D5:1 C5:3 A4:1 C5:4 D5:3 F5:1 E5:2 D5:2 B4:4 r:4",0,q,.42); mel(M,'hall',strings,"A4:3 C5:1 E5:3 D5:1 C5:2 A4:2 F4:4 D5:3 C5:1 D5:2 F5:2 E5:4 E5:4",8*bar,q,.42,0); 
    for i in range(0,16,2): M.add('wet',bell(hz(['A3','F3','D3','E3'][(i//2)%4]),1,.2),i*bar+q*2)
    M.out(dict(hall=(.6,3.0,2600),wet=(.75,3.0,4200),dry=(.1,)),'soak')
@track
def nave():
    q=60/52; bar=4*q; C=['Dm','C','Dm','Am','Bb','F','Gm','A','Dm','F','C','Gm','Bb','C','Dm','Dm']; M=Mix(bar*len(C)); 
    for i,c in enumerate(C):
        M.add('hall',organ(hz(root(c,36)),bar*.98,.6),i*bar)
        for m in voice2(c,50): M.add('hall',organ(hz(m),bar*.98,.24,((1,1),(2,.5),(4,.2))),i*bar)
    pad(M,'hall',choir,C[8:],8*bar,bar,.32,55); ch="D4:2 E4:1 F4:1 E4:4 D4:2 C4:1 D4:1 A3:4 Bb3:2 C4:1 D4:1 C4:2 A3:2 Bb3:2 G3:2 A3:4"; mel(M,'hall',choir,ch,0,q,.7,0,F=OO); mel(M,'hall',choir,ch,8*bar,q,.6,12); 
    for i in (0,4,8,12): M.add('hall',bell(hz('D3'),1,.42,7),i*bar); M.add('hall',bell(hz('A3'),1,.18,6),i*bar+2*q)
    M.out(dict(hall=(.72,3.2,2900),dry=(.2,)),'nave')
@track
def lowtide():
    q=60/72; bar=4*q; C=['Cm','Cm','Ab','Bb','Cm','Fm','Db','G','Cm','Eb','Bb','Fm','Ab','Db','G','G']; M=Mix(bar*len(C)*1); pad(M,'hall',strings,C,0,bar,.3,43,bright=.7); mel(M,'hall',horn,"C4:3 D4:1 Eb4:3 G4:1 Eb4:2 C4:2 D4:4 C4:3 Eb4:1 F4:2 Ab4:2 G4:3 F4:1 G4:4",0,q,.62); mel(M,'hall',horn,"G4:2 C5:2 Bb4:2 G4:2 F4:3 D4:1 F4:4 Eb4:2 C4:2 Db4:2 F4:2 G4:4 B3:4",8*bar,q,.62); mel(M,'hall',choir,"C5:4 Bb4:4 Bb4:4 Ab4:4 Ab4:4 Ab4:4 G4:8",8*bar,q,.45)
    for i in range(len(C)):
        for b,v in ((0,.7),(1.5,.35),(2,.5),(3,.4),(3.5,.3)): M.add('room',frame(v,95 if b==0 else 140),i*bar+b*q)
        M.add('hall',timp(hz(root(C[i],36)),1,.5),i*bar)
        for j in range(8): M.add('dry',bass(hz(root(C[i],36)+(12 if j%4==3 else 0)),q*.42,.3),i*bar+j*q/2)
    M.out(dict(hall=(.5,2.8,2800),room=(.35,1.6),dry=(.12,1.2)),'lowtide')
@track
def carried():
    q=60/54; bar=3*q; M=Mix(bar*24); M.add('hall',drone(hz('D1'),bar*24-2,.8),0); mel(M,'wet',musicbox,THEME,2*bar,q,.62,0,hum=.05); pad(M,'hall',strings,['Dm','Bb','Gm','A','Dm','Bb','Dm','Dm'],16*bar,bar,.16,48)
    for i in range(24):
        for d,v in ((0,.5),(.24,.32)): M.add('dry',kick(v*.5),i*bar+d)
    mel(M,'wet',musicbox,"A5:1 r:2 F5:1 r:2 D5:1 r:5 E5:1 r:2 C#5:1 r:2 D5:3",18*bar,q,.32); M.out(dict(hall=(.6,3.0,1800),wet=(.7,3.2,3800),dry=(.2,.9,900)),'carried')
@track
def hand():
    q=60/80; bar=4*q; C=['Gm','Gm','Eb','F','Gm','Cm','Ab','D','Gm','Bb','F','Cm','Eb','Ab','D','D']; M=Mix(bar*len(C)); pad(M,'hall',choir,C,0,bar,.32,50)
    for i,c in enumerate(C):
        v=voice2(c,55); r=root(c,31)
        for j in range(8): M.add('room',strings(hz([v[0],v[1],v[2],v[1]][j%4]),q*.42,.3,1.3,.02),i*bar+j*q/2)
        for b,vv in ((0,.9),(1,.4),(2,.7),(3,.4),(3.5,.4)): M.add('hall',timp(hz(r),1,vv*.6),i*bar+b*q)
        for b in (1,3): M.add('room',snare(.34),i*bar+b*q)
        M.add('dry',bass(hz(r),bar*.9,.5),i*bar)
    mel(M,'hall',horn,"G4:3 A4:1 Bb4:3 A4:1 G4:2 Eb4:2 F4:4 G4:3 Bb4:1 C5:2 Eb5:2 C5:4 D5:4",0,q,.6); mel(M,'hall',horn,"D5:3 Bb4:1 D5:2 F5:2 C5:3 A4:1 C5:4 Bb4:2 G4:2 Ab4:2 C5:2 A4:4 F#4:4",8*bar,q,.6); mel(M,'hall',strings,"G5:4 G5:4 Bb5:4 A5:4 Bb5:4 C6:4 C6:4 A5:4",0,q,.3); M.out(dict(hall=(.5,3.0,2900),room=(.32,1.7),dry=(.1,1.1)),'hand')
@track
def hub():
    q=60/96; bar=3*q; A=['F','Dm','Gm','C7','F','Dm','Gm7','C7']; B=['Bb','C7','Am','Dm','Gm','C7','F','F']; C=A+B+A+B; M=Mix(bar*len(C)); 
    for i,c in enumerate(C):
        M.add('dry',bass(hz(root(c,36)),q*.9,.55),i*bar)
        for b in (1,2):
            for m in voice2(c,57): M.add('room',harpsi(hz(m),q*.4,.34),(i+b/3)*bar+rg.uniform(0,.012))
        M.add('room',tick(.22),(i+1/3)*bar); M.add('room',tick(.18),(i+2/3)*bar)
    a="C5:1 F5:1 A5:1 G5:2 F5:1 D5:1 G5:1 Bb5:1 A5:2 G5:1 C5:1 F5:1 A5:1 D6:2 A5:1 Bb5:1 A5:1 G5:1 E5:3"; b="D5:2 F5:1 E5:2 G5:1 C5:1 E5:1 A5:1 F5:3 G5:1 F5:1 D5:1 E5:2 C5:1 F5:3 r:3"
    mel(M,'room',flute,a,0,q,.42); mel(M,'room',flute,b,8*bar,q,.42); mel(M,'room',musicbox,a,16*bar,q,.42); mel(M,'room',pluck,b,24*bar,q,.75); mel(M,'room',flute,b,24*bar,q,.24,-12); pad(M,'room',strings,C[16:],16*bar,bar,.12,53); M.out(dict(room=(.3,1.5,3600),dry=(.12,1.0)),'hub')
def fightish(name,bpm,C,ost,brass,harp=None,bells=None,ch=None,double=True,tp=0):
    q=60/bpm; bar=4*q; M=Mix(bar*len(C))
    for i,c in enumerate(C):
        r=root(c,31); v=voice2(c,55)
        for j in range(16):
            o=ost[j%len(ost)]
            if o is not None: M.add('room',strings(hz(r+12+o),q*.21,.42,1.5,.012),i*bar+j*q/4)
        for b,vv in ((0,1),(.75,.5),(1.5,.7),(2.5,.9),(3.25,.5)): M.add('dry',kick(vv*.75),i*bar+b*q)
        for b in (1,3): M.add('room',snare(.55),i*bar+b*q)
        for j in range(8): M.add('dry',tick(.4 if j%2 else .25),i*bar+j*q/2)
        if i%4==3:
            for j in range(6): M.add('hall',timp(hz(r+12),1,.35+.09*j),i*bar+(2.5+j/4)*q)
        M.add('hall',timp(hz(r),1,.8),i*bar); M.add('dry',bass(hz(r),q*.9,.5),i*bar); M.add('dry',bass(hz(r),q*.9,.45),i*bar+2.5*q)
        if bells and i%2==0: M.add('hall',bell(hz(bells),1,.4),i*bar)
        if harp and i>=len(C)//2:
            for j in range(16): M.add('room',harpsi(hz((v+[x+12 for x in v])[[0,1,2,3,4,5,4,3][j%8]%(2*len(v))]+12),q*.2,.36),i*bar+j*q/4)
        if ch:
            for m in v: M.add('hall',choir(hz(m),bar*.96,.24),i*bar)
    for s,at,g in brass: mel(M,'hall',horn,s,at*bar,q,g,tp)
    M.out(dict(hall=(.42,2.4,3000),room=(.25,1.3,4200),dry=(.08,.9)),name)
@track
def fight(): fightish('fight',126,['Dm','Dm','Bb','C','Dm','Gm','A','A']*2,[0,None,0,0,7,None,0,3,0,None,0,0,8,7,3,2],[("D4:2 A4:2 F4:3 E4:1 D4:2 Bb3:2 C4:4",0,.55),("F4:2 A4:2 D5:3 C5:1 Bb4:2 G4:2 A4:4 F4:2 E4:2 D4:4 E4:2 G4:2 A4:8",8,.55)])
@track
def fight2(): fightish('fight2',138,['Cm','Cm','Ab','Bb','Cm','Fm','G','G','Eb','Bb','Fm','Cm','Ab','Fm','G','G'],[0,0,12,0,None,0,10,0,0,0,8,0,None,7,3,2],[("C5:3 Bb4:1 G4:4 Ab4:2 C5:2 Bb4:4 G4:3 F4:1 Ab4:4 G4:4 B4:4",0,.5)],harp=True)
@track
def boss1(): fightish('boss1',116,['Em','Em','C','D','Em','Am','B','B','Em','G','D','Am','C','Am','B','B'],[0,None,12,0,0,None,11,0,0,None,8,0,7,None,3,5],[("E4:4 G4:3 F#4:1 E4:2 C4:2 D4:4 E4:4 A4:3 G4:1 F#4:8",0,.6),("B4:4 D5:3 B4:1 A4:4 C5:4 E5:3 D5:1 C5:4 D#5:4 F#5:4",8,.6)],ch=True)
@track
def boss2(): fightish('boss2',122,['Dm','Eb','Dm','Cm','Dm','Bb','Eb','A','Gm','Dm','Eb','Bb','Gm','Eb','A','A'],[0,0,None,0,1,0,None,0,0,0,None,0,7,6,3,1],[("D4:3 Eb4:1 D4:4 A4:3 G4:1 Eb4:4 D4:4 F4:4 G4:4 E4:4",0,.55)],bells='D3',ch=True,harp=True)
@track
def boss3():
    q=60/112; bar=3*q; C=THC*2; M=Mix(bar*len(C)); pad(M,'hall',choir,C,0,bar,.30,50); mel(M,'hall',choir,THEME,0,q,.95); mel(M,'hall',horn,THEME,16*bar,q,.75); mel(M,'hall',musicbox,THEME,16*bar,q,.45,12)
    for i,c in enumerate(C):
        r=root(c,31); v=voice2(c,55)
        for j in range(12): M.add('room',strings(hz([r+12,v[0],v[1],v[2],v[1],v[0]][j%6]),q*.22,.4,1.4,.012),i*bar+j*q/4)
        for b,vv in ((0,1),(1,.45),(2,.6),(2.5,.4)): M.add('dry',kick(vv*.7),i*bar+b*q); 
        M.add('hall',timp(hz(r),1,.8),i*bar); M.add('room',snare(.45),i*bar+2*q); M.add('room',snare(.3),i*bar+q); M.add('dry',bass(hz(r),bar*.9,.5),i*bar)
        if i%4==0: M.add('hall',bell(hz('D3'),1,.4),i*bar)
    M.out(dict(hall=(.5,2.8,3000),room=(.28,1.4),dry=(.08,.9)),'boss3')
@track
def nursery():
    q=60/60; bar=3*q; C=THC; M=Mix(bar*16); mel(M,'hall',choir,THEME,0,q,.85,0,F=OO); mel(M,'wet',musicbox,THEME,0,q*1.0,.34,12,hum=.03); pad(M,'hall',choir,C,0,bar,.2,48,F=OO); M.add('hall',drone(hz('D2'),bar*16-2,.4),0)
    for i in range(0,16,2): M.add('wet',musicbox(hz(voice2(C[i],74)[i//2%3]),1,.2),i*bar+q*1.5)
    M.out(dict(hall=(.65,3.0,2200),wet=(.7,3.0,4200)),'nursery')
@track
def cope():
    q=60/56; bar=3*q; C=THC; M=Mix(bar*24); pad(M,'hall',strings,C+['Bb','F','Gm','A','Dm','Dm','A','Dm'],0,bar,.26,46,bright=.7); mel(M,'hall',flute,THEME,0,q,.6); mel(M,'hall',strings,"F5:3 F5:3 D5:3 C#5:3 D5:3 A4:3 C#5:3 D5:3",16*bar,q,.45); arp(M,'room',pluck,C[8:]+['Bb','F','Gm','A','Dm','Dm','A','Dm'],8*bar,bar,[0,None,2,None,3,None],.34,50); M.out(dict(hall=(.55,3.0,2800),room=(.35,1.8)),'cope')
@track
def morning():
    q=60/80; bar=3*q; C=THM; B=['G','D','Em','A','Bm','G','A','D']; A2=C+B+C; M=Mix(bar*len(A2)); pad(M,'hall',strings,A2,0,bar,.24,50); arp(M,'room',pluck,A2,0,bar,[0,2,3,4,3,2],.4,50); mel(M,'hall',flute,THEME_M,0,q,.6); mel(M,'hall',strings,"B5:3 A5:3 G5:2 E5:1 E5:3 D5:2 F#5:1 B5:3 A5:2 C#5:1 D5:3",16*bar,q,.5); mel(M,'hall',horn,THEME_M,24*bar,q,.6,-12); mel(M,'hall',flute,THEME_M,24*bar,q,.45,12); mel(M,'hall',musicbox,THEME_M,24*bar,q,.34,12); pad(M,'hall',choir,C,24*bar,bar,.26,55); bassl(M,A2,0,bar,.42)
    for i in range(24,40): M.add('hall',timp(hz(root(A2[i],36)),1,.4),i*bar)
    for i in range(16,40): M.add('room',tick(.3),(i+1/3)*bar); M.add('room',tick(.25),(i+2/3)*bar); M.add('room',frame(.3,130),i*bar)
    for i in range(0,40,4): M.add('hall',bell(hz('D5'),1,.12),i*bar)
    M.out(dict(hall=(.45,2.6,4200),room=(.25,1.4,5200),dry=(.1,1.1)),'morning')
if __name__=='__main__':
    import time
    for n in (sys.argv[1:] or W): t=time.time(); W[n](); print(n,'%.1fs'%(time.time()-t),os.path.getsize(f'{OUT}/{n}.mp3')//1024,'KB',flush=True)
