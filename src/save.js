const K='himaye.save.v1',S='himaye.settings.v1'; const mem={};
const get=k=>{ try{ return JSON.parse(localStorage.getItem(k)); }catch{ return mem[k]||null; } }, set=(k,v)=>{ mem[k]=v; try{ localStorage.setItem(k,JSON.stringify(v)); }catch{} };
export const fresh=()=>({ch:0,st:0,tallow:0,up:{glass:0,arm:0,wick:0,coat:0,flask:0},flames:[0],keeps:[],strays:[],flags:{},maxCh:0,time:0,deaths:0,ends:[],deeds:[],hat:'pan',hats:['pan'],ng:0,best:0,camps:[],v:4});
const fix=s=>{ if(s&&(s.v||1)<2){ /* Morrow went in at 6 */ if(s.ch>=6)s.ch++; if(s.maxCh>=6)s.maxCh++; s.v=2; } if(s&&s.v<3){ /* the walk out of the House went in before the last fight */ if(s.ch===10&&s.st>=3)s.st++; s.v=3; } if(s&&s.v<4){ /* ten more chapters went in between turning the winch and the morning */ if(s.ch>10){ s.ch=11; s.st=0; } if(s.maxCh>10)s.maxCh=11; s.v=4; } return s?{...fresh(),...s,up:{...fresh().up,...s.up}}:null; };
/* Every road after the main one has a book of its own (slot), so nothing that happens on it can land on top of somebody's story */
const key=o=>o?`himaye.${o}.v1`:K; export const loadSave=slot=>fix(get(key(slot))); export const writeSave=s=>set(key(s.slot),s); export const wipe=slot=>{ delete mem[key(slot)]; try{localStorage.removeItem(key(slot));}catch{} };
const both=(a,b)=>[...new Set([...(a||[]),...(b||[])])];
/** start (or go on with) a side road: what he owns and what he knows comes along */
export const sideSave=(slot,ch)=>{ const m=loadSave()||fresh(),o=loadSave(slot),n={...fresh(),...(o||{slot,ch,st:0}),slot}; for(const k in n.up)n.up[k]=Math.max(n.up[k],m.up[k]); n.flames=[0,1,2,3]; n.strays=both(m.strays,['snib','perch','dunmore','ledger','olm']); n.keeps=both(m.keeps,n.keeps); n.deeds=both(m.deeds,n.deeds); n.hats=both(m.hats,n.hats); n.hat=o?n.hat:m.hat; n.flags={...n.flags,face:1}; if(!o)n.tallow=Math.max(12,m.tallow); return n; };
/** somebody who took a side road first: what he brought home from it is his in a new story too. own: which keepsakes belong to the side roads */
export const brought=(n,own)=>{ for(const q of ['line','train','snow','stage']){ const k=loadSave(q); if(!k)continue; n.deeds=both(n.deeds,k.deeds); n.hats=both(n.hats,k.hats); n.keeps=both(n.keeps,k.keeps.filter(own)); } return n; };
/** what was found on a side road belongs to the main story as well */
export const shareBack=s=>{ const m=loadSave()||null; if(!m)return; m.keeps=both(m.keeps,s.keeps); m.deeds=both(m.deeds,s.deeds); m.hats=both(m.hats,s.hats); writeSave(m); };
export const getBox=(k,d)=>get('himaye.'+k+'.v1')||d, setBox=(k,v)=>set('himaye.'+k+'.v1',v);
export const settings={music:.7,sfx:.9,sens:1,inv:false,q:'auto',shake:true,text:1,nights:'fair',lang:null,dev:null,hand:'right',...(get(S)||{})}; export const writeSettings=()=>set(S,settings);
