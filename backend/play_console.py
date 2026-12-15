"""Partida por consola: aleatorio (X) contra aleatorio (O). Uso: python play_console.py [semilla]"""
import sys

from connect4.board import Board
from connect4.agents.random_agent import RandomAgent


def show(board):
    for row in board.cells:
        print(" ".join(row))
    print("0 1 2 3 4 5 6\n")


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    agents = {"X": RandomAgent(seed), "O": RandomAgent(seed + 1)}
    board = Board.empty()
    while board.winner() is None and not board.is_draw():
        col = agents[board.turn].choose(board)
        print(f"{board.turn} juega columna {col}")
        board = board.drop(col)
    show(board)
    print("Ganador:", board.winner() or "empate")


if __name__ == "__main__":
    main()
