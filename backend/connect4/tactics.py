"""Métrica particular: victorias inmediatas, bloqueos y costo según columnas legales."""
import random

from connect4.board import Board

METRIC_FIELDS = ["agente", "profundidad", "tipo", "casos", "aciertos", "porcentaje"]
COLUMN_FIELDS = ["columnas_legales", "profundidad", "agente", "jugada", "nodos", "podas", "tiempo_ms"]


def immediate_wins(board):
    """Columnas con las que gana ya el jugador que tiene el turno."""
    return [c for c in board.legal_moves() if board.drop(c).winner() == board.turn]


def opponent_threats(board):
    """Columnas donde ganaría el rival si fuera su turno."""
    other = "O" if board.turn == "X" else "X"
    return immediate_wins(Board(board.cells, other))


def _random_positions(seed):
    """Genera sin fin posiciones no terminales de partidas aleatorias (reproducible)."""
    rng = random.Random(seed)
    while True:
        board = Board.empty()
        while board.winner() is None and board.legal_moves():
            yield board
            board = board.drop(rng.choice(board.legal_moves()))


def tactical_cases(count, seed):
    """Devuelve (victorias, bloqueos): `count` posiciones distintas de cada tipo.

    Bloqueo: no puedo ganar, el rival tiene una sola amenaza y bloquearla sí me salva.
    """
    wins, blocks, seen = [], [], set()
    for board in _random_positions(seed):
        if len(wins) == count and len(blocks) == count:
            return wins, blocks
        if (board.cells, board.turn) in seen:
            continue
        seen.add((board.cells, board.turn))
        if immediate_wins(board):
            if len(wins) < count:
                wins.append(board)
            continue
        threats = opponent_threats(board)
        if len(threats) == 1 and len(blocks) < count and not immediate_wins(board.drop(threats[0])):
            blocks.append(board)


def tactics_metric(agents, wins, blocks):
    """Cuántas victorias toma y cuántas amenazas bloquea cada (nombre, profundidad, agente)."""
    rows = []
    for name, depth, agent in agents:
        for kind, cases, expected in (("victoria", wins, immediate_wins),
                                      ("bloqueo", blocks, opponent_threats)):
            hits = sum(agent.choose(board) in expected(board) for board in cases)
            rows.append({"agente": name, "profundidad": depth, "tipo": kind, "casos": len(cases),
                         "aciertos": hits, "porcentaje": round(100 * hits / len(cases), 1)})
    return rows


def positions_by_legal_moves(seed):
    """Una posición no terminal por cada cantidad de columnas legales (1 a 7)."""
    found = {}
    for board in _random_positions(seed):
        found.setdefault(len(board.legal_moves()), board)
        if len(found) == 7:
            return found
