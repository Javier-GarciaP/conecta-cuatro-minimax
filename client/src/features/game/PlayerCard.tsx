import type { Player } from "../../api/types.ts";
import Avatar from "../../shared/avatar/Avatar.tsx";
import type { AvatarKind } from "../../shared/avatar/Avatar.tsx";
import Piece from "../../shared/piece/Piece.tsx";

interface PlayerCardProps {
  kind: AvatarKind;
  piece: Player;
  role: string;
  name: string;
  active: boolean;
  reverse?: boolean;
}

export default function PlayerCard({ kind, piece, role, name, active, reverse = false }: PlayerCardProps) {
  return (
    <div
      className={`flex min-w-0 items-center gap-3 rounded-2xl border-2 p-2.5 ${reverse ? "flex-row-reverse text-right" : ""} ${
        active ? "border-amber-300 bg-white/10" : "border-transparent bg-white/5"
      }`}
    >
      <Avatar kind={kind} className="size-12 shrink-0 2xl:size-16" />
      <div className="min-w-0 flex-1">
        <p className="truncate text-xs font-semibold text-slate-400 sm:text-sm">{role}</p>
        <p className="truncate font-display text-base font-semibold sm:text-lg 2xl:text-xl">{name}</p>
      </div>
      <Piece player={piece} className="hidden size-7 shrink-0 sm:block 2xl:size-9" />
    </div>
  );
}
