/* Lesson 9 on: a cartoon is drawn in front of the class. Each group (g.ck) is outlined by a moving pencil, and then coloured. A click on the
   cartoon draws it again. The switch of the boards (✏️) and ?still show it complete at once; so do print and reduced motion. */
(function(){
 const NS='http://www.w3.org/2000/svg',L=[...document.querySelectorAll('svg.cmk')];if(!L.length)return;
 const still=()=>{return !!window.__penOff||/[?&](still|slides)\b/.test(location.search)||matchMedia('(prefers-reduced-motion: reduce)').matches;};
 const kill=v=>{v.__id=(v.__id||0)+1;v.querySelectorAll('.pct').forEach(e=>e.remove());v.querySelectorAll('[data-dw]').forEach(e=>{e.setAttribute('style',e.dataset.dw);e.removeAttribute('data-dw');});v.querySelectorAll('g.ck').forEach(g=>{g.style.opacity='';g.style.transition='';});v.classList.remove('w8');};
 async function draw(v){
  kill(v);if(still())return;
  const id=v.__id,ok=()=>v.__id===id&&v.isConnected&&v.closest('.slide').classList.contains('on');v.classList.add('w8');
  const pc=document.createElementNS(NS,'g');pc.setAttribute('class','pct');
  pc.innerHTML='<g transform="scale('+(+v.dataset.pk||1)+')"><path d="M0 0L5 -15L13 -9z" fill="#f4d9b0" stroke="#33405e" stroke-width="1.2"/><path d="M0 0L2 -6L5 -3.500z" fill="#33405e"/><path d="M5 -15L31 -55L39 -49L13 -9z" fill="#f0b429" stroke="#8a5a00" stroke-width="1.2"/><path d="M31 -55L35 -61L43 -55L39 -49z" fill="#ef8f8f" stroke="#a34848" stroke-width="1.2"/></g>';
  v.appendChild(pc);const root=v.getCTM().inverse();
  for(const g of v.querySelectorAll('g.ck')){
   const fl=[...g.querySelectorAll('[data-f]')];fl.forEach(e=>{e.dataset.dw=e.getAttribute('style')||'';e.style.opacity='0';});const sh=[...g.querySelectorAll('path,rect,circle,ellipse,line')].filter(e=>!e.dataset.f).map(e=>{let n=0;try{n=e.getTotalLength();}catch(x){}return{e,n};}).filter(o=>o.n>3),tx=[...g.querySelectorAll('text')];
   const T=sh.reduce((a,o)=>a+o.n,0),D=1.45*Math.min(+g.dataset.d||1700,Math.max(280,T*.62));
   sh.forEach(o=>{const c=getComputedStyle(o.e),s=o.e.getAttribute('style')||'';o.e.dataset.dw=s;const has=c.stroke!=='none';
    o.e.style.cssText=s+';fill-opacity:0;stroke:'+(has?c.stroke:'#33405e')+';stroke-width:'+(has?c.strokeWidth:'1.2px')+';stroke-dasharray:'+o.n+' '+(o.n+9)+';stroke-dashoffset:'+o.n;});
   tx.forEach(t=>{t.dataset.dw=t.getAttribute('style')||'';t.style.opacity='0';});
   g.style.opacity='1';
   await new Promise(done=>{let t0=0;const f=t=>{if(!ok())return done();if(!t0)t0=t;let left=T*Math.min(1,(t-t0)/D),cur=null;
     for(const o of sh){const d=Math.min(o.n,left);left-=d;o.e.style.strokeDashoffset=o.n-d;if(d>0)cur=[o,d];if(left<=0)break;}
     if(cur){const p=cur[0].e.getPointAtLength(cur[1]),m=root.multiply(cur[0].e.getCTM());pc.setAttribute('transform','translate('+(m.a*p.x+m.c*p.y+m.e)+' '+(m.b*p.x+m.d*p.y+m.f)+')');}
     if(t-t0<D)requestAnimationFrame(f);else done();};requestAnimationFrame(f);});
   if(!ok())break;
   sh.forEach(({e})=>{const s=e.dataset.dw;e.style.cssText=s+';transition:fill-opacity .35s;fill-opacity:0';e.getBoundingClientRect();e.style.cssText=s+';transition:fill-opacity .35s;fill-opacity:'+(e.getAttribute('fill-opacity')||1);});
   tx.forEach(t=>{t.style.cssText=t.dataset.dw+';transition:opacity .3s;opacity:1';});fl.forEach(t=>{t.style.cssText=t.dataset.dw+';transition:opacity .45s;opacity:1';});
   await new Promise(r=>setTimeout(r,+g.dataset.w||260));if(!ok())break;}
  if(v.__id===id)kill(v);
 }
 L.forEach(v=>{const s=v.closest('.slide'),st=v.closest('.st'),live=()=>s.classList.contains('on')&&(!st||st.classList.contains('show'));let was=false;
  const chk=()=>{const n=live();if(n&&!was){was=true;draw(v);}else if(!n&&was){was=false;kill(v);}else if(!n&&!still())v.classList.add('w8');};
  const mo=new MutationObserver(chk);mo.observe(s,{attributes:true,attributeFilter:['class']});if(st)mo.observe(st,{attributes:true,attributeFilter:['class']});
  v.addEventListener('click',e=>{e.stopPropagation();draw(v);});chk();});
 addEventListener('beforeprint',()=>L.forEach(kill));
})();
