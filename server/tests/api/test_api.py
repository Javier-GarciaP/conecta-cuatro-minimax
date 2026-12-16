import pytest
from fastapi.testclient import TestClient

from connect4.api.routes import app

client = TestClient(app)
EMPTY = ["......."] * 6
BLOCK = ["......."] * 4 + ["X......", "X.X.OOO"]


def post(path, **body):
    return client.post(f"/api/{path}", json=body)


def test_move_returns_column_and_metrics():
    response = post("move", board=BLOCK, turn="X", agent="alphabeta", depth=3)

    assert response.status_code == 200
    data = response.json()
    assert data["move"] == 3
    assert {"value", "nodes", "prunes", "time_ms"} <= set(data)


def test_move_returns_the_board_after_the_ai_plays():
    data = post("move", board=BLOCK, turn="X", agent="minimax", depth=2).json()

    assert data["state"]["board"][5] == "X.XXOOO"
    assert data["state"]["turn"] == "O"


def test_random_agent_reports_no_search_metrics():
    data = post("move", board=EMPTY, turn="X", agent="random", depth=2, seed=1).json()

    assert data["move"] in range(7)
    assert data["nodes"] is None


def test_state_applies_the_human_move_and_reports_the_winner():
    rows = ["......."] * 4 + ["OOO....", "XXX...."]

    data = post("state", board=rows, turn="X", column=3).json()

    assert data["winner"] == "X"
    assert data["legal_moves"] == []


def test_state_without_column_only_validates_a_loaded_position():
    data = post("state", board=EMPTY, turn="X").json()

    assert data["legal_moves"] == [0, 1, 2, 3, 4, 5, 6]
    assert data["winner"] is None
    assert data["draw"] is False


def test_invalid_board_is_rejected_with_a_message():
    rows = ["......."] * 6
    rows[2] = "...X..."

    response = post("state", board=rows, turn="O")

    assert response.status_code == 400
    assert "floating" in response.json()["detail"]


def test_unknown_symbol_is_rejected():
    rows = ["......."] * 5 + ["Z......"]

    assert post("state", board=rows, turn="X").status_code == 400


def test_illegal_column_is_rejected():
    response = post("state", board=EMPTY, turn="X", column=9)

    assert response.status_code == 400


def test_move_on_a_finished_game_is_rejected():
    rows = ["......."] * 4 + ["OOO....", "XXXX..."]

    response = post("move", board=rows, turn="O", agent="minimax", depth=2)

    assert response.status_code == 400


def test_full_search_is_rejected_when_too_many_cells_are_empty():
    response = post("move", board=EMPTY, turn="X", agent="alphabeta", depth="full")

    assert response.status_code == 400


@pytest.mark.parametrize("depth", [0, 7])
def test_depth_outside_the_allowed_range_is_rejected(depth):
    response = post("move", board=EMPTY, turn="X", agent="minimax", depth=depth)

    assert response.status_code == 400
    assert "depth must be between 1 and 6" in response.json()["detail"]


def test_compare_rejects_a_depth_outside_the_allowed_range():
    response = post("compare", board=EMPTY, turn="X", depth=7)

    assert response.status_code == 400


def test_unknown_agent_is_rejected_by_the_schema():
    response = post("move", board=EMPTY, turn="X", agent="montecarlo", depth=2)

    assert response.status_code == 422


def test_full_search_solves_a_nearly_full_board():
    rows = ["O.XOXOX", "O.XXOXX", "OXOXOXO", "XOXOOOX", "XOOOXXO", "XXOXOXO"]

    data = post("move", board=rows, turn="X", agent="alphabeta", depth="full").json()

    assert data["move"] == 1
    assert data["value"] == 0


def test_compare_runs_minimax_and_alphabeta_on_the_same_position():
    data = post("compare", board=BLOCK, turn="X", depth=3).json()

    mm, ab = data["minimax"], data["alphabeta"]
    assert (mm["move"], mm["value"]) == (ab["move"], ab["value"])
    assert ab["nodes"] < mm["nodes"]
    assert data["reduction_pct"] == round(100 * (1 - ab["nodes"] / mm["nodes"]), 1)


def test_positions_lists_the_saved_cases():
    data = client.get("/api/positions").json()

    assert [position["id"] for position in data] == ["initial", "limit", "tactical", "terminal"]
    assert data[2]["board"] == BLOCK


def test_state_reports_the_winning_cells():
    rows = ["......."] * 4 + ["OOO....", "XXX...."]

    data = post("state", board=rows, turn="X", column=3).json()

    assert data["winning_cells"] == [[5, 0], [5, 1], [5, 2], [5, 3]]
