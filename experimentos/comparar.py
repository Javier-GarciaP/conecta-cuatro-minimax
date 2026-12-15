"""Compara Minimax y alfa-beta en las posiciones de prueba y genera resultados/decisiones.csv.

Uso: python experimentos/comparar.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))

from connect4.experiments import compare_decisions, write_csv  # noqa: E402
from connect4.positions import load_all  # noqa: E402

DEPTHS = [2, 3]


def main():
    rows = compare_decisions(load_all(ROOT / "posiciones"), DEPTHS, repeats=3)
    output = ROOT / "resultados" / "decisiones.csv"
    write_csv(rows, output)
    print(f"{len(rows)} filas escritas en {output}")


if __name__ == "__main__":
    main()
