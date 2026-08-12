# 西岑 250km 摩托车可骑地图

以上海青浦西岑为圆心、250km 为半径的摩托车骑行地图。标注江苏 / 浙江 / 安徽沿江、沿湖、沿河的 **108 个去处**，叠加上海外牌摩托禁行区与长三角城市限摩区，支持**避开高速与高架的路线规划**，并提供**搜索、收藏、打卡骑行记录**能力。

> 适用人群：外牌（外省市号牌）摩托骑士。上海全域禁行，合法出沪需沿 G318 沪青平公路向西进入江苏吴江。

---

## 目录

- [功能特性](#功能特性)
- [快速开始](#快速开始)
- [配置](#配置)
- [架构](#架构)
- [REST API](#rest-api)
- [部署](#部署)
- [本地开发](#本地开发)
- [数据模型](#数据模型)
- [已知限制 / 待办](#已知限制--待办)
- [维护信息](#维护信息)

---

## 功能特性

| 功能 | 说明 | 代码位置 |
|---|---|---|
| 登录门禁（全站） | 输入 `AUTH_TOKEN` 换 httpOnly 会话 cookie；未登录访问 `/` 返回登录页，`/api/*` 除 login/logout 外均 401 | `src/server.js`（`validSession` / `LOGIN_HTML` / `setSessionCookie`） |
| 距离圈 | 以西岑为圆心 5 层距离参考圈（50/100/150/200/250 km） | `public/index.html`（`buildMap` 中 `RINGS`） |
| 限行区可视化 | 上海外牌禁行区（实心红）+ 长三角城市限摩区（半透明红 + 虚线），真实行政区边界 | `src/db.js`（`ban_zones`）→ `public/index.html`（`drawBanZones`） |
| 108 个去处 | 坐标经高德 Web 服务 POI 接口校正（带官方地址） | `src/seed/spots.json` |
| **LLM 智能路线规划** | 选点 + 自然语言意图 → 大模型解析为结构化计划（含途经点），双供应商（阿里云 qwen3.7-plus 主 / DeepSeek v4-flash 兜底），三种模式（时间/风景/自定义） | `src/server.js`（`/api/plan` / `chatJSON` / `callPrimaryThenFallback`）· 前端 `public/index.html`（「智能路线规划」面板）· 设计见 [`docs/llm-route-planning.md`](docs/llm-route-planning.md) |
| 禁区软提醒 | 规划结果若穿越禁摩区，标红提示（不硬拦） | `src/server.js`（`softRemind` / `pointInPolygon`） |
| 驾车路线绘制 | 服务端调高德驾车接口（`strategy` 按模式：时间优先 6 / 风景优先 11 / 自定义 7），支持 `waypoints`（≤16）约束走廊 | `src/server.js`（`/api/driving` / `amapDriving`） |
| 高德摩托导航深链 | 一键跳转高德 App，优先 `mode=motorcycle` | `public/index.html`（`navUrlFor`） |
| 实时路况 | 地图路况图层开关 | `public/index.html`（`trafficBtn`） |
| 搜索 | 跨 名称/省份/类型/描述/地址 五字段模糊搜索，列表关键词高亮 | `src/db.js`（`listSpots`） |
| 收藏 | 去处标星收藏，支持「仅看收藏」筛选 | `src/db.js`（`setFavorite`） |
| 打卡记录 | 每去处可记录多次骑行（日期/里程/天气/备注），可删除；侧栏统计去过几个、累计里程 | `src/db.js`（`visits` 表） |
| 省份 / 类型筛选 | 类型一键筛选 + 省份下拉筛选 | `public/index.html` |
| 饼图统计 | 按省份分布的去处占比 | `public/index.html`（`renderDonut`） |

---

## 快速开始

前置：安装 **Docker**（推荐）；或 **Node ≥ 22**（仅本地调试）。

```bash
git clone <repo> && cd ai_map
cp .env.example .env          # 填入下方「配置」中的变量（高德 Key + AUTH_TOKEN + LLM Key）

# 方式一：Docker（与线上同一套）
docker compose up -d --build
# 方式二：仅本地调试（Node ≥ 22，无需 Docker）
node src/server.js
```

打开 <http://localhost:9000/>，用 `.env` 中的 `AUTH_TOKEN` 登录即可。

> 必须走 `http://localhost`（或服务器域名），`file://` 直接打开会触发高德安全源限制导致底图失败。

---

## 配置

**全部通过 `.env` 注入，源码不含明文**。复制 `.env.example` 为 `.env` 后填写：

| 变量 | 必填 | 说明 |
|---|---|---|
| `AMAP_WEB_KEY` | 是 | 服务端调高德路线/行政区接口，不下发浏览器 |
| `AMAP_JS_KEY` | 是 | 前端高德 JS API Key，须在高德控制台配**授权域名白名单** |
| `AMAP_JS_SECURITY` | 是 | 与 JS Key 配对的 securityJsCode |
| `AUTH_TOKEN` | 是 | 登录口令（也是写接口 `X-Auth-Token` 兜底凭证） |
| `LLM_BASE_URL` | 是* | 主用 LLM 的 OpenAI 兼容接口地址（如阿里云百炼 `…/compatible-mode/v1`） |
| `LLM_API_KEY` | 是* | 主用 LLM Key |
| `LLM_MODEL` | 否 | 主用模型名，默认 `qwen3.7-plus` |
| `LLM_FALLBACK_BASE_URL` | 否 | 兜底 LLM 接口地址（如 `https://api.deepseek.com`） |
| `LLM_FALLBACK_API_KEY` | 否 | 兜底 LLM Key |
| `LLM_FALLBACK_MODEL` | 否 | 兜底模型名，默认 `deepseek-v4-flash` |
| `PORT` | 否 | 服务端口，默认 9000 |

\* 主用 LLM 缺失时规划功能不可用（其余功能不受影响）；配置了兜底则主用故障时自动降级。

`server.js` 启动校验上述「必填」项，**缺任一项直接退出**。`docker-compose.yml` 用 `${VAR:?...}` 强制要求。`LLM_*` 由 compose 透传到容器（见 `docker-compose.yml` 的 `environment`），镜像内不含密钥。

---

## 架构

```
浏览器 (public/index.html, 原生 JS)
   │  fetch /api/spots …  · 登录换会话 cookie · POST /api/plan
   ▼                                 ┌──────────────────────────────────────┐
高德 JS API 2.0  ── 底图/路线 ───────▶│  src/server.js (Node http)            │
                                      │  · 静态资源 + 占位符注入              │
                                      │  · 登录门禁 + 会话 cookie             │──▶ src/db.js (node:sqlite)
curl /api/driving ──▶ 高德 Web 服务   │  · /api/* 路由（含 /api/plan）        │      spots / visits / ban_zones
(驾车路线, 按模式 strategy)          │  · /api/plan → LLM 双供应商          │      data/spots.db (卷)
                                      │  · /api/driving 代理（含 waypoints）  │
                                      └──────────────────────────────────────┘
```

| 组件 | 文件 | 职责 |
|---|---|---|
| 前端 | `public/index.html` | 单页；AMapLoader 异步加载高德；登录页 + 地图 + 搜索/收藏/打卡弹窗 + 智能规划面板 |
| 服务入口 | `src/server.js` | 静态服务 + HTML 占位符注入 + 登录门禁/会话 + `/api/*` 路由 + 驾车代理 + LLM 规划 |
| 数据层 | `src/db.js` | `node:sqlite` 封装；建表、种子导入、搜索筛选、收藏、打卡、统计、限行区读写 |
| 限行区拉取 | `src/zone_seed.js` / `src/seed_zones.js` | 服务端调高德行政区 API 拉真实边界写入 `ban_zones`；启动自动补种，亦可 `node src/seed_zones.js` 手动覆盖 |
| 种子数据 | `src/seed/spots.json` | 108 条去处 |
| LLM 规划设计 | `docs/llm-route-planning.md` | 意图层 / 模式 / 护栏 / 分阶段方案（含二期路线收藏） |
| 容器 | `Dockerfile` / `docker-compose.yml` / `.dockerignore` | `node:24-alpine`，挂 `moto-data` 卷 |
| 凭据模板 | `.env.example` | 10 个环境变量模板（不提交真实值） |

### 目录结构

```
ai_map/
├── src/                  # 服务端运行时代码（进镜像）
│   ├── server.js         # 入口：静态服务 + API 路由 + 登录门禁 + 驾车代理 + LLM 规划
│   ├── db.js             # node:sqlite 数据层
│   ├── zone_seed.js      # 高德行政区边界拉取（自动补种逻辑）
│   ├── seed_zones.js     # 手动触发补种的 CLI 壳
│   └── seed/spots.json   # 108 条去处种子数据
├── public/               # 前端静态资源（静态根，进镜像）
│   └── index.html        # 地图单页（含登录页下发逻辑对应的前端）
├── docs/                 # 设计文档
│   └── llm-route-planning.md
├── scripts/              # 开发期校验工具（不进镜像）
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
├── .gitignore
└── README.md
```

> 数据库文件落在 `data/`（项目根，镜像内即 `/app/data`），由 `moto-data` 卷持久化；`src/` 与 `public/` 在构建时烤入镜像，`scripts/` 等不进镜像。

### 数据模型

**spots**（去处主表）`id, name, lat, lng, province, category, description, addr, verified, favorited, created_at, updated_at`

**visits**（打卡骑行记录，一个去处可多条，级联删除）`id, spot_id→spots.id, visited_on(YYYY-MM-DD), distance, weather, note, created_at`

**ban_zones**（限行区：上海外牌禁行 + 长三角城市限摩）`id, name, type(外牌|限摩), adcodes(JSON 数组), boundary(JSON：真实行政区 polygon 数组，点序 [lng,lat]), desc, created_at, updated_at`

> 边界**不是手绘方框**，而是服务端调高德「行政区查询」API 拉取的**真实行政区轮廓** polygon，缓存进 SQLite；前端从 `/api/zones` 读取后绘制。高德无专门的「禁摩区」数据产品，这里以对应行政区边界近似表达限行范围。

---

## REST API

| 方法 | 路径 | 说明 | 鉴权 |
|---|---|---|---|
| POST | `/api/login` | 校验 `AUTH_TOKEN` → 下发会话 cookie | 公开 |
| POST | `/api/logout` | 清除会话 cookie | 公开 |
| GET | `/api/spots?q=&cat=&province=&fav=` | 列表 + 搜索 + 筛选（`fav=1` 仅收藏） | 会话 |
| GET | `/api/spots/:id` | 详情（含 `visits` 数组） | 会话 |
| GET | `/api/stats` | 汇总：总数/收藏数/去过数/打卡次数/累计里程 | 会话 |
| GET | `/api/zones` | 限行区列表（含真实行政区边界 polygon） | 会话 |
| PUT | `/api/spots/:id/favorite` | 收藏/取消收藏（body `{favorited:bool}`） | 会话 或 `X-Auth-Token` |
| POST | `/api/spots/:id/visits` | 新增打卡（body `visited_on` 必填） | 会话 或 `X-Auth-Token` |
| DELETE | `/api/visits/:id` | 删除一条打卡 | 会话 或 `X-Auth-Token` |
| POST | `/api/plan` | LLM 智能路线规划（body `mode`/`text`/`origin`/`destination`/`waypoints`） | 会话 |
| GET | `/api/driving?origin=&destination=&waypoints=&strategy=` | 驾车路线代理（支持途经点 + 策略） | 会话 |

> 登录后浏览器自动携带会话 cookie；写接口仍兼容旧 `X-Auth-Token` 请求头。缺失/错误返回 401。

**`/api/plan` 请求示例**

```bash
curl -b "moto_sid=<sid>" -X POST localhost:9000/api/plan \
  -H 'Content-Type: application/json' \
  -d '{"mode":"风景优先","text":"沿湖边走，午餐在太湖边",
       "origin":{"name":"西岑","lng":120.93,"lat":31.02},
       "destination":{"name":"东太湖","lng":120.62,"lat":31.04},"waypoints":[]}'
```

返回 `{ plan:{mode,summary,origin,destination,waypoints,constraints,notes}, zoneHits:[...], model }`；`zoneHits` 为穿越禁摩区的软提醒命中。

---

## 部署

### 本地 / 开发（Docker）

```bash
cp .env.example .env          # 填入变量
docker compose up -d --build  # 构建镜像并启动，映射 9000
```

常用操作：

```bash
docker compose ps                 # 查看容器状态（容器名 moto）
docker compose logs -f moto       # 实时看日志（种子导入 / 限行区补种）
docker compose restart moto       # 改了 .env 后重启生效
docker compose down               # 停止（保留 moto-data 卷）
docker compose down -v           # 停止并删除卷（清空数据库）
```

**关键约定**：代码在镜像构建时烤入容器，改完 `src/server.js` / `public/index.html` 等后**必须重新 `docker compose up -d --build`**；限行区边界为空时启动自动从高德拉取写入 `moto-data` 卷，需强制刷新执行 `docker compose exec -T moto node src/seed_zones.js`。

### ECS / 生产

与本地完全相同的 Docker 流程，仅 `.env` 在服务器常驻（权限 600，**不随代码覆盖**）。远端目录 `/opt/moto-map/`，推送 `src/`、`public/` 与根配置（**保留远端 `.env`**）：

```bash
scp -P 2222 -i <pem> -r src public Dockerfile docker-compose.yml \
    .dockerignore .env.example deploy.sh README.md docs root@localhost:/opt/moto-map/
ssh -p 2222 -i <pem> root@localhost 'cd /opt/moto-map && docker compose up -d --build'
```

部署验证（需先登录拿 cookie）：

```bash
C=$(curl -s -i -X POST localhost:9000/api/login -H 'Content-Type: application/json' \
  -d "{\"token\":\"$AUTH_TOKEN\"}" | grep -i set-cookie | sed 's/.*moto_sid=//;s/;.*//')
curl -s -H "Cookie: moto_sid=$C" localhost:9000/api/stats   # {"total":108,...}
curl -s -H "Cookie: moto_sid=$C" localhost:9000/api/zones   # 限行区（含真实边界 polygon）
```

外网访问前需：①阿里云安全组放行 TCP 9000；②高德 JS Key 白名单加服务器公网 IP。

---

## 本地开发

- 无 Docker 时可直接 `node src/server.js`（Node ≥ 22，`node:sqlite` 已内置）。
- 校验工具（开发期，不进镜像）：

```bash
AMAP_WEB_KEY=xxx node scripts/validate_spots_v3.js   # 高德 POI 校验 108 个去处
node scripts/apply_corrections.js                     # 把 scripts/corrections.json 回写进源数据
```

`scripts/corrections.json`：107 条 verified（已校正为官方坐标）+ 1 条 keep_original（张家港·香山）。

---

## 已知限制 / 待办

- 高德驾车路由无「避开大货车 / 国道 / 偏好风景」参数，靠 `strategy` + 途经点走廊近似。
- 部分 POI 被标「暂停开放」，疑为历史批量标记，出发前 App 复核。
- 前端 JS Key 属必然暴露凭据，安全性依赖高德控制台域名白名单。
- 登录为全局单用户（无多账号），`AUTH_TOKEN` 即唯一身份。
- 限行区边界为**真实行政区轮廓**近似，非逐条道路红线；精确限行以当地交警公告为准。
- LLM 规划若主用供应商故障且未配兜底，返回 502 并提示改用手动选点 + 详情页「规划路线」。
- **二期（待开发）**：路线收藏 `routes` 表 + 可编辑 + 自动分段导航（每段 A→B 两点导航，破高德 16 途经点上限）。详见 [`docs/llm-route-planning.md`](docs/llm-route-planning.md)。

---

## 维护信息

- 仓库：`github.com/yaojieicloud/ai_map`（public，main），本地工作副本 `C:\Users\Yaojie\Documents\GitHub\ai_map`
- 线上：`http://<ECS公网IP>:9000/`（根路径直达，需登录）
- ECS 接入：`localhost:2222` SSH 隧道 + `openclaw.pem`，登录用户 `root`
- 容器：`motorcycle-map:latest` → 容器 `moto` → 端口 9000 → 数据库卷 `moto-data`
- 更完整的服务器 / 部署 / 运维约定见 `~/.workbuddy/MEMORY.md` 的「ai_map 项目」章节
