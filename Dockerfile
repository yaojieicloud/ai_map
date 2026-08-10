# 西岑摩托车可骑地图 —— 容器化部署
# 仅依赖 Node 内置模块（node:sqlite），无需 npm install，镜像极小。
# Node >= 22 起 node:sqlite 无需 --experimental 标志；此处用 node:24-alpine。
FROM node:24-alpine

WORKDIR /app

# 服务入口 + 数据层 + 种子 + 地图页面。凭据一律运行时注入，不进镜像层。
# data/ 在运行时由数据库自动创建并挂 volume 持久化（见 docker-compose.yml）。
COPY server.js db.js index.html zone_seed.js seed_zones.js ./
COPY seed ./seed

# node:alpine 默认以 node 用户(uid 1000)运行，无法在 /app 下建 data/ 或写挂载卷。
# 本项目为单容器个人应用，按 ECS root 运维约定以 root 运行，避免卷权限问题。
USER root

EXPOSE 9000
ENV PORT=9000

# 必需运行时环境变量（缺任一项服务会拒绝启动）：
#   AMAP_WEB_KEY / AMAP_JS_KEY / AMAP_JS_SECURITY / AUTH_TOKEN
# 单容器运行示例：
#   docker run -d -p 9000:9000 -v moto-data:/app/data \
#     -e AMAP_WEB_KEY=xxx -e AMAP_JS_KEY=yyy -e AMAP_JS_SECURITY=zzz -e AUTH_TOKEN=zzz \
#     motorcycle-map:latest
CMD ["node", "server.js"]
