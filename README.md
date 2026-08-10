# 西岑 250km 摩托车可骑地图

以上海青浦西岑为圆心、250km 为半径的摩托车骑行地图，标注江苏/浙江/安徽沿江、沿湖、沿河的 108 个去处，并叠加上海外牌摩托禁行区与长三角城市限摩区，支持避开高速与高架的路线规划。

## 功能

- **距离圈**：以西岑为圆心的 5 层距离参考圈
- **限行区可视化**：上海外牌禁行区（实心红）+ 7 个长三角城市限摩区（半透明红 + 虚线）
- **108 个去处**：其中 107 个坐标经高德 Web 服务 POI 接口校正，带官方地址
- **路线规划**：调用高德驾车接口 `strategy=7`（不走高架、不走高速），绿色线路绘制
- **高德导航深链**：一键跳转高德 App 继续导航
- **实时路况**开关

## 技术栈

- 前端：高德 JS API 2.0（AMapLoader 异步加载）
- 后端：Node.js 原生 `http` 模块，零外部依赖，无需 `npm install`
- 部署：Docker（node:20-alpine）+ docker compose

## 凭据配置

本项目需要 3 个高德凭据，**全部通过环境变量注入，源码不含任何明文 Key**。

在[高德开放平台](https://console.amap.com/dev/key/app)申请后：

```bash
cp .env.example .env
# 编辑 .env 填入真实值
```

| 变量 | 类型 | 说明 |
|---|---|---|
| `AMAP_WEB_KEY` | Web 服务 | 服务端调用路线规划，不下发浏览器 |
| `AMAP_JS_KEY` | Web端(JS API) | 由 server.js 注入前端，**需配安全域名白名单** |
| `AMAP_JS_SECURITY` | 安全密钥 | 与 JS Key 配对的 securityJsCode |
| `PORT` | — | 服务端口，默认 9000 |

`server.js` 启动时校验这三项，缺任一项直接退出并提示。

## 本地开发

```bash
cp .env.example .env   # 填入凭据
node server.js
```

打开 <http://localhost:9000/>

**注意**：必须通过 `http://localhost` 访问，直接双击用 `file://` 打开会触发高德安全源限制导致底图加载失败。

## 容器部署

```bash
cp .env.example .env   # 填入凭据
./deploy.sh
# 或： docker compose up -d --build
```

## 数据校验工具

```bash
# 用高德 POI 接口校验 108 个去处的存在性与坐标
AMAP_WEB_KEY=xxx node validate_spots_v3.js

# 把校验结果 corrections.json 回写到 index.html
node apply_corrections.js
```

`corrections.json` 为校验报告：107 条 verified（已校正为官方坐标），1 条 keep_original（张家港·香山，保留原坐标）。

## 已知限制

- 高德驾车路由无「避开大货车 / 避开国道 / 偏好风景路段」参数，`strategy=7` 走省道县道间接达成目的
- 部分 POI 被高德标记为「暂停开放」，疑为历史批量标记，出发前建议在 App 内复核
- 前端 JS Key 属于必然暴露的凭据，安全性依赖高德控制台的域名白名单配置
