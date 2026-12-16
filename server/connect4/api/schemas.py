from typing import Literal

from pydantic import BaseModel, Field

MAX_DEPTH = 6
MAX_EMPTY_FOR_FULL_SEARCH = 12


class BoardRequest(BaseModel):
    board: list[str] = Field(description="6 strings of 7 characters, top to bottom: X, O or a dot for empty")
    turn: str = Field(description="Player to move: X or O")


class StateRequest(BoardRequest):
    column: int | None = Field(default=None, description="Column (0 to 6) where the player to move drops a piece")


class CompareRequest(BoardRequest):
    depth: int | Literal["full"] = Field(
        default=3,
        description=f"Search plies (1 to {MAX_DEPTH}) or \"full\" with {MAX_EMPTY_FOR_FULL_SEARCH} or fewer empty cells",
    )


class MoveRequest(CompareRequest):
    agent: Literal["random", "minimax", "alphabeta"] = Field(description="Agent that picks the move")
    seed: int | None = Field(default=None, description="Seed for the random agent, to repeat its moves")
