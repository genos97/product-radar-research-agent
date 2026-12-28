import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import { createSupabaseAccountsStore } from "../_shared/store.ts";
import { handleMe } from "./handler.ts";

Deno.serve((req: Request) => {
  const store = createSupabaseAccountsStore(createServiceClient(), createUserClient);
  const privateJwkJson = Deno.env.get("ENTITLEMENT_SIGNING_JWK") ?? "";
  const kid = Deno.env.get("ENTITLEMENT_SIGNING_KID") ?? "k1";
  return handleMe(
    req,
    store,
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
    Date.now(),
    privateJwkJson ? { privateJwkJson, kid } : undefined,
  );
});
