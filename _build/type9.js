
/* Meeting 9 (Shay, 31.12.2026): a student who wants to can type, and does not have to press "next". On every flying board: the name of the group, the
   amount, or the address of its cell. The board checks it with its own rules (tryAt), so a typed answer and a dragged one get the same feedback. */
(function(){
 const N=s=>String(s).replace(/[״"׳'.,;:()!?₪\-]/g,' ').replace(/(^|\s)[ובלהמכש](?=(נכס|התחי|עלות|הכנס|מכיר|הנהל|מימון|הון|מקור|שימוש))/g,'$1').replace(/\s+/g,' ').trim(),num=s=>{const t=String(s).replace(/[,\s₪%=]/g,'');return /^-?\d+(\.\d+)?$/.test(t)?+t:null;};
 const AL={rev:['הכנסה','הכנסות','מכירות','הכנסות ממכירות'],cogs:['עלות','עלות מכירות','עלות המכירות','עלות מכר','עלות המכר'],sell:['שיווק','מכירה','מכירה ושיווק','מכירה שיווק','הוצאות מכירה ושיווק','הוצאות מכירה','הוצאות שיווק'],ga:['הנהלה','כלליות','הנהלה וכלליות','הנהלה כלליות','הוצאות הנהלה וכלליות','הוצאות הנהלה'],fin:['מימון','הוצאות מימון','הוצאת מימון','ריבית'],
  ca:['נכס שוטף','נכסים שוטפים'],nca:['נכס לא שוטף','נכסים לא שוטפים','רכוש קבוע'],cl:['התחייבות שוטפת','התחייבויות שוטפות'],ncl:['התחייבות לא שוטפת','התחייבויות לא שוטפות'],eq:['הון','הון עצמי'],src:['מקור','מקורות'],use:['שימוש','שימושים'],b1:['עד 30','עד 30 יום','0 עד 30','30'],b2:['31 עד 60','31 עד 60 יום','31 60','60'],b3:['61 עד 90','61 עד 90 יום','61 90','90'],b4:['מעל 90','מעל 90 יום','יותר מ 90','90+']};
 const HALF={'נכסים':['ca','nca'],'נכס':['ca','nca'],'התחייבות':['cl','ncl'],'התחייבויות':['cl','ncl'],'שוטף':['ca','cl'],'שוטפים':['ca'],'שוטפות':['cl'],'לא שוטף':['nca','ncl'],'הוצאה':['cogs','sell','ga','fin'],'הוצאות':['cogs','sell','ga','fin']};
 document.querySelectorAll('.flyb').forEach(b=>{const A=b.__t8,cfg=JSON.parse(b.dataset.cfg),bar=b.querySelector('.bar8'),host=b.querySelector('.sheet'),fb=b.querySelector('.fb8'),sl=b.closest('.slide');if(!A||!bar||cfg.mode==='post')return;const api=host.__api,sort=cfg.mode==='sort';
  const f=document.createElement('form');f.className='ty9';f.innerHTML='<label></label><input type="text" autocomplete="off" spellcheck="false" dir="rtl"><button type="submit">בדיקה</button>';bar.insertBefore(f,bar.querySelector('[data-k="all"]')||bar.querySelector('.pg8'));
  const lb=f.querySelector('label'),inp=f.querySelector('input'),say=(h,c)=>{fb.className='fb8 '+(c||'');fb.innerHTML=h;};let cur=-1;
  const done=i=>{const it=A.T[i];return Object.entries(api.sheet.raw).some(([a,v])=>v==='='+it.src||v==='=-'+it.src);};
  const first=()=>A.T.findIndex((_,i)=>!done(i));
  const next=()=>{const s=A.state();if(!s.left){lb.textContent='✔ הלוח הושלם';inp.disabled=true;return;}inp.disabled=false;
   if(sort){if(cur<0||cur>=A.T.length||done(cur))cur=first();if(cur<0)return;lb.innerHTML='⌨️ לאיזו קבוצה: <b></b>?';lb.querySelector('b').textContent=api.get(A.T[cur].lab);inp.placeholder='מקלידים את שם הקבוצה';}
   else{lb.innerHTML='⌨️ הסכום או התא:';inp.placeholder='סכום, או כתובת של תא';}};
  f.addEventListener('submit',e=>{e.preventDefault();const v=inp.value.trim();if(!v)return;next();
   if(sort){const t=N(v),K=Object.keys(cfg.sections),k=K.find(k=>N(cfg.sections[k].name)===t||(AL[k]||[]).some(x=>N(x)===t));
    if(!k){const h=(HALF[t]||[]).filter(x=>K.includes(x));say(h.length?'<b>כמעט. צריך שם מלא:</b> '+h.map(x=>cfg.sections[x].name).join(', או ')+'?':'<b>אין בלוח קבוצה בשם הזה.</b> הקבוצות: '+K.map(x=>cfg.sections[x].name).join(', ')+'.','bad');inp.select();return;}
    const e0=A.state().err;A.pick(cur);A.tryAt(cfg.sections[k].area[0]);if(A.state().err>e0){inp.select();return;}inp.value='';cur=-1;next();api.render();return;}
   const s=cfg.steps[A.state().cur];if(!s)return;const n=num(v),ad=v.replace(/[=$\s]/g,'').toUpperCase(),open=s.srcs.filter(x=>!String(api.raw(s.cell)||'').includes(x)),val=a=>Math.abs(+api.get(a));let go=null;
   const had=s.srcs.filter(x=>!open.includes(x));if(had.includes(ad)||n!=null&&had.some(a=>Math.abs(val(a)-n)<.006)&&!open.some(a=>Math.abs(val(a)-n)<.006)){say('<b>הסכום הזה כבר בחישוב.</b> איזה סכום מצטרף אליו?','bad');inp.select();return;}
   if(/^[A-Z]\d+$/.test(ad))go=[ad];else if(/^[A-Z]\d+(\+[A-Z]\d+)+$/.test(ad))go=ad.split('+').filter(x=>!had.includes(x));else if(n!=null){const m=open.find(a=>Math.abs(val(a)-n)<.006);if(m)go=[m];else if(open.length>1&&Math.abs(open.reduce((t,a)=>t+val(a),0)-n)<.006)go=open.slice();else{const w=cfg.src.find(a=>typeof api.get(a)==='number'&&Math.abs(val(a)-n)<.006);if(w)go=[w];}}
   if(!go){say('<b>הסכום הזה לא מופיע בנתונים.</b> חפשו אותו בטבלה, והקלידו את הסכום או את כתובת התא.','bad');inp.select();return;}
   const e0=A.state().err,l0=A.state().left;for(const a of go){A.tryAt(a);if(A.state().err>e0)break;}if(A.state().err>e0||A.state().left===l0){if(A.state().err===e0)say('<b>התא הזה אינו מהנתונים של החישוב.</b> '+(s.hint||''),'bad');inp.select();return;}inp.value='';next();});
  /* a row that was picked with the mouse becomes the row that is typed */
  host.addEventListener('pointerdown',e=>{const td=e.target.closest('td');if(!td||!sort)return;const a=td.dataset.a,i=A.T.findIndex((it,j)=>!done(j)&&(it.src===a||it.lab===a||(it.more||[]).includes(a)));if(i>=0){cur=i;}setTimeout(next,30);},true);
  ['pointerdown','mousedown','click','dblclick','keydown'].forEach(v=>f.addEventListener(v,e=>e.stopPropagation()));
  bar.addEventListener('click',()=>setTimeout(()=>{next();},60));new MutationObserver(()=>next()).observe(b.querySelector('.cnt8'),{childList:true,subtree:true,characterData:true});next();
  b.__ty9={type:v=>{inp.value=v;f.requestSubmit();},cur:()=>cur};
 });
})();
