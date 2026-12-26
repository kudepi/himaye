import {build} from 'esbuild'; import fs from 'fs'; import path from 'path';
const dev=process.argv.includes('--dev'),out='dist'; if(!dev)fs.rmSync(out,{recursive:true,force:true}); fs.mkdirSync(out,{recursive:true});
await build({entryPoints:['src/main.js'],bundle:true,format:'esm',minify:!dev,sourcemap:dev?'inline':false,outfile:out+'/game.js',target:'es2020',logLevel:'warning',legalComments:'none'});
for(const f of ['index.html','style.css','manifest.webmanifest','LICENSE-ASSETS.md'])if(fs.existsSync(f))fs.copyFileSync(f,path.join(out,f)); fs.cpSync('assets',out+'/assets',{recursive:true}); fs.writeFileSync(out+'/.nojekyll','');
const v=Date.now().toString(36); const h=fs.readFileSync(out+'/index.html','utf8').replace('src="game.js"',`src="game.js?v=${v}"`).replace('href="style.css"',`href="style.css?v=${v}"`); fs.writeFileSync(out+'/index.html',h);
console.log('built',(fs.statSync(out+'/game.js').size/1024|0)+'KB');
