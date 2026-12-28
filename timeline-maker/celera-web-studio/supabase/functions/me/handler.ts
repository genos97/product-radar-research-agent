import { bytesToPgByteaHex, sha256Bytes } from "../_shared/crypto.ts";
import {
  buildEntitlementPayload,
  computeDeviceTag,
  signEntitlement,
} from "../_shared/entitlement.ts";
import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { AccountsStore } from "../_shared/types.ts";

const ONE_HOUR_MS = 60 * 60 * 1000;

export interface MeSigningConfig {
  privateJwkJson: string;
  kid?: string;
}

export async function handleMe(
  req: Request,
  store: AccountsStore,
  configuredOrigin?: string,
  nowMs = Date.now(),
  signingConfig?: MeSigningConfig,
): Promise<Response> {
  const preflight = handleCorsPreflight(req, configuredOrigin);
  if (preflight) return preflight;

  const origin = resolveAllowedOrigin(req.headers.get("origin"), configuredOrigin);
  if (req.method !== "GET") {
    return jsonResponse({ error: "method_not_allowed" }, 405, origin);
  }

  const token = (req.headers.get("x-celera-device") ?? "").trim();
  if (!token) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  const tokenHashBytes = await sha256Bytes(token);
  const tokenHash = bytesToPgByteaHex(tokenHashBytes);
  const device = await store.findActiveDevice(tokenHash);
  if (!device || device.revoked_at !== null) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  const lastSeenMs = device.last_seen_at ? Date.parse(device.last_seen_at) : 0;
  if (!lastSeenMs || nowMs - lastSeenMs > ONE_HOUR_MS) {
    await store.updateDeviceLastSeen(device.id, new Date(nowMs).toISOString());
  }

  const [profile, adminUser, entitlementState] = await Promise.all([
    store.getProfile(device.user_id),
    store.getAdminUser(device.user_id),
    store.getCurrentEntitlement
      ? store.getCurrentEntitlement(device.user_id)
      : Promise.resolve(null),
  ]);

  const plan: "free" | "pro" = entitlementState
    ? entitlementState.plan
    : profile?.plan ?? "free";
  const proUntil = entitlementState?.pro_until ?? null;

  let entitlementToken: string | undefined;
  if (signingConfig?.privateJwkJson) {
    const payload = buildEntitlementPayload({
      kid: signingConfig.kid || "k1",
      userId: device.user_id,
      deviceTag: computeDeviceTag(tokenHashBytes),
      plan,
      proUntilIso: proUntil,
      nowSec: Math.floor(nowMs / 1000),
    });
    entitlementToken = await signEntitlement(payload, signingConfig.privateJwkJson);
  }

  return jsonResponse(
    {
      username: profile?.username ?? "",
      email: adminUser?.email ?? "",
      plan,
      pro_until: proUntil,
      ...(entitlementToken ? { entitlement: entitlementToken } : {}),
    },
    200,
    origin,
  );
}
