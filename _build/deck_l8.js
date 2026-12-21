
/* ===================== meeting 8 (Shay, 21.12.2026): flying boards on a live sheet, earlier slides on demand, the envelope of topics, open answers ===================== */
(function(){
const stage8=document.getElementById('stage'),NOFLY=()=>!!window.__noFly||matchMedia('(prefers-reduced-motion: reduce)').matches;
const el8=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;};
const num8=v=>(v<0?'−':'')+Math.abs(v).toLocaleString('en-US',{maximumFractionDigits:2});
const colr=i=>['#1a73e8','#c8371f','#7b2fb5','#137a3e','#b85c00','#00798c','#ad1457'][i%7];
const parseA=a=>{const m=/^\$?([A-Z]+)\$?(\d+)$/.exec(a);return m?{c:m[1].charCodeAt(0)-65,r:+m[2]-1}:null;};
const nameA=(r,c)=>String.fromCharCode(65+c)+(r+1);

/* one value travels in an arc from one element to another, on a layer above the slide */
function fly8(from,to,txt,col,o){o=o||{};return new Promise(done=>{if(!from||!to||NOFLY()){done();return;}
 const sr=stage8.getBoundingClientRect(),k=sr.width/1280||1,a=from.getBoundingClientRect(),b=to.getBoundingClientRect();if(!a.width||!b.width){done();return;}
 const p=el8('div','fly8');p.textContent=txt;p.style.background=col;stage8.appendChild(p);const w=p.offsetWidth,h=p.offsetHeight;
 const x0=(a.left+a.width/2-sr.left)/k-w/2,y0=(a.top+a.height/2-sr.top)/k-h/2,x1=(b.left+b.width/2-sr.left)/k-w/2,y1=(b.top+b.height/2-sr.top)/k-h/2,D=Math.hypot(x1-x0,y1-y0),lift=Math.min(130,40+D*.16);
 const fr=[];for(let i=0;i<=12;i++){const t=i/12,x=x0+(x1-x0)*t,y=y0+(y1-y0)*t-4*lift*t*(1-t),s=1+.28*4*t*(1-t);fr.push({transform:`translate(${x}px,${y}px) scale(${s})`,opacity:t>.96?.6:1});}
 const an=p.animate(fr,{duration:o.dur||Math.min(1050,560+D*.55),delay:o.delay||0,easing:'cubic-bezier(.4,.05,.3,1)',fill:'both'});
 an.onfinish=()=>{p.remove();if(to.isConnected){to.classList.add('land8');setTimeout(()=>to.classList.remove('land8'),650);}done();};});}

/* ---------- an earlier slide on demand ---------- */
let ov=null;
function closeOv(){if(ov){ov.remove();ov=null;}}
function openOv(html,cls){closeOv();ov=el8('div','ov8 '+(cls||''),`<div class="ovb"><button class="ovx" aria-label="סגירה">✕ סגירה</button>${html}</div>`);
 ov.addEventListener('click',e=>{e.stopPropagation();if(e.target===ov||e.target.closest('.ovx'))closeOv();});stage8.appendChild(ov);}
window.addEventListener('keydown',e=>{if(!ov)return;e.stopPropagation();if(e.key==='Escape'||e.key===' '||e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();closeOv();}},true);
document.addEventListener('click',e=>{const p=e.target.closest('.peek');
 if(p){e.preventDefault();e.stopPropagation();const d=p.dataset;openOv(`<div class="ovh"><b>מפגש <span class="n">${d.l}</span>, שקף <span class="n">${d.n}</span></b><span>${d.t}</span><a href="../lecture-${d.l}/presentation.html#${d.id}" target="_blank" rel="noopener">פתיחת המצגת בשקף הזה ↗</a></div><img src="peek/${d.l}-${d.id}.webp" alt="${d.t}">`,'pk');return;}
 const q=e.target.closest('.qpop');if(q){e.preventDefault();e.stopPropagation();const s=document.querySelector('#'+q.dataset.q+' .qsheet');if(s){openOv('<div class="qsheet" style="'+s.getAttribute('style')+'">'+s.innerHTML+'</div>','qq');ov.querySelectorAll('.st').forEach(x=>x.classList.add('show'));}}},true);

/* the sheet gives its explanation line room above the footer */
function trim8(host){const sl=host.closest('.slide'),w=host.querySelector('.xl-wrap'),f=sl.querySelector('.fb8')||sl.querySelector('.xl-fb');if(!sl.classList.contains('on')||!w||!f||!f.textContent.trim())return;
 const sr=stage8.getBoundingClientRect(),k=sr.width/1280||1,over=(f.getBoundingClientRect().bottom-sr.top)/k-679;if(over>0)w.style.maxHeight=Math.max(150,w.getBoundingClientRect().height/k-over)+'px';}
document.querySelectorAll('.x8 .xlq .sheet').forEach(h=>{const a=h.__api;if(!a)return;const r=a.render;a.render=()=>{trim8(h);r();};});

/* ---------- every demonstration step of a live sheet: the values fly from the cells a formula points at into its cell ---------- */
function refs8(f){const out=[];if(!f||f[0]!=='=')return out;const rx=/\$?([A-Z])\$?(\d+)(?::\$?([A-Z])\$?(\d+))?/g;let m;while((m=rx.exec(f))){const r1=+m[2]-1,c1=m[1].charCodeAt(0)-65;if(!m[3]){out.push(nameA(r1,c1));continue;}
  const r2=+m[4]-1,c2=m[3].charCodeAt(0)-65;for(let r=r1;r<=r2;r++)for(let c=c1;c<=c2;c++)out.push(nameA(r,c));}return [...new Set(out)];}
function afterStep(host){const api=host.__api;if(!api||NOFLY())return;const T=[...host.querySelectorAll('td.stp')].slice(0,8);T.forEach((t,i)=>{const R=refs8(api.raw(t.dataset.a)).filter(a=>typeof api.get(a)==='number').slice(0,9);if(!R.length)return;
  const sp=t.querySelector('span');if(sp)sp.style.visibility='hidden';let left=R.length;
  R.forEach((a,j)=>{const s=host.querySelector(`td[data-a="${a}"]`);fly8(s,t,(s&&s.textContent.trim())||num8(api.get(a)),colr(j),{delay:i*140+j*110}).then(()=>{if(!--left&&sp)sp.style.visibility='';});});});}
document.querySelectorAll('.xlq .sheet').forEach(h=>{const api=h.__api;if(!api||!api.stepNext)return;const o=api.stepNext;api.stepNext=()=>{o();afterStep(h);};
 h.addEventListener('click',e=>{if(e.target.closest('[data-x="step"]'))setTimeout(()=>afterStep(h),0);});});

/* ---------- the flying board ---------- */
document.querySelectorAll('.flyb').forEach(b=>{const cfg=JSON.parse(b.dataset.cfg),host=b.querySelector('.sheet'),say8=b.querySelector('.fb8'),cnt=b.querySelector('.cnt8'),top=b.querySelector('.txc'),sl=b.closest('.slide');
 const X={rows:cfg.rows,cols:cfg.cols,widths:cfg.widths,data:cfg.data,fmt:cfg.fmt,headRows:cfg.head||[],inputs:[],sty:cfg.sty,tools:false,maxh:2000};
 const api=XL.mount(host,X);host.__api=api;const cell=a=>host.querySelector(`td[data-a="${a}"]`);
 const T=cfg.mode==='post'?[].concat(...cfg.tx.map((t,i)=>t.none?[{tx:i,none:1,why:t.why,pk:t.pk}]:t.fx.map(f=>({...f,tx:i,a:f.col+t.row,why:f.why,pk:f.pk})))):cfg.mode==='ratio'?[].concat(...cfg.steps.map((s,i)=>s.srcs.map((x,j)=>({st:i,k:j,src:x})))):cfg.items.map(x=>({...x}));
 let done,pick=null,sign=1,cur=0,demo=false,busy=false,err=0;
 const secOf={};if(cfg.sections)Object.entries(cfg.sections).forEach(([k,s])=>{s.area.forEach(a=>secOf[a]=k);});
 const left=()=>T.filter((_,i)=>!done.has(i));
 function msg(h,c){say8.className='fb8 '+(c||'');say8.innerHTML=h;if(sl.classList.contains('on')&&window.__fitSheets)window.__fitSheets(sl);}
 function deco(){host.querySelectorAll('td').forEach(td=>{td.classList.remove('s8','p8','d8','t8','a8');});
  if(cfg.mode==='sort'){T.forEach((it,i)=>{const L=[it.lab,it.src].concat(it.more||[]);L.forEach(a=>{const t=cell(a);if(!t)return;t.classList.add('s8');if(done.has(i))t.classList.add('d8');if(pick===i)t.classList.add('p8');});});if(pick!=null)Object.keys(secOf).forEach(a=>cell(a).classList.add('t8'));}
  if(cfg.mode==='post'&&cur<cfg.tx.length){const r=cfg.tx[cur].row;for(let c=0;c<cfg.cols;c++){const t=cell(nameA(r-1,c));if(t)t.classList.add('a8');}}
  if(cfg.mode==='ratio'&&cur<cfg.steps.length){const s=cfg.steps[cur];const t=cell(s.cell);if(t)t.classList.add('p8');cfg.src.forEach(a=>{const c=cell(a);if(c&&api.get(a)!=null)c.classList.add('s8');});}
  cnt.innerHTML=`<span class="n">${T.length-left().length}</span> מתוך <span class="n">${T.length}</span>`;b.querySelector('.pg8 i').style.width=(100*(T.length-left().length)/T.length)+'%';}
 const r0=api.render;api.render=()=>{trim8(host);r0();deco();};
 function look(a){api.select(a);deco();}
 function card(){if(!top)return;if(cfg.mode==='post'){if(cur>=cfg.tx.length){top.innerHTML=`<div class="tt8"><b>כל העסקאות נרשמו.</b> ${cfg.done}</div>`;return;}const t=cfg.tx[cur],used=T.map((x,i)=>x.tx===cur&&done.has(i)?x.chip:null);
   top.innerHTML=`<div class="tt8"><b>עסקה <span class="n">${cur+1}</span>.</b> ${t.text}</div><div class="ch8">${t.chips.map((c,i)=>{const need=T.filter(x=>x.tx===cur&&x.chip===i).length,got=used.filter(u=>u===i).length;return `<button class="cp8${pick===i?' on':''}${got>=need?' off':''}" data-c="${i}" style="--cc:${colr(i)}">${c.h}</button>`;}).join('')}<span class="sg8"><button data-s="1" class="${sign>0?'on':''}">+ גדל</button><button data-s="-1" class="${sign<0?'on':''}">− קטן</button></span><button class="no8">אין מה לרשום</button></div>`;}
  if(cfg.mode==='ratio'){if(cur>=cfg.steps.length){top.innerHTML=`<div class="tt8"><b>כל החישובים מוכנים.</b> ${cfg.done}</div>`;return;}top.innerHTML=`<div class="tt8"><b>עכשיו:</b> ${cfg.steps[cur].ask}</div>`;}}
 const pkb=p=>p?` <button class="peek" data-l="${p[0]}" data-n="${p[1]}" data-id="${p[2]}" data-t="${p[3]}">📖 מפגש <span class="n">${p[0]}</span>, שקף <span class="n">${p[1]}</span></button>`:'';
 const wrongAt=a=>{err++;const t=cell(a);if(t){t.classList.add('no8c');setTimeout(()=>t.classList.remove('no8c'),500);}};
 function finish(){if(!left().length){demo=false;b.classList.add('fin8');setTimeout(()=>{msg('<b>✔ הלוח הושלם.</b> '+cfg.done,'ok');look(cfg.mode==='post'?nameA(cfg.rows-1,1):nameA(0,0));},NOFLY()?0:900);}}
 /* put item i in its place; the number travels first, and the sheet is updated when it lands */
 function place(i,from,quiet){const it=T[i];done.add(i);pick=null;const W=[];let tgt,txt,col='#1a73e8',src=from;
  if(cfg.mode==='sort'){const s=cfg.sections[it.to],free=s.slots.find(x=>api.raw(x[0])==null&&!resv.has(x[0]));resv.add(free[0]);W.push([free[0],api.get(it.lab)],[free[1],'='+(s.sg<0?'-':'')+it.src]);tgt=cell(free[1]);src=src||cell(it.src);txt=cell(it.src).textContent;col=s.col;}
  if(cfg.mode==='post'){if(it.none){W.push(['A'+cfg.tx[it.tx].row,cfg.tx[it.tx].lab]);tgt=null;}else{W.push([it.a,String(it.v)]);tgt=cell(it.a);src=src||top&&top.querySelector(`[data-c="${it.chip}"]`);txt=num8(it.v);col=colr(it.chip);}}
  if(cfg.mode==='ratio'){const s=cfg.steps[it.st],got=T.map((x,j)=>x.st===it.st&&done.has(j)?j:-1).filter(j=>j>=0).map(j=>T[j]).sort((x,y)=>x.k-y.k);W.push([s.cell,'='+got.map(x=>x.src).join('+')]);tgt=cell(s.cell);src=src||cell(it.src);txt=cell(it.src).textContent;col=colr(it.k);}
  const write=()=>{api.putMany(Object.fromEntries(W));if(W.length)look(W[W.length-1][0]);
   if(cfg.mode==='ratio'){const s=cfg.steps[it.st];if(T.every((x,j)=>x.st!==it.st||done.has(j))&&s.then)setTimeout(()=>{const t=cell(s.res);if(!quiet)s.from.forEach((a,j)=>fly8(cell(a),t,cell(a).textContent,colr(j+2),{dur:480}));setTimeout(()=>{api.putMany(s.then);look(s.res);if(s.back&&!quiet)fly8(cell(s.res),cell(s.back),cell(s.res).textContent,'#137a3e');},quiet||NOFLY()?0:500);},0);}
   deco();};
  const advance=()=>{if(cfg.mode==='post'){while(cur<cfg.tx.length&&T.every((x,j)=>x.tx!==cur||done.has(j)))cur++;sign=1;}if(cfg.mode==='ratio')while(cur<cfg.steps.length&&T.every((x,j)=>x.st!==cur||done.has(j)))cur++;};
  if(quiet){write();advance();return Promise.resolve();}
  busy=true;msg('<b>✔</b> '+(it.why||cfg.mode==='ratio'&&cfg.steps[it.st].why||'')+pkb(it.pk||cfg.mode==='ratio'&&cfg.steps[it.st].pk),'ok');
  return fly8(src,tgt,txt,col).then(()=>{write();const was=cur;advance();const nx=()=>{card();deco();busy=false;finish();};if(cfg.mode==='post'&&cur!==was&&!NOFLY()){card();b.classList.add('bal8');setTimeout(()=>b.classList.remove('bal8'),700);}nx();});}
 let resv=new Set();
 function reset(){done=new Set();resv=new Set();pick=null;sign=1;cur=0;demo=false;busy=false;err=0;b.classList.remove('fin8');Object.keys(api.sheet.raw).forEach(a=>{if(!(a in cfg.data))api.sheet.set(a,'');});Object.entries(cfg.data).forEach(([a,v])=>api.sheet.set(a,v));api.render();card();msg(cfg.start);deco();}
 function nextDemo(){if(busy)return;const i=T.findIndex((x,j)=>!done.has(j)&&(cfg.mode==='sort'||(cfg.mode==='post'?x.tx===cur:x.st===cur)));if(i<0)return;demo=true;if(cfg.mode==='post'&&!T[i].none){pick=T[i].chip;sign=T[i].v<0?-1:1;card();}if(cfg.mode==='sort'){pick=i;deco();}place(i);}
 function tryAt(a){if(busy)return;
  if(cfg.mode==='sort'){const k=secOf[a];if(pick==null){if(k)msg('קודם בוחרים סכום מהרשימה, ואז את הקבוצה שלו.','bad');return;}if(!k)return;const it=T[pick];if(it.to===k){place(pick);return;}wrongAt(a);msg(`<b>לא ${cfg.sections[k].name}.</b> ${(it.no&&it.no[k])||it.hint||'חזרו להגדרה, ונסו שוב.'}`+pkb(it.pk),'bad');return;}
  if(cfg.mode==='post'){if(cur>=cfg.tx.length)return;if(pick==null){msg('קודם לוחצים על סכום בכרטיס העסקה, ואז על העמודה.','bad');return;}const c=a[0],t=cfg.tx[cur];const i=T.findIndex((x,j)=>x.tx===cur&&!done.has(j)&&!x.none&&x.col===c&&x.chip===pick);
   if(i<0){wrongAt(c+t.row);msg(`<b>לא בעמודה הזו.</b> ${t.hint}`+pkb(t.pk),'bad');return;}if(T[i].v<0!==sign<0){wrongAt(c+t.row);msg(`<b>העמודה נכונה, הכיוון הפוך.</b> שאלו: אחרי העסקה, יש בחשבון הזה יותר או פחות?`,'bad');return;}place(i);return;}
  if(cur>=cfg.steps.length)return;const s=cfg.steps[cur],i=T.findIndex((x,j)=>x.st===cur&&!done.has(j)&&x.src===a);if(i>=0){place(i);return;}if(!cfg.src.includes(a))return;wrongAt(a);msg(`<b>לא הנתון הזה.</b> ${(s.no&&s.no[a])||s.hint}`+pkb(s.pk),'bad');}
 /* pointer: a click picks and a second click places; dragging from the list to the group works as well */
 let dr8=null;
 host.addEventListener('pointerdown',e=>{const td=e.target.closest('td');if(!td)return;e.preventDefault();e.stopPropagation();if(busy)return;const a=td.dataset.a;look(a);
  if(cfg.mode==='sort'){const i=T.findIndex((it,j)=>!done.has(j)&&(it.src===a||it.lab===a||(it.more||[]).includes(a)));if(i>=0){pick=i;deco();msg(`נבחר: <b>${api.get(T[i].lab)}</b>. לאיזו קבוצה? לחצו עליה, או גררו.`);dr8={x:e.clientX,y:e.clientY,g:null,t:cell(T[i].src).textContent};return;}}tryAt(a);},true);
 window.addEventListener('pointermove',e=>{if(!dr8)return;if(!dr8.g){if(Math.hypot(e.clientX-dr8.x,e.clientY-dr8.y)<8)return;dr8.g=el8('div','fly8 dg8');dr8.g.textContent=dr8.t;stage8.appendChild(dr8.g);}const sr=stage8.getBoundingClientRect(),k=sr.width/1280||1;dr8.g.style.transform=`translate(${(e.clientX-sr.left)/k-40}px,${(e.clientY-sr.top)/k-16}px)`;});
 window.addEventListener('pointerup',e=>{const d=dr8;dr8=null;if(!d||!d.g)return;d.g.remove();const t=document.elementFromPoint(e.clientX,e.clientY),td=t&&t.closest('td');if(td&&host.contains(td))tryAt(td.dataset.a);});
 ['mousedown','click','dblclick','contextmenu'].forEach(v=>host.addEventListener(v,e=>{if(e.target.closest('.xl-wrap')){e.stopPropagation();if(v!=='click')e.preventDefault();}},true));
 if(top)top.addEventListener('click',e=>{const c=e.target.closest('.cp8'),s=e.target.closest('[data-s]');if(busy)return;if(c&&!c.classList.contains('off')){pick=+c.dataset.c;card();msg('עכשיו: גדל או קטן, ולאיזו עמודה? לחצו על התא בשורה המודגשת.');}
  if(s){sign=+s.dataset.s;card();}
  if(e.target.closest('.no8')){const t=cfg.tx[cur];if(t.none)place(T.findIndex(x=>x.tx===cur));else msg('<b>יש מה לרשום.</b> משהו שיש לחברה, או שהיא חייבת, השתנה. '+t.hint,'bad');}});
 b.querySelector('.bar8').addEventListener('click',e=>{const x=e.target.closest('button');if(!x)return;const k=x.dataset.k;if(k==='next')nextDemo();if(k==='reset')reset();
  if(k==='row'&&!busy){if(cfg.mode==='sort'){return;}const c0=cur;(function go(){const i=T.findIndex((q,j)=>!done.has(j)&&(cfg.mode==='post'?q.tx:q.st)===c0);if(i<0){return;}if(NOFLY()){place(i);go();return;}place(i).then(()=>setTimeout(go,120));})();}
  if(k==='all'&&!busy){T.forEach((_,i)=>{if(!done.has(i))place(i,null,true);});setTimeout(()=>{card();api.render();finish();},NOFLY()?0:700);}});
 api.stepActive=()=>demo&&left().length>0;api.stepNext=nextDemo;api.buildPending=()=>false;
 new MutationObserver(()=>{if(!sl.classList.contains('on'))return;if(b.classList.contains('fin8')&&b.__was!==1){reset();}b.__was=1;}).observe(sl,{attributes:true,attributeFilter:['class']});
 new MutationObserver(()=>{if(!sl.classList.contains('on'))b.__was=0;}).observe(sl,{attributes:true,attributeFilter:['class']});
 b.__t8={T,tryAt,reset,state:()=>({left:left().length,err,cur}),pick:i=>{pick=i;},sign:s=>{sign=s;},all:()=>b.querySelector('[data-k="all"]').click()};
 reset();});

/* ---------- the envelope: five questions around every topic ---------- */
document.querySelectorAll('.env8').forEach(w=>{const tp=[...w.querySelectorAll('.tp8')],bs=[...w.querySelectorAll('[data-eq]')],out=w.querySelector('.eo8');let k=0,only=0;
 function paint(){tp.forEach(t=>{const q=t.dataset.q.split(' ').map(Number),lit=only?q.includes(only):q.some(x=>x<=k);t.classList.toggle('lit',lit);t.classList.toggle('dim',!!only&&!lit);});bs.forEach(x=>x.classList.toggle('on',only?+x.dataset.eq===only:+x.dataset.eq<=k));
  const c=tp.filter(t=>t.classList.contains('lit')).length;out.innerHTML=only?`שאלה <span class="n">${only}</span> נוגעת ב-<span class="n">${c}</span> נושאים. לחיצה על נושא פותחת את השקף שבו נלמד.`:k?`אחרי שאלה <span class="n">${k}</span>: <b><span class="n">${c}</span> מתוך <span class="n">${tp.length}</span></b> הנושאים מכוסים.${c===tp.length?' המעטפת סגורה.':''}`:'לחצו על שאלה, או ״הבא״, וראו אילו נושאים היא מקיפה.';}
 bs.forEach(x=>x.addEventListener('click',()=>{const q=+x.dataset.eq;only=only===q?0:q;paint();}));
 w.querySelector('.sheet').__api={stepActive:()=>k<5,stepNext:()=>{only=0;k++;paint();},render(){},buildAll(){}};
 w.__env={set:n=>{k=n;only=0;paint();}};paint();});
/* the same topics at the end: what do I still have to repeat? */
document.querySelectorAll('.chk8').forEach(w=>{const tp=[...w.querySelectorAll('.tk8')],out=w.querySelector('.ko8');let S={};try{S=JSON.parse(localStorage.getItem('colman8')||'{}');}catch(_){}
 function paint(){tp.forEach(t=>{t.classList.toggle('yes',S[t.dataset.id]===1);t.classList.toggle('rep',S[t.dataset.id]===2);});const r=tp.filter(t=>S[t.dataset.id]===2),y=tp.filter(t=>S[t.dataset.id]===1).length;
  out.innerHTML=`<div><b><span class="n">${y}</span></b> נושאים אצלי, <b><span class="n">${r.length}</span></b> לחזרה, מתוך <span class="n">${tp.length}</span>.</div>`+(r.length?'<div class="kl8">'+r.map(t=>t.dataset.p).join('')+'</div>':'<div>סמנו נושא פעם אחת: יודע/ת. פעמיים: לחזרה, והשקף המתאים יופיע כאן.</div>');}
 tp.forEach(t=>t.addEventListener('click',()=>{const i=t.dataset.id;S[i]=((S[i]||0)+1)%3;try{localStorage.setItem('colman8',JSON.stringify(S));}catch(_){}paint();}));paint();});

/* ---------- an open answer: write, reveal the marking scheme point by point, and score yourself ---------- */
document.querySelectorAll('.ow8').forEach(w=>{const ch=[...w.querySelectorAll('input[type=checkbox]')],o=w.querySelector('.os8'),ta=w.querySelector('textarea'),max=ch.reduce((t,c)=>t+ +c.dataset.p,0);
 const paint=()=>{o.innerHTML=`<span class="n">${ch.filter(c=>c.checked).reduce((t,c)=>t+ +c.dataset.p,0)}</span> מתוך <span class="n">${max}</span> נקודות`;};ch.forEach(c=>c.addEventListener('change',paint));paint();
 const key='colman8-'+w.id;try{ta.value=localStorage.getItem(key)||'';}catch(_){}ta.addEventListener('input',()=>{try{localStorage.setItem(key,ta.value);}catch(_){}});});
})();
