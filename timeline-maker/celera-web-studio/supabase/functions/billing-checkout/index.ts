import { createSupabaseBillingStore } from "../_shared/billing/store.ts";
import { getRazorpayFromEnv } from "../_shared/billing/providers.ts";
import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { handleBillingCheckout } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseBillingStore(createServiceClient(), createUserClient);
  return handleBillingCheckout(
    req,
    store,
    { razorpay: getRazorpayFromEnv() },
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
  );
});
