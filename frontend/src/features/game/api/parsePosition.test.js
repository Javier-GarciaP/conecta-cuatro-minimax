import assert from "node:assert/strict";
import { test } from "node:test";

import { parsePosition } from "./parsePosition.js";

test("returns board and turn from a saved position", () => {
  const text = JSON.stringify({ id: "x", turno: "X", tablero: ["......."], esperado: {} });

  assert.deepEqual(parsePosition(text), { tablero: ["......."], turno: "X" });
});

test("rejects text that is not JSON", () => {
  assert.throws(() => parsePosition("hola"), /JSON válido/);
});

test("rejects JSON without board or turn", () => {
  assert.throws(() => parsePosition('{"turno":"X"}'), /tablero/);
  assert.throws(() => parsePosition("null"), /tablero/);
});
