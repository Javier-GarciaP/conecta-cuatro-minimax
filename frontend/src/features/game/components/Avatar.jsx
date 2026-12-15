const INK = "#0b1530";

function Die() {
  return (
    <>
      <rect x="18" y="18" width="44" height="44" rx="10" fill="#fff" transform="rotate(-10 40 40)" />
      {[[29, 31], [49, 27], [40, 40], [31, 53], [51, 49]].map(([x, y]) => (
        <circle key={`${x}-${y}`} cx={x} cy={y} r="4.5" fill={INK} />
      ))}
    </>
  );
}

/** Árbol de búsqueda; con `pruned` una rama queda cortada. */
function Tree({ pruned }) {
  return (
    <>
      <g stroke="#fff" strokeWidth="3.5" strokeLinecap="round">
        <path d="M40 18 22 40M40 18l18 22M22 40 13 62M22 40l9 22M58 40l-9 22" />
        <path d="M58 40l9 22" strokeDasharray={pruned ? "3 7" : undefined} opacity={pruned ? 0.5 : 1} />
      </g>
      <circle cx="40" cy="18" r="8" fill="#fcd34d" />
      <circle cx="22" cy="40" r="7" fill="#22d3ee" />
      <circle cx="58" cy="40" r="7" fill="#22d3ee" />
      {[13, 31, 49].map((x) => <circle key={x} cx={x} cy="62" r="5.5" fill="#f97316" />)}
      <circle cx="67" cy="62" r="5.5" fill="#f97316" opacity={pruned ? 0.3 : 1} />
      {pruned && <path d="m55 47 16 10M55 57l16-10" stroke="#f43f5e" strokeWidth="5" strokeLinecap="round" />}
    </>
  );
}

function Person() {
  return (
    <>
      <circle cx="40" cy="31" r="15" fill="#fde7d3" />
      <path d="M13 72c2-18 13-24 27-24s25 6 27 24z" fill="#fde7d3" />
    </>
  );
}

const AGENTS = {
  aleatorio: { background: "#7c3aed", art: <Die /> },
  minimax: { background: "#1d4ed8", art: <Tree /> },
  alfabeta: { background: "#0f766e", art: <Tree pruned /> },
  persona: { background: "#b45309", art: <Person /> },
};

export default function Avatar({ kind, className = "" }) {
  const { background, art } = AGENTS[kind];
  return (
    <svg viewBox="0 0 80 80" className={`block ${className}`} aria-hidden="true">
      <rect width="80" height="80" rx="18" fill={background} />
      {art}
    </svg>
  );
}
