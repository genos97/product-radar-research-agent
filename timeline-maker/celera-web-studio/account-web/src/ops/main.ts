import "./ops.css";
import { getSupabase } from "../lib/supabase.ts";
import { isBrowserMarkedAsTest, setBrowserMarkedAsTest } from "../timeline/analytics.ts";

interface BucketStats {
  unique_visitors: number;
  page_views: number;
  upload_clicks: number;
  extracts_done: number;
  extract_failed: number;
  reels_generated: number;
  reels_downloaded: number;
  total_clicks: number;
}

interface DailyRow {
  day: string;
  real_visitors: number;
  real_uploads: number;
  real_extracts: number;
  real_reels: number;
  real_downloads: number;
  test_reels: number;
}

interface ClickRow {
  label: string;
  real_count: number;
  test_count: number;
}

interface RecentRow {
  id: number;
  event_type: string;
  is_test: boolean;
  is_authed: boolean;
  page: string;
  label: string;
  referrer_host: string;
  duration_sec: number | null;
  theme: string;
  created_at: string;
}

interface StatsResponse {
  range: string;
  owner_email: string;
  real: BucketStats;
  test: BucketStats;
  active_24h: number;
  total_usage_accounts: number;
  total_usage_exports: number;
  daily: DailyRow[];
  click_breakdown: ClickRow[];
  recent_events: RecentRow[];
  generated_at: string;
}

let activeRange = "7d";
let liveEnabled = true;
let timerId: number | undefined;

function setText(id: string, value: string | number): void {
  const el = document.getElementById(id);
  if (el) el.textContent = String(value);
}

function showAlert(msg: string): void {
  const el = document.getElementById("ops-alert");
  if (!el) return;
  if (!msg) {
    el.setAttribute("hidden", "");
    el.textContent = "";
    return;
  }
  el.textContent = msg;
  el.removeAttribute("hidden");
}

function formatTime(iso: string): string {
  try {
    return new Date(iso).toLocaleString(undefined, {
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
    });
  } catch {
    return iso;
  }
}

function renderFunnel(real: BucketStats): void {
  const container = document.getElementById("ops-funnel");
  if (!container) return;
  container.textContent = "";

  const base = Math.max(real.unique_visitors, 1);
  const steps: Array<[string, number]> = [
    ["Unique visitors", real.unique_visitors],
    ["Upload clicks", real.upload_clicks],
    ["JSON extracts", real.extracts_done],
    ["Reels generated", real.reels_generated],
    ["Downloads", real.reels_downloaded],
  ];

  for (const [label, count] of steps) {
    const row = document.createElement("div");
    row.className = "ops-funnel-row";

    const lbl = document.createElement("div");
    lbl.className = "ops-funnel-label";
    lbl.textContent = label;

    const track = document.createElement("div");
    track.className = "ops-funnel-track";
    const fill = document.createElement("div");
    fill.className = "ops-funnel-fill";
    const pct = Math.min(100, Math.round((count / base) * 100));
    fill.style.width = `${count > 0 ? Math.max(pct, 3) : 0}%`;
    track.appendChild(fill);

    const num = document.createElement("div");
    num.className = "ops-funnel-num";
    num.textContent = `${count} (${real.unique_visitors > 0 ? pct : 0}%)`;

    row.append(lbl, track, num);
    container.appendChild(row);
  }
}

function renderClicks(rows: ClickRow[]): void {
  const tbody = document.getElementById("ops-clicks-body");
  if (!tbody) return;
  tbody.textContent = "";
  if (rows.length === 0) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = 3;
    td.className = "ops-empty";
    td.textContent = "No click events in this range yet.";
    tr.appendChild(td);
    tbody.appendChild(tr);
    return;
  }
  for (const r of rows) {
    const tr = document.createElement("tr");
    const tdLabel = document.createElement("td");
    tdLabel.textContent = r.label;
    const tdReal = document.createElement("td");
    tdReal.className = "num";
    tdReal.textContent = String(r.real_count);
    const tdTest = document.createElement("td");
    tdTest.className = "num";
    tdTest.textContent = String(r.test_count);
    tr.append(tdLabel, tdReal, tdTest);
    tbody.appendChild(tr);
  }
}

