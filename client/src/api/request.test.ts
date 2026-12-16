import assert from "node:assert/strict";
import { afterEach, test } from "node:test";

import { request } from "./request.ts";

const originalFetch = globalThis.fetch;
const sentRequests: { url: string; init: RequestInit | undefined }[] = [];

function respondWith(status: number, body: string) {
  globalThis.fetch = async (input: string | URL | Request, init?: RequestInit) => {
    sentRequests.push({ url: String(input), init });
    return new Response(body, { status, headers: { "Content-Type": "application/json" } });
  };
}

afterEach(() => {
  globalThis.fetch = originalFetch;
  sentRequests.length = 0;
});

test("sends a GET to the API path when there is no body", async () => {
  respondWith(200, "[]");

  await request("positions");

  assert.equal(sentRequests[0].url, "/api/positions");
  assert.equal(sentRequests[0].init, undefined);
});

test("sends the body as a JSON POST and returns the parsed response", async () => {
  respondWith(200, '{"move":3}');

  const response = await request<{ move: number }>("move", { agent: "minimax" });

  assert.deepEqual(response, { move: 3 });
  assert.equal(sentRequests[0].init?.method, "POST");
  assert.equal(sentRequests[0].init?.body, '{"agent":"minimax"}');
});

test("throws the server detail when the request fails", async () => {
  respondWith(400, '{"detail":"column 9 is not a legal move"}');

  await assert.rejects(request("state", {}), /column 9 is not a legal move/);
});

test("throws a generic message when the error has no readable detail", async () => {
  respondWith(422, '{"detail":[{"msg":"invalid agent"}]}');

  await assert.rejects(request("move", {}), /invalid request/);
});

test("throws a generic message when the error body is not JSON", async () => {
  respondWith(500, "Internal Server Error");

  await assert.rejects(request("move", {}), /invalid request/);
});
