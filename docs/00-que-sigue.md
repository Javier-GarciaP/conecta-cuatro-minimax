# Qué sigue y en qué quedamos

> Se actualiza al cerrar cada paso. Última actualización: 2026-12-15.

## En qué quedamos
- Revisamos el PDF `documentos/Equipo_03_Conecta_cuatro_Game_AI_60pts.pdf` y entendimos la actividad (ver [[01-lo-construido]]).
- Stack elegido: **IA en Python + web aparte**.
- Entrega: **2026-12-15 a medianoche como máximo**.
- Paso 1 hecho: tablero y reglas (`backend/connect4/board.py`).
- Paso 2 hecho: agente aleatorio y partida por consola.
- Paso 3 hecho: heurística y Minimax.
- Paso 4 hecho: alfa-beta.
- Paso 5 hecho: experimentos completos (4 posiciones, `decisiones.csv`, `partidas.csv`, `tactica.csv`, `columnas.csv`). 82 tests.
- Web hecha (4.1 a 4.4): API FastAPI + frontend React. 95 tests de Python y 3 de JavaScript en verde.

## Qué sigue
1. [x] Nota del proyecto guardada en el cerebro.
2. [x] Backend de la web: FastAPI.
3. [x] Spec aprobada (`openspec/changes/conecta-cuatro/`).
4. [x] Paso 1: tablero y reglas + tests (tareas 1.1 a 1.3).
5. [x] Paso 2: agente aleatorio + partida por consola (tarea 2.1).
6. [x] Heurística (tarea 2.2).
7. [x] Minimax con contador de nodos (tarea 2.3).
8. [x] Alfa-beta con contador de podas y test de equivalencia (tarea 2.4).
9. [x] 3.1 posiciones JSON y casos unitarios.
10. [x] 3.2 comparación MM vs AB y `decisiones.csv`.
11. [x] 3.3 10 partidas por agente contra el aleatorio y `partidas.csv`.
12. [x] 3.4 métrica particular.
13. [x] 4.1 API FastAPI.
14. [x] 4.2 a 4.4 frontend.
15. [x] BFS comparado con Minimax (3.5), README y registro de IA (5.1, 5.2).
16. [x] 5.3: repo público y web en https://conecta-cuatro-minimax.onrender.com
17. [ ] Completar en el README los **integrantes** (feature/* → dev → main).
20. [ ] **Estudiar y practicar la defensa.** Repasar en este orden:
    - Reglas y representación del estado (`backend/connect4/board.py`): por qué el tablero es inmutable.
    - Minimax (`agents/minimax.py`): MAX/MIN, terminal antes del corte, ganar antes, desempate.
    - Alfa-beta (`agents/alphabeta.py`): qué son alfa y beta y cuándo se corta.
    - Heurística (`heuristic.py`): ventanas de 4, jugable contra con soporte, centro.
    - Métricas y resultados (CSV y README), limitaciones y BFS contra Minimax.
    - Predecir: qué jugada elige cada posición de prueba y por qué.
18. [x] Repo público creado: https://github.com/Javier-GarciaP/conecta-cuatro-minimax
19. [x] Mejora visual (`openspec/changes/ui-juego/`), fusionada a `dev` y `main`.

## Pasos de construcción
1. Tablero y reglas + tests
2. Agente aleatorio + partida por consola
3. Minimax + heurística + tests
4. Alfa-beta + comparación de nodos
5. Experimentos y CSV
6. API + web
7. README, registro de IA y despliegue

## Planes por fecha
- [[planes/2026-12-14]] (actual, entrega el 15 a medianoche)
- [[planes/2026-12-12]]
