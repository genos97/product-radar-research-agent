import { getMorFromEnv, getRazorpayFromEnv } from "../_shared/billing/providers.ts";
import { createSupabaseBillingStore } from "../_shared/billing/store.ts";
import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { handleBillingCancel } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseBillingStore(createServiceClient(), createUserClient);
  return handleBillingCancel(
    req,
    store,
    { razorpay: getRazorpayFromEnv(), mor: getMorFromEnv() },
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
  );
});
