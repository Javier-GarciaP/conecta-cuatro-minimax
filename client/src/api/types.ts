export type Player = "X" | "O";
export type AgentName = "random" | "minimax" | "alphabeta";
export type Depth = number | "full";

export interface GameSettings {
  agent: AgentName;
  depth: Depth;
}

export interface BoardRequest {
  board: string[];
  turn: Player;
}

export interface GameState {
  board: string[];
  turn: Player;
  winner: Player | null;
  draw: boolean;
  winning_cells: [number, number][];
  legal_moves: number[];
}

export interface DecisionMetrics {
  move: number | null;
  value: number | null;
  nodes: number | null;
  prunes: number | null;
  time_ms: number | null;
}

export interface MoveResponse extends DecisionMetrics {
  state: GameState;
}

export interface Comparison {
  minimax: DecisionMetrics;
  alphabeta: DecisionMetrics;
  reduction_pct: number;
}

export interface SavedPosition {
  id: string;
  description: string;
  turn: Player;
  board: string[];
  expected: Record<string, number | string>;
}
