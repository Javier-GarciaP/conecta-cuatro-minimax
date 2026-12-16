# Conecta cuatro contra la IA

Game AI Challenge · Introducción a la Inteligencia Artificial · UNET · **Equipo 03**

**Integrantes:** Javier Chacon, José García, Mariangela Raguá y Kevin Orduz
**Web:** https://conecta-cuatro-minimax.onrender.com (plan gratuito: si estuvo inactiva, la primera carga puede tardar cerca de un minuto)

Agente que juega Conecta cuatro con **Minimax** y **Minimax con poda alfa-beta**, una web para jugar contra él y los experimentos que comparan ambos. No usa motores externos ni modelos de lenguaje para decidir jugadas.

## Reglas
- Tablero de 6 filas × 7 columnas. Empieza `X`.
- Se elige una columna no llena y la ficha cae a la casilla libre más baja.
- Gana quien junte cuatro o más en horizontal, vertical o diagonal.
- Empate si el tablero se llena sin ganador.

Las columnas se numeran de 0 a 6 en la web, la API, las posiciones y los CSV.

## Cómo se juega
Juegas contra la IA haciendo clic en una columna. La interfaz está en inglés:

- **Izquierda:** rival (`Random`, `Minimax` o `Alpha-beta`), profundidad de búsqueda (1 a 6, o `Full` con 12 casillas libres o menos), tu ficha y las posiciones de prueba, que se cargan por su miniatura o desde un JSON.
- **Centro:** quién juega, de quién es el turno, el resultado y el tablero. Al ganar se resaltan las cuatro fichas en línea.
- **Derecha:** la última decisión de la IA (columna, valor, nodos, podas y tiempo) y la comparación de Minimax contra alfa-beta en el tablero actual, sin jugar la partida.

El **valor** siempre se mide desde `X`: positivo favorece a `X` y negativo a `O`. Un valor de `±(1 000 000 + n)` indica una victoria forzada; `n` es la profundidad que le quedaba a la búsqueda al encontrarla.

