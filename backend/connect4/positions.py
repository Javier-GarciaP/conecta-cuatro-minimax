import json
from pathlib import Path
from dataclasses import dataclass

from connect4.board import COLS, EMPTY, ROWS, Board


@dataclass
class Position:
    id: str
    description: str
    board: Board
    expected: dict


def load_position(path):
    """Lee una posición JSON y la valida. Lanza ValueError si no es alcanzable."""
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    board = build_board(data["tablero"], data["turno"])
    return Position(data["id"], data["descripcion"], board, data["esperado"])


def build_board(rows, turn):
    """Arma un tablero desde 6 textos y un turno, rechazando lo que no sea alcanzable."""
    if len(rows) != ROWS or any(len(row) != COLS for row in rows):
        raise ValueError(f"forma incorrecta: se esperan {ROWS} filas de {COLS} casillas")
    if turn not in ("X", "O") or any(cell not in ("X", "O", EMPTY) for row in rows for cell in row):
        raise ValueError("símbolo desconocido: solo se permiten X, O y .")
    board = Board(tuple(tuple(row) for row in rows), turn)
    _check_gravity(board)
    _check_turn(board)
    return board


def _check_gravity(board):
    for col in range(COLS):
        for row in range(ROWS - 1):
            if board.cell(row, col) != EMPTY and board.cell(row + 1, col) == EMPTY:
                raise ValueError(f"ficha flotante en fila {row}, columna {col}")


def _check_turn(board):
    flat = [cell for row in board.cells for cell in row]
    x_count, o_count = flat.count("X"), flat.count("O")
    # X inicia: si mueve X hay igual cantidad; si mueve O, X tiene una más
    expected_x = o_count if board.turn == "X" else o_count + 1
    if x_count != expected_x:
        raise ValueError(f"las fichas ({x_count} X, {o_count} O) no coinciden con el turno {board.turn}")


def load_all(directory):
    """Carga todas las posiciones JSON de una carpeta, ordenadas por nombre."""
    return [load_position(path) for path in sorted(Path(directory).glob("*.json"))]
