import {g} from '../game/g.js'; import {I,glyph} from './input.js'; import {tr,said} from '../lang.js';
// The same sentence for four different pairs of hands. {name} becomes the button as it is called on the thing being held.
const H={
 walk:['Left thumb to walk','W A S D to walk, mouse to look','Left stick to walk, right stick to look','Touch the ground. He walks there'],
 hit:['Tap the pole to hit','Left click to hit','{attack} to hit','Touch one of them. He does the rest'],
 swing:['HOLD the dome when he swings','HOLD right click when he swings','HOLD {ward} when he swings','Touch Latch when he swings, and the ward goes up'],
 ward:['HOLD the dome to raise the ward','HOLD right click to raise the ward','HOLD {ward} to raise the ward','Touch Latch to raise the ward. Touch him again to lower it'],
 hop:['The roll button hops','Space: hop','{dodge} hops','Touch above him to hop'],
 flame:['Tap the flame button','F to use the flame','{flame} to use the flame','Touch the flame in the corner'],
 violet:['Use the violet flame','F, with the violet flame lit','{flame}, with the violet flame lit','Touch the flame in the corner, while it is violet'],
 candle:['The lamp drinks oil in the dark. Use the hand button at old candles','The lamp drinks oil in the dark. Light old candles with E','The lamp drinks oil in the dark. Light old candles with {use}','The lamp drinks oil in the dark. Touch the old candles'],
 creep:['Push the stick gently to creep','Hold X to creep','Push the stick gently to creep','She goes on tiptoe by herself in here. Touch where she should go'],
 steer:['Left thumb to steer. Slow is fine','W A S D to steer. Slow is fine','Left stick to steer. Slow is fine','Touch the water. The boat goes there'],
 float:['HOLD the dome to rise','HOLD right click to rise','HOLD {ward} to rise','Touch Latch to rise. Touch him again to sink'],
 swim:['HOLD the dome and you float up. Let go and you sink','HOLD right click and you float up. Let go and you sink','HOLD {ward} and you float up. Let go and you sink','Touch where you want to go, roofs as well. He floats there by himself'],
 lean:['Left thumb to lean','A and D to lean','Left stick to lean','Touch the side you want to go to'],
 beam:['Drag anywhere to turn the light','Move the mouse to turn the light','Right stick to turn the light','Touch where the light should go'],
 throw:['Tap the pole to throw','Left click to throw','{attack} to throw','Touch what you want to hit'],
 thaw:['Stand close, and HOLD the dome','Stand close, and HOLD right click','Stand close, and HOLD {ward}','Go close, and touch her. The ward goes up'],
 snowball:['Tap the snowball to throw','Left click to throw a snowball','{attack} to throw a snowball','Touch one of them. She throws'],
 gust:['When it blows, HOLD the dome. It doesn’t suit him, so not for long','When it blows, HOLD right click. It doesn’t suit him, so not for long','When it blows, HOLD {ward}. It doesn’t suit him, so not for long','When it blows, touch Tuppence to raise the ward. It doesn’t suit him, so not for long'],
 order:['Push the stick the way he tells you. Any button to say SALUTE','A or D, the way he tells you. E to say SALUTE','Push the stick the way he tells you. {use} to say SALUTE','Touch the side he tells you. Touch Tuppence to say SALUTE'],
 shout:['HOLD the dome and breathe in. Let go to say it','HOLD right click and breathe in. Let go to say it','HOLD {ward} and breathe in. Let go to say it','Touch Tuppence and she breathes in. Touch her again and she says it'],
 lee:['Get behind them before it blows','Get behind them before it blows','Get behind them before it blows','Touch the snow behind them, before it blows'],
 finish:['HOLD the dome beside one of the cases','HOLD right click beside one of the cases','HOLD {ward} beside one of the cases','Go up to one of the cases, and touch Tuppence to raise the ward'],
 about:['Stand between the two rings and HOLD the dome','Stand between the two rings and HOLD right click','Stand between the two rings and HOLD {ward}','Stand between the two rings, and touch Tuppence to raise the ward'],
 flee:['Pull the stick DOWN, towards you','S! Towards you!','Pull the stick towards you','She runs by herself. Touch the side she should dodge to'],
 drill:['Push the stick the way he shouts. Any button to salute','A, D and S the way he shouts. E to salute','Push the stick the way he shouts. {use} to salute','Touch the side he shouts. Touch the tall one to salute'],
 shade:['Stand still in the light and hold your coat open. He needs shadow all the way across','Stand still in the light and hold your coat open. He needs shadow all the way across','Stand still in the light and hold your coat open. He needs shadow all the way across','Leave her standing in the light and she holds her coat open. He needs shadow all the way across'],
 skate:['You slide on ice. Don’t stand still for long','You slide on ice. Don’t stand still for long','You slide on ice. Don’t stand still for long','She slides on ice. Don’t leave her standing for long'],
 sledge:['Left thumb to steer','A and D to steer','Left stick to steer','Touch the side you want to go to'],
 sledgehop:['The roll button hops','Space: hop','{dodge} hops','Touch above her to hop'],
 duck:['Tap roll to duck','Space to duck','{dodge} to duck','Touch the round arrow in the corner to duck'] };
const at={touch:0,keys:1,pad:2,board:3};
export const how=g.how=k=>{ const L=H[k]; if(!L)return k; return said(tr(L[at[I.scheme]]).replace(/\{(\w+)\}/g,(_,a)=>glyph(a))); }; export const HINTS=H;
/** the list under Controls */
export const how2=()=>({
 touch:[['Left thumb','Walk. Push further to run.'],['Right thumb','Look around.'],['Pole','Hit. Three in a row, the third is the heavy one.'],['Dome','Hold to raise the ward. Nothing gets through it but it drinks oil.'],['Roll','Get out of the way.'],['Flame','Use the flame in the lamp. The small ring next to it changes the flame.'],['Hand','Tell Tuppence to stay, or to come.']],
 keys:[['W A S D','Walk. Shift to run.'],['Mouse','Look around.'],['Left click','Hit. Three in a row, the third is the heavy one.'],['Right click','Hold to raise the ward. Nothing gets through it but it drinks oil.'],['Space','Roll.'],['F','Use the flame in the lamp. Q changes it.'],['C','Tell Tuppence to stay, or to come.'],['E','Everything else.']],
 pad:[['Left stick','Walk. All the way over to run.'],['Right stick','Look around.'],[glyph('attack'),'Hit. Three in a row, the third is the heavy one.'],[glyph('ward'),'Hold to raise the ward. Nothing gets through it but it drinks oil.'],[glyph('dodge'),'Roll. In menus and in conversation: yes, go on.'],[glyph('flame'),'Use the flame in the lamp.'],[glyph('cycle'),'Change the flame. The four arrows pick one straight away.'],[glyph('use'),'Everything else: lamps, doors, people.'],[glyph('call'),'Tell Tuppence to stay, or to come. In menus: back.'],[glyph('pause'),'Rest.']],
 board:[['Touch the ground','He walks there by himself. Twice quickly, and he runs.'],['Touch a lamp, a door, a person','He goes and sees to it.'],['Touch a Snuffer','He hits it until it stops, and then the next one.'],['Touch Latch','The ward goes up, and stays up. Touch him again and it comes down.'],['Sweep your hand sideways','Look round.'],['The buttons in the corner','Roll, ward, flame, change flame. They stay where they are, and keep small when nothing is going on.'],['One finger','is all it ever needs. If the board feels your sleeve as well, it is ignored.']] })[I.scheme];
