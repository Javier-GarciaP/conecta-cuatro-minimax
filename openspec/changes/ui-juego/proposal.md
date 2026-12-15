# Proposal

## Why

La web funciona pero se ve como un formulario: casi todo se elige con listas desplegables y el tablero es plano. Se quiere que se sienta como un juego, con selección visual apoyada en imágenes.

## What Changes

- Fondo oscuro, tablero de madera con agujeros, fichas con relieve, ficha que flota sobre la columna elegida y animación de caída.
- Resaltado de las cuatro fichas ganadoras.
- Panel lateral "IA contra ti" con avatar del agente y tu ficha.
- Selección con tarjetas e imágenes en lugar de desplegables: agente (avatar), profundidad (niveles de árbol), color (ficha) y posición (miniatura del tablero).
- Las imágenes son SVG propios: sin descargas, sin derechos de terceros y sin dependencias nuevas.
- Las métricas, la comparación y la carga de JSON se mantienen.

## Capabilities

### New Capabilities
- `game-ui`: presentación visual del juego y selección apoyada en imágenes.

### Modified Capabilities

## Impact

- `frontend/src/features/game/` (componentes y estilos).
- `backend/connect4/board.py` y `api.py`: devolver las casillas ganadoras.
- Sin dependencias nuevas. Las reglas, los agentes y los experimentos no cambian.
