import {g} from './game/g.js'; import './ui/ui.js'; import './ui/photo.js'; import './game/game.js'; import {CL} from './game/rig.js';
import {loadCore} from './render/assets.js'; import {LEVELS} from './levels/index.js';
import {I,initInput,pollInput,endInput} from './ui/input.js'; import {unlock,suspend,music,ambience,AU} from './audio.js';
import {loadSave,fresh,wipe,writeSave,settings} from './save.js'; import {offline} from './files.js';
const q=new URLSearchParams(location.search); g.sim=q.has('sim'); if(q.has('shot'))g.keepBuf=true; AU.silent=g.sim; CL.on=!g.sim;
const cv=document.getElementById('cv'); g.save=loadSave()||fresh(); let last=0,acc=0,slow=0,fast=0;
g.init(cv); g.ui.init(); g.ui.apply(); addEventListener('resize',()=>g.resize()); addEventListener('orientationchange',()=>setTimeout(()=>g.resize(),250));
initInput(cv,{wantLock:()=>g.mode==='play'&&!g.lock,onUnlock:()=>{ if(g.mode==='play'&&!g.lock&&!g.ui.ask&&!I.touch)g.pause(true); },onTouch:()=>{ if(g.near){ g.ui._pr=null; } }});
for(const e of ['pointerdown','keydown','touchend'])addEventListener(e,()=>unlock(),{passive:true});
document.addEventListener('visibilitychange',()=>{ suspend(document.hidden); if(document.hidden){ if(g.mode==='play'&&!g.sim)g.pause(true); g.persist(); } });
// a copy for the train, and an icon for the home screen
let inst=null; addEventListener('beforeinstallprompt',e=>{ e.preventDefault(); inst=e; if(g.mode==='title'&&document.querySelector('#title.on'))g.title2?.(); });
if('serviceWorker' in navigator&&location.protocol==='https:'&&!location.search)navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(r=>setTimeout(()=>{ if(!navigator.connection?.saveData)r.active?.postMessage({fill:offline()}); },25000)).catch(()=>{});
g.title=async()=>{ g.save=loadSave()||g.save; const s=loadSave(); if(g.titleScene)await g.titleScene(); const c=s&&LEVELS[Math.min(s.ch,LEVELS.length-1)]; (g.title2=()=>g.ui.title({ install:inst&&(()=>{ inst.prompt(); inst=null; }), save:s&&(s.time>5||s.ch>0||s.st>0)?s:null, where:c?c.title:'', chapters:LEVELS, cont:()=>go(s.ch,s.st), fresh:()=>{ const n=fresh(); if(s){ n.maxCh=s.maxCh; n.ends=s.ends; n.best=s.best; n.deeds=s.deeds; n.hats=s.hats; } g.save=n; writeSave(n); go(0,0); }, chapter:i=>{ g.save.jump=1; g.save.flames=[0,...(i>3?[1]:[]),...(i>4?[2]:[]),...(i>7?[3]:[])]; go(i,0); }, night:()=>{ const k=loadSave(); g.save={...fresh(),best:k?.best||0,deeds:k?.deeds||[]}; go(LEVELS.findIndex(l=>l.id==='night'),0); } }))(); };
g.finish=()=>{ g.persist(); g.title(); }; g.keepBest=()=>{ const k=loadSave()||fresh(); k.best=g.save.best; writeSave(k); };
const go=(c,st)=>{ g.ui.hideTitle(); if(document.documentElement.requestFullscreen&&I.touch&&settings.full!==false)document.documentElement.requestFullscreen?.().catch(()=>{}); g.ui.count(); g.load(c,st); };
function frame(now){ requestAnimationFrame(frame); let dt=(now-last)/1000; last=now; if(!(dt>0))return; if(g.auto&&g.mode==='play'&&dt<.2){ // keep it smooth: trade resolution for frames
    slow=slow*.97+(dt>1/43?1:0)*.03; fast=fast*.995+(dt<1/56?1:0)*.005; if(slow>.6&&g.rs>.55){ g.rs*=.87; slow=0;fast=0; g.resize(); } else if(fast>.97&&g.rs<1&&g.rs0!==1){ g.rs=Math.min(1,g.rs*1.06); fast=0; g.resize(); } } dt=Math.min(dt,.05); tick(dt); }
function tick(dt){ pollInput(); if(I.hit.pause&&(g.mode==='play'||g.mode==='pause'&&g.ui.pm))g.pause(g.mode==='play'); if(g.mode==='photo')g.photoTick(dt); g.ui.talkTick(dt); g.update(dt); if(g.mode==='pause')for(const w of g.rtimers);  if(g.world&&g.mode!=='load')g.render(); endInput(); }
window.HIM={g,LEVELS,tick,I,pollInput,endInput};
(async()=>{ await loadCore(p=>g.ui.progress(p)); if(!g.sim)await document.fonts?.ready; if(q.has('dev')){ g.ui.loading(false); window.READY=1; if(!g.sim&&!q.has('shot'))requestAnimationFrame(frame); return; } await g.title(); document.getElementById('boot')?.remove(); requestAnimationFrame(t=>{last=t;frame(t+16);}); window.READY=1; })().catch(e=>{ console.error(e); document.querySelector('#boot p').textContent='Something went out. Try reloading.'; });
