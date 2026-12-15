# Proposal

## Why

La actividad del primer parcial de Introducción a la IA (UNET, Equipo 03) pide un agente que juegue Conecta cuatro con búsqueda en árboles (Minimax y poda alfa-beta), una web para probarlo y un experimento con métricas. Entrega: 2026-12-12 por la noche.

## What Changes

- Motor del juego en Python puro: tablero 6×7, reglas, gravedad, victoria y empate.
- Tres agentes: aleatorio, Minimax limitado y Minimax con poda alfa-beta, con contadores de nodos, podas y tiempo.
- Heurística: ventanas de cuatro, amenazas jugables, control del centro.
- Experimentos: 4 posiciones de prueba y 10 partidas contra el aleatorio, con salida en CSV.
- API con FastAPI y web aparte (Vite + React + Tailwind) para jugar humano contra IA.
- README con reglas, instalación, resultados y registro de uso de IA.

## Capabilities

### New Capabilities
- `game-engine`: estado del tablero, acciones legales, gravedad, detección de victoria y empate.
- `search-agents`: agente aleatorio, Minimax y alfa-beta, heurística y métricas de búsqueda.
- `experiments`: posiciones de prueba, comparación MM vs AB, partidas contra el aleatorio y CSV.
- `web-interface`: API FastAPI y tablero web interactivo con selector de agente y profundidad.

### Modified Capabilities

## Impact

- Carpetas nuevas: `backend/` (motor, agentes, API, pruebas), `frontend/` (web), `experimentos/` (posiciones y CSV).
- Dependencias nuevas, solo las necesarias: FastAPI y uvicorn, pytest (backend); Vite, React y Tailwind (frontend). El motor y los agentes no tienen dependencias.
