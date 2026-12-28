import { describe, expect, it } from "vitest";
import {
  base64UrlEncode,
  constantTimeEqual,
  sha256ByteaHex,
  sha256Bytes,
} from "../../supabase/functions/_shared/crypto.ts";
import type { AccountsStore, DeviceRow, LoginCodeRow, ProfileRow, UserSummary } from "../../supabase/functions/_shared/types.ts";
import { handleAppCodeCreate } from "../../supabase/functions/app-code-create/handler.ts";
import { handleAppCodeRedeem } from "../../supabase/functions/app-code-redeem/handler.ts";
import { handleCleanupAbandoned } from "../../supabase/functions/cleanup-abandoned/handler.ts";
import { handleDeleteAccount } from "../../supabase/functions/delete-account/handler.ts";
import { handleDeviceSignout } from "../../supabase/functions/device-signout/handler.ts";
import { handleMe } from "../../supabase/functions/me/handler.ts";

function createMockStore() {
  const users = new Map<string, UserSummary>([
    ["user-1", { id: "user-1", email: "player@example.com", last_sign_in_at: new Date(1000).toISOString() }],
    ["abandoned-1", { id: "abandoned-1", email: "old@example.com", last_sign_in_at: new Date(1000).toISOString() }],
  ]);
  const profiles = new Map<string, ProfileRow & { created_at: string }>([
    ["user-1", { id: "user-1", username: "playerone", plan: "free", created_at: new Date(1000).toISOString() }],
    ["abandoned-1", { id: "abandoned-1", username: null, plan: "free", created_at: new Date(0).toISOString() }],
  ]);
  const codes = new Map<string, LoginCodeRow>();
  const devices = new Map<string, DeviceRow>();
  let deviceSeq = 1;

  const store: AccountsStore = {
    async getUserFromAuthHeader(authHeader: string) {
      if (authHeader === "Bearer valid-jwt") return { id: "user-1" };
      return null;
    },
    async insertLoginCode(row) {
      codes.set(row.code_hash, { ...row, used_at: null });
      return true;
    },
    async findUnusedActiveLoginCode(codeHash, nowIso) {
      const row = codes.get(codeHash);
      if (!row || row.used_at !== null || row.expires_at <= nowIso) return null;
      return { ...row };
    },
    async markLoginCodeUsed(codeHash, usedAtIso) {
      const row = codes.get(codeHash);
      if (!row || row.used_at !== null) return false;
      row.used_at = usedAtIso;
      return true;
    },
    async insertDevice(row) {
      const id = `dev-${deviceSeq++}`;
      devices.set(row.token_hash, {
        id,
        user_id: row.user_id,
        token_hash: row.token_hash,
        device_name: row.device_name,
        app_version: row.app_version,
        last_seen_at: row.last_seen_at,
        revoked_at: null,
      });
      return true;
    },
    async findActiveDevice(tokenHash) {
      const d = devices.get(tokenHash);
      if (!d || d.revoked_at !== null) return null;
      return { ...d };
    },
    async updateDeviceLastSeen(deviceId, nowIso) {
      for (const d of devices.values()) {
        if (d.id === deviceId) d.last_seen_at = nowIso;
      }
    },
    async revokeDeviceByTokenHash(tokenHash, nowIso) {
      const d = devices.get(tokenHash);
      if (d && d.revoked_at === null) d.revoked_at = nowIso;
    },
    async getProfile(userId) {
      const p = profiles.get(userId);
      return p ? { id: p.id, username: p.username, plan: p.plan } : null;
    },
    async getAdminUser(userId) {
      return users.get(userId) ?? null;
    },
    async deleteAdminUser(userId) {
      users.delete(userId);
      profiles.delete(userId);
      return true;
    },
    async listAbandonedProfileIds(cutoffIso, limit) {
      const out: string[] = [];
      for (const p of profiles.values()) {
        if (p.username === null && p.created_at < cutoffIso) {
          out.push(p.id);
          if (out.length >= limit) break;
        }
      }
      return out;
    },
  };

  return { store, users, profiles, codes, devices };
}

describe("Edge Function crypto helpers", () => {
  it("matches RFC 7636 PKCE SHA-256 vector", async () => {
    const verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk";
    const challenge = base64UrlEncode(await sha256Bytes(verifier));
    expect(challenge).toBe("E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM");
    expect(await sha256ByteaHex("abc")).toMatch(/^\\x[0-9a-f]{64}$/);
    expect(constantTimeEqual("abc", "abc")).toBe(true);
    expect(constantTimeEqual("abc", "abd")).toBe(false);
  });
});

