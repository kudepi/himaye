// shared state
export const g={time:0,dt:0,enemies:[],npcs:[],inter:[],picks:[],shots:[],props:[],boss:null,exits:[],goal:null,shake:0,slow:1,paused:false,mode:'boot',sim:false,read:0,flags:{},stats:{}};
export const FLAMES=[
  {id:'hearth',name:'Hearth',col:0xffa036,lava:'amber',cost:22,desc:'Pushes the dark back. Lights what has gone out.'},
  {id:'rime',name:'Rime',col:0x4aa8ff,lava:'blue',cost:26,desc:'Freezes what moves, and still water too.'},
  {id:'vesper',name:'Vesper',col:0xa65cff,lava:'violet',cost:28,desc:'Shows what is there and not saying so.'},
  {id:'morning',name:'Morning',col:0xffd45a,lava:'gold',cost:45,desc:'A coal off the sun. It has not forgotten how.'}];
