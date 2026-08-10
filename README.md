# 西岑 250km 摩托车可骑地图

以上海青浦西岑为圆心、250km 为半径的摩托车骑行地图。标注江苏 / 浙江 / 安徽沿江、沿湖、沿河的 **108 个去处**，叠加上海外牌摩托禁行区与长三角城市限摩区，支持避开高速与高架的路线规划，并提供**搜索、收藏、打卡骑行记录**能力。

> 适用人群：外牌（外省市号牌）摩托骑士。上海全域禁行，合法出沪需沿 G318 沪青平公路向西进入江苏吴江。

---

## 一、功能清单

| 功能 | 说明 |
|---|---|
| 距离圈 | 以西岑为圆心 5 层距离参考圈（50/100/150/200/250 km） |
| 限行区可视化 | 上海外牌禁行区（实心红）+ 7 个长三角城市限摩区（半透明红 + 虚线） |
| 108 个去处 | 107 个坐标经高德 Web 服务 POI 接口校正（带官方地址），1 个保留原坐标 |
| 路线规划 | 服务端调用高德驾车接口 `strategy=7`（不走高架、不走高速），绿色线路绘制；代理不可用时回退 JS API（黄色提示） |
| 高德导航深链 | 一键跳转高德 App 继续导航 |
| 实时路况 | 地图路况图层开关 |
| **搜索** | 跨 名称 / 省份 / 类型 / 描述 / 地址 五字段模糊搜索，列表关键词高亮 |
| **收藏** | 去处可标星收藏，支持「仅看收藏」筛选 |
| **打卡记录** | 每个去处可记录多次骑行（日期 / 里程 / 天气 / 备注），可删除；侧栏统计去过几个、累计里程 |
| 省份 / 类型筛选 | 类型一键筛选 + 省份下拉筛选 |
| 饼图统计 | 按省份分布的去处占比 |

---

## 二、设计思路（为什么这么做）

1. **零依赖、单文件可部署**：后端只用 Node 原生 `http` 模块，数据层用 Node 内置 `node:sqlite`。**无需 `npm install`、无 lockfile、无构建步骤**，镜像极小，部署极简。
2. **数据从数据库驱动，而非前端硬编码**：原始原型把 108 个点写死在 `index.html` 里。改为 SQLite 后，搜索 / 筛选 / 收藏 / 打卡都可服务端完成，未来扩展（增删点、更多字段）不碰前端。
3. **公开仓库但源码零密钥**：仓库是 **public**。三个高德 Key 一律环境变量注入，`public/index.html` 用占位符 `__AMAP_JS_KEY__` / `__AMAP_JS_SECURITY__`，由 `src/server.js` 在**响应 HTML 时**替换 → 磁盘上的源文件永远不含明文 Key。
4. **写接口轻量鉴权**：收藏 / 打卡属个人数据，用一个 `AUTH_TOKEN` 口令（`X-Auth-Token` 请求头）保护。采用**等长比较**降低时序侧信道风险，足够个人项目，不引入完整账号体系。
5. **数据库持久化与代码分离**：SQLite 文件挂在 Docker 卷上，收藏 / 打卡记录不随容器重建丢失；种子数据 `src/seed/spots.json` 进仓库，数据库文件不进仓库。

---

## 三、技术栈与架构

```
浏览器 (public/index.html, 原生 JS)
   │  fetch /api/spots …             ┌─────────────────────────────┐
   ▼                                 │  src/server.js (Node http)  │
高德 JS API 2.0  ── 底图/路线 ───────▶│  · 静态资源 + 占位符注入      │
                                      │  · /api/* 路由 + 鉴权        │──▶ src/db.js (node:sqlite)
curl /api/driving ──▶ 高德 Web 服务   │  · /api/driving 代理          │      spots / visits 表
(驾车路线, strategy=7)                └─────────────────────────────┘      data/spots.db (卷)
```

| 组件 | 文件 | 职责 |
|---|---|---|
| 前端 | `public/index.html` | 单文件；AMapLoader 异步加载高德；运行时从 `/api/spots` 拉数据；搜索 / 收藏 / 打卡弹窗 |
| 服务入口 | `src/server.js` | 静态服务 + HTML 占位符注入 + `/api/*` 路由 + 写接口鉴权 + 驾车代理 |
| 数据层 | `src/db.js` | `node:sqlite` 封装；建表、种子导入、搜索筛选、收藏、打卡、统计、限行区读写 |
| 限行区拉取 | `src/zone_seed.js` / `src/seed_zones.js` | 服务端调高德行政区 API 拉真实边界写入 `ban_zones`；服务启动自动补种，亦可 `node src/seed_zones.js` 手动覆盖 |
| 种子数据 | `src/seed/spots.json` | 108 条去处（name/lat/lng/province/category/description/addr/verified） |
| 容器 | `Dockerfile` / `docker-compose.yml` / `.dockerignore` | `node:24-alpine`，挂 `moto-data` 卷 |
| 凭据模板 | `.env.example` | 4 个环境变量模板（不提交真实值） |
| 校验工具 | `scripts/validate_spots_v3.js` / `scripts/apply_corrections.js` / `scripts/corrections.json` | 高德 POI 批量校验坐标（开发期，不进镜像） |

