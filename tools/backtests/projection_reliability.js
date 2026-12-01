const {chromium}=require('playwright'); const SP=process.argv[2]; const EL=process.argv[3]||'nrsr2023', N=+(process.argv[4]||60), PSV=+(process.argv[5]||0.03);
(async()=>{const b=await chromium.launch();const pg=await (await b.newContext({viewport:{width:1400,height:900}})).newPage();
await pg.route(/fonts\.|wikipedia|wikidata|overpass/,r=>r.abort());
await pg.goto('file://'+SP+'/site/desk/index.html');await pg.waitForTimeout(3500);
await pg.evaluate(w=>{window.__WD=w;},+(process.argv[6]||0.18)); const out=await pg.evaluate(async({EL,N,PSV})=>{
 const ST=window.__ED_STATE,U=window.__ED_UTILS,S=ST.state.sim; if(EL!==ST.state.electionId) ST.setElection(EL);
 ST.state.mode='simulator'; S.mergePD=false; window.__ED_PROJ_S=PSV; window.__ED_PROJ_W=0.18; window.__ED_PROJ_A=+(window.__WD||0); window.__ED_PROJ_T=+(window.__TAU||80);
 const FR=[.005,.01,.02,.05,.1,.25,.5,.75]; const R={}; FR.forEach(f=>R[f]={fp:[],bl:[],cov:0,n:0,maxFirst:[],ord:null});
 for(let t=0;t<N;t++){
  ST.randomizeSwings(); ST.recomputeSimulation(); await new Promise(r=>setTimeout(r,60));
  S.order=window.__ED_ORDERFN(S); const codes=Object.keys(S.simMuni); let tot=0,agg={}; codes.forEach(c=>{const m=S.simMuni[c];tot+=m.total_votes;for(const k in m.votes)agg[k]=(agg[k]||0)+m.votes[k];});
  const fin=U.allocateSeats(agg,tot,U.SEAT_TOTAL,U.THRESHOLD_PCT), win=Object.keys(agg).sort((a,b)=>agg[b]-agg[a])[0];
  const gov=['smer_sd','hlas_sd','sns'].reduce((a,x)=>a+(fin[x]||0),0)>=76;
  for(const f of FR){ S.revealedSet=new Set(S.order.slice(0,Math.max(15,Math.floor(f*S.order.length)))); S.playbackState='running';
    const r=window.__ED_EXT4.projCompute(300); if(!r) continue; const Rf=R[f];
    r.slugs.forEach(x=>{ if(r.first[x]>0.005) Rf.fp.push([r.first[x], x===win?1:0]); });
    Rf.maxFirst.push(Math.max(...r.slugs.map(x=>r.first[x])));
    if(r.blocs.length==2) Rf.bl.push([r.blocs[0].p, gov?1:0]);
    Object.keys(r.seats).forEach(x=>{ if(r.first[x]<0.01&&!(fin[x]>0)) return; const a=r.seats[x]; Rf.n++; if((fin[x]||0)>=a.lo&&(fin[x]||0)<=a.hi) Rf.cov++; });
  } S.playbackState='idle'; }
 return R;},{EL,N,PSV});
const bins=[[0,.1],[.1,.3],[.3,.7],[.7,.9],[.9,1.01]];
const rel=(pairs)=>bins.map(([a,b])=>{const s=pairs.filter(p=>p[0]>=a&&p[0]<b); return s.length? `${(a*100)|0}-${Math.min(100,(b*100)|0)}%: n=${s.length} said ${(s.reduce((x,p)=>x+p[0],0)/s.length*100).toFixed(0)}% actual ${(s.reduce((x,p)=>x+p[1],0)/s.length*100).toFixed(0)}%`:null}).filter(Boolean);
for(const f of Object.keys(out)){ const R=out[f]; console.log(`\n--- ${(f*100).toFixed(1)}% of municipalities reported | interval coverage (80% nominal): ${(R.cov/R.n*100).toFixed(0)}% | avg top-party prob ${(R.maxFirst.reduce((a,b)=>a+b,0)/R.maxFirst.length*100).toFixed(0)}%`); console.log(' first place:',rel(R.fp).join(' | ')); if(R.bl.length) console.log(' gov majority:',rel(R.bl).join(' | ')); }
await b.close();})();
