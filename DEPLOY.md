# 部署到 ECS（ai_map）

本项目部署在阿里云 ECS，`docker compose` 容器化运行。本文为可复用的部署手册。

## 关键信息

| 项 | 值 |
|---|---|
| ECS 公网 IP | `106.14.99.100` |
| SSH 用户 / 端口 | `root` / `22`（默认，无需 `-p`） |
| 私钥 | `C:/Users/Yaojie/Documents/openclaw.pem`（与 agent 同盘） |
| 远端目录 | `/opt/moto-map/`（compose 项目根） |
| 容器名 / 端口 | `moto` → `0.0.0.0:9000` |
| 站点地址 | http://106.14.99.100:9000 （需安全组放行 9000） |
| 登录口令 | 读远端 `/opt/moto-map/.env` 的 `AUTH_TOKEN`（与本地 `.env` 已统一） |

> 部署**直连 ECS 公网 22** 即可，不需要本地 SSH 隧道中转，也不需要用户电脑在线。

## 一键部署

```bash
# 1) 同步代码（注意：绝不包含本地 .env，避免覆盖远端配置）
#    整目录同步用 -r（保留 src/ public/ 结构）；单文件同步务必写全目标路径，否则会拍平到根目录！
#    正确：scp ... src/server.js root@...:/opt/moto-map/src/server.js
#    错误：scp ... src/server.js root@...:/opt/moto-map/   ← 会变成 /opt/moto-map/server.js，build 读不到
scp -i C:/Users/Yaojie/Documents/openclaw.pem -o StrictHostKeyChecking=no -r \
  src public Dockerfile docker-compose.yml .dockerignore .env.example deploy.sh README.md docs \
  root@106.14.99.100:/opt/moto-map/

# 2) 重建并起服
#    docker-compose 在 build 阶段 COPY src/，改 server.js 必须 --build 才生效
ssh -i C:/Users/Yaojie/Documents/openclaw.pem -o StrictHostKeyChecking=no \
  root@106.14.99.100 'cd /opt/moto-map && docker compose up -d --build'
```

若只改了 `src/server.js`，可只传单文件加速：

```bash
scp -i C:/Users/Yaojie/Documents/openclaw.pem -o StrictHostKeyChecking=no \
  src/server.js root@106.14.99.100:/opt/moto-map/src/server.js
```

## 首次部署 / LLM 变量补齐

远端 `.env` 已含 6 个 `LLM_*`（主 `qwen3.7-plus` / 兜 `deepseek-v4-flash`）。若缺失，去重后追加：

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
docker compose up -d --build'
```

> 不要覆盖远端 `.env`，否则会丢失 `AUTH_TOKEN`。

## 验证（在 ECS 本机 curl）

```bash
ssh -i C:/Users/Yaojie/Documents/openclaw.pem root@106.14.99.100 'cd /opt/moto-map
CJ=/tmp/cj.txt
curl -s -c $CJ -X POST http://localhost:9000/api/login -H "Content-Type: application/json" \
  -d "{\"token\":\"'$(ssh -i C:/Users/Yaojie/Documents/openclaw.pem root@106.14.99.100 "grep ^AUTH_TOKEN= /opt/moto-map/.env | cut -d= -f2")'\"}"
curl -s -b $CJ http://localhost:9000/api/stats
curl -s -b $CJ "http://localhost:9000/api/zones" | head -c 200
curl -s -b $CJ -X POST http://localhost:9000/api/plan -H "Content-Type: application/json" \
  -d "{\"mode\":\"风景优先\",\"end\":{\"lng\":120.95,\"lat\":30.88}}" | head -c 300'
```

> 服务器**未实现 HEAD 方法**，`curl -I` 拿不到响应头；看响应头用 `curl -s -D - -o /dev/null http://localhost:9000/`。

## 常见问题

- **改了 server.js 不生效**：只 `up -d` 没带 `--build`，容器用的是旧镜像。务必 `up -d --build`。
- **首页卡在旧版 / 看不到新功能**：已加 `Cache-Control: no-cache`（commit `f46e27d`），普通刷新即可；若仍异常用硬刷新 `Ctrl+Shift+R`。
- **登录 401**：用错了口令。正确 key 读远端 `.env` 的 `AUTH_TOKEN`，不是本地旧值。
- 本地调试可 `node src/server.js`（需 Node ≥ 22，`node:sqlite`）。
