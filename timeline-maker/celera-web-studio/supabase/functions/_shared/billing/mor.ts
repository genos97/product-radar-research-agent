import { constantTimeEqual } from "../crypto.ts";
import type { BillingProvider, CheckoutResult, PaidPlanId, PlanId, SubscriptionUpdate } from "./types.ts";

export interface DodoConfig {
  apiKey: string;
  webhookSecret: string;
  productMonthly: string;
  productYearly: string;
  env?: "test_mode" | "live_mode";
  returnUrl: string;
  fetchFn?: typeof fetch;
  nowSecFn?: () => number;
}

const MAX_WEBHOOK_AGE_SEC = 300;

function decodeWebhookSecret(secret: string): Uint8Array {
  const raw = secret.startsWith("whsec_") ? secret.slice("whsec_".length) : secret;
  const bin = atob(raw);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) {
    bytes[i] = bin.charCodeAt(i);
  }
  return bytes;
}

function bytesToBase64(bytes: Uint8Array): string {
  let bin = "";
  for (let i = 0; i < bytes.length; i++) {
    bin += String.fromCharCode(bytes[i]);
  }
  return btoa(bin);
}

function toIsoOrNull(val: unknown): string | null {
  if (typeof val !== "string" || !val) return null;
  const ms = Date.parse(val);
  return Number.isFinite(ms) ? new Date(ms).toISOString() : null;
}

export function createMorProvider(cfg: DodoConfig): BillingProvider {
  const fetchImpl = cfg.fetchFn ?? fetch;
  const nowSec = cfg.nowSecFn ?? (() => Math.floor(Date.now() / 1000));
  const baseUrl =
    cfg.env === "live_mode" ? "https://live.dodopayments.com" : "https://test.dodopayments.com";

  return {
    async createCheckout(u, planId: PaidPlanId): Promise<CheckoutResult> {
      const productId = planId === "pro_yearly" ? cfg.productYearly : cfg.productMonthly;
      const res = await fetchImpl(`${baseUrl}/checkouts`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${cfg.apiKey}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          product_cart: [{ product_id: productId, quantity: 1 }],
          customer: { email: u.email },
          metadata: {
            user_id: u.userId,
            plan_id: planId,
          },
          return_url: cfg.returnUrl,
        }),
      });
      if (!res.ok) {
        const text = await res.text().catch(() => "");
        throw new Error(`dodo_create_failed:${res.status}:${text}`);
      }
      const data = (await res.json()) as { checkout_url?: string; session_id?: string };
      if (!data.checkout_url || !data.session_id) {
        throw new Error("dodo_missing_checkout_url");
      }
      return {
        provider: "mor",
        url: data.checkout_url,
        subscription_id: data.session_id,
      };
    },

    async verifyWebhook(rawBody: string, headers: Headers): Promise<boolean> {
      const msgId = (headers.get("webhook-id") ?? "").trim();
      const msgTs = (headers.get("webhook-timestamp") ?? "").trim();
      const sigHeader = (headers.get("webhook-signature") ?? "").trim();
      if (!msgId || !msgTs || !sigHeader || !cfg.webhookSecret) return false;

      const tsNum = Number.parseInt(msgTs, 10);
      if (!Number.isFinite(tsNum) || Math.abs(nowSec() - tsNum) > MAX_WEBHOOK_AGE_SEC) {
        return false;
      }

      let secretBytes: Uint8Array;
      try {
        secretBytes = decodeWebhookSecret(cfg.webhookSecret);
      } catch {
        return false;
      }

      const key = await crypto.subtle.importKey(
        "raw",
        secretBytes as BufferSource,
        { name: "HMAC", hash: "SHA-256" },
        false,
        ["sign"],
      );
      const signedContent = `${msgId}.${msgTs}.${rawBody}`;
      const sigBuf = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(signedContent));
      const expectedB64 = bytesToBase64(new Uint8Array(sigBuf));

      const tokens = sigHeader.split(/\s+/);
      for (const tok of tokens) {
        const [ver, sigVal] = tok.split(",", 2);
        if (ver === "v1" && sigVal && constantTimeEqual(sigVal, expectedB64)) {
          return true;
        }
      }
      return false;
    },

    toSubscriptionUpdate(event: unknown, headerEventId?: string | null): SubscriptionUpdate | null {
      if (!event || typeof event !== "object") return null;
      const ev = event as Record<string, unknown>;
      const eventType = typeof ev.type === "string" ? ev.type : "";
      const data = (ev.data ?? {}) as Record<string, unknown>;
      const metadata = (data.metadata ?? {}) as Record<string, unknown>;

      const subId =
        (typeof data.subscription_id === "string" && data.subscription_id) ||
        (eventType.startsWith("subscription.") && typeof data.id === "string" ? data.id : "") ||
        "";
      if (!subId) return null;

      const userId = typeof metadata.user_id === "string" ? metadata.user_id : undefined;
      const rawPlan = metadata.plan_id;
      const planId: PlanId | undefined =
        rawPlan === "pro_monthly" || rawPlan === "pro_yearly" ? rawPlan : undefined;
      const periodEnd =
        toIsoOrNull(data.next_billing_date) ??
        toIsoOrNull(data.current_period_end) ??
        toIsoOrNull(data.expires_at);
      const tsStr = typeof ev.timestamp === "string" ? ev.timestamp : "";
      const eventId = headerEventId || `${eventType}:${subId}:${tsStr}`;

      switch (eventType) {
        case "subscription.active":
        case "subscription.renewed":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "active",
            current_period_end: periodEnd,
            cancel_at_period_end: Boolean(data.cancel_at_next_billing_date),
          };
        case "subscription.on_hold":
        case "subscription.failed":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "past_due",
            current_period_end: periodEnd,
          };
        case "subscription.cancelled":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "cancelled",
            current_period_end: periodEnd,
            cancel_at_period_end: true,
          };
        case "subscription.expired":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "expired",
            current_period_end: periodEnd,
          };
        case "refund.succeeded":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            status: "expired",
            current_period_end: new Date(nowSec() * 1000).toISOString(),
            cancel_at_period_end: false,
          };
        default:
          return null;
      }
    },

    async cancelAtPeriodEnd(providerSubId: string): Promise<void> {
      const res = await fetchImpl(`${baseUrl}/subscriptions/${encodeURIComponent(providerSubId)}`, {
        method: "PATCH",
        headers: {
          Authorization: `Bearer ${cfg.apiKey}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ cancel_at_next_billing_date: true }),
      });
      if (!res.ok) {
        const text = await res.text().catch(() => "");
        throw new Error(`dodo_cancel_failed:${res.status}:${text}`);
      }
    },

    async resume(providerSubId: string): Promise<void> {
      const res = await fetchImpl(`${baseUrl}/subscriptions/${encodeURIComponent(providerSubId)}`, {
        method: "PATCH",
        headers: {
          Authorization: `Bearer ${cfg.apiKey}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ cancel_at_next_billing_date: false }),
      });
      if (!res.ok) {
        const text = await res.text().catch(() => "");
        throw new Error(`dodo_resume_failed:${res.status}:${text}`);
      }
    },
  };
}
