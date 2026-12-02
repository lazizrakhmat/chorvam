import sys
src,dst=sys.argv[1],sys.argv[2]
h=open(src).read()
def rep(a,b,cnt=1):
    global h
    assert h.count(a)==cnt,(a[:60],h.count(a)); h=h.replace(a,b)
# 1) status bar: opaque (default) so iOS draws no dark scrim; colour follows theme-color
rep('<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">','<meta name="apple-mobile-web-app-status-bar-style" content="default">')
CSS=r'''
/* ===== v11 ilova tuzatishlari ===== */
html,body{background:var(--app-bg,#fbfaf6)!important}
.homebar,.sb{display:none!important}
@media (max-width:599px){
 .pw{position:fixed!important;inset:0!important;overflow:hidden}
 .pbox{position:absolute!important;left:0;right:0;top:calc(-1 * var(--crop,44px));bottom:0;width:auto!important;height:auto!important}
}
.abk{position:absolute;top:calc(var(--crop,44px) + 6px);left:10px;z-index:58;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;color:var(--p-ink);background:color-mix(in srgb,var(--p-bg),transparent 18%);-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);box-shadow:0 1px 3px rgba(0,0,0,.12),0 0 0 .5px color-mix(in srgb,var(--p-ink),transparent 88%)}
.abk svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;margin-left:-2px}
.abk:active{transform:scale(.92)}
.view.hasabk .top{padding-left:60px}
.view.hasabk .top[style*="display:block"]{padding-left:20px;padding-top:calc(var(--crop,44px) + 56px)!important}
'''
rep('\n</style>\n\n<svg width="0" height="0"', CSS+'\n</style>\n\n<svg width="0" height="0"')
JS=r'''
/* ===== v11: orqaga tugmasi, tizim "orqaga"si, status bar rangi ===== */
{const ROOT=new Set(['tur','splash','done']);const skip=()=>{while(hist.length&&hist[hist.length-1][0]==='splash')hist.pop()};let popping=false;const go0=go,back0=back;
 const BK='<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>';
 const tm=document.querySelector('meta[name=theme-color]');
 const col=el=>{for(let e=el;e&&e!==document.documentElement;e=e.parentElement){const cs=getComputedStyle(e);if(e.tagName==='IMG'||(cs.backgroundImage&&cs.backgroundImage!=='none'&&!cs.backgroundImage.startsWith('linear')))return null;const c=cs.backgroundColor;if(c&&c!=='transparent'&&!/rgba\(.*,\s*0\)$/.test(c))return c}return null};
 function theme(){if(!cur)return;const r=cur.getBoundingClientRect();const y=Math.max(r.top,0)+2,x=r.left+r.width/2;let c=null;
  for(const e of document.elementsFromPoint(x,y)){if(!cur.contains(e))continue;c=col(e);if(c!==null)break;if(e.tagName==='IMG'||getComputedStyle(e).backgroundImage!=='none'){c='#101410';break}}
  c=c||getComputedStyle(cur).backgroundColor||'#fbfaf6';if(tm&&tm.content!==c)tm.content=c;document.documentElement.style.setProperty('--app-bg',getComputedStyle(cur).backgroundColor)}
 let rq=0;const qt=()=>{if(rq)return;rq=requestAnimationFrame(()=>{rq=0;theme()})};
 scr.addEventListener('scroll',qt,{capture:true,passive:true});
 function deco(el,n){if(!el||ROOT.has(n)||!hist.length||el.querySelector('[data-back]')||el.querySelector('.tabs'))return;
  const b=document.createElement('button');b.className='abk';b.setAttribute('data-back','');b.setAttribute('aria-label','Orqaga');b.innerHTML=BK;el.appendChild(b);el.classList.add('hasabk')}
 go=function(n,how='push',d={}){go0(n,how,d);if(how!=='back'&&!popping&&hist.length){try{history.pushState({chv:hist.length},'')}catch(e){}}deco(cur,n);qt();setTimeout(theme,520)};
 back=function(){if(!hist.length)return;if(history.state&&history.state.chv){history.back()}else{skip();back0()}};
 addEventListener('popstate',()=>{if(!hist.length)return;popping=true;try{skip();back0()}finally{popping=false}});
 window.go=go;window.back=back;
}
'''
rep("\ngo('tur','fade');\n}\n</script>","\n"+JS+"go('tur','fade');\n}\n</script>")
h=h.replace('href="apple-touch-icon.png"','href="apple-touch-icon-v2.png"')
open(dst,'w').write(h)
print('ok')
