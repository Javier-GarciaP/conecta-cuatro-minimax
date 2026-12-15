from connect4.agents.minimax import MinimaxAgent
from connect4.board import Board
from connect4.tactics import (immediate_wins, opponent_threats, positions_by_legal_moves,
                              tactical_cases, tactics_metric)
from tests.helpers import board_from

EMPTY_ROWS = ["......."] * 5


def test_immediate_wins_lists_the_winning_columns_of_the_player_to_move():
    board = board_from(EMPTY_ROWS + ["XXX.OOO"])

    assert immediate_wins(board) == [3]


def test_opponent_threats_lists_where_the_opponent_would_win():
    board = board_from(["......."] * 4 + ["X......", "X.X.OOO"])

    assert opponent_threats(board) == [3]


def test_tactical_cases_are_what_they_claim_to_be():
    wins, blocks = tactical_cases(count=20, seed=1)

    assert len(wins) == len(blocks) == 20
    assert all(immediate_wins(board) for board in wins)
    for board in blocks:
        assert immediate_wins(board) == []
        assert len(opponent_threats(board)) == 1


def test_blocking_cases_are_really_saved_by_the_block():
    _, blocks = tactical_cases(count=20, seed=1)

    for board in blocks:
        after = board.drop(opponent_threats(board)[0])
        assert immediate_wins(after) == []  # el rival no gana tras el bloqueo


def test_minimax_depth_two_takes_every_win_and_every_block():
    wins, blocks = tactical_cases(count=30, seed=1)

    rows = tactics_metric([("minimax", 2, MinimaxAgent(2))], wins, blocks)

    assert {r["tipo"]: r["aciertos"] for r in rows} == {"victoria": 30, "bloqueo": 30}
    assert all(r["casos"] == 30 and r["porcentaje"] == 100.0 for r in rows)


def test_positions_by_legal_moves_covers_one_to_seven_open_columns():
    positions = positions_by_legal_moves(seed=1)

    assert sorted(positions) == [1, 2, 3, 4, 5, 6, 7]
    for count, board in positions.items():
        assert len(board.legal_moves()) == count
        assert board.winner() is None
