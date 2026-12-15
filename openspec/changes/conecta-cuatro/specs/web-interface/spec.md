# Spec Delta

## Purpose
Define la API y la web con las que una persona juega contra la IA y revisa sus métricas.

## ADDED Requirements

### Requirement: Partida humano contra IA
La web MUST mostrar un tablero interactivo, el turno, el resultado final y un botón de reinicio.

#### Scenario: Jugar una partida
- **WHEN** la persona hace clic en una columna legal
- **THEN** se coloca su ficha y la IA responde con la suya

### Requirement: Selector de agente y profundidad
La web SHALL permitir elegir agente (aleatorio, Minimax, alfa-beta) y profundidad, incluida búsqueda completa cuando sea viable.

#### Scenario: Cambiar agente
- **WHEN** la persona cambia de agente o profundidad
- **THEN** la siguiente jugada de la IA usa esa configuración

### Requirement: Datos de la última decisión
La web MUST mostrar jugada, valor, nodos, tiempo y podas de la última decisión de la IA.

#### Scenario: Panel de métricas
- **WHEN** la IA juega
- **THEN** el panel muestra las métricas de esa decisión

### Requirement: Posiciones guardadas y comparación
La web SHALL cargar posiciones desde JSON o desde un selector de casos, y ejecutar la comparación de agentes sin jugar toda la partida.

#### Scenario: Comparar sobre una posición
- **WHEN** se carga una posición y se pide comparar
- **THEN** se muestran las métricas de Minimax y alfa-beta sobre esa posición

### Requirement: API FastAPI
El backend MUST exponer la jugada de la IA para un estado dado, sin guardar estado entre peticiones.

#### Scenario: Petición de jugada
- **WHEN** el cliente envía tablero, turno, agente y profundidad
- **THEN** recibe jugada y métricas
