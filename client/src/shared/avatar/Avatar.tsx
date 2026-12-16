import type { ReactNode } from "react";

import type { AgentName } from "../../api/types.ts";
import DieArt from "./DieArt.tsx";
import PersonArt from "./PersonArt.tsx";
import TreeArt from "./TreeArt.tsx";

export type AvatarKind = AgentName | "person";

const AVATARS: Record<AvatarKind, { background: string; art: ReactNode }> = {
  random: { background: "#7c3aed", art: <DieArt /> },
  minimax: { background: "#1d4ed8", art: <TreeArt /> },
  alphabeta: { background: "#0f766e", art: <TreeArt pruned /> },
  person: { background: "#b45309", art: <PersonArt /> },
};

export default function Avatar({ kind, className = "" }: { kind: AvatarKind; className?: string }) {
  const { background, art } = AVATARS[kind];
  return (
    <svg viewBox="0 0 80 80" className={`block ${className}`} aria-hidden="true">
      <rect width="80" height="80" rx="18" fill={background} />
      {art}
    </svg>
  );
}
