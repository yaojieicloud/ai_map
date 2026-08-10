# 西岑摩托车可骑地图 —— 容器化部署
# 仅依赖 Node 内置模块，无需 npm install，镜像极小。
FROM node:20-alpine

WORKDIR /app

# 只需两个文件：服务入口 + 地图页面。凭据一律运行时注入，不进镜像层。
COPY server.js index.html ./

EXPOSE 9000
ENV PORT=9000

# 必需运行时环境变量（缺任一项服务会拒绝启动）：
#   AMAP_WEB_KEY / AMAP_JS_KEY / AMAP_JS_SECURITY
# 单容器运行示例：
#   docker run -d -p 9000:9000 \
#     -e AMAP_WEB_KEY=xxx -e AMAP_JS_KEY=yyy -e AMAP_JS_SECURITY=zzz \
#     motorcycle-map:latest
CMD ["node", "server.js"]
