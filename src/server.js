/**
 * 服务端：静态文件 + 高德驾车路线代理 + 去处数据 REST API
 *
 * 全部凭据均从环境变量读取，源码不含任何明文 Key。
 * 本地开发：复制 .env.example 为 .env 填入真实值，再 `docker compose up -d --build`
 * 容器部署：docker compose 会自动读取同目录 .env
 *
 * 必需环境变量：
 *   AMAP_WEB_KEY      高德 Web 服务 Key —— 仅服务端使用，不下发浏览器
 *   AMAP_JS_KEY       高德 JS API Key —— 注入前端，需在高德控制台配域名白名单
 *   AMAP_JS_SECURITY  高德 JS 安全密钥 —— 注入前端，与上面的 JS Key 配对
 *   AUTH_TOKEN        写接口口令 —— 收藏/打卡等修改操作需在请求头带 X-Auth-Token
 *
 * 接口一览：
 *   GET    /api/spots?q=&cat=&province=&fav=   列表 + 搜索 + 筛选
 *   GET    /api/spots/:id                      详情（含打卡记录）
 *   GET    /api/stats                          汇总统计
 *   PUT    /api/spots/:id/favorite   [鉴权]    收藏 / 取消收藏
 *   POST   /api/spots/:id/visits     [鉴权]    新增打卡
 *   DELETE /api/visits/:id           [鉴权]    删除打卡
 *   GET    /api/driving                        驾车路线代理
 */
const http = require('http');
const https = require('https');
const fs = require('fs');
const path = require('path');

// 无 .env 支持库依赖，手动解析项目根目录 .env（仅在未由外部注入时生效）
// server.js 位于 src/，.env 在项目根（src 的上级目录）
(function loadDotEnv() {
  const envPath = [path.join(__dirname, '..', '.env'), path.join(__dirname, '.env')]
    .find(p => fs.existsSync(p));
  if (!envPath) return;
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
const PUBLIC_DIR = path.join(__dirname, '..', 'public');  // 前端静态资源目录（index.html 等）
const AMAP_KEY = process.env.AMAP_WEB_KEY || '';
const AMAP_JS_KEY = process.env.AMAP_JS_KEY || '';
const AMAP_JS_SECURITY = process.env.AMAP_JS_SECURITY || '';
const AUTH_TOKEN = process.env.AUTH_TOKEN || '';
const STRATEGY = 7; // 不走高架且不走高速

// 启动即校验，避免带着空 Key 跑起来后才在浏览器里报错
const missing = [];
if (!AMAP_KEY) missing.push('AMAP_WEB_KEY');
if (!AMAP_JS_KEY) missing.push('AMAP_JS_KEY');
if (!AMAP_JS_SECURITY) missing.push('AMAP_JS_SECURITY');
if (!AUTH_TOKEN) missing.push('AUTH_TOKEN');
if (missing.length) {
  console.error('[启动失败] 缺少环境变量: ' + missing.join(', '));
  console.error('请复制 .env.example 为 .env 并填入配置，或在容器运行时用 -e 注入。');
  process.exit(1);
}

const dao = require('./db.js');
const seedResult = dao.seedIfEmpty();
if (seedResult.seeded) console.log('[初始化] 已导入种子数据 ' + seedResult.count + ' 条');

// 限行区：ban_zones 为空时自动从高德拉真实行政区边界补种（最佳努力，不阻塞启动）
const { seedZonesIfEmpty } = require('./zone_seed');
seedZonesIfEmpty().catch(e => console.warn('[初始化] 限行区补种失败（可稍后手动 node seed_zones.js）：', e.message));

const MIME = { '.html':'text/html', '.js':'application/javascript', '.css':'text/css',
  '.json':'application/json', '.png':'image/png', '.jpg':'image/jpeg', '.svg':'image/svg+xml' };

function sendJson(res, code, obj) {
  res.writeHead(code, {'Content-Type':'application/json; charset=utf-8'});
  res.end(JSON.stringify(obj));
}

/** 写接口鉴权：请求头 X-Auth-Token 需与 AUTH_TOKEN 一致。用等长比较降低时序侧信道风险 */
function authorized(req) {
  const got = req.headers['x-auth-token'] || '';
  if (got.length !== AUTH_TOKEN.length) return false;
  let diff = 0;
  for (let i = 0; i < AUTH_TOKEN.length; i++) diff |= got.charCodeAt(i) ^ AUTH_TOKEN.charCodeAt(i);
  return diff === 0;
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    let b = '';
    req.on('data', c => {
      b += c;
      if (b.length > 1e6) { reject(new Error('body too large')); req.destroy(); }
    });
    req.on('end', () => {
      if (!b) return resolve({});
      try { resolve(JSON.parse(b)); } catch (e) { reject(new Error('invalid json')); }
    });
    req.on('error', reject);
  });
}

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

