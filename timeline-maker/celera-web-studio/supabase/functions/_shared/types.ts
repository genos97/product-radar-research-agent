export interface LoginCodeRow {
  code_hash: string;
  user_id: string;
  challenge: string;
  expires_at: string;
  used_at: string | null;
}

export interface DeviceRow {
  id: string;
  user_id: string;
  token_hash: string;
  device_name: string | null;
  app_version: string | null;
  last_seen_at: string | null;
  revoked_at: string | null;
}

export interface ProfileRow {
  id: string;
  username: string | null;
  plan: "free" | "pro";
}

export interface UserSummary {
  id: string;
  email: string | null;
  last_sign_in_at?: string | null;
}

export interface AccountsStore {
  getUserFromAuthHeader(authHeader: string): Promise<{ id: string } | null>;
  insertLoginCode(row: {
    code_hash: string;
    user_id: string;
    challenge: string;
    expires_at: string;
  }): Promise<boolean>;
  findUnusedActiveLoginCode(codeHash: string, nowIso: string): Promise<LoginCodeRow | null>;
  markLoginCodeUsed(codeHash: string, usedAtIso: string): Promise<boolean>;
  insertDevice(row: {
    user_id: string;
    token_hash: string;
    device_name: string | null;
    app_version: string | null;
    last_seen_at: string;
  }): Promise<boolean>;
  findActiveDevice(tokenHash: string): Promise<DeviceRow | null>;
  updateDeviceLastSeen(deviceId: string, nowIso: string): Promise<void>;
  revokeDeviceByTokenHash(tokenHash: string, nowIso: string): Promise<void>;
  getProfile(userId: string): Promise<ProfileRow | null>;
  getCurrentEntitlement?(userId: string): Promise<{ plan: "free" | "pro"; pro_until: string | null }>;
  getAdminUser(userId: string): Promise<UserSummary | null>;
  deleteAdminUser(userId: string): Promise<boolean>;
  listAbandonedProfileIds(cutoffIso: string, limit: number): Promise<string[]>;
}
