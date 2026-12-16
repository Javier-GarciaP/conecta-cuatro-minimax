import assert from "node:assert/strict";
import { test } from "node:test";

import type { GameState } from "../../api/types.ts";
import { INITIAL_GAME } from "./initialGame.ts";
import { statusText } from "./statusText.ts";

const gameWith = (changes: Partial<GameState>): GameState => ({ ...INITIAL_GAME, ...changes });

test("tells the human it is their turn", () => {
  assert.equal(statusText(gameWith({ turn: "X" }), "X", false, true), "Your turn");
});

test("tells that the AI is thinking while a request is running", () => {
  assert.equal(statusText(gameWith({ turn: "O" }), "X", true, true), "The AI is thinking");
});

test("tells that it is the AI's turn when nothing is running", () => {
  assert.equal(statusText(gameWith({ turn: "O" }), "X", false, true), "AI's turn");
});

test("congratulates the human when they win", () => {
  assert.equal(statusText(gameWith({ winner: "X" }), "X", false, true), "You won!");
});

test("reports the AI win", () => {
  assert.equal(statusText(gameWith({ winner: "O" }), "X", false, true), "The AI won");
});

test("reports a draw", () => {
  assert.equal(statusText(gameWith({ draw: true, legal_moves: [] }), "X", false, true), "Draw: the board is full");
});

test("describes a loaded position that is already finished", () => {
  assert.equal(statusText(gameWith({ winner: "X" }), "O", false, false), "Finished position: X won");
});
