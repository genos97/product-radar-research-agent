import { handleProviderWebhook } from "../_shared/billing/webhookProcessor.ts";
import type { BillingProvider, BillingStore } from "../_shared/billing/types.ts";

export function handleWebhookRazorpay(
  req: Request,
  store: BillingStore,
  provider: BillingProvider,
  nowMs = Date.now(),
): Promise<Response> {
  return handleProviderWebhook({
    req,
    providerName: "razorpay",
    provider,
    store,
    nowMs,
  });
}
