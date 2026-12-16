from pathlib import Path

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.agents.random_agent import RandomAgent
from connect4.analysis.experiments import measure, write_csv
from connect4.analysis.tactics import (COLUMN_FIELDS, METRIC_FIELDS, positions_by_legal_moves,
                                       tactical_cases, tactics_metric)

ROOT = Path(__file__).resolve().parent

SEED = 1
CASES = 100
DEPTHS = [2, 3]


def main():
    wins, blocks = tactical_cases(CASES, SEED)
    agents = [("random", "", RandomAgent(SEED))]
    for depth in DEPTHS:
        agents += [("minimax", depth, MinimaxAgent(depth)), ("alphabeta", depth, AlphaBetaAgent(depth))]
    metric = tactics_metric(agents, wins, blocks)
    write_csv(metric, ROOT / "results" / "tactics.csv", METRIC_FIELDS)

    costs = []
    for legal, board in sorted(positions_by_legal_moves(SEED).items()):
        for depth in DEPTHS:
            for name, agent in (("minimax", MinimaxAgent(depth)), ("alphabeta", AlphaBetaAgent(depth))):
                decision = measure(agent, board, repeats=3)
                costs.append({"legal_columns": legal, "depth": depth, "agent": name,
                              "move": decision.column, "nodes": decision.nodes, "prunes": decision.pruned,
                              "time_ms": round(decision.time_ms, 3)})
    write_csv(costs, ROOT / "results" / "columns.csv", COLUMN_FIELDS)

    for row in metric:
        print(f"{row['agent']:9} depth {row['depth']!s:1} {row['kind']:8} "
              f"{row['hits']}/{row['cases']} ({row['percentage']}%)")


if __name__ == "__main__":
    main()
