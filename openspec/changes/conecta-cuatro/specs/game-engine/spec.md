# Spec Delta

## Purpose
Define el estado y las reglas de Conecta cuatro 6×7 sobre las que se apoyan los agentes y la web.

## ADDED Requirements

### Requirement: Tablero y gravedad
El sistema MUST representar un tablero de 6 filas por 7 columnas donde una ficha cae a la casilla libre más baja de la columna elegida. No MUST existir fichas flotantes.

#### Scenario: Ficha cae al fondo
- **WHEN** X juega en una columna vacía
- **THEN** la ficha queda en la fila más baja de esa columna

#### Scenario: Columna llena
- **WHEN** se intenta jugar en una columna con 6 fichas
- **THEN** la acción MUST ser ilegal y no cambiar el estado

### Requirement: Turnos y acciones legales
X SHALL iniciar y los turnos MUST alternar. Las acciones legales son las columnas no llenas.

#### Scenario: Estado inicial
- **WHEN** se crea una partida
- **THEN** el tablero está vacío, es turno de X y las 7 columnas son legales

### Requirement: Fin de partida
El sistema MUST detectar victoria con cuatro o más fichas consecutivas en horizontal, vertical o diagonal, y empate si el tablero se llena sin ganador.

#### Scenario: Victoria diagonal
- **WHEN** un jugador completa cuatro fichas en diagonal
- **THEN** la partida termina con su victoria

#### Scenario: Tablero lleno
- **WHEN** se llenan las 42 casillas sin cuatro en línea
- **THEN** la partida termina en empate

### Requirement: Estados independientes
Aplicar una acción MUST producir un estado nuevo sin modificar el original, para que las ramas hermanas de la búsqueda no se contaminen.

#### Scenario: Ramas hermanas
- **WHEN** se generan dos sucesores del mismo estado
- **THEN** el estado original y el otro sucesor no cambian
