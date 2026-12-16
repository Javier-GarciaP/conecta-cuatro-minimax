import type { ChangeEvent } from "react";

import type { Player } from "../../api/types.ts";
import { parsePosition } from "./parsePosition.ts";

interface PositionFileInputProps {
  load: (board: string[], turn: Player) => void;
  setError: (message: string) => void;
}

export default function PositionFileInput({ load, setError }: PositionFileInputProps) {
  const loadFile = async (event: ChangeEvent<HTMLInputElement>) => {
    const input = event.target;
    const file = input.files?.[0];
    if (!file) return;
    try {
      const { board, turn } = parsePosition(await file.text());
      load(board, turn);
    } catch (problem) {
      setError(problem instanceof Error ? problem.message : String(problem));
    }
    input.value = "";
  };

  return (
    <label className="mt-3 flex cursor-pointer items-center justify-center gap-2 rounded-xl border-2 border-dashed border-white/30 p-2 text-sm font-medium hover:bg-white/10 has-focus-visible:outline-3 has-focus-visible:outline-amber-300">
      <svg viewBox="0 0 24 24" className="size-5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 16V4m0 0L7 9m5-5 5 5M4 16v4h16v-4" />
      </svg>
      Load position from JSON
      <input type="file" accept=".json,application/json" className="sr-only" onChange={loadFile} />
    </label>
  );
}
