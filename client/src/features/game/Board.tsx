import { useState } from "react";
import type { CSSProperties } from "react";

import type { Player } from "../../api/types.ts";
import Piece from "../../shared/piece/Piece.tsx";

const COLUMNS = [0, 1, 2, 3, 4, 5, 6];

interface BoardProps {
  rows: string[];
  legal: number[];
  winning: [number, number][];
  turn: Player;
  disabled: boolean;
  onPlay: (column: number) => void;
}

export default function Board({ rows, legal, winning, turn, disabled, onPlay }: BoardProps) {
  const [hovered, setHovered] = useState<number | null>(null);
  const active = !disabled && hovered !== null && legal.includes(hovered) ? hovered : null;
  const landing = active === null ? -1 : rows.map((row) => row[active]).lastIndexOf(".");
  const won = new Set(winning.map(([row, col]) => `${row}-${col}`));

  return (
    <div className="mx-auto w-full max-w-2xl lg:max-w-[max(24rem,min(100%,calc((100dvh-17rem)*0.95)))]">
      <div className="mb-2 grid grid-cols-7 gap-1.5 px-3 sm:gap-3 sm:px-5" aria-hidden="true">
        {COLUMNS.map((col) => (
          <div key={col} className="aspect-square">
            {col === active && <Piece player={turn} className="size-full" />}
          </div>
        ))}
      </div>
      <div className="wood grid grid-cols-7 gap-1.5 rounded-2xl p-3 sm:gap-3 sm:p-5" onMouseLeave={() => setHovered(null)}>
        {COLUMNS.map((col) => (
          <button
            key={col}
            type="button"
            disabled={disabled || !legal.includes(col)}
            onClick={() => onPlay(col)}
            onMouseEnter={() => setHovered(col)}
            onFocus={() => setHovered(col)}
            onBlur={() => setHovered(null)}
            aria-label={`Play in column ${col}: ${rows.map((row) => row[col]).join(" ")}`}
            className="grid cursor-pointer gap-1.5 rounded-full disabled:cursor-default sm:gap-3"
          >
            {rows.map((row, index) => {
              const value = row[col];
              const isWinner = won.has(`${index}-${col}`);
              return (
                <span key={index} className="hole relative block aspect-square w-full rounded-full">
                  {value !== "." && (
                    <span className="drop absolute inset-0 block" style={{ "--rows": index + 1 } as CSSProperties}>
                      <Piece player={value as Player} className={`size-full ${won.size && !isWinner ? "opacity-35" : ""}`} />
                    </span>
                  )}
                  {isWinner && <span className="absolute -inset-1 rounded-full border-4 border-amber-300" />}
                  {col === active && index === landing && <Piece player={turn} className="size-full opacity-30" />}
                </span>
              );
            })}
            <span className="text-sm font-bold text-amber-950">{col}</span>
          </button>
        ))}
      </div>
    </div>
  );
}
