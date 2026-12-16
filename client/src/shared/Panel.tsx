import type { ReactNode } from "react";

export default function Panel({ children }: { children: ReactNode }) {
  return <section className="rounded-2xl bg-panel p-5">{children}</section>;
}
