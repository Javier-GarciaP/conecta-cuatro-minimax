from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from connect4.agents.alphabeta import AlphaBetaAgent
from connect4.agents.minimax import MinimaxAgent
from connect4.agents.random_agent import RandomAgent
from connect4.api.schemas import (MAX_DEPTH, MAX_EMPTY_FOR_FULL_SEARCH, CompareRequest, MoveRequest,
                                  StateRequest)
from connect4.game.board import EMPTY
from connect4.game.positions import build_board, load_all

POSITIONS_DIR = Path(__file__).resolve().parents[2] / "positions"
SEARCH_AGENTS = {"minimax": MinimaxAgent, "alphabeta": AlphaBetaAgent}

app = FastAPI(
    title="Connect Four",
    description="Stateless API: every request carries the full board. Columns go from 0 to 6.",
)


@app.exception_handler(ValueError)
def invalid_request(request: Request, error: ValueError):
    return JSONResponse(status_code=400, content={"detail": str(error)})


def state_of(board):
    winner = board.winner()
    draw = board.is_draw()
    return {
        "board": ["".join(row) for row in board.cells],
        "turn": board.turn,
        "winner": winner,
        "draw": draw,
        "winning_cells": board.winning_cells(),
        "legal_moves": [] if winner or draw else board.legal_moves(),
    }


def open_board(request):
    board = build_board(request.board, request.turn)
    if board.winner() or board.is_draw():
        raise HTTPException(400, "the game is already over")
    return board


def resolve_depth(depth, board):
    if depth == "full":
        empty = sum(row.count(EMPTY) for row in board.cells)
        if empty > MAX_EMPTY_FOR_FULL_SEARCH:
            raise HTTPException(400, f"full search only with {MAX_EMPTY_FOR_FULL_SEARCH} "
                                     f"or fewer empty cells (there are {empty})")
        return empty
    if not 1 <= depth <= MAX_DEPTH:
        raise HTTPException(400, f"depth must be between 1 and {MAX_DEPTH}")
    return depth


def metrics_of(decision):
    return {"move": decision.column, "value": decision.value, "nodes": decision.nodes,
            "prunes": decision.pruned, "time_ms": round(decision.time_ms, 3)}


@app.post(
    "/api/state",
    summary="Validate a board",
    description="Validates the board and, if a column is sent, plays it and returns the new state.",
)
def state(request: StateRequest):
    board = build_board(request.board, request.turn)
    if request.column is not None:
        board = open_board(request).drop(request.column)
    return state_of(board)


@app.post(
    "/api/move",
    summary="Ask an agent for a move",
    description="The agent picks a column, plays it and returns the state with its search metrics.",
)
def move(request: MoveRequest):
    board = open_board(request)
    if request.agent == "random":
        column = RandomAgent(request.seed).choose(board)
        metrics = {"move": column, "value": None, "nodes": None, "prunes": None, "time_ms": None}
    else:
        depth = resolve_depth(request.depth, board)
        decision = SEARCH_AGENTS[request.agent](depth).decide(board)
        column = decision.column
        metrics = metrics_of(decision)
    return {**metrics, "state": state_of(board.drop(column))}


@app.post(
    "/api/compare",
    summary="Compare Minimax and alpha-beta",
    description="Runs both agents on the same position without playing it and returns metrics and node reduction.",
)
def compare(request: CompareRequest):
    board = open_board(request)
    depth = resolve_depth(request.depth, board)
    results = {name: agent(depth).decide(board) for name, agent in SEARCH_AGENTS.items()}
    reduction = 100 * (1 - results["alphabeta"].nodes / results["minimax"].nodes)
    return {**{name: metrics_of(decision) for name, decision in results.items()},
            "reduction_pct": round(reduction, 1)}


@app.get(
    "/api/positions",
    summary="List test positions",
    description="JSON positions from experiments/positions with their expected result.",
)
def positions():
    return [{"id": position.id, "description": position.description, "turn": position.board.turn,
             "board": state_of(position.board)["board"], "expected": position.expected}
            for position in load_all(POSITIONS_DIR)]


DIST_DIR = Path(__file__).resolve().parents[3] / "client" / "dist"
if DIST_DIR.is_dir():
    app.mount("/", StaticFiles(directory=DIST_DIR, html=True))
