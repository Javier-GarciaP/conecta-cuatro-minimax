import assert from "node:assert/strict";
import { test } from "node:test";

import { parsePosition } from "./parsePosition.ts";

test("returns board and turn from a saved position", () => {
  const text = JSON.stringify({ id: "x", turn: "X", board: ["......."], expected: {} });

  assert.deepEqual(parsePosition(text), { board: ["......."], turn: "X" });
});

test("rejects text that is not JSON", () => {
  assert.throws(() => parsePosition("hello"), /valid JSON/);
});

test("rejects JSON without board or turn", () => {
  assert.throws(() => parsePosition('{"turn":"X"}'), /board/);
  assert.throws(() => parsePosition("null"), /board/);
});

test("rejects a turn that is not X or O", () => {
  assert.throws(() => parsePosition('{"board":["......."],"turn":"Z"}'), /X or O/);
});
