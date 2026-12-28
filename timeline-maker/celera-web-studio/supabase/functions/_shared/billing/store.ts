import type { SupabaseClient } from "https://esm.sh/@supabase/supabase-js@2";
import type {
  BillingStore,
  EntitlementState,
  ProviderId,
  SubscriptionRecord,
  TimelineConsumeResult,
  TimelineUsageState,
} from "./types.ts";

export function createSupabaseBillingStore(
  serviceClient: SupabaseClient,
  userClientFactory: (authHeader: string) => SupabaseClient,
): BillingStore {
  return {
    async getUserFromAuthHeader(authHeader: string) {
      if (!authHeader) return null;
      const jwt = authHeader.replace(/^Bearer\s+/i, "").trim();
      if (!jwt) return null;
      const client = userClientFactory(authHeader);
      const { data, error } = await client.auth.getUser(jwt);
      if (error || !data?.user) return null;
      return { id: data.user.id, email: data.user.email ?? null };
    },

    async getCurrentEntitlement(userId: string): Promise<EntitlementState> {
      const { data, error } = await serviceClient.rpc("current_entitlement", { p_uid: userId });
      if (error || !data) return { plan: "free", pro_until: null };
      const row = Array.isArray(data) ? data[0] : data;
      const plan = row?.plan === "pro" ? "pro" : "free";
      return { plan, pro_until: (row?.pro_until as string | null) ?? null };
    },

    async getLatestManageableSubscription(userId: string): Promise<SubscriptionRecord | null> {
      const { data, error } = await serviceClient
        .from("subscriptions")
        .select("*")
        .eq("user_id", userId)
        .in("provider", ["razorpay", "mor"])
        .in("status", ["active", "past_due", "cancelled"])
        .order("updated_at", { ascending: false })
        .limit(1)
        .maybeSingle();
      if (error || !data) return null;
      return data as SubscriptionRecord;
    },

    async getSubscriptionByProviderId(
      provider: ProviderId,
      providerSubId: string,
    ): Promise<SubscriptionRecord | null> {
      const { data, error } = await serviceClient
        .from("subscriptions")
        .select("*")
        .eq("provider", provider)
        .eq("provider_sub_id", providerSubId)
        .maybeSingle();
      if (error || !data) return null;
      return data as SubscriptionRecord;
    },

    async upsertSubscription(row) {
      const { error } = await serviceClient
        .from("subscriptions")
        .upsert(row, { onConflict: "provider,provider_sub_id" });
      if (error) {
        throw new Error(`upsert_subscription_failed:${error.message}`);
      }
    },

    async recordPaymentEventIfNew(row): Promise<boolean> {
      const { error } = await serviceClient.from("payment_events").insert(row);
      if (!error) return true;
      if (error.code === "23505") return false;
      throw new Error(`record_payment_event_failed:${error.message}`);
    },

    async markPaymentEventProcessed(provider, eventId, processedAt): Promise<void> {
      await serviceClient
        .from("payment_events")
        .update({ processed_at: processedAt, error: null })
        .eq("provider", provider)
        .eq("event_id", eventId);
    },

    async markPaymentEventError(provider, eventId, errorMsg): Promise<void> {
      await serviceClient
        .from("payment_events")
        .update({ error: errorMsg })
        .eq("provider", provider)
        .eq("event_id", eventId);
    },

    async redeemPromoCode(
      userId: string,
      codeHashHex: string,
    ): Promise<{ ok: boolean; pro_until: string | null }> {
      const { data, error } = await serviceClient.rpc("redeem_promo_code", {
        p_uid: userId,
        p_code_hash: codeHashHex,
      });
      if (error || !data) return { ok: false, pro_until: null };
      const row = Array.isArray(data) ? data[0] : data;
      return {
        ok: Boolean(row?.ok),
        pro_until: (row?.pro_until as string | null) ?? null,
      };
    },

    async getTimelineUsage(userId: string): Promise<TimelineUsageState> {
      const { data, error } = await serviceClient
        .from("timeline_usage")
        .select("free_trial_used, total_exports")
        .eq("user_id", userId)
        .maybeSingle();
      if (error || !data) {
        return { free_trial_used: false, total_exports: 0 };
      }
      return {
        free_trial_used: Boolean(data.free_trial_used),
        total_exports: Number(data.total_exports ?? 0),
      };
    },

    async consumeTimelineExport(userId: string): Promise<TimelineConsumeResult> {
      const { data, error } = await serviceClient.rpc("consume_timeline_export", { p_uid: userId });
      if (error || !data) {
        throw new Error(`consume_timeline_export_failed:${error?.message ?? "unknown"}`);
      }
      const row = Array.isArray(data) ? data[0] : data;
      return {
        allowed: Boolean(row?.allowed),
        source: (row?.source as TimelineConsumeResult["source"]) ?? "paywall",
        free_trial_used: Boolean(row?.free_trial_used),
        total_exports: Number(row?.total_exports ?? 0),
        is_pro: Boolean(row?.is_pro),
      };
    },
  };
}
