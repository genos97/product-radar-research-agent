import { isSupabaseConfigured } from "../lib/config.ts";
import { getSupabase } from "../lib/supabase.ts";

export type TimelineAnalyticsEventType =
  | "page_view"
  | "upload_click"
  | "timeline_extracted"
  | "extract_failed"
  | "reel_generated"
  | "reel_downloaded"
  | "button_click";

export interface TrackOptions {
  label?: string;
  page?: string;
  durationSec?: number;
  theme?: string;
  isTest?: boolean;
}

const VID_KEY = "celera_tl_vid";
const SID_KEY = "celera_tl_sid";
const TEST_FLAG_KEY = "celera_analytics_is_test";

function generateId(prefix: string): string {
  try {
    if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
      return `${prefix}_${crypto.randomUUID().replaceAll("-", "")}`;
    }
  } catch {
    // fallback below
  }
  return `${prefix}_${Date.now().toString(36)}${Math.random().toString(36).slice(2, 12)}`;
}

export function getVisitorId(): string {
  try {
    const existing = localStorage.getItem(VID_KEY);
    if (existing && existing.length >= 8) return existing;
    const next = generateId("v");
    localStorage.setItem(VID_KEY, next);
    return next;
  } catch {
    return generateId("v");
  }
}

export function getSessionId(): string {
  try {
    const existing = sessionStorage.getItem(SID_KEY);
    if (existing && existing.length >= 8) return existing;
    const next = generateId("s");
    sessionStorage.setItem(SID_KEY, next);
    return next;
  } catch {
    return generateId("s");
  }
}

export function isBrowserMarkedAsTest(): boolean {
  try {
    if (typeof window !== "undefined") {
      if (/^(localhost|127\.0\.0\.1)$/i.test(window.location.hostname)) return true;
      const params = new URLSearchParams(window.location.search);
      if (params.get("test") === "1") return true;
    }
    return localStorage.getItem(TEST_FLAG_KEY) === "1";
  } catch {
    return false;
  }
}

export function setBrowserMarkedAsTest(enabled: boolean): void {
  try {
    if (enabled) localStorage.setItem(TEST_FLAG_KEY, "1");
    else localStorage.removeItem(TEST_FLAG_KEY);
  } catch {
    // ignore storage errors
  }
}

function getReferrerHost(): string {
  try {
    if (typeof document === "undefined" || !document.referrer) return "";
    const host = new URL(document.referrer).hostname.toLowerCase();
    if (typeof window !== "undefined" && host === window.location.hostname.toLowerCase()) return "";
    return host.slice(0, 80);
  } catch {
    return "";
  }
}

export function trackTimelineEvent(
  eventType: TimelineAnalyticsEventType,
  opts: TrackOptions = {},
): void {
  if (!isSupabaseConfigured()) return;

  const payload = {
    event_type: eventType,
    visitor_id: getVisitorId(),
    session_id: getSessionId(),
    is_test: Boolean(opts.isTest) || isBrowserMarkedAsTest(),
    page: (opts.page ?? (typeof window !== "undefined" ? window.location.pathname : "/timeline")).slice(0, 64),
    label: (opts.label ?? "").slice(0, 64),
    referrer_host: getReferrerHost(),
    duration_sec: opts.durationSec ?? null,
    theme: (opts.theme ?? "").slice(0, 32),
  };

  try {
    const sb = getSupabase();
    void sb.functions
      .invoke("timeline-analytics-ingest", { body: payload })
      .catch(() => {
        // analytics must never disrupt UX
      });
  } catch {
    // ignore
  }
}
