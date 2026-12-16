from pathlib import Path

from connect4.analysis.experiments import compare_decisions, write_csv
from connect4.game.positions import load_all

ROOT = Path(__file__).resolve().parent

DEPTHS = [2, 3]


def main():
    rows = compare_decisions(load_all(ROOT.parent / "positions"), DEPTHS, repeats=3)
    output = ROOT / "results" / "decisions.csv"
    write_csv(rows, output)
    print(f"{len(rows)} rows written to {output}")


if __name__ == "__main__":
    main()
