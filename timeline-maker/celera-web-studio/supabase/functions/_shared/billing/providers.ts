import { createMorProvider } from "./mor.ts";
import { createRazorpayProvider } from "./razorpay.ts";
import type { BillingProvider } from "./types.ts";

export function getRazorpayFromEnv(): BillingProvider {
  return createRazorpayProvider({
    keyId: Deno.env.get("RAZORPAY_KEY_ID") ?? "",
    keySecret: Deno.env.get("RAZORPAY_KEY_SECRET") ?? "",
    webhookSecret: Deno.env.get("RAZORPAY_WEBHOOK_SECRET") ?? "",
    planMonthly: Deno.env.get("RAZORPAY_PLAN_MONTHLY") ?? "",
    planYearly: Deno.env.get("RAZORPAY_PLAN_YEARLY") ?? "",
    planUsdMonthly: Deno.env.get("RAZORPAY_PLAN_USD_MONTHLY") ?? "",
    planUsdYearly: Deno.env.get("RAZORPAY_PLAN_USD_YEARLY") ?? "",
  });
}

export function getMorFromEnv(): BillingProvider {
  const envMode =
    Deno.env.get("DODO_PAYMENTS_ENV") === "live_mode" ? "live_mode" : "test_mode";
  const siteUrl = (Deno.env.get("ALLOWED_ORIGIN") ?? "https://account.celera.cc").replace(
    /\/+$/,
    "",
  );
  return createMorProvider({
    apiKey: Deno.env.get("DODO_PAYMENTS_API_KEY") ?? "",
    webhookSecret: Deno.env.get("DODO_PAYMENTS_WEBHOOK_SECRET") ?? "",
    productMonthly: Deno.env.get("DODO_PRODUCT_MONTHLY") ?? "",
    productYearly: Deno.env.get("DODO_PRODUCT_YEARLY") ?? "",
    env: envMode,
    returnUrl: `${siteUrl}/checkout-done?provider=mor`,
  });
}
