"""Audit fixes (v12) applied to the two artifact sources.
usage: python3 apply.py <in.html> <out.html> app|demo
CSS/JS layer lives in fix.css / fix.js next to this script."""
import sys, re, os
src, dst, kind = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__))
h = open(src).read()
assert 'v12: audit' not in h, 'already patched'

def rep(a, b, cnt=1, opt=False):
    global h
    n = h.count(a)
    if opt and n == 0:
        return
    assert n == cnt, (a[:70], n)
    h = h.replace(a, b)

# K2 bitta narx: qo'y 85 000 so'm/kg tirik (mijoz, chek va sotuvchi bir xil)
rep("let PRICE=50000;", "let PRICE=85000;")
rep("QOY=QOY0;PRICE=50000;", "QOY=QOY0;PRICE=85000;")
# K3 qo'y fermasida qoramol qo'rasi yo'q
rep('{id:5,n:"Qo\'ra 5",t:"Qoramol · Simmental",c:64,cap:80,s:\'ok\',mol:1}',
    '{id:5,n:"Qo\'ra 5",t:"Sovliq va qo\'zi · Hisor",c:64,cap:80,s:\'ok\',mol:1}')
rep('<button data-f="qoy">Qo\'y</button><button data-f="mol">Qoramol</button>',
    '<button data-f="qoy">Bordoq</button><button data-f="mol">Sovliq va qo\'zi</button>', 2)
# mol rejimidagi almashtirish endi yangi yorliqlarni topadi
rep("wrapH('pens',o=>o.replace(`<button data-f=\"qoy\">Bordoq</button><button data-f=\"mol\">Sovliq va qo'zi</button>`,",
    "wrapH('pens',o=>o.replace(/<button data-f=\"qoy\">[^<]*<\\/button><button data-f=\"mol\">[^<]*<\\/button>/,")
# Y8 "0k" o'rniga so'm
rep("<b class=\"num\">${fmt(Math.round(kg*PRICE/1000))}k</b>",
    "<b class=\"num\">${kg?(kg*PRICE/1e6).toFixed(1).replace('.',',')+' mln':'—'}</b>")
# Y8 sana kalkulyatorda o'zbekcha ko'rinsin
rep("$('#lco',el).innerHTML=`${L.act}:", "$('#lco',el).innerHTML=`Tanlangan sana: <b>${fD(t)} ${y}</b><br>${L.act}:")
# K7 rol: demo tanlovi, haqiqiy ilovada taklif
rep('<div class="t">Kim sifatida<br>kirasiz?</div><div class="s" style="margin-top:8px">Rolga qarab ekranlar va ruxsatlar o\'zgaradi</div>',
    '<div class="t">Demo: kim bo\'lib<br>ko\'ramiz?</div><div class="s" style="margin-top:8px">Haqiqiy ilovada rolni direktor taklif orqali beradi. Bu tanlov faqat namoyish uchun.</div>')
rep("later(()=>{o.classList.add('ok');$('#oh',el).textContent='Tasdiqlandi';snd('success');hap('success')},700+6*150+150);\n   later(()=>go('onb','fade'),700+6*150+900)",
    "later(()=>{o.classList.add('ok');const rl=ROLES[S.role??0][1];$('#oh',el).innerHTML=S.role===8?'Tasdiqlandi. Siz ferma egasi sifatida ro\\'yxatdan o\\'tgansiz.':S.role===9?'Tasdiqlandi. Mijoz kabinetingiz ochildi.':`Tasdiqlandi. <b>Rustam aka</b> sizni «${rl}» sifatida taklif qilgan (12-noyabr).`;snd('success');hap('success')},700+6*150+150);\n   later(()=>go('onb','fade'),700+6*150+2400)")
