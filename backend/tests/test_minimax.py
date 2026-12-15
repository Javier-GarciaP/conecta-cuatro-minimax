from connect4.agents.minimax import WIN_SCORE, MinimaxAgent
from connect4.board import Board
from tests.helpers import board_from

EMPTY_ROWS = ["......."] * 5


def test_takes_an_immediate_win():
    board = board_from(EMPTY_ROWS + ["XXX.OOO"])  # X y O amenazan en la columna 3

    decision = MinimaxAgent(depth=2).decide(board)

    assert decision.column == 3
    assert decision.value > WIN_SCORE


def test_blocks_the_opponents_winning_move():
    board = board_from(
        ["......."] * 4 + ["X......", "X.X.OOO"]
    )  # X no gana ya; O ganaría en la columna 3

    decision = MinimaxAgent(depth=2).decide(board)

    assert decision.column == 3


def test_o_to_move_finds_its_win_with_negative_value():
    board = board_from(EMPTY_ROWS + ["OOO.XXX"], turn="O")

    decision = MinimaxAgent(depth=2).decide(board)

    assert decision.column == 3
    assert decision.value < -WIN_SCORE


def test_counts_every_recursive_call_as_one_node():
    agent = MinimaxAgent(depth=2)

    assert MinimaxAgent(depth=1).decide(Board.empty()).nodes == 1 + 7
    assert agent.decide(Board.empty()).nodes == 1 + 7 + 49


def test_same_position_gives_same_decision_every_time():
    board = Board.empty().drop(3).drop(2).drop(3)
    agent = MinimaxAgent(depth=3)

    first = agent.decide(board)
    second = agent.decide(board)

    assert (first.column, first.value, first.nodes) == (second.column, second.value, second.nodes)


def test_never_chooses_a_full_column():
    board = Board.empty()
    for _ in range(6):
        board = board.drop(3)  # llena la columna central

    decision = MinimaxAgent(depth=2).decide(board)

    assert decision.column in board.legal_moves()
    assert decision.column != 3


def test_choose_returns_just_the_column():
    board = Board.empty()
    agent = MinimaxAgent(depth=2)

    assert agent.choose(board) == agent.decide(board).column
