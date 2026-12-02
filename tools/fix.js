
/* ===== v12: audit tuzatishlari (2026-12-02). Manba: chorvam repo tools/fix.js ===== */
{
const APP=document.documentElement.dataset.app==='1';
const MOLONLY=new Set(['gps','sensor','breed','ration','milk','dairy','headpl']);
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
window.__esc=esc;
window.__chv={S,setTur,setMode,get cur(){return cur},get n(){return curN}};
const KEY='chorvam.v12';
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){return {}}};
const save=o=>{try{localStorage.setItem(KEY,JSON.stringify(Object.assign(load(),o)))}catch(e){}};
S.lang=load().lang||'lat';

/* ---- Y11: lotin -> kirill (o'zbek) ---- */
const KEEP=/^(Excel|CSV|Payme|Click|iPhone|Android|Svodniy|EnterpriseData|XML|Chorvam)$/;
const MP={a:'а',b:'б',d:'д',e:'е',f:'ф',g:'г',h:'ҳ',i:'и',j:'ж',k:'к',l:'л',m:'м',n:'н',o:'о',p:'п',q:'қ',r:'р',s:'с',t:'т',u:'у',v:'в',x:'х',y:'й',z:'з',c:'ц',w:'в'};
function cyrW(w){
 if(/^[A-Z0-9-]{2,}$/.test(w)&&/[A-Z]/.test(w))return w;
 if(KEEP.test(w))return w==='Chorvam'?'Чорвам':w;
 const up=w[0]===w[0].toUpperCase()&&w[0]!==w[0].toLowerCase(),all=w.length>1&&w===w.toUpperCase();
 let s=w.toLowerCase().replace(/[’ʻʼ`]/g,"'"),o='';
 for(let i=0;i<s.length;i++){const c=s[i],n=s[i+1];
  if((c==='o'||c==='g')&&n==="'"){o+=c==='o'?'ў':'ғ';i++;continue}
  if(c==='s'&&n==='h'){o+='ш';i++;continue}
  if(c==='c'&&n==='h'){o+='ч';i++;continue}
  if(c==='y'&&n==='o'){o+='ё';i++;continue}
  if(c==='y'&&n==='u'){o+='ю';i++;continue}
  if(c==='y'&&n==='a'){o+='я';i++;continue}
  if(c==='y'&&n==='e'){o+='е';i++;continue}
  if(c==='e'&&i===0){o+='э';continue}
  if(c==="'"){o+=i===s.length-1?"'":'ъ';continue}
  o+=MP[c]??c}
 if(all)return o.toUpperCase();
 return up?o[0].toUpperCase()+o.slice(1):o}
const cyr=t=>/[A-Za-z]/.test(t)?t.replace(/[A-Za-z][A-Za-z'’ʻʼ]*/g,cyrW):t;
window.__cyr=cyr;

/* ---- matn tozalash: o'nlik vergul, salomlashish, demo sana, til ---- */
const DEC=/(^|[^\d.,:\/\w№-])([+−-]?\d{1,4})\.(\d{1,2})(?=\s?(?:mln|mlrd|kg|l\b|%|°|ga\b|km|t\b|m\b|×|x\b|kun|oy|so'm|p\.p|ming|soat|ball|bosh|\/|$))/g;
const greet=()=>{const h=new Date().getHours();return h<5?'Xayrli tun':h<11?'Xayrli tong':h<17?'Xayrli kun':'Xayrli kech'};
const JARG=/^[a-z_]+\.[a-z_]+(?:[\s,…→/]+[a-z_.]*)*$/;
function fixText(root){
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;const L=[];
 while(n=w.nextNode())L.push(n);
 for(const t of L){const p=t.parentElement;if(!p||p.closest('code,script,style,input,textarea,.nofix'))continue;
  let v=t.nodeValue,o=v;
  if(JARG.test(v.trim())&&p.children.length===0){p.classList.add('devtag');continue}
  if(v.includes('Xayrli tong'))v=v.replace('Xayrli tong',greet());
  if(v.includes('Bugun, 30-noyabr'))v=v.replace('Bugun, 30-noyabr','30-noyabr (demo kun)');
  if(/\d\.\d/.test(v))v=v.replace(DEC,'$1$2,$3');
  if(S.lang==='cyr')v=cyr(v);
  if(v!==o)t.nodeValue=v}
 if(S.lang==='cyr')root.querySelectorAll('[placeholder],[aria-label]').forEach(e=>{['placeholder','aria-label'].forEach(a=>{const x=e.getAttribute(a);if(x&&/[A-Za-z]/.test(x)){const y=cyr(x);if(y!==x)e.setAttribute(a,y)}})})}

/* ---- ekran ochilgandan keyingi tekshiruvlar ---- */
const WHY={role:'Avval rolni tanlang',pick:'Kamida 1 bosh tanlang',sell:'Kamida 1 bosh tanlang',sellok:"Hamma birkalarni o'qing"};
function fixLayout(el,n){
 if(!el)return;
 el.querySelectorAll('.tabs button').forEach(b=>{const f=b.querySelector('.fab');if(f&&!b.querySelector('.fl')){const s=document.createElement('span');s.className='fl';s.textContent=b.getAttribute('aria-label')||'';b.appendChild(s);b.style.color='var(--p-brand)'}});
 el.querySelectorAll('button,a,[data-go],.tg,[role=button]').forEach(e=>{if(e.closest('.tabs')||e.classList.contains('hit44'))return;const r=e.getBoundingClientRect();if(!r.width||!r.height||(r.width>=44&&r.height>=44))return;
  const cs=getComputedStyle(e,'::after');if(cs.content&&cs.content!=='none'&&cs.content!=='normal')return;e.classList.add('hit44');if(getComputedStyle(e).position==='static')e.style.position='relative'});
 el.querySelectorAll('*').forEach(e=>{if(e.closest('svg'))return;let own=false;for(const c of e.childNodes)if(c.nodeType===3&&c.nodeValue.trim()){own=true;break}if(!own)return;if(parseFloat(getComputedStyle(e).fontSize)<12)e.style.fontSize='12px'});
 el.querySelectorAll('svg').forEach(s=>{if(s.closest('button,[aria-hidden=true]')||s.getAttribute('role')||s.getAttribute('aria-hidden'))return;const r=s.getBoundingClientRect();if(r.width<60)return;const c=s.closest('.card,.kpi,.hband,.pad');const h=c&&c.querySelector('b,.h3,.t');s.setAttribute('role','img');s.setAttribute('aria-label',(h?h.textContent.trim().slice(0,60)+': ':'')+'grafik')});
 el.querySelectorAll('.cta').forEach(b=>{if(b.disabled&&!b.previousElementSibling?.classList.contains('why')){const d=document.createElement('div');d.className='why';d.textContent=WHY[n]||"Avval kerakli maydonlarni to'ldiring";b.before(d)}});
 if(n==='gps')setTimeout(()=>{const bx=[];el.querySelectorAll('svg text').forEach(t=>{if(!/^\d{4}$/.test(t.textContent.trim()))return;const r=t.getBoundingClientRect();if(bx.some(q=>r.left<q.right&&r.right>q.left&&r.top<q.bottom&&r.bottom>q.top))t.style.visibility='hidden';else bx.push(r)})},700);
 if(n==='home')later(()=>{el.classList.add('calm')},20000);
 fixText(el)}
const whyTick=()=>{$$('.why').forEach(d=>{const b=d.nextElementSibling;d.hidden=!(b&&b.disabled)})};

/* ---- kuzatuvchi: keyin paydo bo'ladigan matnlar ham tozalansin ---- */
let mq=0;const mo=new MutationObserver(()=>{if(mq)return;mq=setTimeout(()=>{mq=0;mo.disconnect();try{fixText(phone);whyTick()}finally{mo.observe(phone,OBS)}},90)});
const OBS={subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['disabled']};
mo.observe(phone,OBS);

/* ---- go(): tur himoyasi, holatni saqlash, post-tekshiruv ---- */
const go1=go;let booted=false;
go=function(n,how,d){
 if(!booted){booted=true;const st=load();if(APP&&n==='tur'&&st.tur&&st.role!=null&&ROLES[st.role]){setTur(st.tur);S.role=st.role;try{markRole()}catch(e){}n='home';how='fade'}}
 if(MOLONLY.has(n)&&S.tur!=='mol'){setTur('mol');setTimeout(()=>{try{toast("Bu bo'lim qoramol uchun. Mol rejimi yoqildi")}catch(e){}},400)}
 const r=go1.call(this,n,how,d);
 if(n==='home'&&S.role!=null)save({tur:S.tur,role:S.role});
 const el=cur;setTimeout(()=>fixLayout(el,n),40);setTimeout(()=>{if(el.isConnected)fixLayout(el,n)},900);
 return r};
window.go=go;

/* ---- Y3 tun rejimi: ilovada tizimga ergashadi ---- */
if(APP){const m=matchMedia('(prefers-color-scheme: dark)');const ap=()=>{const pm=load().mode;if(pm)setMode(pm);else if(S.mode!=='sun')setMode(m.matches?'dark':'light')};ap();try{m.addEventListener('change',ap)}catch(e){}}

/* ---- sozlamalar: til va ko'rinish ---- */
{const h0=V.settings.h,i0=V.settings.i;
 V.settings.h=d=>{const o=h0(d),k=o.indexOf('<button class="cta ghost" id="tb"');const pm=load().mode||'auto';
  const blk=`<div class="lab">Yozuv</div><div class="lseg" id="lng" style="margin-bottom:8px"><button data-l="lat" class="${S.lang!=='cyr'?'on':''}">Lotin</button><button data-l="cyr" class="${S.lang==='cyr'?'on':''} nofix">Кирилл</button><button data-l="ru" class="nofix">Русский</button></div><div class="mute" style="font-size:13px;margin:0 4px 18px">Rus tili native ilovada qo'shiladi.</div>
  <div class="lab">Ko'rinish</div><div class="lseg" id="thm" style="margin-bottom:18px">${[['auto','Avto'],['light',"Yorug'"],['dark','Tun'],['sun','Quyosh']].map(([k,l])=>`<button data-m="${k}" class="${pm===k?'on':''}">${l}</button>`).join('')}</div>`;
  return k>0?o.slice(0,k)+blk+o.slice(k):o};
 V.settings.i=function(el,d){i0&&i0.call(this,el,d);
  $$('#lng button',el).forEach(b=>b.onclick=()=>{const l=b.dataset.l;if(l==='ru'){toast("Rus tili native ilovada bo'ladi");return}S.lang=l;save({lang:l});hap('sel');go('settings','fade')});
  $$('#thm button',el).forEach(b=>b.onclick=()=>{const m=b.dataset.m;$$('#thm button',el).forEach(x=>x.classList.toggle('on',x===b));if(m==='auto'){save({mode:''});setMode(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}else{save({mode:m});setMode(m)}hap('sel')})}}

/* ---- O9 batareya: ilova fonda bo'lsa animatsiyalar to'xtaydi ---- */
{let paused=[];document.addEventListener('visibilitychange',()=>{if(document.hidden){paused=document.getAnimations().filter(a=>a.playState==='running');paused.forEach(a=>{try{a.pause()}catch(e){}})}else{paused.forEach(a=>{try{a.play()}catch(e){}});paused=[]}})}
}
