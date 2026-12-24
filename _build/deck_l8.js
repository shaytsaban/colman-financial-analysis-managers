
/* ===================== meeting 8 (Shay, 21.12.2026): flying boards on a live sheet, earlier slides on demand, the envelope of topics, open answers ===================== */
(function(){
const stage8=document.getElementById('stage'),NOFLY=()=>!!window.__noFly||matchMedia('(prefers-reduced-motion: reduce)').matches;
const el8=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;};
const num8=v=>(v<0?'−':'')+Math.abs(v).toLocaleString('en-US',{maximumFractionDigits:2});
const colr=i=>['#1a73e8','#c8371f','#7b2fb5','#137a3e','#b85c00','#00798c','#ad1457'][i%7];
const parseA=a=>{const m=/^\$?([A-Z]+)\$?(\d+)$/.exec(a);return m?{c:m[1].charCodeAt(0)-65,r:+m[2]-1}:null;};
const nameA=(r,c)=>String.fromCharCode(65+c)+(r+1);

/* ---------- the motion engine (23.12.2026) ----------
   The sheet always holds its final state first. The motion only covers the new numbers, and uncovers each one when its value lands.
   So a click in the middle of a flight, leaving the slide, printing or resizing just removes the cover: nothing can be lost or doubled.
   Timers drive the order (they run in a hidden tab too); only transform and opacity move. */
const C8={add:'#1a5fb4',sub:'#c4421f',den:'#a86703',res:'#137a3e',ink:'#1b2d55',warn:'#d9981e'};
const MO=(function(){
 let M=null,slow=false,L=null;
 const lay=()=>{if(!L){L=el8('div','mo8');L.setAttribute('aria-hidden','true');stage8.appendChild(L);}return L;};
 const off=()=>NOFLY()||document.hidden;
 const isBox=e=>e&&!e.nodeType&&e.w!=null;
 /* the place of an element, of several together, or of a ready box, in the 1280 x 720 units of the stage */
 function box(es){es=(Array.isArray(es)?es:[es]).filter(Boolean);if(es.length===1&&isBox(es[0]))return es[0];const s=stage8.getBoundingClientRect(),k=s.width/1280||1;let a=1e9,b=1e9,c=-1e9,d=-1e9;
  es.forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||!r.height)return;a=Math.min(a,r.left);b=Math.min(b,r.top);c=Math.max(c,r.right);d=Math.max(d,r.bottom);});
  return a>c?null:{x:(a-s.left)/k,y:(b-s.top)/k,w:(c-a)/k,h:(d-b)/k};}
 const shot=host=>{const m=new Map();host.querySelectorAll('td').forEach(t=>m.set(t.dataset.a,{t:t.textContent,n:!!t.querySelector('span')}));return m;};
 const write=(td,x)=>{td.innerHTML=x.n?`<span dir="ltr">${esc(x.t)}</span>`:esc(x.t);};
 const val=t=>{t=t.trim();if(t==='-')return {v:0,d:0,z:1};const m=/^(\()?([−-])?([\d,]+)(?:\.(\d+))?(%)?\)?$/.exec(t);if(!m)return null;const v=parseFloat(m[3].replace(/,/g,'')+(m[4]?'.'+m[4]:''));return {v:m[1]||m[2]?-v:v,d:(m[4]||'').length,p:m[5]||''};};
 const show=(v,q,acc)=>{const d=q.d,t=Math.abs(v).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d})+(q.p||'');return acc?(Math.abs(v)<.5?'-':v<0?`(${t})`:t):(v<0&&/[1-9]/.test(t)?'−':'')+t;};

 function stop(){const m=M;if(!m)return false;M=null;m.alive=false;m.tm.forEach(clearTimeout);m.mask.clear();if(L)L.textContent='';if(m.o.end)m.o.end();if(m.api)m.api.render();return true;}
 function play(o){stop();if(o.skip||off()){if(o.end)o.end();if(o.api)o.api.render();return;}
  const api=o.api,host=o.host,wrap=api&&host.querySelector('.xl-wrap'),cells={};
  const me={o,api,host,alive:true,f:1,q:1,tm:new Set(),mask:new Map(),rings:new Set(),top:null};
  const T=ms=>ms*(slow?1.8:1)*me.f*me.q;me.T=T;
  me.cell=a=>cells[a]||(cells[a]=host.querySelector(`td[data-a="${a}"]`));
  me.wait=ms=>new Promise(r=>me.later(ms,r));
  me.later=(ms,fn)=>{if(!me.alive)return;const t=setTimeout(()=>{me.tm.delete(t);if(me.alive)fn();},T(ms));me.tm.add(t);};
  me.anim=(e,fr,ms,ease,delay)=>e.animate(fr,{duration:Math.max(1,T(ms)),delay:T(delay||0),easing:ease||'ease-out',fill:'both'});
  /* what a cell shows until its value lands */
  me.put=(a,x)=>{me.mask.set(a,x);const t=me.cell(a);if(t)write(t,x);};
  me.hide=a=>me.put(a,{t:'',n:false});
  /* scrolling: a cell under the frozen header, or below the edge of the sheet, is not a place to fly to */
  const headH=()=>{const g=wrap.querySelector('table');return g.tHead.offsetHeight+[...new Set([...g.querySelectorAll('td.frz')].map(t=>t.parentElement))].reduce((s,r)=>s+r.offsetHeight,0);};
  me.vis=a=>{const t=me.cell(a);if(!t)return false;if(t.classList.contains('frz'))return true;const r=t.parentElement,s=wrap.scrollTop;return r.offsetTop>=s+headH()-3&&r.offsetTop+r.offsetHeight<=s+wrap.clientHeight+7;};
  const els=es=>(Array.isArray(es)?es:[es]).map(e=>typeof e==='string'?(me.vis(e)?me.cell(e):null):e).filter(Boolean);me.els=els;
  const span=as=>{const R=as.map(me.cell).filter(t=>t&&!t.classList.contains('frz')).map(t=>t.parentElement);return R.length?[Math.min(...R.map(r=>r.offsetTop)),Math.max(...R.map(r=>r.offsetTop+r.offsetHeight))]:null;};
  me.view=async(as,must)=>{let s=span(as);if(!s)return;const H=headH(),h=wrap.clientHeight;if(s[1]-s[0]>h-H)s=span(must||as.slice(0,1))||s;const a=wrap.scrollTop;let b=a;if(s[0]<a+H)b=s[0]-H;else if(s[1]>a+h)b=s[1]-h;b=Math.max(0,Math.min(wrap.scrollHeight-h,b));me.top=a;if(Math.abs(b-a)<3)return;
   for(let i=1;i<=12;i++){const q=i/12;wrap.scrollTop=me.top=a+(b-a)*q*q*(3-2*q);me.rings.forEach(seat);await me.wait(20);}await me.wait(70);};
  /* a frame around a cell, a group or a button */
  function seat(r){const b=box(els(r.es)),s=r.e.style;if(!b){s.display='none';return;}s.display='';s.left=b.x-1+'px';s.top=b.y-1+'px';s.width=b.w+2+'px';s.height=b.h+2+'px';}
  me.ring=(es,c,cls)=>{const e=el8('div','rg8 '+(cls||''));e.style.setProperty('--c',c);lay().appendChild(e);const r={e,es,off:ms=>{if(!me.rings.delete(r))return;me.anim(e,[{opacity:1},{opacity:0}],ms||200);me.later((ms||200)+20,()=>e.remove());}};me.rings.add(r);seat(r);me.anim(e,[{opacity:0},{opacity:1}],180);return r;};
  me.pulse=(es,c,cls,ms)=>{const r=me.ring(es,c,'fl '+(cls||''));me.anim(r.e,[{opacity:0},{opacity:1,offset:.18},{opacity:.95,offset:.5},{opacity:0}],ms||620,'linear');me.later((ms||620)+20,()=>{me.rings.delete(r);r.e.remove();});};
  /* a value that travels */
  me.pill=(h,c,cls)=>{const p=el8('div','fly8 '+(cls||''),h);if(c)p.style.background=c;lay().appendChild(p);p.w8=p.offsetWidth;p.h8=p.offsetHeight;return p;};
  me.go=async(p,from,to,o)=>{o=o||{};const a=box(els(from)),b=box(els(to));if(!a||!b){p.remove();return false;}
   const w=p.w8,h=p.h8,x0=a.x+a.w/2-w/2,y0=a.y+a.h/2-h/2,pt=o.part||1,x1=x0+(b.x+b.w/2-w/2-x0)*pt,y1=y0+(b.y+b.h/2-h/2-y0)*pt,D=Math.hypot(x1-x0,y1-y0),up=o.flat?0:5,s0=o.flat?1:1.1;
   const P=(x,y,s)=>`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)})`;
   if(!o.flat){me.anim(p,[{transform:P(x0,y0,.92),opacity:0},{transform:P(x0,y0-up,s0),opacity:1}],170);await me.wait(170+(o.hold==null?90:o.hold));}
   const arc=o.arc!=null?o.arc:Math.abs(y1-y0)<14?Math.min(10,D*.05):Math.min(74,12+D*.12),ms=o.ms||Math.max(o.min||420,Math.min(1080,360+D*.74)),fr=[];
   for(let i=0;i<=14;i++){const t=i/14;fr.push({transform:P(x0+(x1-x0)*t,y0-up*(1-t)+(y1-y0)*t-4*arc*t*(1-t),s0+(1-s0)*t),opacity:1});}
   me.anim(p,fr,ms,'cubic-bezier(.42,.03,.3,1)');const f=p.querySelectorAll('.fc8');if(f.length===2){me.anim(f[0],[{opacity:1},{opacity:0}],140,'linear',ms*.62);me.anim(f[1],[{opacity:0},{opacity:1}],140,'linear',ms*.62);}
   p.at8={x:x1,y:y1,w,h};await me.wait(ms);return true;};
  me.drop=(p,ms)=>{me.anim(p,[{opacity:1},{opacity:0}],ms||150,'linear');me.later((ms||150)+20,()=>p.remove());};
  /* the value is in its cell */
  me.land=(as,snap,p,c)=>{as.forEach(a=>me.put(a,snap.get(a)));me.pulse(as,c||C8.res,'in');if(p)me.drop(p);if(me.o.said)me.o.said();};
  me.count=async(a,x,ms)=>{const c=me.mask.get(a)||{t:me.cell(a).textContent},p=val(c.t),q=val(x.t);if(!p||!q||p.v===q.v||!me.vis(a)){me.put(a,x);return;}const acc=/^acc/.test(api.fmtAt(a)),d=q.z?p:q,n=7;
   for(let i=1;i<n;i++){const e=1-Math.pow(1-i/n,2);me.put(a,{t:show(p.v+(q.v-p.v)*e,d,acc),n:true});await me.wait((ms||300)/n);}me.put(a,x);};
  /* a small tag with a number, under a row or above it */
  me.tag=(es,h,c,o)=>{o=o||{};const b=box(els(es));if(!b)return;const e=el8('div','tg9 '+(o.cls||''),h);e.style.setProperty('--c',c);lay().appendChild(e);const w=e.offsetWidth,t=e.offsetHeight,wb=wrap?box(wrap):null,low=wb&&b.y+b.h+t+5>wb.y+wb.h,x=(o.x!=null?o.x:b.x+b.w/2)-w/2,y=low?b.y-t-5:b.y+b.h+5;e.style.left=x+'px';e.style.top=y+'px';me.anim(e,[{opacity:0,transform:`translateY(${low?8:-8}px)`},{opacity:1,transform:'none'}],220);return e;};

  /* a value that landed goes on to its subtotal, the subtotal to the next total, and so on to the control row */
  me.chain=async(roots,prev,next,o)=>{o=o||{};const R=new Set(roots),ch=[...next.keys()].filter(a=>prev.get(a).t!==next.get(a).t&&!R.has(a)&&(api.raw(a)||'')[0]==='='),S=new Set(ch),refs={},lv={};
   ch.forEach(a=>{refs[a]=refs8(api.raw(a)).filter(x=>R.has(x)||S.has(x));});const lev=a=>R.has(a)?0:lv[a]!=null?lv[a]:(lv[a]=1,lv[a]=1+Math.max(0,...refs[a].map(lev)));ch.forEach(lev);
   const jobs=[],max=Math.max(0,...ch.map(a=>lv[a]));for(let l=1;l<=max;l++){const A=ch.filter(a=>lv[a]===l);
    await Promise.all(A.map(async a=>{const s=refs[a].slice().sort((x,y)=>lev(y)-lev(x)).find(me.vis);if(!s||!me.vis(a))return;const d=l===1&&o.delta&&o.delta(a),p=me.pill(d||'',o.c||C8.ink,d?'sm8':'dot8'),at=x=>{const b=box(me.cell(x));return d?b:{x:b.x+1,y:b.y,w:16,h:b.h};};await me.go(p,at(s),at(a),{flat:1,arc:d?null:6,ms:d?360:230});me.drop(p,90);}));
    A.forEach(a=>{me.pulse([a],o.c||C8.ink,'th');jobs.push(me.count(a,next.get(a),280));});await me.wait(80);}
   await Promise.all(jobs);};

  /* a formula worked out beside its cell: every operand flies to its place in the expression (a numerator above, a denominator below), then the result drops into the cell */
  me.calc=async(a,next,o)=>{o=o||{};const E=expr8(api,a,x=>(next.get(x)||{}).t||'');if(!E){await me.light([a],next);return;}
   const src=[...new Set([].concat(...E.L.map(l=>l.cells)))];await me.view([a,...src],src);
   const e=E.el,res=el8('b','v8 rs8'),eq=el8('span','o8','=');let rt=(next.get(a)||{}).t||'';if(rt==='-')rt='0';res.textContent=rt;e.append(eq,res);[res,...e.querySelectorAll('.o8,.k8')].forEach(x=>x.style.opacity=0);E.L.forEach(l=>l.el.classList.add('gh8'));lay().appendChild(e);
   const W=e.offsetWidth,H=e.offsetHeight,wb=box(wrap),tb=box(els(a))||{x:wb.x+wb.w/2,y:wb.y+wb.h/2,w:0,h:0},sb=src.filter(me.vis).map(x=>box(me.cell(x))),av=[...sb.map(b=>[b,4]),[tb,9],...(o.keep||[]).filter(me.vis).map(x=>[box(me.cell(x)),2])];
   const cx=tb.x+tb.w/2-W/2,cy=tb.y+tb.h/2-H/2,cand=[[cx,tb.y+tb.h+12],[cx,tb.y-H-12],[tb.x-W-14,cy],[tb.x+tb.w+14,cy],[tb.x-W*.75,tb.y+tb.h+12],[tb.x-W*.75,tb.y-H-12],[tb.x+tb.w*.6,tb.y+tb.h+12],[tb.x+tb.w*.6,tb.y-H-12],[tb.x-W-14,tb.y+tb.h+30],[tb.x+tb.w+14,tb.y+tb.h+30],[tb.x-W-14,tb.y-H-30],[tb.x+tb.w+14,tb.y-H-30]];
   let best=null,bs=1e9;cand.forEach((c,i)=>{const x=Math.max(20,Math.min(1260-W,c[0])),y=Math.max(96,Math.min(678-H,c[1]));let s=i*60+Math.hypot(x-cx,y-cy);av.forEach(([b,k])=>{const ox=Math.min(x+W+4,b.x+b.w)-Math.max(x-4,b.x),oy=Math.min(y+H+4,b.y+b.h)-Math.max(y-4,b.y);if(ox>0&&oy>0)s+=ox*oy*k;});if(s<bs){bs=s;best=[x,y];}});
   e.style.left=best[0]+'px';e.style.top=best[1]+'px';me.anim(e,[{opacity:0},{opacity:1}],190);
   const tr=me.ring([a],C8.ink,'tgt'),rs=[];const on=x=>me.anim(x,[{opacity:0},{opacity:1}],140);
   const jobs=E.L.map((l,i)=>(async()=>{await me.wait(120+i*250);const s=l.cells.filter(me.vis);if(s.length){rs.push(me.ring(s,C8[l.role]));const p=me.pill(esc(l.t),C8[l.role],'v9');await me.go(p,s,l.el,{hold:40,min:380});p.remove();}l.el.classList.remove('gh8');l.pre.forEach(on);})());
   await Promise.all(jobs);E.post.forEach(on);await me.wait(170);on(eq);me.anim(res,[{opacity:0,transform:'scale(.7)'},{opacity:1,transform:'scale(1.12)',offset:.6},{opacity:1,transform:'none'}],280);await me.wait(420);
   if(!me.vis(a)){await me.view([a]);tr.off();}
   const p=me.pill(esc(rt),C8.res,'v9');me.later(120,()=>me.drop(e,200));rs.forEach(r=>r.off());await me.go(p,res,a,{flat:1,arc:0,min:300});me.land([a],next,p);tr.off();await me.wait(o.last?120:200);};

  /* the same calculation repeated down or across: one value after another, straight to its cell. A fixed cell ($) stays lit instead of flying. */
  me.light=async(list,next)=>{const Q=list.map(a=>{const E=expr8(api,a,x=>(next.get(x)||{}).t||'',true);return {a,L:E?E.L.filter(l=>l.cells.length):[]};}),all=[...new Set([].concat(...Q.map(q=>[q.a,...[].concat(...q.L.map(l=>l.cells))])))];await me.view(all,list);
   const fix=[...new Set([].concat(...Q.map(q=>[].concat(...q.L.filter(l=>l.fix).map(l=>l.cells)))))],fr=fix.map(a=>me.ring([a],C8.den)),one=Q.length===1;
   const jobs=Q.map((q,i)=>(async()=>{await me.wait(i*230);const tr=me.ring([q.a],C8.ink,'tgt'),tb=me.vis(q.a)&&box(me.cell(q.a)),F=q.L.filter(l=>!l.fix&&l.cells.some(me.vis)).map(l=>({l,b:box(l.cells.filter(me.vis).map(me.cell))}));
    if(tb){const dir=q.L.length===1,D=x=>Math.hypot(x.b.x+x.b.w/2-tb.x-tb.w/2,x.b.y-tb.y);F.sort((x,y)=>D(x)-D(y));const nt=(next.get(q.a)||{}).t;
     await Promise.all(F.map(async(x,j)=>{await me.wait(j*150);const l=x.l,s=l.cells.filter(me.vis),r=dir?me.ring(s,C8[l.role]):null,flip=dir&&nt&&nt!==l.t&&val(nt)&&val(l.t)&&Math.abs(val(nt).v)===Math.abs(val(l.t).v),p=me.pill(flip?`<span class="fc8">${esc(l.t)}</span><span class="fc8 b">${esc(nt)}</span>`:esc(l.t),C8[l.role],'v9'+(flip?' fx8':''));
      await me.go(p,s,q.a,one&&dir?{hold:180,min:620}:{hold:0,min:330,ms:dir?null:Math.max(330,Math.min(720,300+D(x)*.55))});if(r)r.off();me.drop(p,110);}));}
    me.land([q.a],next,null);tr.off();})());
   await Promise.all(jobs);fr.forEach(r=>r.off());await me.wait(160);};

  M=me;if(o.hold)o.hold(me);if(api)api.render();
  o.run(me).then(()=>{if(M===me)stop();},e=>{(window.__mo8=window.__mo8||[]).push(String(e&&e.stack||e));if(M===me)stop();});}

 /* after any redraw of the sheet the covers go back on, and the scroll position stays */
 function cover(host){if(!M||M.host!==host||!M.api)return;M.mask.forEach((x,a)=>{const t=host.querySelector(`td[data-a="${a}"]`);if(t)write(t,x);});const br=host.classList.contains('air8')&&host.querySelector('.xl-bar');if(br&&br.value[0]!=='=')br.value='';if(M.top!=null){const w=host.querySelector('.xl-wrap');if(Math.abs(w.scrollTop-M.top)>1)w.scrollTop=M.top;}}
 ['beforeprint','resize'].forEach(v=>window.addEventListener(v,stop));document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});matchMedia('print').addEventListener('change',stop);
 new MutationObserver(()=>{if(M&&M.o.sl&&!M.o.sl.classList.contains('on'))stop();}).observe(stage8,{subtree:true,attributes:true,attributeFilter:['class']});
 stage8.addEventListener('wheel',()=>stop(),{passive:true});
 /* the pace: normal or slow, one choice for all the boards and sheets */
 const lab=()=>slow?'קצב: איטי':'קצב: רגיל';
 function pace(into,before){const x=el8('button','spd8',lab());x.type='button';x.title='קצב התנועה של המספרים';into.insertBefore(x,before||null);x.addEventListener('click',e=>{e.stopPropagation();slow=!slow;document.querySelectorAll('.spd8').forEach(y=>{y.textContent=lab();y.classList.toggle('on',slow);});});}
 return {play,stop,off,shot,cover,box,pace,on:h=>!!M&&(!h||M.host===h||M.o.own===h)};})();

