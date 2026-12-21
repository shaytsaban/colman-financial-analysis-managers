// One headless Chrome session driven over the DevTools protocol: fast screenshots and real clicks.
import {spawn} from 'child_process';import fs from 'fs';import os from 'os';import path from 'path';
export async function open(url,w=1280,h=764){const d=fs.mkdtempSync(path.join(process.env.TMPDIR||os.tmpdir(),'cdp-'));
 const p=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--disable-gpu','--no-first-run','--hide-scrollbars','--allow-file-access-from-files',`--user-data-dir=${d}`,'--remote-debugging-port=0',`--window-size=${w},${h}`,'about:blank'],{stdio:'ignore'});
 let port;for(let i=0;i<500&&!port;i++){await new Promise(r=>setTimeout(r,150));try{port=fs.readFileSync(d+'/DevToolsActivePort','utf8').split('\n')[0];}catch{}}
 const t=(await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type==='page');const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
 let id=0;const w8={},errs=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&w8[m.id]){w8[m.id](m);delete w8[m.id];}if(m.method==='Runtime.exceptionThrown')errs.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text);};
 const send=(method,params={})=>new Promise(r=>{const i=++id;w8[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
 await send('Runtime.enable');await send('Page.enable');await send('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url});await new Promise(r=>setTimeout(r,3500));
 const ev=async x=>{const r=await send('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true});if(r.result.exceptionDetails)throw new Error(r.result.exceptionDetails.exception?.description);return r.result.result.value;};
 const shot=async f=>{const r=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(f,Buffer.from(r.result.data,'base64'));};
 const mouse=async(type,x,y)=>send('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});
 return {send,ev,shot,mouse,errs,close:async()=>{ws.close();p.kill();await new Promise(r=>setTimeout(r,400));fs.rmSync(d,{recursive:true,force:true});}};}
