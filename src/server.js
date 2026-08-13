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
 *   POST   /api/login                          登录（AUTH_TOKEN → 会话 cookie）
 *   POST   /api/logout                         登出（清除会话 cookie）
 *   POST   /api/plan              [需登录]      LLM 智能路线规划（含途经点质检 + LLM 二次审核，返回 plan/zoneHits/quality/critique）
 *   GET    /api/driving            [需登录]     驾车路线代理（支持 waypoints + strategy；附 tolls/tollDistance/usesHighway/scenic 评分）
 *
 * 全站门禁：未登录访问 / 返回登录页；/api/* 除 login/logout 外均要求登录会话。
 */
const http = require('http');
const https = require('https');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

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

/* ============ 会话（登录门禁） ============ */
// 无状态 HMAC 签名 cookie：密钥由 AUTH_TOKEN 派生，重启不失效；前端 httpOnly 不接触。
const SESSION_COOKIE = 'moto_sid';
const SESSION_TTL = 7 * 24 * 3600; // 秒
const SESSION_SECRET = process.env.SESSION_SECRET || ('moto-session:' + AUTH_TOKEN);

function b64url(buf) {
  return Buffer.from(buf).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
function sessionToken() {
  const exp = Math.floor(Date.now() / 1000) + SESSION_TTL;
  const payload = b64url(JSON.stringify({ exp }));
  const sig = b64url(crypto.createHmac('sha256', SESSION_SECRET).update(payload).digest());
  return payload + '.' + sig;
}
function validSession(req) {
  const c = (req.headers.cookie || '').split(';').map(s => s.trim()).find(s => s.startsWith(SESSION_COOKIE + '='));
  if (!c) return false;
  const val = c.slice(SESSION_COOKIE.length + 1);
  const [payload, sig] = val.split('.');
  if (!payload || !sig) return false;
  const expect = b64url(crypto.createHmac('sha256', SESSION_SECRET).update(payload).digest());
  if (sig.length !== expect.length) return false;
  let diff = 0;
  for (let i = 0; i < sig.length; i++) diff |= sig.charCodeAt(i) ^ expect.charCodeAt(i);
  if (diff !== 0) return false;
  try {
    const p = JSON.parse(Buffer.from(payload.replace(/-/g, '+').replace(/_/g, '/') + '===', 'base64').toString());
    return p.exp && p.exp > Math.floor(Date.now() / 1000);
  } catch (e) { return false; }
}
function setSessionCookie(res) {
  res.setHeader('Set-Cookie', SESSION_COOKIE + '=' + sessionToken() +
    '; Path=/; HttpOnly; SameSite=Lax; Max-Age=' + SESSION_TTL);
}
function clearSessionCookie(res) {
  res.setHeader('Set-Cookie', SESSION_COOKIE + '=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0');
}
// 写接口鉴权：会话 cookie 或 X-Auth-Token 任一带过
function authed(req) { return validSession(req) || authorized(req); }

/* ============ LLM 配置（仅服务端 .env，不出前端） ============ */
const LLM_BASE_URL = process.env.LLM_BASE_URL || '';
const LLM_API_KEY = process.env.LLM_API_KEY || '';
const LLM_MODEL = process.env.LLM_MODEL || 'qwen3.7-plus';
const LLM_FALLBACK_BASE_URL = process.env.LLM_FALLBACK_BASE_URL || '';
const LLM_FALLBACK_API_KEY = process.env.LLM_FALLBACK_API_KEY || '';
const LLM_FALLBACK_MODEL = process.env.LLM_FALLBACK_MODEL || 'deepseek-v4-flash';
const PLAN_MODES = ['时间优先', '风景优先', '自定义'];
// 模式 → 高德 driving strategy（尽力近似；核心约束靠途经点走廊 + avoid）
// 模式 → 高德 driving strategy（高德 v3 合法值 0-9；外牌摩旅全程不走高速）
// 风景优先=2(不走高速)；时间优先=7(不走高速且避免拥堵)；自定义=7。实测 2/7 均 tolls:0，5 仍走收费高速
const MODE_STRATEGY = { '时间优先': 7, '风景优先': 2, '自定义': 7 };

/* ============ LLM 调用：OpenAI 兼容 /chat/completions ============ */
async function chatJSON(baseUrl, apiKey, model, messages) {
  const url = baseUrl.replace(/\/$/, '') + '/chat/completions';
  const r = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + apiKey },
    body: JSON.stringify({ model, messages, temperature: 0.3, response_format: { type: 'json_object' } })
  });
  if (!r.ok) {
    const txt = await r.text().catch(() => '');
    const err = new Error('LLM HTTP ' + r.status + ' ' + (txt || '').slice(0, 200));
    err.status = r.status;
    throw err;
  }
  const j = await r.json();
  const content = j.choices && j.choices[0] && j.choices[0].message && j.choices[0].message.content;
  if (!content) throw new Error('LLM 空响应');
  return JSON.parse(content);
}
async function callPrimaryThenFallback(messages) {
  const providers = [];
  if (LLM_BASE_URL && LLM_API_KEY)
    providers.push({ name: LLM_MODEL, b: LLM_BASE_URL, k: LLM_API_KEY, m: LLM_MODEL });
  if (LLM_FALLBACK_BASE_URL && LLM_FALLBACK_API_KEY)
    providers.push({ name: LLM_FALLBACK_MODEL, b: LLM_FALLBACK_BASE_URL, k: LLM_FALLBACK_API_KEY, m: LLM_FALLBACK_MODEL });
  if (!providers.length) throw new Error('未配置 LLM（缺少 LLM_* 环境变量）');
  let lastErr;
  for (const pr of providers) {
    try {
      const j = await chatJSON(pr.b, pr.k, pr.m, messages);
      j.__model = pr.name;
      return j;
    } catch (e) { lastErr = e; console.warn('[plan] 供应商失败 ' + pr.name + ': ' + e.message); }
  }
  throw lastErr;
}

