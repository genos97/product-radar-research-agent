import { sha256ByteaHex } from "../_shared/crypto.ts";
import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { AccountsStore } from "../_shared/types.ts";

export async function handleDeviceSignout(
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

  const token = (req.headers.get("x-celera-device") ?? "").trim();
  if (!token) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  const tokenHash = await sha256ByteaHex(token);
  await store.revokeDeviceByTokenHash(tokenHash, new Date(nowMs).toISOString());
  return jsonResponse({ ok: true }, 200, origin);
}
