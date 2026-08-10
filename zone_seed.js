/**
 * 限行区（禁摩/外牌禁行）真实边界拉取与入库
 *
 * 数据来源：高德 Web 服务「行政区查询」/v3/config/district
 *   —— 高德没有专门的「禁摩区」数据产品，这里用真实行政区边界 polygon
 *      近似表达限行范围（形状为真实不规则行政轮廓，而非手绘方框）。
 *
 * 暴露：
 *   seedZonesIfEmpty()  仅当 ban_zones 为空时拉取（适合服务启动自动补种）
 *   seedZonesForce()    强制重新拉取并覆盖（手动维护用）
 * 依赖：process.env.AMAP_WEB_KEY
 */
const dao = require('./db.js');

const KEY = () => process.env.AMAP_WEB_KEY;

// 每个限行区 → 对应行政区 adcode 列表（单区用核心区，多区合并主城）
// adcode 参考：https://lbs.amap.com/api/webservice/guide/api/district
const ZONE_DEFS = [
  { name: '上海全域 · 外牌禁行', type: '外牌', adcodes: ['310000'],
    desc: '外省市号牌摩托禁止在沪太公路—沪青平公路(G318)—朱枫公路—沪杭公路及苏浙省界所围合区域通行（边界道路本身可走）。西岑在禁区内，合法出沪需沿 G318 向西进入江苏吴江。' },
  { name: '苏州古城 · 限摩', type: '限摩', adcodes: ['320508'],
    desc: '姑苏区古城范围普遍禁摩/限摩，外地牌与本地牌均受限。环古城河外可绕行，建议走友新高架、西环高架外侧。' },
  { name: '杭州主城 · 限摩', type: '限摩', adcodes: ['330102', '330105', '330106'],
    desc: '杭州主城区（上城、拱墅、西湖东片）摩托车限行，含本地牌。西湖景区周边常年严管，过境走绕城高速。' },
  { name: '南京主城 · 限摩', type: '限摩', adcodes: ['320102', '320106', '320104'],
    desc: '南京主城（玄武、鼓楼、秦淮）摩托车禁行区域，含本地牌。长江以南核心区普遍受限，过江走二桥/三桥绕行。' },
  { name: '无锡市区 · 限摩', type: '限摩', adcodes: ['320213'],
    desc: '无锡梁溪等主城区摩托车限行，含本地牌。太湖新城与新吴区相对宽松，环湖骑行多走外侧。' },
  { name: '常州市区 · 限摩', type: '限摩', adcodes: ['320402', '320404'],
    desc: '常州天宁、钟楼主城区摩托车限行，含本地牌。武进、新北相对宽松。' },
  { name: '宁波市区 · 限摩', type: '限摩', adcodes: ['330203', '330205'],
    desc: '宁波海曙、江北等老城区摩托车限行，含本地牌。鄞州、北仑相对宽松。' },
  { name: '合肥市区 · 限摩', type: '限摩', adcodes: ['340103', '340104', '340102'],
    desc: '合肥庐阳、包河、瑶海主城区摩托车禁行，含本地牌。绕城高速内普遍受限，过境走外环绕行。' }
];

function parsePolyline(polyline) {
  if (!polyline) return [];
  // 多个多边形/洞用 '|' 分隔，点用 ';' 分隔，每点 'lng,lat'
  return polyline.split('|').map(ringStr =>
    ringStr.split(';').map(pt => {
      const [lng, lat] = pt.split(',').map(Number);
      return [lng, lat];
    })
  );
}

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function fetchBoundary(adcode, attempt = 0) {
  const url = `https://restapi.amap.com/v3/config/district?keywords=${adcode}&subdistrict=0&extensions=all&key=${KEY()}`;
  const res = await fetch(url);
  const json = await res.json();
  // 高德免费 Key QPS 极低，触发限流时退避重试
  if (json.status !== '1') {
    if (/CUQPS_HAS_EXCEEDED|OVER_QUOTA|INVALID_USER/.test(json.info || '') && attempt < 4) {
      await sleep(800 * (attempt + 1));
      return fetchBoundary(adcode, attempt + 1);
    }
    throw new Error(`adcode ${adcode} 返回异常: ${json.info || json.status}`);
  }
  const d = json.districts[0];
  return { name: d.name, polys: parsePolyline(d.polyline) };
}

async function seedZones(force) {
  if (!KEY()) { console.warn('[zone_seed] 缺少 AMAP_WEB_KEY，跳过限行区补种'); return { skipped: true }; }
  if (!force) {
    const cur = dao.listZones();
    if (cur.length) return { skipped: true, count: cur.length };
  }
  let ok = 0;
  for (const def of ZONE_DEFS) {
    try {
      const boundary = [];
      const names = [];
      for (const ad of def.adcodes) {
        const { name, polys } = await fetchBoundary(ad);
        names.push(name);
        boundary.push(...polys);
        await sleep(350);   // 降低 QPS，避免触发限流
      }
      dao.upsertZone({ name: def.name, type: def.type, adcodes: def.adcodes, boundary, desc: def.desc });
      console.log(`[zone_seed] ✓ ${def.name}  多边形 ${boundary.length} 个 [${names.join('+')}]`);
      ok++;
    } catch (e) {
      console.error(`[zone_seed] ✗ ${def.name} 失败: ${e.message}`);
    }
  }
  return { count: ok, total: ZONE_DEFS.length };
}

function seedZonesIfEmpty() { return seedZones(false); }
function seedZonesForce() { return seedZones(true); }

module.exports = { seedZonesIfEmpty, seedZonesForce };
