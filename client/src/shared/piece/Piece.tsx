import type { Player } from "../../api/types.ts";
import { PIECE_COLORS } from "./pieceColors.ts";

export default function Piece({ player, className = "" }: { player: Player; className?: string }) {
  const color = PIECE_COLORS[player];
  return (
    <svg viewBox="0 0 100 100" className={`block ${className}`} aria-hidden="true">
      <circle cx="50" cy="50" r="49" fill={color.dark} />
      <circle cx="50" cy="47" r="46" fill={color.base} />
      <circle cx="50" cy="50" r="30" fill={color.dark} />
      <circle cx="50" cy="52" r="27" fill={color.light} opacity="0.55" />
      <path d="M17 36a36 36 0 0 1 48-20" fill="none" stroke="#fff" strokeOpacity="0.7" strokeWidth="7" strokeLinecap="round" />
      <text x="50" y="63" textAnchor="middle" fontSize="36" fontWeight="800" fill="#0b1530">{player}</text>
    </svg>
  );
}
