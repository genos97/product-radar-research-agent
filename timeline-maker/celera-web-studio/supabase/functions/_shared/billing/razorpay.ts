import { constantTimeEqual } from "../crypto.ts";
import type {
  BillingCurrency,
  BillingProvider,
  CheckoutMode,
  CheckoutResult,
  PaidPlanId,
  PlanId,
  SubscriptionUpdate,
} from "./types.ts";

const ONETIME_PRICES: Record<BillingCurrency, Record<PaidPlanId, { amount: number; days: number }>> = {
  INR: {
    pro_monthly: { amount: 4900, days: 30 },
    pro_yearly: { amount: 49900, days: 365 },
  },
  USD: {
    pro_monthly: { amount: 200, days: 30 },
    pro_yearly: { amount: 2000, days: 365 },
  },
};

export interface RazorpayConfig {
  keyId: string;
  keySecret: string;
  webhookSecret: string;
  planMonthly: string;
  planYearly: string;
  planUsdMonthly?: string;
  planUsdYearly?: string;
  fetchFn?: typeof fetch;
  nowMsFn?: () => number;
}

async function hmacSha256Hex(secret: string, message: string): Promise<string> {
  const key = await crypto.subtle.importKey(
    "raw",
    new TextEncoder().encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(message));
  const bytes = new Uint8Array(sig);
  let hex = "";
  for (let i = 0; i < bytes.length; i++) {
    hex += bytes[i].toString(16).padStart(2, "0");
  }
  return hex;
}

function unixSecToIso(sec: unknown): string | null {
  if (typeof sec !== "number" || !Number.isFinite(sec) || sec <= 0) return null;
  return new Date(sec * 1000).toISOString();
}

