const LABELS = [
  ["jugada", "Jugada (columna)"],
  ["valor", "Valor"],
  ["nodos", "Nodos visitados"],
  ["podas", "Podas"],
  ["tiempo_ms", "Tiempo (ms)"],
];

function Table({ columns }) {
  return (
    <table className="w-full tabular-nums">
      <thead>
        <tr className="border-b border-slate-300 text-left">
          <th className="py-1 font-semibold">Métrica</th>
          {columns.map(([name]) => (
            <th key={name} className="py-1 text-right font-semibold">{name}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {LABELS.map(([key, label]) => (
          <tr key={key} className="border-b border-slate-200">
            <th className="py-1 text-left font-normal">{label}</th>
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
        <h2 className="mb-2 text-lg font-semibold">Última decisión de la IA</h2>
        {last ? (
          <Table columns={[[last.agente, last]]} />
        ) : (
          <p className="text-slate-600">La IA todavía no ha jugado.</p>
        )}
      </section>
      {comparison && (
        <section>
          <h2 className="mb-2 text-lg font-semibold">Comparación en este tablero</h2>
          <Table columns={[["minimax", comparison.minimax], ["alfabeta", comparison.alfabeta]]} />
          <p className="mt-2">
            Alfa-beta visitó <strong>{comparison.reduccion_pct} %</strong> menos nodos.
          </p>
        </section>
      )}
    </div>
  );
}
