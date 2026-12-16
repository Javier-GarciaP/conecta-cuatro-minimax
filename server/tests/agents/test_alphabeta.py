import pytest

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import WIN_SCORE, MinimaxAgent
from connect4.game.board import Board
from tests.helpers import board_from


def play(moves):
    board = Board.empty()
    for col in moves:
        board = board.drop(col)
    return board


POSITIONS = {
    "empty": play([]),
    "opening": play([3, 3, 2]),
    "midgame": play([3, 2, 3, 2, 4, 4, 1]),
    "crowded": play([3, 3, 3, 2, 4, 4, 2, 4, 5, 3, 1]),
}


@pytest.mark.parametrize("name", POSITIONS)
@pytest.mark.parametrize("depth", [2, 3])
def test_same_value_and_column_as_minimax(name, depth):
    board = POSITIONS[name]

    mm = MinimaxAgent(depth).decide(board)
    ab = AlphaBetaAgent(depth).decide(board)

    assert (ab.value, ab.column) == (mm.value, mm.column)


@pytest.mark.parametrize("name", POSITIONS)
def test_never_visits_more_nodes_than_minimax(name):
    board = POSITIONS[name]

    mm = MinimaxAgent(3).decide(board)
    ab = AlphaBetaAgent(3).decide(board)

    assert ab.nodes <= mm.nodes


def test_visits_strictly_fewer_nodes_and_reports_prunes_on_a_deep_search():
    board = POSITIONS["midgame"]

    mm = MinimaxAgent(4).decide(board)
    ab = AlphaBetaAgent(4).decide(board)

    assert ab.nodes < mm.nodes
    assert ab.pruned > 0
    assert mm.pruned == 0


def test_depth_one_has_nothing_to_prune():
    ab = AlphaBetaAgent(1).decide(Board.empty())

    assert ab.nodes == 1 + 7
    assert ab.pruned == 0


def test_takes_an_immediate_win():
    board = board_from(["......."] * 5 + ["XXX.OOO"])

    decision = AlphaBetaAgent(2).decide(board)

    assert decision.column == 3
    assert decision.value > WIN_SCORE