function llmSystemPrompt(zoneSummary, spots, mode) {
  const modeInstr = {
    '时间优先': '优化方向：在合法前提下尽快到达——优先红绿灯少、路况好、国道/主干道(非高速)、速度快的路。仍强制 avoid:[高速,高架,禁摩快速路] 且 avoidHeavyTruck:true。',
    '风景优先': '优化方向：走风景好的路（湖边/山边/沿江），避开高速高架快速路。仍强制 avoid:[高速,高架,禁摩快速路] 且 avoidHeavyTruck:true。',
    '自定义': '优化方向：以用户自由意图为准；但合法硬约束(禁摩/高速/高架)仍强制写入 avoid 与 mustAvoidZones。'
  }[mode] || '';
  return `你是外牌摩托车骑行路线规划助手。用户为外省市号牌摩托车，上海全域禁行，合法出沪须沿 G318 沪青平公路向西进入江苏吴江/浙江。你只做语义规划，绝不判断具体交规合规性，也不编造不存在的去处或坐标。

已知禁摩/禁行区（软提醒用，用户仍可能路经，但你必须把它们写入 mustAvoidZones 并在 notes 提示）：
${zoneSummary}

已知去处候选（规划途经点优先从这里选，坐标以给定为准）：
${spots}

本单规划模式指令：
${modeInstr}

输出要求（仅输出 JSON，不要任何解释性文字）：
{
  "mode": "${mode}",
  "summary": "一句话路线摘要",
  "origin": {"name":"起点名","lng":120.x,"lat":31.x},
  "destination": {"name":"终点名","lng":120.x,"lat":31.x},
  "waypoints": [{"name":"途经点名","lng":120.x,"lat":31.x,"reason":"为何走这里"}],
  "constraints": {
    "avoid": ["高速","高架","禁摩快速路"],
    "avoidHeavyTruck": true,
    "mustAvoidZones": ["上海外牌禁行区"],
    "prefer": ["风景好 或 红绿灯少/路况好(按模式)"],
    "gaodeStrategy": "对应高德策略说明"
  },
  "notes": "注意事项，如外牌出沪走 G318"
}
waypoints 数量建议 ≤16。坐标 lng/lat 均为 GCJ-02 经纬度（数字）。`;
}
function llmUserMsg(body, mode, text) {
  const o = body.origin, d = body.destination, ws = Array.isArray(body.waypoints) ? body.waypoints : [];
  let s = '规划模式：' + mode + '\n';
  if (o) s += '起点：' + (o.name || '') + ' (' + (+o.lng).toFixed(6) + ',' + (+o.lat).toFixed(6) + ')\n';
  if (d) s += '终点：' + (d.name || '') + ' (' + (+d.lng).toFixed(6) + ',' + (+d.lat).toFixed(6) + ')\n';
  if (ws.length) s += '途经点：\n' + ws.map(w =>
    '  - ' + (w.name || '') + ' (' + (+w.lng).toFixed(6) + ',' + (+w.lat).toFixed(6) + ')' + (w.reason ? (' 原因：' + w.reason) : '')).join('\n') + '\n';
  if (text) s += '用户自由意图：' + text + '\n';
  s += '请按系统指令输出 JSON 计划。坐标必须来自上述给定点或已知真实地理坐标（GCJ-02）。';
  return s;
}

