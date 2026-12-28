import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { createSupabaseAccountsStore } from "../_shared/store.ts";
import { handleDeviceSignout } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseAccountsStore(createServiceClient(), createUserClient);
  return handleDeviceSignout(req, store, Deno.env.get("ALLOWED_ORIGIN") ?? undefined);
});
