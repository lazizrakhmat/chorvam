# Chorvam

Chorva fermasi uchun mobil ilova demosi.

- Telefon ilovasi: https://lazizrakhmat.github.io/chorvam/
- Kompyuter demosi (barcha ekranlar va boshqaruv paneli): https://lazizrakhmat.github.io/chorvam/demo/

iPhone: Safari'da oching → Ulashish → "Bosh ekranga qo'shish". Ilova "Chorvam" nomi bilan to'liq ekranda ochiladi.

## v12 (2-dekabr 2026): audit tuzatishlari
- Manba: `tools/apply.py` + `tools/fix.css` + `tools/fix.js` artifact HTML ga qo'llanadi, keyin `tools/build.py` va `tools/site_extras.py` (shrift, rasmlar, service worker).
- Ilova internetsiz ochiladi (birinchi ochilishdan keyin), tur va rolni eslab qoladi.
- Testlar: `python3 -m http.server 8790 & node tools/test_audit.js http://localhost:8790/`