/* ============ 护栏：point-in-polygon 软提醒 ============ */
function pointInPolygon(pt, ring) {
  let inside = false;
  const x = pt[0], y = pt[1];
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const xi = ring[i][0], yi = ring[i][1], xj = ring[j][0], yj = ring[j][1];
    const intersect = ((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi);
    if (intersect) inside = !inside;
  }
  return inside;
}
function softRemind(plan, zones) {
  const pts = [];
  if (plan.origin) pts.push({ role: '起点', p: [+plan.origin.lng, +plan.origin.lat], name: plan.origin.name });
  if (plan.destination) pts.push({ role: '终点', p: [+plan.destination.lng, +plan.destination.lat], name: plan.destination.name });
  (plan.waypoints || []).forEach(w => pts.push({ role: '途经点', p: [+w.lng, +w.lat], name: w.name }));
  const hits = [];
  zones.forEach(z => {
    const rings = Array.isArray(z.boundary) ? z.boundary : [];
    pts.forEach(pt => {
      const hit = rings.some(r => r && r.length >= 3 && pointInPolygon(pt.p, r));
      if (hit) hits.push({ zone: z.name, type: z.type, point: pt.role + '：' + (pt.name || '') });
    });
  });
  return hits;
}

/* ============ 路线质检 / 评分辅助 ============ */
// 风景类去处分类（与景点库 category 字段对齐）
const SCENIC = new Set(['湖', '江·河', '山·溪', '古镇']);

