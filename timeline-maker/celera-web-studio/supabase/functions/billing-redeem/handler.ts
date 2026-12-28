import { sha256ByteaHex } from "../_shared/crypto.ts";
import { handleCorsPreflight, jsonResponse, resolveAllowedOrigin } from "../_shared/http.ts";
import type { BillingStore } from "../_shared/billing/types.ts";

const REDEEM_CODE_RE = /^[A-HJ-NP-Z2-9]{12}$/;

export function normalizeRedeemCode(raw: string): string {
  return raw.toUpperCase().replace(/[^A-Z0-9]/g, "");
}

export interface TurnstileVerifier {
  secretKey?: string;
  fetchFn?: typeof fetch;
}

async function verifyTurnstileIfConfigured(
  token: string,
  verifier?: TurnstileVerifier,
): Promise<boolean> {
  const secret = (verifier?.secretKey ?? "").trim();
  if (!secret) return true;
  if (!token) return false;
  const fetchImpl = verifier?.fetchFn ?? fetch;
  const form = new URLSearchParams();
  form.set("secret", secret);
  form.set("response", token);
  const res = await fetchImpl("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
    method: "POST",
    body: form,
  });
  if (!res.ok) return false;
  const data = (await res.json()) as { success?: boolean };
  return Boolean(data.success);
}

export async function handleBillingRedeem(
  req: Request,
  store: BillingStore,
  configuredOrigin?: string,
  turnstile?: TurnstileVerifier,
): Promise<Response> {
  const preflight = handleCorsPreflight(req, configuredOrigin);
  if (preflight) return preflight;

  const origin = resolveAllowedOrigin(req.headers.get("origin"), configuredOrigin);
  if (req.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405, origin);
  }

  const user = await store.getUserFromAuthHeader(req.headers.get("authorization") ?? "");
  if (!user) {
    return jsonResponse({ error: "unauthorized" }, 401, origin);
  }

  let body: { code?: unknown; captchaToken?: unknown };
  try {
    body = (await req.json()) as { code?: unknown; captchaToken?: unknown };
  } catch {
    return jsonResponse({ error: "invalid_or_unavailable_code" }, 400, origin);
  }

  const captchaOk = await verifyTurnstileIfConfigured(
    typeof body.captchaToken === "string" ? body.captchaToken : "",
    turnstile,
  );
  if (!captchaOk) {
    return jsonResponse({ error: "invalid_or_unavailable_code" }, 400, origin);
  }

  const normalized = typeof body.code === "string" ? normalizeRedeemCode(body.code) : "";
  if (!REDEEM_CODE_RE.test(normalized)) {
    return jsonResponse({ error: "invalid_or_unavailable_code" }, 400, origin);
  }

  const codeHashHex = await sha256ByteaHex(normalized);
  const res = await store.redeemPromoCode(user.id, codeHashHex);
  if (!res.ok) {
    return jsonResponse({ error: "invalid_or_unavailable_code" }, 400, origin);
  }

  return jsonResponse({ ok: true, pro_until: res.pro_until }, 200, origin);
}
