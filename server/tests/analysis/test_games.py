import csv

from connect4.agents.minimax import MinimaxAgent
from connect4.analysis.experiments import GAME_FIELDS, play_game, run_games, summarize, write_csv

DRAW_MOVES = [3, 3, 0, 2, 5, 4, 5, 6, 4, 2, 2, 3, 3, 5, 5, 2, 2, 4, 3, 3, 1,
              1, 2, 1, 5, 5, 0, 4, 0, 4, 4, 6, 6, 6, 6, 0, 1, 0, 6, 0, 1, 1]


class FixedColumnAgent:

    def __init__(self, col):
        self.col = col

    def choose(self, board):
        return self.col


class ScriptedAgent:

    def __init__(self, moves):
        self.moves = iter(moves)

    def choose(self, board):
        return next(self.moves)


def test_play_game_reports_a_win_for_the_agent_playing_x():
    result = play_game(FixedColumnAgent(0), FixedColumnAgent(1), agent_side="X")

    assert result == "win"


def test_play_game_reports_a_defeat_for_the_agent_playing_o():
    result = play_game(FixedColumnAgent(0), FixedColumnAgent(1), agent_side="O")

    assert result == "loss"


def test_play_game_reports_a_draw():
    x_moves, o_moves = DRAW_MOVES[0::2], DRAW_MOVES[1::2]

    result = play_game(ScriptedAgent(x_moves), ScriptedAgent(o_moves), agent_side="X")

    assert result == "draw"


def test_run_games_plays_ten_games_per_agent_five_per_side_with_recorded_seeds():
    rows = run_games([("minimax", 1, MinimaxAgent(1))], games=10, first_seed=1)

    assert len(rows) == 10
    assert [row["side"] for row in rows].count("X") == 5
    assert [row["side"] for row in rows].count("O") == 5
    assert [row["seed"] for row in rows] == list(range(1, 11))
    assert {row["result"] for row in rows} <= {"win", "draw", "loss"}


def test_run_games_is_reproducible_with_the_same_seeds():
    first = run_games([("minimax", 1, MinimaxAgent(1))], games=10, first_seed=1)
    second = run_games([("minimax", 1, MinimaxAgent(1))], games=10, first_seed=1)

    assert first == second


def test_summarize_counts_results_and_percentages_per_agent():
    rows = [
        {"agent": "a", "result": "win"},
        {"agent": "a", "result": "win"},
        {"agent": "a", "result": "draw"},
        {"agent": "a", "result": "loss"},
    ]

    summary = summarize(rows)

    assert summary["a"] == {"win": 2, "draw": 1, "loss": 1, "total": 4,
                            "win_pct": 50.0, "draw_pct": 25.0, "loss_pct": 25.0}


def test_write_csv_accepts_the_games_fields(tmp_path):
    rows = run_games([("minimax", 1, MinimaxAgent(1))], games=2, first_seed=1)
    path = tmp_path / "games.csv"

    write_csv(rows, path, GAME_FIELDS)

    with open(path, encoding="utf-8", newline="") as file:
        read = list(csv.DictReader(file))
    assert list(read[0].keys()) == GAME_FIELDS
