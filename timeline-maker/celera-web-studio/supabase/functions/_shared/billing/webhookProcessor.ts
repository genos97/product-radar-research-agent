import { jsonResponse } from "../http.ts";
import type { BillingProvider, BillingStore, ProviderId } from "./types.ts";

export async function handleProviderWebhook(opts: {
  req: Request;
  providerName: Extract<ProviderId, "razorpay" | "mor">;
  provider: BillingProvider;
  store: BillingStore;
  nowMs?: number;
}): Promise<Response> {
  const { req, providerName, provider, store } = opts;
  const nowMs = opts.nowMs ?? Date.now();

  if (req.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405);
  }

  const rawBody = await req.text();
  const sigValid = await provider.verifyWebhook(rawBody, req.headers);
  if (!sigValid) {
    return jsonResponse({ error: "invalid_signature" }, 401);
  }

  let parsed: unknown;
  try {
    parsed = JSON.parse(rawBody);
  } catch {
    return jsonResponse({ error: "invalid_json" }, 400);
  }

  const headerEventId =
    req.headers.get("x-razorpay-event-id") ?? req.headers.get("webhook-id") ?? null;
  const update = provider.toSubscriptionUpdate(parsed, headerEventId);

  const fallbackType =
    parsed && typeof parsed === "object"
      ? String((parsed as Record<string, unknown>).event ?? (parsed as Record<string, unknown>).type ?? "unknown")
      : "unknown";
  const eventType = update?.event_type ?? fallbackType;
  const eventId = update?.event_id ?? headerEventId ?? `${eventType}:${nowMs}`;

  const isNew = await store.recordPaymentEventIfNew({
    provider: providerName,
    event_id: eventId,
    type: eventType,
    payload: parsed,
    received_at: new Date(nowMs).toISOString(),
  });

  if (!isNew) {
    return jsonResponse({ ok: true, duplicate: true }, 200);
  }

  try {
    if (!update) {
      await store.markPaymentEventProcessed(providerName, eventId, new Date(nowMs).toISOString());
      return jsonResponse({ ok: true, ignored: true }, 200);
    }

    const existing = await store.getSubscriptionByProviderId(providerName, update.provider_sub_id);
    const userId = update.user_id ?? existing?.user_id;
    if (!userId) {
      await store.markPaymentEventError(providerName, eventId, "missing_user_id");
      return jsonResponse({ ok: true, unmatched: true }, 200);
    }

    let currentPeriodEnd =
      update.current_period_end !== undefined
        ? update.current_period_end
        : existing?.current_period_end ?? null;

    if (typeof update.duration_days === "number" && update.duration_days > 0) {
      if (existing?.status === "active" && existing.current_period_end) {
        currentPeriodEnd = existing.current_period_end;
      } else {
        const ent = await store.getCurrentEntitlement(userId);
        const existingProMs = ent.plan === "pro" && ent.pro_until ? Date.parse(ent.pro_until) : 0;
        const baseMs = Math.max(nowMs, Number.isFinite(existingProMs) ? existingProMs : 0);
        currentPeriodEnd = new Date(baseMs + update.duration_days * 86400 * 1000).toISOString();
      }
    }

    await store.upsertSubscription({
      user_id: userId,
      provider: providerName,
      provider_sub_id: update.provider_sub_id,
      plan_id: update.plan_id ?? existing?.plan_id ?? "pro_monthly",
      status: update.status,
      current_period_end: currentPeriodEnd,
      cancel_at_period_end:
        update.cancel_at_period_end !== undefined
          ? update.cancel_at_period_end
          : existing?.cancel_at_period_end ?? false,
      updated_at: new Date(nowMs).toISOString(),
    });

    await store.markPaymentEventProcessed(providerName, eventId, new Date(nowMs).toISOString());
    return jsonResponse({ ok: true }, 200);
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    await store.markPaymentEventError(providerName, eventId, msg);
    return jsonResponse({ error: "webhook_processing_failed" }, 500);
  }
}
