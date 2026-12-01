const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1500,height:1000}});await pg.goto('file://'+process.argv[2]+'/desk/index.html');await pg.waitForTimeout(4500);
const out={};
for (const [id,slugs] of [['nrsr2020',['smer_sd','sas','sns','kdh','sme_rodina','olano','koalicia_ps_a_spolu']],['nrsr2023',['smer_sd','sas','sns','kdh','sme_rodina','olano_a_priatelia_ku_a_za_ludi','ps']]]) {
  await pg.click('#electionBtn'); await pg.click(`#electionMenu button[data-election="${id}"]`); await pg.waitForTimeout(2000);
  await pg.evaluate(()=>{ __ED_STATE.state.sim.swingGeo='realistic'; });
  out[id]=await pg.evaluate((slugs)=>{const S=__ED_STATE; const o={}; for(const s of slugs){ o[s]={}; for(const c of S.MUNI_CODES) o[s][c]=__ED_SWG(c,s);} return {mode:S.state.sim.swingGeo, merge:S.state.sim.mergePD, w:o};},slugs);
}
fs.writeFileSync('appw.json',JSON.stringify(out)); console.log(Object.keys(out), out.nrsr2020.mode, out.nrsr2023.merge); await b.close();})();
