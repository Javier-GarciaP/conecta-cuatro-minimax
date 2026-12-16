import type { DecisionMetrics } from "../../api/types.ts";

export type MetricsColumn = [string, DecisionMetrics | null | undefined];

const LABELS: [keyof DecisionMetrics, string][] = [
  ["move", "Chosen column"],
  ["value", "Value"],
  ["nodes", "Visited nodes"],
  ["prunes", "Prunes"],
  ["time_ms", "Time (ms)"],
];

const show = (metrics: DecisionMetrics | null | undefined, key: keyof DecisionMetrics) =>
  metrics ? (metrics[key] ?? "n/a") : "—";

export default function MetricsTable({ columns }: { columns: MetricsColumn[] }) {
  return (
    <table className="w-full tabular-nums">
      <thead>
        <tr className="border-b border-white/20 text-sm text-slate-400">
          <th className="pb-2 text-left font-semibold">Metric</th>
          {columns.map(([name]) => (
            <th key={name} className="pb-2 text-right font-semibold">{name}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {LABELS.map(([key, label]) => (
          <tr key={key} className="border-b border-white/10 last:border-0">
            <th className="py-1.5 text-left font-semibold text-slate-300">{label}</th>
            {columns.map(([name, metrics]) => (
              <td key={name} className="py-1.5 text-right text-lg font-extrabold">{show(metrics, key)}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}
