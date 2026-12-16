import json
from pathlib import Path
from dataclasses import dataclass

from connect4.game.board import COLS, EMPTY, ROWS, Board


@dataclass
class Position:
    id: str
    description: str
    board: Board
    expected: dict


def load_position(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    board = build_board(data["board"], data["turn"])
    return Position(data["id"], data["description"], board, data["expected"])


def build_board(rows, turn):
    if len(rows) != ROWS or any(len(row) != COLS for row in rows):
        raise ValueError(f"wrong shape: expected {ROWS} rows of {COLS} cells")
    if turn not in ("X", "O") or any(cell not in ("X", "O", EMPTY) for row in rows for cell in row):
        raise ValueError("unknown symbol: only X, O and . are allowed")
    board = Board(tuple(tuple(row) for row in rows), turn)
    _check_gravity(board)
    _check_turn(board)
    return board


def _check_gravity(board):
    for col in range(COLS):
        for row in range(ROWS - 1):
            if board.cell(row, col) != EMPTY and board.cell(row + 1, col) == EMPTY:
                raise ValueError(f"floating piece at row {row}, column {col}")


def _check_turn(board):
    flat = [cell for row in board.cells for cell in row]
    x_count, o_count = flat.count("X"), flat.count("O")
    expected_x = o_count if board.turn == "X" else o_count + 1
    if x_count != expected_x:
        raise ValueError(f"the pieces ({x_count} X, {o_count} O) do not match turn {board.turn}")


def load_all(directory):
    return [load_position(path) for path in sorted(Path(directory).glob("*.json"))]
