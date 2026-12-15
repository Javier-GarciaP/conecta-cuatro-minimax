import { useGame } from "../hooks/useGame.js";
import Board from "./Board.jsx";
import Metrics from "./Metrics.jsx";
import Players from "./Players.jsx";
import Positions from "./Positions.jsx";
import Settings from "./Settings.jsx";

const PANEL = "rounded-2xl bg-[#14234d] p-5";

function statusText(game, human, busy, played) {
  if (!game) return "Conectando con el servidor";
  if (game.ganador && !played) return `Posición terminada: ganó ${game.ganador}`;
  if (game.ganador) return game.ganador === human ? "¡Ganaste!" : "Ganó la IA";
  if (game.empate) return "Empate: el tablero está lleno";
  if (game.turno === human) return "Tu turno";
  return busy ? "La IA está pensando" : "Turno de la IA";
}

export default function Game() {
  const state = useGame();
  const { game, human, busy, error, play, retryAi, reset, compare, settings } = state;
  const over = Boolean(game && (game.ganador || game.empate));
  const aiPending = game && !over && !busy && game.turno !== human;

  return (
    <div className="mx-auto flex min-h-dvh max-w-[120rem] flex-col gap-5 p-4 lg:px-8 lg:py-5">
      <header className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="font-display text-2xl font-bold">
          Conecta <span className="text-amber-300">cuatro</span>
        </h1>
        <button
          type="button"
          className="cursor-pointer rounded-xl bg-amber-400 px-5 py-2.5 font-display font-semibold text-slate-950 hover:bg-amber-300"
          onClick={() => reset()}
        >
          Reiniciar partida
        </button>
      </header>

      {/* móvil: juego, opciones, análisis · escritorio: opciones | juego | análisis */}
      <main className="grid flex-1 content-start gap-6 lg:grid-cols-[20rem_minmax(0,1fr)] xl:grid-cols-[22rem_minmax(0,1fr)_23rem] 2xl:grid-cols-[28rem_minmax(0,1fr)_28rem]">
        <section className="grid content-start gap-3 lg:col-start-2 lg:row-start-1">
          <div className="mx-auto w-full max-w-2xl">
            <Players agent={settings.agente} human={human} turn={game?.turno} over={over} />
          </div>
          <p role="status" className="text-center font-display text-3xl font-semibold">
            {statusText(game, human, busy, state.last !== null)}
          </p>
          {(error || aiPending) && (
            <div className="flex flex-wrap items-center justify-center gap-3">
              {error && <p role="alert" className="rounded-lg bg-rose-200 px-3 py-2 text-rose-950">{error}</p>}
              {aiPending && (
                <button type="button" className="cursor-pointer font-bold text-amber-300 underline" onClick={retryAi}>
                  Pedir la jugada de la IA
                </button>
              )}
            </div>
          )}
          {game && (
            <Board
              rows={game.tablero}
              legal={game.legales}
              winning={game.ganadoras}
              turn={game.turno}
              disabled={busy || over || game.turno !== human}
              onPlay={play}
            />
          )}
        </section>

        <aside className="grid content-start gap-5 lg:col-start-1 lg:row-span-2 lg:row-start-1">
          <div className={PANEL}><Settings {...state} /></div>
          <div className={PANEL}><Positions load={state.load} setError={state.setError} /></div>
        </aside>

        <aside className="content-start lg:col-start-2 xl:col-start-3 xl:row-start-1">
          <Metrics last={state.last} comparison={state.comparison} canCompare={Boolean(game) && !busy && !over} onCompare={compare} />
        </aside>
      </main>
    </div>
  );
}
