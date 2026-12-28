import type { SubscriptionRow } from "../lib/accountFlow.ts";

function escapeText(str: string): string {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function isProFromSubs(subs: Array<Pick<SubscriptionRow, "status" | "current_period_end">>): boolean {
  const threeDaysMs = 3 * 86400 * 1000;
  const nowMs = Date.now();
  for (const s of subs) {
    if (s.status !== "active" && s.status !== "past_due" && s.status !== "cancelled") continue;
    if (!s.current_period_end) continue;
    const ms = Date.parse(s.current_period_end);
    if (Number.isFinite(ms) && ms + threeDaysMs > nowMs) return true;
  }
  return false;
}

function hasSupabaseSessionInStorage(): boolean {
  try {
    for (let i = 0; i < localStorage.length; i++) {
      const key = localStorage.key(i);
      if (key && key.startsWith("sb-") && key.endsWith("-auth-token")) {
        const val = localStorage.getItem(key);
        if (val && val.length > 10) return true;
      }
    }
  } catch {
    // ignore storage errors
  }
  return false;
}

async function hydrateNavAccount(slot: HTMLElement, nextPath: string): Promise<void> {
  const encodedNext = encodeURIComponent(nextPath);
  const renderSignedOut = () => {
    slot.innerHTML = `
      <div class="nav-auth-links">
        <a href="/login?next=${encodedNext}" class="nav-signin">Sign in</a>
        <a href="/signup?next=${encodedNext}" class="nav-create">Create account</a>
      </div>
    `;
  };

  if (!hasSupabaseSessionInStorage()) {
    renderSignedOut();
    return;
  }

  try {
    const [{ isSupabaseConfigured }, { getSupabase }] = await Promise.all([
      import("../lib/config.ts"),
      import("../lib/supabase.ts"),
    ]);

    if (!isSupabaseConfigured()) {
      renderSignedOut();
      return;
    }

    const sb = getSupabase();
    const { data: sessData } = await sb.auth.getSession();
    const user = sessData.session?.user;
    if (!user) {
      renderSignedOut();
      return;
    }

    const [profRes, subsRes] = await Promise.all([
      sb.from("profiles").select("username").eq("id", user.id).maybeSingle(),
      sb.from("subscriptions").select("status, current_period_end").eq("user_id", user.id),
    ]);

    const username = (profRes.data?.username as string | null) ?? "account";
    const isPro = isProFromSubs(
      Array.isArray(subsRes.data) ? (subsRes.data as Array<Pick<SubscriptionRow, "status" | "current_period_end">>) : [],
    );
    const initial = username.charAt(0).toUpperCase() || "C";

    slot.innerHTML = `
      <div class="account-chip-wrap">
        <button type="button" class="account-chip${isPro ? " is-pro" : ""}" id="nav-account-btn" aria-expanded="false" aria-haspopup="menu">
          <span class="account-avatar" aria-hidden="true">${escapeText(initial)}</span>
          <span class="account-handle">@${escapeText(username)}</span>
          ${isPro ? `<span class="pro-pill">PRO</span>` : ""}
          <svg class="account-chevron" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
        </button>
        <div class="account-menu" id="nav-account-menu" role="menu" hidden>
          <a href="/account" role="menuitem">Account</a>
          <a href="/pricing" role="menuitem">Billing</a>
          <button type="button" role="menuitem" id="nav-signout-btn">Sign out</button>
        </div>
      </div>
    `;

    const btn = slot.querySelector<HTMLButtonElement>("#nav-account-btn")!;
    const menu = slot.querySelector<HTMLElement>("#nav-account-menu")!;
    const signoutBtn = slot.querySelector<HTMLButtonElement>("#nav-signout-btn")!;

    const closeMenu = () => {
      menu.setAttribute("hidden", "");
      btn.setAttribute("aria-expanded", "false");
    };

    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      const open = !menu.hasAttribute("hidden");
      if (open) closeMenu();
      else {
        menu.removeAttribute("hidden");
        btn.setAttribute("aria-expanded", "true");
      }
    });

    document.addEventListener("click", (e) => {
      if (!slot.contains(e.target as Node)) closeMenu();
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeMenu();
    });

    signoutBtn.addEventListener("click", async () => {
      await sb.auth.signOut();
      renderSignedOut();
    });
  } catch {
    renderSignedOut();
  }
}

export function scheduleNavAccount(nextPath = "/apexbridge"): void {
  const slot = document.querySelector<HTMLElement>("#nav-account-slot");
  if (!slot) return;

  const run = () => {
    void hydrateNavAccount(slot, nextPath);
  };

  const win = window as Window & {
    requestIdleCallback?: (cb: () => void, opts?: { timeout: number }) => number;
  };
  if (typeof win.requestIdleCallback === "function") {
    win.requestIdleCallback(run, { timeout: 1500 });
  } else {
    window.setTimeout(run, 250);
  }
}
