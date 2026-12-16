from pathlib import Path

from connect4.agents.minimax import MinimaxAgent
from connect4.analysis.bfs import bfs_levels
from connect4.analysis.experiments import write_csv
from connect4.game.positions import load_position

ROOT = Path(__file__).resolve().parent

FIELDS = ["position", "max_depth", "level", "bfs_nodes", "bfs_total", "minimax_nodes"]


def main():
    position = load_position(ROOT.parent / "positions" / "tactical.json")
    rows = []
    for depth in (2, 3):
        levels = bfs_levels(position.board, depth)
        minimax = MinimaxAgent(depth).decide(position.board).nodes
        rows += [{"position": position.id, "max_depth": depth, "level": level,
                  "bfs_nodes": count, "bfs_total": sum(levels), "minimax_nodes": minimax}
                 for level, count in enumerate(levels)]
    write_csv(rows, ROOT / "results" / "bfs.csv", FIELDS)
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
