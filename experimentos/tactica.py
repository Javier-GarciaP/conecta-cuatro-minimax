"""Métrica particular. Genera resultados/tactica.csv y resultados/columnas.csv.

Uso: python experimentos/tactica.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))

from connect4.agents.alphabeta import AlphaBetaAgent  # noqa: E402
from connect4.agents.minimax import MinimaxAgent  # noqa: E402
from connect4.agents.random_agent import RandomAgent  # noqa: E402
from connect4.experiments import measure, write_csv  # noqa: E402
from connect4.tactics import (COLUMN_FIELDS, METRIC_FIELDS, positions_by_legal_moves,  # noqa: E402
                              tactical_cases, tactics_metric)

SEED = 1
CASES = 100
DEPTHS = [2, 3]


def main():
    wins, blocks = tactical_cases(CASES, SEED)
    agents = [("aleatorio", "", RandomAgent(SEED))]
    for depth in DEPTHS:
        agents += [("minimax", depth, MinimaxAgent(depth)), ("alfabeta", depth, AlphaBetaAgent(depth))]
    metric = tactics_metric(agents, wins, blocks)
    write_csv(metric, ROOT / "resultados" / "tactica.csv", METRIC_FIELDS)

    costs = []
    for legal, board in sorted(positions_by_legal_moves(SEED).items()):
        for depth in DEPTHS:
            for name, agent in (("minimax", MinimaxAgent(depth)), ("alfabeta", AlphaBetaAgent(depth))):
                d = measure(agent, board, repeats=3)
                costs.append({"columnas_legales": legal, "profundidad": depth, "agente": name,
                              "jugada": d.column, "nodos": d.nodes, "podas": d.pruned,
                              "tiempo_ms": round(d.time_ms, 3)})
    write_csv(costs, ROOT / "resultados" / "columnas.csv", COLUMN_FIELDS)

    for row in metric:
        print(f"{row['agente']:9} prof {row['profundidad']!s:1} {row['tipo']:8} "
              f"{row['aciertos']}/{row['casos']} ({row['porcentaje']}%)")


if __name__ == "__main__":
    main()
