import type { GameState, Player } from "../../api/types.ts";

export function statusText(game: GameState, human: Player, busy: boolean, played: boolean): string {
  if (game.winner && !played) return `Finished position: ${game.winner} won`;
  if (game.winner) return game.winner === human ? "You won!" : "The AI won";
  if (game.draw) return "Draw: the board is full";
  if (game.turn === human) return "Your turn";
  return busy ? "The AI is thinking" : "AI's turn";
}
