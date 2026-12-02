"""After build.py: local fonts, photos as files, service worker (offline).
usage: python3 tools/site_extras.py <repo dir>"""
import sys, os, re, base64, hashlib, json
out = sys.argv[1]
os.makedirs(f'{out}/img', exist_ok=True)
GF = re.compile(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*<link href="https://fonts.googleapis.com/css2\?family=Onest[^"]*" rel="stylesheet">')
URI = re.compile(r'data:image/(jpeg|png|webp);base64,([A-Za-z0-9+/=]{4000,})')
assets = set()

def extract(h, prefix):
    def sub(m):
        raw = base64.b64decode(m.group(2))
        name = 'img/p-' + hashlib.sha1(raw).hexdigest()[:10] + ('.jpg' if m.group(1) == 'jpeg' else '.' + m.group(1))
        p = f'{out}/{name}'
        if not os.path.exists(p):
            open(p, 'wb').write(raw)
        assets.add(name)
        return prefix + name
    return URI.sub(sub, h)

for page, prefix in (('index.html', ''), ('demo/index.html', '../')):
    p = f'{out}/{page}'
    h = open(p).read()
    h, n = GF.subn(f'<link rel="stylesheet" href="{prefix}fonts/onest.css">', h)
    assert n == 1, (page, n)
    h = extract(h, prefix)
    if page == 'index.html' and 'serviceWorker' not in h:
        h = h.replace('</html>', "<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</html>")
    open(p, 'w').write(h)

files = ['./', 'index.html', 'manifest.json', 'apple-touch-icon-v2.png', 'icon-192.png', 'icon-512.png', 'fonts/onest.css']
files += ['fonts/' + f for f in sorted(os.listdir(f'{out}/fonts')) if f.endswith('.woff2')]
files += sorted(assets)
ver = hashlib.sha1(b''.join(open(f'{out}/{f}', 'rb').read() for f in files if f != './')).hexdigest()[:10]
sw = f"""/* Chorvam service worker: ilova internetsiz ham ochiladi */
const V='chorvam-{ver}',F={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 if(r.mode==='navigate'){{e.respondWith(fetch(r).then(res=>{{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}}).catch(()=>caches.match(r).then(m=>m||caches.match('index.html'))));return}}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}})))}});
"""
open(f'{out}/sw.js', 'w').write(sw)
print('ok', ver, len(files), 'files,', len(assets), 'images')
