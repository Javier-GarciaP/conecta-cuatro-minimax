const PIECE = {
  X: "bg-red-600 text-white",
  O: "bg-yellow-300 text-slate-900",
  ".": "bg-slate-100",
};

export default function Board({ rows, legal, disabled, onPlay }) {
  return (
    <div className="grid grid-cols-7 gap-1 rounded-2xl bg-blue-800 p-2 sm:gap-2 sm:p-3">
      {[0, 1, 2, 3, 4, 5, 6].map((col) => (
        <button
          key={col}
          type="button"
          disabled={disabled || !legal.includes(col)}
          onClick={() => onPlay(col)}
          aria-label={`Jugar en la columna ${col}: ${rows.map((row) => row[col]).join(" ")}`}
          className="grid cursor-pointer gap-1 rounded-lg p-0.5 enabled:hover:bg-blue-600 disabled:cursor-default sm:gap-2"
        >
          {rows.map((row, index) => (
            <span
              key={index}
              className={`grid aspect-square w-full place-items-center rounded-full text-lg font-bold sm:text-2xl ${PIECE[row[col]]}`}
            >
              {row[col] === "." ? "" : row[col]}
            </span>
          ))}
          <span className="text-sm font-semibold text-white">{col}</span>
        </button>
      ))}
    </div>
  );
}
