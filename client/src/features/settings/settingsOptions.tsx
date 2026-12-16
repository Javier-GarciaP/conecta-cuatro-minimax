import type { AgentName, Depth, Player } from "../../api/types.ts";
import { AGENT_NAMES } from "../../shared/agentNames.ts";
import Avatar from "../../shared/avatar/Avatar.tsx";
import type { ChoiceOption } from "../../shared/Choice.tsx";
import Piece from "../../shared/piece/Piece.tsx";
import DepthLevels from "./DepthLevels.tsx";
import { MAX_EMPTY_FOR_FULL_SEARCH } from "./fullSearch.ts";

const AGENT_HINTS: Record<AgentName, string> = {
  random: "Picks at random",
  minimax: "Explores the whole tree",
  alphabeta: "Prunes useless branches",
};

export const AGENT_OPTIONS: ChoiceOption<AgentName>[] = (["random", "minimax", "alphabeta"] as const).map((agent) => ({
  value: agent,
  label: AGENT_NAMES[agent],
  hint: AGENT_HINTS[agent],
  image: <Avatar kind={agent} className="size-14" />,
}));

export const DEPTH_OPTIONS: ChoiceOption<Depth>[] = [
  ...[1, 2, 3, 4, 5, 6].map((depth) => ({ value: depth, label: depth, image: <DepthLevels count={depth} /> })),
  {
    value: "full",
    label: "Full",
    hint: `Full search: only with ${MAX_EMPTY_FOR_FULL_SEARCH} or fewer empty cells`,
    image: <span className="flex h-6 items-center text-xl font-bold text-amber-300" aria-hidden="true">∞</span>,
  },
];

export const SIDE_OPTIONS: ChoiceOption<Player>[] = [
  { value: "X", label: "You start", image: <Piece player="X" className="size-12" /> },
  { value: "O", label: "AI starts", image: <Piece player="O" className="size-12" /> },
];
