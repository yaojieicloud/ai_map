# 西岑 250km 摩托车可骑地图

以上海青浦西岑为圆心、250km 为半径的摩托车骑行地图。标注江苏 / 浙江 / 安徽沿江、沿湖、沿河的 **108 个去处**，叠加上海外牌摩托禁行区与长三角城市限摩区，支持**避开高速与高架的路线规划**，并提供**搜索、收藏、打卡骑行记录**能力。

> 适用人群：外牌（外省市号牌）摩托骑士。上海全域禁行，合法出沪需沿 G318 沪青平公路向西进入江苏吴江。

---

## ⭐ v2.0 架构升级（FastAPI + Vue3，app 化）

> 当前主线。旧 Node.js 单体（`src/` + `public/index.html`）保留在仓库供参考，新代码在 `backend/`（FastAPI）与 `frontend/`（Vue3+Vite）。

**为什么重构**：手机端原交互「点地图 → 直接规划」不给选模式的机会，默认风景优先；本次把**模式选择前置**到规划动作之前，并把单页原生 JS 升级为 app 化的移动端优先 SPA。

| 层 | 技术 | 说明 |
|---|---|---|
| 前端 | **Vue 3 + Vite**（hash 路由） | 底部 4 Tab：**地图 / 规划 / 收藏 / 我的**；规划 Tab 模式前置 + 起终点/途经点 + 轮询进度 |
| 后端 | **FastAPI + SQLAlchemy(async) + aiosqlite** | 21 个 REST 端点，行为与 Node 版等价；`/api/config` 新增（下发高德 JS Key，不下发服务端 Key） |
| 服务 | 单容器 `python:3.12-slim` | 多阶段 Docker：前端 build → 后端静态托管 |
| 数据 | SQLite（`data/spots.db`） | **复用旧库**：108 去处 + 8 限行区多边形直接迁移；收藏/打卡/路线/plan_jobs 全新建表 |

**等价能力**：登录门禁、异步 LLM 规划（生成+审核+里程护栏）、禁区软提醒、高德驾车代理、路线收藏、分段导航、高德深链（`vian/vialons/vialats`）。

设计与迭代文档：
- [`docs/llm-route-planning.md`](docs/llm-route-planning.md) —— LLM 路线规划总体方案（意图层/模式/护栏/分段导航设计）
- [`docs/zones-detour-ui.md`](docs/zones-detour-ui.md) —— **限行区数据修正（上海封边带/嘉兴三环）、路线硬规避（客户端绕行）、规划界面 13 项优化**（起终点联想输入、途经点 POI 核验、⭐ 推荐点、收藏默认名等，2026-08）

---

## 近期变更（v2.1）

> 详见 [`docs/zones-detour-ui.md`](docs/zones-detour-ui.md)。2026-08 两轮迭代。

**① 限行区数据建模修正（关键）**
- 上海外牌禁行区按**交警总队公告原文**重画：两块「封边带」——区域① 沪太—宝钱—沪宜—外青松—沪青平—朱枫—亭枫—S19新卫—新卫—卫六—沪杭公路 及 苏浙省界 围合（含西岑/金泽/练塘西/金山枫泾—吕巷—廊下—金山卫，**不含**市中心）；区域② 外青松—沪青平—复兴路—淀山湖大道—港周路—盈朱路—青赵—北青公路 围合（青浦城区—朱家角）。省界取高德 310000 真实折线，道路侧取沿线镇地理编码，脚本 `scripts/build_sh_moto_ban.py` 可重跑
- 嘉兴限摩区改为**仅三环线以内**（官方通告：仅夜间 22:00–06:00、≥250mL 两轮），不再把整个南湖+秀洲当限摩区——这是此前「规划横穿嘉兴」的真正根因（红区画错，不是路线错）
- 旧「上海外牌禁行区」「上海全域 · 外牌禁行」启动时自动清理

**② 路线硬规避（客户端绕行）**
- 高德 `avoidpolygons` 对本 key 不生效，改为客户端检测穿越 → 垂直背离禁区外推途经点重算，迭代最多 3 轮；护栏只采纳「禁区里程降 >0.5km 且总程 ≤1.6 倍」的候选
- 新增 `geo.crossing_km`（禁区内里程）作为优劣评分

