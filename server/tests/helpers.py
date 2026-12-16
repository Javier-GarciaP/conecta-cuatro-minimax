from connect4.game.board import Board


def board_from(rows, turn="X"):
    return Board(tuple(tuple(row) for row in rows), turn)
