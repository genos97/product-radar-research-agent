import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type {
  BillingCurrency,
  BillingProvider,
  BillingStore,
  CheckoutMode,
  PaidPlanId,
} from "../_shared/billing/types.ts";

export interface CheckoutProviders {
  razorpay: BillingProvider;
  mor?: BillingProvider;
}

export async function handleBillingCheckout(
  req: Request,
  store: BillingStore,
  providers: CheckoutProviders,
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

  let body: { plan_id?: unknown; country?: unknown; mode?: unknown };
  try {
    body = (await req.json()) as { plan_id?: unknown; country?: unknown; mode?: unknown };
  } catch {
    return jsonResponse({ error: "invalid_json" }, 400, origin);
  }

  const planId = body.plan_id;
  if (planId !== "pro_monthly" && planId !== "pro_yearly") {
    return jsonResponse({ error: "invalid_plan" }, 400, origin);
  }
  const country = typeof body.country === "string" ? body.country.trim().toUpperCase() : "US";
  const mode: CheckoutMode = body.mode === "onetime" ? "onetime" : "subscription";

  const ent = await store.getCurrentEntitlement(user.id);
  const existingSub = await store.getLatestManageableSubscription(user.id);
  if (
    ent.plan === "pro" &&
    existingSub &&
    existingSub.status === "active" &&
    !existingSub.cancel_at_period_end
  ) {
    return jsonResponse({ error: "already_subscribed" }, 409, origin);
  }

  const providerName = "razorpay";
  const provider = providers.razorpay;
  const currency: BillingCurrency = country === "IN" ? "INR" : "USD";

  try {
    const result = await provider.createCheckout(
      { userId: user.id, email: user.email ?? "" },
      planId as PaidPlanId,
      currency,
      mode,
    );

    const providerSubId = result.order_id ?? result.subscription_id ?? "";
    if (!providerSubId) {
      throw new Error("missing_provider_checkout_id");
    }

    await store.upsertSubscription({
      user_id: user.id,
      provider: providerName,
      provider_sub_id: providerSubId,
      plan_id: planId,
      status: "pending",
      current_period_end: null,
      cancel_at_period_end: mode === "onetime",
      updated_at: new Date(nowMs).toISOString(),
    });

    return jsonResponse(result, 200, origin);
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    return jsonResponse({ error: "checkout_failed", detail: msg }, 502, origin);
  }
}
