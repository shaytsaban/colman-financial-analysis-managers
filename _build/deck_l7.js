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
