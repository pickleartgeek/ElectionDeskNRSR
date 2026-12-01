const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const pg=await b.newPage();await pg.goto('file://'+process.argv[2]+'/desk/index.html');await pg.waitForTimeout(4500);
const o=await pg.evaluate(()=>({groups:__ED_DEMO.GROUPS.map(g=>({id:g.id,dim:g.dim})),SH:__ED_DEMO.SH,NAT:__ED_DEMO.NAT}));
fs.writeFileSync('sh.json',JSON.stringify(o));console.log(o.groups.length,Object.keys(o.SH).length);await b.close();})();
