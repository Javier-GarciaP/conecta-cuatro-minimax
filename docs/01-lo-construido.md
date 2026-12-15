# Lo construido

> Se actualiza al cerrar cada paso. Qué hicimos, por qué y qué concepto aprendimos.

## Entendimiento de la actividad (2026-12-12)
**Game AI Challenge – Conecta cuatro** (UNET, Intro a la IA, Equipo 03, 60 pts).

- **Juego**: tablero 6×7, X inicia, la ficha cae a la casilla libre más baja, gana quien junte 4 (horizontal, vertical o diagonal), empate si se llena.
- **Agentes**: aleatorio, Minimax limitado y Minimax con poda alfa-beta (sin LLM ni motor externo).
- **Heurística**: ventanas de 4, amenazas jugables, control del centro. Profundidades 2 y 3.
- **Web**: humano vs IA, selector de agente/profundidad, mostrar jugada, valor, nodos, tiempo y podas, cargar posiciones, comparar sin jugar.
- **Experimentos**: 4 posiciones de prueba, MM vs AB, 10 partidas vs aleatorio (5 por lado, con semilla). Métricas en CSV.
- **Entregables**: repo GitHub, URL web, README con registro de IA. Defensa oral individual.

## Código

### Paso 1: tablero y reglas (2026-12-12)
`backend/connect4/board.py`, tests en `backend/tests/test_board.py` (13, con pytest en `backend/.venv`).
- `Board.empty()`, `cell(row, col)`, `turn`: matriz 6×7 de tuplas, fila 0 arriba.
- `drop(col)`: la ficha cae a la casilla libre más baja y devuelve un tablero **nuevo** (inmutable, así las ramas de Minimax no se contaminan). Columna llena lanza `ValueError`.
- `legal_moves()`: columnas cuya casilla de arriba está libre.
- `winner()`: desde cada ficha revisa 4 casillas en 4 direcciones (horizontal, vertical y 2 diagonales). `is_draw()`: tablero lleno sin ganador.
- Los tests se escribieron antes que el código y se vio cada uno fallar.

### Paso 2: agente aleatorio (2026-12-12)
`backend/connect4/agents/random_agent.py`, tests en `backend/tests/test_random_agent.py` (5), partida en `backend/play_console.py`.
- `RandomAgent(seed).choose(board)`: elige una columna de `legal_moves()`. Usa su propio `random.Random(seed)`: misma semilla, mismas jugadas (el PDF exige semillas registradas).
- `python play_console.py [semilla]` juega aleatorio contra aleatorio y muestra el tablero final.

### Paso 3a: heurística (2026-12-12)
`backend/connect4/heuristic.py`, tests en `backend/tests/test_heuristic.py` (6). `tests/helpers.py` guarda `board_from` (tablero desde texto), compartido por los tests.
- `evaluate(board)`: nota desde MAX = X (positiva favorece a X, negativa a O).
- Ventanas de 4: con fichas de ambos = 0; 2 fichas = 10; 3 fichas = 100 si la casilla vacía se puede jugar ya, 40 si necesita soporte.
- Centro: +3 por ficha en la columna 3.
- No decide terminales: eso lo hará Minimax (victoria/derrota con un valor mucho mayor que cualquier nota).

### Paso 3b: Minimax (2026-12-12)
`backend/connect4/agents/minimax.py`, tests en `backend/tests/test_minimax.py` (7).
- `MinimaxAgent(depth).decide(board)` devuelve `Decision(column, value, nodes, pruned, time_ms)`; `choose(board)` devuelve solo la columna.
- Perspectiva fija MAX = X: si toca X maximiza, si toca O minimiza.
- Terminal antes del corte: victoria `±(1 000 000 + profundidad restante)` (se prefiere ganar antes), empate 0; a profundidad 0 usa `evaluate`.
- Nodos: cada llamada recursiva cuenta 1, raíz incluida (profundidad 2 en tablero vacío = 57).
- Orden de jugadas 3,2,4,1,5,0,6 y comparación estricta: ante empate se queda la primera (desempate determinista).

