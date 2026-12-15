from connect4.board import Board


def board_from(rows, turn="X"):
    """Arma un tablero desde 6 textos de 7 caracteres (fila de arriba primero)."""
    return Board(tuple(tuple(row) for row in rows), turn)
