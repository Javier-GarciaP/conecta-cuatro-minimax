import random


class RandomAgent:

    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def choose(self, board):
        return self.rng.choice(board.legal_moves())
