const INK = "#0b1530";
const PIPS = [[29, 31], [49, 27], [40, 40], [31, 53], [51, 49]];

export default function DieArt() {
  return (
    <>
      <rect x="18" y="18" width="44" height="44" rx="10" fill="#fff" transform="rotate(-10 40 40)" />
      {PIPS.map(([centerX, centerY]) => (
        <circle key={`${centerX}-${centerY}`} cx={centerX} cy={centerY} r="4.5" fill={INK} />
      ))}
    </>
  );
}
