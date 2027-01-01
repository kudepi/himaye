import * as THREE from 'three';
import {A,SURF,SPR,loadTex,loadGLB,registerProp,charClone,propMesh} from './render/assets.js';
import {setTextures,mat,U} from './render/materials.js';
const q=new URLSearchParams(location.search);
(async()=>{
  const W=innerWidth,H=innerHeight,r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); r.setSize(W,H); document.body.appendChild(r.domElement); r.shadowMap.enabled=true; r.shadowMap.type=THREE.PCFShadowMap;
  await Promise.all([...SURF.map(t=>loadTex(t,{linear:t==='water'})),...SPR.map(t=>loadTex(t,{wrap:false}))]); setTextures(A.tex);
  const names=(q.get('n')||'latch').split(','); const isProp=q.has('p');
  if(isProp){ const g=await loadGLB('assets/models/props.glb').catch(()=>null); if(g) for(const c of [...g.scene.children]) registerProp(c); }
  else for(const c of [...(await loadGLB('assets/models/chars.glb')).scene.children]) A.chars[c.name]=c;
  if(/snow/.test(q.get('pack')||'')){ await Promise.all(['snow','ice','fort','knit','fir'].map(t=>loadTex(t))); setTextures(A.tex); } for(const k of (q.get('pack')||'').split(',').filter(Boolean)){ const g=await loadGLB('assets/models/'+k+'.glb'); for(const c of [...g.scene.children]){ let sk=0; c.traverse(m=>{ if(m.isSkinnedMesh)sk=1; }); if(sk)A.chars[c.name]=c; else registerProp(c); } }
  const s=new THREE.Scene(); s.background=new THREE.Color(0x0a0824); U.uFogK.value=.0; const cam=new THREE.PerspectiveCamera(+(q.get('fov')||30),W/H,.05,400);
  const sp=+(q.get('sp')||2), h=+(q.get('h')||2.6); const n=names.length;
  names.forEach((nm,i)=>{ let o; if(isProp&&nm.includes('+')){ o=new THREE.Group(); for(const k of nm.split('+'))o.add(propMesh(k)); } else if(isProp&&A.props[nm])o=propMesh(nm); else { const [ch,...xs]=nm.split(':'),X=xs.length?xs:(q.get('x')||'').split(','); o=charClone(ch); o.traverse(m=>{ if(/^x_/.test(m.name)&&!X.includes(m.name.replace(/_\d+$/,'')))m.visible=false; }); } o.position.x=(i-(n-1)/2)*sp; o.rotation.y=+(q.get('ry')||0.35); o.position.y=+(q.get('y')||0); s.add(o); });
  const g=new THREE.Mesh(new THREE.PlaneGeometry(200,200,1,1),mat(q.get('g')||'cobble',{vc:false,unique:true})); g.rotation.x=-Math.PI/2; const uv=g.geometry.attributes.uv; for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*80,uv.getY(i)*80); g.receiveShadow=true; s.add(g);
  s.add(new THREE.HemisphereLight(0x4a5cff,0x140a30,1.5)); const d=new THREE.DirectionalLight(0x8ea2ff,2.6); d.position.set(-6,12,6).multiplyScalar(h/2); d.castShadow=true; d.shadow.mapSize.set(2048,2048); const e=Math.max(n*sp,h*1.6)*.7; Object.assign(d.shadow.camera,{left:-e,right:e,top:e,bottom:-e,far:h*60}); d.shadow.bias=-.0015; s.add(d);
  const p=new THREE.PointLight(0xff8a2a,30*(h/2.6)**2,0,2); p.position.set(n*sp*.5+.2,h*.45,h*.8); s.add(p); const p2=new THREE.PointLight(0xa040ff,14*(h/2.6)**2,0,2); p2.position.set(-n*sp*.5-.4,h*.5,-h*.4); s.add(p2);
  const dist=Math.max(h/2/Math.tan(cam.fov*Math.PI/360),(n*sp/2)/Math.tan(cam.fov*Math.PI/360)/cam.aspect)*1.12; const el=+(q.get('el')||.18); cam.position.set(0,h*.5+dist*Math.sin(el),dist*Math.cos(el)); cam.lookAt(0,h*.47,0);
  r.render(s,cam); console.log('tris',r.info.render.triangles,'calls',r.info.render.calls); window.READY=true;
})().catch(e=>{console.error(e);window.READY='err '+e.message;});
