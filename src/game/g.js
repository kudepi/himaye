// shared state
export const g={time:0,dt:0,enemies:[],npcs:[],inter:[],picks:[],shots:[],props:[],boss:null,exits:[],goal:null,shake:0,slow:1,paused:false,mode:'boot',sim:false,read:0,flags:{},stats:{}};
/* a line of talk left over from a scene that is gone may let go of a lock that is not there any more */ { let n=0; Object.defineProperty(g,'lock',{enumerable:true,get:()=>n,set:v=>{ n=v>0?v:0; }}); }
export const FLAMES=[
  {id:'hearth',name:'Hearth',col:0xffa036,lava:'amber',cost:22,desc:'Pushes the dark back. Lights what has gone out.'},
  {id:'rime',name:'Rime',col:0x4aa8ff,lava:'blue',cost:26,desc:'Freezes what moves, and still water too.'},
  {id:'vesper',name:'Vesper',col:0xa65cff,lava:'violet',cost:28,desc:'Shows what is there and not saying so.'},
  {id:'morning',name:'Morning',col:0xffd45a,lava:'gold',cost:45,desc:'A coal off the sun. It has not forgotten how.'}];
