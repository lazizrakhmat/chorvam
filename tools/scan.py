"""v12.1: birkalash ekrani tugmalari aniq; .why faqat kerakli ekranlarda.
usage: python3 scan.py <file.html>  (in-place, apply.py dan keyin)"""
import sys
p = sys.argv[1]; h = open(p).read()
assert 'v12.1' not in h, 'already'
def rep(a, b):
    global h
    assert h.count(a) == 1, (a[:60], h.count(a)); h = h.replace(a, b)
rep('''<div class="dock" id="sdock"><button class="cta" id="s1" disabled><span>Birka qo'yish va o'qish</span></button><div style="display:flex;gap:8px;margin-top:8px"><button class="cta ghost" id="s2" style="height:52px;font-size:15px" disabled><span>Noma'lum birka</span></button><button class="cta ghost" id="s3" style="height:52px;font-size:15px" disabled><span>Karantindagi</span></button></div></div>''',
'''<div class="dock" id="sdock"><!-- v12.1 --><button class="cta" id="s1" disabled><span>Skaner ulanmoqda…</span></button><div class="shint" id="shint">Boshqa natijani sinab ko'rish (demo):</div><div id="srow" style="display:flex;gap:8px"><button class="cta ghost" id="s2" style="height:52px;font-size:15px" disabled><span>Notanish birka</span></button><button class="cta ghost" id="s3" style="height:52px;font-size:15px" disabled><span>Karantindagi</span></button></div></div>''')
a = h.index("  $('#s1',el).onclick=()=>apply('ok'")
b = h.index("})}};", a) + len("})}};")
h = h[:a] + r'''  const s1=$('#s1',el),s2=$('#s2',el),s3=$('#s3',el),hint=$('#shint',el);
  const lab=(b,t)=>{b.querySelector('span').textContent=t};
  const sh=(b,t,f)=>{b.style.visibility=hint.style.visibility='';if(!t){b.style.display='none';return}b.style.display='';lab(b,t);b.onclick=f;b.disabled=false};
  const card=()=>go('animal',RM()?'fade':'zoom',{from:'scan'});
  const busy=()=>{lab(s1,"Birka o'qilmoqda…");hint.style.visibility=s2.style.visibility=s3.style.visibility='hidden'};
  const base=()=>{ready();hint.hidden=false;hint.textContent="Boshqa natijani sinab ko'rish (demo):";sh(s1,"Birka taqish va o'qish",doOk);sh(s2,'Notanish birka',doUnk);sh(s3,'Karantindagi',doBlk)};
  const next=t=>{hint.hidden=false;hint.textContent=t};
  const doOk=()=>{apply('ok',()=>{core.innerHTML=ic('check');stx.textContent=`Birka o'qildi · ${mol?"Og'il 1 · Gereford":"Qo'ra 3 · Hisor"}`;
   type(`860 000 412 ${id}`,()=>{sh(s1,'Kartani ochish',card);next('Yoki:');sh(s2,'Keyingi birka',base);sh(s3,null)})});busy()};
  const doUnk=()=>{apply('unk',()=>{core.innerHTML='<b>?</b>';type('860 000 415 9921');stx.innerHTML=`Bu birka bazada yo'q.`;
   sh(s1,"Yangi bosh sifatida qo'shish",()=>{snd('success');hap('success');toast("Yangi bosh qo'shildi · birka 9921");base()});next('Yoki:');sh(s2,'Vetga tekshiruvga',()=>{toast("Vetga tekshiruvga yuborildi");base()});sh(s3,'Bekor qilish',base)});busy()};
  const doBlk=()=>{apply('blk',()=>{core.innerHTML=ic('lock');type('860 000 412 0491');stx.innerHTML=`<b style="color:var(--p-bad)">Karantin · ${mol?"Og'il 2":"Qo'ra 2"}</b><br>6-dekabrgacha sotish va ko'chirish mumkin emas`;
   sh(s1,'Kartani ochish',card);next('Yoki:');sh(s2,'Keyingi birka',base);sh(s3,null)});busy()};
  later(base,RM()?60:1520)}};''' + h[b:]
# initial ready() call kept; base() runs right after it and wires the buttons
# .why faqat ro'yxatdagi ekranlarda va faqat bitta asosiy tugmada
rep("""el.querySelectorAll('.cta').forEach(b=>{if(b.disabled&&!b.previousElementSibling?.classList.contains('why')){const d=document.createElement('div');d.className='why';d.textContent=WHY[n]||"Avval kerakli maydonlarni to'ldiring";b.before(d)}});""",
    """if(WHY[n]){const b=[...el.querySelectorAll('.cta')].find(x=>x.disabled&&x.parentElement.children.length<3);if(b&&!b.previousElementSibling?.classList.contains('why')){const d=document.createElement('div');d.className='why';d.textContent=WHY[n];b.before(d)}}""")
i = h.rfind('</style>')
h = h[:i] + "\n/* v12.1 birkalash */\n.shint{font-size:13px;font-weight:600;color:color-mix(in srgb,var(--p-ink) 70%,var(--p-bg));margin:12px 4px 6px}\n" + h[i:]
open(p, 'w').write(h); print('ok', p)
