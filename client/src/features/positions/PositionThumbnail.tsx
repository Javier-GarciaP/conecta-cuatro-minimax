import { PIECE_COLORS } from "../../shared/piece/pieceColors.ts";

const EMPTY_HOLE = "#0d1838";

export default function PositionThumbnail({ rows }: { rows: string[] }) {
  return (
    <svg viewBox="0 0 70 60" className="w-full rounded-md bg-amber-200/90" aria-hidden="true">
      {rows.flatMap((row, rowIndex) =>
        [...row].map((cell, colIndex) => (
          <circle
            key={`${rowIndex}-${colIndex}`}
            cx={colIndex * 10 + 5}
            cy={rowIndex * 10 + 5}
            r="4"
            fill={cell === "X" || cell === "O" ? PIECE_COLORS[cell].base : EMPTY_HOLE}
          />
        )),
      )}
    </svg>
  );
}
