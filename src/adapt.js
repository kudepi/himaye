// Keeps the game smooth on whatever it is running on: trades resolution for frames, then shadows.
// A screen that simply runs at 30 (battery saver) gains nothing from a smaller picture, so after three steps that bought no time the picture is put back.
export function adapter(g){ let slow=0,fast=0,sum=0,n=-12,A0=0,none=0,keep=1,hold=0,top=1,up=0,tt=0; const fresh=()=>{ slow=fast=sum=0; n=-12; };
  return dt=>{ if(!g.auto||g.mode!=='play'||dt>.2)return; tt+=dt; if(++n>0)sum+=dt; slow=slow*.97+(dt>1/43?1:0)*.03; fast=fast*.995+(dt<1/56?1:0)*.005; if((hold-=dt)>0)return;
    if(slow>.6&&n>24){ const av=sum/n; if(up){ top=g.rs*.96; up=0; tt=0; } if(A0&&av>A0*.94){ if(++none>=3){ g.rs=keep; g.shN=2; g.resize(); hold=300; none=0; A0=0; fresh(); return; } } else { none=0; keep=g.rs; }
      A0=av; fresh(); if(g.rs>.55){ g.rs*=.87; g.resize(); } else if((g.shN||2)<4)g.shN=4; else { hold=30; A0=0; none=0; } }
    else if(fast>.97&&g.rs<1&&g.rs0!==1){ if(tt>150){ top=1; tt=0; } const r=Math.min(1,g.rs*1.06); if(r>top){ fast=.5; return; } g.rs=r; up=1; A0=0; none=0; fresh(); g.resize(); } }; }
