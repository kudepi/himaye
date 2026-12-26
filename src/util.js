export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,t)=>a+(b-a)*t, TAU=Math.PI*2, rad=Math.PI/180;
export const ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t);};
export const damp=(a,b,k,dt)=>lerp(a,b,1-Math.exp(-k*dt));
export const angd=(a,b)=>{let d=(b-a)%TAU;if(d>Math.PI)d-=TAU;if(d<-Math.PI)d+=TAU;return d;};
export const adamp=(a,b,k,dt)=>a+angd(a,b)*(1-Math.exp(-k*dt));
export const hyp=(x,z)=>Math.sqrt(x*x+z*z);
export function rng(s){let a=s>>>0;return ()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const P=new Uint8Array(512);{const r=rng(1234);const p=[...Array(256).keys()];for(let i=255;i>0;i--){const j=r()*(i+1)|0;[p[i],p[j]]=[p[j],p[i]];}for(let i=0;i<512;i++)P[i]=p[i&255];}
const G=(h,x,y)=>{const u=h&1?x:-x,v=h&2?y:-y;return h&4?u+v*.5:v+u*.5;};
export function noise2(x,y){const X=Math.floor(x),Y=Math.floor(y);x-=X;y-=Y;const u=x*x*x*(x*(x*6-15)+10),v=y*y*y*(y*(y*6-15)+10),a=P[X&255]+(Y&255),b=P[X+1&255]+(Y&255);return lerp(lerp(G(P[a&511],x,y),G(P[b&511],x-1,y),u),lerp(G(P[a+1&511],x,y-1),G(P[b+1&511],x-1,y-1),u),v);}
export const fbm=(x,y,o=4)=>{let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*noise2(x*f,y*f);a*=.5;f*=2.03;}return s;};
export const pick=(r,a)=>a[(typeof r==='function'?r():Math.random())*a.length|0];
export const rand=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
