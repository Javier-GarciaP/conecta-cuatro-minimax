export function parsePosition(text) {
  let parsedPosition;
  try {
    parsedPosition = JSON.parse(text);
  } catch {
    throw new Error("el archivo no es un JSON válido");
  }
  const { tablero, turno } = parsedPosition ?? {};
  if (!Array.isArray(tablero) || !tablero.every((row) => typeof row === "string") || typeof turno !== "string") {
    throw new Error('el JSON necesita "tablero" (lista de textos) y "turno"');
  }
  return { tablero, turno };
}
