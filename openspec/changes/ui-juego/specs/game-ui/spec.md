# Spec Delta

## Purpose
Define cómo se ve el juego y cómo se eligen sus opciones con ayudas visuales, sin perder ninguna función exigida por la actividad.

## ADDED Requirements

### Requirement: Tablero con aspecto de juego
La web SHALL mostrar un tablero de madera con agujeros sobre fondo oscuro, con fichas en relieve y animación de caída, que se adapte al ancho de un móvil.

#### Scenario: Elegir columna
- **WHEN** la persona pasa el cursor o el foco sobre una columna legal
- **THEN** ve su ficha flotando sobre esa columna y la casilla donde caerá

### Requirement: Línea ganadora
La web MUST resaltar las fichas que forman la línea ganadora.

#### Scenario: Victoria
- **WHEN** un jugador junta cuatro
- **THEN** esas cuatro casillas quedan resaltadas

### Requirement: Selección con imágenes
Agente, profundidad, color y posición guardada SHALL elegirse con controles visibles con imagen y texto, sin listas desplegables, y MUST poder usarse con teclado.

#### Scenario: Elegir agente
- **WHEN** la persona pulsa la tarjeta de un agente
- **THEN** queda marcada como elegida y la IA la usa en su siguiente jugada

#### Scenario: Elegir posición
- **WHEN** la persona ve las posiciones guardadas
- **THEN** cada una muestra una miniatura de su tablero y al pulsarla se carga

### Requirement: Funciones conservadas
La web MUST conservar reinicio, turno y resultado, métricas de la última decisión, comparación sin jugar y carga de JSON.

#### Scenario: Comparar
- **WHEN** la persona pide comparar en la posición actual
- **THEN** se muestran las métricas de Minimax y alfa-beta

### Requirement: Distribución estable en pantalla
En pantallas anchas la web SHALL repartir opciones, juego y análisis en tres zonas, con la última decisión y la comparación MM contra AB siempre presentes. Jugar, comparar o cambiar de agente MUST NOT desplazar el tablero ni el marcador.

#### Scenario: Comparar sin saltos
- **WHEN** la persona juega o compara
- **THEN** el marcador y el tablero quedan en el mismo sitio
