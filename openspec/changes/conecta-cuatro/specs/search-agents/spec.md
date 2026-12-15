# Spec Delta

## Purpose
Define los agentes que deciden jugadas con búsqueda en árbol y las métricas que reportan.

## ADDED Requirements

### Requirement: Agente aleatorio
El agente aleatorio SHALL elegir uniformemente entre las acciones legales, con semilla configurable.

#### Scenario: Reproducible
- **WHEN** se usa la misma semilla y el mismo estado
- **THEN** elige la misma columna

### Requirement: Minimax limitado
El agente Minimax MUST usar la perspectiva fija de MAX, comprobar terminal antes del corte por profundidad y desempatar de forma determinista. Un ply SHALL ser una acción de un solo jugador. Victoria y derrota MUST dominar cualquier valor heurístico.

#### Scenario: Victoria inmediata
- **WHEN** existe una jugada que gana ya
- **THEN** el agente la elige

#### Scenario: Bloqueo
- **WHEN** el rival amenaza ganar y no hay victoria propia
- **THEN** el agente bloquea esa columna

### Requirement: Poda alfa-beta
El agente alfa-beta MUST devolver el mismo valor y jugada que Minimax con igual profundidad, evaluación, orden y desempate, visitando igual o menos nodos.

#### Scenario: Equivalencia
- **WHEN** MM y AB buscan en la misma posición con la misma profundidad
- **THEN** valor y jugada coinciden y N_AB ≤ N_MM

### Requirement: Heurística
La evaluación MUST usar ventanas de cuatro, amenazas jugables y control del centro, distinguiendo una casilla vacía alcanzable ahora de una que requiere soporte.

#### Scenario: Centro
- **WHEN** dos posiciones solo difieren en una ficha central frente a una lateral
- **THEN** la posición con la ficha central vale más para quien la tiene

### Requirement: Métricas de búsqueda
Cada decisión MUST reportar jugada, valor, nodos visitados (cada llamada recursiva cuenta 1), podas y tiempo en ms.

#### Scenario: Reporte
- **WHEN** un agente de búsqueda decide
- **THEN** devuelve esas cinco métricas junto con la jugada
