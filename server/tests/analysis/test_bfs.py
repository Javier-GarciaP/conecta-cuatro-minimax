from connect4.agents.minimax import MinimaxAgent
from connect4.analysis.bfs import bfs_levels
from connect4.game.board import Board
from tests.helpers import board_from


def test_bfs_counts_nodes_per_level_from_the_empty_board():
    assert bfs_levels(Board.empty(), max_depth=2) == [1, 7, 49]


def test_bfs_does_not_expand_a_finished_game():
    finished = board_from(["......."] * 4 + ["OOO....", "XXXX..."], turn="O")

    assert bfs_levels(finished, max_depth=2) == [1, 0, 0]


def test_bfs_explores_the_same_nodes_as_minimax_at_the_same_depth():
    board = Board.empty()

    assert sum(bfs_levels(board, max_depth=3)) == MinimaxAgent(3).decide(board).nodes
