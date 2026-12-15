/** Lee el texto de un JSON de posición. La validez del tablero la decide el servidor. */
export function parsePosition(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch {
    throw new Error("el archivo no es un JSON válido");
  }
  const { tablero, turno } = data ?? {};
  if (!Array.isArray(tablero) || !tablero.every((row) => typeof row === "string") || typeof turno !== "string") {
    throw new Error('el JSON necesita "tablero" (lista de textos) y "turno"');
  }
  return { tablero, turno };
}
