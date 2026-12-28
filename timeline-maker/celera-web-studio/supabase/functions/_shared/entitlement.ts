import { base64UrlEncode, constantTimeEqual } from "./crypto.ts";

export const PRO_FEATURES = [
  "profiles_unlimited",
  "scripts",
  "screen_off",
  "phone_audio",
  "recording",
  "streaming",
  "advanced_video",
  "gamepad",
  "stream_tuning",
  "advanced_tuning",
] as const;

export type ProFeatureId = (typeof PRO_FEATURES)[number];

export interface EntitlementPayload {
  v: 1;
  kid: string;
  sub: string;
  dev: string;
  plan: "free" | "pro";
  features: string[];
  pro_until: number;
  iat: number;
  exp: number;
}

const THREE_DAYS_SEC = 3 * 86400;
const SEVEN_DAYS_SEC = 7 * 86400;
const ONE_DAY_SEC = 86400;

export function base64UrlDecode(b64u: string): Uint8Array {
  const padLen = (4 - (b64u.length % 4)) % 4;
  const b64 = b64u.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat(padLen);
  const bin = atob(b64);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) {
    out[i] = bin.charCodeAt(i);
  }
  return out;
}

export function computeDeviceTag(tokenHashBytes: Uint8Array): string {
  return base64UrlEncode(tokenHashBytes.slice(0, 16));
}

export function buildEntitlementPayload(opts: {
  kid: string;
  userId: string;
  deviceTag: string;
  plan: "free" | "pro";
  proUntilIso: string | null;
  nowSec?: number;
}): EntitlementPayload {
  const iat = Math.floor(opts.nowSec ?? Date.now() / 1000);
  const proUntilMs = opts.proUntilIso ? Date.parse(opts.proUntilIso) : 0;
  const proUntilSec = Number.isFinite(proUntilMs) && proUntilMs > 0 ? Math.floor(proUntilMs / 1000) : 0;

  if (opts.plan === "pro" && proUntilSec > 0) {
    return {
      v: 1,
      kid: opts.kid,
      sub: opts.userId,
      dev: opts.deviceTag,
      plan: "pro",
      features: [...PRO_FEATURES],
      pro_until: proUntilSec,
      iat,
      exp: Math.min(proUntilSec + THREE_DAYS_SEC, iat + SEVEN_DAYS_SEC),
    };
  }

  return {
    v: 1,
    kid: opts.kid,
    sub: opts.userId,
    dev: opts.deviceTag,
    plan: "free",
    features: [],
    pro_until: 0,
    iat,
    exp: iat + SEVEN_DAYS_SEC,
  };
}

export async function signEntitlement(
  payload: EntitlementPayload,
  privateJwkJson: string,
): Promise<string> {
  const jwk = JSON.parse(privateJwkJson) as JsonWebKey;
  const key = await crypto.subtle.importKey(
    "jwk",
    jwk,
    { name: "ECDSA", namedCurve: "P-256" },
    false,
    ["sign"],
  );
  const payloadBytes = new TextEncoder().encode(JSON.stringify(payload));
  const signingInput = `ent1.${base64UrlEncode(payloadBytes)}`;
  const sigBuf = await crypto.subtle.sign(
    { name: "ECDSA", hash: "SHA-256" },
    key,
    new TextEncoder().encode(signingInput),
  );
  return `${signingInput}.${base64UrlEncode(new Uint8Array(sigBuf))}`;
}

export async function verifyEntitlement(
  token: string,
  publicJwks: Record<string, JsonWebKey>,
  expectedDeviceTag: string,
  nowSec: number,
  lastServerIatSec?: number,
): Promise<{ valid: boolean; payload: EntitlementPayload | null; reason?: string }> {
  if (!token || typeof token !== "string") {
    return { valid: false, payload: null, reason: "empty" };
  }
  const parts = token.split(".");
  if (parts.length !== 3 || parts[0] !== "ent1") {
    return { valid: false, payload: null, reason: "format" };
  }

  let payload: EntitlementPayload;
  let sigBytes: Uint8Array;
  try {
    const rawJson = new TextDecoder().decode(base64UrlDecode(parts[1]));
    payload = JSON.parse(rawJson) as EntitlementPayload;
    sigBytes = base64UrlDecode(parts[2]);
  } catch {
    return { valid: false, payload: null, reason: "decode" };
  }

  if (payload?.v !== 1 || typeof payload.kid !== "string" || !publicJwks[payload.kid]) {
    return { valid: false, payload: null, reason: "unknown_kid" };
  }

  try {
    const pubKey = await crypto.subtle.importKey(
      "jwk",
      publicJwks[payload.kid],
      { name: "ECDSA", namedCurve: "P-256" },
      false,
      ["verify"],
    );
    const signingInput = `${parts[0]}.${parts[1]}`;
    const ok = await crypto.subtle.verify(
      { name: "ECDSA", hash: "SHA-256" },
      pubKey,
      sigBytes as BufferSource,
      new TextEncoder().encode(signingInput),
    );
    if (!ok) {
      return { valid: false, payload: null, reason: "bad_signature" };
    }
  } catch {
    return { valid: false, payload: null, reason: "verify_error" };
  }

  if (typeof payload.dev !== "string" || !constantTimeEqual(payload.dev, expectedDeviceTag)) {
    return { valid: false, payload: null, reason: "device_mismatch" };
  }

  if (typeof payload.exp !== "number" || nowSec >= payload.exp) {
    return { valid: false, payload: null, reason: "expired" };
  }

  if (typeof lastServerIatSec === "number" && lastServerIatSec > 0 && nowSec < lastServerIatSec - ONE_DAY_SEC) {
    return { valid: false, payload: null, reason: "clock_rollback" };
  }

  return { valid: true, payload };
}