**③ 规划界面 13 项优化**
- 起终点改**文本框 + 高德式联想 + 📍 地图选点**（新增 `/api/places/suggest`）
- **LLM 途经点 POI 核验**：LLM 拟的点用高德 POI 确认坐标并吸附微调（`llm.verify_waypoints`）
- 推荐点改 ⭐；收藏默认名 = 终点名+路线；marker/限行区不遮罩地图选点；分段导航复核无误

**④ UI 扁平化 + 收藏路线详情 + 高德深链修正（v2.2）**
- **UI 扁平化大气风格**：设计 token 集中 `style.css`（主色 #2563eb、弱边框、轻投影、大圆角、大留白），全站统一
- **收藏路线交互改版**：点路线卡片展开详情（起终点清单 + 分段导航），点「第 N 段」跳高德，不再一键直跳
- **高德深链参数修正**：途经点参数改为官方 `vian`/`vialons`/`vialats`/`vianames`（`|` 分隔），`t=11` 摩托车规划 + `m=3` 不走高速——修复"跳高德后起终点/途经点不识别"

---

## 目录

- [⭐ v2.0 架构升级](#-v20-架构升级fastapi--vue3app-化)
- [近期变更（v2.1）](#近期变更v21)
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
| **起终点联想输入（v2.1）** | 起点/终点文本框，输入即联想出准确地点（名称+地址+经纬度），点选才用于精确规划；右侧 📍 跳地图长按选点回填 | `frontend/src/components/PoiInput.vue` · `backend/app/routers/places.py`（`/api/places/suggest`）· `amap.input_tips` |
| **LLM 途经点 POI 核验（v2.1）** | LLM 拟的途经点逐个用高德 POI 确认坐标，偏差 >500m 吸附到真实位置；用户手选点跳过 | `backend/app/services/llm.py`（`verify_waypoints`）· `amap.search_poi` |
| **路线硬规避·客户端绕行（v2.1）** | 高德 avoidpolygons 不生效，改为检测穿越禁区→垂直背离外推途经点重算，最多 3 轮；只采纳「禁区里程降>0.5km 且总程≤1.6倍」候选 | `backend/app/services/geo.py`（`crossing_km`/`detour_waypoints`）· `llm.run_plan_job` |
| **限行区按官方公告修正（v2.1）** | 上海两块禁行区（封边带）+ 嘉兴三环限摩，用高德真实数据构建；不再把整行政区当限摩区 | `backend/app/services/amap.py`（`SHANGHAI_MOTO_BAN_1/2`/`JIAXING_RING3`）· `scripts/build_sh_moto_ban.py` |
| 登录门禁（全站） | 输入 `AUTH_TOKEN` 换 httpOnly 会话 cookie；未登录访问 `/` 返回登录页，`/api/*` 除 login/logout 外均 401 | `src/server.js`（`validSession` / `LOGIN_HTML` / `setSessionCookie`） |
| 距离圈 | 以西岑为圆心 5 层距离参考圈（50/100/150/200/250 km） | `public/index.html`（`buildMap` 中 `RINGS`） |
| 限行区可视化 | 上海外牌禁行区（实心红）+ 长三角城市限摩区（半透明红 + 虚线），真实行政区边界 | `src/db.js`（`ban_zones`）→ `public/index.html`（`drawBanZones`） |
| 108 个去处 | 坐标经高德 Web 服务 POI 接口校正（带官方地址） | `src/seed/spots.json` |
| **LLM 智能路线规划（后台异步）** | 选点 + 自然语言意图 → 大模型解析为结构化计划（含途经点），双供应商（阿里云 qwen3.7-plus 主 / DeepSeek v4-flash 兜底），三种模式（时间/风景/自定义）。规划在**后台任务**执行（qwen 推理模型单次约 50s+，含「生成 + 二次审核」两段共 1–2 分钟），提交后立刻返回、页面显示进度，可关页面稍后刷新恢复 | `src/server.js`（`/api/plan` 提交任务 / `runPlanJob` / `plan_jobs` 表 / `chatJSON` / `callPrimaryThenFallback`）· 前端 `public/index.html`（`runLLMPlan` 轮询 + localStorage 恢复）· 设计见 [`docs/llm-route-planning.md`](docs/llm-route-planning.md) |
| **里程护栏（防绕路暴涨）** | 三重约束防止 LLM 挑反方向景点把路线撑到几百公里：① **走廊过滤**——只把距「起点→终点」直线段一定半径内（`直线距离×0.30`，钳制 12–45km，风景优先×1.3）且绕路增量可接受的去处喂给 LLM，并按距起点里程升序标注偏离距离；② **提示词硬约束**——明确告知直线距离与里程上限（时间优先 1.35× / 风景优先 1.8× / 自定义 1.6×，短途另给 +25km 余量），要求途经点沿主轴单调推进、禁折返、只能从候选列表选；③ **服务端硬校验**——生成后与审核后各校验一次，超限则按「剔除后总里程下降最多」逐个删除途经点直至合规。结果 `mileage` 字段回传 `{directKm,maxKm,totalKm,removed}` | `src/server.js`（`corridorSpots` / `maxAllowedKm` / `planPathKm` / `enforceDetour` / `DETOUR_FACTOR`） |
| 起终点既定前提 | 起终点由用户地图选定，提示词与审核提示词均**禁止质疑其合法性/建议更换起点**（此前 LLM 会因「西岑在上海禁行区」拒绝规划并判 `meets=false`）；起点在上海时仅于 `notes` 提示沿 G318 出沪 | `src/server.js`（`llmSystemPrompt` / `critiquePlan`） |
| 禁区软提醒 | 规划结果若穿越禁摩区，标红提示（不硬拦） | `src/server.js`（`softRemind` / `pointInPolygon`） |
| 驾车路线绘制 | 服务端调高德驾车接口（外牌摩旅全程不走高速：`MODE_STRATEGY` 时间优先 7 / 风景优先 2 / 自定义 7），支持 `waypoints`（≤16）约束走廊 | `src/server.js`（`/api/driving` / `amapDriving` / `MODE_STRATEGY`） |
| 高德导航深链（含途经点） | 一键跳高德 App/Web。手机端用 `amapuri://route/plan/` scheme + 官方途经点参数（`vian`/`vialons`/`vialats`/`vianames`，≤16），逐段携带全部途经点；PC 端用 `uri.amap.com/navigation` Web URI（仅起终点）。scheme 无摩托模式，以 `t=0&m=3`（驾车·不走高速）替代外牌策略 | `public/index.html`（`amapNavUrl` / `openSegments`） |
| 实时路况 | 地图路况图层开关 | `public/index.html`（`trafficBtn`） |
| 搜索 | 跨 名称/省份/类型/描述/地址 五字段模糊搜索，列表关键词高亮 | `src/db.js`（`listSpots`） |
| 收藏 | 去处标星收藏，支持「仅看收藏」筛选 | `src/db.js`（`setFavorite`） |
| 打卡记录 | 每去处可记录多次骑行（日期/里程/天气/备注），可删除；侧栏统计去过几个、累计里程 | `src/db.js`（`visits` 表） |
| 省份 / 类型筛选 | 类型一键筛选 + 省份下拉筛选 | `public/index.html` |
| 饼图统计 | 按省份分布的去处占比 | `public/index.html`（`renderDonut`） |
| **路线收藏** | 把当前规划（起点/终点/途经点/模式）存为命名路线；侧栏列表可「重开」原样恢复、「删除」 | `src/server.js`（`/api/routes`）· `src/db.js`（`routes` 表）· 前端「我的收藏路线」面板 |
| **分段导航** | 长路线按高德每段 ≤16 途经点打包为若干段，每段手机端用 `amapuri://route/plan/` 携带该段全部途经点跳高德（充分利用 16 途经点能力，破总途经点上限）；PC 端逐段仅起终点 | `public/index.html`（`openSegments` / `segRoute` / `amapNavUrl`） |

---

## 快速开始

前置：安装 **Docker**（推荐）；本地开发需 **Python ≥ 3.11** 与 **Node ≥ 22**。

```bash
git clone <repo> && cd ai_map
cp .env.example .env          # 填入下方「配置」中的变量（高德 Key + AUTH_TOKEN + LLM Key）

# 方式一：Docker（与线上同一套，含前端构建）
cd backend && DATA_DIR=../data docker compose up -d --build && cd ..

# 方式二：本地开发（前后端分开跑，改前端热更新）
cd frontend && npm install && npm run build && cd ..     # 前端构建到 backend/static
cd backend && PYTHONPATH=. python3 -m uvicorn app.main:app --host 127.0.0.1 --port 9000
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
浏览器 (Vue3 SPA, 底部 4 Tab)
   │  fetch /api/* · 登录换 ai_map_session cookie · POST /api/plan（异步轮询）
   ▼                                 ┌──────────────────────────────────────┐
高德 JS API 2.0  ── 底图/限行区 ─────▶│  backend/app/main.py (FastAPI)       │
                                      │  · 静态托管 frontend 构建产物          │
GET /api/config ──▶ 下发 JS Key       │  · 登录门禁 + 会话 cookie             │──▶ backend/app/db.py (SQLAlchemy+aiosqlite)
curl /api/driving ──▶ 高德 Web 服务   │  · routers: auth/config/spots/zones/ │      spots/visits/ban_zones/routes
(驾车路线, 按模式 strategy)           │    routes/plan/driving/places        │      plan_jobs → data/spots.db (卷)
GET /api/places/suggest ──▶ 高德       │  · services: geo/llm/amap            │
(输入提示联想 / POI 核验)             │    (几何护栏 / LLM 双供应商 / 驾车代理) │
                                      └──────────────────────────────────────┘
```

| 组件 | 文件 | 职责 |
|---|---|---|
| 前端 | `frontend/`（Vue3+Vite） | 地图（点选抽屉）/ 规划（模式前置+联想输入+轮询）/ 收藏（去处+路线）/ 我的（统计） |
| 服务入口 | `backend/app/main.py` | FastAPI 挂载 + 启动钩子（建表/种子/限行区同步/清理残留任务） |
| 数据层 | `backend/app/db.py` + `dao.py` | SQLAlchemy async；种子导入、旧库限行区迁移、全部读写封装 |
| 服务层 | `backend/app/services/` | `geo.py`（几何/里程护栏/绕行）、`llm.py`（双供应商+异步任务+途经点核验）、`amap.py`（驾车+限行区数据+输入提示/POI） |
| 路由层 | `backend/app/routers/` | auth / config / spots / zones / routes / plan / driving / places |
| 前端组件 | `frontend/src/components/` | `PoiInput.vue`（联想输入框）/ `SpotSheet`、`PickSheet`（底部抽屉） |
| 种子数据 | `backend/seed/spots.json` | 108 条去处（同 `src/seed/spots.json`） |
| 限行区构建 | `scripts/build_sh_moto_ban.py` | 按官方公告用高德真实数据重建上海两块禁行区（可重跑） |
| LLM 规划设计 | `docs/llm-route-planning.md` | 意图层 / 模式 / 护栏 / 分阶段方案（含二期路线收藏） |
| 限行区/绕行/UI 迭代 | `docs/zones-detour-ui.md` | 限行区修正、客户端绕行、规划界面 13 项优化（2026-08） |
| 容器 | `backend/Dockerfile` + `backend/docker-compose.yml` | `python:3.12-slim` 多阶段构建，`DATA_DIR` 卷 |
| 凭据模板 | `.env.example` | 环境变量模板（pydantic-settings 按变量名自动映射，不区分大小写） |

### 目录结构

```
ai_map/
├── backend/                # FastAPI 后端（进镜像）
│   ├── app/
│   │   ├── main.py         # 入口：静态托管 + 启动钩子
│   │   ├── config.py       # pydantic-settings 读 .env
│   │   ├── models.py       # ORM（5 张表）
│   │   ├── schemas.py      # Pydantic 请求/响应模型
│   │   ├── db.py           # 引擎 + 建表 + 种子 + 旧库迁移
│   │   ├── dao.py          # 数据访问层（async）
│   │   ├── auth.py         # 会话 + X-Auth-Token 鉴权
│   │   ├── routers/        # auth/config/spots/zones/routes/plan/driving/places
│   │   └── services/       # geo.py / llm.py / amap.py
│   ├── seed/spots.json     # 108 条去处种子
│   ├── requirements.txt
│   ├── Dockerfile          # 多阶段：前端 build → 后端托管
│   └── docker-compose.yml  # 单容器，DATA_DIR 卷
├── frontend/               # Vue3+Vite 前端（构建产物 → backend/static，不入库）
│   ├── src/views/          # MapView/PlanView/FavView/MeView/Login
│   ├── src/components/     # PoiInput（联想输入框）/ SpotSheet / PickSheet
│   ├── src/utils/          # nav.js（高德深链+splitNav 分段）/ toast.js
│   └── vite.config.js      # outDir=../backend/static，dev 代理 /api→9000
├── src/                    # 【legacy】Node.js 单体版（保留参考，不再演进）
├── public/                 # 【legacy】Node 版前端
├── docs/                   # llm-route-planning.md / zones-detour-ui.md
├── scripts/                # build_sh_moto_ban.py（限行区重建）+ 开发期校验工具（不进镜像）
├── .env.example
└── README.md
```

> 数据库落在 `data/spots.db`（容器内 `/app/data`），由 `DATA_DIR` 卷持久化；**v2 启动时自动复用旧 Node 库**（108 去处由种子导入，8 个限行区多边形从旧库迁移，读不到才退回高德重拉）。

> **技术栈**：后端 **FastAPI**（SQLAlchemy 2.0 async + aiosqlite + httpx），前端 **Vue3 + Vite**（高德 JS API 2.0），单容器 `python:3.12-slim`。旧 Node.js 单体（`src/` + `public/`）与 v1 容器保留，可对照回滚。

### 数据模型

**spots**（去处主表）`id, name, lat, lng, province, category, description, addr, verified, favorited, created_at, updated_at`

**visits**（打卡骑行记录，一个去处可多条，级联删除）`id, spot_id→spots.id, visited_on(YYYY-MM-DD), distance, weather, note, created_at`

**ban_zones**（限行区：上海外牌禁行 + 长三角城市限摩）`id, name, type(外牌|限摩), adcodes(JSON 数组), boundary(JSON：真实行政区 polygon 数组，点序 [lng,lat]), desc, created_at, updated_at`

**routes**（路线收藏）`id, name, origin(JSON {name,lng,lat}|null), destination(JSON), waypoints(JSON 数组 [{name,lng,lat,reason?}]), nav_waypoints(JSON 数组：沿真实路线加密的导航钉点), mode(时间优先|风景优先|自定义), created_at, updated_at`

**plan_jobs**（后台规划任务）`id, status(running|done|error|cleared), request(JSON：提交时的 mode/text/origin/destination/waypoints), result(JSON：plan/navWaypoints/zoneHits/quality/critique/mileage), error(TEXT), step(TEXT：进度文案如「第 1/2 步…」), created_at, updated_at`

> 边界数据分层：上海两块禁行区按**交警公告原文**用高德真实数据构建（`SHANGHAI_MOTO_BAN_1/2`）；嘉兴按官方通告收敛为三环线内（`JIAXING_RING3`）；其余城市仍为高德「行政区查询」API 拉取的真实行政区轮廓（偏宽，待收敛）。限行区数据构建细节见 [`docs/zones-detour-ui.md`](docs/zones-detour-ui.md)。

---

## REST API

| 方法 | 路径 | 说明 | 鉴权 |
|---|---|---|---|
| POST | `/api/login` | 校验 `AUTH_TOKEN` → 下发 `ai_map_session` httpOnly cookie（7 天） | 公开 |
| POST | `/api/logout` | 清除会话 | 公开 |
| GET | `/api/me` | `{authed:bool}` 会话状态探测 | 公开 |
| GET | `/api/config` | `{amapJsKey, amapJsSecurity}` 前端地图初始化用（**不下发服务端 AMAP_WEB_KEY**） | 公开 |
| GET | `/api/spots?q=&category=&province=&favorited=` | 列表 + 搜索 + 筛选（`favorited=1` 仅收藏） | 会话 |
| GET | `/api/spots/stats` | 汇总：总数/收藏数/去过数/打卡次数/累计里程 | 会话 |
| GET | `/api/spots/:id` | 详情（含 `visits` 数组） | 会话 |
| PUT | `/api/spots/:id/favorite` | 收藏/取消（body `{favorited:bool}`） | 会话 |
| POST | `/api/spots/:id/visits` | 新增打卡（body `visited_on` 必填） | 会话 |
| DELETE | `/api/visits/:id` | 删除一条打卡 | 会话 |
| GET | `/api/zones` | 限行区列表（含真实行政区边界 polygon） | 会话 |
| GET | `/api/routes` | 收藏路线列表（含 `wp_count`） | 会话 |
| POST | `/api/routes` | 保存收藏路线（body `name`/`origin`/`destination`/`waypoints`/`mode`） | 会话 |
| GET | `/api/routes/:id` | 收藏路线详情 | 会话 |
| PUT | `/api/routes/:id` | 更新收藏路线 | 会话 |
| DELETE | `/api/routes/:id` | 删除收藏路线 | 会话 |
| POST | `/api/plan` | 提交 LLM 规划任务（body `mode`/`text`/`origin`/`destination`/`waypoints`），**立即返回 `{jobId, status:'running'}`**，后台执行 | 会话 |
| GET | `/api/plan/latest` | 最近一条任务（刷新恢复用；**注意注册在 `:jobId` 之前**） | 会话 |
| GET | `/api/plan/:jobId` | 任务进度/结果：`status`(running/done/error)、`step`、`result` | 会话 |
| GET | `/api/driving?origin=&destination=&waypoints=&strategy=` | 驾车路线代理（支持途经点 + 策略） | 会话 |
| GET | `/api/places/suggest?keywords=&location=&city=` | 高德输入提示联想（起终点文本框用），返回 `[{name,district,address,lng,lat}]` | 会话 |

> 登录态 = `ai_map_session` cookie（httpOnly）；兼容 `X-Auth-Token` 请求头兜底。缺失/错误返回 401。`GET /api/me` 与 `/api/config` 无需登录（前端启动探测用）。

**`/api/plan` 异步流程示例**

```bash
# 1) 登录拿 cookie
curl -c /tmp/ck.txt -X POST localhost:9000/api/login \
  -H 'Content-Type: application/json' -d "{\"token\":\"$AUTH_TOKEN\"}"

# 2) 提交任务（立刻返回，不等待 LLM）
curl -b /tmp/ck.txt -X POST localhost:9000/api/plan \
  -H 'Content-Type: application/json' \
  -d '{"mode":"风景优先","text":"沿湖边走，午餐在太湖边",
       "origin":{"name":"西岑","lng":120.93,"lat":31.02},
       "destination":{"name":"东太湖","lng":120.62,"lat":31.04},"waypoints":[]}'
# → {"jobId":1,"status":"running"}

# 3) 轮询进度（前端每 3s 一次；status 为 done/error 即结束）
curl -b /tmp/ck.txt localhost:9000/api/plan/1
# running 时：{"status":"running","step":"第 1/2 步：LLM 生成路线方案（约 1-2 分钟）"}
# done 时：   {"status":"done","result":{...完整 plan/zoneHits/quality/critique/mileage...}}

# 4) 刷新恢复：取最近一条任务（无需记得 jobId）
curl -b /tmp/ck.txt localhost:9000/api/plan/latest
```

> 规划在后台执行（qwen 推理模型 + 二次审核，约 1–2 分钟）。返回 `done` 后 `result` 含 `{ plan:{mode,summary,origin,destination,waypoints,constraints,notes}, zoneHits:[...], quality, critique, mileage, model, elapsedMs }`；`zoneHits` 为穿越禁摩区的软提醒命中，`mileage` 为里程护栏结果 `{directKm, maxKm, totalKm, removed:[被剔除的绕远途经点]}`。任务状态存 `plan_jobs` 表，容器重启会把残留 `running` 标记为 `error`，避免前端永久转圈。

---

## 部署

### 本地 / 开发（Docker）

```bash
cp .env.example .env                    # 填入变量
cd backend && DATA_DIR=../data docker compose up -d --build
```

常用操作（在 `backend/` 目录）：

```bash
docker compose ps                       # 查看容器状态（容器名 ai-map-py）
docker compose logs -f ai-map-py        # 实时看日志（种子导入 / 限行区迁移）
docker compose restart ai-map-py        # 改了 .env 后重启生效
docker compose down                     # 停止（保留 DATA_DIR 数据卷）
```

**关键约定**：前端构建产物与后端代码都在镜像构建时烤入，改完 `backend/` 或 `frontend/` 后**必须重新 `docker compose up -d --build`**。v2 容器名 `ai-map-py`，与旧 `moto` 容器并存（旧容器仅停止、不删除）。

### ECS / 生产

与本地相同的 Docker 流程，`.env` 在服务器常驻（权限 600，**不随代码覆盖**）。远端目录 `/opt/moto-map/`，推送 `backend/`、`frontend/` 与根配置（**保留远端 `.env` 与 `data/`**）：

```bash
scp -i <pem> -r backend frontend README.md root@<ECS公网IP>:/opt/moto-map/
# 注意：frontend 需先本地 npm run build，或在 ECS 上构建时确保 node_modules 不冲突；
# Docker 多阶段构建会在镜像内重新 npm install + build，无需本地 node_modules。
ssh -i <pem> root@<ECS公网IP> \
  'cd /opt/moto-map/backend && DATA_DIR=/opt/moto-map/data docker compose up -d --build'
# 旧容器停止（不删除）：
ssh -i <pem> root@<ECS公网IP> 'cd /opt/moto-map && docker compose stop moto'
```

部署验证（需先登录拿 cookie）：

```bash
curl -c /tmp/ck.txt -X POST localhost:9000/api/login -H 'Content-Type: application/json' \
  -d "{\"token\":\"$AUTH_TOKEN\"}"
curl -b /tmp/ck.txt localhost:9000/api/spots/stats   # {"total":108,...}
curl -b /tmp/ck.txt localhost:9000/api/zones          # 限行区（含真实边界 polygon）
curl -s localhost:9000/api/config                     # 高德 JS Key（无需登录）
```

外网访问前需：①阿里云安全组放行 TCP 9000（**v2 复用同一端口，无需新开防火墙**）；②高德 JS Key 白名单加服务器公网 IP。

---

## 本地开发

- 后端无需 Docker：`cd backend && PYTHONPATH=. python3 -m uvicorn app.main:app --port 9000`（需先 `pip install -r requirements.txt`）。
- 前端热更新：`cd frontend && npm install && npm run dev`（dev 服务器 5173，`/api` 代理到 9000）。构建产物输出到 `backend/static`（已被 `.gitignore`，不进版本库）。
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
- 限行区边界：上海两块禁行区按**交警公告原文**用高德真实数据构建（封边带，非整行政区）；嘉兴按官方通告收敛为三环线内；**杭州/南京/无锡/常州/宁波/合肥/苏州仍是整行政区轮廓（偏宽），待按各地公告收敛**；精确限行以当地交警公告为准。详见 [`docs/zones-detour-ui.md`](docs/zones-detour-ui.md)
- **LLM 规划为后台异步任务**（约 1–2 分钟）：主用供应商故障且未配兜底时，任务 `status` 变 `error`，前端提示改用手动选点；切换主/备模型在 `.env` 的 `LLM_MODEL` / `LLM_FALLBACK_MODEL` 互换即可。
- **里程护栏会主动删途经点**：若 LLM 给出的方案累计里程超过上限（时间优先 1.35× / 风景优先 1.8× / 自定义 1.6× 直线距离，短途另加 25km 余量），服务端会自动剔除绕路最多的途经点，被删项记在 `result.mileage.removed`。因此「时间优先」在短途上常返回 0 个途经点（直达即最优）——想要多途经点请用「风景优先」。走廊过滤也意味着**只有顺路的去处会进入候选**，反方向景点（如西岑→海宁却选溧阳天目湖）不会被选中。
- **跳高德导航的途经点限制**：手机端 `amapuri://route/plan/` 单次最多 **16 个途经点**（高德硬上限），更长路线由「分段导航」拆成多段；**PC 端走 Web URI 不支持多途经点，仅起终点**——带途经点请用手机。scheme 无摩托模式，以 `t=0&m=3`（驾车·不走高速）替代外牌策略，跳进 App 后如需请手动确认出行方式。
- **v2 前端暂缺的能力**（相对旧版）：实时路况图层开关尚未移植到新 SPA；收藏详情页的打卡录入 UI 也待补。（分段导航已移植，见 `FavView.vue` / `nav.js`）
- **二期（已上线，v1）**：路线收藏 `routes` 表 + 列表/重开/删除 + 分段导航。v2 已继承路线收藏 CRUD，详见 [`docs/llm-route-planning.md`](docs/llm-route-planning.md)。

---

## 维护信息

- 仓库：`github.com/yaojieicloud/ai_map`（public，main），本地工作副本 `C:\Users\Yaojie\Documents\GitHub\ai_map`
- 线上：`http://<ECS公网IP>:9000/`（根路径直达，需登录）；**v2 复用 9000 端口，无需新开防火墙**
- ECS 接入：`localhost:2222` SSH 隧道 + `openclaw.pem`，登录用户 `root`
- 容器：**v2** `python:3.12-slim` → 容器 `ai-map-py` → 端口 9000 → 数据卷 `DATA_DIR`（沿用 `/opt/moto-map/data`）；**v1（legacy）** `moto` 容器已停止、保留
- 更完整的服务器 / 部署 / 运维约定见 `~/.workbuddy/MEMORY.md` 的「ai_map 项目」章节
