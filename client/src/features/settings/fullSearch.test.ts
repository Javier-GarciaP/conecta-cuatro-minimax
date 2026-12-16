import assert from "node:assert/strict";
import { test } from "node:test";

import { isFullSearchAvailable } from "./fullSearch.ts";

test("full search is not available on an empty board", () => {
  assert.equal(isFullSearchAvailable(Array(6).fill(".......")), false);
});

test("full search is available with exactly twelve empty cells", () => {
  const board = [".......", ".....XO", "XOXOXOX", "OXOXOXO", "XOXOXOX", "OXOXOXO"];

  assert.equal(isFullSearchAvailable(board), true);
});

test("full search is not available with thirteen empty cells", () => {
  const board = [".......", "......O", "XOXOXOX", "OXOXOXO", "XOXOXOX", "OXOXOXO"];

  assert.equal(isFullSearchAvailable(board), false);
});
