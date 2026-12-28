import { getMorFromEnv } from "../_shared/billing/providers.ts";
import { createSupabaseBillingStore } from "../_shared/billing/store.ts";
import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { handleWebhookMor } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseBillingStore(createServiceClient(), createUserClient);
  return handleWebhookMor(req, store, getMorFromEnv());
});
