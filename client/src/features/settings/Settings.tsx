import type { GameSettings, Player } from "../../api/types.ts";
import Choice from "../../shared/Choice.tsx";
import { AGENT_OPTIONS, DEPTH_OPTIONS, SIDE_OPTIONS } from "./settingsOptions.tsx";

interface SettingsProps {
  settings: GameSettings;
  setSettings: (settings: GameSettings) => void;
  human: Player;
  reset: (side: Player) => void;
  busy: boolean;
  fullSearchAvailable: boolean;
}

export default function Settings({ settings, setSettings, human, reset, busy, fullSearchAvailable }: SettingsProps) {
  const depthOptions = DEPTH_OPTIONS.map((option) =>
    option.value === "full" ? { ...option, disabled: !fullSearchAvailable } : option,
  );

  return (
    <div className="grid gap-6">
      <Choice
        legend="Opponent" name="agent" columns="grid-cols-3" disabled={busy}
        value={settings.agent} options={AGENT_OPTIONS}
        onChange={(agent) => setSettings({ ...settings, agent })}
      />
      <Choice
        legend="Search depth" name="depth" columns="grid-cols-7" disabled={busy || settings.agent === "random"}
        value={settings.depth} options={depthOptions}
        onChange={(depth) => setSettings({ ...settings, depth })}
      />
      <Choice legend="Your piece" name="piece" columns="grid-cols-2" value={human} options={SIDE_OPTIONS} onChange={reset} />
    </div>
  );
}