/* a formula as a small drawing: the operands in order, each with its cells, its colour and the signs that come before it */
function expr8(api,a,txt,flat){const f=api.raw(a)||'';if(f[0]!=='=')return null;let n;try{n=XL.parse(XL.tokenize(f.slice(1)));}catch(_){return null;}
 const el=el8('div','cb8'),L=[];let pend=[],bad=false;const flip=r=>r==='add'?'sub':r==='sub'?'add':r,neg=t=>/^[(−-]./.test(t);
 const sign=(p,s)=>{const e=el8('span','o8',s);p.append(e);pend.push(e);return e;};
 const leaf=(p,cells,t,role,fix)=>{if(t===''||t==='-')t='0';if(role==='add'&&neg(t))role='sub';const e=el8('b','v8 '+role);e.textContent=t;p.append(e);L.push({cells,t,role,el:e,pre:pend,fix});pend=[];};
 function go(p,n,role,ctx){switch(n.k){
  case 'num':{const e=el8('span','k8',num8(n.v));p.append(e);pend.push(e);return;}
  case 'ref':leaf(p,[n.a.replace(/\$/g,'')],txt(n.a.replace(/\$/g,'')),role,n.a.includes('$'));return;
  case 'neg':{const b=n.a.k==='+'||n.a.k==='-'||n.a.k==='fn';sign(p,'−');if(b)sign(p,'(');go(p,n.a,flip(role),'neg');if(b)sign(p,')');return;}
  case '+':case '-':{const b=ctx==='mul',l=n.k==='+'&&n.a.k==='-',r=n.k==='+'&&n.b.k==='-'||n.k==='-'&&(n.b.k==='+'||n.b.k==='-');if(b)sign(p,'(');if(l)sign(p,'(');go(p,n.a,role,'sum');if(l)sign(p,')');sign(p,n.k==='+'?'+':'−');if(r)sign(p,'(');go(p,n.b,n.k==='-'?flip(role):role,'sum');if(r)sign(p,')');if(b)sign(p,')');return;}
  case '*':go(p,n.a,role,'mul');sign(p,'×');go(p,n.b,role,'mul');return;
  case '/':{if(ctx==='den'){go(p,n.a,'den','mul');sign(p,'÷');go(p,n.b,'den','mul');return;}const fr=el8('div','fr8'),u=el8('div','nu8'),bar=el8('i','br8'),d=el8('div','de8');fr.append(u,bar,d);p.append(fr);go(u,n.a,role,'num');go(d,n.b,'den','den');return;}
  case 'fn':{if(n.f!=='SUM'){bad=true;return;}n.args.forEach((x,i)=>{if(i)sign(p,'+');if(x.k!=='range'){go(p,x,role,'sum');return;}const cs=refs8('='+x.a+':'+x.b).filter(c=>typeof api.get(c)==='number');if(cs.length>5){leaf(p,cs,num8(Math.round(cs.reduce((s,c)=>s+api.get(c),0)*100)/100),role);return;}cs.forEach((c,j)=>{if(j)sign(p,'+');leaf(p,[c],txt(c),role);});});return;}
  default:bad=true;}}
 go(el,n,'add','top');if(bad||!L.length||(!flat&&L.length>8))return null;return {el,L,post:pend};}

/* ---------- an earlier slide on demand ---------- */
let ov=null;
function closeOv(){if(ov){ov.remove();ov=null;}}
function openOv(html,cls){closeOv();MO.stop();ov=el8('div','ov8 '+(cls||''),`<div class="ovb"><button class="ovx" aria-label="סגירה">✕ סגירה</button>${html}</div>`);
 ov.addEventListener('click',e=>{e.stopPropagation();if(e.target===ov||e.target.closest('.ovx'))closeOv();});stage8.appendChild(ov);}
window.addEventListener('keydown',e=>{if(!ov)return;e.stopPropagation();if(e.key==='Escape'||e.key===' '||e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();closeOv();}},true);
document.addEventListener('click',e=>{const p=e.target.closest('.peek');
 if(p){e.preventDefault();e.stopPropagation();const d=p.dataset;openOv(`<div class="ovh"><b>מפגש <span class="n">${d.l}</span>, שקף <span class="n">${d.n}</span></b><span>${d.t}</span><a href="../lecture-${d.l}/presentation.html#${d.id}" target="_blank" rel="noopener">פתיחת המצגת בשקף הזה ↗</a></div><img src="peek/${d.l}-${d.id}.webp" alt="${d.t}">`,'pk');return;}
 const q=e.target.closest('.qpop');if(q){e.preventDefault();e.stopPropagation();const s=document.querySelector('#'+q.dataset.q+' .qsheet');if(s){openOv('<div class="qsheet" style="'+s.getAttribute('style')+'">'+s.innerHTML+'</div>','qq');ov.querySelectorAll('.st').forEach(x=>x.classList.add('show'));}}},true);

/* the sheet gives its explanation line room above the footer */
function trim8(host){const sl=host.closest('.slide'),w=host.querySelector('.xl-wrap'),f=sl.querySelector('.fb8')||sl.querySelector('.xl-fb');if(!sl.classList.contains('on')||!w||!f||!f.textContent.trim())return;
 const sr=stage8.getBoundingClientRect(),k=sr.width/1280||1,over=(f.getBoundingClientRect().bottom-sr.top)/k-679;if(over>0)w.style.maxHeight=Math.max(150,w.getBoundingClientRect().height/k-over)+'px';}
document.querySelectorAll('.x8 .xlq .sheet').forEach(h=>{const a=h.__api;if(!a)return;const r=a.render;a.render=()=>{trim8(h);r();MO.cover(h);};});

/* ---------- every demonstration step of a live sheet: the operands fly from the cells the formula points at ---------- */
function refs8(f){const out=[];if(!f||f[0]!=='=')return out;const rx=/\$?([A-Z])\$?(\d+)(?::\$?([A-Z])\$?(\d+))?/g;let m;while((m=rx.exec(f))){const r1=+m[2]-1,c1=m[1].charCodeAt(0)-65;if(!m[3]){out.push(nameA(r1,c1));continue;}
  const r2=+m[4]-1,c2=m[3].charCodeAt(0)-65;for(let r=r1;r<=r2;r++)for(let c=c1;c<=c2;c++)out.push(nameA(r,c));}return [...new Set(out)];}
/* the shape of a formula, the same for every cell it can be dragged to */
const shape8=(f,a)=>{const p=parseA(a);return f.replace(/(\$?)([A-Z])(\$?)(\d+)/g,(m,x,c,y,r)=>(x?'$'+c:'c'+(c.charCodeAt(0)-65-p.c))+(y?'$'+r:'r'+(+r-1-p.r)));};
document.querySelectorAll('.xlq .sheet').forEach(h=>{const api=h.__api,sl=h.closest('.slide');if(!api||!api.stepNext)return;let steps=[],prev=null;const seen=new Set();try{steps=JSON.parse(h.closest('.xlq').dataset.cfg).steps||[];}catch(_){}
 const o=api.stepNext,active=api.stepActive,ready=()=>!MO.off()&&sl.classList.contains('on')&&!h.querySelector('td.f');
 const before=()=>{MO.stop();prev=ready()?MO.shot(h):null;};
 function after(){const p0=prev;prev=null;if(!p0||!ready())return;const k=api.stepCount();if(k===1)seen.clear();
  const next=MO.shot(h),marked=[...h.querySelectorAll('td.stp')].map(t=>t.dataset.a);let order=Object.keys((steps[k-1]||{}).cells||{});if(order.length!==marked.length||order.some(a=>!marked.includes(a)))order=marked;
  /* one calculation at a time: in full the first time, faster when its shape was already shown, and a short cascade where a formula is only copied on */
  const plan=[];let shown=new Set();order.forEach(a=>{const f=api.raw(a)||'',s=shape8(f,a),dir=/^=-?\$?[A-Z]\$?\d+$/.test(f)||!refs8(f).length,k8=dir||shown.has(s)?'light':'calc',last=plan[plan.length-1];if(k8==='light'){if(last&&last.k==='light')last.L.push(a);else plan.push({k:'light',L:[a]});}else plan.push({k:'calc',a,q:seen.has(s)?.66:1,n:Math.min(6,refs8(f).length)});shown.add(s);seen.add(s);});
  const est=plan.reduce((t,g)=>t+(g.k==='light'?900+230*(g.L.length-1):g.q*(1950+250*(g.n-1))),0),fb=sl.querySelector('.xl-fb');
  if(fb)fb.classList.add('sh8');let lastOne=false;const said=()=>{if(fb)fb.classList.remove('sh8');};/* the note names the results, so it appears with the last of them */
  MO.play({host:h,api,sl,said:()=>{if(lastOne)said();},end:said,hold:me=>{me.f=Math.max(.55,Math.min(1,6400/est));order.forEach(me.hide);next.forEach((x,a)=>{if(!order.includes(a)&&x.t&&p0.get(a).t!==x.t)me.put(a,p0.get(a));});},
   run:async me=>{await me.wait(60);for(let i=0;i<plan.length;i++){const g=plan[i];lastOne=i===plan.length-1;if(g.k==='light')await me.light(g.L,next);else{me.q=g.q;await me.calc(g.a,next,{last:i===plan.length-1});me.q=1;}}await me.chain(order,p0,next);await me.wait(320);}});}
 /* a question before the step: the first press asks, the class answers or votes, and only the second press lets the answer land in the sheet */
 let ASK={};try{ASK=JSON.parse(h.closest('.xlq').dataset.ask||'{}');}catch(_){}
 const asked=new Set(),kNow=()=>api.stepCount()>=steps.length?0:api.stepCount(),fbq=sl.querySelector('.xl-fb'),stb=()=>h.querySelector('[data-x="step"]');let open=false,vote=null,kq=0;
 function askQ(){const k=kNow(),a=ASK[k];if(!k&&api.stepCount())asked.clear();if(!a||asked.has(k))return false;MO.stop();asked.add(k);open=true;vote=null;api.select(steps[k].sel||Object.keys(steps[k].cells)[0]);
  fbq.innerHTML=`<div class="qa8"><b>רגע לפני צעד <span class="n">${k+1}</span>:</b> <span>${a.q}</span>${a.o?`<span class="qo8">${a.o.map((x,i)=>`<button data-v="${i}">${x}</button>`).join('')}</span>`:''}</div>`;stb().textContent='▶ לתשובה';if(sl.classList.contains('on')&&window.__fitSheets)window.__fitSheets(sl);return true;}
 function shut(all){open=false;if(all)asked.clear();}
 function told(){const a=ASK[kq],e=fbq.querySelector('.xl-step');if(open&&a&&a.o&&e)e.insertAdjacentHTML('afterbegin',vote==null?`<b class="vt8">התשובה: ${a.o[a.c]}.</b> `:vote===a.c?`<b class="vt8 y">הניחוש ״${a.o[vote]}״ נכון.</b> `:`<b class="vt8 x">הניחוש היה ״${a.o[vote]}״. התשובה: ${a.o[a.c]}.</b> `);open=false;}
 if(fbq)fbq.addEventListener('click',e=>{const v=e.target.closest('.qo8 button');if(!v)return;vote=+v.dataset.v;v.parentElement.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===v));});
 api.stepNext=()=>{if(MO.on(h)&&!active()){MO.stop();return;}if(askQ())return;before();kq=kNow();o();told();after();};
 api.stepActive=()=>active()||MO.on(h)||open;api.__asks=Object.keys(ASK).length;
 /* a press on the sheet, or on another tool, ends the flight first; a press on the step button while the last step is still moving only ends it */
 h.addEventListener('pointerdown',e=>{if(MO.on(h)&&!e.target.closest('[data-x="step"],.spd8'))MO.stop();},true);h.addEventListener('keydown',()=>{if(MO.on(h))MO.stop();},true);
 h.addEventListener('click',e=>{const x=e.target.closest('.xl-tools button');if(!x||x.classList.contains('spd8'))return;if(x.dataset.x!=='step'){MO.stop();if(x.dataset.x!=='formulas'){shut(x.dataset.x==='reset'||x.dataset.x==='solve');if(x.dataset.x!=='reset'&&stb()&&/לתשובה/.test(stb().textContent))stb().textContent='▶ הצעד הבא';}return;}if(MO.on(h)&&!active()){MO.stop();e.stopPropagation();e.preventDefault();return;}if(askQ()){e.stopPropagation();e.preventDefault();return;}before();kq=kNow();},true);
 h.addEventListener('click',e=>{if(e.target.closest('[data-x="step"]')){told();after();}});
 const tl=h.querySelector('.xl-tools');if(tl&&steps.length)MO.pace(tl,tl.querySelector('.xl-msg'));});