## Instalación y ejecución
Solo hace falta [Docker](https://docs.docker.com/get-docker/) con Docker Compose.

```bash
git clone https://github.com/Javier-GarciaP/conecta-cuatro-minimax.git
cd conecta-cuatro-minimax
docker compose up --build
```

| Qué | Dirección |
|---|---|
| Web (recarga en vivo) | http://localhost:5173 |
| API | http://localhost:8000 |
| Documentación de la API (Swagger) | http://localhost:8000/docs |

Los cambios en `client/src` y `server/` se ven al guardar. Si cambian `package.json` o `requirements*.txt`, hay que volver a ejecutar `docker compose up --build`.

En Linux, si tu usuario no tiene el UID 1000 (`id -u`), arranca con `UID=$(id -u) GID=$(id -g) docker compose up --build` para que los archivos generados queden a tu nombre.

### Pruebas y experimentos
Con el proyecto levantado:

```bash
docker compose exec server pytest -q                       # motor, agentes, experimentos y API
docker compose exec client npm test                        # lectura de posiciones JSON
docker compose exec client npm run lint                    # linter (oxlint)
docker compose exec client npx tsc -b                      # tipos de TypeScript
docker compose exec server python -m experiments.compare   # decisions.csv
docker compose exec server python -m experiments.games     # games.csv
docker compose exec server python -m experiments.tactics   # tactics.csv y columns.csv
docker compose exec server python -m experiments.bfs       # bfs.csv
```

Los CSV se escriben en `server/experiments/results/`.

### Producción
La misma imagen que usa Render compila la web y la sirve desde la API en una sola dirección:

```bash
docker build -t connect-four .
docker run -p 8000:8000 connect-four
```

## Cómo está hecho
El código y los nombres de la API están en inglés.

| Carpeta | Contenido |
|---|---|
| `server/connect4/game/` | reglas (`board.py`), heurística y carga de posiciones |
| `server/connect4/agents/` | agentes aleatorio, Minimax y alfa-beta |
| `server/connect4/analysis/` | BFS, métrica táctica y experimentos |
| `server/connect4/api/` | API FastAPI: rutas y esquemas que documenta Swagger |
| `server/experiments/` | scripts que generan los CSV |
| `server/positions/` | posiciones de prueba en JSON |
| `server/tests/` | pruebas, agrupadas igual que el código |
| `client/src/` | web en React con TypeScript; no calcula reglas, las pide a la API |

### Representación
- **Estado:** matriz 6×7 de tuplas inmutables y el turno. Cada jugada crea un tablero nuevo, así las ramas hermanas no se contaminan.
- **Acción:** una columna no llena.
- **Validación:** al cargar una posición se rechazan las fichas flotantes y las cantidades de fichas que no corresponden al turno.

### Agentes
- **Aleatorio:** uniforme entre las columnas legales, con semilla.
- **Minimax:** perspectiva fija de MAX = `X`. Comprueba si la posición es terminal antes del corte por profundidad. Victoria = `±(1 000 000 + profundidad restante)`, así domina a la heurística y prefiere ganar antes. Un *ply* es la jugada de un solo jugador.
- **Alfa-beta:** el mismo árbol, con la misma evaluación, orden y desempate; corta cuando `alfa >= beta`.
- **Desempate determinista:** las jugadas se exploran en el orden 3, 2, 4, 1, 5, 0, 6 y ante igual valor se queda la primera.

### Heurística
Desde la perspectiva de `X` (positivo favorece a `X`):
- Se revisan todas las ventanas de 4 casillas. Si hay fichas de ambos, vale 0.
- 2 fichas de un jugador: 10.
- 3 fichas: **100** si la casilla vacía se puede jugar ya, **40** si todavía necesita soporte.
- Centro: 3 por cada ficha en la columna 3.

## Posiciones de prueba
En `server/positions/`: cada JSON guarda tablero, turno y resultado esperado.

| Posición | Situación | Esperado | Observado |
|---|---|---|---|
| `initial` | tablero vacío | columna 3 | columna 3 |
| `tactical` | `X` debe bloquear | columna 3 | columna 3 |
| `terminal` | `X` ya ganó | ganador `X` | ganador `X`, sin jugada |
| `limit` | una sola columna legal | columna 1 | columna 1 |

Casos unitarios: columna llena, victoria diagonal con soporte, bloqueo, victoria propia aunque exista amenaza rival y tablero lleno sin victoria.

## Resultados
Tiempos: mediana de 3 ejecuciones, sin interfaz, dentro del contenedor (Linux, Python 3.14). Cambian según el equipo; los nodos no.

### Minimax contra alfa-beta (`decisions.csv`)
| Posición | Prof. | Jugada | Valor | Nodos MM | Nodos AB | Podas | Reducción | ms MM | ms AB |
|---|---|---|---|---|---|---|---|---|---|
| initial | 2 | 3 | 0 | 57 | 21 | 6 | 63,2 % | 5,8 | 1,6 |
| initial | 3 | 3 | 16 | 400 | 82 | 11 | 79,5 % | 45,7 | 7,6 |
| tactical | 2 | 3 | 13 | 57 | 21 | 6 | 63,2 % | 5,7 | 1,1 |
| tactical | 3 | 3 | 113 | 358 | 46 | 11 | 87,2 % | 40,3 | 3,3 |
| limit | 2 y 3 | 1 | 0 | 3 | 3 | 0 | 0 % | 0,2 | 0,2 |
| terminal | 2 y 3 | sin jugada | 1 000 000 + prof. | 1 | 1 | 0 | 0 % | <0,1 | <0,1 |

Minimax y alfa-beta dieron la misma jugada y el mismo valor en todos los casos. En el tablero vacío, con profundidad 4 la reducción sube a 92,9 % (2 801 contra 200 nodos) y con profundidad 5 a 93,3 % (19 608 contra 1 314).

### Partidas contra el aleatorio (`games.csv`)
10 partidas por agente, profundidad 3: 5 como `X` (semillas 1 a 5) y 5 como `O` (semillas 6 a 10).

| Agente | Victorias | Empates | Derrotas |
|---|---|---|---|
| Minimax | 10 (100 %) | 0 | 0 |
| Alfa-beta | 10 (100 %) | 0 | 0 |

### Victorias inmediatas y bloqueos (`tactics.csv`)
100 posiciones con victoria inmediata y 100 con una sola amenaza rival que se puede bloquear.

| Agente | Toma la victoria | Bloquea |
|---|---|---|
| Aleatorio | 23 % | 18 % |
| Minimax y alfa-beta, prof. 2 | 100 % | 100 % |
| Minimax y alfa-beta, prof. 3 | 100 % | 100 % |

### Costo según columnas legales (`columns.csv`, profundidad 3)
Una posición distinta por cada cantidad.

| Columnas legales | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Nodos Minimax | 2 | 11 | 30 | 41 | 155 | 210 | 400 |
| Nodos alfa-beta | 2 | 7 | 20 | 15 | 74 | 31 | 82 |
| ms Minimax | 0,1 | 0,9 | 3,6 | 4,4 | 23,1 | 30,4 | 51,3 |
| ms alfa-beta | 0,1 | 0,5 | 2,0 | 1,6 | 9,5 | 3,1 | 17,0 |

## Relación con BFS, DFS, UCS, Greedy y A*
BFS en la posición `tactical` (`bfs.csv`):

| Profundidad máxima | Nodos por nivel | Total BFS | Nodos Minimax |
|---|---|---|---|
| 2 | 1, 7, 49 | 57 | 57 |
| 3 | 1, 7, 49, 301 | 358 | 358 |

- BFS recorre el árbol nivel por nivel; Minimax lo recorre en profundidad, como DFS con límite. Sin poda visitan **los mismos nodos**; solo cambia el orden. Minimax además sube valores alternando máximo y mínimo.
- BFS, UCS, Greedy y A* buscan un **camino** a una meta suponiendo que quien busca elige todas las acciones. Aquí el rival elige cada dos niveles y lo hace en contra. La respuesta no es un camino sino una decisión que aguante cualquier réplica.
- UCS minimizaría el costo (todas las jugadas cuestan 1), Greedy seguiría la heurística y A* costo más heurística; ninguno modela al adversario.


## Reproducción e interpretación de los resultados

Para comprobar el comportamiento de Minimax y alfa-beta desde la interfaz web:

1. Cargar la posición `initial`.
2. Seleccionar profundidad 2 y ejecutar la comparación de agentes.
3. Verificar que ambos seleccionen la columna 3 y obtengan el mismo valor.
4. Repetir el procedimiento con profundidad 3.
5. Cargar la posición `tactical` y verificar el bloqueo de la amenaza rival.

### Interpretación de las métricas

En la posición inicial, a profundidad 3, Minimax visita 400 nodos: 1 correspondiente al estado inicial, 7 al primer nivel, 49 al segundo y 343 al tercero.

Alfa-beta visita 82 nodos bajo las mismas condiciones, lo que representa una reducción del 79,5 %.

La reducción porcentual se calcula como:

`100 * (1 - nodos alfa-beta / nodos Minimax)`

### Diagnóstico de resultados

- Valores diferentes: revisar la profundidad, la evaluación y las condiciones de poda.
- Igual valor con jugadas diferentes: revisar el orden de exploración y el desempate.
- Diferencias en los tiempos: considerar el rendimiento del dispositivo y la carga del servidor.

Los tiempos obtenidos desde la interfaz pueden diferir de los resultados experimentales registrados en los CSV.

## Conclusiones
- Alfa-beta decide igual que Minimax con mucho menos trabajo, y la ventaja crece con la profundidad: en el tablero vacío pasa de 63 % menos nodos (prof. 2) a 93 % (prof. 4 y 5).
- Sin varias ramas no hay nada que podar (`limit` y `terminal`).
- Profundidad 2 basta para ganar y bloquear de inmediato; la profundidad 3 no mejora esa métrica.

## Limitaciones y mejoras
- **El aleatorio no distingue agentes buenos:** ambos ganan 10 de 10. Mejora: enfrentar profundidades distintas entre sí.
- **Efecto horizonte:** el agente no ve amenazas más allá de su profundidad. Mejora: ordenar mejor las jugadas para que alfa-beta llegue más hondo.
- **Posiciones perdidas:** si todas las jugadas pierden por igual, elige la primera del orden aunque parezca no defenderse. Mejora: desempatar con la heurística.
- **La heurística no detecta amenazas dobles ni la paridad** de las filas. Mejora: puntuarlas aparte.
- **Los casos de bloqueo** excluyen las posiciones donde bloquear es inútil, lo que favorece el 100 %.
- **En la web**, el servidor gratuito es lento: Minimax con profundidad 5 visita 19 608 nodos y con 6 puede tardar minutos. La búsqueda completa solo se permite con 12 casillas libres o menos.

## Registro de uso de IA
Se usó **Claude Code** (modelos Claude Sonnet 5.5 y Claude Opus 5.5) como asistente de desarrollo. El agente del juego no usa IA generativa para decidir.

| Tarea | Propuesta de la IA | Modificación o decisión del equipo | Verificación |
|---|---|---|---|
| Lenguaje y arquitectura | todo en TypeScript, en el navegador | **IA en Python con web aparte** | se construyó así y la API tiene pruebas |
| Backend | `http.server` de Python, sin dependencias | **FastAPI** | pruebas de la API y revisión en el navegador |
| Posiciones y formatos de salida | propuso 4 posiciones, JSON y CSV | aprobados por el equipo | pruebas de validez de cada posición |
| Reglas, agentes y experimentos | escribió código y pruebas, explicando cada paso | revisión paso a paso | pruebas escritas antes del código, vistas fallar |
| Diseño de la interfaz | interfaz mínima con listas desplegables | **el equipo pidió el rediseño como juego**, con imágenes, a partir de una referencia, y la distribución en tres zonas | pruebas en el navegador (escritorio y móvil) |
| Buenas prácticas | quitar comentarios y usar nombres descriptivos | **el equipo pidió además código en inglés y documentar la API en Swagger** | pruebas en verde tras cada cambio |
| Entorno de desarrollo | `Makefile` con entorno virtual de Python | **el equipo eligió Docker Compose** para que cualquiera lo levante con un comando | arranque probado desde una copia limpia del repositorio |
| Organización de carpetas | tres opciones para el servidor | el equipo eligió agrupar por dominio en servidor y cliente, y mover los experimentos dentro de `server/` | pruebas y experimentos ejecutados en Docker |
| Cliente web | mantener JavaScript | **el equipo pidió TypeScript** sobre la plantilla oficial de Vite y archivos con una sola responsabilidad | tipos, linter, pruebas y build sin errores ni avisos |
| Turnos en la web | esperar a que caiga la ficha del jugador antes de pedir la jugada de la IA | propuesto por el equipo | compilación de la web |
| Web y despliegue | escribió la interfaz y el `Dockerfile` | aprobó dependencias y eligió Render | pruebas en el navegador |

**Decisiones técnicas propias** (distintas de lo que recomendó la IA):
1. Separar el agente en Python de la web, en lugar de hacerlo todo en TypeScript.
2. Usar FastAPI en lugar del servidor de la librería estándar.
3. Levantar el proyecto con Docker Compose en lugar de un `Makefile` con entorno virtual.
