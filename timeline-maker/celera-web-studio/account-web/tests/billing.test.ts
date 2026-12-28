import { describe, expect, it } from "vitest";
import { computeEntitlementFromSubs } from "../src/lib/accountFlow.ts";
import { createMorProvider } from "../../supabase/functions/_shared/billing/mor.ts";
import { createRazorpayProvider } from "../../supabase/functions/_shared/billing/razorpay.ts";
import type {
  BillingStore,
  ProviderId,
  SubscriptionRecord,
} from "../../supabase/functions/_shared/billing/types.ts";
import {
  base64UrlEncode,
  bytesToPgByteaHex,
  sha256ByteaHex,
  sha256Bytes,
} from "../../supabase/functions/_shared/crypto.ts";
import {
  PRO_FEATURES,
  buildEntitlementPayload,
  computeDeviceTag,
  signEntitlement,
  verifyEntitlement,
} from "../../supabase/functions/_shared/entitlement.ts";
import type { AccountsStore, DeviceRow } from "../../supabase/functions/_shared/types.ts";
import { handleBillingCancel } from "../../supabase/functions/billing-cancel/handler.ts";
import { handleBillingCheckout } from "../../supabase/functions/billing-checkout/handler.ts";
import { handleBillingRedeem } from "../../supabase/functions/billing-redeem/handler.ts";
import { handleBillingResume } from "../../supabase/functions/billing-resume/handler.ts";
import { handleWebhookMor } from "../../supabase/functions/billing-webhook-mor/handler.ts";
import { handleWebhookRazorpay } from "../../supabase/functions/billing-webhook-razorpay/handler.ts";
import { handleMe } from "../../supabase/functions/me/handler.ts";

async function hmacSha256Hex(secret: string, body: string): Promise<string> {
  const key = await crypto.subtle.importKey(
    "raw",
    new TextEncoder().encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const sig = new Uint8Array(
    await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(body)),
  );
  return Array.from(sig, (b) => b.toString(16).padStart(2, "0")).join("");
}

