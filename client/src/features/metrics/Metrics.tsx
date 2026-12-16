import type { Comparison } from "../../api/types.ts";
import { AGENT_NAMES } from "../../shared/agentNames.ts";
import Panel from "../../shared/Panel.tsx";
import type { LastDecision } from "../game/useGame.ts";
import MetricsTable from "./MetricsTable.tsx";

const TITLE = "font-display text-lg font-semibold";

interface MetricsProps {
  last: LastDecision | null;
  comparison: Comparison | null;
  canCompare: boolean;
  onCompare: () => void;
}

export default function Metrics({ last, comparison, canCompare, onCompare }: MetricsProps) {
  return (
    <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-1">
      <Panel>
        <h2 className={`${TITLE} mb-3`}>AI's last decision</h2>
        <MetricsTable columns={[[last ? AGENT_NAMES[last.agent] : "AI", last]]} />
      </Panel>
      <Panel>
        <h2 className={`${TITLE} mb-3`}>Minimax vs alpha-beta</h2>
        <button
          type="button"
          disabled={!canCompare}
          onClick={onCompare}
          className="mb-4 w-full cursor-pointer rounded-xl bg-violet-600 px-4 py-2.5 font-display font-semibold hover:bg-violet-500 disabled:cursor-default disabled:opacity-40"
        >
          Compare on this board
        </button>
        <MetricsTable columns={[["Minimax", comparison?.minimax], ["Alpha-beta", comparison?.alphabeta]]} />
        <p className="mt-3 flex min-h-8 items-baseline gap-2 text-sm text-slate-300">
          {comparison ? (
            <>
              <strong className="font-display text-2xl text-amber-300">{comparison.reduction_pct} %</strong>
              fewer nodes with alpha-beta
            </>
          ) : (
            "Compare both on the current board without playing."
          )}
        </p>
      </Panel>
    </div>
  );
}
