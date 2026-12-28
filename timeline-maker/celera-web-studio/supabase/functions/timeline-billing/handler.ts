import type { BillingStore } from "../_shared/billing/types.ts";
import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";

export async function handleTimelineBilling(
  req: Request,
  store: BillingStore,
  configuredOrigin?: string,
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

  let body: Record<string, unknown>;
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    return jsonResponse({ error: "invalid_json" }, 400, origin);
  }

  const action = typeof body.action === "string" ? body.action : "";

  if (action === "status") {
    const [ent, usage] = await Promise.all([
      store.getCurrentEntitlement(user.id),
      store.getTimelineUsage
        ? store.getTimelineUsage(user.id)
        : Promise.resolve({ free_trial_used: false, total_exports: 0 }),
    ]);
    return jsonResponse(
      {
        plan: ent.plan,
        pro_until: ent.pro_until,
        free_trial_used: usage.free_trial_used,
        total_exports: usage.total_exports,
      },
      200,
      origin,
    );
  }

  if (action === "authorize_export") {
    if (!store.consumeTimelineExport) {
      return jsonResponse({ error: "store_not_configured" }, 500, origin);
    }
    const res = await store.consumeTimelineExport(user.id);
    if (!res.allowed) {
      return jsonResponse(
        {
          allowed: false,
          error: "premium_required",
          free_trial_used: res.free_trial_used,
          total_exports: res.total_exports,
          is_pro: res.is_pro,
        },
        402,
        origin,
      );
    }
    return jsonResponse(
      {
        allowed: true,
        source: res.source,
        free_trial_used: res.free_trial_used,
        total_exports: res.total_exports,
        is_pro: res.is_pro,
      },
      200,
      origin,
    );
  }

  return jsonResponse({ error: "invalid_action" }, 400, origin);
}
