export const COLORS = {
  X: { base: "#f97316", light: "#fdba74", dark: "#c2410c", name: "naranja" },
  O: { base: "#22d3ee", light: "#a5f3fc", dark: "#0e7490", name: "turquesa" },
};

/** Ficha en relieve. Lleva su letra para no depender solo del color. */
export default function Piece({ player, className = "", style }) {
  const color = COLORS[player];
  return (
    <svg viewBox="0 0 100 100" className={`block ${className}`} style={style} aria-hidden="true">
      <circle cx="50" cy="50" r="49" fill={color.dark} />
      <circle cx="50" cy="47" r="46" fill={color.base} />
      <circle cx="50" cy="50" r="30" fill={color.dark} />
      <circle cx="50" cy="52" r="27" fill={color.light} opacity="0.55" />
      <path d="M17 36a36 36 0 0 1 48-20" fill="none" stroke="#fff" strokeOpacity="0.7" strokeWidth="7" strokeLinecap="round" />
      <text x="50" y="63" textAnchor="middle" fontSize="36" fontWeight="800" fill="#0b1530">{player}</text>
    </svg>
  );
}
