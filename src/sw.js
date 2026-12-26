// Keeps a copy of the game on the device, so it opens quickly and works on a train. Fingerprinted files never change; pages are always asked for first.
const KEEP=new Set(__KEEP__),C='himaye';
const key=u=>u.pathname.slice(new URL(self.registration.scope).pathname.length)+u.search;
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{ const c=await caches.open(C); for(const r of await c.keys()){ const u=new URL(r.url); if(u.searchParams.has('h')&&!KEEP.has(key(u)))await c.delete(r); } await self.clients.claim(); })()));
self.addEventListener('fetch',e=>{ const r=e.request,u=new URL(r.url); if(r.method!=='GET'||u.origin!==location.origin||r.headers.has('range')||u.pathname.includes('/music/'))return;
  if(u.searchParams.has('h'))return e.respondWith((async()=>{ const c=await caches.open(C),hit=await c.match(r); if(hit)return hit; const a=await fetch(r); if(a.ok)c.put(r,a.clone()); return a; })());
  if(r.mode==='navigate'||/\.(js|css|webmanifest|png)$/.test(u.pathname))e.respondWith((async()=>{ const c=await caches.open(C),k=u.origin+u.pathname; try{ const a=await fetch(r); if(a.ok)c.put(k,a.clone()); return a; }catch(x){ const hit=await c.match(k); if(hit)return hit; throw x; } })()); });
self.addEventListener('message',e=>{ if(e.data?.fill)e.waitUntil((async()=>{ const c=await caches.open(C); for(const p of e.data.fill){ const u=new URL(p,self.registration.scope).href; if(!await c.match(u))try{ const a=await fetch(u); if(a.ok)await c.put(u,a); }catch{} } })()); });
