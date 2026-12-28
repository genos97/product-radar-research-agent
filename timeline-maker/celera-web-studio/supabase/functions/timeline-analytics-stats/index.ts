import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import {
  handleTimelineAnalyticsStats,
  type AnalyticsStatsStore,
} from "./handler.ts";

Deno.serve((req: Request) => {
  const svc = createServiceClient();
  const store: AnalyticsStatsStore = {
    async getUserFromAuthHeader(authHeader: string) {
      try {
        const userClient = createUserClient(authHeader);
        const { data, error } = await userClient.auth.getUser();
        if (error || !data.user) return null;
        return { id: data.user.id, email: data.user.email ?? null };
      } catch {
        return null;
      }
    },
    async isOwnerEmail(email: string) {
      const { data, error } = await svc.rpc("is_analytics_owner", { p_email: email });
      if (error) return false;
      return Boolean(data);
    },
    async getSummary(sinceIso: string | null) {
      const { data, error } = await svc.rpc("get_timeline_analytics_summary", {
        p_since: sinceIso,
      });
      if (error) throw error;
      return (data ?? {}) as Record<string, unknown>;
    },
  };

  return handleTimelineAnalyticsStats(
    req,
    store,
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
    Deno.env.get("ANALYTICS_OWNER_EMAILS") ?? "",
  );
});