function haversine(a, b) { // a,b=[lng,lat] → 米
  const R = 6371000, toR = Math.PI / 180;
  const dLat = (b[1] - a[1]) * toR, dLng = (b[0] - a[0]) * toR;
  const lat1 = a[1] * toR, lat2 = b[1] * toR;
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(lat1) * Math.cos(lat2) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.min(1, Math.sqrt(h)));
}
// 点到线段最近距离（米）：先转本地米平面再投影，适用于短段
function pointSegM(p, a, b) {
  const lat0 = (p[1] + a[1] + b[1]) / 3;
  const kx = Math.cos(lat0 * Math.PI / 180) * 111320, ky = 110540;
  const P = [p[0] * kx, p[1] * ky], A = [a[0] * kx, a[1] * ky], B = [b[0] * kx, b[1] * ky];
  const dx = B[0] - A[0], dy = B[1] - A[1], len2 = dx * dx + dy * dy;
  if (len2 === 0) return Math.hypot(P[0] - A[0], P[1] - A[1]);
  let t = ((P[0] - A[0]) * dx + (P[1] - A[1]) * dy) / len2;
  t = Math.max(0, Math.min(1, t));
  return Math.hypot(P[0] - (A[0] + t * dx), P[1] - (A[1] + t * dy));
}
// 沿线采样：统计距折线 thresholdM 内的去处，返回数量与最近若干
function routeScenicScore(polyline, spots, scenicSet, thresholdM) {
  const nearby = [];
  (spots || []).forEach(s => {
    const sp = [+s.lng, +s.lat];
    let min = Infinity;
    for (let i = 0; i < polyline.length - 1; i++) {
      const d = pointSegM(sp, polyline[i], polyline[i + 1]);
      if (d < min) min = d;
      if (min < thresholdM) break;
    }
    if (min < thresholdM) nearby.push({ name: s.name, category: s.category, km: +(min / 1000).toFixed(1) });
  });
  nearby.sort((a, b) => a.km - b.km);
  return {
    count: nearby.length,
    scenicCount: nearby.filter(n => scenicSet.has(n.category)).length,
    nearby: nearby.slice(0, 5)
  };
}
// 途经点质检：与景点库按名称(归一化)/坐标(<800m)匹配，标记是否核验、是否风景
function checkWaypoints(waypoints, spots) {
  const norm = n => (n || '').replace(/\s+/g, '').toLowerCase();
  const byName = {};
  (spots || []).forEach(s => { byName[norm(s.name)] = s; });
  return (waypoints || []).map(w => {
    const name = w.name || '';
    let hit = byName[norm(name)];
    if (!hit) {
      const wp = [+w.lng, +w.lat];
      let best = null, bd = Infinity;
      (spots || []).forEach(s => { const d = haversine(wp, [+s.lng, +s.lat]); if (d < bd) { bd = d; best = s; } });
      if (best && bd < 800) hit = best;
    }
    if (hit) return {
      name, verified: true, category: hit.category, scenic: SCENIC.has(hit.category),
      offsetM: Math.round(haversine([+w.lng, +w.lat], [+hit.lng, +hit.lat]))
    };
    return { name, verified: false, scenic: false };
  });
}
// LLM 二次审核：把方案 + 质检 + 禁区命中回喂，打分并可选修正
async function critiquePlan(plan, quality, zoneHits, mode, text) {
  const sys = `你是摩托车路线审核员。用户为外省市号牌摩托车：上海全域禁行、全国禁高速/高架，禁摩区不可进入。
给定一份规划方案及其质检结果，请评估该方案是否真正满足用户要求的模式：
- 风景优先：应走湖/江/山/古镇等风景路线且全程合法（不走高速、不落禁摩区）
- 时间优先：合法前提下尽量快
- 自定义：满足用户自由意图且合法
输出 JSON（仅 JSON，无解释）：
{
  "score": 0-10 整数,
  "meets": true/false,
  "critique": "简述是否满足及问题",
  "revised": { "summary":"修正后摘要", "waypoints":[{"name":"","lng":..,"lat":..,"reason":""}], "notes":"" }
}
仅当 meets=false 或 score<8 时给出 revised（途经点优先从已核验的风景点中选取，坐标用真实 GCJ-02）。`;
  const wpLines = (plan.waypoints || []).map((w, i) => {
    const q = quality.waypoints[i];
    return '- ' + (w.name || '') + ' [' + (q ? (q.category || '未知') : '?') + '] 核验=' + (q && q.verified ? '已核验' : '未核验') +
      ' 风景=' + (q && q.scenic ? '是' : '否') + ' (' + (+w.lng).toFixed(4) + ',' + (+w.lat).toFixed(4) + ') 理由：' + (w.reason || '');
  }).join('\n');
  const user = '规划模式：' + mode + '\n用户自由意图：' + (text || '无') + '\n方案摘要：' + (plan.summary || '') +
    '\n途经点质检：\n' + (wpLines || '（无途经点）') +
    '\n禁行区命中：' + (zoneHits.length ? zoneHits.map(h => h.zone + '（' + h.point + '）').join('、') : '无') +
    '\n路由说明：系统已按模式强制不走高速（风景优先=strategy2 不走高速；时间优先/自定义=strategy7 不走高速且避拥堵），审核请聚焦途经点是否真实风景点、是否落入禁摩区、是否满足用户意图。' +
    '\n已知约束：外牌禁高速/高架；风景优先应走湖/江/山/古镇等风景点，且不得落入禁摩区。\n请按系统指令输出 JSON 审核结果。';
  try {
    const j = await callPrimaryThenFallback([{ role: 'system', content: sys }, { role: 'user', content: user }]);
    let applied = false;
    if (j && j.revised && (j.meets === false || (typeof j.score === 'number' && j.score < 8))) {
      if (Array.isArray(j.revised.waypoints) && j.revised.waypoints.length) {
        plan.waypoints = j.revised.waypoints; applied = true;
        if (j.revised.summary) plan.summary = j.revised.summary;
        if (j.revised.notes) plan.notes = j.revised.notes;
      }
    }
    return { score: j && j.score, meets: j && j.meets, critique: j && j.critique, revisedApplied: applied };
  } catch (e) { return { error: String(e.message || e) }; }
}