function renderDaily(rows: DailyRow[]): void {
  const tbody = document.getElementById("ops-daily-body");
  if (!tbody) return;
  tbody.textContent = "";
  if (rows.length === 0) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = 7;
    td.className = "ops-empty";
    td.textContent = "No daily activity recorded yet.";
    tr.appendChild(td);
    tbody.appendChild(tr);
    return;
  }
  for (const r of [...rows].reverse()) {
    const tr = document.createElement("tr");
    const cells: Array<[string | number, boolean]> = [
      [r.day, false],
      [r.real_visitors, true],
      [r.real_uploads, true],
      [r.real_extracts, true],
      [r.real_reels, true],
      [r.real_downloads, true],
      [r.test_reels, true],
    ];
    for (const [val, isNum] of cells) {
      const td = document.createElement("td");
      if (isNum) td.className = "num";
      td.textContent = String(val);
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }
}

function renderRecent(rows: RecentRow[]): void {
  const tbody = document.getElementById("ops-recent-body");
  if (!tbody) return;
  tbody.textContent = "";
  if (rows.length === 0) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = 6;
    td.className = "ops-empty";
    td.textContent = "No events in this range yet.";
    tr.appendChild(td);
    tbody.appendChild(tr);
    return;
  }
  for (const r of rows) {
    const tr = document.createElement("tr");
    const tdTime = document.createElement("td");
    tdTime.textContent = formatTime(r.created_at);

    const tdEvt = document.createElement("td");
    tdEvt.textContent = r.event_type;

    const tdType = document.createElement("td");
    const pill = document.createElement("span");
    pill.className = `ops-pill ${r.is_test ? "ops-pill-test" : "ops-pill-real"}`;
    pill.textContent = r.is_test ? "TEST" : "REAL";
    tdType.appendChild(pill);

    const tdLabel = document.createElement("td");
    tdLabel.textContent = r.label || "—";

    const tdMeta = document.createElement("td");
    const parts: string[] = [];
    if (r.duration_sec) parts.push(`${r.duration_sec}s`);
    if (r.theme) parts.push(r.theme);
    tdMeta.textContent = parts.join(" · ") || "—";

    const tdRef = document.createElement("td");
    tdRef.textContent = r.referrer_host || "direct";

    tr.append(tdTime, tdEvt, tdType, tdLabel, tdMeta, tdRef);
    tbody.appendChild(tr);
  }
}

function showGate(title: string, copy: string, showSignIn: boolean): void {
  document.getElementById("ops-dashboard")?.setAttribute("hidden", "");
  document.getElementById("ops-toolbar")?.setAttribute("hidden", "");
  const gate = document.getElementById("ops-gate");
  gate?.removeAttribute("hidden");
  setText("ops-gate-title", title);
  setText("ops-gate-copy", copy);
  const signIn = document.getElementById("ops-gate-signin");
  if (signIn) {
    if (showSignIn) signIn.removeAttribute("hidden");
    else signIn.setAttribute("hidden", "");
  }
}

