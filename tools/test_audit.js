/* Chorvam audit regression tests (Playwright).
   usage: python3 -m http.server 8790 -d <repo> & node tools/test_audit.js http://localhost:8790/
   Checks every audit fix that a test can see; screenshots go to ./shots/ */
const {chromium, devices} = require('playwright');
const fs = require('fs');
const BASE = process.argv[2] || 'http://localhost:8790/';
const res = []; const ok = (name, pass, info = '') => { res.push({name, pass, info}); console.log((pass ? 'PASS ' : 'FAIL ') + name + (info ? '  ' + info : '')); };
fs.mkdirSync('shots', {recursive: true});
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({...devices['iPhone 13']});
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(BASE); await p.waitForTimeout(800);
  const nav = async (n, r = 8, tur) => { await p.evaluate(([n, r, tur]) => { const C = window.__chv; if (tur) C.setTur(tur); C.S.role = r; go(n, 'fade'); }, [n, r, tur]); await p.waitForTimeout(1100); };
  const text = () => p.evaluate(() => window.__chv.cur.innerText);
  const names = await p.evaluate(() => [...document.querySelectorAll('[data-v]')].length ? null : null);

  // all screens, both species, no errors
  const SCR = ['splash','role','otp','onb','home','pens','pen','empty','count','scan','animal','sick','sell','sellok','done','sync','settings','rt','day','ev','chain','tasks','notif','chatt','chatx','receipt','meds','vrep','staff','pay','kpi','pnl','exp','auto','panel','tur','gps','sensor','breed','ration','headpl','milk','hist','sched','lamb','pick','pass','vetx','dairy','money','ctrl'];
  let small = 0, tiny = 0, jarg = [], dec = [];
  for (const tur of ['qoy', 'mol']) for (const n of SCR) {
    await nav(n, 8, tur);
    const r = await p.evaluate(() => { const v = window.__chv.cur; let s = 0, t = 0; v.querySelectorAll('button,a,[data-go]').forEach(e => { if (e.closest('.tabs')) return; const r = e.getBoundingClientRect(); if (!r.width) return; const a = getComputedStyle(e, '::after'); const big = e.classList.contains('hit44') || e.classList.contains('tg') || (r.width >= 44 && r.height >= 44); if (!big) s++; });
      v.querySelectorAll('*').forEach(e => { if (e.closest('svg')) return; for (const c of e.childNodes) if (c.nodeType === 3 && c.nodeValue.trim()) { if (parseFloat(getComputedStyle(e).fontSize) < 12 && e.getBoundingClientRect().width) t++; break; } });
      const txt = v.innerText; return {s, t, j: (txt.match(/\b[a-z_]+\.(placed|sent|paid|done|flagged|brief|low|used|issued|new|closed)\b/g) || []), d: (txt.match(/\d\.\d+\s?(mln|mlrd|kg)\b/g) || [])}; });
    small += r.s; tiny += r.t; jarg.push(...r.j); dec.push(...r.d.map(x => n + ':' + x));
  }
  ok('No JS errors on 102 screen states', errs.length === 0, errs.slice(0, 3).join(' | '));
  ok('Y5 tap targets under 44pt (outside tab bar)', small === 0, 'count ' + small);
  ok('Y4 text smaller than 12px', tiny === 0, 'count ' + tiny);
  ok('Y7 no developer event names on screen', jarg.length === 0, jarg.slice(0, 5).join(', '));
  ok('Y8 decimal comma everywhere', dec.length === 0, dec.slice(0, 5).join(', '));

  // K1 lamb rows: chip must not overlap the date text
  await nav('lamb', 2, 'qoy'); await p.screenshot({path: 'shots/lamb.png'});
  const ov = await p.evaluate(() => { let bad = 0; document.querySelectorAll('#lls .lrow').forEach(r => { const c = r.querySelector('.chip'), s = r.querySelector('small'), bt = r.querySelector('.mbtn'); const A = c.getBoundingClientRect(), B = s.getBoundingClientRect(); if (A.bottom > B.top + 1 && A.right > B.left && A.left < B.right) bad++; if (bt && bt.scrollWidth > bt.clientWidth + 1) bad++; }); return bad; });
  ok('K1 lamb queue rows do not overlap', ov === 0, 'overlaps ' + ov);

  // K2 one price
  await nav('sell', 4, 'qoy'); const sellT = await text();
  await nav('home', 9, 'qoy'); const custT = await text();
  await nav('receipt', 9, 'qoy'); const rcT = await text();
  ok('K2 qo\'y price is 85 000 on sell, customer and receipt', /85\s000/.test(sellT) && /85\s000/.test(custT) && /85\s000/.test(rcT) && !/50\s000/.test(sellT));
  ok('Y8 sell summary has no "0k"', !/\b0k\b/.test(sellT));

  // K3 species
  await nav('pens', 0, 'qoy'); const pensT = await text();
  ok('K3 sheep pens have no cattle', !/Qoramol|Simmental/.test(pensT));
  await nav('dairy', 8, 'qoy'); const tur = await p.evaluate(() => window.__chv.S.tur);
  ok('K3 cattle-only screen switches to mol', tur === 'mol');

  // Y2 first tab
  const firstTabs = [];
  for (let r = 0; r < 10; r++) { await nav('home', r, 'qoy'); firstTabs.push(await p.evaluate(() => (window.__chv.cur.querySelector('.tabs button') || {}).innerText)); }
  ok('Y2 first tab is "Bugun" for every role', firstTabs.every(t => (t || '').trim() === 'Bugun'), firstTabs.join('/'));

  // Y1 tab bar centre button has a label
  await nav('home', 0, 'qoy');
  const fabL = await p.evaluate(() => [...window.__chv.cur.querySelectorAll('.tabs .fl')].map(e => e.textContent).join(','));
  ok('Y1 centre tab button is labelled', fabL.length > 0, fabL);

  // Y11 Cyrillic
  await p.evaluate(() => { window.__chv.S.lang = 'cyr'; go('home', 'fade'); }); await p.waitForTimeout(1200);
  const cy = await text(); ok('Y11 Cyrillic mode', /[а-яўғқҳ]/.test(cy) && !/Bugun/.test(cy));
  await p.screenshot({path: 'shots/home-cyr.png'});
  await p.evaluate(() => { window.__chv.S.lang = 'lat'; });

  // K4 compact home on iPhone SE
  const se = await b.newContext({...devices['iPhone SE']}); const q = await se.newPage(); await q.goto(BASE); await q.waitForTimeout(700);
  for (const r of [0, 8]) { await q.evaluate(r => { window.__chv.S.role = r; go('home', 'fade'); }, r); await q.waitForTimeout(1200); await q.screenshot({path: `shots/se-home-${r}.png`});
    const y = await q.evaluate(() => { const c = window.__chv.cur.querySelector('.sheet'); return [c.getBoundingClientRect().top, innerHeight]; });
    ok(`K4 SE role ${r}: work starts in top half`, y[0] < y[1] * 0.5, `sheet top ${Math.round(y[0])} of ${y[1]}`); }

  // Y3 dark
  const dk = await b.newContext({...devices['iPhone 13'], colorScheme: 'dark'}); const d = await dk.newPage(); await d.goto(BASE); await d.waitForTimeout(700);
  ok('Y3 follows system dark mode', await d.evaluate(() => document.getElementById('phone').dataset.mode) === 'dark');
  await d.evaluate(() => { window.__chv.S.role = 8; go('home', 'fade'); }); await d.waitForTimeout(1200); await d.screenshot({path: 'shots/dark-home.png'});

  // K5 persistence + K6 offline
  await p.evaluate(() => { window.__chv.setTur('mol'); window.__chv.S.role = 3; go('home', 'fade'); }); await p.waitForTimeout(800);
  await p.reload(); await p.waitForTimeout(1200);
  ok('K5 reopen lands on saved home', await p.evaluate(() => window.__chv.n + ':' + window.__chv.S.tur + ':' + window.__chv.S.role) === 'home:mol:3');
  await p.evaluate(() => navigator.serviceWorker && navigator.serviceWorker.ready); await p.waitForTimeout(1500);
  await ctx.setOffline(true);
  let off = false; try { await p.reload({timeout: 8000}); await p.waitForTimeout(1200); off = await p.evaluate(() => !!window.__chv && window.__chv.n === 'home'); } catch (e) { off = false; }
  ok('K6 opens offline after first visit', off);
  await ctx.setOffline(false);

  await b.close();
  fs.writeFileSync('shots/result.json', JSON.stringify(res, null, 1));
  const f = res.filter(r => !r.pass).length; console.log(`\n${res.length - f}/${res.length} passed`); process.exit(f ? 1 : 0);
})();
