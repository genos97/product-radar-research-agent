import { getSupabase } from "../lib/supabase.ts";

export interface TimelineQuotaStatus {
  signedIn: boolean;
  userId: string;
  email: string;
  plan: "free" | "pro";
  proUntil: string | null;
  freeTrialUsed: boolean;
  totalExports: number;
}

export interface AuthorizeExportResult {
  allowed: boolean;
  source: "pro" | "free_trial" | "paywall";
  freeTrialUsed: boolean;
  totalExports: number;
  isPro: boolean;
}

export async function fetchTimelineQuota(): Promise<TimelineQuotaStatus> {
  const sb = getSupabase();
  const { data: userData } = await sb.auth.getUser();
  const user = userData.user;
  if (!user) {
    return {
      signedIn: false,
      userId: "",
      email: "",
      plan: "free",
      proUntil: null,
      freeTrialUsed: false,
      totalExports: 0,
    };
  }

  const { data, error } = await sb.functions.invoke<{
    plan?: "free" | "pro";
    pro_until?: string | null;
    free_trial_used?: boolean;
    total_exports?: number;
  }>("timeline-billing", {
    body: { action: "status" },
  });

  if (error || !data) {
    return {
      signedIn: true,
      userId: user.id,
      email: user.email ?? "",
      plan: "free",
      proUntil: null,
      freeTrialUsed: false,
      totalExports: 0,
    };
  }

  return {
    signedIn: true,
    userId: user.id,
    email: user.email ?? "",
    plan: data.plan === "pro" ? "pro" : "free",
    proUntil: data.pro_until ?? null,
    freeTrialUsed: Boolean(data.free_trial_used),
    totalExports: Number(data.total_exports ?? 0),
  };
}

export async function authorizeTimelineExport(): Promise<AuthorizeExportResult> {
  const sb = getSupabase();
  const { data, error } = await sb.functions.invoke<{
    allowed?: boolean;
    source?: "pro" | "free_trial" | "paywall";
    free_trial_used?: boolean;
    total_exports?: number;
    is_pro?: boolean;
  }>("timeline-billing", {
    body: { action: "authorize_export" },
  });

  // supabase.functions.invoke sets error on 402 HTTP status; treat as paywall
  if (error && !data) {
    return {
      allowed: false,
      source: "paywall",
      freeTrialUsed: true,
      totalExports: 1,
      isPro: false,
    };
  }

  return {
    allowed: Boolean(data?.allowed),
    source: data?.source ?? (data?.allowed ? "free_trial" : "paywall"),
    freeTrialUsed: Boolean(data?.free_trial_used),
    totalExports: Number(data?.total_exports ?? 0),
    isPro: Boolean(data?.is_pro),
  };
}
