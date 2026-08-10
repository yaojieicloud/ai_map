/**
 * 数据层：SQLite（Node 内置 node:sqlite，无需 npm 依赖，要求 Node >= 22）
 *
 * 表结构：
 *   spots   去处主表，含收藏标记
 *   visits  打卡骑行记录，一个去处可多条
 *
 * 数据库文件默认 ./data/spots.db，可用 DB_PATH 覆盖。
 * 首次启动（表为空）时自动从 seed/spots.json 导入 108 条种子数据。
 */
const fs = require('fs');
const path = require('path');
const { DatabaseSync } = require('node:sqlite');

const DB_PATH = process.env.DB_PATH || path.join(__dirname, 'data', 'spots.db');
const SEED_PATH = path.join(__dirname, 'seed', 'spots.json');

fs.mkdirSync(path.dirname(DB_PATH), { recursive: true });

const db = new DatabaseSync(DB_PATH);
db.exec('PRAGMA journal_mode = WAL');
db.exec('PRAGMA foreign_keys = ON');

db.exec(`
  CREATE TABLE IF NOT EXISTS spots (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    lat         REAL    NOT NULL,
    lng         REAL    NOT NULL,
    province    TEXT    NOT NULL DEFAULT '',
    category    TEXT    NOT NULL DEFAULT '其他',
    description TEXT    NOT NULL DEFAULT '',
    addr        TEXT    NOT NULL DEFAULT '',
    verified    INTEGER NOT NULL DEFAULT 0,
    favorited   INTEGER NOT NULL DEFAULT 0,
    created_at  TEXT    NOT NULL DEFAULT (datetime('now','localtime')),
    updated_at  TEXT    NOT NULL DEFAULT (datetime('now','localtime'))
  );

  CREATE TABLE IF NOT EXISTS visits (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    spot_id    INTEGER NOT NULL REFERENCES spots(id) ON DELETE CASCADE,
    visited_on TEXT    NOT NULL,
    distance   REAL,
    weather    TEXT    NOT NULL DEFAULT '',
    note       TEXT    NOT NULL DEFAULT '',
    created_at TEXT    NOT NULL DEFAULT (datetime('now','localtime'))
  );

  CREATE INDEX IF NOT EXISTS idx_spots_category  ON spots(category);
  CREATE INDEX IF NOT EXISTS idx_spots_province  ON spots(province);
  CREATE INDEX IF NOT EXISTS idx_spots_favorited ON spots(favorited);
  CREATE INDEX IF NOT EXISTS idx_visits_spot     ON visits(spot_id);
`);

function seedIfEmpty() {
  const { c } = db.prepare('SELECT COUNT(*) AS c FROM spots').get();
  if (c > 0) return { seeded: false, count: c };
  if (!fs.existsSync(SEED_PATH)) return { seeded: false, count: 0 };

  const rows = JSON.parse(fs.readFileSync(SEED_PATH, 'utf8'));
  const ins = db.prepare(`INSERT INTO spots (name,lat,lng,province,category,description,addr,verified)
                          VALUES (?,?,?,?,?,?,?,?)`);
  db.exec('BEGIN');
  try {
    rows.forEach(r => ins.run(r.name, r.lat, r.lng, r.province || '', r.category || '其他',
                              r.description || '', r.addr || '', r.verified ? 1 : 0));
    db.exec('COMMIT');
  } catch (e) {
    db.exec('ROLLBACK');
    throw e;
  }
  return { seeded: true, count: rows.length };
}

/** 列表查询：支持关键词搜索、类型筛选、省份筛选、仅看收藏 */
function listSpots({ q = '', category = '', province = '', favorited = '' } = {}) {
  const where = [];
  const args = [];

  if (q) {
    // 跨五个字段全文匹配
    where.push(`(name LIKE ? OR province LIKE ? OR category LIKE ? OR description LIKE ? OR addr LIKE ?)`);
    const like = '%' + q + '%';
    args.push(like, like, like, like, like);
  }
  if (category && category !== 'all') { where.push('category = ?'); args.push(category); }
  if (province && province !== 'all') { where.push('province = ?'); args.push(province); }
  if (favorited === '1') where.push('favorited = 1');

  const sql = `
    SELECT s.*,
           (SELECT COUNT(*) FROM visits v WHERE v.spot_id = s.id)      AS visit_count,
           (SELECT MAX(v.visited_on) FROM visits v WHERE v.spot_id = s.id) AS last_visit
    FROM spots s
    ${where.length ? 'WHERE ' + where.join(' AND ') : ''}
    ORDER BY s.id`;
  return db.prepare(sql).all(...args);
}

function getSpot(id) {
  const s = db.prepare(`
    SELECT s.*,
           (SELECT COUNT(*) FROM visits v WHERE v.spot_id = s.id) AS visit_count
    FROM spots s WHERE s.id = ?`).get(id);
  if (!s) return null;
  s.visits = listVisits(id);
  return s;
}

function setFavorite(id, favorited) {
  const r = db.prepare(`UPDATE spots SET favorited = ?, updated_at = datetime('now','localtime')
                        WHERE id = ?`).run(favorited ? 1 : 0, id);
  return r.changes > 0;
}

function listVisits(spotId) {
  return db.prepare('SELECT * FROM visits WHERE spot_id = ? ORDER BY visited_on DESC, id DESC').all(spotId);
}

function addVisit(spotId, { visited_on, distance = null, weather = '', note = '' }) {
  const exists = db.prepare('SELECT 1 FROM spots WHERE id = ?').get(spotId);
  if (!exists) return null;
  const r = db.prepare(`INSERT INTO visits (spot_id,visited_on,distance,weather,note)
                        VALUES (?,?,?,?,?)`).run(spotId, visited_on, distance, weather, note);
  return db.prepare('SELECT * FROM visits WHERE id = ?').get(r.lastInsertRowid);
}

function deleteVisit(visitId) {
  return db.prepare('DELETE FROM visits WHERE id = ?').run(visitId).changes > 0;
}

/** 汇总统计：供侧栏展示 */
function stats() {
  const total = db.prepare('SELECT COUNT(*) AS c FROM spots').get().c;
  const fav = db.prepare('SELECT COUNT(*) AS c FROM spots WHERE favorited = 1').get().c;
  const visited = db.prepare('SELECT COUNT(DISTINCT spot_id) AS c FROM visits').get().c;
  const visitCount = db.prepare('SELECT COUNT(*) AS c FROM visits').get().c;
  const totalKm = db.prepare('SELECT COALESCE(SUM(distance),0) AS s FROM visits').get().s;
  return { total, favorited: fav, visitedSpots: visited, visitCount, totalKm };
}

module.exports = {
  db, DB_PATH, seedIfEmpty, listSpots, getSpot,
  setFavorite, listVisits, addVisit, deleteVisit, stats
};
