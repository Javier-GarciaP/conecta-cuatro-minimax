const LABELS = [
  ["jugada", "Columna elegida"],
  ["valor", "Valor"],
  ["nodos", "Nodos visitados"],
  ["podas", "Podas"],
  ["tiempo_ms", "Tiempo (ms)"],
];

function Table({ columns }) {
  return (
    <table className="w-full text-sm tabular-nums">
      <thead>
        <tr className="border-b border-white/30 text-left">
          <th className="py-1 font-semibold">Métrica</th>
          {columns.map(([name]) => (
            <th key={name} className="py-1 text-right font-semibold">{name}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {LABELS.map(([key, label]) => (
          <tr key={key} className="border-b border-white/10">
            <th className="py-1 text-left font-normal text-slate-300">{label}</th>
            {columns.map(([name, data]) => (
              <td key={name} className="py-1 text-right">{data[key] ?? "no aplica"}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default function Metrics({ last, comparison }) {
  return (
    <div className="grid gap-4">
      <section>
        <h2 className="mb-2 font-semibold">Última decisión de la IA</h2>
        {last ? (
          <Table columns={[[last.agente, last]]} />
        ) : (
          <p className="text-sm text-slate-300">La IA todavía no ha jugado.</p>
        )}
      </section>
      {comparison && (
        <section>
          <h2 className="mb-2 font-semibold">Comparación en este tablero</h2>
          <Table columns={[["minimax", comparison.minimax], ["alfabeta", comparison.alfabeta]]} />
          <p className="mt-2 text-sm">
            Alfa-beta visitó <strong className="text-amber-300">{comparison.reduccion_pct} %</strong> menos nodos.
          </p>
        </section>
      )}
    </div>
  );
}
