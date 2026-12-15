import csv
from pathlib import Path

from connect4.agents.minimax import Decision
from connect4.board import Board
from connect4.experiments import FIELDS, compare_decisions, measure, write_csv
from connect4.positions import load_all

POSITIONS_DIR = Path(__file__).resolve().parents[2] / "experimentos" / "posiciones"


class FakeAgent:
    """Agente falso: devuelve tiempos conocidos para probar la mediana."""

    def __init__(self, times):
        self.times = iter(times)

    def decide(self, board):
        return Decision(column=3, value=0, nodes=10, pruned=0, time_ms=next(self.times))


def test_measure_reports_the_median_time_of_the_runs():
    decision = measure(FakeAgent([5.0, 1.0, 3.0]), Board.empty(), repeats=3)

    assert decision.time_ms == 3.0
    assert decision.nodes == 10


def test_one_row_per_position_depth_and_agent():
    rows = compare_decisions(load_all(POSITIONS_DIR), depths=[2, 3], repeats=1)

    assert len(rows) == 4 * 2 * 2
    assert set(rows[0]) == set(FIELDS)


def test_alphabeta_row_matches_minimax_move_and_value_and_reports_reduction():
    rows = compare_decisions(load_all(POSITIONS_DIR), depths=[3], repeats=1)
    tactica = {r["agente"]: r for r in rows if r["posicion"] == "tactica"}
    mm, ab = tactica["minimax"], tactica["alfabeta"]

    assert (ab["jugada"], ab["valor"]) == (mm["jugada"], mm["valor"])
    assert ab["nodos"] < mm["nodos"]
    assert ab["reduccion_pct"] == round(100 * (1 - ab["nodos"] / mm["nodos"]), 1)
    assert mm["reduccion_pct"] == ""  # la reducción solo aplica a alfa-beta


def test_terminal_position_has_no_move():
    rows = compare_decisions(load_all(POSITIONS_DIR), depths=[2], repeats=1)
    terminal = [r for r in rows if r["posicion"] == "terminal"]

    assert all(r["jugada"] == "" and r["nodos"] == 1 for r in terminal)


def test_write_csv_creates_header_and_rows(tmp_path):
    rows = compare_decisions(load_all(POSITIONS_DIR), depths=[2], repeats=1)
    path = tmp_path / "decisiones.csv"

    write_csv(rows, path)

    with open(path, encoding="utf-8", newline="") as file:
        read = list(csv.DictReader(file))
    assert list(read[0].keys()) == FIELDS
    assert len(read) == len(rows)
