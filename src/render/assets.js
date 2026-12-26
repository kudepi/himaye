import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import {clone as skClone} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {mat,setTextures} from './materials.js'; import {at} from '../files.js';
export const SURF='cobble flag leaf moss rock handstone redmud purplesoil wall brick ochre plaster planks beam bark shingle velvet cloth quilt iron brass copper bone wax skin goblin toad capblue capred gill stem straw porcelain hair paper carpet tapestry stained wing water'.split(' ');
export const SPR='s_glow s_star s_smoke s_flame s_slash s_ward s_moon c_grass c_reed c_twig c_leaf'.split(' ');
export const A={tex:{},props:{},chars:{}};
const tl=new THREE.TextureLoader(), gl=new GLTFLoader(); gl.setMeshoptDecoder(MeshoptDecoder);
export const loadTex=(n,o={})=>new Promise((ok,no)=>tl.load(at(`assets/tex/${n}.webp`),t=>{ if(o.wrap!==false)t.wrapS=t.wrapT=THREE.RepeatWrapping; t.colorSpace=o.linear?THREE.NoColorSpace:THREE.SRGBColorSpace; t.anisotropy=o.aniso??4; t.name=n; A.tex[n]=t; ok(t);},undefined,()=>no(new Error('texture '+n))));
export const loadGLB=u=>new Promise((ok,no)=>gl.load(at(u),ok,undefined,e=>no(new Error('model '+u))));
import {MeshoptSimplifier} from 'meshoptimizer/simplifier';
export async function loadCore(onp=()=>{}){ let n=0; const all=[MeshoptSimplifier.ready.catch(()=>{}),...SURF.map(t=>loadTex(t,{linear:t==='water'})),...SPR.map(t=>loadTex(t,{wrap:false,aniso:1})),
    loadGLB('assets/models/props.glb').then(g=>{ for(const c of [...g.scene.children]) registerProp(c); }),
    loadGLB('assets/models/chars.glb').then(g=>{ for(const c of [...g.scene.children]) A.chars[c.name]=c; })];
  all.forEach(p=>p.then(()=>onp(++n/all.length))); await Promise.all(all); setTextures(A.tex); }
export function registerProp(node){ const parts=[]; node.updateMatrixWorld(true); node.traverse(m=>{ if(m.isMesh){ let g=m.geometry; g=dequant(g,m.matrixWorld); parts.push({mat:m.material.name.split('.')[0],geo:g}); } }); A.props[node.name]=parts; }
function dequant(g,M){ const o=new THREE.BufferGeometry(); for(const [k,n] of [['position',3],['normal',3],['uv',2],['color',4]]){ const a=g.attributes[k]; if(!a){ if(k==='color'){const f=new Float32Array(g.attributes.position.count*4).fill(1); o.setAttribute(k,new THREE.BufferAttribute(f,4));} continue;} const f=new Float32Array(a.count*n); for(let i=0;i<a.count;i++)for(let j=0;j<n;j++)f[i*n+j]=j<a.itemSize?a.getComponent(i,j):1; o.setAttribute(k,new THREE.BufferAttribute(f,n)); } o.setIndex(new THREE.BufferAttribute(new Uint32Array(g.index.array),1)); o.applyMatrix4(M); return o; }
/** movable copy of a prop with dynamic lighting */
export function propMesh(name,o={}){ const G=new THREE.Group(); G.name=name; const ps=A.props[name]; if(!ps)throw new Error('no prop '+name); for(const p of ps){ const m=new THREE.Mesh(p.geo,mat(p.mat,{side:o.side,...(o.mat||{})})); m.castShadow=o.shadow!==false&&!/^(eye|glow|win|lava|jar)/.test(p.mat); m.receiveShadow=true; m.name=p.mat; G.add(m);} return G; }
/** one of Tuppence's hats on its own, for hanging up */
export function hatMesh(id){ const G=new THREE.Group(); A.chars.tuppence.updateMatrixWorld(true); A.chars.tuppence.traverse(n=>{ if(n.name.replace(/_\d+$/,'')!=='x_'+id)return; n.traverse(m=>{ if(m.isMesh){ const q=new THREE.Mesh(m.geometry,mat(m.material.name.split('.')[0],{rimK:1.6})),k=m.skeleton,i=k.bones.findIndex(b=>/^head/.test(b.name)); q.castShadow=false; q.applyMatrix4(new THREE.Matrix4().multiplyMatrices(k.bones[i].matrixWorld,k.boneInverses[i])); q.position.y-=1.04; G.add(q); } }); }); return G; }
export function charClone(name,o={}){ const src=A.chars[name]; if(!src)throw new Error('no char '+name); const c=skClone(src); const mats=[]; c.traverse(m=>{ if(m.isMesh){ const n=m.material.name.split('.')[0]; const mm=mat(n,{unique:true,rimK:1.9,side:/velvet|quilt|cloth|straw|hair|wing/.test(n)?THREE.DoubleSide:THREE.FrontSide}); if(o.color&&!/^eye/.test(n))mm.color?.set(o.color); m.material=mm; mats.push(mm); m.castShadow=!/^eye/.test(n); m.receiveShadow=false; m.frustumCulled=false; } }); const T=[]; c.traverse(m=>{ if(m.isMesh)T.push(m); }); const mx=Math.max(...T.map(m=>m.geometry.index?.count||0)); for(const m of T)if((m.geometry.index?.count||0)<mx*.16)m.castShadow=false; c.userData.mats=mats; return c; }
