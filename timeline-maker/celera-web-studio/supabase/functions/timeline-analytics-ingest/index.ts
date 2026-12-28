import { createServiceClient, createUserClient } from "../_shared/supabase.ts";
import {
  handleTimelineAnalyticsIngest,
  type AnalyticsIngestStore,
} from "./handler.ts";

Deno.serve((req: Request) => {
  const svc = createServiceClient();
  const store: AnalyticsIngestStore = {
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
    async insertEvent(row) {
      const { error } = await svc.from("timeline_events").insert(row);
      if (error) throw error;
    },
  };

  return handleTimelineAnalyticsIngest(
    req,
    store,
    Deno.env.get("ALLOWED_ORIGIN") ?? undefined,
    Deno.env.get("ANALYTICS_OWNER_EMAILS") ?? "",
  );
});
