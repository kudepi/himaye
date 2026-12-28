import {build} from 'esbuild'; import fs from 'fs'; import path from 'path'; import {createHash} from 'crypto'; import {pack} from './lang.mjs';
const dev=process.argv.includes('--dev'),out='dist'; if(!dev)fs.rmSync(out,{recursive:true,force:true}); fs.mkdirSync(out,{recursive:true});
pack();
// a fingerprint for every file in assets/
const files={}; const walk=d=>{ for(const f of fs.readdirSync(d,{withFileTypes:true})){ const p=d+'/'+f.name; if(f.isDirectory())walk(p); else files[p]=createHash('sha1').update(fs.readFileSync(p)).digest('hex').slice(0,8); } }; walk('assets');
const at=p=>files[p]?`${p}?h=${files[p]}`:p, stamp=s=>s.replace(/assets\/[\w./-]+\.\w+/g,at);
await build({entryPoints:['src/main.js'],bundle:true,format:'esm',minify:!dev,sourcemap:dev?'inline':false,outfile:out+'/game.js',target:'es2020',logLevel:'warning',legalComments:'none',define:{__FILES__:JSON.stringify(files)}});
for(const f of ['manifest.webmanifest','LICENSE-ASSETS.md'])if(fs.existsSync(f))fs.copyFileSync(f,path.join(out,f)); fs.cpSync('assets',out+'/assets',{recursive:true}); fs.writeFileSync(out+'/.nojekyll','');
const css=stamp(fs.readFileSync('style.css','utf8')),js=fs.readFileSync(out+'/game.js'); fs.writeFileSync(out+'/style.css',css);
const v=createHash('sha1').update(js).update(css).digest('hex').slice(0,10); fs.writeFileSync(out+'/index.html',fs.readFileSync('index.html','utf8').replace(/href="(assets\/ui\/icon\.png)"/g,(_,p)=>`href="${at(p)}"`).replace('src="game.js"',`src="game.js?v=${v}"`).replace('href="style.css"',`href="style.css?v=${v}"`));
fs.writeFileSync(out+'/sw.js',fs.readFileSync('src/sw.js','utf8').replace('__KEEP__',JSON.stringify(Object.keys(files).filter(p=>!p.startsWith('assets/music/')).map(at))));
console.log('built',(js.length/1024|0)+'KB',v);
