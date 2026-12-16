import type { AgentName } from "../api/types.ts";

export const AGENT_NAMES: Record<AgentName, string> = {
  random: "Random",
  minimax: "Minimax",
  alphabeta: "Alpha-beta",
};
