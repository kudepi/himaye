import * as THREE from 'three';
// One shared set of uniforms; levels write into it, every surface reads it.
export const U = {
  uTime:{value:0}, uFogCol:{value:new THREE.Color(0x0a0830)}, uFogK:{value:0.02}, uFogH:{value:new THREE.Vector3(-1,6,0)}, // y0, falloff, amount
  uFogLow:{value:new THREE.Color(0x2030a0)}, uRim:{value:new THREE.Color(0x3a4cff)}, uSkyS:{value:new THREE.Color(0x6a7cff)}, uGrade:{value:new THREE.Vector4(1.18,1.22,.012,1)}, // contrast,sat,black,exposure
  uFill:{value:new THREE.Color(0x202848)}, uWind:{value:1}, uCaus:{value:new THREE.Vector4(0,.3,1,0)}, uCausC:{value:new THREE.Color(0x9ff0ff)}, uLampP:{value:new THREE.Vector3()}, uFade:{value:0},
  uSnw:{value:new THREE.Vector4(0,.4,.8,0)} /* how much has settled, from which slope, to which, on people */, uTr:{value:null}, uTrK:{value:new THREE.Vector4(0,0,1/36,0)} /* what has been trodden in it: a window that goes along with you */, uSpk:{value:0}, uSoft:{value:0} /* highlights roll off instead of burning out */
};
export const ENC=`gl_FragColor.rgb=mix(gl_FragColor.rgb*12.92,1.055*pow(max(gl_FragColor.rgb,vec3(0.)),vec3(.41666))-.055,step(vec3(.0031308),gl_FragColor.rgb));`;
export const FOG_PARS=`uniform vec3 uFogCol,uFogLow,uFogH;uniform float uFogK;uniform vec4 uGrade;
vec3 himFog(vec3 c,vec3 w,vec3 cam){float d=length(w-cam);float f=1.-exp(-pow(d*uFogK,1.6));float h=clamp(1.-(w.y-uFogH.x)/uFogH.y,0.,1.);float lf=uFogH.z*h*h*(1.-exp(-d*.045));c=mix(c,uFogLow,clamp(lf,0.,.92));return mix(c,uFogCol,f);}
vec3 himGrade(vec3 c){c*=uGrade.w;float l=dot(c,vec3(.25,.6,.15));c=max(vec3(0.),mix(vec3(l),c,uGrade.y));c=c/(1.+max(max(c.r,c.g),c.b)*.22);c=max(vec3(0.),c-uGrade.z);c=pow(c,vec3(uGrade.x))*1.12;return c;}`;
const DEF={ // tex, shininess, specular strength, bump, rim, extra
  velvet:[20,.34,.75,1.0],cloth:[12,.16,1.0,.55],quilt:[14,.2,1.2,.6],skin:[34,.6,1.0,.7],goblin:[40,.85,1.2,.8],toad:[46,1.0,1.4,.8],bone:[52,1.1,1.1,.8],wax:[60,.95,.7,.9],hair:[22,.6,1.4,.7],
  iron:[70,2.0,1.0,1.2],brass:[64,2.0,.9,1.0],copper:[64,2.0,.9,1.0],porcelain:[90,1.4,.5,1.0],wing:[18,.4,.8,.9],straw:[16,.35,1.4,.5],paper:[8,.05,.5,.3],
  capblue:[36,1.0,1.4,1.1],capred:[44,1.1,1.5,.8],gill:[20,.5,1.2,.9],stem:[24,.6,1.5,.8],bark:[22,.6,1.9,.7],beam:[20,.4,1.4,.5],planks:[26,.6,1.6,.7],shingle:[24,.6,1.5,.7],plaster:[10,.12,.9,.35],
  wall:[24,.55,1.7,.6],brick:[18,.4,1.5,.5],ochre:[20,.45,1.6,.5],flag:[34,.8,1.4,.8],rock:[26,.7,1.9,.8],handstone:[24,.8,2.0,.9],cobble:[34,.8,1.8,.7],moss:[16,.35,1.6,.5],leaf:[18,.4,1.3,.4],redmud:[40,1.0,1.5,.8],purplesoil:[24,.5,1.6,.6],
  carpet:[8,.08,.9,.3],tapestry:[8,.1,.8,.3],stained:[60,.6,.3,.3],
  /* only fetched where it snows; they have to stay at the end */ snow:[22,.3,.9,.75],ice:[96,2.4,1.0,1.5],fort:[28,.8,1.7,.85],knit:[8,.05,1.2,.45],fir:[18,.4,1.3,.5],wallpaper:[8,.05,.7,.3]
};
export const COLD=['snow','ice','fort','knit','fir','wallpaper'];
const EMIS={capblue:.5,gill:.28,stained:.9,ice:.09}; const ARR=Object.keys(DEF);
const EYES={eye_amber:0xffb02e,eye_orange:0xff8a1e,eye_blue:0x5cb8ff,eye_red:0xff2a1a,eye_violet:0xb060ff,eye_green:0x5cff7a,eye_white:0xf4efe6,eye_dark:0x05040a,glow_amber:0xffa83a,glow_violet:0xa050ff,glow_blue:0x3a7cff,glow_green:0x54ff70,glow_red:0xff3018,glow_pink:0xff4fa8,win_amber:0xffa030,win_red:0xff3a14,win_ice:0x2a4cb0,win_dawn:0xffc890,glow_moon:0xe2eaff,glow_ice:0x8fdcff,glow_sun:0xffd25a,glow_white:0xfff2d8,glow_petal:0xffffff};
let TEX={}; export function setTextures(t){TEX=t;}
export const tex=n=>TEX[n];
function patch(m,p){
  const {arr=null,lin=null,bump=1.4,rim=.7,baked=false,sway=0,emis=0,lightmap=null,splat=null,fxed=false,skySpec=.5}=p;
  m.userData.p=p; const fx=m.userData.uFx={value:new THREE.Vector4(0,0,0,0)}; const uB={value:bump},uR={value:rim},uE={value:emis},uSS={value:skySpec};
  m.onBeforeCompile=s=>{
    Object.assign(s.uniforms,U,{uFx:fx,uBump:uB,uRimA:uR,uEm:uE,uSkySp:uSS}); if(lightmap)Object.assign(s.uniforms,lightmap); if(splat)Object.assign(s.uniforms,splat); if(p.far)s.uniforms.uFogK={value:p.far}; if(arr)Object.assign(s.uniforms,arr); if(lin)s.uniforms.uLin={value:new THREE.Vector3(...lin)};
    s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
      varying vec3 vWP;${arr?'varying vec3 vUL;':''}uniform float uTime,uWind;${baked?'attribute vec4 baked;varying vec4 vBk;':''}${splat?'attribute vec4 spl;varying vec4 vSpl;':''}`)
    .replace('#include <begin_vertex>',`#include <begin_vertex>
      ${baked?'vBk=vec4(baked.xyz*4.,baked.w*255.);':''}${arr?'vUL=vec3(uv,color.a*255.);':''}${splat?'vSpl=spl;':''}
      ${sway?`{float sw=sin(uTime*1.3+position.x*.35+position.z*.27)+.5*sin(uTime*2.9+position.x*1.1);transformed.x+=sw*${sway.toFixed(3)}*uWind*color.a;transformed.z+=sw*${(sway*.6).toFixed(3)}*uWind*color.a;}`:''}`)
    .replace('#include <project_vertex>',`#include <project_vertex>
      {vec4 q=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      q=instanceMatrix*q;
      #endif
      vWP=(modelMatrix*q).xyz;}`);
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
      varying vec3 vWP;${lin?'uniform vec3 uLin;':''}${arr?`uniform float uTime;varying vec3 vUL;uniform mediump sampler2DArray uArr;uniform vec4 uPA[${ARR.length}],uPB[${ARR.length}];vec4 pa,pb;
#define uBump pa.x
#define uRimA pa.y
#define uSkySp pa.w
#define uEm pb.y
`:'uniform float uTime,uBump,uRimA,uEm,uSkySp;'}uniform vec3 uRim,uSkyS,uFill,uCausC;uniform vec4 uFx,uCaus;float hgt=0.,bF=1.;vec2 dH=vec2(0.);${baked?'varying vec4 vBk;':''}uniform vec4 uSnw;uniform float uSpk,uSoft;float snC=0.;${splat?'uniform sampler2D uTr;uniform vec4 uTrK;':''}
      float glint(vec3 w,vec3 c){vec3 d=c-w;float l=length(d);vec2 q=w.xz*30.+w.y*17.;vec2 g=floor(q),f=fract(q)-.5;float h=fract(sin(dot(mod(g,289.),vec2(12.9898,78.233)))*43758.5453);float t=fract(h*57.31+dot(d/l,vec3(2.7,1.9,3.3)));return step(.962,h)*smoothstep(.72,1.,1.-abs(t*2.-1.))*smoothstep(.42,.1,length(f))*smoothstep(15.,3.,l);}
      ${lightmap?'uniform sampler2D uLM;uniform vec4 uLMr;':''}${splat?'varying vec4 vSpl;uniform sampler2D uT1,uT2;uniform vec3 uTs;':''}
      ${FOG_PARS}
      vec3 bumpN(vec3 p,vec3 n,vec2 dh,float fd){vec3 sx=dFdx(p),sy=dFdy(p);vec3 r1=cross(sy,n),r2=cross(n,sx);float det=dot(sx,r1)*fd;vec3 g=sign(det)*(dh.x*r1+dh.y*r2);return normalize(abs(det)*n-g);}`)
    .replace('#include <map_fragment>',arr?`{int li=int(vUL.z+.5);pa=uPA[li];pb=uPB[li];}
      vec4 tx=texture(uArr,vUL);diffuseColor.rgb*=tx.rgb;hgt=tx.a;{vec2 ux=dFdx(vUL.xy),uy=dFdy(vUL.xy);float tx_=length(ux)*512.,ty_=length(uy)*512.;float kx=max(1.,1.7/max(tx_,.002)),ky=max(1.,1.7/max(ty_,.002));dH=vec2((texture(uArr,vec3(vUL.xy+ux*kx,vUL.z)).a-hgt)/kx,(texture(uArr,vec3(vUL.xy+uy*ky,vUL.z)).a-hgt)/ky);float tp=max(tx_,ty_);bF=1./(1.+tp*tp*2.);}`:splat?`
      vec2 uvA=vWP.xz*uTs.x,uvB=vWP.xz*uTs.y,uvC=vWP.xz*uTs.z;vec4 a=texture2D(map,uvA),b=texture2D(uT1,uvB),c=texture2D(uT2,uvC);
      vec3 w=vSpl.xyz+vec3(a.a,b.a,c.a)*.55*step(.02,vSpl.xyz);float mx=max(w.x,max(w.y,w.z))-.18;w=max(w-mx,0.);w/=w.x+w.y+w.z;
      vec4 tx=a*w.x+b*w.y+c*w.z;diffuseColor.rgb*=tx.rgb;hgt=tx.a;
      vec2 ex=dFdx(vWP.xz),ey=dFdy(vWP.xz);float lx=length(ex)*512.*uTs.x,ly=length(ey)*512.*uTs.x;float kx=max(1.,1.7/max(lx,.002)),ky=max(1.,1.7/max(ly,.002));ex*=kx;ey*=ky;
      dH=vec2((texture2D(map,uvA+ex*uTs.x).a*w.x+texture2D(uT1,uvB+ex*uTs.y).a*w.y+texture2D(uT2,uvC+ex*uTs.z).a*w.z-hgt)/kx,(texture2D(map,uvA+ey*uTs.x).a*w.x+texture2D(uT1,uvB+ey*uTs.y).a*w.y+texture2D(uT2,uvC+ey*uTs.z).a*w.z-hgt)/ky);{float tp=max(lx,ly);bF=1./(1.+tp*tp*2.);}`:`
      #ifdef USE_MAP
      vec4 tx=texture2D(map,vMapUv);diffuseColor.rgb*=tx.rgb;hgt=tx.a;{vec2 ux=dFdx(vMapUv),uy=dFdy(vMapUv);float tx_=length(ux)*512.,ty_=length(uy)*512.;float kx=max(1.,1.7/max(tx_,.002)),ky=max(1.,1.7/max(ty_,.002));dH=vec2((texture2D(map,vMapUv+ux*kx).a-hgt)/kx,(texture2D(map,vMapUv+uy*ky).a-hgt)/ky);float tp=max(tx_,ty_);bF=1./(1.+tp*tp*2.);}
      #endif`)
    .replace('#include <color_fragment>',`#include <color_fragment>${lin?'\n      if(!gl_FrontFacing)diffuseColor.rgb*=uLin;':''}`)
    .replace('#include <normal_fragment_maps>',`vec3 gN=normal;normal=bumpN(-vViewPosition,normal,dH*uBump*.085*bF,faceDirection);
      ${arr?`if(uSnw.x>.001){ /* it lies on whatever is flat enough, and it banks up against the foot of things */ float al=step(127.5,vBk.w),sk=(vBk.w-al*128.)/127.;vec4 sn=texture(uArr,vec3(vWP.xz*.31+vWP.y*.11,${ARR.indexOf('snow')}.));float nu=dot(gN,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz)),w=(sn.a-.62)*.5+(hgt-.6)*.3;snC=smoothstep(uSnw.y,uSnw.z,nu+w)*al;snC=max(snC,smoothstep(.36,.62,sk+w*.8+nu*.12));snC*=uSnw.x;float ao=.45+.55*vColorA();diffuseColor.rgb=mix(diffuseColor.rgb,sn.rgb*ao,snC);normal=normalize(mix(normal,gN,snC*.85));}`:!splat&&!baked?`if(uSnw.w>.001){float nu=dot(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz));snC=smoothstep(.62,.95,nu+(hgt-.6)*.5)*uSnw.w;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.8,.86,1.),snC);}`:''}
      ${splat?`if(uTrK.w>.001){vec2 q=vWP.xz*uTrK.z;float e=1./1024.;vec2 t0=texture2D(uTr,q).rg;float hx=dot(texture2D(uTr,q+vec2(e,0.)).rg,vec2(-1.,.55))-dot(texture2D(uTr,q-vec2(e,0.)).rg,vec2(-1.,.55)),hz=dot(texture2D(uTr,q+vec2(0.,e)).rg,vec2(-1.,.55))-dot(texture2D(uTr,q-vec2(0.,e)).rg,vec2(-1.,.55));float fd=smoothstep(17.,13.,max(abs(vWP.x-uTrK.x),abs(vWP.z-uTrK.y)))*uTrK.w;diffuseColor.rgb*=mix(vec3(1.),vec3(.56,.62,.8),t0.r*fd)*(1.+.12*t0.g*fd);vec3 nw=normalize((vec4(normal,0.)*viewMatrix).xyz);nw=normalize(nw+vec3(-hx,0.,-hz)*2.3*fd);normal=normalize((viewMatrix*vec4(nw,0.)).xyz);}`:''}`)
    .replace('#include <lights_phong_fragment>',arr?'#include <lights_phong_fragment>\nmaterial.specularShininess=pa.z;material.specularColor=vec3(pb.x)*(1.-.7*snC);':splat?'#include <lights_phong_fragment>\n/* snow does not shine, it glitters */ float snK=uSpk>.001?1.-.8*(1.-vSpl.z*.8):1.;material.specularColor*=snK;':'#include <lights_phong_fragment>')
    .replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
      vec3 bk=vec3(0.);{vec3 V=normalize(vViewPosition);float nv=clamp(dot(normal,V),0.,1.);
      ${baked?'bk=vBk.xyz;':''}${lightmap?'{vec2 lu=(vWP.xz-uLMr.xy)/uLMr.zw;vec3 lm=texture2D(uLM,lu).rgb;bk+=lm*lm*3.7;}':''}
      if(uSpk>.001){ /* snow gives back nearly all of it, so a lamp keeps its colour here and does not simply go white */ float bm=max(bk.r,max(bk.g,bk.b));bk*=.82*(1.-exp(-bm/.82))/max(bm,.0001);}
      reflectedLight.indirectDiffuse+=bk*diffuseColor.rgb;${baked||lightmap?'':'reflectedLight.indirectDiffuse+=uFill*(.25+.75*nv)*diffuseColor.rgb*1.6+uFill*.045*(.3+nv);'}
      vec3 up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);vec3 R=reflect(-V,normal);float h2=smoothstep(.45,.95,hgt)*(.3+.7*bF);
      float ss=pow(max(dot(R,up),0.),5.)*h2;reflectedLight.directSpecular+=uSkyS*ss*uSkySp*specularStrength*(.35+.65*vColorA())${splat?'*(.35+.65*snK)':''};
      reflectedLight.directSpecular+=bk*pow(1.-nv,2.)*h2*.45*uSkySp;
      reflectedLight.indirectDiffuse+=uRim*pow(1.-nv,2.6)*uRimA*(.35+.65*hgt)*(.3+.7*vColorA())*(.25+diffuseColor.rgb);}
      if(uSoft>.01){vec3 so=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse+reflectedLight.directSpecular;float sm=max(so.r,max(so.g,so.b));float sn=uSoft*.58;if(sm>sn){float sk=(sn+(uSoft-sn)*(1.-exp(-(sm-sn)/.5)))/sm;reflectedLight.directDiffuse*=sk;reflectedLight.indirectDiffuse*=sk;reflectedLight.directSpecular*=sk;}}
      totalEmissiveRadiance+=diffuseColor.rgb*uEm*(1.-snC);${arr||splat?`if(uSpk>.001){float gk=glint(vWP,cameraPosition)*uSpk*${arr?`max(snC,step(abs(vUL.z-${ARR.indexOf('snow')}.),.4))`:'(1.-vSpl.z*.8)'};totalEmissiveRadiance+=gk*(uSkyS*.9+bk*1.6+.25);}`:''}
      if(uCaus.x>.001){ /* the net of light on the bottom of a swimming bath */ vec2 cq=mod((vWP.xz+vWP.y*vec2(.35,.21))*uCaus.y,6.28318)-250.;vec2 ci=cq;float cc=1.;for(int n=0;n<3;n++){float ct=uTime*uCaus.z*(1.-(3.5/float(n+1)));ci=cq+vec2(cos(ct-ci.x)+sin(ct+ci.y),sin(ct-ci.y)+cos(ct+ci.x));cc+=1./length(vec2(cq.x/(sin(ci.x+ct)*200.),cq.y/(cos(ci.y+ct)*200.)));}cc=1.17-pow(cc/3.,1.4);float ck=min(1.6,pow(abs(cc),8.));float cu=dot(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz));reflectedLight.directDiffuse+=diffuseColor.rgb*uCausC*ck*uCaus.x*max(0.,cu*.72+.28)*(.35+.65*vColorA())*smoothstep(uCaus.w-14.,uCaus.w+6.,vWP.y);}`)
    .replace('void main() {',`float vColorA(){
      #ifdef USE_COLOR
      return clamp(max(vColor.r,max(vColor.g,vColor.b)),0.,1.);
      #else
      return 1.;
      #endif
      }
      void main() {`)
    .replace('#include <opaque_fragment>',`if(uFx.a>.001){ float fxl=dot(outgoingLight,vec3(.35,.5,.15)),fxr=pow(1.-saturate(abs(dot(normal,normalize(vViewPosition)))),1.8); outgoingLight=mix(outgoingLight,uFx.rgb*(.1+min(fxl,.9)*2.1+fxr*1.5),uFx.a); }
      #include <opaque_fragment>`)
    .replace('#include <tonemapping_fragment>',`gl_FragColor.rgb=himGrade(himFog(gl_FragColor.rgb,vWP,cameraPosition));`)
    .replace('#include <fog_fragment>','').replace('#include <colorspace_fragment>',ENC);
    if(sway)s.vertexShader=s.vertexShader; m.userData.shader=s;
  };
  m.customProgramCacheKey=()=>[baked,sway,!!lightmap,!!splat,!!lin,!!arr].join('|');
  return m;
}
// ---- everything standing still draws from one stack of surfaces, so a whole square of the world is one draw
let arrU=null,arrD=0; export const layerOf=n=>Math.max(0,ARR.indexOf(n));
export function buildStack(r){ const n=TEX.snow&&TEX.ice?ARR.length:ARR.length-COLD.length; if(arrU&&arrD>=n)return; arrD=n; const S=512,data=new Uint8Array(S*S*4*n),cv=document.createElement('canvas'); cv.width=cv.height=S; const x=cv.getContext('2d',{willReadFrequently:true}); ARR.slice(0,n).forEach((k,i)=>{ x.clearRect(0,0,S,S); const t=TEX[k]; if(t){ x.save(); x.translate(0,S); x.scale(1,-1); x.drawImage(t.image,0,0,S,S); x.restore(); } else { x.fillStyle='#fff'; x.fillRect(0,0,S,S); } data.set(x.getImageData(0,0,S,S).data,i*S*S*4); }); const T=new THREE.DataArrayTexture(data,S,S,n); T.format=THREE.RGBAFormat; T.type=THREE.UnsignedByteType; T.colorSpace=THREE.SRGBColorSpace; T.wrapS=T.wrapT=THREE.RepeatWrapping; T.minFilter=THREE.LinearMipmapLinearFilter; T.magFilter=THREE.LinearFilter; T.generateMipmaps=true; T.anisotropy=4; T.flipY=false; T.needsUpdate=true; T.onUpdate=()=>{ T.image.data=null; T.onUpdate=null; }; if(arrU){ arrU.uArr.value.dispose(); arrU.uArr.value=T; return; } arrU={uArr:{value:T},uPA:{value:[]},uPB:{value:[]}}; stackLevel({}); }
export function stackLevel(em){ arrU.uPA.value=ARR.map(n=>{ const d=DEF[n]; return new THREE.Vector4(d[2],d[3],d[0],Math.min(1.1,d[1])); }); arrU.uPB.value=ARR.map(n=>{ const d=DEF[n],q=new THREE.Color(d[1],d[1],d[1]).multiplyScalar(.55); return new THREE.Vector4(q.r,em?.[n]||EMIS[n]||0,0,0); }); }
let wmF=null,wmD=null; export function worldMat(dbl){ if(dbl?wmD:wmF)return dbl?wmD:wmF; const m=new THREE.MeshPhongMaterial({vertexColors:true,shininess:20,specular:0x333333,side:dbl?THREE.DoubleSide:THREE.FrontSide,fog:false}); patch(m,{arr:arrU,baked:true}); if(dbl)wmD=m; else wmF=m; return m; }
export const plainGlow=n=>{ const c=new THREE.Color(EYES[n]); const k=(n==='eye_dark'?1:n.startsWith('win')?1:n==='eye_white'?.55:1.25)/1.25; return [c.r*k,c.g*k,c.b*k]; };
let gmV=null; export function glowV(){ if(gmV)return gmV; gmV=glowMat(0xffffff,1.25,{vc:true}); return gmV; }
const cache=new Map();
/** kind: 'skin' (dynamic), 'static' (baked vertex light) */
export function mat(full,o={}){
  const name=full.split('.')[0]; const key=name+JSON.stringify(o); if(!o.unique&&cache.has(key))return cache.get(key);
  let m;
  if(name.startsWith('lava_')){ m=lavaMat({amber:0xff8a20,violet:0x9a3cff,pink:0xff3f9a,blue:0x2f7cff,green:0x3cff70,gold:0xffc040}[name.slice(5)]||0xff8a20); }
  else if(name==='jar'){ m=glowMat(0x6aa8ff,.55,{add:true,frag:'a=.10+.9*pow(1.-abs(normalize(vN2).z),2.5);'}); }
  else if(name==='glow_petal'){ m=glowMat(0xffffff,1.25,{vc:true}); }
  else if(EYES[name]!==undefined){ m=glowMat(EYES[name],name.startsWith('win')?1.0:name==='eye_white'?.55:1.25); if(name==='eye_dark')m=glowMat(0x07060c,1); }
  else { const d=DEF[name]||[20,.4,1.2,.6];
    m=new THREE.MeshPhongMaterial({map:TEX[name]||null,vertexColors:o.vc!==false,shininess:d[0],specular:new THREE.Color(d[1],d[1],d[1]).multiplyScalar(.55),color:o.color??0xffffff,side:o.side??THREE.FrontSide,fog:false,transparent:!!o.transparent});
    patch(m,{lin:o.lin,far:o.far,bump:(d[2])*(o.bump??1),rim:d[3]*(o.rimK||1),baked:!!o.baked,sway:o.sway||0,emis:o.emis||EMIS[name]||0,skySpec:Math.min(1.1,d[1])}); }
  m.name=name; if(!o.unique)cache.set(key,m); return m;
}
export function terrainMat(t0,t1,t2,scales,lm){ const m=new THREE.MeshPhongMaterial({map:TEX[t0],vertexColors:true,shininess:30,specular:new THREE.Color(.3,.3,.32),fog:false});
  return patch(m,{bump:1.9,rim:.45,lightmap:lm,splat:{uT1:{value:TEX[t1]},uT2:{value:TEX[t2]},uTs:{value:new THREE.Vector3(...scales)}},skySpec:.55}); }
