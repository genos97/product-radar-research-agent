import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { AccountsStore } from "../_shared/types.ts";

const TEN_MINUTES_MS = 10 * 60 * 1000;

export async function handleDeleteAccount(
  req: Request,
  store: AccountsStore,
  configuredOrigin?: string,
  nowMs = Date.now(),
): Promise<Response> {
  const preflight = handleCorsPreflight(req, configuredOrigin);
  if (preflight) return preflight;

  const origin = resolveAllowedOrigin(req.headers.get("origin"), configuredOrigin);
  if (req.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405, origin);
  }

  const authHeader = req.headers.get("authorization") ?? "";
  const user = await store.getUserFromAuthHeader(authHeader);
  if (!user) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  const adminUser = await store.getAdminUser(user.id);
  if (!adminUser) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  const lastSignInMs = adminUser.last_sign_in_at ? Date.parse(adminUser.last_sign_in_at) : 0;
  if (!lastSignInMs || nowMs - lastSignInMs > TEN_MINUTES_MS) {
    return jsonResponse({ error: "reauth_required" }, 403, origin);
  }

  const deleted = await store.deleteAdminUser(user.id);
  if (!deleted) {
    return jsonResponse({ error: "delete_failed" }, 500, origin);
  }

  return jsonResponse({ ok: true }, 200, origin);
}
