/* Chorvam service worker: ilova internetsiz ham ochiladi */
const V='chorvam-641143ce5b',F=["./", "index.html", "manifest.json", "apple-touch-icon-v2.png", "icon-192.png", "icon-512.png", "fonts/onest.css", "fonts/onest-gNMKW3F-SZuj7xmR-HYoEoeyxMI.woff2", "fonts/onest-gNMKW3F-SZuj7xmS-HYoEoeyxMI.woff2", "fonts/onest-gNMKW3F-SZuj7xmb-HYoEoeyxMI.woff2", "fonts/onest-gNMKW3F-SZuj7xmf-HYoEoey.woff2", "img/p-9646a1b51a.jpg", "img/p-a35d1cd751.jpg", "img/p-d09fa47b78.jpg"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}).catch(()=>caches.match(r).then(m=>m||caches.match('index.html'))));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res})))});
