# ai_map Python 版：多阶段构建（前端 build → 后端托管），单容器。
# 构建上下文为仓库根目录：docker build -f backend/Dockerfile .

# ---------- Stage 1: 前端构建 ----------
FROM node:22-alpine AS fe
WORKDIR /frontend
COPY frontend/package.json frontend/package-lock.json* ./
RUN npm install
COPY frontend/ ./
# vite outDir=../backend/static → 产物落在 /backend/static
RUN npm run build

# ---------- Stage 2: 后端运行 ----------
FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/app ./app
COPY backend/seed ./seed
COPY --from=fe /backend/static ./static
EXPOSE 9000
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "9000"]
