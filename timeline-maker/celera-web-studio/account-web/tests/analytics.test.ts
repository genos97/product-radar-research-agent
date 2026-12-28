import { describe, expect, it } from "vitest";
import {
  handleTimelineAnalyticsIngest,
  type AnalyticsEventRow,
} from "../../supabase/functions/timeline-analytics-ingest/handler.ts";
import {
  handleTimelineAnalyticsStats,
  resolveRangeSince,
} from "../../supabase/functions/timeline-analytics-stats/handler.ts";

describe("timeline analytics ingest handler", () => {
  function makeStore(ownerEmails: string[] = []) {
    const inserted: AnalyticsEventRow[] = [];
    return {
      inserted,
      store: {
        async getUserFromAuthHeader(h: string) {
          if (h === "Bearer owner-jwt") return { id: "u-owner", email: "owner@celera.cc" };
          if (h === "Bearer user-jwt") return { id: "u-real", email: "visitor@example.com" };
          return null;
        },
        async isOwnerEmail(email: string) {
          return ownerEmails.includes(email.toLowerCase());
        },
        async insertEvent(row: AnalyticsEventRow) {
          inserted.push(row);
        },
      },
    };
  }

  it("rejects unknown event types and short visitor ids", async () => {
    const { store } = makeStore();
    const rBadEvt = await handleTimelineAnalyticsIngest(
      new Request("https://fn.local/ingest", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ event_type: "evil_event", visitor_id: "v_12345678" }),
      }),
      store,
    );
    expect(rBadEvt.status).toBe(400);

    const rShort = await handleTimelineAnalyticsIngest(
      new Request("https://fn.local/ingest", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ event_type: "page_view", visitor_id: "short" }),
      }),
      store,
    );
    expect(rShort.status).toBe(400);
  });

  it("marks regular visitor events as real and owner/localhost/flagged events as test", async () => {
    const { store, inserted } = makeStore(["owner@celera.cc"]);

    const rReal = await handleTimelineAnalyticsIngest(
      new Request("https://fn.local/ingest", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Origin: "https://account.celera.cc",
          Authorization: "Bearer user-jwt",
        },
        body: JSON.stringify({
          event_type: "reel_generated",
          visitor_id: "v_real_visitor_1",
          duration_sec: 24,
          theme: "dark-satellite",
        }),
      }),
      store,
    );
    expect(rReal.status).toBe(200);
    expect((await rReal.json()).is_test).toBe(false);

    const rOwner = await handleTimelineAnalyticsIngest(
      new Request("https://fn.local/ingest", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Origin: "https://account.celera.cc",
          Authorization: "Bearer owner-jwt",
        },
        body: JSON.stringify({
          event_type: "reel_generated",
          visitor_id: "v_owner_browser_1",
        }),
      }),
      store,
    );
    expect(rOwner.status).toBe(200);
    expect((await rOwner.json()).is_test).toBe(true);

    const rLocal = await handleTimelineAnalyticsIngest(
      new Request("https://fn.local/ingest", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Origin: "http://localhost:4173",
        },
        body: JSON.stringify({
          event_type: "page_view",
          visitor_id: "v_local_dev_1",
        }),
      }),
      store,
    );
    expect(rLocal.status).toBe(200);
    expect((await rLocal.json()).is_test).toBe(true);

    expect(inserted).toHaveLength(3);
    expect(inserted[0].is_test).toBe(false);
    expect(inserted[0].is_authed).toBe(true);
    expect(inserted[1].is_test).toBe(true);
    expect(inserted[2].is_test).toBe(true);
  });
});

describe("timeline analytics stats handler", () => {
  const store = {
    async getUserFromAuthHeader(h: string) {
      if (h === "Bearer owner-jwt") return { id: "u-owner", email: "owner@celera.cc" };
      if (h === "Bearer user-jwt") return { id: "u-other", email: "someone@example.com" };
      return null;
    },
    async isOwnerEmail(email: string) {
      return email === "owner@celera.cc";
    },
    async getSummary(sinceIso: string | null) {
      return { sinceIso, real: { reels_generated: 4 }, test: { reels_generated: 2 } };
    },
  };

  it("blocks unauthenticated with 401 and non-owners with 403", async () => {
    const rUnauth = await handleTimelineAnalyticsStats(
      new Request("https://fn.local/stats", { method: "POST" }),
      store,
    );
    expect(rUnauth.status).toBe(401);

    const rOther = await handleTimelineAnalyticsStats(
      new Request("https://fn.local/stats", {
        method: "POST",
        headers: { Authorization: "Bearer user-jwt", "Content-Type": "application/json" },
        body: JSON.stringify({ range: "7d" }),
      }),
      store,
    );
    expect(rOther.status).toBe(403);
  });

  it("returns summary only to authorized owner email", async () => {
    const rOwner = await handleTimelineAnalyticsStats(
      new Request("https://fn.local/stats", {
        method: "POST",
        headers: { Authorization: "Bearer owner-jwt", "Content-Type": "application/json" },
        body: JSON.stringify({ range: "24h" }),
      }),
      store,
    );
    expect(rOwner.status).toBe(200);
    const json = await rOwner.json();
    expect(json.owner_email).toBe("owner@celera.cc");
    expect(json.real.reels_generated).toBe(4);
    expect(json.test.reels_generated).toBe(2);
    expect(json.sinceIso).toBeTruthy();

    expect(resolveRangeSince("all")).toBeNull();
  });
});
