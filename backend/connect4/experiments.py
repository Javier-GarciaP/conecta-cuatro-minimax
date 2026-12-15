import csv
import statistics
from dataclasses import replace

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.agents.random_agent import RandomAgent
from connect4.board import Board

GAME_FIELDS = ["agente", "profundidad", "lado", "semilla", "resultado"]
FIELDS = ["posicion", "profundidad", "agente", "jugada", "valor", "nodos", "podas", "tiempo_ms", "reduccion_pct"]


def measure(agent, board, repeats=3):
    """Decide `repeats` veces y devuelve la decisión con la mediana del tiempo."""
    decisions = [agent.decide(board) for _ in range(repeats)]
    return replace(decisions[0], time_ms=statistics.median(d.time_ms for d in decisions))


def compare_decisions(positions, depths, repeats=3):
    """Corre Minimax y alfa-beta en cada posición y profundidad; una fila por agente."""
    rows = []
    for position in positions:
        for depth in depths:
            mm = measure(MinimaxAgent(depth), position.board, repeats)
            ab = measure(AlphaBetaAgent(depth), position.board, repeats)
            reduction = round(100 * (1 - ab.nodes / mm.nodes), 1)
            rows.append(_row(position.id, depth, "minimax", mm, ""))
            rows.append(_row(position.id, depth, "alfabeta", ab, reduction))
    return rows


def _row(position_id, depth, agent, decision, reduction):
    return {
        "posicion": position_id,
        "profundidad": depth,
        "agente": agent,
        "jugada": "" if decision.column is None else decision.column,
        "valor": decision.value,
        "nodos": decision.nodes,
        "podas": decision.pruned,
        "tiempo_ms": round(decision.time_ms, 3),
        "reduccion_pct": reduction,
    }


def write_csv(rows, path, fields=FIELDS):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def play_game(agent, opponent, agent_side):
    """Juega una partida completa. Resultado desde el punto de vista de `agent`."""
    players = {agent_side: agent, ("O" if agent_side == "X" else "X"): opponent}
    board = Board.empty()
    while board.winner() is None and not board.is_draw():
        board = board.drop(players[board.turn].choose(board))
    winner = board.winner()
    if winner is None:
        return "empate"  # tablero lleno: el límite de las reglas
    return "victoria" if winner == agent_side else "derrota"


def run_games(agents, games=10, first_seed=1):
    """Cada agente de búsqueda juega `games` partidas contra un aleatorio.

    La mitad como X y la otra mitad como O. `agents` es una lista de
    (nombre, profundidad, agente). La semilla de la partida i es first_seed + i.
    """
    rows = []
    for name, depth, agent in agents:
        for i in range(games):
            side = "X" if i < games // 2 else "O"
            seed = first_seed + i
            result = play_game(agent, RandomAgent(seed), side)
            rows.append({"agente": name, "profundidad": depth, "lado": side,
                         "semilla": seed, "resultado": result})
    return rows


def summarize(rows):
    """Conteo y porcentaje de victorias, empates y derrotas por agente."""
    summary = {}
    for row in rows:
        entry = summary.setdefault(row["agente"], {"victoria": 0, "empate": 0, "derrota": 0, "total": 0})
        entry[row["resultado"]] += 1
        entry["total"] += 1
    for entry in summary.values():
        for result in ("victoria", "empate", "derrota"):
            entry[f"{result}_pct"] = round(100 * entry[result] / entry["total"], 1)
    return summary
