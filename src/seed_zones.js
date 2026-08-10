/**
 * 手动触发限行区边界补种（覆盖写）。
 *   node seed_zones.js
 * 数据来源与逻辑见 zone_seed.js（高德行政区边界 → SQLite ban_zones）。
 */
const { seedZonesForce } = require('./zone_seed');

seedZonesForce().then(r => {
  console.log(`\n完成：成功写入 ${r.count ?? 0}/${r.total ?? '?'} 个限行区（真实行政区边界已缓存进 SQLite）`);
}).catch(e => { console.error('种子脚本异常:', e); process.exit(1); });
