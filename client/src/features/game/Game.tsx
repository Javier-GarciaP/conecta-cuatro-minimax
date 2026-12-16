import Panel from "../../shared/Panel.tsx";
import Metrics from "../metrics/Metrics.tsx";
import Positions from "../positions/Positions.tsx";
import { isFullSearchAvailable } from "../settings/fullSearch.ts";
import Settings from "../settings/Settings.tsx";
import Board from "./Board.tsx";
import Players from "./Players.tsx";
import { statusText } from "./statusText.ts";
import { useGame } from "./useGame.ts";

export default function Game() {
  const state = useGame();
  const { game, human, busy, error, play, retryAi, reset, compare, settings } = state;
  const over = Boolean(game.winner || game.draw);
  const aiPending = !over && !busy && game.turn !== human;

  return (
    <div className="mx-auto flex min-h-dvh max-w-[120rem] flex-col gap-5 p-4 lg:px-8 lg:py-5">
      <header className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="font-display text-2xl font-bold">
          Connect <span className="text-amber-300">four</span>
        </h1>
        <button
          type="button"
          className="cursor-pointer rounded-xl bg-amber-400 px-5 py-2.5 font-display font-semibold text-slate-950 hover:bg-amber-300"
          onClick={() => reset()}
        >
          Restart game
        </button>
      </header>

      <main className="grid flex-1 content-start gap-6 lg:grid-cols-[20rem_minmax(0,1fr)] xl:grid-cols-[22rem_minmax(0,1fr)_23rem] 2xl:grid-cols-[28rem_minmax(0,1fr)_28rem]">
        <section className="grid content-start gap-3 lg:col-start-2 lg:row-start-1">
          <div className="mx-auto w-full max-w-2xl">
            <Players agent={settings.agent} human={human} turn={game.turn} over={over} />
          </div>
          <p role="status" className="text-center font-display text-3xl font-semibold">
            {statusText(game, human, busy, state.last !== null)}
          </p>
          {(error || aiPending) && (
            <div className="flex flex-wrap items-center justify-center gap-3">
              {error && <p role="alert" className="rounded-lg bg-rose-200 px-3 py-2 text-rose-950">{error}</p>}
              {aiPending && (
                <button type="button" className="cursor-pointer font-bold text-amber-300 underline" onClick={retryAi}>
                  Ask the AI to move
                </button>
              )}
            </div>
          )}
          <Board
            rows={game.board}
            legal={game.legal_moves}
            winning={game.winning_cells}
            turn={game.turn}
            disabled={busy || over || game.turn !== human}
            onPlay={play}
          />
        </section>

        <aside className="grid content-start gap-5 lg:col-start-1 lg:row-span-2 lg:row-start-1">
          <Panel><Settings {...state} fullSearchAvailable={isFullSearchAvailable(game.board)} /></Panel>
          <Panel><Positions load={state.load} setError={state.setError} /></Panel>
        </aside>

        <aside className="content-start lg:col-start-2 xl:col-start-3 xl:row-start-1">
          <Metrics last={state.last} comparison={state.comparison} canCompare={!busy && !over} onCompare={compare} />
        </aside>
      </main>
    </div>
  );
}
