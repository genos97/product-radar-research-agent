import type { SupabaseClient } from "https://esm.sh/@supabase/supabase-js@2";
import type { AccountsStore, DeviceRow, LoginCodeRow, ProfileRow, UserSummary } from "./types.ts";

export function createSupabaseAccountsStore(
  serviceClient: SupabaseClient,
  userClientFactory: (authHeader: string) => SupabaseClient,
): AccountsStore {
  return {
    async getUserFromAuthHeader(authHeader: string) {
      if (!authHeader) return null;
      const jwt = authHeader.replace(/^Bearer\s+/i, "").trim();
      if (!jwt) return null;
      const client = userClientFactory(authHeader);
      const { data, error } = await client.auth.getUser(jwt);
      if (error || !data?.user) return null;
      return { id: data.user.id };
    },

    async insertLoginCode(row) {
      const { error } = await serviceClient.from("app_login_codes").insert(row);
      return !error;
    },

    async findUnusedActiveLoginCode(codeHash: string, nowIso: string): Promise<LoginCodeRow | null> {
      const { data, error } = await serviceClient
        .from("app_login_codes")
        .select("code_hash, user_id, challenge, expires_at, used_at")
        .eq("code_hash", codeHash)
        .is("used_at", null)
        .gt("expires_at", nowIso)
        .maybeSingle();
      if (error || !data) return null;
      return data as LoginCodeRow;
    },

    async markLoginCodeUsed(codeHash: string, usedAtIso: string): Promise<boolean> {
      const { data, error } = await serviceClient
        .from("app_login_codes")
        .update({ used_at: usedAtIso })
        .eq("code_hash", codeHash)
        .is("used_at", null)
        .select("code_hash");
      if (error || !data || data.length === 0) return false;
      return true;
    },

    async insertDevice(row) {
      const { error } = await serviceClient.from("app_devices").insert(row);
      return !error;
    },

    async findActiveDevice(tokenHash: string): Promise<DeviceRow | null> {
      const { data, error } = await serviceClient
        .from("app_devices")
        .select("id, user_id, token_hash, device_name, app_version, last_seen_at, revoked_at")
        .eq("token_hash", tokenHash)
        .is("revoked_at", null)
        .maybeSingle();
      if (error || !data) return null;
      return data as DeviceRow;
    },

    async updateDeviceLastSeen(deviceId: string, nowIso: string): Promise<void> {
      await serviceClient
        .from("app_devices")
        .update({ last_seen_at: nowIso })
        .eq("id", deviceId);
    },

    async revokeDeviceByTokenHash(tokenHash: string, nowIso: string): Promise<void> {
      await serviceClient
        .from("app_devices")
        .update({ revoked_at: nowIso })
        .eq("token_hash", tokenHash)
        .is("revoked_at", null);
    },

    async getProfile(userId: string): Promise<ProfileRow | null> {
      const { data, error } = await serviceClient
        .from("profiles")
        .select("id, username, plan")
        .eq("id", userId)
        .maybeSingle();
      if (error || !data) return null;
      return data as ProfileRow;
    },

    async getCurrentEntitlement(userId: string) {
      const { data, error } = await serviceClient.rpc("current_entitlement", { p_uid: userId });
      if (error || !data) return { plan: "free" as const, pro_until: null };
      const row = Array.isArray(data) ? data[0] : data;
      return {
        plan: row?.plan === "pro" ? ("pro" as const) : ("free" as const),
        pro_until: (row?.pro_until as string | null) ?? null,
      };
    },

    async getAdminUser(userId: string): Promise<UserSummary | null> {
      const { data, error } = await serviceClient.auth.admin.getUserById(userId);
      if (error || !data?.user) return null;
      return {
        id: data.user.id,
        email: data.user.email ?? null,
        last_sign_in_at: data.user.last_sign_in_at ?? null,
      };
    },

    async deleteAdminUser(userId: string): Promise<boolean> {
      const { error } = await serviceClient.auth.admin.deleteUser(userId);
      return !error;
    },

    async listAbandonedProfileIds(cutoffIso: string, limit: number): Promise<string[]> {
      const { data, error } = await serviceClient
        .from("profiles")
        .select("id")
        .is("username", null)
        .lt("created_at", cutoffIso)
        .limit(limit);
      if (error || !data) return [];
      return data.map((row: { id: string }) => row.id);
    },
  };
}
