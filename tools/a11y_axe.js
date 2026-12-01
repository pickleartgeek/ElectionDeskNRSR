const {chromium}=require('playwright');const fs=require('fs');const SP=process.cwd();const AX=fs.readFileSync(SP+'/lint/node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();
const runs=[['landing','/site/index.html',1440,900,'dark'],['landing-m','/site/index.html',390,800,'dark'],['desk','/site/desk/index.html',1440,900,'dark'],['desk-light','/site/desk/index.html',1440,900,'light'],['desk-m','/site/desk/index.html',390,800,'dark']];
for(const [n,u,w,h,th] of runs){const pg=await (await b.newContext({viewport:{width:w,height:h}})).newPage();
await pg.route(/fonts\.|wikipedia|wikidata|overpass/,r=>r.abort());
await pg.goto('file://'+SP+u);await pg.waitForTimeout(4500);
if(th==='light'){await pg.evaluate(()=>{const b=document.querySelector('#btnTheme,[data-theme-toggle],#themeToggle');b&&b.click()});await pg.waitForTimeout(600);}
await pg.evaluate(AX);const r=await pg.evaluate(()=>axe.run(document,{resultTypes:['violations']}));
console.log('==',n,'theme',await pg.evaluate(()=>document.documentElement.getAttribute('data-theme')),'violations',r.violations.length);
r.violations.forEach(v=>console.log(' ',v.impact,v.id,v.nodes.length,'|',v.nodes.slice(0,2).map(x=>x.target.join(' ').slice(0,60)).join(' ; ')));
await pg.close();}
await b.close();})();
