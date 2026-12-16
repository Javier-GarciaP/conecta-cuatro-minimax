import { useCallback, useRef, useState } from "react";

import { api } from "../../api/client.ts";
import type { AgentName, Comparison, DecisionMetrics, GameSettings, GameState, Player } from "../../api/types.ts";
import { isFullSearchAvailable } from "../settings/fullSearch.ts";
import { EMPTY_BOARD, INITIAL_GAME } from "./initialGame.ts";
import { waitForDrop } from "./waitForDrop.ts";

export type LastDecision = DecisionMetrics & { agent: AgentName };
type Alive = () => boolean;

const DEFAULT_DEPTH = 3;

export function useGame() {
  const [settings, setSettings] = useState<GameSettings>({ agent: "alphabeta", depth: DEFAULT_DEPTH });
  const [game, setGame] = useState<GameState>(INITIAL_GAME);
  const [human, setHuman] = useState<Player>("X");
  const [last, setLast] = useState<LastDecision | null>(null);
  const [comparison, setComparison] = useState<Comparison | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const version = useRef(0);

  const run = useCallback(async (task: (alive: Alive) => Promise<void>) => {
    const mine = version.current;
    setBusy(true);
    setError("");
    try {
      await task(() => mine === version.current);
    } catch (problem) {
      if (mine === version.current) setError(problem instanceof Error ? problem.message : String(problem));
    } finally {
      if (mine === version.current) setBusy(false);
    }
  }, []);

  const playAi = async (state: GameState, alive: Alive, aiSettings: GameSettings = settings) => {
    const { state: nextState, ...metrics } = await api.move({
      board: state.board,
      turn: state.turn,
      ...aiSettings,
    });
    if (!alive()) return;
    setGame(nextState);
    setLast({ ...metrics, agent: aiSettings.agent });
  };

  const load = (board: string[], turn: Player, humanSide: Player = turn) => {
    version.current += 1;
    const fullSearchBlocked = settings.depth === "full" && !isFullSearchAvailable(board);
    const loadSettings: GameSettings = fullSearchBlocked ? { ...settings, depth: DEFAULT_DEPTH } : settings;
    setSettings(loadSettings);
    run(async (alive) => {
      const state = await api.state(board, turn);
      if (!alive()) return;
      setGame(state);
      setHuman(humanSide);
      setLast(null);
      setComparison(null);
      if (state.turn !== humanSide && state.legal_moves.length) await playAi(state, alive, loadSettings);
    });
  };

  const reset = (side: Player = human) => load(EMPTY_BOARD, "X", side);

  const play = (column: number) =>
    run(async (alive) => {
      setComparison(null);
      const state = await api.state(game.board, game.turn, column);
      if (!alive()) return;
      setGame(state);
      if (!state.legal_moves.length) return;
      await waitForDrop();
      if (alive()) await playAi(state, alive);
    });

  const retryAi = () =>
    run((alive) => playAi(game, alive));

  const compare = () =>
    run(async (alive) => {
      const result = await api.compare({
        board: game.board,
        turn: game.turn,
        depth: settings.depth,
      });
      if (alive()) setComparison(result);
    });

  return {
    game, human, settings, setSettings, last, comparison, error, setError, busy,
    load, reset, play, retryAi, compare,
  };
}
