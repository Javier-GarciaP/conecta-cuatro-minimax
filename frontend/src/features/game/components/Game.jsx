import { useGame } from "../hooks/useGame.js";
import Board from "./Board.jsx";
import Metrics from "./Metrics.jsx";
import Players from "./Players.jsx";
import Positions from "./Positions.jsx";
import Settings from "./Settings.jsx";

const BUTTON = "cursor-pointer rounded-xl px-4 py-2.5 font-semibold disabled:cursor-default disabled:opacity-50";
const PANEL = "rounded-2xl bg-[#14234d] p-4";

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
    <main className="mx-auto grid max-w-[88rem] gap-6 p-4 lg:grid-cols-[9rem_minmax(0,1fr)_24rem] lg:p-6">
      <aside className="content-center">
        <Players agent={settings.agente} human={human} turn={game?.turno} over={over} />
      </aside>

      <section className="grid content-start gap-3">
        <h1 className="text-center text-lg font-semibold text-slate-300">Conecta cuatro contra la IA</h1>
        <p role="status" className="text-center text-3xl font-extrabold tracking-tight">
          {statusText(game, human, busy, state.last !== null)}
        </p>
        {error && (
          <p role="alert" className="mx-auto rounded-lg bg-rose-200 px-3 py-2 text-rose-950">{error}</p>
        )}
        {aiPending && (
          <button type="button" className="cursor-pointer justify-self-center font-semibold text-amber-300 underline" onClick={retryAi}>
            Pedir la jugada de la IA
          </button>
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
        <div className="mt-2 flex flex-wrap justify-center gap-3">
          <button type="button" className={`${BUTTON} bg-amber-400 text-slate-950 hover:bg-amber-300`} onClick={() => reset()}>
            Reiniciar partida
          </button>
          <button type="button" className={`${BUTTON} bg-white/10 hover:bg-white/20`} disabled={!game || busy || over} onClick={compare}>
            Comparar Minimax y alfa-beta
          </button>
        </div>
      </section>

      <aside className="grid content-start gap-4">
        <div className={PANEL}><Settings {...state} /></div>
        <div className={PANEL}><Positions load={state.load} setError={state.setError} /></div>
        <div className={PANEL}><Metrics last={state.last} comparison={state.comparison} /></div>
      </aside>
    </main>
  );
}