async function signStandardWebhook(
  whsec: string,
  msgId: string,
  tsSec: number,
  body: string,
): Promise<string> {
  const raw = whsec.slice("whsec_".length);
  const bin = atob(raw);
  const secBytes = Uint8Array.from(bin, (c) => c.charCodeAt(0));
  const key = await crypto.subtle.importKey(
    "raw",
    secBytes,
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const sig = new Uint8Array(
    await crypto.subtle.sign(
      "HMAC",
      key,
      new TextEncoder().encode(`${msgId}.${tsSec}.${body}`),
    ),
  );
  return `v1,${btoa(String.fromCharCode(...sig))}`;
}

function createMockBillingStore(nowMsRef: { now: number }) {
  const subs = new Map<string, SubscriptionRecord>();
  const events = new Map<string, { type: string; processed_at: string | null; error: string | null }>();
  const codes = new Map<
    string,
    { days: number; max_uses: number; uses: number; expires_at: string | null }
  >();
  const redemptions = new Set<string>();
  let subSeq = 1;

  const store: BillingStore = {
    async getUserFromAuthHeader(authHeader: string) {
      if (authHeader === "Bearer valid-jwt") {
        return { id: "user-1", email: "player@example.com" };
      }
      return null;
    },
    async getCurrentEntitlement(userId: string) {
      const list = Array.from(subs.values()).filter((s) => s.user_id === userId);
      const ent = computeEntitlementFromSubs(list, nowMsRef.now);
      return { plan: ent.plan, pro_until: ent.proUntil };
    },
    async getLatestManageableSubscription(userId: string) {
      const list = Array.from(subs.values()).filter(
        (s) =>
          s.user_id === userId &&
          (s.provider === "razorpay" || s.provider === "mor") &&
          (s.status === "active" || s.status === "past_due" || s.status === "cancelled"),
      );
      return list.at(-1) ?? null;
    },
    async getSubscriptionByProviderId(provider: ProviderId, providerSubId: string) {
      return subs.get(`${provider}:${providerSubId}`) ?? null;
    },
    async upsertSubscription(row) {
      const k = `${row.provider}:${row.provider_sub_id}`;
      const existing = subs.get(k);
      subs.set(k, {
        id: existing?.id ?? `sub-${subSeq++}`,
        user_id: row.user_id,
        provider: row.provider,
        provider_sub_id: row.provider_sub_id,
        plan_id: row.plan_id,
        status: row.status,
        current_period_end: row.current_period_end ?? null,
        cancel_at_period_end: row.cancel_at_period_end ?? false,
        updated_at: row.updated_at,
      });
    },
    async recordPaymentEventIfNew(row) {
      const k = `${row.provider}:${row.event_id}`;
      if (events.has(k)) return false;
      events.set(k, { type: row.type, processed_at: null, error: null });
      return true;
    },
    async markPaymentEventProcessed(provider, eventId, processedAt) {
      const ev = events.get(`${provider}:${eventId}`);
      if (ev) {
        ev.processed_at = processedAt;
        ev.error = null;
      }
    },
    async markPaymentEventError(provider, eventId, errorMsg) {
      const ev = events.get(`${provider}:${eventId}`);
      if (ev) ev.error = errorMsg;
    },
    async redeemPromoCode(userId, codeHashHex) {
      const c = codes.get(codeHashHex);
      if (!c) return { ok: false, pro_until: null };
      if (c.uses >= c.max_uses) return { ok: false, pro_until: null };
      if (c.expires_at && Date.parse(c.expires_at) <= nowMsRef.now) {
        return { ok: false, pro_until: null };
      }
      const rk = `${codeHashHex}:${userId}`;
      if (redemptions.has(rk)) return { ok: false, pro_until: null };
      redemptions.add(rk);
      c.uses += 1;

      const k = `promo:promo:${userId}`;
      const prev = subs.get(k);
      const baseMs = Math.max(
        nowMsRef.now,
        prev?.current_period_end ? Date.parse(prev.current_period_end) : 0,
      );
      const newEnd = new Date(baseMs + c.days * 86400 * 1000).toISOString();
      await this.upsertSubscription({
        user_id: userId,
        provider: "promo",
        provider_sub_id: `promo:${userId}`,
        plan_id: "pro_promo",
        status: "active",
        current_period_end: newEnd,
        cancel_at_period_end: false,
        updated_at: new Date(nowMsRef.now).toISOString(),
      });
      return { ok: true, pro_until: newEnd };
    },
  };

  return { store, subs, events, codes, redemptions };
}

describe("ES256 Entitlement signing and verification", () => {
  it("verifies valid tokens and rejects tampered, wrong-PC, expired, and rolled-back tokens", async () => {
    const kp = await crypto.subtle.generateKey(
      { name: "ECDSA", namedCurve: "P-256" },
      true,
      ["sign", "verify"],
    );
    const privJwk = JSON.stringify(await crypto.subtle.exportKey("jwk", kp.privateKey));
    const pubJwk = await crypto.subtle.exportKey("jwk", kp.publicKey);
    const pubJwks = { k1: pubJwk };

    const devTagA = computeDeviceTag(await sha256Bytes("device-token-pc-a"));
    const devTagB = computeDeviceTag(await sha256Bytes("device-token-pc-b"));

    const nowSec = 1_800_000_000;
    const proUntilIso = new Date((nowSec + 30 * 86400) * 1000).toISOString();
    const payload = buildEntitlementPayload({
      kid: "k1",
      userId: "user-1",
      deviceTag: devTagA,
      plan: "pro",
      proUntilIso,
      nowSec,
    });
    expect(payload.features).toEqual([...PRO_FEATURES]);
    expect(payload.exp).toBe(nowSec + 7 * 86400);

    const token = await signEntitlement(payload, privJwk);

    // Valid on PC A at +6 days offline -> Pro
    const ok6d = await verifyEntitlement(token, pubJwks, devTagA, nowSec + 6 * 86400, nowSec);
    expect(ok6d.valid).toBe(true);
    expect(ok6d.payload?.plan).toBe("pro");

    // Offline 8 days -> expired -> Free
    const exp8d = await verifyEntitlement(token, pubJwks, devTagA, nowSec + 8 * 86400, nowSec);
    expect(exp8d.valid).toBe(false);
    expect(exp8d.reason).toBe("expired");

    // Clock rolled back 2 days -> Free
    const rollback = await verifyEntitlement(token, pubJwks, devTagA, nowSec - 2 * 86400, nowSec);
    expect(rollback.valid).toBe(false);
    expect(rollback.reason).toBe("clock_rollback");

    // Copied to PC B -> Free
    const wrongPc = await verifyEntitlement(token, pubJwks, devTagB, nowSec + 60, nowSec);
    expect(wrongPc.valid).toBe(false);
    expect(wrongPc.reason).toBe("device_mismatch");

    // Flip one character in payload -> bad signature
    const parts = token.split(".");
    const flipped = `${parts[0]}.${parts[1].slice(0, -1)}${parts[1].endsWith("A") ? "B" : "A"}.${parts[2]}`;
    const tampered = await verifyEntitlement(flipped, pubJwks, devTagA, nowSec + 60, nowSec);
    expect(tampered.valid).toBe(false);
  });
});

describe("Razorpay & Dodo Payments webhooks and billing handlers", () => {
  const rzpSecret = "rzp_whsec_test_123";
  const dodoSecret = `whsec_${btoa("0123456789abcdef0123456789abcdef")}`;

  it("verifies Razorpay signatures, enforces idempotency, and handles lifecycle + refund", async () => {
    const nowRef = { now: 1_800_000_000_000 };
    const { store, subs, events } = createMockBillingStore(nowRef);
    const rzp = createRazorpayProvider({
      keyId: "rzp_test_key",
      keySecret: "rzp_test_sec",
      webhookSecret: rzpSecret,
      planMonthly: "plan_m",
      planYearly: "plan_y",
      nowMsFn: () => nowRef.now,
    });

    const periodEndSec = Math.floor(nowRef.now / 1000) + 30 * 86400;
    const actBody = JSON.stringify({
      event: "subscription.activated",
      created_at: 1800000001,
      payload: {
        subscription: {
          entity: {
            id: "sub_rzp_1",
            current_end: periodEndSec,
            notes: { user_id: "user-1", plan_id: "pro_monthly" },
          },
        },
      },
    });

    // Bad signature -> 401 and nothing written
    const badRes = await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: { "x-razorpay-signature": "deadbeef" },
        body: actBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(badRes.status).toBe(401);
    expect(events.size).toBe(0);
    expect(subs.size).toBe(0);

    // Valid signature -> active
    const sig1 = await hmacSha256Hex(rzpSecret, actBody);
    const okRes = await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: { "x-razorpay-signature": sig1, "x-razorpay-event-id": "evt_rzp_1" },
        body: actBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(okRes.status).toBe(200);
    expect(subs.get("razorpay:sub_rzp_1")?.status).toBe("active");
    expect((await store.getCurrentEntitlement("user-1")).plan).toBe("pro");

    // Duplicate delivery -> 200 duplicate, no extra work
    const dupRes = await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: { "x-razorpay-signature": sig1, "x-razorpay-event-id": "evt_rzp_1" },
        body: actBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(dupRes.status).toBe(200);
    expect(await dupRes.json()).toEqual({ ok: true, duplicate: true });

    // Cancelled -> keeps Pro until current_period_end
    const cancelBody = JSON.stringify({
      event: "subscription.cancelled",
      created_at: 1800000002,
      payload: {
        subscription: {
          entity: {
            id: "sub_rzp_1",
            current_end: periodEndSec,
            notes: { user_id: "user-1", plan_id: "pro_monthly" },
          },
        },
      },
    });
    const sigCancel = await hmacSha256Hex(rzpSecret, cancelBody);
    await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: { "x-razorpay-signature": sigCancel, "x-razorpay-event-id": "evt_rzp_2" },
        body: cancelBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(subs.get("razorpay:sub_rzp_1")?.status).toBe("cancelled");
    expect((await store.getCurrentEntitlement("user-1")).plan).toBe("pro");

    // Full refund -> expired immediately -> Free (even beyond 3-day grace once past now)
    const refundBody = JSON.stringify({
      event: "refund.processed",
      created_at: 1800000003,
      payload: {
        payment: { entity: { amount: 4900, subscription_id: "sub_rzp_1" } },
        refund: { entity: { id: "rfnd_1", amount: 4900 } },
      },
    });
    const sigRefund = await hmacSha256Hex(rzpSecret, refundBody);
    await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: { "x-razorpay-signature": sigRefund, "x-razorpay-event-id": "evt_rzp_3" },
        body: refundBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(subs.get("razorpay:sub_rzp_1")?.status).toBe("expired");
    expect((await store.getCurrentEntitlement("user-1")).plan).toBe("free");
  });

  it("verifies Dodo Payments Standard Webhooks and handles lifecycle", async () => {
    const nowRef = { now: 1_800_000_000_000 };
    const nowSec = Math.floor(nowRef.now / 1000);
    const { store, subs } = createMockBillingStore(nowRef);
    const mor = createMorProvider({
      apiKey: "dodo_test_key",
      webhookSecret: dodoSecret,
      productMonthly: "pdt_m",
      productYearly: "pdt_y",
      env: "test_mode",
      returnUrl: "https://account.celera.cc/checkout-done",
      nowSecFn: () => nowSec,
    });

    const body = JSON.stringify({
      type: "subscription.active",
      timestamp: new Date(nowRef.now).toISOString(),
      data: {
        subscription_id: "sub_dodo_1",
        next_billing_date: new Date(nowRef.now + 365 * 86400 * 1000).toISOString(),
        metadata: { user_id: "user-1", plan_id: "pro_yearly" },
      },
    });

    // Stale timestamp -> 401
    const staleSig = await signStandardWebhook(dodoSecret, "msg_1", nowSec - 600, body);
    const staleRes = await handleWebhookMor(
      new Request("https://fn/billing-webhook-mor", {
        method: "POST",
        headers: {
          "webhook-id": "msg_1",
          "webhook-timestamp": String(nowSec - 600),
          "webhook-signature": staleSig,
        },
        body,
      }),
      store,
      mor,
      nowRef.now,
    );
    expect(staleRes.status).toBe(401);

    // Valid signature -> active
    const sig = await signStandardWebhook(dodoSecret, "msg_1", nowSec, body);
    const okRes = await handleWebhookMor(
      new Request("https://fn/billing-webhook-mor", {
        method: "POST",
        headers: {
          "webhook-id": "msg_1",
          "webhook-timestamp": String(nowSec),
          "webhook-signature": sig,
        },
        body,
      }),
      store,
      mor,
      nowRef.now,
    );
    expect(okRes.status).toBe(200);
    expect(subs.get("mor:sub_dodo_1")?.status).toBe("active");
    expect((await store.getCurrentEntitlement("user-1")).plan).toBe("pro");
  });

  it("routes billing-checkout by country to Razorpay INR/USD plans, refuses if already Pro, and handles cancel/resume", async () => {
    const nowRef = { now: 1_800_000_000_000 };
    const { store, subs } = createMockBillingStore(nowRef);
    let cancelledSub = "";
    let resumedSub = "";
    const postedPlanIds: string[] = [];

    const mockFetchRzp: typeof fetch = async (_input, init) => {
      const body = init?.body ? (JSON.parse(String(init.body)) as { plan_id?: string }) : {};
      if (body.plan_id) postedPlanIds.push(body.plan_id);
      return new Response(JSON.stringify({ id: "sub_rzp_new" }), { status: 200 });
    };
    const mockFetchMor: typeof fetch = async (input) => {
      const url = String(input);
      if (url.endsWith("/checkouts")) {
        return new Response(
          JSON.stringify({ session_id: "chk_1", checkout_url: "https://checkout.dodopayments.com/chk_1" }),
          { status: 200 },
        );
      }
      if (url.includes("/subscriptions/")) {
        return new Response("{}", { status: 200 });
      }
      return new Response("not found", { status: 404 });
    };

    const rzp = createRazorpayProvider({
      keyId: "rzp_key",
      keySecret: "rzp_sec",
      webhookSecret: rzpSecret,
      planMonthly: "p_m",
      planYearly: "p_y",
      planUsdMonthly: "p_usd_m",
      planUsdYearly: "p_usd_y",
      fetchFn: mockFetchRzp,
    });
    const mor = createMorProvider({
      apiKey: "dodo_key",
      webhookSecret: dodoSecret,
      productMonthly: "pdt_m",
      productYearly: "pdt_y",
      env: "test_mode",
      returnUrl: "https://account.celera.cc/checkout-done",
      fetchFn: mockFetchMor,
    });

    const inRes = await handleBillingCheckout(
      new Request("https://fn/billing-checkout", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
        body: JSON.stringify({ plan_id: "pro_monthly", country: "IN" }),
      }),
      store,
      { razorpay: rzp, mor },
      undefined,
      nowRef.now,
    );
    expect(inRes.status).toBe(200);
    expect(await inRes.json()).toEqual({
      provider: "razorpay",
      key_id: "rzp_key",
      subscription_id: "sub_rzp_new",
    });

    const usRes = await handleBillingCheckout(
      new Request("https://fn/billing-checkout", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
        body: JSON.stringify({ plan_id: "pro_yearly", country: "US" }),
      }),
      store,
      { razorpay: rzp, mor },
      undefined,
      nowRef.now,
    );
    expect(usRes.status).toBe(200);
    expect(await usRes.json()).toEqual({
      provider: "razorpay",
      key_id: "rzp_key",
      subscription_id: "sub_rzp_new",
    });
    expect(postedPlanIds).toEqual(["p_m", "p_usd_y"]);

    // Activate mor sub -> checkout refused with 409; cancel & resume work
    await store.upsertSubscription({
      user_id: "user-1",
      provider: "mor",
      provider_sub_id: "sub_mor_live",
      plan_id: "pro_yearly",
      status: "active",
      current_period_end: new Date(nowRef.now + 30 * 86400 * 1000).toISOString(),
      cancel_at_period_end: false,
      updated_at: new Date(nowRef.now).toISOString(),
    });

    const dupCheckout = await handleBillingCheckout(
      new Request("https://fn/billing-checkout", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
        body: JSON.stringify({ plan_id: "pro_monthly", country: "US" }),
      }),
      store,
      { razorpay: rzp, mor },
    );
    expect(dupCheckout.status).toBe(409);

    const spyMor = {
      ...mor,
      async cancelAtPeriodEnd(id: string) {
        cancelledSub = id;
      },
      async resume(id: string) {
        resumedSub = id;
      },
    };
    const cancelRes = await handleBillingCancel(
      new Request("https://fn/billing-cancel", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
      }),
      store,
      { razorpay: rzp, mor: spyMor },
      undefined,
      nowRef.now,
    );
    expect(cancelRes.status).toBe(200);
    expect(cancelledSub).toBe("sub_mor_live");
    expect(subs.get("mor:sub_mor_live")?.cancel_at_period_end).toBe(true);

    const resumeRes = await handleBillingResume(
      new Request("https://fn/billing-resume", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
      }),
      store,
      { razorpay: rzp, mor: spyMor },
      undefined,
      nowRef.now,
    );
    expect(resumeRes.status).toBe(200);
    expect(resumedSub).toBe("sub_mor_live");
    expect(subs.get("mor:sub_mor_live")?.cancel_at_period_end).toBe(false);
  });

  it("handles Razorpay one-time orders checkout, payment.captured, order.paid idempotency, early extension, refund, and cancel", async () => {
    const nowRef = { now: 1_800_000_000_000 };
    const { store, subs } = createMockBillingStore(nowRef);
    const orderPosts: Array<{ url: string; body: Record<string, unknown> }> = [];
    let cancelCalled = false;

    const mockFetch: typeof fetch = async (input, init) => {
      const url = String(input);
      const body = init?.body ? (JSON.parse(String(init.body)) as Record<string, unknown>) : {};
      if (url.endsWith("/v1/orders")) {
        orderPosts.push({ url, body });
        return new Response(JSON.stringify({ id: `order_test_${orderPosts.length}` }), { status: 200 });
      }
      if (url.includes("/v1/subscriptions/") && url.endsWith("/cancel")) {
        cancelCalled = true;
        return new Response("{}", { status: 200 });
      }
      return new Response("unexpected", { status: 500 });
    };

    const rzp = createRazorpayProvider({
      keyId: "rzp_live_key",
      keySecret: "rzp_live_sec",
      webhookSecret: rzpSecret,
      planMonthly: "plan_m",
      planYearly: "plan_y",
      fetchFn: mockFetch,
      nowMsFn: () => nowRef.now,
    });
    const mor = createMorProvider({
      apiKey: "dodo_key",
      webhookSecret: dodoSecret,
      productMonthly: "pdt_m",
      productYearly: "pdt_y",
      env: "test_mode",
      returnUrl: "https://account.celera.cc/checkout-done",
    });

    // 1. Create one-time INR monthly order
    const res1 = await handleBillingCheckout(
      new Request("https://fn/billing-checkout", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
        body: JSON.stringify({ plan_id: "pro_monthly", country: "IN", mode: "onetime" }),
      }),
      store,
      { razorpay: rzp, mor },
      undefined,
      nowRef.now,
    );
    expect(res1.status).toBe(200);
    expect(await res1.json()).toEqual({
      provider: "razorpay",
      mode: "onetime",
      key_id: "rzp_live_key",
      order_id: "order_test_1",
      amount: 4900,
      currency: "INR",
    });
    expect(orderPosts[0].body).toMatchObject({
      amount: 4900,
      currency: "INR",
      notes: { user_id: "user-1", plan_id: "pro_monthly", currency: "INR", mode: "onetime" },
    });
    expect(String(orderPosts[0].body.receipt).length).toBeLessThanOrEqual(40);
    expect(subs.get("razorpay:order_test_1")?.status).toBe("pending");
    expect(subs.get("razorpay:order_test_1")?.cancel_at_period_end).toBe(true);

    // 2. Ignore subscription payment.captured & underpaid payment.captured
    const subPayBody = JSON.stringify({
      event: "payment.captured",
      created_at: 1800000001,
      payload: {
        payment: {
          entity: {
            id: "pay_sub",
            order_id: "order_test_1",
            subscription_id: "sub_123",
            amount: 4900,
            currency: "INR",
            status: "captured",
            notes: { user_id: "user-1", plan_id: "pro_monthly", currency: "INR", mode: "onetime" },
          },
        },
      },
    });
    const subPayRes = await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: {
          "x-razorpay-signature": await hmacSha256Hex(rzpSecret, subPayBody),
          "x-razorpay-event-id": "evt_sub_pay",
        },
        body: subPayBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(await subPayRes.json()).toEqual({ ok: true, ignored: true });

    const underpaidBody = JSON.stringify({
      event: "payment.captured",
      created_at: 1800000002,
      payload: {
        payment: {
          entity: {
            id: "pay_short",
            order_id: "order_test_1",
            amount: 100,
            currency: "INR",
            status: "captured",
            notes: { user_id: "user-1", plan_id: "pro_monthly", currency: "INR", mode: "onetime" },
          },
        },
      },
    });
    const underRes = await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: {
          "x-razorpay-signature": await hmacSha256Hex(rzpSecret, underpaidBody),
          "x-razorpay-event-id": "evt_underpaid",
        },
        body: underpaidBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(await underRes.json()).toEqual({ ok: true, ignored: true });

    // 3. Valid payment.captured -> active +30d, subsequent order.paid does NOT double-extend
    const capBody = JSON.stringify({
      event: "payment.captured",
      created_at: 1800000003,
      payload: {
        payment: {
          entity: {
            id: "pay_ok_1",
            order_id: "order_test_1",
            amount: 4900,
            currency: "INR",
            status: "captured",
            notes: { user_id: "user-1", plan_id: "pro_monthly", currency: "INR", mode: "onetime" },
          },
        },
      },
    });
    const capRes = await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: {
          "x-razorpay-signature": await hmacSha256Hex(rzpSecret, capBody),
          "x-razorpay-event-id": "evt_cap_1",
        },
        body: capBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(capRes.status).toBe(200);
    const expectedEnd1 = new Date(nowRef.now + 30 * 86400 * 1000).toISOString();
    expect(subs.get("razorpay:order_test_1")?.status).toBe("active");
    expect(subs.get("razorpay:order_test_1")?.current_period_end).toBe(expectedEnd1);
    expect((await store.getCurrentEntitlement("user-1")).plan).toBe("pro");

    const orderPaidBody = JSON.stringify({
      event: "order.paid",
      created_at: 1800000004,
      payload: {
        order: {
          entity: {
            id: "order_test_1",
            amount_paid: 4900,
            currency: "INR",
            status: "paid",
            notes: { user_id: "user-1", plan_id: "pro_monthly", currency: "INR", mode: "onetime" },
          },
        },
      },
    });
    await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: {
          "x-razorpay-signature": await hmacSha256Hex(rzpSecret, orderPaidBody),
          "x-razorpay-event-id": "evt_ord_paid_1",
        },
        body: orderPaidBody,
      }),
      store,
      rzp,
      nowRef.now + 60_000,
    );
    expect(subs.get("razorpay:order_test_1")?.current_period_end).toBe(expectedEnd1);

    // 4. Early extension allowed (not 409) & extends from existing pro_until (+365d)
    const res2 = await handleBillingCheckout(
      new Request("https://fn/billing-checkout", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
        body: JSON.stringify({ plan_id: "pro_yearly", country: "IN", mode: "onetime" }),
      }),
      store,
      { razorpay: rzp, mor },
      undefined,
      nowRef.now,
    );
    expect(res2.status).toBe(200);
    const capBody2 = JSON.stringify({
      event: "order.paid",
      created_at: 1800000005,
      payload: {
        order: {
          entity: {
            id: "order_test_2",
            amount_paid: 49900,
            currency: "INR",
            status: "paid",
            notes: { user_id: "user-1", plan_id: "pro_yearly", currency: "INR", mode: "onetime" },
          },
        },
      },
    });
    await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: {
          "x-razorpay-signature": await hmacSha256Hex(rzpSecret, capBody2),
          "x-razorpay-event-id": "evt_ord_paid_2",
        },
        body: capBody2,
      }),
      store,
      rzp,
      nowRef.now,
    );
    const expectedEnd2 = new Date(Date.parse(expectedEnd1) + 365 * 86400 * 1000).toISOString();
    expect(subs.get("razorpay:order_test_2")?.current_period_end).toBe(expectedEnd2);

    // 5. handleBillingCancel on order_... does NOT call Razorpay subscriptions cancel
    const cancelOrderRes = await handleBillingCancel(
      new Request("https://fn/billing-cancel", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
      }),
      store,
      { razorpay: rzp, mor },
      undefined,
      nowRef.now,
    );
    expect(cancelOrderRes.status).toBe(200);
    expect(cancelCalled).toBe(false);

    // 6. Full refund referencing order_id expires the order
    const refundOrderBody = JSON.stringify({
      event: "refund.processed",
      created_at: 1800000006,
      payload: {
        payment: { entity: { amount: 49900, order_id: "order_test_2" } },
        refund: { entity: { id: "rfnd_ord_2", amount: 49900 } },
      },
    });
    await handleWebhookRazorpay(
      new Request("https://fn/billing-webhook-razorpay", {
        method: "POST",
        headers: {
          "x-razorpay-signature": await hmacSha256Hex(rzpSecret, refundOrderBody),
          "x-razorpay-event-id": "evt_rfnd_ord_2",
        },
        body: refundOrderBody,
      }),
      store,
      rzp,
      nowRef.now,
    );
    expect(subs.get("razorpay:order_test_2")?.status).toBe("expired");
  });

  it("handles billing-redeem with uniform failure errors", async () => {
    const nowRef = { now: 1_800_000_000_000 };
    const { store, codes } = createMockBillingStore(nowRef);
    const validHash = await sha256ByteaHex("ABCD2345EFGH");
    const expiredHash = await sha256ByteaHex("WXYZ2345JKLM");
    codes.set(validHash, { days: 30, max_uses: 1, uses: 0, expires_at: null });
    codes.set(expiredHash, {
      days: 30,
      max_uses: 1,
      uses: 0,
      expires_at: new Date(nowRef.now - 1000).toISOString(),
    });

    const invoke = (code: string) =>
      handleBillingRedeem(
        new Request("https://fn/billing-redeem", {
          method: "POST",
          headers: { Authorization: "Bearer valid-jwt" },
          body: JSON.stringify({ code }),
        }),
        store,
      );

    // Valid code (with dashes & lowercase)
    const okRes = await invoke("abcd-2345-efgh");
    expect(okRes.status).toBe(200);
    expect((await store.getCurrentEntitlement("user-1")).plan).toBe("pro");

    // Reused, unknown, bad format, and expired all return the exact same error
    for (const bad of ["ABCD-2345-EFGH", "ZZZZ-2345-ZZZZ", "short", "WXYZ-2345-JKLM"]) {
      const res = await invoke(bad);
      expect(res.status).toBe(400);
      expect(await res.json()).toEqual({ error: "invalid_or_unavailable_code" });
    }
  });

  it("returns signed entitlement token from /me", async () => {
    const kp = await crypto.subtle.generateKey(
      { name: "ECDSA", namedCurve: "P-256" },
      true,
      ["sign", "verify"],
    );
    const privJwk = JSON.stringify(await crypto.subtle.exportKey("jwk", kp.privateKey));
    const pubJwk = await crypto.subtle.exportKey("jwk", kp.publicKey);

    const deviceToken = "super-secret-device-token-123";
    const tokenHashBytes = await sha256Bytes(deviceToken);
    const tokenHashHex = bytesToPgByteaHex(tokenHashBytes);
    const nowMs = 1_800_000_000_000;
    const proUntil = new Date(nowMs + 14 * 86400 * 1000).toISOString();

    const dev: DeviceRow = {
      id: "dev-1",
      user_id: "user-1",
      token_hash: tokenHashHex,
      device_name: "DESKTOP",
      app_version: "2.1.0",
      last_seen_at: new Date(nowMs).toISOString(),
      revoked_at: null,
    };

    const acctStore: AccountsStore = {
      async getUserFromAuthHeader() {
        return null;
      },
      async insertLoginCode() {
        return true;
      },
      async findUnusedActiveLoginCode() {
        return null;
      },
      async markLoginCodeUsed() {
        return true;
      },
      async insertDevice() {
        return true;
      },
      async findActiveDevice(hash) {
        return hash === tokenHashHex ? dev : null;
      },
      async updateDeviceLastSeen() {},
      async revokeDeviceByTokenHash() {},
      async getProfile() {
        return { id: "user-1", username: "playerone", plan: "free" };
      },
      async getCurrentEntitlement() {
        return { plan: "pro", pro_until: proUntil };
      },
      async getAdminUser() {
        return { id: "user-1", email: "player@example.com" };
      },
      async deleteAdminUser() {
        return true;
      },
      async listAbandonedProfileIds() {
        return [];
      },
    };

    const res = await handleMe(
      new Request("https://fn/me", {
        method: "GET",
        headers: { "x-celera-device": deviceToken },
      }),
      acctStore,
      undefined,
      nowMs,
      { privateJwkJson: privJwk, kid: "k1" },
    );
    expect(res.status).toBe(200);
    const json = (await res.json()) as {
      plan: string;
      pro_until: string;
      entitlement: string;
    };
    expect(json.plan).toBe("pro");
    expect(json.pro_until).toBe(proUntil);
    expect(json.entitlement.startsWith("ent1.")).toBe(true);

    const verified = await verifyEntitlement(
      json.entitlement,
      { k1: pubJwk },
      base64UrlEncode(tokenHashBytes.slice(0, 16)),
      Math.floor(nowMs / 1000) + 10,
    );
    expect(verified.valid).toBe(true);
    expect(verified.payload?.plan).toBe("pro");
  });
});
