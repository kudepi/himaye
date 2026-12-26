// Chapters in play order. A new chapter is one module in this folder and one entry here.
import ch1 from './ch1.js'; import ch2 from './ch2.js'; import ch3 from './ch3.js'; import ch4 from './ch4.js'; import ch5 from './ch5.js'; import ch6 from './ch6.js'; import {hub} from './hub.js'; import {morning,night} from './end.js';
export const LEVELS=[ch1,hub(1,2),ch2,hub(2,4),ch3,hub(3,6),ch4,ch5,hub(4,9),ch6,morning,night];
LEVELS.forEach((l,i)=>l.i=i);
// where each one goes when it ends
[1,2,3,4,5,6,7,8,9,10].forEach((n,i)=>{LEVELS[i].next=n;}); delete LEVELS[10].next; delete LEVELS[11].next; night.hub=true; morning.hub=true;
