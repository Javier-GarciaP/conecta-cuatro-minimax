async function request(path, body) {
  const response = await fetch(`/api/${path}`, body && {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await response.json().catch(() => null);
  if (!response.ok) {
    const detail = typeof data?.detail === "string" ? data.detail : "petición no válida";
    throw new Error(detail);
  }
  return data;
}

export const api = {
  state: (tablero, turno, columna) => request("state", { tablero, turno, columna }),
  move: (body) => request("move", body),
  compare: (body) => request("compare", body),
  positions: () => request("positions"),
};
