/**
 * 服务端：静态文件 + 高德驾车路线代理(/api/driving)
 *
 * 全部高德凭据均从环境变量读取，源码不含任何明文 Key。
 * 本地开发：复制 .env.example 为 .env 填入真实值，再 node server.js
 * 容器部署：docker compose 会自动读取同目录 .env
 *
 * 必需环境变量：
 *   AMAP_WEB_KEY      高德 Web 服务 Key —— 仅服务端使用，不下发浏览器
 *   AMAP_JS_KEY       高德 JS API Key —— 注入前端，需在高德控制台配域名白名单
 *   AMAP_JS_SECURITY  高德 JS 安全密钥 —— 注入前端，与上面的 JS Key 配对
 */
const http = require('http');
const https = require('https');
const fs = require('fs');
const path = require('path');

// 无 .env 支持库依赖，手动解析同目录 .env（仅在未由外部注入时生效）
(function loadDotEnv() {
  const envPath = path.join(__dirname, '.env');
  if (!fs.existsSync(envPath)) return;
  fs.readFileSync(envPath, 'utf8').split(/\r?\n/).forEach(line => {
    const m = line.match(/^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)\s*$/);
    if (!m) return;
    const key = m[1];
    const val = m[2].replace(/^["']|["']$/g, '');
    if (process.env[key] === undefined) process.env[key] = val;
  });
})();

const PORT = process.env.PORT || 9000;
const HOST = process.env.HOST || '0.0.0.0';
const DIR = __dirname;
const AMAP_KEY = process.env.AMAP_WEB_KEY || '';
const AMAP_JS_KEY = process.env.AMAP_JS_KEY || '';
const AMAP_JS_SECURITY = process.env.AMAP_JS_SECURITY || '';
const STRATEGY = 7; // 不走高架且不走高速

// 启动即校验，避免带着空 Key 跑起来后才在浏览器里报错
const missing = [];
if (!AMAP_KEY) missing.push('AMAP_WEB_KEY');
if (!AMAP_JS_KEY) missing.push('AMAP_JS_KEY');
if (!AMAP_JS_SECURITY) missing.push('AMAP_JS_SECURITY');
if (missing.length) {
  console.error('[启动失败] 缺少环境变量: ' + missing.join(', '));
  console.error('请复制 .env.example 为 .env 并填入高德凭据，或在容器运行时用 -e 注入。');
  process.exit(1);
}

const MIME = { '.html':'text/html', '.js':'application/javascript', '.css':'text/css',
  '.json':'application/json', '.png':'image/png', '.jpg':'image/jpeg', '.svg':'image/svg+xml' };

function amapDriving(origin, destination) {
  return new Promise((resolve, reject) => {
    const url = 'https://restapi.amap.com/v3/direction/driving?key=' + AMAP_KEY +
      '&origin=' + encodeURIComponent(origin) + '&destination=' + encodeURIComponent(destination) +
      '&strategy=' + STRATEGY + '&extensions=base';
    https.get(url, res => {
      let d = ''; res.on('data', c => d += c);
      res.on('end', () => {
        try {
          const j = JSON.parse(d);
          if (j.status !== '1' || !j.route || !j.route.paths || !j.route.paths.length) {
            return reject(new Error('amap:' + j.info));
          }
          const path0 = j.route.paths[0];
          const polyline = [];
          (path0.steps || []).forEach(st => {
            (st.polyline || '').split(';').forEach(seg => {
              const ll = seg.split(',');
              if (ll.length === 2) polyline.push([+ll[0], +ll[1]]);
            });
          });
          resolve({
            distance: +path0.distance,
            duration: +path0.duration,
            strategy: +path0.strategy,
            polyline,
            steps: (path0.steps || []).map(st => ({ instruction: st.instruction, distance: +st.distance, duration: +st.duration }))
          });
        } catch (e) { reject(e); }
      });
    }).on('error', reject);
  });
}

const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://localhost');
  if (u.pathname === '/api/driving') {
    const origin = u.searchParams.get('origin');
    const destination = u.searchParams.get('destination');
    if (!origin || !destination) { res.writeHead(400); return res.end('missing params'); }
    amapDriving(origin, destination)
      .then(d => { res.writeHead(200, {'Content-Type':'application/json'}); res.end(JSON.stringify(d)); })
      .catch(e => { res.writeHead(502, {'Content-Type':'application/json'}); res.end(JSON.stringify({error:String(e.message||e)})); });
    return;
  }
  let p = decodeURIComponent(u.pathname);
  if (p === '/' || p === '/index.html' || p === '/index') p = '/index.html';
  const fp = path.join(DIR, p);
  if (!fp.startsWith(DIR)) { res.writeHead(403); return res.end('forbidden'); }
  fs.readFile(fp, (err, data) => {
    if (err) { res.writeHead(404); return res.end('not found'); }
    const ext = path.extname(fp);
    // HTML 响应时把占位符替换为真实凭据，源码文件本身始终保持无密钥状态
    if (ext === '.html') {
      const html = data.toString('utf8')
        .split('__AMAP_JS_KEY__').join(AMAP_JS_KEY)
        .split('__AMAP_JS_SECURITY__').join(AMAP_JS_SECURITY);
      res.writeHead(200, {'Content-Type': 'text/html; charset=utf-8'});
      return res.end(html);
    }
    res.writeHead(200, {'Content-Type': MIME[ext] || 'application/octet-stream'});
    res.end(data);
  });
});

server.listen(PORT, HOST, () => console.log('服务已启动: http://' + HOST + ':' + PORT + '/'));
