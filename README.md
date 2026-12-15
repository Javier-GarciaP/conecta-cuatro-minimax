# Conecta cuatro contra la IA

Game AI Challenge · Introducción a la Inteligencia Artificial · UNET · **Equipo 03**

**Integrantes:** _por completar_
**Web:** https://conecta-cuatro-minimax.onrender.com (plan gratuito: si estuvo inactiva, la primera carga puede tardar cerca de un minuto)

Agente que juega Conecta cuatro con **Minimax** y **Minimax con poda alfa-beta**, una web para jugar contra él y los experimentos que comparan ambos. No usa motores externos ni modelos de lenguaje para decidir jugadas.

## Cómo es el juego

![Partida contra el agente alfa-beta, con el análisis de su última decisión y la comparación con Minimax](docs/img/juego.png)

Juegas contra la IA sobre un tablero de madera. Al pasar el cursor por una columna ves tu ficha flotando y el hueco donde caerá; al ganar, se resaltan las cuatro fichas en línea.

- **Izquierda:** eliges rival (aleatorio, Minimax o alfa-beta), profundidad de búsqueda y tu ficha, o cargas una posición de prueba (por su miniatura o desde un JSON).
- **Centro:** el marcador «VS» con quién tiene el turno, el resultado y el tablero.
- **Derecha:** la última decisión de la IA (columna, valor, nodos, podas y tiempo) y la comparación de Minimax contra alfa-beta en el tablero actual, sin jugar la partida.

Las columnas se numeran de 0 a 6, igual que en las posiciones y los CSV.

## Reglas
- Tablero de 6 filas × 7 columnas. Empieza `X`.
- Se elige una columna no llena y la ficha cae a la casilla libre más baja.
- Gana quien junte cuatro o más en horizontal, vertical o diagonal.
- Empate si el tablero se llena sin ganador.

## Instalación y ejecución
Requisitos: Python 3.11 o superior y Node 22.

```bash
# backend
cd backend
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt

# web
cd ../frontend
npm ci
npm run build

# servidor (sirve la API y la web en http://127.0.0.1:8000)
cd ../backend
.venv/bin/uvicorn connect4.api:app
```

Para desarrollar la web con recarga en vivo: `npm run dev` en `frontend/` con el servidor encendido.

Con Docker: `docker build -t conecta-cuatro . && docker run -p 8000:8000 conecta-cuatro`.

### Pruebas y experimentos
```bash
cd backend && .venv/bin/pytest -q          # motor, agentes, experimentos y API
cd ../frontend && npm test                 # lectura de posiciones JSON
cd .. && backend/.venv/bin/python experimentos/comparar.py   # decisiones.csv
backend/.venv/bin/python experimentos/partidas.py            # partidas.csv
backend/.venv/bin/python experimentos/tactica.py             # tactica.csv y columnas.csv
backend/.venv/bin/python experimentos/bfs.py                 # bfs.csv
backend/.venv/bin/python backend/play_console.py 5           # aleatorio contra aleatorio
```

## Cómo está hecho
| Carpeta | Contenido |
|---|---|
| `backend/connect4/` | reglas (`board.py`), heurística, agentes, experimentos y API |
| `frontend/` | web en React; no calcula reglas, las pide a la API |
| `experimentos/` | posiciones de prueba, scripts y CSV de resultados |
| `openspec/` | especificación y tareas del proyecto |

### Representación
- **Estado:** matriz 6×7 (tuplas inmutables) y turno. Cada jugada crea un tablero nuevo, así las ramas hermanas no se contaminan.
- **Acción:** una columna no llena.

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
En `experimentos/posiciones/` (JSON con tablero, turno y resultado esperado).

| Posición | Situación | Esperado | Observado |
|---|---|---|---|
| `inicial` | tablero vacío | columna 3 | columna 3 |
| `tactica` | `X` debe bloquear | columna 3 | columna 3 |
| `terminal` | `X` ya ganó | ganador `X` | ganador `X`, sin jugada |
| `limite` | una sola columna legal | columna 1 | columna 1 |

Casos unitarios: columna llena, victoria diagonal con soporte, bloqueo, victoria propia aunque exista amenaza rival y tablero lleno sin victoria.

## Resultados
Tiempos: mediana de 3 ejecuciones, sin interfaz, en el mismo equipo (Linux, Python 3.14). Cambian según el equipo; los nodos no.

### Minimax contra alfa-beta (`decisiones.csv`)
| Posición | Prof. | Jugada | Valor | Nodos MM | Nodos AB | Podas | Reducción | ms MM | ms AB |
|---|---|---|---|---|---|---|---|---|---|
| inicial | 2 | 3 | 0 | 57 | 21 | 6 | 63,2 % | 11,2 | 2,8 |
| inicial | 3 | 3 | 16 | 400 | 82 | 11 | 79,5 % | 71,3 | 12,7 |
| tactica | 2 | 3 | 13 | 57 | 21 | 6 | 63,2 % | 10,2 | 2,0 |
| tactica | 3 | 3 | 113 | 358 | 46 | 11 | 87,2 % | 64,8 | 5,3 |
| limite | 2 y 3 | 1 | 0 | 3 | 3 | 0 | 0 % | 0,4 | 0,4 |
| terminal | 2 y 3 | — | 1 000 000 + prof. | 1 | 1 | 0 | 0 % | <0,1 | <0,1 |

