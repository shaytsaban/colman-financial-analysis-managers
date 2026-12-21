// node fast.mjs url outdir [ids...] : every slide, fully revealed
import {open} from './cdp.mjs';import fs from 'fs';const [,,url,out,...ids]=process.argv;fs.mkdirSync(out,{recursive:true});const b=await open(url);
await b.ev(`(()=>{const s=document.createElement('style');s.textContent='*{transition:none!important;animation:none!important}';document.head.append(s);window.__noFly=true;})()`);
const all=await b.ev(`window.__deck.slides.map(s=>s.id)`);
for(const i of (ids.length?ids:all)){await b.ev(`(()=>{const D=window.__deck,s=D.slides.find(x=>x.id==='${i}');D.go(s.id);D.setAll(s,true);s.querySelectorAll('.mc').forEach(m=>{m.classList.add('done');m.querySelectorAll('.o')[+m.dataset.a].classList.add('ok');});
 ${process.env.SOLVE?`s.querySelectorAll('.flyb').forEach(f=>f.__t8.all());s.querySelectorAll('.xlq [data-x=solve]').forEach(x=>x.click());s.querySelectorAll('.env8').forEach(x=>x.__env.set(5));`:''}})()`);await new Promise(r=>setTimeout(r,process.env.SOLVE?900:350));await b.shot(`${out}/${String(all.indexOf(i)+1).padStart(3,'0')}-${i}.png`);}
console.log(all.length,'errors',b.errs);await b.close();
