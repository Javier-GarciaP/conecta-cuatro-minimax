const FALLBACK_ERROR = "invalid request";

function errorDetail(responseBody: unknown): string {
  if (responseBody && typeof responseBody === "object" && "detail" in responseBody && typeof responseBody.detail === "string") {
    return responseBody.detail;
  }
  return FALLBACK_ERROR;
}

export async function request<ResponseBody>(path: string, body?: object): Promise<ResponseBody> {
  const response = await fetch(`/api/${path}`, body && {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const responseBody: unknown = await response.json().catch(() => null);
  if (!response.ok) throw new Error(errorDetail(responseBody));
  return responseBody as ResponseBody;
}
