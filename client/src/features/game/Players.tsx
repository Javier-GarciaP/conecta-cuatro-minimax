import type { AgentName, Player } from "../../api/types.ts";
import { AGENT_NAMES } from "../../shared/agentNames.ts";
import PlayerCard from "./PlayerCard.tsx";

interface PlayersProps {
  agent: AgentName;
  human: Player;
  turn: Player;
  over: boolean;
}

export default function Players({ agent, human, turn, over }: PlayersProps) {
  const ai: Player = human === "X" ? "O" : "X";
  return (
    <div className="grid grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)] items-center gap-3">
      <PlayerCard kind={agent} piece={ai} role="Opponent (AI)" name={AGENT_NAMES[agent]} active={!over && turn === ai} />
      <span className="rounded-xl bg-violet-600 px-3 py-1.5 font-display text-xl font-bold shadow-lg">VS</span>
      <PlayerCard kind="person" piece={human} role="Player" name="You" active={!over && turn === human} reverse />
    </div>
  );
}