/** 去处数据 API 路由。返回 true 表示已处理该请求 */
async function handleApi(req, res, u) {
  const p = u.pathname;
  const m = req.method;

  if (p === '/api/spots' && m === 'GET') {
    sendJson(res, 200, dao.listSpots({
      q:        (u.searchParams.get('q') || '').trim(),
      category: u.searchParams.get('cat') || '',
      province: u.searchParams.get('province') || '',
      favorited: u.searchParams.get('fav') || ''
    }));
    return true;
  }

  if (p === '/api/stats' && m === 'GET') { sendJson(res, 200, dao.stats()); return true; }

  if (p === '/api/zones' && m === 'GET') {
    sendJson(res, 200, dao.listZones());
    return true;
  }

  let mt = p.match(/^\/api\/spots\/(\d+)$/);
  if (mt && m === 'GET') {
    const s = dao.getSpot(+mt[1]);
    s ? sendJson(res, 200, s) : sendJson(res, 404, { error: '去处不存在' });
    return true;
  }

  // ↓↓↓ 以下为写操作，一律需要口令 ↓↓↓
  mt = p.match(/^\/api\/spots\/(\d+)\/favorite$/);
  if (mt && m === 'PUT') {
    if (!authorized(req)) { sendJson(res, 401, { error: '口令无效' }); return true; }
    const body = await readBody(req);
    const ok = dao.setFavorite(+mt[1], !!body.favorited);
    ok ? sendJson(res, 200, { id: +mt[1], favorited: !!body.favorited })
       : sendJson(res, 404, { error: '去处不存在' });
    return true;
  }

  mt = p.match(/^\/api\/spots\/(\d+)\/visits$/);
  if (mt && m === 'POST') {
    if (!authorized(req)) { sendJson(res, 401, { error: '口令无效' }); return true; }
    const body = await readBody(req);
    if (!body.visited_on || !/^\d{4}-\d{2}-\d{2}$/.test(body.visited_on)) {
      sendJson(res, 400, { error: '缺少或格式错误的 visited_on，应为 YYYY-MM-DD' });
      return true;
    }
    const dist = body.distance === '' || body.distance == null ? null : Number(body.distance);
    if (dist !== null && (!isFinite(dist) || dist < 0)) {
      sendJson(res, 400, { error: 'distance 应为非负数字' });
      return true;
    }
    const v = dao.addVisit(+mt[1], {
      visited_on: body.visited_on,
      distance: dist,
      weather: String(body.weather || '').slice(0, 50),
      note: String(body.note || '').slice(0, 500)
    });
    v ? sendJson(res, 201, v) : sendJson(res, 404, { error: '去处不存在' });
    return true;
  }

  mt = p.match(/^\/api\/visits\/(\d+)$/);
  if (mt && m === 'DELETE') {
    if (!authorized(req)) { sendJson(res, 401, { error: '口令无效' }); return true; }
    dao.deleteVisit(+mt[1]) ? sendJson(res, 200, { deleted: +mt[1] })
                            : sendJson(res, 404, { error: '记录不存在' });
    return true;
  }

  return false;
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

  if (u.pathname.startsWith('/api/')) {
    handleApi(req, res, u)
      .then(handled => { if (!handled) sendJson(res, 404, { error: '接口不存在' }); })
      .catch(e => sendJson(res, 400, { error: String(e.message || e) }));
    return;
  }

  let p = decodeURIComponent(u.pathname);
  if (p === '/' || p === '/index.html' || p === '/index') p = '/index.html';
  const fp = path.join(PUBLIC_DIR, p);
  if (!fp.startsWith(PUBLIC_DIR)) { res.writeHead(403); return res.end('forbidden'); }

  // 阻断对敏感目录/文件的 HTTP 访问：数据库、种子、服务端脚本源码（均不含密钥，但无需对外暴露）
  const rel = fp.slice(PUBLIC_DIR.length + 1).replace(/\\/g, '/');
  const blocked = /^(data|seed)\//.test(rel) ||
                  /\.db(-wal|-shm)?$/.test(rel) ||
                  /^(db|db\.js|zone_seed\.js|seed_zones\.js|server\.js|\.env)$/.test(rel);
  if (blocked) { res.writeHead(403); return res.end('forbidden'); }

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
