import { useEffect, useState } from "react";

import { api } from "../api/client.js";
import { parsePosition } from "../api/parsePosition.js";
import { COLORS } from "./Piece.jsx";

const NAMES = { inicial: "Inicial", limite: "Casi lleno", tactica: "Táctica", terminal: "Terminada" };

function Thumbnail({ rows }) {
  return (
    <svg viewBox="0 0 70 60" className="w-full rounded-md bg-amber-200/90" aria-hidden="true">
      {rows.flatMap((row, r) =>
        [...row].map((cell, c) => (
          <circle key={`${r}-${c}`} cx={c * 10 + 5} cy={r * 10 + 5} r="4" fill={COLORS[cell]?.base ?? "#0d1838"} />
        )),
      )}
    </svg>
  );
}

export default function Positions({ load, setError }) {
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
    input.value = "";
  };

  return (
    <section>
      <h2 className="mb-3 font-display text-base font-semibold text-slate-300">Posiciones de prueba</h2>
      <div className="grid grid-cols-4 gap-2">
        {positions.map((position) => (
          <button
            key={position.id}
            type="button"
            title={position.descripcion}
            onClick={() => load(position.tablero, position.turno)}
            className="cursor-pointer rounded-xl bg-white/10 p-1.5 text-xs font-medium hover:bg-white/20"
          >
            <Thumbnail rows={position.tablero} />
            <span className="mt-1 block">{NAMES[position.id] ?? position.id}</span>
          </button>
        ))}
      </div>
      <label className="mt-3 flex cursor-pointer items-center justify-center gap-2 rounded-xl border-2 border-dashed border-white/30 p-2 text-sm font-medium hover:bg-white/10 has-focus-visible:outline-3 has-focus-visible:outline-amber-300">
        <svg viewBox="0 0 24 24" className="size-5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M12 16V4m0 0L7 9m5-5 5 5M4 16v4h16v-4" />
        </svg>
        Cargar posición desde un JSON
        <input type="file" accept=".json,application/json" className="sr-only" onChange={loadFile} />
      </label>
    </section>
  );
}
