import json
from pathlib import Path

import pytest

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.positions import load_position

POSITIONS_DIR = Path(__file__).resolve().parents[2] / "experimentos" / "posiciones"
ALL_FILES = sorted(POSITIONS_DIR.glob("*.json"))


def write_position(tmp_path, rows, turn="X"):
    path = tmp_path / "pos.json"
    path.write_text(json.dumps({"id": "x", "descripcion": "x", "turno": turn, "tablero": rows, "esperado": {}}))
    return path


def test_the_four_required_positions_exist():
    assert [p.stem for p in ALL_FILES] == ["inicial", "limite", "tactica", "terminal"]


@pytest.mark.parametrize("path", ALL_FILES, ids=lambda p: p.stem)
def test_every_saved_position_is_valid(path):
    position = load_position(path)

    assert position.id == path.stem


def test_loader_builds_the_board_and_turn():
    position = load_position(POSITIONS_DIR / "tactica.json")

    assert position.board.turn == "X"
    assert position.board.cell(row=5, col=2) == "X"
    assert position.board.cell(row=5, col=4) == "O"


def test_loader_rejects_a_floating_piece(tmp_path):
    rows = ["......."] * 6
    rows[2] = "...X..."  # ficha en el aire: debajo no hay nada

    with pytest.raises(ValueError, match="flotante"):
        load_position(write_position(tmp_path, rows, turn="O"))


def test_loader_rejects_piece_counts_that_do_not_match_the_turn(tmp_path):
    rows = ["......."] * 5 + ["XX....."]  # dos X y ninguna O, pero dice que mueve X

    with pytest.raises(ValueError, match="turno"):
        load_position(write_position(tmp_path, rows, turn="X"))


def test_loader_rejects_a_board_with_the_wrong_shape(tmp_path):
    rows = ["......."] * 5 + ["XXX"]

    with pytest.raises(ValueError, match="forma"):
        load_position(write_position(tmp_path, rows))


@pytest.mark.parametrize("agent_class", [MinimaxAgent, AlphaBetaAgent])
@pytest.mark.parametrize("name", ["inicial", "tactica", "limite"])
def test_agents_find_the_expected_move(name, agent_class):
    position = load_position(POSITIONS_DIR / f"{name}.json")

    decision = agent_class(3).decide(position.board)

    assert decision.column == position.expected["jugada"]


def test_terminal_position_has_the_expected_winner():
    position = load_position(POSITIONS_DIR / "terminal.json")

    assert position.board.winner() == position.expected["resultado"]
    assert position.board.legal_moves() != []  # hay columnas libres, pero la partida ya acabó
