export function resolveAllowedOrigin(reqOrigin: string | null, configuredOrigin?: string): string {
  const fallback = configuredOrigin && configuredOrigin.trim() ? configuredOrigin.trim() : "*";
  if (!reqOrigin) return fallback;
  if (configuredOrigin && reqOrigin === configuredOrigin.trim()) {
    return reqOrigin;
  }
  if (/^http:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/.test(reqOrigin)) {
    return reqOrigin;
  }
  return fallback;
}

export function corsHeaders(origin: string): Record<string, string> {
  return {
    "Access-Control-Allow-Origin": origin,
    "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, x-celera-device",
    "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
    "Vary": "Origin",
  };
}

export function jsonResponse(data: unknown, status: number, origin = "*"): Response {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      ...corsHeaders(origin),
      "Content-Type": "application/json",
      "Cache-Control": "no-store",
    },
  });
}

export function handleCorsPreflight(req: Request, configuredOrigin?: string): Response | null {
  if (req.method !== "OPTIONS") return null;
  const origin = resolveAllowedOrigin(req.headers.get("origin"), configuredOrigin);
  return new Response("ok", { status: 200, headers: corsHeaders(origin) });
}
