import { constantTimeEqual } from "../_shared/crypto.ts";
import { jsonResponse } from "../_shared/http.ts";
import type { AccountsStore } from "../_shared/types.ts";

const SEVEN_DAYS_MS = 7 * 24 * 60 * 60 * 1000;

export async function handleCleanupAbandoned(
  req: Request,
  store: AccountsStore,
  expectedSecret: string,
  nowMs = Date.now(),
): Promise<Response> {
  if (req.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405, "*");
  }

  const authHeader = req.headers.get("authorization") ?? "";
  const token = authHeader.startsWith("Bearer ") ? authHeader.slice(7).trim() : "";
  if (!expectedSecret || !token || !constantTimeEqual(token, expectedSecret)) {
    return jsonResponse({ error: "unauthorized" }, 401, "*");
  }

  const cutoffIso = new Date(nowMs - SEVEN_DAYS_MS).toISOString();
  const ids = await store.listAbandonedProfileIds(cutoffIso, 100);
  let deleted = 0;
  for (const id of ids) {
    if (await store.deleteAdminUser(id)) {
      deleted++;
    }
  }

  return jsonResponse({ deleted }, 200, "*");
}