/* ============ 登录页（未登录时由服务端下发，内联无外部依赖） ============ */
const LOGIN_HTML = `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>登录 · 西岑摩旅地图</title>
<style>
  :root{--bg:#0f1419;--panel:#161d26;--line:#2a3542;--txt:#e6edf3;--txt2:#9fb0c0;--accent:#36c5f0}
  *{box-sizing:border-box}
  body{margin:0;height:100%;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--txt);display:flex;align-items:center;justify-content:center}
  .card{width:360px;max-width:90vw;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:26px 24px;box-shadow:0 18px 50px rgba(0,0,0,.5)}
  h1{font-size:17px;margin:0 0 4px}
  .sub{color:var(--txt2);font-size:12px;margin:0 0 18px;line-height:1.6}
  input{width:100%;background:#1d2630;color:var(--txt);border:1px solid var(--line);border-radius:8px;padding:10px 12px;font-size:14px;outline:none}
  input:focus{border-color:var(--accent)}
  button{width:100%;margin-top:14px;background:var(--accent);color:#04121a;border:none;border-radius:8px;padding:11px;font-size:14px;font-weight:600;cursor:pointer}
  button:hover{opacity:.9}
  .err{color:#e5484d;font-size:12px;margin-top:10px;min-height:16px}
</style></head>
<body><div class="card">
  <h1>西岑 250km 摩旅地图</h1>
  <p class="sub">外牌摩托车骑行地图 · 请输入访问口令进入</p>
  <input id="tok" type="password" placeholder="AUTH_TOKEN 口令" autocomplete="off" />
  <button id="go">进入地图</button>
  <div class="err" id="err"></div>
</div>
<script>
document.getElementById('go').onclick=doLogin;
document.getElementById('tok').addEventListener('keydown',function(e){ if(e.key==='Enter') doLogin(); });
function doLogin(){
  var t=document.getElementById('tok').value.trim();
  if(!t){ document.getElementById('err').textContent='请输入口令'; return; }
  fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:t})})
    .then(function(r){ return r.json().then(function(j){ return {ok:r.ok,j:j}; }); })
    .then(function(o){ if(o.ok&&o.j.ok){ location.href='/'; } else { document.getElementById('err').textContent=(o.j&&o.j.error)||'口令无效'; } })
    .catch(function(){ document.getElementById('err').textContent='网络错误'; });
}
</script></body></html>`;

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

