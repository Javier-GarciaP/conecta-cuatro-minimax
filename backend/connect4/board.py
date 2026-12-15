ROWS = 6
COLS = 7
EMPTY = "."
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


class Board:

    def __init__(self, cells, turn="X"):
        self.cells = cells
        self.turn = turn

    @classmethod
    def empty(cls):
        return cls(tuple((EMPTY,) * COLS for _ in range(ROWS)))

    def cell(self, row, col):
        return self.cells[row][col]

    def legal_moves(self):
        return [col for col in range(COLS) if self.cells[0][col] == EMPTY]

    def drop(self, col):
        if col not in self.legal_moves():
            raise ValueError(f"columna {col} no es una jugada legal")
        for row in range(ROWS - 1, -1, -1):
            if self.cells[row][col] == EMPTY:
                new_row = self.cells[row][:col] + (self.turn,) + self.cells[row][col + 1:]
                new_cells = self.cells[:row] + (new_row,) + self.cells[row + 1:]
                return Board(new_cells, "O" if self.turn == "X" else "X")

    def winner(self):
        for row in range(ROWS):
            for col in range(COLS):
                player = self.cells[row][col]
                if player == EMPTY:
                    continue
                for d_row, d_col in DIRECTIONS:
                    if self._four_from(row, col, d_row, d_col, player):
                        return player
        return None

    def _four_from(self, row, col, d_row, d_col, player):
        for step in range(4):
            cell_row, cell_col = row + d_row * step, col + d_col * step
            if not (0 <= cell_row < ROWS and 0 <= cell_col < COLS) or self.cells[cell_row][cell_col] != player:
                return False
        return True

    def winning_cells(self):
        cells = set()
        for row in range(ROWS):
            for col in range(COLS):
                player = self.cells[row][col]
                if player == EMPTY:
                    continue
                for d_row, d_col in DIRECTIONS:
                    if self._four_from(row, col, d_row, d_col, player):
                        cells.update((row + d_row * step, col + d_col * step) for step in range(4))
        return sorted(cells)

    def is_draw(self):
        return self.winner() is None and not self.legal_moves()