# Y10 raqamlar tez chiqsin
rep("const p=Math.min(1,(t-s)/900);b.textContent=fmt(Math.round(TOTAL", "const p=Math.min(1,(t-s)/350);b.textContent=fmt(Math.round(TOTAL")
rep("const p=Math.min(1,(t-s)/1000);b.textContent=fmt(Math.round(N*", "const p=Math.min(1,(t-s)/350);b.textContent=fmt(Math.round(N*")
# Y2 birinchi tab hamma rolda "Bugun"
h, k = re.subn(r"\['home','(Navbat|Bosh|Kassa|Katalog)',", "['home','Bugun',", h)
assert k >= 6, k
# Y8 buxgalter: bitta birlik
rep("hero:{l:'Noyabr tushumi',n:'1.42',u:'mlrd so\\'m',p:['Xarajat 0.97 mlrd','Foyda 0.45 mlrd']}",
    "hero:{l:'Noyabr tushumi',n:'1 420',u:'mln so\\'m',p:['Xarajat 968 mln','Foyda 452 mln']}")
# O4 qo'ng'iroqcha faqat harakat talab qiladiganlarni sanaydi
rep("const unread=ri=>{const n=NOTIFS(ri);return n.filter(x=>!S.nr[ri].has(x.k)).length};",
    "const unread=ri=>{const n=NOTIFS(ri);return n.filter(x=>!S.nr[ri].has(x.k)&&(x.task||x.r==='bad'||x.r==='warn')).length};")
# Y7 vazifa izohida tizim nomlari
rep(" va event jurnaliga yoziladi (task.sent → task.accepted → task.started → task.done)"," va tarixga yoziladi: yuborildi → qabul qilindi → jarayonda → bajarildi.")
# O10 xotira: tortib yangilash har ekranda window ga yangi tinglovchi qo'shardi
rep("addEventListener('mousemove',mm);addEventListener('mouseup',mu);","removeEventListener('mousemove',window.__pmm);removeEventListener('mouseup',window.__pmu);window.__pmm=mm;window.__pmu=mu;addEventListener('mousemove',mm);addEventListener('mouseup',mu);")
# Y13 chatga yozilgan matn HTML sifatida ishlamasin
rep("const send=t=>{if(!t)return;add([ri,t,now()]);", "const send=t=>{if(!t)return;add([ri,window.__esc(t),now()]);")

if kind == 'app':
    # Y4 zoom
    rep('maximum-scale=1,user-scalable=no,', '')
else:
    rep('<title>Chorvam mobil v10</title>', '<title>Chorvam ilovasi</title>')
    h = re.sub(r'<h1>Chorvam ilovasi, v10:[^<]*</h1>\s*<p class="lead">.*?</p>',
               '<h1>Chorvam: har boshning hisobi bor</h1>\n <p class="lead">Chorva fermasi uchun mobil ilova. Avval tur tanlanadi: <b>Mol</b> yoki <b>Qo\'y</b>. Har rol (ishchi, vet, zootexnik, ombor, sotuvchi, filial, operator, buxgalter, direktor, mijoz) o\'z bosh ekranini ko\'radi. Chapdan ekranni tanlang, o\'ngda tur, rol va rejimni almashtiring.</p>',
               h, count=1, flags=re.S)
    rep('<div class="ctl"><h4>Palitra</h4>', '<div class="ctl" hidden><h4>Palitra</h4>')
    h = h.replace('Mol ekranlari chapdagi "Mol (v9)" ro\'yxatida.', 'Mol ekranlari chapdagi "Mol" ro\'yxatida.')
    h = h.replace("'Mol (v9)'", "'Mol'").replace('"Mol (v9)"', '"Mol"').replace('>Mol (v9)<', '>Mol<')

css = open(os.path.join(here, 'fix.css')).read()
js = open(os.path.join(here, 'fix.js')).read()
if kind == 'app':
    js = "document.documentElement.dataset.app='1';\n" + js
i = h.rfind('</style>')
h = h[:i] + css + h[i:]
rep("\ngo('tur','fade');\n}\n</script>", "\n" + js + "\ngo('tur','fade');\n}\n</script>")
open(dst, 'w').write(h)
print('ok', kind, len(h))
