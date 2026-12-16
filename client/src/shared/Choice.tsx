import type { ReactNode } from "react";

export interface ChoiceOption<Value extends string | number> {
  value: Value;
  label: ReactNode;
  image: ReactNode;
  hint?: string;
  disabled?: boolean;
}

interface ChoiceProps<Value extends string | number> {
  legend: string;
  name: string;
  value: Value;
  options: ChoiceOption<Value>[];
  onChange: (value: Value) => void;
  columns: string;
  disabled?: boolean;
}

export default function Choice<Value extends string | number>({
  legend, name, value, options, onChange, disabled, columns,
}: ChoiceProps<Value>) {
  return (
    <fieldset disabled={disabled} className="min-w-0 disabled:opacity-60">
      <legend className="mb-3 font-display text-base font-semibold text-slate-300">{legend}</legend>
      <div className={`grid gap-2 ${columns}`}>
        {options.map((option) => (
          <label key={option.value} className="cursor-pointer has-disabled:cursor-not-allowed" title={option.hint}>
            <input
              type="radio"
              name={name}
              value={option.value}
              checked={value === option.value}
              disabled={option.disabled}
              onChange={() => onChange(option.value)}
              className="peer sr-only"
            />
            <span className="flex h-full flex-col items-center justify-center gap-1.5 rounded-xl border-2 border-transparent bg-white/10 px-1.5 py-3 text-center text-sm font-bold hover:bg-white/20 peer-checked:border-amber-300 peer-checked:bg-white/20 peer-focus-visible:outline-3 peer-focus-visible:outline-amber-300 peer-disabled:opacity-40 peer-disabled:hover:bg-white/10">
              {option.image}
              {option.label}
            </span>
          </label>
        ))}
      </div>
    </fieldset>
  );
}
