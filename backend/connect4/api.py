"""API sin estado: cada petición trae el tablero completo.

Ejecutar desde backend/: .venv/bin/uvicorn connect4.api:app --reload
"""
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.agents.random_agent import RandomAgent
from connect4.board import EMPTY
from connect4.positions import build_board, load_all

POSITIONS_DIR = Path(__file__).resolve().parents[2] / "experimentos" / "posiciones"
SEARCH_AGENTS = {"minimax": MinimaxAgent, "alfabeta": AlphaBetaAgent}
MAX_DEPTH = 6  # Minimax con más profundidad tarda demasiado para jugar
MAX_EMPTY_FOR_FULL_SEARCH = 12

app = FastAPI(title="Conecta cuatro")


class BoardRequest(BaseModel):
    tablero: list[str]
    turno: str


class StateRequest(BoardRequest):
    columna: int | None = None


class CompareRequest(BoardRequest):
    profundidad: int | Literal["completa"] = 3


class MoveRequest(CompareRequest):
    agente: Literal["aleatorio", "minimax", "alfabeta"]
    semilla: int | None = None


@app.exception_handler(ValueError)
def invalid_request(request: Request, error: ValueError):
    return JSONResponse(status_code=400, content={"detail": str(error)})


def state_of(board):
    winner = board.winner()
    draw = board.is_draw()
    return {
        "tablero": ["".join(row) for row in board.cells],
        "turno": board.turn,
        "ganador": winner,
        "empate": draw,
        "ganadoras": board.winning_cells(),
        "legales": [] if winner or draw else board.legal_moves(),
    }


def open_board(request):
    board = build_board(request.tablero, request.turno)
    if board.winner() or board.is_draw():
        raise HTTPException(400, "la partida ya terminó")
    return board


def resolve_depth(depth, board):
    if depth == "completa":
        empty = sum(row.count(EMPTY) for row in board.cells)
        if empty > MAX_EMPTY_FOR_FULL_SEARCH:
            raise HTTPException(400, f"búsqueda completa solo con {MAX_EMPTY_FOR_FULL_SEARCH} "
                                     f"casillas libres o menos (hay {empty})")
        return empty
    if not 1 <= depth <= MAX_DEPTH:
        raise HTTPException(400, f"la profundidad debe estar entre 1 y {MAX_DEPTH}")
    return depth


def metrics_of(decision):
    return {"jugada": decision.column, "valor": decision.value, "nodos": decision.nodes,
            "podas": decision.pruned, "tiempo_ms": round(decision.time_ms, 3)}


@app.post("/api/state")
def state(request: StateRequest):
    """Valida un tablero y, si se envía columna, aplica la jugada."""
    board = build_board(request.tablero, request.turno)
    if request.columna is not None:
        board = open_board(request).drop(request.columna)
    return state_of(board)


@app.post("/api/move")
def move(request: MoveRequest):
    board = open_board(request)
    if request.agente == "aleatorio":
        column = RandomAgent(request.semilla).choose(board)
        metrics = {"jugada": column, "valor": None, "nodos": None, "podas": None, "tiempo_ms": None}
    else:
        depth = resolve_depth(request.profundidad, board)
        decision = SEARCH_AGENTS[request.agente](depth).decide(board)
        column = decision.column
        metrics = metrics_of(decision)
    return {**metrics, "estado": state_of(board.drop(column))}


@app.post("/api/compare")
def compare(request: CompareRequest):
    """Minimax y alfa-beta sobre la misma posición, sin jugarla."""
    board = open_board(request)
    depth = resolve_depth(request.profundidad, board)
    results = {name: agent(depth).decide(board) for name, agent in SEARCH_AGENTS.items()}
    reduction = 100 * (1 - results["alfabeta"].nodes / results["minimax"].nodes)
    return {**{name: metrics_of(d) for name, d in results.items()},
            "reduccion_pct": round(reduction, 1)}


@app.get("/api/positions")
def positions():
    return [{"id": p.id, "descripcion": p.description, "turno": p.board.turn,
             "tablero": state_of(p.board)["tablero"], "esperado": p.expected}
            for p in load_all(POSITIONS_DIR)]


# en producción la misma API sirve la web compilada (una sola URL); va al final
DIST_DIR = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if DIST_DIR.is_dir():
    app.mount("/", StaticFiles(directory=DIST_DIR, html=True))
