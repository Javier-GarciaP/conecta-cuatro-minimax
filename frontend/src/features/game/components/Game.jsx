import { useGame } from "../hooks/useGame.js";
import Board from "./Board.jsx";
import Controls from "./Controls.jsx";
import Metrics from "./Metrics.jsx";

function statusText(game, human, busy, played) {
  if (!game) return "Conectando con el servidor";
  if (game.ganador && !played) return `Posición terminada: ganó ${game.ganador}`;
  if (game.ganador) return game.ganador === human ? `Ganaste (${human})` : `Ganó la IA (${game.ganador})`;
  if (game.empate) return "Empate: el tablero está lleno";
  if (game.turno === human) return `Tu turno (${human})`;
  return busy ? "La IA está pensando" : `Turno de la IA (${game.turno})`;
}

export default function Game() {
  const state = useGame();
  const { game, human, busy, error, play, retryAi } = state;
  const over = Boolean(game && (game.ganador || game.empate));
  const aiPending = game && !over && !busy && game.turno !== human;

  return (
    <main className="mx-auto grid max-w-5xl gap-6 p-4 md:grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)] md:p-8">
      <section className="grid content-start gap-3">
        <h1 className="text-3xl font-bold tracking-tight">Conecta cuatro contra la IA</h1>
        <p role="status" className="text-xl font-semibold">{statusText(game, human, busy, state.last !== null)}</p>
        {error && (
          <p role="alert" className="rounded-lg bg-red-100 px-3 py-2 text-red-900">{error}</p>
        )}
        {aiPending && (
          <button type="button" className="cursor-pointer justify-self-start font-semibold text-blue-800 underline" onClick={retryAi}>
            Pedir la jugada de la IA
          </button>
        )}
        {game && (
          <Board
            rows={game.tablero}
            legal={game.legales}
            disabled={busy || over || game.turno !== human}
            onPlay={play}
          />
        )}
      </section>
      <aside className="grid content-start gap-6">
        <Controls {...state} over={over} />
        <Metrics last={state.last} comparison={state.comparison} />
      </aside>
    </main>
  );
}
