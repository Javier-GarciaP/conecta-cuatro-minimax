import Avatar from "./Avatar.jsx";
import Piece from "./Piece.jsx";

const NAMES = { aleatorio: "Aleatorio", minimax: "Minimax", alfabeta: "Alfa-beta" };

/** Tarjeta de un jugador. El borde existe siempre: marcar el turno no mueve nada. */
export function Player({ kind, piece, role, name, active, reverse }) {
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

export default function Players({ agent, human, turn, over }) {
  const ai = human === "X" ? "O" : "X";
  return (
    <div className="grid grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)] items-center gap-3">
      <Player kind={agent} piece={ai} role="Rival (IA)" name={NAMES[agent]} active={!over && turn === ai} />
      <span className="rounded-xl bg-violet-600 px-3 py-1.5 font-display text-xl font-bold shadow-lg">VS</span>
      <Player kind="persona" piece={human} role="Jugador" name="Tú" active={!over && turn === human} reverse />
    </div>
  );
}
