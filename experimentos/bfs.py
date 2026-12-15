import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))

from connect4.agents.minimax import MinimaxAgent
from connect4.bfs import bfs_levels
from connect4.experiments import write_csv
from connect4.positions import load_position

FIELDS = ["posicion", "profundidad_maxima", "nivel", "nodos_bfs", "total_bfs", "nodos_minimax"]


def main():
    position = load_position(ROOT / "posiciones" / "tactica.json")
    rows = []
    for depth in (2, 3):
        levels = bfs_levels(position.board, depth)
        minimax = MinimaxAgent(depth).decide(position.board).nodes
        rows += [{"posicion": position.id, "profundidad_maxima": depth, "nivel": level,
                  "nodos_bfs": count, "total_bfs": sum(levels), "nodos_minimax": minimax}
                 for level, count in enumerate(levels)]
    write_csv(rows, ROOT / "resultados" / "bfs.csv", FIELDS)
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
