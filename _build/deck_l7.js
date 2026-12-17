/* ===== meeting 7 on (2026-12-15): numbers count up as they appear, and the clickable decision map ===== */
(function(){
 /* ---------- a number that appears on a click counts up to its value (only on a single click, never when a slide opens with every step shown) ---------- */
 const NUMSEL='.ocard b.n,.ores b.n,.o-v .nvb,.cu';
 const calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
 function parse(t){const m=t.trim().match(/^([−-]?)(\d[\d,]*(?:\.\d+)?)$/);if(!m)return null;const s=m[2];const v=parseFloat(s.replace(/,/g,''));if(!isFinite(v)||v===0)return null;return{neg:m[1],v,dec:(s.split('.')[1]||'').length,comma:s.includes(',')};}
 function fmt(p,x){let s=x.toFixed(p.dec);if(p.comma){const q=s.split('.');s=q[0].replace(/\B(?=(\d{3})+(?!\d))/g,',')+(q[1]?'.'+q[1]:'');}return p.neg+s;}
 function count(el){if(el.__cu)return;const html=el.innerHTML,p=parse(el.textContent);if(!p)return;el.__cu=1;const t0=performance.now(),D=950;
  const end=()=>{if(el.__cu){el.innerHTML=html;el.__cu=0;}};setTimeout(end,D+80);/* the timer ends the count even where frames are paused (a hidden tab) */
  (function f(now){if(!el.__cu)return;const k=Math.min(1,(now-t0)/D),e=1-Math.pow(1-k,3);if(k<1){el.textContent=fmt(p,p.v*e);requestAnimationFrame(f);}else end();})(t0);}
 if(!calm&&window.MutationObserver){
  new MutationObserver(ms=>{const fresh=[];ms.forEach(m=>{const t=m.target;if(t.classList&&t.classList.contains('st')&&t.classList.contains('show')&&!(m.oldValue||'').split(/\s+/).includes('show'))fresh.push(t);});
   if(!fresh.length)return;const steps=new Set(fresh.map(t=>t.dataset.n));const on=document.querySelector('.slide.on');
   if(steps.size!==1||!on||fresh.some(t=>!on.contains(t)))return;
   fresh.forEach(t=>{(t.matches(NUMSEL)?[t]:[...t.querySelectorAll(NUMSEL)]).forEach(count);});
  }).observe(document.getElementById('stage'),{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});
 }
 /* ---------- decision map: a question lights its path, step by step, and opens its answer ---------- */
 document.querySelectorAll('.dmap').forEach(dm=>{
  const qs=[...dm.querySelectorAll('.dm-q')],ans=[...dm.querySelectorAll('.dm-a')];let tm=[];
  function pick(b){tm.forEach(clearTimeout);tm=[];qs.forEach(x=>x.classList.toggle('on',x===b));
   dm.querySelectorAll('.lit').forEach(e=>e.classList.remove('lit'));ans.forEach(a=>a.classList.remove('on'));
   const path=b.dataset.path.split(' ');
   path.forEach((k,i)=>tm.push(setTimeout(()=>dm.querySelectorAll('[data-k="'+k+'"]').forEach(e=>e.classList.add('lit')),calm?0:i*260)));
   tm.push(setTimeout(()=>{const a=dm.querySelector('.dm-a[data-a="'+b.dataset.a+'"]');a&&a.classList.add('on');},calm?0:path.length*260));}
  qs.forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();pick(b);}));
  /* a click on a node of the map picks the first question that ends there */
  dm.querySelectorAll('[data-leaf]').forEach(n=>n.addEventListener('click',e=>{e.stopPropagation();const b=qs.find(x=>x.dataset.a===n.dataset.leaf);b&&pick(b);}));
 });
})();
/* ===== active layer (17.12.2026): guess first, try it yourself, decide like the bank, the cash-cycle lab ===== */
(function(){
 const on=(sel,fn)=>document.addEventListener('click',e=>{const b=e.target.closest(sel);if(!b)return;e.stopPropagation();fn(b);},true);
 /* guess: the right option lights green, a wrong pick red, and the line under it opens */
 on('.gq-b',b=>{const g=b.closest('.gq');if(g.classList.contains('done'))return;g.classList.add('done');const a=+g.dataset.a;
  g.querySelectorAll('.gq-b').forEach((x,i)=>{if(i===a)x.classList.add('ok');});b.classList.add(+b.dataset.i===a?'pick':'bad');});
 /* try: results only; a cue on the first miss, the answer and why on the second */
 function check(t){const inp=t.querySelector('.ty-i'),m=t.querySelector('.ty-m');const v=parseFloat((inp.value||'').replace(/[,\s]/g,'').replace('−','-'));
  if(isNaN(v)){m.className='ty-m';m.textContent='כתבו מספר, ואז ״בדיקה״';return;}
  if(Math.abs(v-(+t.dataset.v))<=(+t.dataset.tol)){m.className='ty-m ok';m.textContent=t.closest('.exit7')?'נכון!':'נכון! עכשיו לחצו ״הבא״ ובדקו את הדרך';t.classList.add('done');return;}
  const k=(+t.dataset.miss||0)+1;t.dataset.miss=k;m.className='ty-m '+(k<2?'cue':'bad');m.innerHTML=t.querySelector(k<2?'.ty-cue':'.ty-why').innerHTML;}
 on('.ty-b',b=>check(b.closest('.ty')));
 document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.classList&&e.target.classList.contains('ty-i')){e.preventDefault();e.stopPropagation();check(e.target.closest('.ty'));}},true);
 /* the bank reads Gal: each row asks "better, worse or flat?" before its chip shows */
 document.querySelectorAll('#s-g7read .rd7 .dch').forEach(ch=>{const a=ch.classList.contains('dc-g')?'g':ch.classList.contains('dc-r')?'r':'n';
  const w=document.createElement('span');w.className='dq';w.dataset.a=a;w.innerHTML='<button type="button" data-v="g" title="לטובה" aria-label="לטובה">👍</button><button type="button" data-v="r" title="לרעה" aria-label="לרעה">👎</button><button type="button" data-v="n" title="יציב" aria-label="יציב">😐</button>';
  ch.parentNode.insertBefore(w,ch);ch.classList.add('dq-h');const m=ch.closest('td')&&ch.closest('td').nextElementSibling;m&&m.classList.add('dq-wait');});
 on('.dq button',b=>{const w=b.closest('.dq');const ch=w.nextElementSibling;const ok=b.dataset.v===w.dataset.a;w.innerHTML='<i class="dq-m '+(ok?'ok':'bad')+'">'+(ok?'✓':'✗')+'</i>';ch&&ch.classList.remove('dq-h');const m=ch&&ch.closest('td').nextElementSibling;m&&m.classList.remove('dq-wait');});
 document.querySelectorAll('#s-g7read .rd7 th').forEach(th=>{if(th.textContent.trim()==='הכיוון')th.textContent='לטובה או לרעה?';});
 /* warning signals: "at Gal?" per card, before the stamps */
 document.querySelectorAll('#s-signals .gstamp').forEach(st=>{const w=document.createElement('span');w.className='sq';w.dataset.a=st.classList.contains('y')?'y':'no';
  w.innerHTML='<button type="button" data-v="y">יש אצל גל</button><button type="button" data-v="no">אין</button>';st.parentNode.insertBefore(w,st);});
 on('.sq button',b=>{const w=b.closest('.sq');const ok=b.dataset.v===w.dataset.a;const st=w.nextElementSibling;w.classList.add('sq-done');w.innerHTML='<i class="dq-m '+(ok?'ok':'bad')+'">'+(ok?'✓':'✗')+'</i>';st&&st.classList.add('sq-on');});
 /* the cash-cycle lab */
 document.querySelectorAll('.lab7').forEach(L=>{const P=JSON.parse(L.dataset.p);let cur=0;const R=k=>L.querySelector('input[data-k="'+k+'"]');
  const pct=d=>Math.max(0,Math.min(100,d/3))+'%';
  function draw(){const i=+R('i').value,u=+R('u').value,s=+R('s').value,c=i+u-s,p=P[cur];
   ['i','u','s'].forEach(k=>L.querySelector('.lb-v[data-k="'+k+'"]').textContent=R(k).value);
   const si=L.querySelector('.lb-si'),su=L.querySelector('.lb-su'),g=L.querySelector('.lb-gap');
   si.style.left='0%';si.style.width=pct(i);su.style.left=pct(i);su.style.width=pct(u);
   L.querySelector('.lb-ms').style.left=pct(s);L.querySelector('.lb-mu').style.left=pct(i+u);
   g.style.left=pct(Math.min(s,i+u));g.style.width=pct(Math.abs(c));g.classList.toggle('neg',c<0);
   const cb=L.querySelector('.lb-c');cb.textContent=c<0?'−'+(-c):String(c);cb.classList.toggle('neg',c<0);
   L.querySelector('.lb-mn').textContent=p.c?(c>0?'כסף תקוע: כ-'+Math.round(c*p.c)+' אלפי ש״ח':'אין כסף תקוע'):'';
   L.querySelector('.lb-msg').textContent=c>0?p.n+' מממנת '+c+' ימים בעצמה, או בבנק.':c<0?'הספקים והלקוחות מממנים את '+p.n+' במשך '+(-c)+' ימים.':'הכסף חוזר בדיוק ביום שמשלמים לספק.';
   L.querySelectorAll('.lb-ch li').forEach(li=>{const pp=+li.dataset.p;if(li.classList.contains('ok'))return;
    let hit=false;try{hit=(pp<0||pp===cur)&&Function('c','i','u','s','return '+li.dataset.t)(c,i,u,s);}catch(e){}if(hit)li.classList.add('ok');});}
  function load(k){cur=k;const p=P[k];R('i').value=p.i;R('u').value=p.u;R('s').value=p.s;L.querySelectorAll('.lb-p').forEach((b,j)=>b.classList.toggle('on',j===k));draw();}
  L.querySelectorAll('.lb-p').forEach((b,j)=>b.addEventListener('click',e=>{e.stopPropagation();load(j);}));
  L.querySelectorAll('input[type=range]').forEach(r=>{r.addEventListener('input',draw);r.addEventListener('keydown',e=>e.stopPropagation());r.addEventListener('click',e=>e.stopPropagation());});
  load(0);});
})();
