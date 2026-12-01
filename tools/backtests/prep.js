// node prep.js ../../   -> writes elections.json, demo.json, region.json into the current folder
global.window = {}; const fs = require('fs'), root = process.argv[2] || '../..', d = root + '/desk/data/';
for(const f of ['geo.js', 'demo.js', ...fs.readdirSync(d + 'elections').map(x => 'elections/' + x)]) eval(fs.readFileSync(d + f, 'utf8'));
fs.writeFileSync('elections.json', JSON.stringify(window.ED_DATA.elections)); fs.writeFileSync('demo.json', JSON.stringify(window.ED_DEMO));
const o = {}; for(const [c, m] of Object.entries(window.ED_DATA.geo.municipalities)) o[c] = m.region_code; fs.writeFileSync('region.json', JSON.stringify(o));
