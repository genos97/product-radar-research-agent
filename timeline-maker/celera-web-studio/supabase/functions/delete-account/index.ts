import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { createSupabaseAccountsStore } from "../_shared/store.ts";
import { handleDeleteAccount } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseAccountsStore(createServiceClient(), createUserClient);
  return handleDeleteAccount(req, store, Deno.env.get("ALLOWED_ORIGIN") ?? undefined);
});
