import assert from "node:assert/strict";
import { after, afterEach, before, test } from "node:test";

import { api } from "./client.ts";

const originalFetch = globalThis.fetch;
const sentRequests: { url: string; body: unknown }[] = [];

before(() => {
  globalThis.fetch = async (input: string | URL | Request, init?: RequestInit) => {
    sentRequests.push({ url: String(input), body: init?.body ? JSON.parse(String(init.body)) : undefined });
    return new Response("{}", { status: 200 });
  };
});

afterEach(() => {
  sentRequests.length = 0;
});

after(() => {
  globalThis.fetch = originalFetch;
});

test("state sends the board, the turn and the played column", async () => {
  await api.state(["......."], "X", 3);

  assert.deepEqual(sentRequests[0], { url: "/api/state", body: { board: ["......."], turn: "X", column: 3 } });
});

test("move sends the board together with the agent settings", async () => {
  await api.move({ board: ["......."], turn: "O", agent: "alphabeta", depth: "full" });

  assert.deepEqual(sentRequests[0], {
    url: "/api/move",
    body: { board: ["......."], turn: "O", agent: "alphabeta", depth: "full" },
  });
});

test("compare sends the board and the depth", async () => {
  await api.compare({ board: ["......."], turn: "X", depth: 2 });

  assert.deepEqual(sentRequests[0], { url: "/api/compare", body: { board: ["......."], turn: "X", depth: 2 } });
});

test("positions reads the saved positions without a body", async () => {
  await api.positions();

  assert.deepEqual(sentRequests[0], { url: "/api/positions", body: undefined });
});
