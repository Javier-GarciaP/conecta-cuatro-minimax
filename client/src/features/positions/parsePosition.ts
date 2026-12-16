import type { Player } from "../../api/types.ts";

export function parsePosition(text: string): { board: string[]; turn: Player } {
  let parsedPosition;
  try {
    parsedPosition = JSON.parse(text);
  } catch {
    throw new Error("the file is not valid JSON");
  }
  const { board, turn } = parsedPosition ?? {};
  if (!Array.isArray(board) || !board.every((row) => typeof row === "string") || (turn !== "X" && turn !== "O")) {
    throw new Error('the JSON needs "board" (a list of strings) and "turn" (X or O)');
  }
  return { board, turn };
}
