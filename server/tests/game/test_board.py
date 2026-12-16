import pytest

from connect4.game.board import Board
from tests.helpers import board_from


def fill_column(col, times):
    board = Board.empty()
    for _ in range(times):
        board = board.drop(col)
    return board


def test_piece_falls_to_bottom_of_empty_column():
    board = Board.empty().drop(3)

    assert board.cell(row=5, col=3) == "X"
    assert board.cell(row=4, col=3) == "."


def test_dropping_in_full_column_raises_error():
    board = fill_column(0, 6)

    with pytest.raises(ValueError):
        board.drop(0)


def test_full_column_is_not_a_legal_move():
    board = fill_column(0, 6)

    assert board.legal_moves() == [1, 2, 3, 4, 5, 6]


def test_empty_board_has_seven_legal_moves():
    assert Board.empty().legal_moves() == [0, 1, 2, 3, 4, 5, 6]


def test_drop_does_not_modify_original_board():
    original = Board.empty()

    original.drop(3)

    assert original.cell(row=5, col=3) == "."
    assert original.turn == "X"


def test_empty_board_has_no_winner():
    assert Board.empty().winner() is None


def test_three_in_a_row_is_not_a_win():
    board = board_from([
        ".......",
        ".......",
        ".......",
        ".......",
        ".......",
        "XXX....",
    ])

    assert board.winner() is None


def test_horizontal_four_wins():
    board = board_from([
        ".......",
        ".......",
        ".......",
        ".......",
        "OOO....",
        ".XXXX..",
    ])

    assert board.winner() == "X"


def test_vertical_four_wins():
    board = board_from([
        ".......",
        ".......",
        "O......",
        "O.X....",
        "O.X....",
        "O.X....",
    ])

    assert board.winner() == "O"


def test_diagonal_down_right_four_wins():
    board = board_from([
        "X......",
        ".X.....",
        "..X....",
        "...X...",
        ".......",
        ".......",
    ])

    assert board.winner() == "X"


def test_diagonal_up_right_four_wins():
    board = board_from([
        ".......",
        ".......",
        "...O...",
        "..O....",
        ".O.....",
        "O......",
    ])

    assert board.winner() == "O"


def test_full_board_without_winner_is_draw():
    board = board_from([
        "XXOOXXO",
        "OOXXOOX",
        "XXOOXXO",
        "OOXXOOX",
        "XXOOXXO",
        "OOXXOOX",
    ])

    assert board.winner() is None
    assert board.legal_moves() == []
    assert board.is_draw() is True


def test_board_with_winner_is_not_a_draw():
    board = board_from([
        "XXXXOOO",
        "OOOXXXO",
        "XXOOOXX",
        "OOXXXOO",
        "XXOOOXX",
        "OOXXXOO",
    ])

    assert board.winner() == "X"
    assert board.is_draw() is False


def test_winning_cells_are_the_four_in_line():
    board = board_from(["......."] * 4 + ["OOO....", "XXXX..."])

    assert board.winning_cells() == [(5, 0), (5, 1), (5, 2), (5, 3)]


def test_winning_cells_include_every_piece_of_a_longer_line():
    board = board_from(["......."] * 5 + ["XXXXX.."])

    assert board.winning_cells() == [(5, 0), (5, 1), (5, 2), (5, 3), (5, 4)]


def test_winning_cells_are_empty_without_a_winner():
    assert Board.empty().winning_cells() == []
