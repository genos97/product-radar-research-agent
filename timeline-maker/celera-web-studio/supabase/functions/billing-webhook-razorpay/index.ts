import { getRazorpayFromEnv } from "../_shared/billing/providers.ts";
import { createSupabaseBillingStore } from "../_shared/billing/store.ts";
import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { handleWebhookRazorpay } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseBillingStore(createServiceClient(), createUserClient);
  return handleWebhookRazorpay(req, store, getRazorpayFromEnv());
});
