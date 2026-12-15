import { useCallback, useEffect, useRef, useState } from "react";

import { api } from "../api/client.js";

const EMPTY_BOARD = Array(6).fill(".......");

export function useGame() {
  const [settings, setSettings] = useState({ agente: "alfabeta", profundidad: 3 });
  const [game, setGame] = useState(null);
  const [human, setHuman] = useState("X");
  const [last, setLast] = useState(null);
  const [comparison, setComparison] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  // cada reinicio o carga sube la versión: las respuestas viejas se descartan
  const version = useRef(0);

  const run = useCallback(async (task) => {
    const mine = version.current;
    setBusy(true);
    setError("");
    try {
      await task(() => mine === version.current);
    } catch (problem) {
      if (mine === version.current) setError(problem.message);
    } finally {
      if (mine === version.current) setBusy(false);
    }
  }, []);

  const playAi = async (state, alive) => {
    const { estado, ...metrics } = await api.move({
      tablero: state.tablero,
      turno: state.turno,
      ...settings,
    });
    if (!alive()) return;
    setGame(estado);
    setLast({ ...metrics, agente: settings.agente });
  };

  const load = (tablero, turno, humanSide = turno) => {
    version.current += 1;
    run(async (alive) => {
      const state = await api.state(tablero, turno);
      if (!alive()) return;
      setGame(state);
      setHuman(humanSide);
      setLast(null);
      setComparison(null);
      if (state.turno !== humanSide && state.legales.length) await playAi(state, alive);
    });
  };

  const reset = (side = human) => load(EMPTY_BOARD, "X", side);

  const play = (column) =>
    run(async (alive) => {
      setComparison(null);
      const state = await api.state(game.tablero, game.turno, column);
      if (!alive()) return;
      setGame(state);
      if (state.legales.length) await playAi(state, alive);
    });

  // si la IA no llegó a responder, se le puede volver a pedir la jugada
  const retryAi = () => run((alive) => playAi(game, alive));

  const compare = () =>
    run(async (alive) => {
      const result = await api.compare({
        tablero: game.tablero,
        turno: game.turno,
        profundidad: settings.profundidad,
      });
      if (alive()) setComparison(result);
    });

  useEffect(() => {
    reset("X");
    // solo al montar la página
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return {
    game, human, settings, setSettings, last, comparison, error, setError, busy,
    load, reset, play, retryAi, compare,
  };
}
