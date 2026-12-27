// Chapters in play order. A new chapter is one module in this folder and one entry here.
import ch1 from './ch1.js'; import ch2 from './ch2.js'; import ch3 from './ch3.js'; import morrow from './morrow.js'; import ch4 from './ch4.js'; import ch5 from './ch5.js'; import ch6 from './ch6.js'; import ch8 from './ch8.js'; import ch9 from './ch9.js'; import ch10 from './ch10.js'; import ch11 from './ch11.js'; import ch12 from './ch12.js'; import ch13 from './ch13.js'; import ch14 from './ch14.js'; import ch15 from './ch15.js'; import ch16 from './ch16.js'; import ch17 from './ch17.js'; import {hub} from './hub.js'; import {morning,night} from './end.js';
export const LEVELS=[ch1,hub(1),ch2,hub(2),ch3,hub(3),morrow,ch4,ch5,hub(4),ch6,hub(5),ch8,hub(6),ch9,hub(7),ch10,hub(8),ch11,hub(9),ch12,hub(10),ch13,hub(11),ch14,hub(12),ch15,hub(13),ch16,hub(14),ch17,morning,night];
LEVELS.forEach((l,i)=>l.i=i);
// where each one goes when it ends
LEVELS.forEach((l,i)=>{ if(l===morning||l===night)delete l.next; else l.next=i+1; }); night.hub=true; morning.hub=true;
