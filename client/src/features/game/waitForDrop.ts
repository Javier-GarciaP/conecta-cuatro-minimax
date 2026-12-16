const DROP_ANIMATION_MS = 450;

export function waitForDrop(): Promise<void> {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  return new Promise((resolve) => setTimeout(resolve, reducedMotion ? 0 : DROP_ANIMATION_MS));
}
