import * as THREE from 'three';
import {g} from './g.js'; import {propMesh} from '../render/assets.js'; import {sfx,music} from '../audio.js'; import {hyp,rand,clamp} from '../util.js';
// Trouble keeps a post. A black bell and a cold fire, and whoever is stood round it. You can see it from down the road,
// it does not come looking for you, and it goes back to its fire if you walk away. Bosses aside, nobody comes at you anywhere else.
g.camps=[];
const tone=()=>g.stage?.music||g.level.music;
/** who: [[type,dx,dz,{late,yaw,scale}]…]. late ones stay by the fire until the rest are down. built by watch() in kit.js, which puts up the post */
g.camp=(id,o={})=>{ const W=g.world.watches?.[id]; if(!W)throw new Error('no watch '+id); const key=g.level.id+':'+id,C={id,x:W.x,z:W.z,y:W.y,r:8.5,leash:21,es:[],st:'keep',t:0,away:0,k:0,sw:0,...o};
  const b=C.bell=propMesh('blackbell'),c=Math.cos(W.ry),s=Math.sin(W.ry),bx=W.x+1.12*c,bz=W.z-1.12*s; b.position.set(bx,W.y+4.11,bz); b.rotation.set(0,W.ry,0); g.scene.add(b); g.dynObj.push(b);
  C.off=quiet=>{ if(C.st==='clear')return; C.st='clear'; C.t=0; for(const e of C.es)if(!e.dead&&quiet)e.remove(); g.enemies=g.enemies.filter(e=>!e.gone); if(W.cold.on){ W.cold.on=0; W.cold.upd?.(); if(W.cold.g){ W.cold.g.on=0; W.cold.g.upd?.(); } } W.l.lock=0; g.lightLamp(W.l,true); if(!g.save.camps.includes(key))g.save.camps.push(key); if(quiet){ C.k=1; b.position.y=W.y+.5; b.rotation.set(0,W.ry,1.72); return; }
    g.combat=0; music(tone(),2.5); sfx('light',{x:W.x,z:W.z}); g.fx.flash(W.x,W.y+1.6,W.z,6,0xffb050,1,.6); g.fx.sparks(W.x,W.y+1.6,W.z,26,0xffb050,3,{g:3}); g.fx.ring(W.x,W.y,W.z,.4,7,1.1,0xffa040,.6,.2); for(let i=0;i<4;i++)new g.Pick('tallow',W.x,W.z,{pop:1}); g.player.oil=Math.min(g.player.oilM,g.player.oil+40); g.player.heal(18); g.stats.camps=(g.stats.camps||0)+1; g.save.posts=(g.save.posts||0)+1; g.persist(); o.on?.(); };
  C.wake=()=>{ if(C.st!=='keep')return; C.st='up'; C.t=0; C.away=0; C.sw=1; sfx('bell_far',{v:.7}); g.combat=1; music(o.music||g.level.fight||'fight',.8); let i=0; for(const e of C.es)if(!e.dead&&!e.late)g.after(.1+.22*i++,()=>{ if(!e.dead&&e.quiet&&C.st==='up')e.rouse(); }); o.onwake?.(); };
  C.home=()=>{ C.st='keep'; C.t=0; g.combat=0; music(tone(),2); for(const e of C.es)if(!e.dead)e.settle(); };
  if(g.save.camps.includes(key))C.off(true); else for(const [t,dx,dz,q={}] of o.who||[]){ const a=Math.atan2(-dx,-dz),e=g.spawn(t,W.x+dx,W.z+dz,{asleep:1,yaw:q.yaw??a+rand(-.35,.35),...q}); e.home={x:e.x,z:e.z,yaw:e.yaw,cx:bx,cz:bz}; e.late=!!q.late; e.st=q.nap?'sleep':'post'; C.es.push(e); }
  C.tick=dt=>{ C.t+=dt; const p=g.player; if(C.st==='clear'){ if(C.k<1){ C.k=Math.min(1,C.k+dt*1.7); const k=C.k,f=Math.min(1,k*1.5); b.position.y=W.y+4.11-3.62*f*f; b.rotation.z=1.72*Math.min(1,Math.max(0,k-.45)*2.4); if(f>=1&&!C.hit){ C.hit=1; sfx('clang',{x:bx,z:bz}); g.shake=Math.max(g.shake,.22); g.fx.puff(bx,W.y+.2,bz,9,0x4a4668,1.3,.6); } } return; }
    C.sw=Math.max(.12,C.sw-dt*.35); b.rotation.x=Math.sin(g.time*(C.st==='up'?5.2:1.3)+W.x)*.3*C.sw; const al=C.es.filter(e=>!e.dead); if(C.es.length&&!al.length){ C.off(); return; } if(g.mode!=='play')return; const d=hyp(p.x-C.x,p.z-C.z);
    if(C.st==='keep'){ if(!g.lock&&!p.small&&(d<C.r||al.some(e=>!e.quiet)))C.wake(); return; }
    if(C.t>1.6&&!al.some(e=>!e.quiet)){ let i=0; for(const e of al)g.after(.25*i++,()=>{ if(!e.dead&&e.quiet&&C.st==='up')e.rouse(); }); C.t=0; if(!C.lt){ C.lt=1; o.onlate?.(); } }
    if(d>C.leash&&!g.child?.held){ C.away+=dt; if(C.away>1.4)C.home(); } else C.away=0; };
  g.camps.push(C); return C; };
g.campAt=id=>g.camps.find(c=>c.id===id);
/** ask the player to deal with one. Resolves at once if it has been dealt with */
g.watchDown=async(id,goal,o={})=>{ const C=g.campAt(id); if(!C||C.st==='clear')return; if(goal)g.goalTo(goal,C.x,C.z); await g.until(()=>C.st==='clear'); await g.wait(o.wait??.9); };
g.campOff=id=>g.campAt(id)?.off(true);
