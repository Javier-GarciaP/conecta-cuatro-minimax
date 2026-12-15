from fastapi.testclient import TestClient

from connect4.api import app

client = TestClient(app)
EMPTY = ["......."] * 6
BLOCK = ["......."] * 4 + ["X......", "X.X.OOO"]  # X debe bloquear en la 3


def post(path, **body):
    return client.post(f"/api/{path}", json=body)


def test_move_returns_column_and_metrics():
    response = post("move", tablero=BLOCK, turno="X", agente="alfabeta", profundidad=3)

    assert response.status_code == 200
    data = response.json()
    assert data["jugada"] == 3
    assert {"valor", "nodos", "podas", "tiempo_ms"} <= set(data)


def test_move_returns_the_board_after_the_ai_plays():
    data = post("move", tablero=BLOCK, turno="X", agente="minimax", profundidad=2).json()

    assert data["estado"]["tablero"][5] == "X.XXOOO"
    assert data["estado"]["turno"] == "O"


def test_random_agent_reports_no_search_metrics():
    data = post("move", tablero=EMPTY, turno="X", agente="aleatorio", profundidad=2, semilla=1).json()

    assert data["jugada"] in range(7)
    assert data["nodos"] is None


def test_state_applies_the_human_move_and_reports_the_winner():
    rows = ["......."] * 4 + ["OOO....", "XXX...."]

    data = post("state", tablero=rows, turno="X", columna=3).json()

    assert data["ganador"] == "X"
    assert data["legales"] == []  # la partida terminó: no hay más jugadas


def test_state_without_column_only_validates_a_loaded_position():
    data = post("state", tablero=EMPTY, turno="X").json()

    assert data["legales"] == [0, 1, 2, 3, 4, 5, 6]
    assert data["ganador"] is None
    assert data["empate"] is False


def test_invalid_board_is_rejected_with_a_message():
    rows = ["......."] * 6
    rows[2] = "...X..."

    response = post("state", tablero=rows, turno="O")

    assert response.status_code == 400
    assert "flotante" in response.json()["detail"]


def test_unknown_symbol_is_rejected():
    rows = ["......."] * 5 + ["Z......"]

    assert post("state", tablero=rows, turno="X").status_code == 400


def test_illegal_column_is_rejected():
    response = post("state", tablero=EMPTY, turno="X", columna=9)

    assert response.status_code == 400


def test_move_on_a_finished_game_is_rejected():
    rows = ["......."] * 4 + ["OOO....", "XXXX..."]

    response = post("move", tablero=rows, turno="O", agente="minimax", profundidad=2)

    assert response.status_code == 400


def test_full_search_is_rejected_when_too_many_cells_are_empty():
    response = post("move", tablero=EMPTY, turno="X", agente="alfabeta", profundidad="completa")

    assert response.status_code == 400


def test_full_search_solves_a_nearly_full_board():
    rows = ["O.XOXOX", "O.XXOXX", "OXOXOXO", "XOXOOOX", "XOOOXXO", "XXOXOXO"]

    data = post("move", tablero=rows, turno="X", agente="alfabeta", profundidad="completa").json()

    assert data["jugada"] == 1
    assert data["valor"] == 0  # empate seguro


def test_compare_runs_minimax_and_alphabeta_on_the_same_position():
    data = post("compare", tablero=BLOCK, turno="X", profundidad=3).json()

    mm, ab = data["minimax"], data["alfabeta"]
    assert (mm["jugada"], mm["valor"]) == (ab["jugada"], ab["valor"])
    assert ab["nodos"] < mm["nodos"]
    assert data["reduccion_pct"] == round(100 * (1 - ab["nodos"] / mm["nodos"]), 1)


def test_positions_lists_the_saved_cases():
    data = client.get("/api/positions").json()

    assert [p["id"] for p in data] == ["inicial", "limite", "tactica", "terminal"]
    assert data[2]["tablero"] == BLOCK


def test_state_reports_the_winning_cells():
    rows = ["......."] * 4 + ["OOO....", "XXX...."]

    data = post("state", tablero=rows, turno="X", columna=3).json()

    assert data["ganadoras"] == [[5, 0], [5, 1], [5, 2], [5, 3]]
