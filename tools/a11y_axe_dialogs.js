const {chromium}=require('playwright');const fs=require('fs');const SP=process.cwd();const AX=fs.readFileSync(SP+'/lint/node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();
for(const th of ['light','dark']){const pg=await (await b.newContext({viewport:{width:1440,height:900}})).newPage();
await pg.route(/fonts\.|wikipedia|wikidata|overpass/,r=>r.abort());
await pg.goto('file://'+SP+'/site/desk/index.html');await pg.waitForTimeout(3500);
if(await pg.evaluate(()=>document.documentElement.getAttribute('data-theme'))!==th){await pg.click('#themeToggle');await pg.waitForTimeout(500)}
await pg.evaluate(AX);
const scan=async(l)=>{const r=await pg.evaluate(()=>axe.run(document,{resultTypes:['violations']}));console.log(th,l,r.violations.length,r.violations.map(v=>v.id+'×'+v.nodes.length+' '+v.nodes[0].target.join(' ').slice(0,50)).join(' | '))};
await pg.click('#btnBell');await pg.waitForTimeout(700);await scan('barometre');await pg.keyboard.press('Escape');await pg.waitForTimeout(300);
await pg.click('#btnCoal');await pg.waitForTimeout(700);await scan('coalition');await pg.keyboard.press('Escape');await pg.waitForTimeout(300);
await pg.click('#tabSimulator');await pg.waitForTimeout(800);await scan('simulator');
await pg.click('#btnSwing').catch(()=>{});await pg.waitForTimeout(500);await scan('simulator+swing');
await pg.close();}
await b.close();})();
