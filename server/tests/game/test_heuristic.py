from connect4.game.board import Board
from connect4.game.heuristic import evaluate
from tests.helpers import board_from

EMPTY_ROWS = ["......."] * 5


def test_empty_board_is_worth_zero():
    assert evaluate(Board.empty()) == 0


def test_swapping_players_flips_the_sign():
    x_center = board_from(EMPTY_ROWS + ["...X..."])
    o_center = board_from(EMPTY_ROWS + ["...O..."])

    assert evaluate(x_center) > 0
    assert evaluate(o_center) == -evaluate(x_center)


def test_center_piece_is_worth_more_than_edge_piece():
    center = board_from(EMPTY_ROWS + ["...X..."])
    edge = board_from(EMPTY_ROWS + ["X......"])

    assert evaluate(center) > evaluate(edge)


def test_three_in_a_window_beats_two():
    two = board_from(EMPTY_ROWS + ["XX....."])
    three = board_from(EMPTY_ROWS + ["XXX...."])

    assert evaluate(three) > evaluate(two)


def test_window_with_both_players_is_worth_nothing():
    mixed = board_from(EMPTY_ROWS + ["XXO...."])

    assert evaluate(mixed) == 0


def test_reachable_empty_is_worth_more_than_one_needing_support():
    needs_support = board_from([
        ".......",
        ".......",
        ".......",
        ".......",
        "XXX....",
        "OXO....",
    ])
    reachable = board_from([
        ".......",
        ".......",
        ".......",
        ".......",
        "XXX....",
        "OXOO...",
    ])

    assert evaluate(reachable) > evaluate(needs_support)
