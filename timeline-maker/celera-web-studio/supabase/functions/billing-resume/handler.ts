import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { BillingProvider, BillingStore } from "../_shared/billing/types.ts";

export interface ResumeProviders {
  razorpay: BillingProvider;
  mor: BillingProvider;
}

export async function handleBillingResume(
  req: Request,
  store: BillingStore,
  providers: ResumeProviders,
  configuredOrigin?: string,
  nowMs = Date.now(),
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

  const sub = await store.getLatestManageableSubscription(user.id);
  if (!sub || (sub.provider !== "razorpay" && sub.provider !== "mor")) {
    return jsonResponse({ error: "no_active_subscription" }, 404, origin);
  }

  const provider = sub.provider === "razorpay" ? providers.razorpay : providers.mor;
  try {
    await provider.resume(sub.provider_sub_id);
    await store.upsertSubscription({
      user_id: sub.user_id,
      provider: sub.provider,
      provider_sub_id: sub.provider_sub_id,
      plan_id: sub.plan_id,
      status: "active",
      current_period_end: sub.current_period_end,
      cancel_at_period_end: false,
      updated_at: new Date(nowMs).toISOString(),
    });
    return jsonResponse({ ok: true, cancel_at_period_end: false }, 200, origin);
  } catch (err) {
    const code = (err as Error & { code?: string }).code;
    if (code === "resume_unsupported_razorpay") {
      return jsonResponse({ error: "resume_unsupported_razorpay" }, 409, origin);
    }
    const msg = err instanceof Error ? err.message : String(err);
    return jsonResponse({ error: "resume_failed", detail: msg }, 502, origin);
  }
}
