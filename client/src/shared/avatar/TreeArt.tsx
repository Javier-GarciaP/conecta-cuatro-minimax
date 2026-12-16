export default function TreeArt({ pruned = false }: { pruned?: boolean }) {
  return (
    <>
      <g stroke="#fff" strokeWidth="3.5" strokeLinecap="round">
        <path d="M40 18 22 40M40 18l18 22M22 40 13 62M22 40l9 22M58 40l-9 22" />
        <path d="M58 40l9 22" strokeDasharray={pruned ? "3 7" : undefined} opacity={pruned ? 0.5 : 1} />
      </g>
      <circle cx="40" cy="18" r="8" fill="#fcd34d" />
      <circle cx="22" cy="40" r="7" fill="#22d3ee" />
      <circle cx="58" cy="40" r="7" fill="#22d3ee" />
      {[13, 31, 49].map((centerX) => <circle key={centerX} cx={centerX} cy="62" r="5.5" fill="#f97316" />)}
      <circle cx="67" cy="62" r="5.5" fill="#f97316" opacity={pruned ? 0.3 : 1} />
      {pruned && <path d="m55 47 16 10M55 57l16-10" stroke="#f43f5e" strokeWidth="5" strokeLinecap="round" />}
    </>
  );
}
