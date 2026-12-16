from connect4.game.board import Board
from connect4.agents.random_agent import RandomAgent


def fill_column(col, times):
    board = Board.empty()
    for _ in range(times):
        board = board.drop(col)
    return board


def test_random_agent_picks_a_legal_column():
    board = Board.empty()
    agent = RandomAgent(seed=1)

    for _ in range(50):
        assert agent.choose(board) in board.legal_moves()


def test_random_agent_never_picks_a_full_column():
    board = fill_column(0, 6)
    agent = RandomAgent(seed=1)

    picks = {agent.choose(board) for _ in range(200)}

    assert 0 not in picks


def test_same_seed_gives_same_sequence_of_moves():
    board = Board.empty()
    agent_a = RandomAgent(seed=42)
    agent_b = RandomAgent(seed=42)

    assert [agent_a.choose(board) for _ in range(20)] == [agent_b.choose(board) for _ in range(20)]


def test_different_seeds_give_different_sequences():
    board = Board.empty()
    agent_a = RandomAgent(seed=1)
    agent_b = RandomAgent(seed=2)

    assert [agent_a.choose(board) for _ in range(20)] != [agent_b.choose(board) for _ in range(20)]


def test_random_agent_covers_all_columns_over_many_moves():
    board = Board.empty()
    agent = RandomAgent(seed=7)

    picks = {agent.choose(board) for _ in range(300)}

    assert picks == {0, 1, 2, 3, 4, 5, 6}