### 目录结构

```
ai_map/
├── src/                  # 服务端运行时代码（进镜像）
│   ├── server.js         # 入口：静态服务 + API 路由 + 鉴权 + 驾车代理
│   ├── db.js             # node:sqlite 数据层
│   ├── zone_seed.js      # 高德行政区边界拉取（自动补种逻辑）
│   ├── seed_zones.js     # 手动触发补种的 CLI 壳
│   └── seed/spots.json   # 108 条去处种子数据
├── public/               # 前端静态资源（静态根，进镜像）
│   └── index.html        # 地图单页
├── scripts/              # 开发期校验工具（不进镜像）
│   ├── validate_spots_v3.js
│   ├── apply_corrections.js
│   └── corrections.json
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
├── .gitignore
├── README.md
└── deploy.sh
```

> 数据库文件落在 `data/`（项目根，镜像内即 `/app/data`），由 `moto-data` 卷持久化；`src/` 与 `public/` 在构建时烤入镜像，`scripts/` 等不进镜像。

### 数据模型

**spots**（去处主表）
`id, name, lat, lng, province, category, description, addr, verified, favorited, created_at, updated_at`

**visits**（打卡骑行记录，一个去处可多条，级联删除）
`id, spot_id→spots.id, visited_on(YYYY-MM-DD), distance, weather, note, created_at`

**ban_zones**（限行区：上海外牌禁行 + 7 个长三角城市限摩）
`id, name, type(外牌|限摩), adcodes(JSON 数组), boundary(JSON：真实行政区 polygon 数组，点序 [lng,lat]), desc, created_at, updated_at`

> 边界**不是手绘方框**，而是服务端调高德「行政区查询」API 拉取的**真实行政区轮廓** polygon，缓存进 SQLite；前端从 `/api/zones` 读取后绘制。高德无专门的「禁摩区」数据产品，这里以对应行政区边界近似表达限行范围。

### REST API 一览

| 方法 | 路径 | 说明 | 鉴权 |
|---|---|---|---|
| GET | `/api/spots?q=&cat=&province=&fav=` | 列表 + 搜索 + 筛选（`fav=1` 仅收藏） | 否 |
| GET | `/api/spots/:id` | 详情（含 `visits` 数组） | 否 |
| GET | `/api/stats` | 汇总：总数 / 收藏数 / 去过数 / 打卡次数 / 累计里程 | 否 |
| GET | `/api/zones` | 限行区列表（含真实行政区边界 polygon） | 否 |
| PUT | `/api/spots/:id/favorite` | 收藏 / 取消收藏（body `{favorited:bool}`） | **是** |
| POST | `/api/spots/:id/visits` | 新增打卡（body `visited_on` 必填，其余可选） | **是** |
| DELETE | `/api/visits/:id` | 删除一条打卡 | **是** |
| GET | `/api/driving?origin=&destination=` | 驾车路线代理（strategy=7） | 否 |

> 写接口需在请求头带 `X-Auth-Token: <AUTH_TOKEN>`；缺失或错误返回 401。

---

## 四、凭据配置

需要 **4 个环境变量**，**全部通过 `.env` 注入，源码不含明文**。

```bash
cp .env.example .env
# 编辑 .env 填入真实值
```

| 变量 | 类型 | 说明 |
|---|---|---|
| `AMAP_WEB_KEY` | Web 服务 | 服务端调路线规划，不下发浏览器 |
| `AMAP_JS_KEY` | Web端(JS API) | 由 server.js 注入前端，**必须配安全域名白名单** |
| `AMAP_JS_SECURITY` | 安全密钥 | 与 JS Key 配对的 securityJsCode |
| `AUTH_TOKEN` | 写接口口令 | 收藏 / 打卡等修改操作的 `X-Auth-Token` |
| `PORT` | — | 服务端口，默认 9000 |

`server.js` 启动校验上述 4 项，**缺任一项直接退出**。`docker-compose.yml` 用 `${AUTH_TOKEN:?...}` 强制要求。

---

## 五、本地开发（Docker，与线上同一套流程）

> 自 2026-08-11 起，本地开发 / 调试**统一用 Docker 容器**，不再直接 `node src/server.js`。
> 本地与 ECS 部署命令完全一致，仅 `.env` 来源不同。

