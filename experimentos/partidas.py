"""10 partidas por agente de búsqueda contra el aleatorio (5 por lado, semillas 1 a 10).

Genera resultados/partidas.csv. Uso: python experimentos/partidas.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))

from connect4.agents.alphabeta import AlphaBetaAgent  # noqa: E402
from connect4.agents.minimax import MinimaxAgent  # noqa: E402
from connect4.experiments import GAME_FIELDS, run_games, summarize, write_csv  # noqa: E402

DEPTH = 3


def main():
    agents = [("minimax", DEPTH, MinimaxAgent(DEPTH)), ("alfabeta", DEPTH, AlphaBetaAgent(DEPTH))]
    rows = run_games(agents, games=10, first_seed=1)
    output = ROOT / "resultados" / "partidas.csv"
    write_csv(rows, output, GAME_FIELDS)
    print(f"{len(rows)} partidas escritas en {output}")
    for name, s in summarize(rows).items():
        print(f"{name}: {s['victoria']}V {s['empate']}E {s['derrota']}D de {s['total']} "
              f"({s['victoria_pct']}% / {s['empate_pct']}% / {s['derrota_pct']}%)")


if __name__ == "__main__":
    main()