### Paso 4: alfa-beta (2026-12-12)
`backend/connect4/agents/alphabeta.py`, tests en `backend/tests/test_alphabeta.py` (15 con parametrización).
- `AlphaBetaAgent(depth)` hereda de `MinimaxAgent` y solo cambia `_search`: lleva una ventana `(alpha, beta)` y corta (`pruned += 1`) cuando `alpha >= beta`.
- Mismo orden de jugadas y comparación estricta que Minimax: valor y jugada idénticos, menos nodos.
- Refactor en Minimax: `_leaf_value` (terminal/corte) compartido y `pruned` en `Decision`.

### Paso 5a: posiciones de prueba (2026-12-12)
`experimentos/posiciones/*.json` (inicial, tactica, terminal, limite), cargador `backend/connect4/positions.py`, tests en `test_positions.py` y `test_tactics.py`.
- JSON: `id`, `descripcion`, `turno`, `tablero` (6 textos, fila de arriba primero), `esperado` (`jugada` o `resultado`). Lo observado va a los CSV.
- `load_position(path)` valida forma 6×7, gravedad (sin fichas flotantes) y que las fichas coincidan con el turno; si no, `ValueError`. Servirá también para la web.
- Los 5 casos unitarios del PDF están cubiertos: columna llena y tablero lleno (`test_board`), bloqueo y victoria propia con amenaza rival (`test_minimax`), diagonal con soporte (`test_tactics`).

### Paso 5b: comparación MM vs AB (2026-12-12)
`backend/connect4/experiments.py` (`measure`, `compare_decisions`, `write_csv`), script `experimentos/comparar.py`, tests en `test_experiments.py` (5). Salida: `experimentos/resultados/decisiones.csv`.
- 4 posiciones × profundidades 2 y 3 × 2 agentes = 16 filas. Tiempo = mediana de 3 ejecuciones. `reduccion_pct` = 100 × (1 − N_AB / N_MM), solo en filas de alfa-beta.
- Resultados: alfa-beta da la misma jugada y valor que Minimax en todas. Reducción 63,2 % (prof. 2) y 79,5 % / 87,2 % (prof. 3) en inicial y táctica; 0 % en `limite` (una sola jugada legal, 3 nodos) y `terminal` (1 nodo).
- `load_all(carpeta)` en `positions.py` carga todas las posiciones.
- Ejecutar: `backend/.venv/bin/python experimentos/comparar.py`.

### Paso 5c: partidas contra el aleatorio (2026-12-12)
`play_game`, `run_games` y `summarize` en `backend/connect4/experiments.py`, script `experimentos/partidas.py`, tests en `test_games.py` (7). Salida: `experimentos/resultados/partidas.csv`.
- Cada agente de búsqueda (Minimax y alfa-beta, profundidad 3) juega 10 partidas contra `RandomAgent`: 5 como X (semillas 1 a 5) y 5 como O (semillas 6 a 10). Las mismas semillas para los dos agentes.
- Resultado desde el punto de vista del agente: `victoria`, `empate` o `derrota` (tablero lleno = empate).
- Resultado real: ambos agentes ganaron 10 de 10 (100 % / 0 % / 0 %).
- Ejecutar: `backend/.venv/bin/python experimentos/partidas.py`.

### Paso 5d: métrica particular (2026-12-14)
`backend/connect4/tactics.py`, script `experimentos/tactica.py`, tests en `test_tactical_metric.py` (6). Salidas: `resultados/tactica.csv` y `resultados/columnas.csv`.
- 100 posiciones con victoria inmediata y 100 con una sola amenaza rival que sí se puede bloquear, sacadas de partidas aleatorias (semilla 1).
- Minimax y alfa-beta (prof. 2 y 3): 100 % de victorias y bloqueos. Aleatorio (línea base): 23 % y 18 %.
- Nodos y tiempo según columnas legales (1 a 7): con 7 columnas y prof. 3, 400 nodos (MM) contra 82 (AB); con 1 columna, 2 y 2 (sin nada que podar).
- Limitación: se excluyen los bloqueos inútiles (si bloquear deja ganar al rival encima, la partida está perdida).

