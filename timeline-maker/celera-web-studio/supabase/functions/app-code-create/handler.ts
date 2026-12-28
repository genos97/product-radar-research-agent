import { isValidChallenge, randomBase64Url, sha256ByteaHex } from "../_shared/crypto.ts";
import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { AccountsStore } from "../_shared/types.ts";

export async function handleAppCodeCreate(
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

  let body: { challenge?: unknown } = {};
  try {
    body = await req.json();
  } catch {
    return jsonResponse({ error: "invalid_json" }, 400, origin);
  }

  if (!isValidChallenge(body.challenge)) {
    return jsonResponse({ error: "invalid_challenge" }, 400, origin);
  }

  const code = randomBase64Url(32);
  const codeHash = await sha256ByteaHex(code);
  const expiresAt = new Date(nowMs + 120 * 1000).toISOString();

  const ok = await store.insertLoginCode({
    code_hash: codeHash,
    user_id: user.id,
    challenge: body.challenge,
    expires_at: expiresAt,
  });

  if (!ok) {
    return jsonResponse({ error: "insert_failed" }, 500, origin);
  }

  return jsonResponse({ code }, 200, origin);
}
