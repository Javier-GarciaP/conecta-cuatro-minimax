export default function DepthLevels({ count }: { count: number }) {
  return (
    <span className="flex h-6 items-end gap-px" aria-hidden="true">
      {Array.from({ length: count }, (_, level) => (
        <span key={level} className="w-1 rounded-sm bg-cyan-300" style={{ height: `${25 + level * 15}%` }} />
      ))}
    </span>
  );
}