/* merged titles, as in a printed statement: the first cell spans, the others stay in the row (so every address keeps its place) and are not shown */
function merge8(host,L){L.forEach(([a,z])=>{const A=parseA(a),Z=parseA(z);for(let r=A.r;r<=Z.r;r++)for(let c=A.c;c<=Z.c;c++){const t=host.querySelector(`td[data-a="${nameA(r,c)}"]`);if(!t)continue;if(r===A.r&&c===A.c){t.colSpan=Z.c-A.c+1;t.classList.add('mg8');t.dataset.mg=1;}else t.style.display='none';}});}
document.querySelectorAll('.xlq[data-mg]').forEach(x=>merge8(x.querySelector('.sheet'),x.dataset.mg.split(' ').map(y=>y.split(':'))));

/* ---------- the flying board ---------- */
document.querySelectorAll('.flyb').forEach(b=>{const cfg=JSON.parse(b.dataset.cfg),host=b.querySelector('.sheet'),say8=b.querySelector('.fb8'),cnt=b.querySelector('.cnt8'),top=b.querySelector('.txc'),sl=b.closest('.slide');
 const X={rows:cfg.rows,cols:cfg.cols,widths:cfg.widths,data:cfg.data,fmt:cfg.fmt,headRows:cfg.head||[],inputs:[],sty:cfg.sty,tools:false,maxh:2000};
 const api=XL.mount(host,X);host.__api=api;if(cfg.merge)merge8(host,cfg.merge);const HR=cfg.hr||1,HD=cfg.heads||[],opened=new Set();let grpOn=false,pend=null;const cell=a=>host.querySelector(`td[data-a="${a}"]`),wrap=host.querySelector('.xl-wrap');
 const T=cfg.mode==='post'?[].concat(...cfg.tx.map((t,i)=>t.none?[{tx:i,none:1,why:t.why,pk:t.pk}]:t.fx.map(f=>({...f,tx:i,a:f.col+t.row,why:f.why,pk:f.pk})))):cfg.mode==='ratio'?[].concat(...cfg.steps.map((s,i)=>s.srcs.map((x,j)=>({st:i,k:j,src:x})))):cfg.items.map(x=>({...x}));
 let done=new Set(),pick=null,sign=1,cur=0,demo=false,err=0,nud=false,resv=new Set(),held=null;const air=new Set();
 /* what the class sees while numbers are still on their way: the open transaction, and the items that have not landed yet */
 const vcur=()=>held?held.cur:cur,vpick=()=>held?held.pick:pick,vsign=()=>held?held.sign:sign,landed=i=>done.has(i)&&!air.has(i);
 const secOf={};if(cfg.sections)Object.entries(cfg.sections).forEach(([k,s])=>{s.area.forEach(a=>secOf[a]=k);});
 const left=()=>T.filter((_,i)=>!done.has(i));
 /* where things are on this board: read from its own labels and formulas, so another number of items, rows or effects needs no change here */
 const isF=a=>typeof cfg.data[a]==='string'&&cfg.data[a][0]==='=',colOf=a=>a.charCodeAt(0)-65,rowOf=a=>+a.slice(1),
  valOf=a=>{for(let c=colOf(a);c<cfg.cols;c++){const x=nameA(rowOf(a)-1,c);if(isF(x))return x;if(c>colOf(a)&&cfg.data[x]!=null)return null;}return null;},
  total=t=>{const a=Object.keys(cfg.data).find(k=>cfg.data[k]===t);return a?valOf(a):null;},isTot=a=>!secOf[a]&&!!(cell(a)&&(isF(a)||cfg.data[a]!=null&&valOf(a)))&&!T.some(it=>it.lab===a||it.src===a||(it.more||[]).includes(a)),
  EQ=[['סך הנכסים','סך התחייבויות והון'],['סך הנכסים','סך המקורות'],['סך הלקוחות','סך הכול בקבוצות'],['סך המקורות','סך השימושים']].map(x=>x.map(total)).find(x=>x[0]&&x[1])||[],
  CC=String.fromCharCode(64+cfg.cols),SD=cfg.mode==='post'?((String(cfg.data[CC+cfg.tx[0].row]).match(/([A-Z])\d+:([A-Z])\d+/g)||[]).map(x=>{const m=x.match(/([A-Z])\d+:([A-Z])/),o=[];for(let c=m[1].charCodeAt(0);c<=m[2].charCodeAt(0);c++)o.push(String.fromCharCode(c));return o;})):[],
  beside=(a,d)=>{const c=colOf(a)+d;return c>=0&&c<cfg.cols?nameA(rowOf(a)-1,c):null;};
 function msg(h,c){say8.className='fb8 '+(c||'');say8.innerHTML=h;if(sl.classList.contains('on')&&window.__fitSheets)window.__fitSheets(sl);}
 function deco(){const vc=vcur(),vp=vpick();host.querySelectorAll('td').forEach(td=>{td.classList.remove('s8','p8','d8','t8','a8');});
  if(cfg.mode==='sort'){T.forEach((it,i)=>{const L=[it.lab,it.src].concat(it.more||[]);L.forEach(a=>{const t=cell(a);if(!t)return;t.classList.add('s8');if(landed(i))t.classList.add('d8');if(vp===i)t.classList.add('p8');});});if(vp!=null&&!held)Object.keys(secOf).forEach(a=>cell(a).classList.add('t8'));}
  if(cfg.mode==='post'&&vc<cfg.tx.length&&!heads()){const r=cfg.tx[vc].row;for(let c=0;c<cfg.cols;c++){const t=cell(nameA(r-1,c));if(t)t.classList.add('a8');}}
  if(cfg.mode==='ratio'&&vc<cfg.steps.length){const s=cfg.steps[vc];const t=cell(s.cell);if(t)t.classList.add('p8');cfg.src.forEach(a=>{const c=cell(a);if(c&&api.get(a)!=null)c.classList.add('s8');});}
  if(HD.length)shut();cnt.innerHTML=heads()?`כותרת <span class="n">${opened.size}</span> מתוך <span class="n">${HD.length}</span>`:`<span class="n">${T.length-left().length}</span> מתוך <span class="n">${T.length}</span>`;b.querySelector('.pg8 i').style.width=(heads()?100*opened.size/HD.length:100*(T.length-left().length)/T.length)+'%';piles();}
 /* the headings of the board open one by one: every column has its heading, every row its transaction, and the totals of the groups come only at the end */
 const heads=()=>HD.length>opened.size;
 function shut(){HD.forEach((h,i)=>{const on=opened.has(i);cell(h.a).classList.toggle('sh9',!on);if(h.a.slice(1)===String(HR))for(let r=HR+1;r<=cfg.rows;r++){const t=cell(h.c+r);if(t)t.classList.toggle('dm9',!on);}});
  const vc=heads()?-1:vcur();cfg.tx.forEach((t,i)=>{const c=cell('A'+t.row);if(c)c.classList.toggle('sr9',i>vc);});
  const r=cfg.rows;for(let c=0;c<cfg.cols;c++){const t=cell(nameA(r-1,c));if(t)t.classList.toggle('sr9',!grpOn);}}
 function openHead(i){MO.stop();if(i==null)i=HD.findIndex((_,j)=>!opened.has(j));if(i<0||opened.has(i))return;opened.add(i);const h=HD[i],c=cell(h.a);api.render();card();
  if(!NOFLY()){c.animate([{transform:'perspective(300px) rotateX(88deg)',filter:'brightness(1.6)'},{transform:'perspective(300px) rotateX(-14deg)',offset:.7},{transform:'none',filter:'none'}],{duration:420,easing:'ease-out'});if(h.a.slice(1)===String(HR))for(let r=HR+1;r<cfg.rows;r++){const t=cell(h.c+r);if(t)t.animate([{opacity:0},{opacity:1}],{duration:260,delay:24*(r-HR),fill:'backwards'});}}
  if(heads())msg(`<b>${esc(String(api.get(h.a)))}.</b> ${h.d}`,'ok');else{msg(`<b>${esc(String(api.get(h.a)))}.</b> ${h.d} <b>כל הכותרות פתוחות.</b> ${cfg.start}`,'ok');rowIn();}}
 /* the rest of the open group, one heading after another; the control column belongs to no group */
 let gt=0;function openGroup(){clearTimeout(gt);const i=HD.findIndex((_,k)=>!opened.has(k));if(i<0)return;const G=HD.find(h=>rowOf(h.a)<HR&&h.c.includes(HD[i].a[0])),L=G&&HD[i].a!=='M'+HR?HD.map((_,k)=>k).filter(k=>!opened.has(k)&&(HD[k]===G||G.c.includes(HD[k].a[0]))):[i];let n=0;
  (function go(){if(n>=L.length||!sl.classList.contains('on'))return;openHead(L[n++]);if(n<L.length){if(NOFLY())go();else gt=setTimeout(go,720);}})();}
 function openAll(){clearTimeout(gt);if(!heads())return;HD.forEach((_,i)=>opened.add(i));api.render();card();msg(cfg.start);}
 function rowIn(){const t=cfg.tx&&cfg.tx[cur];if(t&&HD.length&&!NOFLY())cell('A'+t.row).animate([{transform:'translateX(60px)',opacity:0},{transform:'none',opacity:1}],{duration:380,easing:'cubic-bezier(.2,1.3,.4,1)'});}
 /* the row of the open transaction, and the one after it, stay in sight */
 function rowView(){if(cfg.mode!=='post'||MO.on(host)||cur>=cfg.tx.length)return;const R=a=>cell(a).getBoundingClientRect(),g=wrap.getBoundingClientRect(),k=g.width/wrap.offsetWidth||1,r=cfg.tx[cur].row,over=(R('A'+Math.min(cfg.rows,r+1)).bottom-g.top)/k-wrap.clientHeight,up=(R('A'+HR).bottom-R('A'+r).top)/k;if(over>1)wrap.scrollTop+=over;else if(up>1)wrap.scrollTop-=up;}
 const r0=api.render;api.render=()=>{trim8(host);r0();deco();MO.cover(host);rowView();};
 function look(a){api.select(a);deco();}
 /* sources against uses: two piles on one scale, in the empty row under the totals */
 const pair=cfg.sections&&cfg.sections.src&&cfg.sections.use&&EQ.length&&Object.keys(cfg.data).every(a=>rowOf(a)!==rowOf(EQ[0])+1||colOf(a)<colOf(cfg.sections.src.area[0]));let pl=null;
 function piles(){if(!pair)return;const q0=rowOf(EQ[0])+1,a=cell(cfg.sections.src.area[0][0]+q0),z=cell(EQ[1][0]+q0);if(!a||!z)return;if(!pl){pl=el8('div','pl8','<div></div><div></div>');wrap.appendChild(pl);}
  const tr=a.parentElement,g=wrap.getBoundingClientRect(),k=g.width/wrap.offsetWidth||1,x0=(z.getBoundingClientRect().left-g.left)/k,x1=(a.getBoundingClientRect().right-g.left)/k;pl.style.left=x0+4+'px';pl.style.width=Math.max(0,x1-x0-8)+'px';pl.style.top=tr.offsetTop+3+'px';pl.style.height=tr.offsetHeight-6+'px';
  const all={src:0,use:0};T.forEach(it=>all[it.to]+=api.get(it.src));const mx=Math.max(all.src,all.use)||1;
  ['src','use'].forEach((q,n)=>{const d=pl.children[n],I=T.map((it,i)=>it.to===q&&landed(i)?i:-1).filter(i=>i>=0).sort((u,v)=>slotOf(u)-slotOf(v)),key=I.join();if(d.dataset.k===key)return;const had=(d.dataset.k||'').split(',');d.dataset.k=key;
   d.innerHTML=I.map((i,j)=>`<i data-i="${i}" style="width:${(100*api.get(T[i].src)/mx).toFixed(3)}%;background:${cfg.sections[q].col}${['','d0','b0','e8'][j%4]}"><span class="n">${num8(api.get(T[i].src))}</span></i>`).join('');
   if(MO.on(host))[...d.children].forEach(e=>{if(!had.includes(e.dataset.i))e.classList.add('new8');});});}
 const slotOf=i=>{const s=cfg.sections[T[i].to].slots.findIndex(x=>api.raw(x[1])==='='+T[i].src);return s<0?99:s;};
 /* the card is redrawn only when its text changes, so a chip under the pointer is never replaced in the middle of a click */
 function card(){if(!top)return;const vc=vcur(),L=cfg.mode==='post'?cfg.tx:cfg.steps,key=heads()?'h'+opened.size:vc>=L.length?'end':String(vc);
  if(top.dataset.k!==key){top.dataset.k=key;b.classList.toggle('hd9',key[0]==='h');const nx=b.querySelector('.nx8'),rw=b.querySelector('[data-k="row"]');if(HD.length){nx.textContent=key[0]==='h'?'▶ הכותרת הבאה':'▶ הראו את הסכום הבא';rw.lastChild.textContent=key[0]==='h'?'פתיחת הקבוצה':'השלמת העסקה';}
   if(key[0]==='h'){const h=HD.find((_,i)=>!opened.has(i));top.innerHTML=`<div class="ic9 q9">?</div><div class="tt8"><b>איזו כותרת מסתתרת כאן?</b> ${h.q}<small>חשבו על השם, ואז לחצו על התא הסגור.</small></div>`;}
   else if(cfg.mode==='post'){if(key==='end')top.innerHTML=`<div class="tt8"><b>כל העסקאות נרשמו.</b></div>`;else{const t=cfg.tx[vc];
    const chip=(c,i,x)=>`<button class="cp8 ${x}" data-c="${i}" style="--cc:${colr(i)}">${c.h}</button>`;
    top.innerHTML=`${t.ic?`<div class="ic9">${t.ic}</div>`:''}<div class="tt8"><b>עסקה <span class="n">${vc+1}</span>.</b> ${t.text.replace(/⟪([a-z])⟫/g,(m,l)=>chip(t.chips[l.charCodeAt(0)-97],l.charCodeAt(0)-97,'in8'))}${t.note?`<small class="pr8">${t.note}</small>`:''}</div><div class="ch8">${t.chips.map((c,i)=>c.x?chip(c,i,''):'').join('')}<button class="no8">אין מה לרשום</button></div>`;}}
   else top.innerHTML=key==='end'?`<div class="tt8"><b>כל החישובים מוכנים.</b></div>`:`<div class="tt8"><b>עכשיו:</b> ${cfg.steps[vc].ask}</div>`;}
  if(cfg.mode==='post'&&key!=='end'&&key[0]!=='h')top.querySelectorAll('.cp8').forEach(c=>{const i=+c.dataset.c,need=T.filter(x=>x.tx===vc&&x.chip===i).length,got=T.filter((x,j)=>x.tx===vc&&x.chip===i&&landed(j)).length;c.classList.toggle('on',vpick()===i);c.classList.toggle('off',need>0&&got>=need);});
}
 const pkb=p=>p?` <button class="peek" data-l="${p[0]}" data-n="${p[1]}" data-id="${p[2]}" data-t="${p[3]}">📖 מפגש <span class="n">${p[0]}</span>, שקף <span class="n">${p[1]}</span></button>`:'';
 const whyOf=i=>{const it=T[i],s=cfg.mode==='ratio'&&cfg.steps[it.st];return '<b>✔</b> '+(it.why||s&&s.why||'')+pkb(it.pk||s&&s.pk);};
 /* one side of a transaction is in: the control of the row says how much is still missing */
 const ctl8=i=>{const it=T[i];if(cfg.mode!=='post'||it.none||T.every((x,k)=>x.tx!==it.tx||done.has(k)))return '';const v=api.get(CC+cfg.tx[it.tx].row);return typeof v==='number'&&Math.abs(v)>.5?` <span class="ct8"><b>הבקרה בשורה: <span class="n">${v<0?'('+num8(-v)+')':num8(v)}</span>.</b> מה עוד השתנה, כדי שתחזור ל-<span class="n">0</span>?</span>`:'';};
 function complete(i){demo=false;b.classList.add('fin8');if(HD.length){grpOn=true;api.render();}msg((i==null?'':`<div class="ls8">${whyOf(i)}</div>`)+'<b>✔ הלוח הושלם.</b> '+cfg.done,'ok');look(cfg.mode==='post'?nameA(cfg.rows-1,1):nameA(0,0));}
 /* the cells an item writes, and the cells its value lands in */
 function writes(i){const it=T[i],o={};
  if(cfg.mode==='sort'){const s=cfg.sections[it.to],free=s.slots.find(x=>api.raw(x[0])==null&&!resv.has(x[0]));resv.add(free[0]);o[free[0]]=api.get(it.lab);o[free[1]]='='+(s.sg<0?'-':'')+it.src;return {o,to:[free[0],free[1]],val:free[1],see:free[1]};}
  if(cfg.mode==='post'){if(it.none){const a='A'+cfg.tx[it.tx].row;o[a]=cfg.tx[it.tx].lab;return {o,to:[a],see:a};}o[it.a]=String(it.v);return {o,to:[it.a],val:it.a,see:it.a};}
  const s=cfg.steps[it.st],got=T.filter((x,j)=>x.st===it.st&&done.has(j)).sort((x,y)=>x.k-y.k);o[s.cell]='='+got.map(x=>x.src).join('+');const full=T.every((x,j)=>x.st!==it.st||done.has(j));if(full&&s.then)Object.assign(o,s.then);return {o,to:[s.cell],val:s.cell,see:full&&s.res||s.cell,full:full&&!!s.then};}
 /* put items in their place: the sheet is final at once, and the numbers then travel to it, one after another. how: 'all' writes everything together */
 function place(list,from,how){MO.stop();if(!list.length)return;const fly=!MO.off()&&sl.classList.contains('on'),c0=cur,S=[fly?MO.shot(host):null],W=[];
  if(how==='all'){const o={};list.forEach(i=>{done.add(i);const w=writes(i);W.push(w);Object.assign(o,w.o);});api.putMany(o);if(fly)S.push(MO.shot(host));}
  else list.forEach(i=>{done.add(i);const w=writes(i);W.push(w);api.putMany(w.o);if(fly)S.push(MO.shot(host));});
  pick=null;if(cfg.mode==='post'){while(cur<cfg.tx.length&&T.every((x,j)=>x.tx!==cur||done.has(j)))cur++;sign=1;}if(cfg.mode==='ratio')while(cur<cfg.steps.length&&T.every((x,j)=>x.st!==cur||done.has(j)))cur++;
  look(W[W.length-1].see);if(how!=='all')msg(whyOf(list[0])+(list.length===1?ctl8(list[0]):''),'ok');
  if(fly&&how!=='all')say8.classList.add('sh8');const said=()=>say8.classList.remove('sh8');
  MO.play({host,api,sl,skip:!fly,said,
   hold:me=>{held={cur:c0,pick:null,sign:1};host.classList.add('air8');me.f=how!=='all'&&list.length>1?.85:1;list.forEach(i=>air.add(i));const z=S[S.length-1];z.forEach((x,a)=>{if(S[0].get(a).t!==x.t)me.put(a,S[0].get(a));});card();},
   run:async me=>{await me.wait(30);if(how==='all')await wave(me,list,S,W);else for(let n=0;n<list.length;n++){if(n){if(cfg.mode==='ratio'&&held.cur!==T[list[n]].st){held.cur=T[list[n]].st;card();deco();}say8.className='fb8 ok sh8';say8.innerHTML=whyOf(list[n]);await me.wait(120);}await RUN[cfg.mode](me,list[n],S[n],S[n+1],W[n],n?null:from);}
    if(!left().length)await finale(me);else await me.wait(180);},
   end:()=>{held=null;air.clear();host.classList.remove('air8');said();if(list.length>1&&how!=='all')msg(whyOf(list[list.length-1]),'ok');card();if(!left().length)complete(how==='all'?null:list[list.length-1]);}});}

 const RS=cfg.mode==='ratio'&&(cfg.steps.find(x=>x.res)||{}).res,PT=RS&&beside(RS,1)?beside(RS,1)[0]:'';
 const LB=cfg.mode==='ratio'?String.fromCharCode(64+colOf(cfg.steps[0].cell)):'';/* the names of the calculations stand one column before the first factor */
 const RUN={
  /* a transaction: the amount leaves the card with its direction, lands in the column, and the control of the row moves. When the last amount is in, both sides are compared. */
  post:async(me,i,p,q,w,from)=>{const it=T[i],tx=cfg.tx[it.tx],M1=CC+tx.row;
   if(it.none){await me.view([w.see,M1]);me.land(w.to,q,null,C8.add);await me.wait(300);me.pulse([M1],C8.res,'in',900);me.tag([M1],'✓',C8.res,{cls:'ok9'});air.delete(i);await me.wait(900);return;}
   held.pick=it.chip;held.sign=it.v<0?-1:1;card();await me.view([it.a,M1]);const c=colr(it.chip),up=!SD[0]||SD[0].includes(it.col),R=[me.ring([it.a],c,'tgt'),me.ring([it.col+HR],c)],pil=me.pill((it.v<0?'− ':'+ ')+num8(Math.abs(it.v)),c);
   await me.go(pil,from||top.querySelector(`[data-c="${it.chip}"]`),it.a);air.delete(i);held.pick=null;card();me.land(w.to,q,pil,c);await me.wait(170);
   const d=a=>{const v=a===M1&&!up?-it.v:it.v;return (v<0?'− ':'+ ')+num8(Math.abs(v));};await me.chain([it.a],p,q,{c,delta:d});R.forEach(r=>r.off());
   if(T.every((x,j)=>x.tx!==it.tx||landed(j)))await balance(me,tx.row);},
  /* sorting: the whole line lifts (name and amount), its group lights, and the amount goes on into the subtotals */
  sort:async(me,i,p,q,w,from)=>{const it=T[i],s=cfg.sections[it.to],line=[it.lab,...(it.more||[]),it.src];await me.view([w.val,it.src],[w.val]);
   const r=me.ring(line,s.col),g=me.ring(s.area,s.col,'grp'),R=[r,g];if(cfg.sections.b1)R.push(me.ring([it.more[1]],s.col,'tgt'),me.ring([s.area[0]],s.col,'tgt'));
   const pil=me.pill(tile(i,s.sg<0?q.get(w.val).t:null),s.col,'tl8');await me.go(pil,from||line,w.to,{hold:cfg.sections.b1?330:120});air.delete(i);me.land(w.to,q,pil,s.col);deco();r.off();await me.wait(150);
   const v=api.get(w.val);await me.chain(w.to,p,q,{c:s.col,delta:()=>(v<0?'− ':'+ ')+num8(Math.abs(v))});R.forEach(x=>x.off());},
  /* a ratio: the number is picked out of the balance sheet into its place, and when both are in, the calculation is worked out beside the result */
  ratio:async(me,i,p,q,w,from)=>{const it=T[i],s=cfg.steps[it.st],E=s.res&&expr8({raw:()=>(s.then||{})[s.res],get:api.get},s.res,()=>'1',true),den=!!s.then,role=den&&E&&(E.L.find(l=>l.cells[0]===s.cell)||{}).role||'add',c=C8[role];
   await me.view([it.src,s.cell],[s.cell]);const R=[me.ring([it.src],c),me.ring([s.cell],c,'tgt'),me.ring([s.cell[0]+'1'],c)],pil=me.pill((it.k?'+ ':'')+esc(cell(it.src).textContent),c);
   await me.go(pil,from||it.src,s.cell);air.delete(i);me.put(s.cell,q.get(s.cell));me.pulse([s.cell],c,'in');me.drop(pil);say8.classList.remove('sh8');await me.wait(260);R.forEach(r=>r.off());
   if(!w.full)return;const path=beside(s.res,1),h=path?me.ring([path],C8.den):null;await me.wait(120);await me.calc(s.res,q,{keep:[path,LB+s.res.slice(1)].filter(Boolean),last:!s.back});if(h)h.off();
   if(s.back){const k=me.pill(esc(q.get(s.res).t),C8.res),z=me.ring([s.back],C8.res,'tgt');await me.go(k,s.res,s.back,{hold:160,min:640});me.land([s.back],q,k);z.off();await me.wait(300);}
   await me.chain([s.cell,s.res,s.back].filter(Boolean),p,q);}};
 const tile=(i,alt)=>{const it=T[i],v=esc(num8(api.get(it.src))),d=cfg.sections&&cfg.sections.b1?`<em>${esc(String(api.get(it.more[1])))} ${esc(cfg.data.C1)}</em>`:'';return `<span>${esc(String(api.get(it.lab)))}</span>${d}<b class="fx8">`+(alt&&alt!==v?`<span class="fc8">${v}</span><span class="fc8 b">${esc(alt)}</span>`:v)+'</b>';};
 /* both sides of a transaction: what happened to the assets equals what happened to the sources, and the control is back at 0 */
 async function balance(me,r){if(SD.length!==2)return;const M1=CC+r,L=SD[0].map(c=>c+r),Q=SD[1].map(c=>c+r),sum=A=>A.reduce((t,a)=>t+(+api.get(a)||0),0),f=v=>Math.abs(v)<.5?'0':v<0?`(${num8(-v)})`:num8(v);if(!me.vis(M1))return;
  me.ring(L,C8.add,'sd8');me.ring(Q,'#7b2fb5','sd8');me.tag(L,f(sum(L)),C8.add);me.tag(Q,f(sum(Q)),'#7b2fb5');await me.wait(260);const e=MO.box(me.cell(Q[0]));me.tag(L,'=',C8.ink,{x:e.x+e.w,cls:'eq9'});await me.wait(280);me.pulse([M1],C8.res,'in',900);me.tag([M1],'✓',C8.res,{cls:'ok9'});await me.wait(820);}
 /* the whole board at once: the numbers appear in reading order, then the totals run up */
 async function wave(me,list,S,W){const q=S[1],st=Math.min(60,1000/list.length);for(let n=0;n<list.length;n++){W[n].to.forEach(a=>{me.put(a,q.get(a));});air.delete(list[n]);me.pulse(W[n].to,cfg.mode==='sort'?cfg.sections[T[list[n]].to].col:C8.add,'th',420);await me.wait(st);}
  deco();card();const rest=[...q.keys()].filter(a=>S[0].get(a).t!==q.get(a).t&&me.mask.get(a).t!==q.get(a).t);await Promise.all(rest.map(a=>me.count(a,q.get(a),520)));await me.wait(150);}
 /* the end of a board: the two numbers that must be equal, or the results that were asked for */
 async function finale(me){await me.wait(200);if(cfg.miss){await me.view([cfg.miss]);for(let k=0;k<2;k++){me.pulse([cfg.miss],C8.warn,'in',760);await me.wait(700);}return;}
  if(cfg.grp){const r=cfg.rows;grpOn=true;deco();const z=MO.shot(host);cfg.grp.forEach(g=>me.put(g.a,{t:'',n:false}));me.put(CC+r,{t:'',n:false});await me.view(['A'+r,CC+r]);
   for(const g of cfg.grp){const L=g.c.split('').map(c=>c+(r-1)),R=me.ring(L,g.col,'sd8'),p=me.pill(esc(z.get(g.a).t),g.col);await me.go(p,L,g.a,{hold:260,min:460});me.land([g.a],z,p,g.col);await me.wait(330);R.off();}
   const f=x=>num8(api.get(x)),[A,B,C]=cfg.grp.map(x=>x.a);me.land([CC+r],z,null);me.tag([B],`${f(A)} = ${f(B)} + ${f(C)}`,C8.res,{cls:'ok9'});await me.wait(1900);return;}
  if(cfg.mode==='post'){const r=cfg.rows;await me.view(['A'+r,CC+r]);await me.wait(120);await balance(me,r);return;}
  const P=cfg.mode==='sort'?EQ:cfg.steps.map(s=>s.back).filter(Boolean);if(!P.length){const R=cfg.mode==='ratio'?cfg.steps.map(s=>s.res).filter(Boolean):[];if(R.length){me.pulse(R,C8.res,'in',1200);await me.wait(1100);}return;}
  await me.view(P);P.forEach(a=>me.pulse([a],C8.res,'in',1300));if(cfg.mode==='sort'){if(pair){const d=total('הפרש');if(d)me.pulse([d],C8.res,'in',1300);}else{const f=a=>num8(api.get(a)),z=P.slice().sort((x,y)=>rowOf(y)-rowOf(x))[0];me.tag([z],f(P[0])+' = '+f(P[1]),C8.res,{cls:'ok9'});}}await me.wait(1250);}

 /* a wrong choice: the value goes most of the way, stops at the edge of the group, and comes back to where it was. Then the cells that hold the hint light up. */
 function wrong(o){err++;msg(o.say,'bad');if(MO.off()||!sl.classList.contains('on'))return;MO.play({host,api,sl,run:async me=>{const p=me.pill(o.html,'#4a5672',o.cls),g=me.ring(o.to,C8.warn,'dash');await me.go(p,o.from,o.to,{part:o.part||.84,hold:60});await me.wait(190);await me.go(p,p.at8,o.home||o.from,{flat:1,ms:430,arc:6});g.off();me.drop(p,160);const cl=(o.clue||[]).filter(Boolean);for(let i=0;i<2&&cl.length;i++){cl.forEach(c=>me.pulse([].concat(c),C8.warn,'in',640));await me.wait(620);}await me.wait(80);}});}

 function reset(){MO.stop();unask();clearTimeout(gt);nud=false;opened.clear();grpOn=false;done=new Set();resv=new Set();pick=null;sign=1;cur=0;demo=false;err=0;b.classList.remove('fin8');Object.keys(api.sheet.raw).forEach(a=>{if(!(a in cfg.data))api.sheet.set(a,'');});Object.entries(cfg.data).forEach(([a,v])=>api.sheet.set(a,v));api.select('A1');wrap.scrollTop=0;api.render();if(top)delete top.dataset.k;card();msg(HD.length?'הלוח סגור. כל לחיצה פותחת כותרת אחת: קודם קבוצה, ואחריה החשבונות שלה. אחר כך גוררים אליהם את הסכומים.':cfg.start);deco();}
 function nextDemo(){MO.stop();unask();if(heads()){openHead();return;}const i=T.findIndex((x,j)=>!done.has(j)&&(cfg.mode==='sort'||(cfg.mode==='post'?x.tx===cur:x.st===cur)));if(i<0)return;demo=true;place([i]);}

 /* the account is right; now the direction: is there more or less in it after the transaction? */
 function unask(){if(pend){pend.el.remove();pend=null;}}
 const nameOf=c=>String(cfg.data[c+HR]||'').replace(/ \(.*/,'');
 function ask(i){unask();const it=T[i],q=MO.box(cell(it.a));if(!q)return;const ex=/^הוצאות(?! לשלם)/.test(cfg.data[it.col+HR]||''),e=el8('div','ak9',`<b class="ak-v">${num8(Math.abs(it.v))}</b><span>${ex?'ההון העצמי':nameOf(it.col)}: אחרי העסקה</span><button data-g="1">+ גדל</button><button data-g="-1">− קטן</button>`);e.style.setProperty('--c',colr(it.chip));stage8.appendChild(e);
  const w=e.offsetWidth,h=e.offsetHeight;e.style.left=Math.max(20,Math.min(1260-w,q.x+q.w/2-w/2))+'px';e.style.top=(q.y+q.h+h+12<676?q.y+q.h+9:q.y-h-9)+'px';pend={el:e,i};msg(`<b>העמודה נכונה: ${nameOf(it.col)}.</b> ${ex?'ההוצאות שייכות להון העצמי. אחרי העסקה, חלקם של הבעלים גדל או קטן?':'ואחרי העסקה, יש בחשבון הזה יותר או פחות?'}`);
  e.addEventListener('pointerdown',x=>x.stopPropagation());e.addEventListener('click',x=>{x.stopPropagation();const g=x.target.closest('[data-g]');if(g)settle(+g.dataset.g);});}
 function settle(g){if(!pend)return;const i=pend.i,it=T[i],e=pend.el;if((it.v<0)===(g<0)){const bx=MO.box(e);unask();place([i],bx);return;}
  err++;msg('<b>העמודה נכונה, הכיוון הפוך.</b> '+(it.v<0&&/^הוצאות(?! לשלם)/.test(cfg.data[it.col+HR]||'')?'הוצאה מקטינה את ההון העצמי, ולכן היא נרשמת במינוס.':it.why||cfg.tx[it.tx].hint),'bad');e.classList.remove('sk9');void e.offsetWidth;e.classList.add('sk9');}
 function tryAt(a,from){MO.stop();
  if(cfg.mode==='sort'){const k=secOf[a];if(pick==null){if(k)msg('קודם בוחרים סכום מהרשימה, ואז את הקבוצה שלו.','bad');return;}if(!k){msg((isTot(a)?'זו שורת סיכום, והיא מחושבת לבד. ':'')+'לחצו על אחת הקבוצות הצבועות.','bad');return;}const it=T[pick];if(it.to===k){place([pick],from);return;}
   const line=[it.lab,...(it.more||[]),it.src],s=cfg.sections[k];wrong({say:`<b>לא ${s.name}.</b> ${(it.no&&it.no[k])||it.hint||'חזרו להגדרה, ונסו שוב.'}`+pkb(it.pk),html:tile(pick),cls:'tl8',from:from||line,home:line,part:from?.2:.84,to:s.area,clue:cfg.sections.b1?[it.more[1],s.area[0]]:pair?[it.lab,it.src]:[it.lab]});return;}
  if(cfg.mode==='post'){if(heads()){const i=HD.findIndex((h,j)=>!opened.has(j)&&(h.a===a||(rowOf(a)>HR||h.a.slice(1)===String(rowOf(a)))&&h.c.includes(a[0])&&h.a.slice(1)===String(HR)||rowOf(a)<HR&&rowOf(h.a)<HR&&h.c.includes(a[0])));openHead(i<0?null:i);return;}
   if(cur>=cfg.tx.length)return;unask();const none=cfg.tx[cur].none&&'עוד לא נמסר דבר ולא שולם דבר. האם משהו שיש לחברה, או שהיא חייבת, השתנה?';if(pick==null){msg(none||'קודם בוחרים סכום צבוע בעסקה, ואז גוררים אותו לעמודה.','bad');return;}const c=a[0],t=cfg.tx[cur],k=pick;const i=T.findIndex((x,j)=>x.tx===cur&&!done.has(j)&&!x.none&&x.col===c&&x.chip===pick);
   if(i<0){const is=SD.some(x=>x.includes(c));wrong({html:t.chips[k].h.replace(/^\D+/,''),from:from||top.querySelector(`[data-c="${k}"]`),home:top.querySelector(`[data-c="${k}"]`),part:from?.12:.84,to:[c+t.row],say:none||(is?`<b>לא בעמודת ${esc(String(cfg.data[c+HR]).replace(/ \(.*/,''))}.</b> `:'<b>לא כאן.</b> ')+t.hint+pkb(t.pk),clue:none?[top.querySelector('.no8')]:is?[c+HR]:[]});return;}
   ask(i);return;}
  if(cur>=cfg.steps.length)return;const s=cfg.steps[cur],i=T.findIndex((x,j)=>x.st===cur&&!done.has(j)&&x.src===a);if(i>=0){place([i]);return;}if(!cfg.src.includes(a))return;
  const r=s.cell.slice(1);wrong({say:`<b>לא הנתון הזה.</b> ${(s.no&&s.no[a])||s.hint}`+pkb(s.pk),html:esc(cell(a).textContent),from:[a],to:[s.cell],part:.55,clue:a[0]!==s.srcs[0][0]?[a[0]+'1',LB+r]:[PT?PT+r:LB+r]});}
 /* pointer: a click picks and a second click places; dragging from the list to the group works as well */
 let dr8=null;const undrag=()=>{if(dr8){if(dr8.g)dr8.g.remove();if(dr8.r)dr8.r.remove();dr8=null;}};
 host.addEventListener('pointerdown',e=>{const td=e.target.closest('td');if(!td)return;e.preventDefault();e.stopPropagation();MO.stop();undrag();const a=td.dataset.a;look(a);
  if(cfg.mode==='sort'){const i=T.findIndex((it,j)=>!done.has(j)&&(it.src===a||it.lab===a||(it.more||[]).includes(a)));if(i>=0){pick=i;deco();msg(`נבחר: <b>${api.get(T[i].lab)}</b>. לאיזו קבוצה? לחצו עליה, או גררו.`);dr8={x:e.clientX,y:e.clientY,g:null,i};return;}}tryAt(a);},true);
 window.addEventListener('pointermove',e=>{if(!dr8)return;if(!sl.classList.contains('on')){undrag();return;}if(!dr8.g){if(Math.hypot(e.clientX-dr8.x,e.clientY-dr8.y)<8)return;dr8.g=el8('div','fly8 dg8 tl8',tile(dr8.i));stage8.appendChild(dr8.g);dr8.r=el8('div','rg8 dg8 grp');stage8.appendChild(dr8.r);}
  const sr=stage8.getBoundingClientRect(),k=sr.width/1280||1,x=(e.clientX-sr.left)/k,y=(e.clientY-sr.top)/k,g=dr8.g;g.style.transform=`translate(${x-g.offsetWidth/2}px,${y-g.offsetHeight/2}px)`;dr8.p={x:x-g.offsetWidth/2,y:y-g.offsetHeight/2,w:g.offsetWidth,h:g.offsetHeight};
  const t=document.elementFromPoint(e.clientX,e.clientY),td=t&&t.closest('td'),q=td&&host.contains(td)?secOf[td.dataset.a]:null;if(q!==dr8.q){dr8.q=q;const bx=q&&MO.box(cfg.sections[q].area.map(cell)),s=dr8.r.style;s.display=bx?'block':'none';if(bx){s.setProperty('--c',cfg.sections[q].col);s.left=bx.x+'px';s.top=bx.y+'px';s.width=bx.w+'px';s.height=bx.h+'px';}}});
 window.addEventListener('pointerup',e=>{const d=dr8;if(!d)return;if(!d.g){dr8=null;return;}const p=d.p;undrag();const t=document.elementFromPoint(e.clientX,e.clientY),td=t&&t.closest('td');if(td&&host.contains(td))tryAt(td.dataset.a,p);});
 window.addEventListener('pointercancel',undrag);
 ['mousedown','click','dblclick','contextmenu'].forEach(v=>host.addEventListener(v,e=>{if(e.target.closest('.xl-wrap')){e.stopPropagation();if(v!=='click')e.preventDefault();}},true));

 if(top&&cfg.mode==='post'){let d=null;const end=()=>{if(d){if(d.g)d.g.remove();if(d.r)d.r.remove();d=null;}};
  top.addEventListener('pointerdown',e=>{const c=e.target.closest('.cp8');if(!c||c.classList.contains('off')||e.button)return;e.preventDefault();MO.stop();unask();if(!top.contains(c))return;end();d={x:e.clientX,y:e.clientY,i:+c.dataset.c,id:e.pointerId};});
  window.addEventListener('pointermove',e=>{if(!d||e.pointerId!==d.id)return;if(!sl.classList.contains('on')){end();return;}if(!d.g){if(Math.hypot(e.clientX-d.x,e.clientY-d.y)<6)return;pick=d.i;card();d.g=el8('div','fly8 dg8',cfg.tx[cur].chips[d.i].h.replace(/^\D+/,''));d.g.style.background=colr(d.i);d.r=el8('div','rg8 dg8 cl9');d.r.style.setProperty('--c',colr(d.i));stage8.append(d.r,d.g);msg('לאיזו עמודה? שחררו את הסכום מעל החשבון שהשתנה.');}
   const sr=stage8.getBoundingClientRect(),k=sr.width/1280||1,x=(e.clientX-sr.left)/k,y=(e.clientY-sr.top)/k,g=d.g;d.p={x:x-g.offsetWidth/2,y:y-g.offsetHeight/2,w:g.offsetWidth,h:g.offsetHeight};g.style.transform=`translate(${d.p.x}px,${d.p.y}px)`;
   const t=document.elementFromPoint(e.clientX,e.clientY),td=t&&t.closest('td'),c=td&&host.contains(td)&&SD.some(z=>z.includes(td.dataset.a[0]))?td.dataset.a[0]:null;if(c!==d.c){d.c=c;const bx=c&&MO.box([cell(c+HR),cell(c+cfg.tx[cur].row)]),s=d.r.style;s.display=bx?'block':'none';if(bx){s.left=bx.x+'px';s.top=bx.y+'px';s.width=bx.w+'px';s.height=bx.h+'px';}}});
  window.addEventListener('pointerup',e=>{if(!d||e.pointerId!==d.id)return;const q=d;end();if(!q.g)return;top.__dg=e.timeStamp;if(q.c)tryAt(q.c+cfg.tx[cur].row,q.p);else msg('הסכום חזר לעסקה. שחררו אותו מעל אחת העמודות.','bad');});window.addEventListener('pointercancel',end);
  new MutationObserver(()=>{if(!sl.classList.contains('on')){end();unask();}}).observe(sl,{attributes:true,attributeFilter:['class']});}
 if(top)top.addEventListener('click',e=>{const c=e.target.closest('.cp8'),z=e.target.closest('.no8');if(!c&&!z)return;if(top.__dg&&e.timeStamp-top.__dg<60)return;MO.stop();unask();if(!top.contains(e.target))return;if(c&&!c.classList.contains('off')){pick=+c.dataset.c;card();msg('לאיזו עמודה? לחצו על התא בשורה המודגשת, או גררו לשם את הסכום.');}
  if(z){const t=cfg.tx[cur];if(t.none)place([T.findIndex(x=>x.tx===cur)]);else msg('<b>יש מה לרשום.</b> משהו שיש לחברה, או שהיא חייבת, השתנה. '+t.hint,'bad');}});
 b.querySelector('.bar8').addEventListener('click',e=>{const x=e.target.closest('button');if(!x)return;const k=x.dataset.k;if(k==='next')nextDemo();if(k==='reset')reset();
  if(k==='row'){MO.stop();unask();if(heads()){openGroup();return;}if(cfg.mode==='sort')return;/* the open transaction, or the whole open ratio: numerator, denominator and result */const c0=cur;let c1=c0;if(cfg.mode==='ratio')while(c1<cfg.steps.length-1&&!cfg.steps[c1].res)c1++;place(T.map((q,j)=>{const g=cfg.mode==='post'?q.tx:q.st;return !done.has(j)&&g>=c0&&g<=c1?j:-1;}).filter(j=>j>=0));}
  if(k==='all'){MO.stop();unask();openAll();place(T.map((_,i)=>i).filter(i=>!done.has(i)),null,'all');}});
 MO.pace(b.querySelector('.bar8'),b.querySelector('.pg8'));
 /* the deck's own "next": a click in the middle of a flight ends it, and goes on to the next value if there is one */
 api.stepActive=()=>demo&&left().length>0||MO.on(host);api.stepNext=()=>{if(MO.on(host)&&(!demo||!left().length)){MO.stop();return;}nextDemo();};api.buildPending=()=>sl.classList.contains('on')&&(heads()||HD.length>0&&!nud&&!done.size);api.buildNext=()=>{if(heads()){openHead();return;}nud=true;msg('<b>הכותרות פתוחות, ועכשיו תורכם.</b> איזה סכום בעסקה הראשונה גוררים קודם, ולאיזו עמודה?','qa');if(!NOFLY())top.querySelectorAll('.cp8').forEach(c=>c.animate([{transform:'none'},{transform:'scale(1.14)'},{transform:'none'}],{duration:520,iterations:2}));};
 /* coming back with "previous" shows the board as it was; opening a finished board again starts it over */
 const ba=api.buildAll;api.buildAll=()=>{b.__keep=1;ba();openAll();};
 new MutationObserver(()=>{if(!sl.classList.contains('on')){b.__was=0;b.__keep=0;undrag();return;}if(b.classList.contains('fin8')&&b.__was!==1&&!b.__keep)reset();b.__was=1;}).observe(sl,{attributes:true,attributeFilter:['class']});
 b.__t8={T,tryAt,ask,settle,openHead,openAll,reset,state:()=>({left:left().length,err,cur}),pick:i=>{pick=i;},sign:s=>{sign=s;},all:()=>b.querySelector('[data-k="all"]').click()};
 reset();});

/* ---------- from the board to the statements: where does every total come from? (24.12.2026)
   A balance sheet account gives the total of its column. The revenue and expense columns are opened, row by row, because the income statement shows every kind of expense on its own line. ---------- */
document.querySelectorAll('.src9').forEach(w=>{const cfg=JSON.parse(w.dataset.cfg),sl=w.closest('.slide'),$1=s=>w.querySelector(s),A={},ti=c=>$1(`.ti9[data-c="${c}"]`),ln=k=>$1(`.ln9[data-k="${k}"]`),amt=k=>ln(k).lastChild,say=$1('.fb8'),lg=$1('.lg9'),lt=$1('.lt9'),lr=$1('.lr9'),bs=$1('.bs9'),is=$1('.is9');cfg.acc.forEach(a=>A[a.c]=a);
 const P=v=>v<0?`(${num8(-v)})`:num8(v),GC=['#0b7a70','#b83a18','#27447f'],XR=A.L.rows.map(r=>'r'+r[0]),STG=[['B','C','D','E'],['F','G','H'],['I','J'],['K'],['L'],XR,['q'],['re'],['bal']],ORD=[].concat(...STG),NI=A.K.v+A.L.v;
 let done=new Set(),pick=null,open=null,air=new Set();const has=k=>done.has(k)&&!air.has(k),msg=(h,c)=>{say.className='fb8 '+(c||'');say.innerHTML=h;},pkb=p=>` <button class="peek" data-l="${p[0]}" data-n="${p[1]}" data-id="${p[2]}" data-t="${p[3]}">📖 מפגש <span class="n">${p[0]}</span>, שקף <span class="n">${p[1]}</span></button>`;
 const col=c=>c==='K'||c==='L'?'#7d5a00':GC[A[c].g],row=(a,b,v,x)=>`<p class="lw9 ${x||''}"><i>${a}</i><span>${b}</span><b class="n">${v}</b></p>`;
 /* the middle panel: the column that is open now, the accumulated earnings, or the two sides of the balance */
 function ledger(k){open=k;lg.classList.toggle('no9',!k);if(!k){lt.innerHTML=lr.innerHTML='';return;}
  if(A[k]){const a=A[k];lg.style.setProperty('--gc',col(k));lt.innerHTML=`עמודה <span class="n">${k}</span>: ${esc(a.n.replace(/ \(.*/,''))}`;lr.innerHTML=a.rows.map(r=>row(`<span class="n">${r[0]}</span>`,esc(r[1]),P(r[2]),k==='L'&&done.has('L')?'dr9 '+(has('r'+r[0])?'gn9':''):'').replace('<p ',`<p data-r="${r[0]}" `)).join('')+row('','סך העמודה',P(a.v),'sm9');}
  else if(k==='re'){lg.style.setProperty('--gc','#27447f');lt.textContent='איך צוברים עודפים';lr.innerHTML=row('','עודפים לתחילת השנה','0')+row('+','רווח נקי של השנה (הפסד: פחות)',num8(NI),'n9')+row('−','דיבידנד שחולק','0')+row('','עודפים לסוף השנה',num8(NI),'sm9')+'<div class="wn9"><b>כאן הפתיחה היא 0, כי החברה הוקמה ב-<span class="n">2026</span>.</b> בחברה ותיקה מתחילים מהרווחים של השנים הקודמות, אחרי ההפסדים והדיבידנדים שלהן.</div>';}
  else{lg.style.setProperty('--gc','#1b2d55');lt.textContent='דרישת האיזון: הזהות החשבונאית';lr.innerHTML=row('','נכסים','250,750','sm9 e1')+row('','התחייבויות','93,000')+row('+','הון עצמי','157,750')+row('=','סך התחייבויות והון','250,750','sm9 e2')+'<div class="wn9"><b>ההפרש: <span class="n">0</span>.</b> כל נכס מומן על ידי מישהו: נושים או בעלים.</div>';}}
 const sum=L=>L.reduce((t,c)=>t+(has(c)?Math.abs(A[c].v):0),0);
 function vals(){const o={};cfg.acc.forEach(a=>{if(a.to==='bs')o[a.c]=has(a.c)?num8(a.v):'';});o.ta=num8(sum(['B','C','D','E']));o.re=has('re')?num8(NI):'';{const f=(L,x)=>{const s=sum(L)+x;return s?num8(s):'';};o.sl=f(['F','G','H'],0);o.se=f(['I','J'],has('re')?NI:0);}o.tl=num8(sum(['F','G','H','I','J'])+(has('re')?NI:0));
  const L={rev:has('K')?A.K.v:0};A.L.rows.forEach(r=>{const x=cfg.xp[r[0]].to;L[x]=(L[x]||0)+(has('r'+r[0])?r[2]:0);});let t=0;cfg.lines.forEach(l=>{o[l.k]=L[l.k]?P(L[l.k]):'';t+=L[l.k]||0;});o.ni=t?num8(t):'';const f=XR.concat('K').every(has);ln('ni').classList.toggle('mid9',!f);/* a total that is still being built is grey */ln('ta').classList.toggle('mid9',!['B','C','D','E'].every(has));ln('sl').classList.toggle('mid9',!['F','G','H'].every(has));ln('se').classList.toggle('mid9',!has('re'));ln('tl').classList.toggle('mid9',!has('re'));o.q1=has('q')?num8(A.K.v):'';o.q2=has('q')?P(A.L.v):'';o.q3=has('q')?num8(NI):'';if(o.ta==='0')o.ta='';if(o.tl==='0')o.tl='';return o;}
 function paint(){const o=vals();Object.entries(o).forEach(([k,v])=>{amt(k).textContent=v;ln(k).classList.toggle('in9',!!v);});cfg.acc.forEach(a=>{ti(a.c).classList.toggle('us9',has(a.c));ti(a.c).classList.toggle('on9',pick===a.c||open===a.c);});$1('.qk9').classList.toggle('op9',has('q'));
  if(open==='L')lr.querySelectorAll('.lw9[data-r]').forEach(e=>{const k='r'+e.dataset.r;e.classList.toggle('dr9',has('L'));e.classList.toggle('gn9',has(k));e.classList.toggle('on9',pick===k);});
  const n=ORD.filter(k=>done.has(k)).length;$1('.pg8 i').style.width=100*n/ORD.length+'%';$1('.cnt8').innerHTML=`<span class="n">${n}</span> מתוך <span class="n">${ORD.length}</span>`;w.classList.toggle('fin9',n===ORD.length);}
 const M1={K:()=>`<b>הכנסות: עסקה <span class="n">6</span> בעמודה <span class="n">K</span>.</b> הכנסות והוצאות מתארות את כל שנת <span class="n">2026</span> ולא יום אחד, ולכן הן עוברות לדוח רווח והפסד.`,
  L:()=>'<b><span class="n">182,250</span> הוא כל ההוצאות יחד, ולדוח זה לא מספיק.</b> הדוח מציג כל סוג של הוצאה בשורה נפרדת, ורק כך נוכל לחשב בשקף הבא רווח גולמי, תפעולי ולפני מסים. לכן העמודה נפתחת לשורות שלה: גררו כל הוצאה לשורה המתאימה.'+pkb(cfg.pk.map),
  q:()=>'<b>אותו רווח נקי, ישר מהלוח.</b> סך ההכנסות <span class="n">240,000</span> פחות סך ההוצאות <span class="n">182,250</span> הם <span class="n">57,750</span>. כשמבקשים רק את הרווח הנקי, די בשני הסיכומים.',
  re:()=>'<b>הרווח הנקי עובר לעודפים.</b> העתקה ישירה נכונה רק בחברה שהוקמה השנה. בחברה ותיקה: עודפים לתחילת השנה, ועוד הרווח או פחות ההפסד, פחות דיבידנד.'+pkb(cfg.pk.re),
  bal:()=>'<b>דרישת האיזון: <span class="n">250,750</span> מול <span class="n">250,750</span>.</b> אם הצדדים אינם שווים, חוזרים ללוח ומחפשים שורה שבה הבקרה אינה <span class="n">0</span>, או סכום שלא עבר לדוח.'};
 const why=k=>M1[k]?M1[k]():k[0]==='r'?`<b>${esc(A.L.rows.find(r=>'r'+r[0]===k)[1])}.</b> ${cfg.xp[k.slice(1)].w}`:`<b>${esc(A[k].n)}: סך עמודה <span class="n">${k}</span>.</b> ${A[k].w}`;
 const lineOf=k=>k[0]==='r'?cfg.xp[k.slice(1)].to:k==='K'?'rev':k;
 /* the statements hold their final state first; the motion covers the new amounts and uncovers each one when it lands */
 function put(L,from){MO.stop();L=L.filter(k=>!done.has(k));if(!L.length)return;const fly=!MO.off()&&sl.classList.contains('on');L.forEach(k=>done.add(k));pick=null;const z=L[L.length-1],view=k=>A[k]?k:k[0]==='r'?'L':k==='q'?null:k;
  if(!fly){ledger(view(z));paint();msg(why(z),'ok');return;}
  L.forEach(k=>air.add(k));MO.play({own:w,sl,host:w,end:()=>{air.clear();if(view(z)!==open||z==='L')ledger(view(z));paint();msg(why(z),'ok');},run:async me=>{me.f=L.length>3?.72:1;for(let i=0;i<L.length;i++){const k=L[i];if(view(k)!==open||k==='L')ledger(view(k));paint();msg(why(k),'ok');await one(me,k,i?null:from);air.delete(k);paint();await me.wait(L.length>1?160:120);}await me.wait(150);}});}
 async function rows(me){const R=[...lr.children];R.forEach((e,i)=>me.anim(e,[{opacity:0,transform:'translateY(-10px)'},{opacity:1,transform:'none'}],170,'ease-out',i*55));await me.wait(170+55*R.length);}
 async function one(me,k,from){const show=(key,v)=>{amt(key).textContent=v;ln(key).classList.add('in9');me.pulse([ln(key)],C8.res,'in');};
  if(A[k]&&k!=='L'){const t=ti(k),c=col(k),r=me.ring([t],c),r2=me.ring([lg],c);if(!from)await rows(me);const p=me.pill(P(A[k].v),c);await me.go(p,from||lr.lastChild.lastChild,amt(lineOf(k)),{min:460});me.drop(p);air.delete(k);paint();me.pulse([ln(lineOf(k))],C8.res,'in');r.off();r2.off();return;}
  if(k==='L'){lr.querySelectorAll('.lw9').forEach(e=>e.style.opacity=0);const t=ti('L'),r=me.ring([t],col('L')),p=me.pill(P(A.L.v),col('L')),g=me.ring([is],C8.warn,'dash');await me.go(p,from||t,is,{part:.8,hold:160});await me.wait(620);g.off();await me.go(p,p.at8,lt,{flat:1,ms:520});me.drop(p);lr.querySelectorAll('.lw9').forEach(e=>e.style.opacity='');await rows(me);r.off();await me.wait(300);return;}
  if(k[0]==='r'){const e=lr.querySelector(`[data-r="${k.slice(1)}"]`),x=A.L.rows.find(r=>'r'+r[0]===k),p=me.pill(P(x[2]),'#7d5a00'),r=me.ring([ln(lineOf(k))],'#7d5a00','tgt');await me.go(p,from||e,amt(lineOf(k)),{min:460});me.drop(p);air.delete(k);paint();me.pulse([ln(lineOf(k))],C8.res,'in');r.off();return;}
  if(k==='q'){$1('.qk9').classList.add('op9');for(const [c,q] of [['K','q1'],['L','q2']]){const p=me.pill(P(A[c].v),col(c));await me.go(p,ti(c),amt(q),{min:620});me.drop(p);show(q,P(A[c].v));await me.wait(180);}await me.wait(200);show('q3',num8(NI));me.pulse([ln('ni')],C8.res,'in',1200);me.pulse([ln('q3')],C8.res,'in',1200);await me.wait(1100);return;}
  if(k==='re'){await rows(me);const p=me.pill(num8(NI),C8.res),n=lr.querySelector('.n9');await me.go(p,amt('ni'),n.lastChild,{min:560});me.drop(p);me.pulse([n],C8.res,'in');await me.wait(420);const s=lr.querySelector('.sm9'),p2=me.pill(num8(NI),GC[2]);await me.go(p2,s.lastChild,amt('re'),{min:560});me.drop(p2);return;}
  await rows(me);me.pulse([ln('ta')],C8.res,'in',1500);me.pulse([ln('tl')],C8.res,'in',1500);me.pulse([lr.querySelector('.e1')],C8.res,'in',1500);me.pulse([lr.querySelector('.e2')],C8.res,'in',1500);await me.wait(1500);}
 /* four stops: a question first, and the amounts move only on the next press */
 const n9=x=>`<span class="n">${x}</span>`,QS={B:`${n9('129,750')} במזומן: זה כמה יש ביום אחד, או כמה קרה בשנה שלמה? ולאיזה דוח הוא הולך?`,L:`${n9('182,250')} הוצאות. לאיזו שורה בדוח רווח והפסד תכתבו את הסכום?`,[XR[0]]:'שתי הוצאות יצטרפו לשורה אחת בדוח. אילו שתיים, ולמה?',re:`סך הנכסים ${n9('250,750')}, ומולו עד עכשיו ${n9('193,000')}. כמה חסר, ואיפה כבר ראיתם את המספר הזה?`},asked=new Set();
 function askS(k){if(!QS[k]||asked.has(k))return false;asked.add(k);msg('<b>לפני שממשיכים:</b> '+QS[k],'qa');if(k==='B'&&!NOFLY())ti('B').animate([{transform:'none'},{transform:'scale(1.08)'},{transform:'none'}],{duration:520,iterations:2});return true;}
 const nextOf=()=>ORD.find(k=>!done.has(k)),stage=()=>{const k=nextOf();if(k&&!askS(k))put(STG.find(s=>s.includes(k)));};
 function wrong(o){if(MO.off()){msg(o.say,'bad');return;}msg(o.say,'bad');MO.play({own:w,sl,host:w,end:paint,run:async me=>{const p=me.pill(o.t,'#4a5672'),g=me.ring([o.to],C8.warn,'dash');await me.go(p,o.from,o.to,{part:o.part||.7,hold:40});await me.wait(200);await me.go(p,p.at8,o.home,{flat:1,ms:420,arc:6});g.off();me.drop(p,150);await me.wait(60);}});}
 /* one amount on one report, or one expense on one line of the income statement */
 function tryOn(k,e,from){const pn=e.closest('.ds9');if(!pn)return;const l=e.closest('.ln9'),part=from?.12:.7;
  if(k[0]==='r'){const x=A.L.rows.find(r=>'r'+r[0]===k),home=lr.querySelector(`[data-r="${k.slice(1)}"]`);if(pn===bs||!l||!cfg.lines.some(y=>y.k===l.dataset.k)){pick=k;paint();msg(pn===bs?'<b>לא למאזן.</b> הוצאה מתארת את השנה כולה. היא שייכת לדוח רווח והפסד.':'שחררו את ההוצאה על אחת השורות של הדוח.','bad');return;}
   if(l.dataset.k===cfg.xp[k.slice(1)].to){put([k],from);return;}const no=l.firstChild.textContent;wrong({t:P(x[2]),from:from||home,home,to:l,part,say:`<b>לא בשורה ״${no}״.</b> שאלו מה סוג ההוצאה: העלות של מה שנמכר, הוצאה כדי למכור, הוצאה כללית של העסק, מחיר ההלוואה או מס?`});return;}
  const a=A[k];if((pn===bs)===(a.to==='bs')){const z=l&&A[l.dataset.k];if(z&&pn===bs&&z.g!==a.g){const S9=['נכס: משאב של החברה','התחייבות: חוב של החברה לאחרים','הון עצמי: השקעה של הבעלים'];wrong({t:P(a.v),from:from||ti(k),home:ti(k),to:l,part,say:`<b>הדוח נכון, הצד לא.</b> ${esc(a.n)} הוא ${S9[a.g]}.`});return;}put([k],from);return;}
  wrong({t:P(a.v),from:from||ti(k),home:ti(k),to:pn,part,say:a.to==='bs'?`<b>לא לדוח רווח והפסד.</b> ${esc(a.n)}: זו יתרה, כמה יש ביום אחד, <span class="n">31.12.2026</span>. יתרות שייכות למאזן.`:'<b>לא ישירות למאזן.</b> הכנסות והוצאות מתארות שנה שלמה. למאזן יגיע רק ההפרש ביניהן, הרווח הנקי, בתוך העודפים.'});}
 function choose(k){MO.stop();if(k[0]==='r'){pick=done.has(k)?null:k;paint();if(pick)msg(`נבחר: <b>${esc(A.L.rows.find(r=>'r'+r[0]===k)[1])}</b>. לאיזו שורה בדוח? לחצו עליה, או גררו.`);return;}
  pick=done.has(k)?null:k;ledger(k);paint();[...lr.children].forEach((e,i)=>{if(!NOFLY())e.animate([{opacity:0,transform:'translateY(-10px)'},{opacity:1,transform:'none'}],{duration:170,delay:i*45,fill:'backwards'});});msg(pick?`<b>העמודה של ${esc(A[k].n.replace(/ \(.*/,''))} נפתחה:</b> כל השורות שלה, והסך. לאיזה דוח הוא הולך? לחצו על הדוח, או גררו אליו.`:why(k),pick?'':'ok');}
 let d=null;const end=()=>{if(d){if(d.g)d.g.remove();if(d.r)d.r.remove();d=null;}};
 w.addEventListener('pointerdown',e=>{const t=e.target.closest('.ti9'),r=e.target.closest('.lw9.dr9');if(!t&&!r||e.button)return;e.preventDefault();const k=t?t.dataset.c:'r'+r.dataset.r;end();d={x:e.clientX,y:e.clientY,k,id:e.pointerId,t:P(t?A[k].v:A.L.rows.find(x=>'r'+x[0]===k)[2])};});
 window.addEventListener('pointermove',e=>{if(!d||e.pointerId!==d.id)return;if(!sl.classList.contains('on')){end();return;}if(!d.g){if(done.has(d.k)||Math.hypot(e.clientX-d.x,e.clientY-d.y)<6)return;const k=d.k,keep=d;d=null;choose(k);d=keep;d.g=el8('div','fly8 dg8',d.t);d.g.style.background=k[0]==='r'?'#7d5a00':col(k);d.r=el8('div','rg8 dg8 cl9');d.r.style.setProperty('--c','#d9981e');stage8.append(d.r,d.g);}
  const sr=stage8.getBoundingClientRect(),q=sr.width/1280||1,x=(e.clientX-sr.left)/q,y=(e.clientY-sr.top)/q,g=d.g;d.p={x:x-g.offsetWidth/2,y:y-g.offsetHeight/2,w:g.offsetWidth,h:g.offsetHeight};g.style.transform=`translate(${d.p.x}px,${d.p.y}px)`;
  const t=document.elementFromPoint(e.clientX,e.clientY),c=t&&w.contains(t)?(d.k[0]==='r'?t.closest('.is9 .ln9'):t.closest('.ds9')):null;if(c!==d.c){d.c=c;const bx=c&&MO.box([c]),s=d.r.style;s.display=bx?'block':'none';if(bx){s.left=bx.x+'px';s.top=bx.y+'px';s.width=bx.w+'px';s.height=bx.h+'px';}}});
 window.addEventListener('pointerup',e=>{if(!d||e.pointerId!==d.id)return;const q=d;end();if(!q.g){choose(q.k);return;}w.__dg=e.timeStamp;const t=document.elementFromPoint(e.clientX,e.clientY);if(t&&w.contains(t)&&t.closest('.ds9'))tryOn(q.k,t,q.p);else msg('הסכום חזר למקומו. שחררו אותו מעל אחד הדוחות.','bad');});window.addEventListener('pointercancel',end);
 w.addEventListener('click',e=>{if(w.__dg&&e.timeStamp-w.__dg<60)return;const x=e.target.closest('.bar8 button');if(x){const k=x.dataset.k;if(k==='next'){MO.stop();const n=nextOf();if(n&&!askS(n))put([n]);}if(k==='row'){MO.stop();stage();}if(k==='reset')reset();return;}const p=e.target.closest('.ds9');if(p&&!MO.on(w)){if(pick)tryOn(pick,e.target);else msg('קודם בוחרים סכום בשורת הסיכום, ואז את הדוח שלו.','bad');}});
 w.addEventListener('keydown',e=>{const t=e.target.closest&&e.target.closest('.ti9');if(t&&(e.key==='Enter'||e.key===' ')){e.preventDefault();e.stopPropagation();choose(t.dataset.c);}});
 function reset(){MO.stop();asked.clear();done=new Set();air.clear();pick=null;ledger(null);paint();msg('זו שורת הסיכום של הלוח. לאיזה דוח הולך כל סכום? גררו אותו אל המאזן או אל דוח רווח והפסד. לחיצה על סכום פותחת את העמודה שלו.');}
 MO.pace($1('.bar8'),$1('.pg8'));$1('.sheet').__api={stepActive:()=>!!nextOf()||MO.on(w),stepNext:()=>{if(MO.on(w)){MO.stop();return;}stage();},render(){},buildAll(){}};
 new MutationObserver(()=>{if(!sl.classList.contains('on'))end();}).observe(sl,{attributes:true,attributeFilter:['class']});
 w.__s9={ORD,put,tryOn,choose,reset,left:()=>ORD.filter(k=>!done.has(k)).length,all:()=>{const f=window.__noFly;window.__noFly=true;put(ORD.slice());window.__noFly=f;}};reset();});
/* the completed board, on demand */
document.addEventListener('click',e=>{if(!e.target.closest('.brd9,.src9 [data-k="brd"]'))return;e.preventDefault();e.stopPropagation();const t=document.querySelector('.fl9');if(t)openOv(t.innerHTML,'bd9o');},true);
/* the balance sheet balances: the comic pause comes in, in the empty cells under the assets */
document.querySelectorAll('.hj8').forEach(p=>{const sl=p.closest('.slide'),h=sl.querySelector('.xlq .sheet'),api=h.__api,r1=api.render;api.render=()=>{r1();if(MO.on(h))return;const a=api.get('F16'),b=api.get('H16'),f=api.get('H14');sl.classList.toggle('bal9',a===250750&&b===250750&&typeof f==='number');};api.render();});
/* the tools stand under the sheet in this deck: whatever is under it takes its height from the sheet, never from the footer */
{const f0=window.__fitSheets;if(f0)window.__fitSheets=sl=>{f0(sl);const S=document.getElementById('stage').getBoundingClientRect(),k=S.width/1280||1;sl.querySelectorAll('.xlq').forEach(q=>{const w=q.querySelector('.xl-wrap');if(!w||sl.id==='x1r'||!w.offsetHeight)return;const over=(q.getBoundingClientRect().bottom-S.top)/k-682;if(over>0){const z=q.closest('.afit'),m=z?parseFloat(getComputedStyle(z).zoom)||1:1;w.style.maxHeight=Math.max(150,w.offsetHeight-Math.ceil(over/m))+'px';}});};}
document.querySelectorAll('.hw8').forEach(p=>{const sl=p.closest('.slide'),h=sl.querySelector('.xlq .sheet'),api=h.__api,r1=api.render;api.render=()=>{r1();if(MO.on(h))return;const v=api.get('C9'),z=api.get('C2');sl.classList.toggle('win9',typeof v==='number'&&Math.abs(v-800/520)<1e-6&&z===0);};api.render();});
/* the meaning of a ratio opens when its result is right */
document.querySelectorAll('.rc9').forEach(r=>{const sl=r.closest('.slide'),h=sl.querySelector('.xlq .sheet'),api=h.__api,cs=[...r.children],r1=api.render;api.render=()=>{r1();if(MO.on(h))return;cs.forEach(c=>{const v=api.get(c.dataset.cell),w=+c.dataset.v,on=typeof v==='number'&&Math.abs(v-w)<1e-6*Math.max(1,w),was=c.classList.contains('op9');c.classList.toggle('op9',on);if(on&&!was&&!NOFLY()&&sl.classList.contains('on'))c.querySelector('.rm9').animate([{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:420,easing:'ease-out'});});};api.render();});

/* ---------- the envelope: five questions around every topic ---------- */
document.querySelectorAll('.env8').forEach(w=>{const tp=[...w.querySelectorAll('.tp8')],bs=[...w.querySelectorAll('[data-eq]')],out=w.querySelector('.eo8'),sl=w.closest('.slide');let k=0,only=0;
 function paint(){tp.forEach(t=>{const q=t.dataset.q.split(' ').map(Number),lit=only?q.includes(only):q.some(x=>x<=k);t.classList.toggle('lit',lit);t.classList.toggle('dim',!!only&&!lit);});bs.forEach(x=>x.classList.toggle('on',only?+x.dataset.eq===only:+x.dataset.eq<=k));
  const c=tp.filter(t=>t.classList.contains('lit')).length;out.innerHTML=only?`שאלה <span class="n">${only}</span> נוגעת ב-<span class="n">${c}</span> נושאים. לחיצה על נושא פותחת את השקף שבו נלמד.`:k?`אחרי שאלה <span class="n">${k}</span>: <b><span class="n">${c}</span> מתוך <span class="n">${tp.length}</span></b> הנושאים מכוסים.${c===tp.length?'<span class="cl8"> המעטפת סגורה.</span>':''}`:'לחצו על שאלה, או ״הבא״, וראו אילו נושאים היא מקיפה.';}
 /* from the question, one mark goes out to every topic it touches; a topic closes when its mark arrives, and the count follows */
 function spread(q,had){const on=tp.filter(t=>t.classList.contains('lit')),fresh=on.filter(t=>!had.includes(t)),again=on.filter(t=>!fresh.includes(t)&&t.dataset.q.split(' ').includes(String(q))),btn=bs.find(x=>+x.dataset.eq===q),col=getComputedStyle(btn).getPropertyValue('--qc').trim()||C8.res,full=on.length===tp.length&&!only,n=out.querySelectorAll('.n')[1],cl=out.querySelector('.cl8');let c=on.length-fresh.length;
  MO.play({own:w,sl,end:paint,hold:()=>{fresh.forEach(t=>t.classList.remove('lit'));if(n)n.textContent=c;if(cl)cl.style.visibility='hidden';},run:async me=>{me.pulse([btn],col,'in',520);await me.wait(140);again.forEach(t=>me.pulse([t],col,'th',760));
   await Promise.all(fresh.map((t,i)=>(async()=>{await me.wait(i*70);const p=me.pill('',col,'dot8');await me.go(p,btn,t,{flat:1,ms:520,arc:-22});t.classList.add('lit');me.pulse([t],col,'th',520);me.drop(p,90);if(n)n.textContent=++c;})()));
   if(cl)cl.style.visibility='';await me.wait(320);if(full){me.pulse([w.querySelector('.eq8'),w.querySelector('.eg8')],C8.res,'big',1500);await me.wait(1400);}}});}
 const lit=()=>tp.filter(t=>t.classList.contains('lit'));
 bs.forEach(x=>x.addEventListener('click',()=>{MO.stop();const q=+x.dataset.eq;only=only===q?0:q;paint();if(only)spread(q,[]);}));
 w.querySelector('.sheet').__api={stepActive:()=>k<5||MO.on(w),stepNext:()=>{MO.stop();if(k>=5)return;const had=only?tp.filter(t=>t.dataset.q.split(' ').some(x=>+x<=k)):lit();only=0;k++;paint();spread(k,had);},render(){},buildAll(){}};
 w.__env={set:n=>{MO.stop();k=n;only=0;paint();}};paint();});
/* the same topics at the end: what do I still have to repeat? */
document.querySelectorAll('.chk8').forEach(w=>{const tp=[...w.querySelectorAll('.tk8')],out=w.querySelector('.ko8');let S={};try{S=JSON.parse(localStorage.getItem('colman8')||'{}');}catch(_){}
 function paint(){tp.forEach(t=>{t.classList.toggle('yes',S[t.dataset.id]===1);t.classList.toggle('rep',S[t.dataset.id]===2);});const r=tp.filter(t=>S[t.dataset.id]===2),y=tp.filter(t=>S[t.dataset.id]===1).length;
  out.innerHTML=`<div><b><span class="n">${y}</span></b> נושאים אצלי, <b><span class="n">${r.length}</span></b> לחזרה, מתוך <span class="n">${tp.length}</span>.</div>`+(r.length?'<div class="kl8">'+r.map(t=>t.dataset.p).join('')+'</div>':'<div>נושאים שסומנו לחזרה יופיעו כאן, עם השקף המתאים.</div>');}
 tp.forEach(t=>t.addEventListener('click',()=>{const i=t.dataset.id;S[i]=((S[i]||0)+1)%3;try{localStorage.setItem('colman8',JSON.stringify(S));}catch(_){}paint();}));paint();});

/* ---------- an open answer: write, reveal the marking scheme point by point, and score yourself ---------- */
document.querySelectorAll('.ow8').forEach(w=>{const ch=[...w.querySelectorAll('input[type=checkbox]')],o=w.querySelector('.os8'),ta=w.querySelector('textarea'),max=ch.reduce((t,c)=>t+ +c.dataset.p,0);
 const paint=()=>{o.innerHTML=`בדיקה עצמית: <span class="n">${ch.filter(c=>c.checked).reduce((t,c)=>t+ +c.dataset.p,0)}</span> מתוך <span class="n">${max}</span>`;};
 /* until the first criterion is uncovered, the heading says when it will be */
 const cr=[...w.querySelectorAll('.cr8')],hd=w.querySelector('.oh8');hd.insertBefore(el8('b','wt8','המחוון ייחשף אחרי הכתיבה: לוחצים ״הבא״'),hd.firstChild);const wait=()=>w.classList.toggle('wait8',!cr.some(c=>c.classList.contains('show')));cr.forEach(c=>new MutationObserver(wait).observe(c,{attributes:true,attributeFilter:['class']}));wait();
 /* the first press on an empty box asks for a sentence; the scheme opens on the next one */
 let nud=false;const ph0=ta.placeholder,s0=el8('div','sheet');s0.hidden=true;w.appendChild(s0);s0.__api={stepActive:()=>!nud&&!ta.value.trim()&&!cr.some(c=>c.classList.contains('show')),stepNext:()=>{nud=true;ta.placeholder='בזוגות, שתי דקות: משפט אחד לסעיף א, עם מספר אחד מהניתוח. לחיצה נוספת תחשוף את המחוון.';ta.classList.add('nd8');},render(){},buildAll(){},buildCount:()=>nud?0:1,built:()=>nud?1:0,buildBack:()=>{nud=false;ta.placeholder=ph0;ta.classList.remove('nd8');}};
 const all8=()=>w.classList.toggle('all8',cr.every(c=>c.classList.contains('show')));cr.forEach(c=>new MutationObserver(all8).observe(c,{attributes:true,attributeFilter:['class']}));
 ch.forEach(c=>c.addEventListener('change',paint));paint();
 const key='colman8-'+w.id;try{ta.value=localStorage.getItem(key)||'';}catch(_){}ta.addEventListener('input',()=>{try{localStorage.setItem(key,ta.value);}catch(_){}});});
})();
