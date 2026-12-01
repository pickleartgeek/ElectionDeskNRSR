const {chromium}=require('playwright');const SP=process.cwd();
(async()=>{const b=await chromium.launch({args:['--enable-precise-memory-info','--js-flags=--expose-gc']});const ctx=await b.newContext({viewport:{width:1500,height:900}});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.route(/fonts\.|wikipedia|wikidata|overpass/,r=>r.abort());
await pg.addInitScript(()=>{window.__lt=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__lt.push(Math.round(e.duration)))).observe({entryTypes:['longtask']})}catch(e){}
window.__raf=0;const o=window.requestAnimationFrame;});
const t0=Date.now();await pg.goto('file://'+SP+'/site/desk/index.html');
const nav=await pg.evaluate(()=>{const n=performance.getEntriesByType('navigation')[0];return{dcl:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd)}});
await pg.waitForFunction(()=>document.querySelectorAll('#resultsList .result-row').length>0,{timeout:30000});console.log('first results ms',Date.now()-t0,nav);
await pg.waitForTimeout(3000);
const heap=async()=>pg.evaluate(()=>{gc&&gc();return Math.round(performance.memory.usedJSHeapSize/1e6)});
console.log('heap MB idle',await heap(),'longtasks',await pg.evaluate(()=>window.__lt));
// render cost: time renderMap repeated
const rm=await pg.evaluate(()=>{const R=window.__ED_RENDER;const out={};for(const m of ['choropleth','districts','regions']){window.__ED_SETMODE(m);const t=[];for(let i=0;i<8;i++){const s=performance.now();R.renderMap();t.push(performance.now()-s)}t.sort((a,b)=>a-b);out[m]=Math.round(t[4]*10)/10}return out});console.log('renderMap median ms',rm);
await pg.evaluate(()=>window.__ED_SETMODE('choropleth'));
// pan/zoom fps
const fps=await pg.evaluate(()=>new Promise(res=>{const c=document.querySelector('canvas');const r=c.getBoundingClientRect();let n=0,t0=performance.now();function f(){n++;if(performance.now()-t0<2000)requestAnimationFrame(f);else res(Math.round(n/2))}
let k=0;const iv=setInterval(()=>{c.dispatchEvent(new WheelEvent('wheel',{deltaY:k++%2?-120:120,clientX:r.left+r.width/2,clientY:r.top+r.height/2,bubbles:true,cancelable:true}))},60);setTimeout(()=>clearInterval(iv),1900);requestAnimationFrame(f)}));console.log('fps during wheel zoom',fps);
// element/listener counts
console.log('DOM nodes',await pg.evaluate(()=>document.getElementsByTagName('*').length));
// simulator run full + heap growth
await pg.click('#tabSimulator');await pg.waitForTimeout(500);const h0=await heap();
const ts=Date.now();await pg.click('#btnStart');
await pg.waitForFunction(()=>window.__ED_STATE.state.sim.playbackState==='finished',{timeout:240000}).catch(()=>console.log('not finished'));
console.log('full count ms',Date.now()-ts,'heap before',h0,'after',await heap(),'longtasks>50:',await pg.evaluate(()=>window.__lt.filter(x=>x>50).length),'max',await pg.evaluate(()=>Math.max(0,...window.__lt)));
// idle CPU: measure main-thread busy over 5s
const cdp=await ctx.newCDPSession(pg);await cdp.send('Performance.enable');const m0=await cdp.send('Performance.getMetrics');await pg.waitForTimeout(5000);const m1=await cdp.send('Performance.getMetrics');
const g=(m,n)=>m.metrics.find(x=>x.name===n).value;console.log('idle script ms/5s',Math.round((g(m1,'ScriptDuration')-g(m0,'ScriptDuration'))*1000),'task ms/5s',Math.round((g(m1,'TaskDuration')-g(m0,'TaskDuration'))*1000),'listeners',g(m1,'JSEventListeners'),'nodes',g(m1,'Nodes'));
console.log(errs.join('\n')||'no errors');await b.close();})();
