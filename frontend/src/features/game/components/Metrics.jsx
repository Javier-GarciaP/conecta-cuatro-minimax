const LABELS = [
  ["jugada", "Columna elegida"],
  ["valor", "Valor"],
  ["nodos", "Nodos visitados"],
  ["podas", "Podas"],
  ["tiempo_ms", "Tiempo (ms)"],
];
const NAMES = { aleatorio: "Aleatorio", minimax: "Minimax", alfabeta: "Alfa-beta" };
const TITLE = "font-display text-lg font-semibold";

// "—" mientras no hay datos; así las tablas ocupan siempre el mismo espacio
const show = (data, key) => (data ? (data[key] ?? "no aplica") : "—");

function Table({ columns }) {
  return (
    <table className="w-full tabular-nums">
      <thead>
        <tr className="border-b border-white/20 text-sm text-slate-400">
          <th className="pb-2 text-left font-semibold">Métrica</th>
          {columns.map(([name]) => (
            <th key={name} className="pb-2 text-right font-semibold">{name}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {LABELS.map(([key, label]) => (
          <tr key={key} className="border-b border-white/10 last:border-0">
            <th className="py-1.5 text-left font-semibold text-slate-300">{label}</th>
            {columns.map(([name, data]) => (
              <td key={name} className="py-1.5 text-right text-lg font-extrabold">{show(data, key)}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default function Metrics({ last, comparison, canCompare, onCompare }) {
  return (
    <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-1">
      <section className="rounded-2xl bg-[#14234d] p-5">
        <h2 className={`${TITLE} mb-3`}>Última decisión de la IA</h2>
        <Table columns={[[last ? NAMES[last.agente] : "IA", last]]} />
      </section>
      <section className="rounded-2xl bg-[#14234d] p-5">
        <h2 className={`${TITLE} mb-3`}>Minimax contra alfa-beta</h2>
        <button
          type="button"
          disabled={!canCompare}
          onClick={onCompare}
          className="mb-4 w-full cursor-pointer rounded-xl bg-violet-600 px-4 py-2.5 font-display font-semibold hover:bg-violet-500 disabled:cursor-default disabled:opacity-40"
        >
          Comparar en este tablero
        </button>
        <Table columns={[["Minimax", comparison?.minimax], ["Alfa-beta", comparison?.alfabeta]]} />
        <p className="mt-3 flex min-h-8 items-baseline gap-2 text-sm text-slate-300">
          {comparison ? (
            <>
              <strong className="font-display text-2xl text-amber-300">{comparison.reduccion_pct} %</strong>
              menos nodos con alfa-beta
            </>
          ) : (
            "Compara los dos en el tablero actual, sin jugar."
          )}
        </p>
      </section>
    </div>
  );
}
