"""v12.2: GPS xaritada nuqta o'rniga mol / qo'y belgisi, kasal va tashqaridagilar ajralib turadi.
usage: python3 gps.py <file.html> (in-place)"""
import sys
p = sys.argv[1]; h = open(p).read()
assert 'v12.2' not in h
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:70], h.count(a)); h = h.replace(a, b)

MOL = ('<rect class="bd" x="-9" y="-5" width="16" height="9" rx="4"/>'
       '<path d="M-6 3.5v4.5M-2.5 3.5v4.5M2.5 3.5v4.5M5.5 3.5v4.5" stroke="#2a2420" stroke-width="1.8" stroke-linecap="round"/>'
       '<ellipse cx="-2" cy="-1.5" rx="2.6" ry="2" fill="#3a2a22"/><ellipse cx="3.5" cy="1.5" rx="1.6" ry="1.3" fill="#3a2a22"/>'
       '<path class="bd" d="M6 -6h5a2.5 2.5 0 0 1 2.5 2.5v3a2.5 2.5 0 0 1-2.5 2.5h-3z"/>'
       '<path d="M8 -6l-1-2.5M11.5 -6l1-2.5" stroke="#2a2420" stroke-width="1.3" stroke-linecap="round"/>'
       '<path d="M-9 -2q-3 2-2 6" fill="none" stroke="#2a2420" stroke-width="1.3" stroke-linecap="round"/>')
QOY = ('<path d="M-5 4.5v3.5M-1.5 4.5v3.5M2.5 4.5v3.5M5.5 4.5v3.5" stroke="#2a2420" stroke-width="1.8" stroke-linecap="round"/>'
       '<path class="bd" d="M-8 2.5a3 3 0 0 1 0-5.5a3.5 3.5 0 0 1 5.5-3a3.5 3.5 0 0 1 6 .3a3 3 0 0 1 3.5 3.7a3 3 0 0 1-2 5.2h-10.5a3 3 0 0 1-2.5-.7z"/>'
       '<ellipse cx="10" cy="-1" rx="3.4" ry="2.6" fill="#2a2420"/>'
       '<path d="M8.5 -3.2l-1.5-1.8" stroke="#2a2420" stroke-width="1.6" stroke-linecap="round"/>')

rep("""  g.innerHTML=C.map(c=>`<g class="cw" data-id="${c.id}"><circle class="pr" r="7"/><circle class="bd" r="7"/><text y="-11" text-anchor="middle">${c.id}</text></g>`).join('');""",
"""  /* v12.2 */const mol=isMol(),SICK=new Set(['0629','0645']);C.forEach(c=>{c.dir=1;c.sc=1;c.sick=SICK.has(c.id)});
  const fig=mol?'""" + MOL + """':'""" + QOY + """';
  g.innerHTML=C.map(c=>`<g class="cw${c.sick?' sick':''}" data-id="${c.id}"><circle class="hit" r="15"/><circle class="pr" r="12"/><g class="ic2">${fig}</g><g class="sk"><circle cx="0" cy="-12" r="4.6"/><path d="M0 -14.6v5.2M-2.6 -12h5.2"/></g><text y="-19" text-anchor="middle">${c.id}</text></g>`).join('');""")
rep("""const place=()=>C.forEach(c=>{const n=nodes.get(c.id);n.setAttribute('transform',`translate(${c.x.toFixed(1)} ${c.y.toFixed(1)})`);""",
"""const place=()=>C.forEach(c=>{const n=nodes.get(c.id);if(c.vx>.35)c.dir=1;else if(c.vx<-.35)c.dir=-1;n.setAttribute('transform',`translate(${c.x.toFixed(1)} ${c.y.toFixed(1)})`);n.querySelector('.ic2').setAttribute('transform',`scale(${c.dir*c.sc} ${c.sc})`);""")
rep("""<small>Simmental · ${id==='0611'?'kuyikishda':'sigir'} · batareya""",
    """<small>${mol?'Simmental':'Hisor'} · ${id==='0611'?'kuyikishda':c.sick?"kasal, vet ko'rigida":mol?'sigir':'sovliq'} · batareya""")
rep("""${out?chipH('bad','Tashqarida'):chipH('ok','Ichkarida')}</div>""",
    """${out?chipH('bad','Tashqarida'):c.sick?chipH('warn','Kasal'):chipH('ok','Ichkarida')}</div>""")
rep("""<p>Simmental tana · 40 m tashqarida""", """<p>${mol?'Simmental tana':'Hisor sovliq'} · 40 m tashqarida""")
rep("""   $$('.cw .bd',g).forEach(n=>{n.removeAttribute('r');n.setAttribute('r',7)});""", """   C.forEach(c=>c.sc=1);""")
rep("""if(mode==='act')C.forEach(c=>{const n=$('.bd',nodes.get(c.id));n.setAttribute('r',(4+c.a*3.2).toFixed(1));""",
    """if(mode==='act')C.forEach(c=>{c.sc=+(.6+c.a*.35).toFixed(2);""")
rep("""<span class="gscale">100 m</span></div>""", """<span class="gscale">100 m</span></div>
 <div class="glg"><span><i class="g1"></i>${isMol()?'Mol':"Qo'y"}, sog'</span><span><i class="g2"></i>Kasal</span><span><i class="g3"></i>Geozonadan tashqarida</span></div>""")
rep("const MOLONLY=new Set(['gps','sensor',", "const MOLONLY=new Set(['sensor',")
css = """
/* v12.2 xarita belgilari */
#gcw .cw .bd{stroke-width:1.3;stroke:var(--p-ink)}
#gcw .cw .hit{fill:transparent}
#gcw .cw.sick .bd{fill:#f5c04a}
#gcw .cw.out .bd{fill:#e5484d;stroke:#7a1518}
#gcw .cw.sel .bd{stroke:var(--p-brand);stroke-width:2.6}
#gcw .cw .sk{display:none}#gcw .cw.sick .sk{display:block}
#gcw .cw .sk circle{fill:#d97706;stroke:#fff;stroke-width:1.2}#gcw .cw .sk path{stroke:#fff;stroke-width:1.6;stroke-linecap:round}
#gcw .cw.sick text{display:block}
.glg{display:flex;flex-wrap:wrap;gap:6px 14px;margin:10px 4px 4px;font-size:13px;font-weight:600;color:var(--p-mute)}
.glg span{display:inline-flex;align-items:center;gap:6px}.glg i{width:12px;height:12px;border-radius:6px;border:1.5px solid var(--p-ink)}
.glg .g1{background:var(--p-bg)}.glg .g2{background:#f5c04a}.glg .g3{background:#e5484d;border-color:#7a1518}
"""
i = h.rfind('</style>'); h = h[:i] + css + h[i:]
open(p, 'w').write(h); print('ok', p)
