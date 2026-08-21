# 部署到 ECS（ai_map）

本项目部署在阿里云 ECS，`docker compose` 容器化运行。本文为可复用的部署手册。

> **v2.0（FastAPI + Vue3）已替换为默认主线**。旧 Node 版容器 `moto` 停止后保留、不删除；新容器 `ai-map-py` 复用同一端口 **9000**，**无需新开防火墙**。

## 关键信息

| 项 | 值 |
|---|---|
| ECS 公网 IP | `106.14.99.100` |
| SSH 用户 / 端口 | `root` / `22`（默认，无需 `-p`） |
| 私钥 | `C:/Users/Yaojie/Documents/openclaw.pem`（与 agent 同盘） |
| 远端目录 | `/opt/moto-map/`（compose 项目根） |
| **v2 容器名 / 端口** | `ai-map-py` → `0.0.0.0:9000`（FastAPI + 前端静态） |
| v1 容器（legacy） | `moto` → 已停止，保留不删 |
| 数据卷 | 命名卷 `moto-map_moto-data`（旧 moto 容器的 SQLite；v2 挂载复用，含 WAL 文件） |
| 站点地址 | http://106.14.99.100:9000 （安全组已放行 9000） |
| 登录口令 | 读远端 `/opt/moto-map/.env` 的 `AUTH_TOKEN`（与本地 `.env` 已统一） |

> 部署**直连 ECS 公网 22** 即可，不需要本地 SSH 隧道中转，也不需要用户电脑在线。

## 一键部署（v2）

```bash
# 1) 打包源码（排除 node_modules/构建产物/本地库/.env，避免误传与浪费带宽）
cd C:/Users/Yaojie/Documents/GitHub/ai_map
tar -czf /tmp/aimap_src.tgz \
  --exclude=node_modules --exclude=__pycache__ --exclude=.env \
  --exclude="backend/static" --exclude="backend/data" backend frontend

# 2) 上传并解包（先 rm -rf 旧源码再解包，防止已删除文件残留）
scp -i C:/Users/Yaojie/Documents/openclaw.pem -o StrictHostKeyChecking=no \
  /tmp/aimap_src.tgz root@106.14.99.100:/tmp/
ssh -i C:/Users/Yaojie/Documents/openclaw.pem -o StrictHostKeyChecking=no \
  root@106.14.99.100 'cd /opt/moto-map && rm -rf backend frontend && \
  tar -xzf /tmp/aimap_src.tgz'

# 3) 重建并起服（多阶段构建在镜像内 npm install + build，无需远端 node_modules）
#    数据卷为命名卷 moto-map_moto-data（旧 moto 容器数据库所在）。
ssh -i C:/Users/Yaojie/Documents/openclaw.pem -o StrictHostKeyChecking=no \
  root@106.14.99.100 'cd /opt/moto-map/backend && \
  DATA_DIR=moto-map_moto-data docker compose up -d --build'
```

> ⚠️ **不要用 `scp -r backend frontend`**：会在远端留下已删除的旧文件（曾导致旧代码残留）。必须先 `rm -rf` 再解包。
> ⚠️ `DATA_DIR` 必须是命名卷 `moto-map_moto-data`（compose 已声明 external），不是主机路径；compose 的 `env_file` 为 `../.env`（相对 backend/ 目录，远端 `.env` 常驻、不随代码覆盖）。

## 首次部署 / LLM 变量

远端 `.env` 已含 6 个 `LLM_*`（主 `qwen3.7-plus` / 兜 `deepseek-v4-flash`），v2 的 pydantic-settings **按变量名自动映射（不区分大小写）**，无需改名。若缺失，去重后追加：

```bash
ssh -i C:/Users/Yaojie/Documents/openclaw.pem root@106.14.99.100 'cd /opt/moto-map
grep -q "LLM_BASE_URL" .env || cat >> .env <<EOF

LLM_BASE_URL=https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1
LLM_API_KEY=<主用key>
LLM_MODEL=qwen3.7-plus
LLM_FALLBACK_BASE_URL=https://api.deepseek.com
LLM_FALLBACK_API_KEY=<兜底key>
LLM_FALLBACK_MODEL=deepseek-v4-flash
EOF
cd backend && DATA_DIR=/opt/moto-map/data docker compose up -d --build'
```

> 不要覆盖远端 `.env`，否则会丢失 `AUTH_TOKEN`。

## 验证（在 ECS 本机 curl）

```bash
ssh -i C:/Users/Yaojie/Documents/openclaw.pem root@106.14.99.100 'cd /tmp
CJ=/tmp/cj.txt
TOKEN=$(grep ^AUTH_TOKEN= /opt/moto-map/.env | cut -d= -f2)
curl -s -c $CJ -X POST http://localhost:9000/api/login -H "Content-Type: application/json" \
  -d "{\"token\":\"$TOKEN\"}"
curl -s -b $CJ http://localhost:9000/api/spots/stats        # {"total":108,...}
curl -s -b $CJ http://localhost:9000/api/zones | head -c 200
curl -s -b $CJ -G --data-urlencode "keywords=观潮胜地公园" \
  http://localhost:9000/api/places/suggest | head -c 200    # 联想接口（v2.1）
curl -s http://localhost:9000/api/config                    # 高德 JS Key（无需登录）
curl -s -b $CJ -X POST http://localhost:9000/api/plan -H "Content-Type: application/json" \
  -d "{\"mode\":\"时间优先\",\"origin\":{\"name\":\"西岑\",\"lng\":120.9175,\"lat\":31.0295},\"destination\":{\"name\":\"东山\",\"lng\":120.4203,\"lat\":31.2757}}" | head -c 300'
```

## 回滚（如需退回 v1 Node 版）

```bash
ssh -i C:/Users/Yaojie/Documents/openclaw.pem root@106.14.99.100 \
  'cd /opt/moto-map && docker compose stop ai-map-py && docker compose up -d moto'
```

## 常见问题

- **改了代码不生效**：只 `up -d` 没带 `--build`。务必 `up -d --build`（多阶段会重新 build 前端）。
- **首页打开是旧版**：v2 前端为 hash 路由 + 构建产物带指纹文件名，普通刷新即可；异常时硬刷新 `Ctrl+Shift+R`。
- **登录 401**：口令错。正确 key 读远端 `.env` 的 `AUTH_TOKEN`。
- **启动报 NOT NULL constraint / plan_jobs**：v2 修复了建任务 INSERT 缺列问题（显式写 `result/error/created_at/updated_at`），确保部署的是最新代码。
- **数据没带上**：检查 `DATA_DIR=moto-map_moto-data` 是否传入；启动日志会打印「限行区同步」计数（当前 9 个区）即表示库内数据正常。
- **中文关键字 curl 报 Invalid HTTP request**：uvicorn 拒绝未编码中文，须 `--data-urlencode`（见上方验证段）。
- 本地调试：`cd backend && PYTHONPATH=. python3 -m uvicorn app.main:app --port 9000`。