function renderStats(data: StatsResponse): void {
  const real = data.real ?? {
    unique_visitors: 0,
    page_views: 0,
    upload_clicks: 0,
    extracts_done: 0,
    extract_failed: 0,
    reels_generated: 0,
    reels_downloaded: 0,
    total_clicks: 0,
  };
  const test = data.test ?? {
    unique_visitors: 0,
    page_views: 0,
    upload_clicks: 0,
    extracts_done: 0,
    extract_failed: 0,
    reels_generated: 0,
    reels_downloaded: 0,
    total_clicks: 0,
  };

  setText("kpi-real-reels", real.reels_generated);
  setText("kpi-test-reels", test.reels_generated);
  setText("kpi-real-visitors", real.unique_visitors);
  setText("kpi-active-24h", data.active_24h ?? 0);
  setText("kpi-test-visitors", test.unique_visitors);
  setText("kpi-real-uploads", real.upload_clicks);
  setText("kpi-test-uploads", test.upload_clicks);
  setText("kpi-real-extracts", real.extracts_done);
  setText("kpi-real-failed", real.extract_failed);
  setText("kpi-test-extracts", test.extracts_done);
  setText("kpi-real-downloads", real.reels_downloaded);
  setText("kpi-test-downloads", test.reels_downloaded);
  setText("kpi-real-clicks", real.total_clicks);
  setText("kpi-real-views", real.page_views);
  setText("kpi-test-clicks", test.total_clicks);
  setText(
    "ops-db-totals",
    `${data.total_usage_accounts ?? 0} accounts · ${data.total_usage_exports ?? 0} DB exports`,
  );
  setText("ops-updated-at", `Updated: ${formatTime(data.generated_at)}`);
  setText("ops-status-line", `Signed in as ${data.owner_email} (owner only)`);

  renderFunnel(real);
  renderClicks(data.click_breakdown ?? []);
  renderDaily(data.daily ?? []);
  renderRecent(data.recent_events ?? []);
}

async function fetchStats(): Promise<void> {
  const sb = getSupabase();
  const { data: userData } = await sb.auth.getUser();
  if (!userData.user) {
    stopPolling();
    showGate(
      "Owner access required",
      "Sign in with your authorized Celera owner account to view live analytics.",
      true,
    );
    return;
  }

  const { data, error } = await sb.functions.invoke<StatsResponse>("timeline-analytics-stats", {
    body: { range: activeRange },
  });

  if (error) {
    const status = (error as { context?: { status?: number } }).context?.status;
    if (status === 401) {
      stopPolling();
      showGate("Owner access required", "Your session expired. Sign in again.", true);
      return;
    }
    if (status === 403) {
      stopPolling();
      showGate(
        "Not authorized",
        "This private dashboard is restricted to the Celera owner account.",
        false,
      );
      return;
    }
    showAlert("Could not refresh stats right now. Retrying on next tick.");
    return;
  }

  if (!data) return;
  showAlert("");
  document.getElementById("ops-gate")?.setAttribute("hidden", "");
  document.getElementById("ops-dashboard")?.removeAttribute("hidden");
  document.getElementById("ops-toolbar")?.removeAttribute("hidden");
  renderStats(data);
}

function stopPolling(): void {
  if (timerId !== undefined) {
    window.clearInterval(timerId);
    timerId = undefined;
  }
}

function startPolling(): void {
  stopPolling();
  if (!liveEnabled) return;
  timerId = window.setInterval(() => {
    if (!document.hidden) void fetchStats();
  }, 10000);
}

function init(): void {
  const testBox = document.getElementById("ops-mark-test") as HTMLInputElement | null;
  if (testBox) {
    testBox.checked = isBrowserMarkedAsTest();
    testBox.addEventListener("change", () => {
      setBrowserMarkedAsTest(testBox.checked);
    });
  }

  document.querySelectorAll<HTMLButtonElement>(".ops-range-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeRange = btn.dataset.range || "7d";
      document.querySelectorAll<HTMLButtonElement>(".ops-range-btn").forEach((b) => {
        const active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-checked", String(active));
      });
      void fetchStats();
    });
  });

  const liveBtn = document.getElementById("ops-live-toggle");
  liveBtn?.addEventListener("click", () => {
    liveEnabled = !liveEnabled;
    liveBtn.setAttribute("aria-pressed", String(liveEnabled));
    liveBtn.textContent = liveEnabled ? "Live: On (10s)" : "Live: Paused";
    if (liveEnabled) {
      void fetchStats();
      startPolling();
    } else {
      stopPolling();
    }
  });

  document.getElementById("ops-refresh-btn")?.addEventListener("click", () => {
    void fetchStats();
  });

  void fetchStats().then(() => {
    startPolling();
  });
}

init();