export function createRazorpayProvider(cfg: RazorpayConfig): BillingProvider {
  const fetchImpl = cfg.fetchFn ?? fetch;
  const nowMs = cfg.nowMsFn ?? (() => Date.now());

  return {
    async createCheckout(
      u,
      planId: PaidPlanId,
      currency: BillingCurrency = "INR",
      mode: CheckoutMode = "subscription",
    ): Promise<CheckoutResult> {
      const auth = btoa(`${cfg.keyId}:${cfg.keySecret}`);

      if (mode === "onetime") {
        const spec = ONETIME_PRICES[currency][planId];
        const receipt = `ab_${planId === "pro_yearly" ? "yr" : "mo"}_${nowMs()}`.slice(0, 40);
        const res = await fetchImpl("https://api.razorpay.com/v1/orders", {
          method: "POST",
          headers: {
            Authorization: `Basic ${auth}`,
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            amount: spec.amount,
            currency,
            receipt,
            notes: {
              user_id: u.userId,
              plan_id: planId,
              currency,
              mode: "onetime",
            },
          }),
        });
        if (!res.ok) {
          const text = await res.text().catch(() => "");
          throw new Error(`razorpay_order_failed:${res.status}:${text}`);
        }
        const data = (await res.json()) as { id?: string };
        if (!data.id || !data.id.startsWith("order_")) {
          throw new Error("razorpay_missing_order_id");
        }
        return {
          provider: "razorpay",
          mode: "onetime",
          key_id: cfg.keyId,
          order_id: data.id,
          amount: spec.amount,
          currency,
        };
      }

      const rzpPlanId =
        currency === "USD"
          ? planId === "pro_yearly"
            ? (cfg.planUsdYearly ?? "")
            : (cfg.planUsdMonthly ?? "")
          : planId === "pro_yearly"
            ? cfg.planYearly
            : cfg.planMonthly;
      if (!rzpPlanId) {
        throw new Error(
          currency === "USD" ? "razorpay_usd_plan_not_configured" : "razorpay_plan_not_configured",
        );
      }
      const totalCount = planId === "pro_yearly" ? 10 : 120;
      const res = await fetchImpl("https://api.razorpay.com/v1/subscriptions", {
        method: "POST",
        headers: {
          Authorization: `Basic ${auth}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          plan_id: rzpPlanId,
          total_count: totalCount,
          quantity: 1,
          customer_notify: 1,
          notes: {
            user_id: u.userId,
            plan_id: planId,
            currency,
          },
        }),
      });
      if (!res.ok) {
        const text = await res.text().catch(() => "");
        throw new Error(`razorpay_create_failed:${res.status}:${text}`);
      }
      const data = (await res.json()) as { id?: string };
      if (!data.id) {
        throw new Error("razorpay_missing_subscription_id");
      }
      return {
        provider: "razorpay",
        key_id: cfg.keyId,
        subscription_id: data.id,
      };
    },

    async verifyWebhook(rawBody: string, headers: Headers): Promise<boolean> {
      const sig = (headers.get("x-razorpay-signature") ?? "").trim().toLowerCase();
      if (!sig || !cfg.webhookSecret) return false;
      const expected = await hmacSha256Hex(cfg.webhookSecret, rawBody);
      return constantTimeEqual(sig, expected);
    },

    toSubscriptionUpdate(event: unknown, headerEventId?: string | null): SubscriptionUpdate | null {
      if (!event || typeof event !== "object") return null;
      const ev = event as Record<string, unknown>;
      const eventType = typeof ev.event === "string" ? ev.event : "";
      const payload = (ev.payload ?? {}) as Record<string, { entity?: Record<string, unknown> }>;
      const subEntity = payload.subscription?.entity;
      const payEntity = payload.payment?.entity;
      const orderEntity = payload.order?.entity;
      const refundEntity = payload.refund?.entity;

      const createdAt = typeof ev.created_at === "number" ? ev.created_at : 0;

      if (eventType === "payment.captured" || eventType === "order.paid") {
        // Subscription payments are handled by subscription.activated / subscription.charged.
        if (
          (typeof payEntity?.subscription_id === "string" && payEntity.subscription_id) ||
          (typeof payEntity?.invoice_id === "string" && payEntity.invoice_id)
        ) {
          return null;
        }
        const notes = (orderEntity?.notes ?? payEntity?.notes ?? {}) as Record<string, unknown>;
        if (notes.mode !== "onetime") return null;

        const orderId =
          (typeof orderEntity?.id === "string" && orderEntity.id) ||
          (typeof payEntity?.order_id === "string" && payEntity.order_id) ||
          "";
        if (!orderId.startsWith("order_")) return null;

        const rawPlan = notes.plan_id;
        if (rawPlan !== "pro_monthly" && rawPlan !== "pro_yearly") return null;
        const planId: PaidPlanId = rawPlan;
        const currency: BillingCurrency = notes.currency === "USD" ? "USD" : "INR";
        const expected = ONETIME_PRICES[currency][planId];

        if (eventType === "payment.captured") {
          if (typeof payEntity?.status === "string" && payEntity.status !== "captured") return null;
          if (payEntity?.currency !== currency) return null;
          if (typeof payEntity?.amount !== "number" || payEntity.amount < expected.amount) return null;
        } else {
          if (typeof orderEntity?.status === "string" && orderEntity.status !== "paid") return null;
          if (orderEntity?.currency !== currency) return null;
          if (typeof orderEntity?.amount_paid !== "number" || orderEntity.amount_paid < expected.amount) {
            return null;
          }
        }

        return {
          event_id: headerEventId || `${eventType}:${orderId}:${createdAt}`,
          event_type: eventType,
          provider_sub_id: orderId,
          user_id: typeof notes.user_id === "string" ? notes.user_id : undefined,
          plan_id: planId,
          status: "active",
          duration_days: expected.days,
          cancel_at_period_end: true,
        };
      }

      if (eventType === "refund.processed" || eventType === "refund.created") {
        const paymentAmount = typeof payEntity?.amount === "number" ? payEntity.amount : null;
        const refundAmount = typeof refundEntity?.amount === "number" ? refundEntity.amount : null;
        const isFullRefund =
          paymentAmount === null || refundAmount === null || refundAmount >= paymentAmount;
        if (!isFullRefund) return null;

        const notes = (subEntity?.notes ?? payEntity?.notes ?? refundEntity?.notes ?? {}) as Record<
          string,
          unknown
        >;
        const subId =
          (typeof subEntity?.id === "string" && subEntity.id) ||
          (typeof payEntity?.subscription_id === "string" && payEntity.subscription_id) ||
          (typeof payEntity?.order_id === "string" && payEntity.order_id) ||
          (typeof refundEntity?.notes === "object" &&
            typeof (refundEntity.notes as Record<string, unknown>).subscription_id === "string" &&
            ((refundEntity.notes as Record<string, unknown>).subscription_id as string)) ||
          "";
        if (!subId) return null;
        return {
          event_id:
            headerEventId ||
            (typeof refundEntity?.id === "string" ? `refund:${refundEntity.id}` : `${eventType}:${subId}:${createdAt}`),
          event_type: eventType,
          provider_sub_id: subId,
          user_id: typeof notes.user_id === "string" ? notes.user_id : undefined,
          status: "expired",
          current_period_end: new Date(nowMs()).toISOString(),
          cancel_at_period_end: false,
        };
      }

      if (!subEntity || typeof subEntity.id !== "string") return null;
      const subId = subEntity.id;
      const notes = (subEntity.notes ?? {}) as Record<string, unknown>;
      const userId = typeof notes.user_id === "string" ? notes.user_id : undefined;
      const rawPlan = notes.plan_id;
      const planId: PlanId | undefined =
        rawPlan === "pro_monthly" || rawPlan === "pro_yearly" ? rawPlan : undefined;
      const currentEnd = unixSecToIso(subEntity.current_end);
      const eventId = headerEventId || `${eventType}:${subId}:${createdAt}`;

      switch (eventType) {
        case "subscription.authenticated":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "pending",
            current_period_end: currentEnd,
            cancel_at_period_end: false,
          };
        case "subscription.activated":
        case "subscription.charged":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "active",
            current_period_end: currentEnd,
            cancel_at_period_end: false,
          };
        case "subscription.pending":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "past_due",
            current_period_end: currentEnd,
          };
        case "subscription.halted":
        case "subscription.completed":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "expired",
            current_period_end: currentEnd,
          };
        case "subscription.cancelled":
          return {
            event_id: eventId,
            event_type: eventType,
            provider_sub_id: subId,
            user_id: userId,
            plan_id: planId,
            status: "cancelled",
            current_period_end: currentEnd,
            cancel_at_period_end: true,
          };
        default:
          return null;
      }
    },

    async cancelAtPeriodEnd(providerSubId: string): Promise<void> {
      if (!providerSubId.startsWith("sub_")) return;
      const auth = btoa(`${cfg.keyId}:${cfg.keySecret}`);
      const res = await fetchImpl(`https://api.razorpay.com/v1/subscriptions/${encodeURIComponent(providerSubId)}/cancel`, {
        method: "POST",
        headers: {
          Authorization: `Basic ${auth}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ cancel_at_cycle_end: 1 }),
      });
      if (!res.ok) {
        const text = await res.text().catch(() => "");
        throw new Error(`razorpay_cancel_failed:${res.status}:${text}`);
      }
    },

    async resume(_providerSubId: string): Promise<void> {
      const err = new Error("Razorpay scheduled cancellations cannot be resumed via API.");
      (err as Error & { code?: string }).code = "resume_unsupported_razorpay";
      throw err;
    },
  };
}
