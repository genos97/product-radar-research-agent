import {
  base64UrlEncode,
  constantTimeEqual,
  randomBase64Url,
  sha256ByteaHex,
  sha256Bytes,
} from "../_shared/crypto.ts";
import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { AccountsStore } from "../_shared/types.ts";

function sanitizeOptionalText(val: unknown, maxLen: number): string | null {
  if (typeof val !== "string") return null;
  const trimmed = val.trim();
  if (!trimmed) return null;
  return trimmed.slice(0, maxLen);
}

export async function handleAppCodeRedeem(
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

  let body: {
    code?: unknown;
    verifier?: unknown;
    device_name?: unknown;
    app_version?: unknown;
  } = {};
  try {
    body = await req.json();
  } catch {
    return jsonResponse({ error: "invalid_json" }, 400, origin);
  }

  const code = typeof body.code === "string" ? body.code.trim() : "";
  const verifier = typeof body.verifier === "string" ? body.verifier.trim() : "";
  if (!code || !verifier || verifier.length > 256) {
    return jsonResponse({ error: "invalid_request" }, 400, origin);
  }

  const nowIso = new Date(nowMs).toISOString();
  const codeHash = await sha256ByteaHex(code);
  const row = await store.findUnusedActiveLoginCode(codeHash, nowIso);
  if (!row) {
    return jsonResponse({ error: "invalid_or_expired_code" }, 400, origin);
  }

  const computedChallenge = base64UrlEncode(await sha256Bytes(verifier));
  if (!constantTimeEqual(computedChallenge, row.challenge)) {
    // Mismatch leaves the code unused so its real owner can still redeem it.
    return jsonResponse({ error: "invalid_verifier" }, 400, origin);
  }

  const marked = await store.markLoginCodeUsed(codeHash, nowIso);
  if (!marked) {
    return jsonResponse({ error: "invalid_or_expired_code" }, 400, origin);
  }

  const deviceToken = randomBase64Url(32);
  const tokenHash = await sha256ByteaHex(deviceToken);
  const deviceName = sanitizeOptionalText(body.device_name, 64);
  const appVersion = sanitizeOptionalText(body.app_version, 32);

  const inserted = await store.insertDevice({
    user_id: row.user_id,
    token_hash: tokenHash,
    device_name: deviceName,
    app_version: appVersion,
    last_seen_at: nowIso,
  });
  if (!inserted) {
    return jsonResponse({ error: "device_create_failed" }, 500, origin);
  }

  const [profile, adminUser] = await Promise.all([
    store.getProfile(row.user_id),
    store.getAdminUser(row.user_id),
  ]);

  return jsonResponse(
    {
      device_token: deviceToken,
      username: profile?.username ?? "",
      email: adminUser?.email ?? "",
      plan: profile?.plan ?? "free",
    },
    200,
    origin,
  );
}