```bash
cd C:/Users/Yaojie/Documents/GitHub/ai_map
cp .env.example .env          # 首次，填入 4 个变量（AMAP_WEB_KEY / AMAP_JS_KEY / AMAP_JS_SECURITY / AUTH_TOKEN）

docker compose up -d --build  # 构建镜像并启动，映射 0.0.0.0:9000->9000
```

打开 <http://localhost:9000/>

常用操作：

```bash
docker compose ps                 # 查看容器状态（容器名 moto）
docker compose logs -f moto       # 实时看日志（启动时的种子导入 / 限行区补种都在这里）
docker compose restart moto       # 改了 .env 后重启生效
docker compose down               # 停止（保留 moto-data 卷，收藏/打卡不丢）
docker compose down -v           # 停止并删除卷（清空数据库，回到初始状态）
```

**关键约定（务必记住）**：
- **代码在镜像构建时烤入容器**，改完 `src/server.js` / `public/index.html` / `src/db.js` 等后，**必须重新 `docker compose up -d --build`** 才能生效；只改文件不重建不会更新运行中的容器。
- 限行区边界在首次启动（或 `ban_zones` 为空）时由 `src/server.js` 自动从高德拉取并写入 `moto-data` 卷；需要强制刷新边界时：
  `docker compose exec -T moto node src/seed_zones.js`
- 数据库挂在 `moto-data` 命名卷，与代码分离，重启 / 重建镜像都不丢数据。

**注意**：必须走 `http://localhost`，`file://` 打开会触发高德安全源限制导致底图失败。
前端「写入口令」框填 `.env` 中的 `AUTH_TOKEN` 即可使用收藏 / 打卡（浏览器 localStorage 本地保存，不上传）。

---

## 六、容器部署（ECS 与生产）

与「五、本地开发」完全相同的 Docker 流程，仅 `.env` 在服务器常驻（权限 600，**不随代码覆盖**）。
远端目录 `/opt/moto-map/`，推送 `src/`、`public/` 与根配置文件：

```bash
# 1. 推送代码（保留远端 .env，勿覆盖）
scp -P 2222 -i <pem> -r src public Dockerfile docker-compose.yml \
    .dockerignore .env.example deploy.sh README.md root@localhost:/opt/moto-map/

# 2. 远端构建启动
ssh -p 2222 -i <pem> root@localhost 'cd /opt/moto-map && docker compose up -d --build'
```

部署验证：
- `curl 127.0.0.1:9000/api/stats` → `{"total":108,...}`
- `curl 127.0.0.1:9000/api/zones` → 8 个限行区（含真实边界 polygon）
- 服务端源码（如 `src/server.js`、`src/db.js`）**不对外暴露**（请求返回 404，因静态根仅为 `public/`）；路径穿越被拦截（返回 403）

---

## 七、数据校验工具

```bash
AMAP_WEB_KEY=xxx node scripts/validate_spots_v3.js   # 高德 POI 校验 108 个去处
node scripts/apply_corrections.js                     # 把 scripts/corrections.json 回写进源数据
```

`scripts/corrections.json`：107 条 verified（已校正为官方坐标）+ 1 条 keep_original（张家港·香山）。

---

## 八、已知限制 / 待办

- 高德驾车路由无「避开大货车 / 国道 / 偏好风景」参数，`strategy=7` 走省道县道间接达成。
- 部分 POI 被标「暂停开放」，疑为历史批量标记，出发前 App 复核。
- 前端 JS Key 属必然暴露凭据，安全性依赖高德控制台域名白名单。
- **外网访问前需用户控制台操作**：①阿里云安全组放行 TCP 9000；②高德 JS Key 白名单加服务器公网 IP。
- 收藏 / 打卡目前为全局单用户（无多账号），`AUTH_TOKEN` 即唯一写权限。
- 限行区边界为**真实行政区轮廓**近似，非逐条道路红线；范围按对应行政区（如苏州=姑苏区、杭州=上城+拱墅+西湖）划定，精确限行以当地交警公告为准。

---

## 九、关键维护信息（速查）

- 仓库：`github.com/yaojieicloud/ai_map`（public，main），本地工作副本 `C:\Users\Yaojie\Documents\GitHub\ai_map`
- 线上：`http://<ECS公网IP>:9000/`（根路径直达）
- ECS 接入：`localhost:2222` SSH 隧道 + `openclaw.pem`，登录用户 `root`
- 容器：`motorcycle-map:latest` → 容器 `moto` → 端口 9000 → 数据库卷 `moto-data`
- 更完整的服务器 / 部署 / 运维约定见 `~/.workbuddy/MEMORY.md` 的「ai_map 项目」章节
