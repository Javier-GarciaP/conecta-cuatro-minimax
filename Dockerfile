# 1) compila la web
FROM docker.io/library/node:22-slim AS web
WORKDIR /web
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# 2) la API sirve la web compilada
FROM docker.io/library/python:3.14-slim
WORKDIR /app
COPY backend/requirements.txt backend/
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend/connect4 backend/connect4
COPY experimentos/posiciones experimentos/posiciones
COPY --from=web /web/dist frontend/dist
WORKDIR /app/backend
CMD ["sh", "-c", "exec uvicorn connect4.api:app --host 0.0.0.0 --port ${PORT:-8000}"]
