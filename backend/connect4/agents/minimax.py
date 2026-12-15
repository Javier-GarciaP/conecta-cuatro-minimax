import time
from dataclasses import dataclass

from connect4.heuristic import evaluate

WIN_SCORE = 1_000_000  # mucho mayor que cualquier nota heurística
MOVE_ORDER = (3, 2, 4, 1, 5, 0, 6)  # del centro a los lados


@dataclass
class Decision:
    column: int
    value: int
    nodes: int
    pruned: int  # cortes alfa-beta; Minimax no poda, así que siempre 0
    time_ms: float


class MinimaxAgent:
    """Minimax con profundidad limitada. MAX = "X" siempre (perspectiva fija)."""

    def __init__(self, depth):
        self.depth = depth

    def choose(self, board):
        return self.decide(board).column

    def decide(self, board):
        start = time.perf_counter()
        self.nodes = 0
        self.pruned = 0
        value, column = self._search(board, self.depth)
        elapsed = (time.perf_counter() - start) * 1000
        return Decision(column, value, self.nodes, self.pruned, elapsed)

    def _leaf_value(self, board, depth):
        """Valor si la posición es terminal o se llegó al corte; None si hay que seguir."""
        winner = board.winner()
        if winner:  # terminal antes del corte; ganar antes vale más
            return WIN_SCORE + depth if winner == "X" else -WIN_SCORE - depth
        if board.is_draw():
            return 0
        if depth == 0:
            return evaluate(board)
        return None

    def _search(self, board, depth):
        self.nodes += 1  # una llamada recursiva = 1 nodo
        leaf = self._leaf_value(board, depth)
        if leaf is not None:
            return leaf, None

        maximizing = board.turn == "X"
        best_value = -float("inf") if maximizing else float("inf")
        best_column = None
        for col in MOVE_ORDER:
            if col not in board.legal_moves():
                continue
            value, _ = self._search(board.drop(col), depth - 1)
            better = value > best_value if maximizing else value < best_value
            if better:  # estricto: ante empate se queda la primera (desempate fijo)
                best_value, best_column = value, col
        return best_value, best_column
