const fs = require('fs');
const HTML = 'index.html';
let html = fs.readFileSync(HTML, 'utf8');
const corr = require('./corrections.json');

const cmap = {};
corr.items.forEach(c => { if (c.status === 'verified') cmap[c.name] = c; });

// 解析现有 SPOTS 数组
const m = html.match(/const SPOTS = (\[[\s\S]*?\n\];)/);
if (!m) { console.error('未找到 SPOTS'); process.exit(1); }
const arrCode = m[1];
const SPOTS = (new Function('var SPOTS = ' + arrCode + '; return SPOTS;'))();

function esc(s){ return String(s).replace(/\\/g,'\\\\').replace(/'/g,"\\'"); }

let updated = 0;
const lines = SPOTS.map(s => {
  const c = cmap[s.n];
  let lat = s.lat, lng = s.lng, extra = '';
  if (c) { lat = c.lat; lng = c.lng; extra = `,addr:'${esc(c.addr||'')}',v:1`; updated++; }
  return `  {n:'${esc(s.n)}',lat:${lat},lng:${lng},p:'${esc(s.p)}',c:'${esc(s.c)}',d:'${esc(s.d)}'${extra}},`;
});

const newBlock = 'const SPOTS = [\n' + lines.join('\n') + '\n];';
html = html.replace(/const SPOTS = \[[\s\S]*?\n\];/, newBlock);
fs.writeFileSync(HTML, html);
console.log('已更新坐标点数:', updated, '/', SPOTS.length);
console.log('HTML 已写回', HTML);
