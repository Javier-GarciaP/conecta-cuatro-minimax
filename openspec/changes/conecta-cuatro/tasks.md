# Tasks

## 1. Motor del juego (game-engine)

- [x] 1.1 Tablero 6×7, gravedad y acciones legales, con tests
- [x] 1.2 Aplicar jugada sin mutar el estado original, con test de ramas hermanas
- [x] 1.3 Detección de victoria (horizontal, vertical, diagonales) y empate, con tests

## 2. Agentes (search-agents)

- [x] 2.1 Agente aleatorio con semilla y partida por consola
- [x] 2.2 Heurística: ventanas de cuatro, amenazas, centro
- [x] 2.3 Minimax con profundidad, terminal antes del corte, desempate y contador de nodos
- [x] 2.4 Alfa-beta con contador de podas, y test de equivalencia con Minimax

## 3. Experimentos (experiments)

- [x] 3.1 4 posiciones de prueba en JSON y los 5 casos unitarios
- [x] 3.2 Script de comparación MM vs AB y CSV de decisiones
- [x] 3.3 Script de 10 partidas por agente contra aleatorio y CSV de partidas
- [x] 3.4 Métrica particular: victorias inmediatas, bloqueos, profundidad 2 vs 3 y costo según columnas legales
- [x] 3.5 BFS hasta profundidad 2 y 3 en una posición controlada, comparado con Minimax

## 4. Web (web-interface)

- [x] 4.1 API FastAPI: endpoint de jugada y de comparación
- [x] 4.2 Frontend: tablero, turno, resultado y reinicio
- [x] 4.3 Selector de agente y profundidad, y panel de métricas
- [x] 4.4 Carga de posiciones JSON y comparación sin jugar

## 5. Entrega

- [x] 5.1 README: reglas, instalación, ejecución, posiciones, resultados, conclusiones
- [x] 5.2 Registro de IA con al menos dos decisiones técnicas propias
- [x] 5.3 Repo en GitHub y URL de la web
