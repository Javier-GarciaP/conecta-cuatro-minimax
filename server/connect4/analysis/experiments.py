import csv
import statistics
from dataclasses import replace
from pathlib import Path

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.agents.random_agent import RandomAgent
from connect4.game.board import Board

GAME_FIELDS = ["agent", "depth", "side", "seed", "result"]
FIELDS = ["position", "depth", "agent", "move", "value", "nodes", "prunes", "time_ms", "reduction_pct"]


def measure(agent, board, repeats=3):
    decisions = [agent.decide(board) for _ in range(repeats)]
    return replace(decisions[0], time_ms=statistics.median(decision.time_ms for decision in decisions))


def compare_decisions(positions, depths, repeats=3):
    rows = []
    for position in positions:
        for depth in depths:
            mm = measure(MinimaxAgent(depth), position.board, repeats)
            ab = measure(AlphaBetaAgent(depth), position.board, repeats)
            reduction = round(100 * (1 - ab.nodes / mm.nodes), 1)
            rows.append(_row(position.id, depth, "minimax", mm, ""))
            rows.append(_row(position.id, depth, "alphabeta", ab, reduction))
    return rows


def _row(position_id, depth, agent, decision, reduction):
    return {
        "position": position_id,
        "depth": depth,
        "agent": agent,
        "move": "" if decision.column is None else decision.column,
        "value": decision.value,
        "nodes": decision.nodes,
        "prunes": decision.pruned,
        "time_ms": round(decision.time_ms, 3),
        "reduction_pct": reduction,
    }


def write_csv(rows, path, fields=FIELDS):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def play_game(agent, opponent, agent_side):
    players = {agent_side: agent, ("O" if agent_side == "X" else "X"): opponent}
    board = Board.empty()
    while board.winner() is None and not board.is_draw():
        board = board.drop(players[board.turn].choose(board))
    winner = board.winner()
    if winner is None:
        return "draw"
    return "win" if winner == agent_side else "loss"


def run_games(agents, games=10, first_seed=1):
    rows = []
    for name, depth, agent in agents:
        for game_index in range(games):
            side = "X" if game_index < games // 2 else "O"
            seed = first_seed + game_index
            result = play_game(agent, RandomAgent(seed), side)
            rows.append({"agent": name, "depth": depth, "side": side,
                         "seed": seed, "result": result})
    return rows


def summarize(rows):
    summary = {}
    for row in rows:
        entry = summary.setdefault(row["agent"], {"win": 0, "draw": 0, "loss": 0, "total": 0})
        entry[row["result"]] += 1
        entry["total"] += 1
    for entry in summary.values():
        for result in ("win", "draw", "loss"):
            entry[f"{result}_pct"] = round(100 * entry[result] / entry["total"], 1)
    return summary
