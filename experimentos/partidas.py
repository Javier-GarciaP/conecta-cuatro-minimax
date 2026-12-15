import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.experiments import GAME_FIELDS, run_games, summarize, write_csv

DEPTH = 3


def main():
    agents = [("minimax", DEPTH, MinimaxAgent(DEPTH)), ("alfabeta", DEPTH, AlphaBetaAgent(DEPTH))]
    rows = run_games(agents, games=10, first_seed=1)
    output = ROOT / "resultados" / "partidas.csv"
    write_csv(rows, output, GAME_FIELDS)
    print(f"{len(rows)} partidas escritas en {output}")
    for name, summary in summarize(rows).items():
        print(f"{name}: {summary['victoria']}V {summary['empate']}E {summary['derrota']}D de {summary['total']} "
              f"({summary['victoria_pct']}% / {summary['empate_pct']}% / {summary['derrota_pct']}%)")


if __name__ == "__main__":
    main()
