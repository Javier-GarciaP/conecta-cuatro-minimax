# Spec Delta

## Purpose
Define el experimento mínimo que compara agentes y produce los CSV de la entrega.

## ADDED Requirements

### Requirement: Posiciones de prueba
El sistema SHALL incluir 4 posiciones alcanzables guardadas en JSON: inicial, táctica (victoria o defensa), terminal y caso límite, cada una con tablero, turno, resultado esperado y observado.

#### Scenario: Cargar posición
- **WHEN** se carga una posición JSON válida
- **THEN** el estado coincide con el guardado

### Requirement: Casos unitarios
Las pruebas MUST cubrir columna llena, victoria diagonal con soporte, bloqueo de victoria rival, victoria propia aunque exista amenaza rival y tablero lleno sin victoria.

#### Scenario: Suite
- **WHEN** se ejecuta pytest
- **THEN** los cinco casos pasan

### Requirement: Comparación MM vs AB
El experimento MUST comparar Minimax y alfa-beta en las 4 posiciones con igual profundidad y orden, usando dos profundidades viables en al menos una posición no terminal, y calcular reducción = 100 × (1 − N_AB / N_MM). El tiempo SHALL ser la mediana de 3 ejecuciones.

#### Scenario: CSV de decisiones
- **WHEN** corre el experimento
- **THEN** se genera un CSV con estado, profundidad, agente, jugada, valor, nodos, podas y tiempo

### Requirement: Partidas contra aleatorio
El experimento MUST jugar 10 partidas por agente de búsqueda contra el aleatorio (5 por lado) con semillas registradas, y reportar victorias, empates y derrotas.

#### Scenario: CSV de partidas
- **WHEN** terminan las partidas
- **THEN** se genera un CSV con agente, lado, semilla y resultado, y el total por agente es 10

### Requirement: BFS en posición controlada
El experimento SHALL aplicar BFS hasta profundidad 2 (y 3) en una posición controlada, registrar los nodos por nivel y la profundidad máxima, y compararlos con los de Minimax.

#### Scenario: Niveles
- **WHEN** se recorre el tablero vacío hasta profundidad 2
- **THEN** los niveles tienen 1, 7 y 49 nodos

### Requirement: Métrica particular
El experimento SHALL medir si el agente toma victorias inmediatas y bloquea amenazas jugables, y comparar profundidad 2 frente a 3 en una posición táctica.

El experimento SHALL informar nodos y tiempo según la cantidad de columnas legales (1 a 7).

#### Scenario: Táctica
- **WHEN** se evalúa una posición táctica a profundidad 2 y 3
- **THEN** se reportan jugada, nodos y tiempo de cada una
