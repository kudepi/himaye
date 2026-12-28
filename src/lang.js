// Two languages. The English sentence is the key: the other one is looked up at the moment it is shown, so a chapter is written once.
// The Turkish lives in src/lang/tr/*.json as pairs, and tools/build.mjs packs it into assets/lang/tr.json.
import {at} from './files.js';
let D=null; const ALL={},DONE=new Set(); let where=()=>''; export const LANGS=[['en','English'],['tr','Türkçe']];
import {hash} from './lang/hash.mjs';
export let lang='en'; export const setWhere=f=>{ where=f; };
/** what the reader's machine speaks, if we do too */
export const guess=()=>{ try{ return (navigator.languages||[navigator.language]).some(l=>/^tr\b/i.test(l))?'tr':'en'; }catch{ return 'en'; } };
export const setLang=async l=>{ if(l!=='en'&&!ALL[l]){ try{ const r=await fetch(at(`assets/lang/${l}.json`)); if(!r.ok)throw 0; ALL[l]=await r.json(); }catch{ l='en'; } } lang=l; D=ALL[l]||null; document.documentElement.lang=l; return l; };
export const missing=new Set();
export const tr=s=>{ if(!D||typeof s!=='string'||!s||DONE.has(s))return s; const w=where(); let v=w&&D[hash(w+'|'+s)]||D[hash(s)]; if(v===undefined){ const n=s.match(/\d+/g); /* the same sentence with a number in it */ if(n){ v=D[hash(s.replace(/\d+/g,'#'))]; if(v!==undefined){ let i=0; v=v.replace(/#/g,()=>n[i++]); } } } if(v===undefined){ if(/[A-Za-z]{2}/.test(s))missing.add(s); return s; } return v; };
/** this one is in the right language already */
export const said=s=>{ DONE.add(s); return s; };
/** a sentence with something put into it: fill('Go back for {0}','George') */
export const fill=(s,...a)=>{ const v=tr(s).replace(/\{(\d)\}/g,(_,i)=>a[i]?.raw??tr(String(a[i]))); DONE.add(v); return v; };
export const upper=s=>s.toLocaleUpperCase(lang==='tr'?'tr':'en'); export const lower=s=>s.toLocaleLowerCase(lang==='tr'?'tr':'en');
