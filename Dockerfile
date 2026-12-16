FROM docker.io/library/node:22-slim AS client-dev
WORKDIR /app/client
COPY client/package.json client/package-lock.json ./
RUN npm ci
COPY client/ ./
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]

FROM client-dev AS client-build
RUN npm run build

FROM docker.io/library/python:3.14-slim AS server-dev
WORKDIR /app/server
COPY server/requirements.txt server/requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt
CMD ["uvicorn", "connect4.api.routes:app", "--reload", "--host", "0.0.0.0"]

FROM docker.io/library/python:3.14-slim
WORKDIR /app
COPY server/requirements.txt server/
RUN pip install --no-cache-dir -r server/requirements.txt
COPY server/connect4 server/connect4
COPY server/positions server/positions
COPY --from=client-build /app/client/dist client/dist
WORKDIR /app/server
CMD ["sh", "-c", "exec uvicorn connect4.api.routes:app --host 0.0.0.0 --port ${PORT:-8000}"]
