import { createSupabaseBillingStore } from "../_shared/billing/store.ts";
import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { handleBillingRedeem } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseBillingStore(createServiceClient(), createUserClient);
  return handleBillingRedeem(
    req,
    store,
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
    { secretKey: Deno.env.get("TURNSTILE_SECRET_KEY") ?? undefined },
  );
});
