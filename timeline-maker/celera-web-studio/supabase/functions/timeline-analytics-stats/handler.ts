import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";

export interface AnalyticsStatsStore {
  getUserFromAuthHeader(authHeader: string): Promise<{ id: string; email: string | null } | null>;
  isOwnerEmail(email: string): Promise<boolean>;
  getSummary(sinceIso: string | null): Promise<Record<string, unknown>>;
}

export function resolveRangeSince(range: string, nowMs = Date.now()): string | null {
  switch (range) {
    case "24h":
      return new Date(nowMs - 24 * 3600 * 1000).toISOString();
    case "7d":
      return new Date(nowMs - 7 * 24 * 3600 * 1000).toISOString();
    case "30d":
      return new Date(nowMs - 30 * 24 * 3600 * 1000).toISOString();
    case "all":
    default:
      return null;
  }
}

export async function handleTimelineAnalyticsStats(
  req: Request,
  store: AnalyticsStatsStore,
  configuredOrigin?: string,
  ownerEmailsEnv = "",
): Promise<Response> {
  const preflight = handleCorsPreflight(req, configuredOrigin);
  if (preflight) return preflight;

  const origin = resolveAllowedOrigin(req.headers.get("origin"), configuredOrigin);
  if (req.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405, origin);
  }

  const user = await store.getUserFromAuthHeader(req.headers.get("authorization") ?? "");
  if (!user) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  const email = (user.email ?? "").trim().toLowerCase();
  const envSet = new Set(
    ownerEmailsEnv
      .split(",")
      .map((s) => s.trim().toLowerCase())
      .filter(Boolean),
  );
  const allowed = Boolean(email) && (envSet.has(email) || (await store.isOwnerEmail(email)));
  if (!allowed) {
    return jsonResponse({ error: "forbidden" }, 403, origin);
  }

  let body: Record<string, unknown> = {};
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    body = {};
  }

  const range = typeof body.range === "string" ? body.range : "7d";
  const sinceIso = resolveRangeSince(range);

  try {
    const summary = await store.getSummary(sinceIso);
    return jsonResponse({ range, owner_email: email, ...summary }, 200, origin);
  } catch {
    return jsonResponse({ error: "stats_failed" }, 500, origin);
  }
}
