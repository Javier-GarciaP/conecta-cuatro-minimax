from pathlib import Path

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.analysis.experiments import GAME_FIELDS, run_games, summarize, write_csv

ROOT = Path(__file__).resolve().parent

DEPTH = 3


def main():
    agents = [("minimax", DEPTH, MinimaxAgent(DEPTH)), ("alphabeta", DEPTH, AlphaBetaAgent(DEPTH))]
    rows = run_games(agents, games=10, first_seed=1)
    output = ROOT / "results" / "games.csv"
    write_csv(rows, output, GAME_FIELDS)
    print(f"{len(rows)} games written to {output}")
    for name, summary in summarize(rows).items():
        print(f"{name}: {summary['win']}W {summary['draw']}D {summary['loss']}L of {summary['total']} "
              f"({summary['win_pct']}% / {summary['draw_pct']}% / {summary['loss_pct']}%)")


if __name__ == "__main__":
    main()
