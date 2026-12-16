import { useEffect, useState } from "react";

import { api } from "../../api/client.ts";
import type { Player, SavedPosition } from "../../api/types.ts";
import PositionFileInput from "./PositionFileInput.tsx";
import PositionThumbnail from "./PositionThumbnail.tsx";

const POSITION_NAMES: Record<string, string> = {
  initial: "Initial",
  limit: "Almost full",
  tactical: "Tactical",
  terminal: "Finished",
};

interface PositionsProps {
  load: (board: string[], turn: Player) => void;
  setError: (message: string) => void;
}

export default function Positions({ load, setError }: PositionsProps) {
  const [positions, setPositions] = useState<SavedPosition[]>([]);

  useEffect(() => {
    api.positions().then(setPositions).catch(() => setError("could not load the saved positions"));
  }, [setError]);

  return (
    <section>
      <h2 className="mb-3 font-display text-base font-semibold text-slate-300">Test positions</h2>
      <div className="grid grid-cols-4 gap-2">
        {positions.map((position) => (
          <button
            key={position.id}
            type="button"
            title={position.description}
            onClick={() => load(position.board, position.turn)}
            className="cursor-pointer rounded-xl bg-white/10 p-1.5 text-xs font-medium hover:bg-white/20"
          >
            <PositionThumbnail rows={position.board} />
            <span className="mt-1 block">{POSITION_NAMES[position.id] ?? position.id}</span>
          </button>
        ))}
      </div>
      <PositionFileInput load={load} setError={setError} />
    </section>
  );
}
