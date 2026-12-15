from connect4.agents.minimax import MOVE_ORDER, MinimaxAgent

INF = float("inf")


class AlphaBetaAgent(MinimaxAgent):
    """Minimax con poda alfa-beta: mismo valor y jugada, menos nodos."""

    def _search(self, board, depth, alpha=-INF, beta=INF):
        self.nodes += 1  # una llamada recursiva = 1 nodo
        leaf = self._leaf_value(board, depth)
        if leaf is not None:
            return leaf, None

        maximizing = board.turn == "X"
        best_value = -INF if maximizing else INF
        best_column = None
        for col in MOVE_ORDER:
            if col not in board.legal_moves():
                continue
            value, _ = self._search(board.drop(col), depth - 1, alpha, beta)
            if maximizing and value > best_value:
                best_value, best_column = value, col
                alpha = max(alpha, value)
            elif not maximizing and value < best_value:
                best_value, best_column = value, col
                beta = min(beta, value)
            if alpha >= beta:  # el rival ya tiene una opción mejor: no hace falta seguir
                self.pruned += 1
                break
        return best_value, best_column
