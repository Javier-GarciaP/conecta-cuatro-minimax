import random

from connect4.board import Board

METRIC_FIELDS = ["agente", "profundidad", "tipo", "casos", "aciertos", "porcentaje"]
COLUMN_FIELDS = ["columnas_legales", "profundidad", "agente", "jugada", "nodos", "podas", "tiempo_ms"]


def immediate_wins(board):
    return [column for column in board.legal_moves() if board.drop(column).winner() == board.turn]


def opponent_threats(board):
    other = "O" if board.turn == "X" else "X"
    return immediate_wins(Board(board.cells, other))


def _random_positions(seed):
    rng = random.Random(seed)
    while True:
        board = Board.empty()
        while board.winner() is None and board.legal_moves():
            yield board
            board = board.drop(rng.choice(board.legal_moves()))


def tactical_cases(count, seed):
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
    rows = []
    for name, depth, agent in agents:
        for kind, cases, expected in (("victoria", wins, immediate_wins),
                                      ("bloqueo", blocks, opponent_threats)):
            hits = sum(agent.choose(board) in expected(board) for board in cases)
            rows.append({"agente": name, "profundidad": depth, "tipo": kind, "casos": len(cases),
                         "aciertos": hits, "porcentaje": round(100 * hits / len(cases), 1)})
    return rows


def positions_by_legal_moves(seed):
    found = {}
    for board in _random_positions(seed):
        found.setdefault(len(board.legal_moves()), board)
        if len(found) == 7:
            return found
