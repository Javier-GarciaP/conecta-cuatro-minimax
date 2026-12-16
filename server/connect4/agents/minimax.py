import time
from dataclasses import dataclass

from connect4.game.heuristic import evaluate

WIN_SCORE = 1_000_000
MOVE_ORDER = (3, 2, 4, 1, 5, 0, 6)


@dataclass
class Decision:
    column: int
    value: int
    nodes: int
    pruned: int
    time_ms: float


class MinimaxAgent:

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
        winner = board.winner()
        if winner:
            return WIN_SCORE + depth if winner == "X" else -WIN_SCORE - depth
        if board.is_draw():
            return 0
        if depth == 0:
            return evaluate(board)
        return None

    def _search(self, board, depth):
        self.nodes += 1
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
            if better:
                best_value, best_column = value, col
        return best_value, best_column
