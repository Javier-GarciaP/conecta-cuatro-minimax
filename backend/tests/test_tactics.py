import pytest

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import WIN_SCORE, MinimaxAgent
from tests.helpers import board_from


@pytest.mark.parametrize("agent_class", [MinimaxAgent, AlphaBetaAgent])
def test_wins_with_a_diagonal_whose_last_cell_is_supported(agent_class):
    # X tiene (5,0), (4,1), (3,2). La casilla (2,3) completa la diagonal y
    # se puede jugar porque la columna 3 ya tiene fichas debajo.
    board = board_from([
        ".......",
        ".......",
        ".......",
        "..XO...",
        ".XOO...",
        "XOOX..X",
    ])

    decision = agent_class(depth=2).decide(board)

    assert decision.column == 3
    assert decision.value > WIN_SCORE
    assert board.drop(3).winner() == "X"
