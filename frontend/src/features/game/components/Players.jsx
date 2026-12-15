import Avatar from "./Avatar.jsx";
import Piece from "./Piece.jsx";

const NAMES = { aleatorio: "Aleatorio", minimax: "Minimax", alfabeta: "Alfa-beta" };

function Player({ kind, piece, name, active }) {
  return (
    <div className={`flex flex-col items-center gap-2 rounded-2xl p-3 ${active ? "bg-white/15" : ""}`}>
      <Avatar kind={kind} className="size-16 sm:size-20" />
      <span className="text-sm font-semibold">{name}</span>
      <Piece player={piece} className="size-10 sm:size-12" />
    </div>
  );
}

export default function Players({ agent, human, turn, over }) {
  const ai = human === "X" ? "O" : "X";
  return (
    <div className="flex items-center justify-center gap-3 lg:flex-col">
      <Player kind={agent} piece={ai} name={`IA ${NAMES[agent]}`} active={!over && turn === ai} />
      <span className="rounded-lg bg-violet-600 px-4 py-1.5 text-xl font-extrabold shadow-lg">VS</span>
      <Player kind="persona" piece={human} name="Tú" active={!over && turn === human} />
    </div>
  );
}