describe("Edge Function handlers", () => {
  const verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk";
  const challenge = "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM";

  it("handles PKCE create -> wrong verifier (leaves usable) -> redeem -> reuse rejected", async () => {
    const { store } = createMockStore();
    const now = 100_000;

    const unauth = await handleAppCodeCreate(
      new Request("https://fn.test/app-code-create", {
        method: "POST",
        body: JSON.stringify({ challenge }),
      }),
      store,
      undefined,
      now,
    );
    expect(unauth.status).toBe(401);

    const createRes = await handleAppCodeCreate(
      new Request("https://fn.test/app-code-create", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
        body: JSON.stringify({ challenge }),
      }),
      store,
      undefined,
      now,
    );
    expect(createRes.status).toBe(200);
    const { code } = (await createRes.json()) as { code: string };
    expect(code.length).toBeGreaterThan(20);

    // Wrong verifier must return 400 and leave code usable by real owner
    const wrongRes = await handleAppCodeRedeem(
      new Request("https://fn.test/app-code-redeem", {
        method: "POST",
        body: JSON.stringify({ code, verifier: "wrong-verifier-value", device_name: "PC", app_version: "2.1" }),
      }),
      store,
      undefined,
      now + 5_000,
    );
    expect(wrongRes.status).toBe(400);

    // Expired code rejected
    const expiredRes = await handleAppCodeRedeem(
      new Request("https://fn.test/app-code-redeem", {
        method: "POST",
        body: JSON.stringify({ code, verifier, device_name: "PC", app_version: "2.1" }),
      }),
      store,
      undefined,
      now + 121_000,
    );
    expect(expiredRes.status).toBe(400);

    // Real owner redeems within 120s
    const okRes = await handleAppCodeRedeem(
      new Request("https://fn.test/app-code-redeem", {
        method: "POST",
        body: JSON.stringify({ code, verifier, device_name: "GAMING-PC", app_version: "2.1" }),
      }),
      store,
      undefined,
      now + 10_000,
    );
    expect(okRes.status).toBe(200);
    const redeemed = (await okRes.json()) as { device_token: string; username: string; email: string; plan: string };
    expect(redeemed.username).toBe("playerone");
    expect(redeemed.email).toBe("player@example.com");
    expect(redeemed.plan).toBe("free");
    expect(redeemed.device_token.length).toBeGreaterThan(20);

    // Reused code must be rejected
    const reuseRes = await handleAppCodeRedeem(
      new Request("https://fn.test/app-code-redeem", {
        method: "POST",
        body: JSON.stringify({ code, verifier }),
      }),
      store,
      undefined,
      now + 11_000,
    );
    expect(reuseRes.status).toBe(400);

    // /me works with active device token and returns 401 after device-signout
    const meRes = await handleMe(
      new Request("https://fn.test/me", {
        method: "GET",
        headers: { "X-Celera-Device": redeemed.device_token },
      }),
      store,
      undefined,
      now + 12_000,
    );
    expect(meRes.status).toBe(200);

    const signoutRes = await handleDeviceSignout(
      new Request("https://fn.test/device-signout", {
        method: "POST",
        headers: { "X-Celera-Device": redeemed.device_token },
      }),
      store,
      undefined,
      now + 13_000,
    );
    expect(signoutRes.status).toBe(200);

    const meRevoked = await handleMe(
      new Request("https://fn.test/me", {
        method: "GET",
        headers: { "X-Celera-Device": redeemed.device_token },
      }),
      store,
      undefined,
      now + 14_000,
    );
    expect(meRevoked.status).toBe(401);
  });

  it("enforces 10-minute reauth on delete-account and secret auth on cleanup-abandoned", async () => {
    const { store, profiles } = createMockStore();

    // > 10 minutes after last_sign_in_at (1000ms)
    const staleDel = await handleDeleteAccount(
      new Request("https://fn.test/delete-account", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
      }),
      store,
      undefined,
      1000 + 11 * 60 * 1000,
    );
    expect(staleDel.status).toBe(403);

    // Within 10 minutes
    const freshDel = await handleDeleteAccount(
      new Request("https://fn.test/delete-account", {
        method: "POST",
        headers: { Authorization: "Bearer valid-jwt" },
      }),
      store,
      undefined,
      1000 + 60 * 1000,
    );
    expect(freshDel.status).toBe(200);
    expect(profiles.has("user-1")).toBe(false);

    // Cleanup unauthorized vs authorized
    const badCleanup = await handleCleanupAbandoned(
      new Request("https://fn.test/cleanup-abandoned", { method: "POST" }),
      store,
      "super-secret",
      10 * 24 * 60 * 60 * 1000,
    );
    expect(badCleanup.status).toBe(401);

    const okCleanup = await handleCleanupAbandoned(
      new Request("https://fn.test/cleanup-abandoned", {
        method: "POST",
        headers: { Authorization: "Bearer super-secret" },
      }),
      store,
      "super-secret",
      10 * 24 * 60 * 60 * 1000,
    );
    expect(okCleanup.status).toBe(200);
    const body = (await okCleanup.json()) as { deleted: number };
    expect(body.deleted).toBe(1);
    expect(profiles.has("abandoned-1")).toBe(false);
  });
});
