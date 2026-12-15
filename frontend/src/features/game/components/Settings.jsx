import Avatar from "./Avatar.jsx";
import Choice from "./Choice.jsx";
import Piece from "./Piece.jsx";

const AGENTS = [
  { value: "aleatorio", label: "Aleatorio", hint: "Elige al azar" },
  { value: "minimax", label: "Minimax", hint: "Explora todo el árbol" },
  { value: "alfabeta", label: "Alfa-beta", hint: "Poda las ramas que no sirven" },
].map((agent) => ({ ...agent, image: <Avatar kind={agent.value} className="size-14" /> }));

/** Barras crecientes: cuantas más, más niveles del árbol mira la IA. */
function Levels({ count }) {
  return (
    <span className="flex h-6 items-end gap-px" aria-hidden="true">
      {Array.from({ length: count }, (_, i) => (
        <span key={i} className="w-1 rounded-sm bg-cyan-300" style={{ height: `${25 + i * 15}%` }} />
      ))}
    </span>
  );
}

const DEPTHS = [
  ...[1, 2, 3, 4, 5, 6].map((depth) => ({ value: depth, label: depth, image: <Levels count={depth} /> })),
  {
    value: "completa",
    label: "Todo",
    hint: "Búsqueda completa: solo con 12 casillas libres o menos",
    image: <span className="flex h-6 items-center text-xl font-bold text-amber-300" aria-hidden="true">∞</span>,
  },
];

const SIDES = [
  { value: "X", label: "Empiezas tú", image: <Piece player="X" className="size-12" /> },
  { value: "O", label: "Empieza la IA", image: <Piece player="O" className="size-12" /> },
];

export default function Settings({ settings, setSettings, human, reset, busy }) {
  return (
    <div className="grid gap-6">
      <Choice
        legend="Rival" name="agente" columns="grid-cols-3" disabled={busy}
        value={settings.agente} options={AGENTS}
        onChange={(agente) => setSettings({ ...settings, agente })}
      />
      <Choice
        legend="Profundidad de búsqueda" name="profundidad" columns="grid-cols-7" disabled={busy || settings.agente === "aleatorio"}
        value={settings.profundidad} options={DEPTHS}
        onChange={(profundidad) => setSettings({ ...settings, profundidad })}
      />
      <Choice legend="Tu ficha" name="ficha" columns="grid-cols-2" value={human} options={SIDES} onChange={reset} />
    </div>
  );
}
