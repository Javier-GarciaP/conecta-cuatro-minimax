from connect4.board import COLS, DIRECTIONS, EMPTY, ROWS

CENTER_COL = 3
CENTER_BONUS = 3
TWO_IN_WINDOW = 10
THREE_NEEDS_SUPPORT = 40  # la casilla vacía aún no se puede jugar
THREE_PLAYABLE = 100  # la casilla vacía se puede jugar ya: amenaza real


def evaluate(board):
    """Nota de la posición desde la perspectiva fija de MAX = "X".

    Positiva favorece a X, negativa favorece a O.
    """
    score = 0
    for row in range(ROWS):
        if board.cells[row][CENTER_COL] == "X":
            score += CENTER_BONUS
        elif board.cells[row][CENTER_COL] == "O":
            score -= CENTER_BONUS
    for row in range(ROWS):
        for col in range(COLS):
            for d_row, d_col in DIRECTIONS:
                score += _window_score(board, row, col, d_row, d_col)
    return score


def _window_score(board, row, col, d_row, d_col):
    cells = [(row + d_row * i, col + d_col * i) for i in range(4)]
    if not all(0 <= r < ROWS and 0 <= c < COLS for r, c in cells):
        return 0
    values = [board.cells[r][c] for r, c in cells]
    x_count, o_count = values.count("X"), values.count("O")
    if x_count and o_count:
        return 0  # ventana muerta: nadie puede completarla
    if x_count:
        return _points(board, cells, values, x_count)
    if o_count:
        return -_points(board, cells, values, o_count)
    return 0


def _points(board, cells, values, count):
    if count == 2:
        return TWO_IN_WINDOW
    if count == 3:
        r, c = cells[values.index(EMPTY)]
        playable = r == ROWS - 1 or board.cells[r + 1][c] != EMPTY
        return THREE_PLAYABLE if playable else THREE_NEEDS_SUPPORT
    return 0
