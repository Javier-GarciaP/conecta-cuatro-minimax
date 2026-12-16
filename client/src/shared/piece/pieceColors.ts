import type { Player } from "../../api/types.ts";

export const PIECE_COLORS: Record<Player, { base: string; light: string; dark: string }> = {
  X: { base: "#f97316", light: "#fdba74", dark: "#c2410c" },
  O: { base: "#22d3ee", light: "#a5f3fc", dark: "#0e7490" },
};
