import { getSupabase } from "./supabase.ts";

const PENDING_APP_LOGIN_KEY = "celera_pending_app_login";
const PENDING_RETURN_PATH_KEY = "celera_pending_return_path";
const THREE_DAYS_MS = 3 * 86400 * 1000;

export interface SubscriptionRow {
  id: string;
  provider: "razorpay" | "mor" | "msstore" | "promo";
  provider_sub_id: string;
  plan_id: "pro_monthly" | "pro_yearly" | "pro_promo";
  status: "pending" | "active" | "past_due" | "cancelled" | "expired";
  current_period_end: string | null;
  cancel_at_period_end: boolean;
  created_at: string;
  updated_at: string;
}

export interface SetupStatus {
  signedIn: boolean;
  userId: string | null;
  email: string;
  username: string | null;
  plan: "free" | "pro";
  proUntil: string | null;
  subscriptions: SubscriptionRow[];
  hasPassword: boolean;
}

export function computeEntitlementFromSubs(
  subs: Array<Pick<SubscriptionRow, "status" | "current_period_end">>,
  nowMs = Date.now(),
): { plan: "free" | "pro"; proUntil: string | null } {
  let maxEndMs = 0;
  let maxEndIso: string | null = null;
  for (const s of subs) {
    if (s.status !== "active" && s.status !== "past_due" && s.status !== "cancelled") continue;
    if (!s.current_period_end) continue;
    const ms = Date.parse(s.current_period_end);
    if (Number.isFinite(ms) && ms > maxEndMs) {
      maxEndMs = ms;
      maxEndIso = s.current_period_end;
    }
  }
  const isPro = maxEndMs > 0 && maxEndMs + THREE_DAYS_MS > nowMs;
  return {
    plan: isPro ? "pro" : "free",
    proUntil: maxEndIso,
  };
}

export async function fetchSetupStatus(): Promise<SetupStatus> {
  const sb = getSupabase();
  const { data: userData } = await sb.auth.getUser();
  const user = userData.user;
  if (!user) {
    return {
      signedIn: false,
      userId: null,
      email: "",
      username: null,
      plan: "free",
      proUntil: null,
      subscriptions: [],
      hasPassword: false,
    };
  }

  const [profRes, pwRes, subsRes] = await Promise.all([
    sb.from("profiles").select("username").eq("id", user.id).maybeSingle(),
    sb.rpc("has_password"),
    sb
      .from("subscriptions")
      .select(
        "id, provider, provider_sub_id, plan_id, status, current_period_end, cancel_at_period_end, created_at, updated_at",
      )
      .eq("user_id", user.id)
      .order("updated_at", { ascending: false }),
  ]);

  const subscriptions = Array.isArray(subsRes.data) ? (subsRes.data as SubscriptionRow[]) : [];
  const ent = computeEntitlementFromSubs(subscriptions);

  return {
    signedIn: true,
    userId: user.id,
    email: user.email ?? "",
    username: (profRes.data?.username as string | null) ?? null,
    plan: ent.plan,
    proUntil: ent.proUntil,
    subscriptions,
    hasPassword: Boolean(pwRes.data),
  };
}

export function savePendingAppLoginQuery(query: string): void {
  if (query) {
    sessionStorage.setItem(PENDING_APP_LOGIN_KEY, query);
  }
}

export function getPendingAppLoginQuery(): string | null {
  return sessionStorage.getItem(PENDING_APP_LOGIN_KEY);
}

export function clearPendingAppLoginQuery(): void {
  sessionStorage.removeItem(PENDING_APP_LOGIN_KEY);
}

export function sanitizeNextPath(raw: string | null | undefined): string | null {
  if (!raw) return null;
  const trimmed = raw.trim();
  if (!trimmed.startsWith("/")) return null;
  if (trimmed.startsWith("//") || trimmed.startsWith("/\\")) return null;
  if (/[\r\n\0]/.test(trimmed)) return null;
  try {
    const parsed = new URL(trimmed, "https://celera.invalid");
    if (parsed.origin !== "https://celera.invalid") return null;
    return `${parsed.pathname}${parsed.search}${parsed.hash}`;
  } catch {
    return null;
  }
}

export function savePendingReturnPath(path: string): void {
  const safe = sanitizeNextPath(path);
  if (safe) {
    sessionStorage.setItem(PENDING_RETURN_PATH_KEY, safe);
  }
}

export function consumePendingReturnPath(): string | null {
  const val = sessionStorage.getItem(PENDING_RETURN_PATH_KEY);
  if (val) sessionStorage.removeItem(PENDING_RETURN_PATH_KEY);
  return sanitizeNextPath(val);
}

export function navigateAfterAuth(): void {
  const pendingApp = getPendingAppLoginQuery();
  if (pendingApp) {
    navigateTo(`/app-login${pendingApp}`);
    return;
  }
  const returnPath = consumePendingReturnPath();
  if (returnPath) {
    if (
      returnPath === "/" ||
      returnPath === "/apexbridge" ||
      returnPath.startsWith("/apexbridge?") ||
      returnPath.startsWith("/apexbridge#") ||
      returnPath.startsWith("/apexbridge/") ||
      returnPath === "/timeline" ||
      returnPath.startsWith("/timeline?") ||
      returnPath.startsWith("/timeline#") ||
      returnPath.startsWith("/timeline/") ||
      returnPath === "/ops-studio-7x9k" ||
      returnPath.startsWith("/ops-studio-7x9k?") ||
      returnPath.startsWith("/ops-studio-7x9k#") ||
      returnPath.startsWith("/ops-studio-7x9k/")
    ) {
      window.location.assign(returnPath);
      return;
    }
    navigateTo(returnPath);
    return;
  }
  navigateTo("/account");
}

export function navigateTo(path: string): void {
  window.history.pushState({}, "", path);
  window.dispatchEvent(new PopStateEvent("popstate"));
}
