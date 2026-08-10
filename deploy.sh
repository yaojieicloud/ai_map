#!/usr/bin/env bash
# 在 ECS（已装 Docker）上执行：构建并启动摩托车地图服务
# 前提：当前目录下已有 server.js / index.html / Dockerfile / docker-compose.yml / .env
set -e
cd "$(dirname "$0")"

if [ ! -f .env ]; then
  echo "[错误] 未找到 .env 文件。请先执行： cp .env.example .env  并填入高德凭据。"
  exit 1
fi

docker compose up -d --build

PORT=$(grep -E '^PORT=' .env | cut -d= -f2 | tr -d '[:space:]')
PORT=${PORT:-9000}
echo "部署完成。容器内自检中..."
sleep 2
curl -s -o /dev/null -w "本机自检 status=%{http_code}\n" "http://127.0.0.1:${PORT}/" || true
echo "外网访问: http://<ECS公网IP>:${PORT}/   （需确保安全组已放行该端口）"
