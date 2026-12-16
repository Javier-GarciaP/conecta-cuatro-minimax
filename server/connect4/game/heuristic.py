from connect4.game.board import COLS, DIRECTIONS, EMPTY, ROWS

CENTER_COL = 3
CENTER_BONUS = 3
TWO_IN_WINDOW = 10
THREE_NEEDS_SUPPORT = 40
THREE_PLAYABLE = 100


def evaluate(board):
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
    cells = [(row + d_row * step, col + d_col * step) for step in range(4)]
    if not all(0 <= cell_row < ROWS and 0 <= cell_col < COLS for cell_row, cell_col in cells):
        return 0
    values = [board.cells[cell_row][cell_col] for cell_row, cell_col in cells]
    x_count, o_count = values.count("X"), values.count("O")
    if x_count and o_count:
        return 0
    if x_count:
        return _points(board, cells, values, x_count)
    if o_count:
        return -_points(board, cells, values, o_count)
    return 0


def _points(board, cells, values, count):
    if count == 2:
        return TWO_IN_WINDOW
    if count == 3:
        empty_row, empty_col = cells[values.index(EMPTY)]
        playable = empty_row == ROWS - 1 or board.cells[empty_row + 1][empty_col] != EMPTY
        return THREE_PLAYABLE if playable else THREE_NEEDS_SUPPORT
    return 0
