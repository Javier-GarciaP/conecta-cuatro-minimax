import { request } from "./request.ts";
import type { BoardRequest, Comparison, GameSettings, GameState, MoveResponse, Player, SavedPosition } from "./types.ts";

export const api = {
  state: (board: string[], turn: Player, column?: number) => request<GameState>("state", { board, turn, column }),
  move: (body: BoardRequest & GameSettings) => request<MoveResponse>("move", body),
  compare: (body: BoardRequest & Pick<GameSettings, "depth">) => request<Comparison>("compare", body),
  positions: () => request<SavedPosition[]>("positions"),
};
