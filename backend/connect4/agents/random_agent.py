import random


class RandomAgent:
    """Elige una columna legal al azar. Con la misma semilla repite sus jugadas."""

    def __init__(self, seed=None):
        self.rng = random.Random(seed)  # generador propio: no afecta al azar global

    def choose(self, board):
        return self.rng.choice(board.legal_moves())
