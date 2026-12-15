# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Academic project (UNET, Game AI Challenge): Connect Four with Minimax and alpha-beta agents, a React web UI and comparison experiments. The README, UI text, API fields and CSVs are in Spanish; keep that language for user facing strings and domain names (`tablero`, `turno`, `columna`, `profundidad`).

## Commands

Backend (Python 3.11+, run from `backend/`):
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
.venv/bin/pytest -q                                   # all tests
.venv/bin/pytest tests/test_alphabeta.py -q           # one file
.venv/bin/pytest tests/test_api.py -k name -q         # one test
.venv/bin/uvicorn connect4.api:app --reload           # API on :8000, also serves frontend/dist
```

Frontend (Node 22, run from `frontend/`):
```bash
npm ci
npm run build    # output frontend/dist, served by the API
npm run dev      # Vite on :5173, proxies /api to 127.0.0.1:8000 (API must be running)
npm test         # node --test "src/**/*.test.js" (only pure logic such as position parsing)
```

Experiments (run from the repo root, they write CSVs to `experimentos/resultados/`):
```bash
backend/.venv/bin/python experimentos/{comparar,partidas,tactica,bfs}.py
backend/.venv/bin/python backend/play_console.py 5
```

Docker: multi stage build, builds the frontend then serves everything with uvicorn on `$PORT`.

There is no linter configured.

## Architecture

**Backend** (`backend/connect4/`) is the whole game engine; the frontend never computes rules.
- `board.py`: immutable board (tuples, 6x7) plus turn. Every move returns a new `Board`, so sibling branches never share state. Columns are 0 to 6 everywhere (API, positions, CSVs).
- `heuristic.py`: evaluation always from `X`'s perspective (positive favors `X`). Wins score `±(1_000_000 + remaining depth)`.
- `agents/`: `RandomAgent`, `MinimaxAgent`, `AlphaBetaAgent`, each returning a `Decision` (column, value, nodes, prunes, time). Minimax and alpha-beta must stay equivalent: same evaluation, same move order (3, 2, 4, 1, 5, 0, 6) and tie break (first best wins); tests assert identical move and value. Terminal check happens before the depth cutoff.
- `bfs.py`, `tactics.py`, `experiments.py`, `positions.py`: support for the experiments (level node counts, immediate win and block cases, Minimax vs alpha-beta comparison, loading/validating JSON positions).
- `api.py`: stateless FastAPI; every request carries the full board and turn. `ValueError` maps to HTTP 400. Depth is capped by `MAX_DEPTH` (6), and the `"completa"` depth is only allowed with 12 or fewer empty cells. Also mounts the built frontend as static files.

**Frontend** (`frontend/src/`, React 19, Vite, Tailwind 4): feature folder `features/game/` with `api/` (fetch wrappers, position parsing), `hooks/useGame.js` (game state and turn flow) and `components/`. It only calls the API.

**Experiments** (`experimentos/`): scripts import `connect4` from `backend/`; `posiciones/*.json` are the test positions (also loaded by the API and copied into the Docker image).

`openspec/` holds the project spec and change tasks (OpenSpec workflow); `docs/` has README images.
