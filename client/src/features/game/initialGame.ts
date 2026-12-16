import type { GameState } from "../../api/types.ts";

export const EMPTY_BOARD = Array<string>(6).fill(".......");

export const INITIAL_GAME: GameState = {
  board: EMPTY_BOARD,
  turn: "X",
  winner: null,
  draw: false,
  winning_cells: [],
  legal_moves: [0, 1, 2, 3, 4, 5, 6],
};
