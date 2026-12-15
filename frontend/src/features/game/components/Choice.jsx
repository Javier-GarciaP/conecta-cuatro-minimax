/** Grupo de opciones visuales. Usa radios nativos: funciona con teclado y lector de pantalla. */
export default function Choice({ legend, name, value, options, onChange, disabled, columns }) {
  return (
    <fieldset disabled={disabled} className="min-w-0 disabled:opacity-60">
      <legend className="mb-3 font-display text-base font-semibold text-slate-300">{legend}</legend>
      <div className={`grid gap-2 ${columns}`}>
        {options.map((option) => (
          <label key={option.value} className="cursor-pointer" title={option.hint}>
            <input
              type="radio"
              name={name}
              value={option.value}
              checked={value === option.value}
              onChange={() => onChange(option.value)}
              className="peer sr-only"
            />
            <span className="flex h-full flex-col items-center justify-center gap-1.5 rounded-xl border-2 border-transparent bg-white/10 px-1.5 py-3 text-center text-sm font-bold hover:bg-white/20 peer-checked:border-amber-300 peer-checked:bg-white/20 peer-focus-visible:outline-3 peer-focus-visible:outline-amber-300">
              {option.image}
              {option.label}
            </span>
          </label>
        ))}
      </div>
    </fieldset>
  );
}