/** unlit colour that still takes fog and grade */
export function glowMat(c,k=1,o={}){ const col=new THREE.Color(c);
  const m=new THREE.ShaderMaterial({uniforms:{...U,uC:{value:col},uK:{value:k},uFx:{value:new THREE.Vector4()},...(o.map?{uM:{value:o.map}}:{})},transparent:!!o.add||!!o.transparent,depthWrite:!o.add&&!o.transparent,blending:o.add?THREE.AdditiveBlending:THREE.NormalBlending,side:o.side??THREE.FrontSide,
    vertexColors:!!o.vc,vertexShader:`#include <common>
${o.vc?'varying vec3 vCo;':''}
#include <skinning_pars_vertex>
varying vec3 vWP,vLP;varying vec2 vU;varying vec3 vN2;void main(){vU=uv;vLP=position;${o.vc?'vCo=color.rgb;':''}
#include <beginnormal_vertex>
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <defaultnormal_vertex>
vN2=transformedNormal;
#include <begin_vertex>
#include <skinning_vertex>
vec4 q=vec4(transformed,1.);
#ifdef USE_INSTANCING
q=instanceMatrix*q;
#endif
vWP=(modelMatrix*q).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(vWP,1.);}`,
    fragmentShader:`${o.vc?'varying vec3 vCo;':''}varying vec3 vWP,vLP;varying vec2 vU;varying vec3 vN2;uniform vec3 uC;uniform float uK,uTime;uniform vec4 uFx;${o.map?'uniform sampler2D uM;':''}${FOG_PARS}
void main(){vec3 c=uC*uK${o.vc?'*vCo':''};float a=1.;${o.map?'vec4 t=texture2D(uM,vU);c*=t.rgb;a=t.a;':''}${o.frag||''}
${o.add?'float d=length(vWP-cameraPosition);a*=exp(-pow(d*uFogK*.6,1.6));':'c=himFog(c,vWP,cameraPosition);'}
gl_FragColor=vec4(himGrade(c),a);${ENC}
}`});
  m.userData.uFx=m.uniforms.uFx; return m; }
/** glass with a lit lump of tallow swimming in it */
export function lavaMat(c){ return glowMat(c,1,{frag:`vec3 q=vLP;float t=uTime;float n=sin(q.y*30.-t*.8+1.5*sin(q.x*16.+t*.43)+1.3*sin(q.z*18.-t*.37))+.62*sin(q.y*13.+t*.55+q.x*14.-q.z*9.)+.3*sin(q.y*41.-t*1.3+q.z*23.);float b=smoothstep(.12,.42,n),h=smoothstep(.5,1.7,n),e=b*(1.-smoothstep(.42,.95,n));vec3 li=uC*(.2+.12*sin(q.y*9.+t*.3)),wx=mix(uC*1.15,vec3(1.,.95,.84),.06+.5*h)*.92;c=mix(li,wx,b)+uC*e*.35;c*=1.+.8*pow(1.-abs(normalize(vN2).z),2.);`}); }
export {patch};