Minimax y alfa-beta dieron la misma jugada y el mismo valor en todos los casos.

### Partidas contra el aleatorio (`partidas.csv`)
10 partidas por agente, profundidad 3: 5 como `X` (semillas 1 a 5) y 5 como `O` (semillas 6 a 10).

| Agente | Victorias | Empates | Derrotas |
|---|---|---|---|
| Minimax | 10 (100 %) | 0 | 0 |
| Alfa-beta | 10 (100 %) | 0 | 0 |

### Victorias inmediatas y bloqueos (`tactica.csv`)
100 posiciones con victoria inmediata y 100 con una sola amenaza rival que se puede bloquear.

| Agente | Toma la victoria | Bloquea |
|---|---|---|
| Aleatorio | 23 % | 18 % |
| Minimax y alfa-beta, prof. 2 | 100 % | 100 % |
| Minimax y alfa-beta, prof. 3 | 100 % | 100 % |

### Costo según columnas legales (`columnas.csv`, profundidad 3)
Una posición distinta por cada cantidad.

| Columnas legales | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Nodos Minimax | 2 | 11 | 30 | 41 | 155 | 210 | 400 |
| Nodos alfa-beta | 2 | 7 | 20 | 15 | 74 | 31 | 82 |

## Relación con BFS, DFS, UCS, Greedy y A*
BFS en la posición `tactica` (`bfs.csv`):

| Profundidad máxima | Nodos por nivel | Total BFS | Nodos Minimax |
|---|---|---|---|
| 2 | 1, 7, 49 | 57 | 57 |
| 3 | 1, 7, 49, 301 | 358 | 358 |

- BFS recorre el árbol nivel por nivel; Minimax lo recorre en profundidad (como DFS con límite). Sin poda visitan **los mismos nodos**, solo cambia el orden. Minimax además sube valores alternando máximo y mínimo.
- BFS, UCS, Greedy y A* buscan un **camino** a una meta suponiendo que quien busca elige todas las acciones. Aquí el rival elige cada dos niveles y lo hace en contra. La respuesta no es un camino sino una decisión que aguante cualquier réplica.
- UCS minimizaría el costo (todas las jugadas cuestan 1), Greedy seguiría la heurística y A* costo más heurística; ninguno modela al adversario.

## Conclusiones
- Alfa-beta decide igual que Minimax con mucho menos trabajo, y la ventaja crece con la profundidad: en el tablero vacío pasa de 63 % menos nodos (prof. 2) a 93 % (prof. 4 y 5).
- Sin varias ramas no hay nada que podar (`limite` y `terminal`).
- Profundidad 2 basta para ganar y bloquear de inmediato; la profundidad 3 no mejora esa métrica.

## Limitaciones y mejoras
- **El aleatorio no distingue agentes buenos:** ambos ganan 10 de 10. Mejora: enfrentar profundidades distintas entre sí.
- **Efecto horizonte:** el agente no ve amenazas más allá de su profundidad. Mejora: ordenar mejor las jugadas para que alfa-beta llegue más hondo.
- **Posiciones perdidas:** si todas las jugadas pierden por igual, elige la primera del orden aunque parezca no defenderse. Mejora: desempatar con la heurística.
- **La heurística no detecta amenazas dobles ni la paridad** de las filas. Mejora: puntuarlas aparte.
- **Los casos de bloqueo** excluyen las posiciones donde bloquear es inútil, lo que favorece el 100 %.
- **En la web**, el servidor gratuito es lento: comparar con profundidad 5 tarda unos 27 s (Minimax visita 19 608 nodos) y con 6 puede tardar minutos. La búsqueda completa solo se permite con 12 casillas libres o menos.

## Registro de uso de IA
Se usó **Claude Code (Claude Sonnet 5.5)** como asistente de desarrollo. El agente del juego no usa IA generativa para decidir.

| Tarea | Propuesta de la IA | Modificación o decisión del equipo | Verificación |
|---|---|---|---|
| Lenguaje y arquitectura | todo en TypeScript, en el navegador | **IA en Python con web aparte** | se construyó así y la API tiene pruebas |
| Backend | `http.server` de Python, sin dependencias | **FastAPI** | pruebas de la API y revisión en el navegador |
| Especificación y tareas | redactó la spec en OpenSpec | aprobada por el equipo | `openspec validate` |
| Posiciones y formatos de salida | propuso 4 posiciones, JSON y 2 CSV | aprobados por el equipo | pruebas de validez de cada posición |
| Reglas, agentes y experimentos | escribió código y pruebas, explicando cada paso | revisión paso a paso | pruebas escritas antes del código, vistas fallar |
| Diseño de la interfaz | interfaz mínima con listas desplegables | **el equipo pidió el rediseño como juego**, con imágenes, a partir de una referencia, y la distribución en tres zonas | pruebas en el navegador (escritorio y móvil) |
| Web y despliegue | escribió la interfaz y el `Dockerfile` | aprobó dependencias y eligió Render | pruebas en el navegador |

**Decisiones técnicas propias** (distintas de lo que recomendó la IA):
1. Separar el agente en Python de la web, en lugar de hacerlo todo en TypeScript.
2. Usar FastAPI en lugar del servidor de la librería estándar.
