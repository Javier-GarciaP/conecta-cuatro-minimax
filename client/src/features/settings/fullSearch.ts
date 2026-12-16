export const MAX_EMPTY_FOR_FULL_SEARCH = 12;

export function isFullSearchAvailable(board: string[]): boolean {
  const emptyCells = [...board.join("")].filter((cell) => cell === ".").length;
  return emptyCells <= MAX_EMPTY_FOR_FULL_SEARCH;
}
