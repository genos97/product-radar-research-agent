import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";

export const ALLOWED_EVENTS = new Set([
  "page_view",
  "upload_click",
  "timeline_extracted",
  "extract_failed",
  "reel_generated",
  "reel_downloaded",
  "button_click",
]);

export interface AnalyticsEventRow {
  event_type: string;
  visitor_id: string;
  session_id: string;
  is_test: boolean;
  is_authed: boolean;
  page: string;
  label: string;
  referrer_host: string;
  duration_sec: number | null;
  theme: string;
}

export interface AnalyticsIngestStore {
  getUserFromAuthHeader(authHeader: string): Promise<{ id: string; email: string | null } | null>;
  isOwnerEmail(email: string): Promise<boolean>;
  insertEvent(row: AnalyticsEventRow): Promise<void>;
}

function clampStr(v: unknown, max: number): string {
  if (typeof v !== "string") return "";
  return v.trim().slice(0, max);
}

export function isLocalOrigin(originHeader: string | null): boolean {
  if (!originHeader) return false;
  return /^http:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/i.test(originHeader.trim());
}

export async function handleTimelineAnalyticsIngest(
  req: Request,
  store: AnalyticsIngestStore,
  configuredOrigin?: string,
  ownerEmailsEnv = "",
): Promise<Response> {
  const preflight = handleCorsPreflight(req, configuredOrigin);
  if (preflight) return preflight;

  const reqOrigin = req.headers.get("origin");
  const origin = resolveAllowedOrigin(reqOrigin, configuredOrigin);
  if (req.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405, origin);
  }

  let body: Record<string, unknown>;
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    return jsonResponse({ error: "invalid_json" }, 400, origin);
  }

  const eventType = clampStr(body.event_type, 40);
  if (!ALLOWED_EVENTS.has(eventType)) {
    return jsonResponse({ error: "invalid_event_type" }, 400, origin);
  }

  const visitorId = clampStr(body.visitor_id, 64);
  if (visitorId.length < 8) {
    return jsonResponse({ error: "invalid_visitor_id" }, 400, origin);
  }

  const sessionId = clampStr(body.session_id, 64);
  const page = clampStr(body.page, 64) || "/timeline";
  const label = clampStr(body.label, 64);
  const referrerHost = clampStr(body.referrer_host, 80).toLowerCase();
  const theme = clampStr(body.theme, 32);

  let durationSec: number | null = null;
  if (typeof body.duration_sec === "number" && Number.isFinite(body.duration_sec)) {
    const rounded = Math.round(body.duration_sec);
    if (rounded > 0 && rounded <= 300) durationSec = rounded;
  }

  // Determine real vs test server-side (owner account, localhost, or explicit client test flag)
  let isAuthed = false;
  let isOwner = false;
  const authHeader = req.headers.get("authorization") ?? "";
  if (authHeader.startsWith("Bearer ") && authHeader.length > 10) {
    const user = await store.getUserFromAuthHeader(authHeader);
    if (user) {
      isAuthed = true;
      const email = (user.email ?? "").trim().toLowerCase();
      if (email) {
        const envSet = new Set(
          ownerEmailsEnv
            .split(",")
            .map((s) => s.trim().toLowerCase())
            .filter(Boolean),
        );
        if (envSet.has(email)) {
          isOwner = true;
        } else {
          isOwner = await store.isOwnerEmail(email);
        }
      }
    }
  }

  const isTest = Boolean(body.is_test) || isOwner || isLocalOrigin(reqOrigin);

  try {
    await store.insertEvent({
      event_type: eventType,
      visitor_id: visitorId,
      session_id: sessionId,
      is_test: isTest,
      is_authed: isAuthed,
      page,
      label,
      referrer_host: referrerHost,
      duration_sec: durationSec,
      theme,
    });
  } catch {
    return jsonResponse({ error: "insert_failed" }, 500, origin);
  }

  return jsonResponse({ ok: true, is_test: isTest }, 200, origin);
}