### Paso 6a: API (2026-12-14)
`backend/connect4/api.py`, tests en `test_api.py` (13). Dependencias en `backend/requirements.txt` y `requirements-dev.txt`.
- Sin estado: cada petición trae `tablero` y `turno`. Las reglas viven solo en Python.
- `POST /api/state` valida un tablero y aplica la jugada humana. `POST /api/move` juega la IA y devuelve métricas y el nuevo estado. `POST /api/compare` corre MM y AB. `GET /api/positions` lista los casos.
- Tableros imposibles, columna ilegal o partida terminada: error 400 con mensaje. `build_board` (en `positions.py`) valida igual que las posiciones guardadas.
- Profundidad 1 a 6, o `"completa"` solo con 12 casillas libres o menos.
- Ejecutar desde `backend/`: `.venv/bin/uvicorn connect4.api:app --reload`.

### Paso 6b: web (2026-12-14)
`frontend/` (Vite + React + Tailwind), todo en `src/features/game/`: `api/` (peticiones y `parsePosition`), `hooks/useGame.js` (flujo de la partida), `components/` (`Game`, `Board`, `Controls`, `Metrics`).
- La web no calcula reglas: pide todo a la API.
- Humano vs IA (como X u O), reinicio, selector de agente y profundidad, métricas, posiciones guardadas o JSON propio, comparación MM vs AB.
- Cada reinicio o carga sube un número de versión, así una respuesta atrasada de la IA se descarta.
- FastAPI sirve `frontend/dist` si existe: una sola URL para todo.
- Probar: `cd frontend && npm run build`, luego `cd ../backend && .venv/bin/uvicorn connect4.api:app` y abrir http://127.0.0.1:8000. `npm test` corre 3 tests de `parsePosition` (con `node --test`, sin dependencias).

### Paso 7: BFS, README y despliegue (2026-12-15)
`backend/connect4/bfs.py`, `experimentos/bfs.py`, tests en `test_bfs.py` (3): BFS visita los mismos nodos que Minimax sin poda (57 y 358 en la posición táctica).
- `README.md` con reglas, ejecución, posiciones, resultados, conclusiones, limitaciones y registro de IA.
- `Dockerfile` de dos etapas (Node compila la web, Python la sirve) para Render.
- `.gitignore` excluye `documentos/` (material de la materia).

### Paso 8: mejora visual (2026-12-15)
Spec `openspec/changes/ui-juego/`. Sin dependencias nuevas; las imágenes son SVG propios.
- `Board.winning_cells()` y campo `ganadoras` en la API (4 tests).
- Componentes: `Board` (tablero de madera, ficha flotante, caída, línea ganadora), `Piece`, `Avatar`, `Players` (panel VS), `Choice` (radios nativos con imagen, usables con teclado), `Settings`, `Positions` (miniaturas y carga de JSON), `Metrics`.
- `Controls.jsx` se eliminó (lo reemplazan `Settings` y `Positions`).

### Paso 9: distribución y tipografía (2026-12-15)
- Tres zonas en pantalla ancha (opciones, juego, análisis); en móvil: juego, opciones, análisis.
- Marcador VS encima del tablero; el borde de turno existe siempre y las tablas muestran «—» sin datos, así nada salta.
- El tamaño del tablero depende del alto de la ventana. Fuentes Fredoka y Nunito desde Google Fonts (con fuente del sistema de respaldo).

## Conceptos aprendidos
_Se irán enlazando aquí (minimax, alfa-beta, heurística)._
