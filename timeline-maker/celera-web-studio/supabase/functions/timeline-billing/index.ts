import { createSupabaseBillingStore } from "../_shared/billing/store.ts";
import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { handleTimelineBilling } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseBillingStore(createServiceClient(), createUserClient);
  return handleTimelineBilling(
    req,
    store,
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
  );
});
