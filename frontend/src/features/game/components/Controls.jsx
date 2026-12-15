import { useEffect, useState } from "react";

import { api } from "../api/client.js";
import { parsePosition } from "../api/parsePosition.js";

const FIELD = "w-full rounded-lg border border-slate-400 bg-white px-3 py-2";
const BUTTON =
  "cursor-pointer rounded-lg px-4 py-2 font-semibold disabled:cursor-default disabled:opacity-50";

export default function Controls({ game, over, busy, human, settings, setSettings, reset, load, compare, setError }) {
  const [positions, setPositions] = useState([]);

  useEffect(() => {
    api.positions().then(setPositions).catch(() => setError("no se pudieron cargar las posiciones guardadas"));
  }, [setError]);

  const loadFile = async (event) => {
    const input = event.target;
    const file = input.files[0];
    if (!file) return;
    try {
      const { tablero, turno } = parsePosition(await file.text());
      load(tablero, turno);
    } catch (problem) {
      setError(problem.message);
    }
    input.value = ""; // permite volver a elegir el mismo archivo
  };

  return (
    <div className="grid gap-3">
      <label className="grid gap-1">
        Agente de la IA
        <select
          className={FIELD}
          disabled={busy}
          value={settings.agente}
          onChange={(e) => setSettings({ ...settings, agente: e.target.value })}
        >
          <option value="aleatorio">Aleatorio</option>
          <option value="minimax">Minimax</option>
          <option value="alfabeta">Alfa-beta</option>
        </select>
      </label>
      <label className="grid gap-1">
        Profundidad
        <select
          className={FIELD}
          disabled={busy}
          value={settings.profundidad}
          onChange={(e) =>
            setSettings({ ...settings, profundidad: e.target.value === "completa" ? "completa" : Number(e.target.value) })
          }
        >
          {[1, 2, 3, 4, 5, 6].map((depth) => (
            <option key={depth} value={depth}>{depth}</option>
          ))}
          <option value="completa">Completa (con 12 casillas libres o menos)</option>
        </select>
      </label>
      <label className="grid gap-1">
        Tú juegas con
        <select className={FIELD} value={human} onChange={(e) => reset(e.target.value)}>
          <option value="X">X, roja (empiezas)</option>
          <option value="O">O, amarilla (empieza la IA)</option>
        </select>
      </label>
      <label className="grid gap-1">
        Posición guardada
        <select
          className={FIELD}
          value=""
          onChange={(e) => {
            const position = positions.find((p) => p.id === e.target.value);
            if (position) load(position.tablero, position.turno);
          }}
        >
          <option value="">Elegir un caso de prueba</option>
          {positions.map((p) => (
            <option key={p.id} value={p.id}>{p.id}: {p.descripcion}</option>
          ))}
        </select>
      </label>
      <label className="grid gap-1">
        Cargar posición desde JSON
        <input type="file" accept=".json,application/json" className={FIELD} onChange={loadFile} />
      </label>
      <div className="flex flex-wrap gap-2">
        <button type="button" className={`${BUTTON} bg-blue-800 text-white hover:bg-blue-700`} onClick={() => reset()}>
          Reiniciar partida
        </button>
        <button
          type="button"
          className={`${BUTTON} border border-blue-800 bg-white text-blue-800 hover:bg-blue-50`}
          disabled={!game || busy || over}
          onClick={compare}
        >
          Comparar Minimax y alfa-beta
        </button>
      </div>
    </div>
  );
}