function amapDriving(origin, destination, waypoints, strategy) {
  return new Promise((resolve, reject) => {
    let url = 'https://restapi.amap.com/v3/direction/driving?key=' + AMAP_KEY +
      '&origin=' + encodeURIComponent(origin) + '&destination=' + encodeURIComponent(destination) +
      '&strategy=' + (strategy == null ? STRATEGY : strategy) + '&extensions=base';
    if (waypoints) url += '&waypoints=' + encodeURIComponent(waypoints);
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
            strategy: path0.strategy,
            tolls: +path0.tolls,
            tollDistance: +path0.toll_distance,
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

  // ↓↓↓ 以下为写操作：会话 cookie 或 X-Auth-Token 任一带过 ↓↓↓
  mt = p.match(/^\/api\/spots\/(\d+)\/favorite$/);
  if (mt && m === 'PUT') {
    if (!authed(req)) { sendJson(res, 401, { error: '口令无效' }); return true; }
    const body = await readBody(req);
    const ok = dao.setFavorite(+mt[1], !!body.favorited);
    ok ? sendJson(res, 200, { id: +mt[1], favorited: !!body.favorited })
       : sendJson(res, 404, { error: '去处不存在' });
    return true;
  }

  mt = p.match(/^\/api\/spots\/(\d+)\/visits$/);
  if (mt && m === 'POST') {
    if (!authed(req)) { sendJson(res, 401, { error: '口令无效' }); return true; }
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
    if (!authed(req)) { sendJson(res, 401, { error: '口令无效' }); return true; }
    dao.deleteVisit(+mt[1]) ? sendJson(res, 200, { deleted: +mt[1] })
                            : sendJson(res, 404, { error: '记录不存在' });
    return true;
  }

  return false;
}

const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://localhost');
  const p = u.pathname;

  /* ---------- 登录 / 登出（公开） ---------- */
  if (p === '/api/login' && req.method === 'POST') {
    readBody(req).then(b => {
      const tok = typeof b.token === 'string' ? b.token : '';
      const ok = tok.length === AUTH_TOKEN.length && safeEqual(tok, AUTH_TOKEN);
      if (!ok) { sendJson(res, 401, { error: '口令无效' }); return; }
      setSessionCookie(res);
      sendJson(res, 200, { ok: true });
    }).catch(() => sendJson(res, 400, { error: '请求错误' }));
    return;
  }
  if (p === '/api/logout' && req.method === 'POST') {
    clearSessionCookie(res);
    sendJson(res, 200, { ok: true });
    return;
  }

  /* ---------- 智能规划（需登录会话） ---------- */
  if (p === '/api/plan' && req.method === 'POST') {
    if (!validSession(req)) { sendJson(res, 401, { error: '未登录' }); return; }
    readBody(req).then(async body => {
      const mode = PLAN_MODES.includes(body.mode) ? body.mode : '风景优先';
      const text = String(body.text || '').slice(0, 300);
      const zones = dao.listZones();
      const zoneSummary = zones.map(z =>
        '- ' + z.name + '（' + (z.type === '外牌' ? '外牌禁行' : '限摩') + '）：' + (z.desc || '').slice(0, 40)
      ).join('\n') || '（无）';
      const spots = dao.listSpots({}).slice(0, 60)
        .map(s => '- ' + s.name + '[' + s.province + '/' + s.category + ']').join('\n');
      const sys = llmSystemPrompt(zoneSummary, spots, mode);
      const userMsg = llmUserMsg(body, mode, text);
      let plan;
      try {
        plan = await callPrimaryThenFallback([{ role: 'system', content: sys }, { role: 'user', content: userMsg }]);
      } catch (e) {
        sendJson(res, 502, { error: 'LLM 规划失败：' + e.message, fallback: true });
        return;
      }
      const usedModel = plan.__model; delete plan.__model;
      const hits = softRemind(plan, zones);
      const allSpots = dao.listSpots({});
      const qualityWps = checkWaypoints(plan.waypoints, allSpots);
      const quality = {
        waypoints: qualityWps,
        verifiedCount: qualityWps.filter(w => w.verified).length,
        unverifiedCount: qualityWps.filter(w => !w.verified).length
      };
      const critique = await critiquePlan(plan, quality, hits, mode, text);
      sendJson(res, 200, { plan, zoneHits: hits, model: usedModel, quality, critique });
    }).catch(e => sendJson(res, 400, { error: String(e.message || e) }));
    return;
  }

  /* ---------- 驾车代理（需登录会话） ---------- */
  if (p === '/api/driving' && req.method === 'GET') {
    if (!validSession(req)) { sendJson(res, 401, { error: '未登录' }); return; }
    const origin = u.searchParams.get('origin');
    const destination = u.searchParams.get('destination');
    if (!origin || !destination) { res.writeHead(400); return res.end('missing params'); }
    const waypoints = u.searchParams.get('waypoints') || '';
    const strategy = u.searchParams.get('strategy');
    amapDriving(origin, destination, waypoints, strategy ? +strategy : STRATEGY)
      .then(d => {
        try {
          const spots = dao.listSpots({});
          const sc = routeScenicScore(d.polyline, spots, SCENIC, 5000);
          // 仅当收费里程较大才判定为“走高速”（短途桥梁/隧道小额收费不计入）
          d.usesHighway = (d.tollDistance || 0) > 3000;
          d.scenic = { count: sc.count, scenicCount: sc.scenicCount, nearby: sc.nearby };
        } catch (e) { /* 评分尽力而为，失败不影响路线返回 */ }
        res.writeHead(200, { 'Content-Type': 'application/json' }); res.end(JSON.stringify(d));
      })
      .catch(e => { res.writeHead(502, { 'Content-Type': 'application/json' }); res.end(JSON.stringify({ error: String(e.message || e) })); });
    return;
  }

  /* ---------- 其余 API：一律需登录会话 ---------- */
  if (p.startsWith('/api/')) {
    if (!validSession(req)) { sendJson(res, 401, { error: '未登录' }); return; }
    handleApi(req, res, u)
      .then(handled => { if (!handled) sendJson(res, 404, { error: '接口不存在' }); })
      .catch(e => sendJson(res, 400, { error: String(e.message || e) }));
    return;
  }

  /* ---------- 首页门禁：未登录返回登录页 ---------- */
  let fp = decodeURIComponent(p);
  if (fp === '/' || fp === '/index.html' || fp === '/index') {
    if (!validSession(req)) {
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-cache' });
      return res.end(LOGIN_HTML);
    }
    fp = '/index.html';
  }
  const full = path.join(PUBLIC_DIR, fp);
  if (!full.startsWith(PUBLIC_DIR)) { res.writeHead(403); return res.end('forbidden'); }

  // 阻断对敏感目录/文件的 HTTP 访问：数据库、种子、服务端脚本源码（均不含密钥，但无需对外暴露）
  const rel = full.slice(PUBLIC_DIR.length + 1).replace(/\\/g, '/');
  const blocked = /^(data|seed)\//.test(rel) ||
                  /\.db(-wal|-shm)?$/.test(rel) ||
                  /^(db|db\.js|zone_seed\.js|seed_zones\.js|server\.js|\.env)$/.test(rel);
  if (blocked) { res.writeHead(403); return res.end('forbidden'); }

  fs.readFile(full, (err, data) => {
    if (err) { res.writeHead(404); return res.end('not found'); }
    const ext = path.extname(full);
    // HTML 响应时把占位符替换为真实凭据，源码文件本身始终保持无密钥状态
    if (ext === '.html') {
      const html = data.toString('utf8')
        .split('__AMAP_JS_KEY__').join(AMAP_JS_KEY)
        .split('__AMAP_JS_SECURITY__').join(AMAP_JS_SECURITY);
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-cache' });
      return res.end(html);
    }
    res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream', 'Cache-Control': 'no-cache' });
    res.end(data);
  });
});

/** 等长比较，降低时序侧信道 */
function safeEqual(a, b) {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

server.listen(PORT, HOST, () => console.log('服务已启动: http://' + HOST + ':' + PORT + '/'));
