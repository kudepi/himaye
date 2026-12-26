const K='himaye.save.v1',S='himaye.settings.v1'; const mem={};
const get=k=>{ try{ return JSON.parse(localStorage.getItem(k)); }catch{ return mem[k]||null; } }, set=(k,v)=>{ mem[k]=v; try{ localStorage.setItem(k,JSON.stringify(v)); }catch{} };
export const fresh=()=>({ch:0,st:0,tallow:0,up:{glass:0,arm:0,wick:0,coat:0,flask:0},flames:[0],keeps:[],strays:[],flags:{},maxCh:0,time:0,deaths:0,ends:[],deeds:[],hat:'pan',hats:['pan'],ng:0,best:0,v:2});
export const loadSave=()=>{ const s=get(K); if(s&&(s.v||1)<2){ /* Morrow went in at 6 */ if(s.ch>=6)s.ch++; if(s.maxCh>=6)s.maxCh++; s.v=2; } return s?{...fresh(),...s,up:{...fresh().up,...s.up}}:null; }; export const writeSave=s=>set(K,s); export const wipe=()=>{ delete mem[K]; try{localStorage.removeItem(K);}catch{} };
export const settings={music:.7,sfx:.9,sens:1,inv:false,q:'auto',shake:true,text:1,nights:'fair',...(get(S)||{})}; export const writeSettings=()=>set(S,settings);
