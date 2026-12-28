import { fetchSetupStatus, navigateTo } from "../lib/accountFlow.ts";
import { getSupabase } from "../lib/supabase.ts";
import { escapeHtml, renderShell } from "../lib/ui.ts";

export async function renderCheckoutDonePage(root: HTMLElement): Promise<void> {
  const status = await fetchSetupStatus();
  if (!status.signedIn) {
    navigateTo("/login");
    return;
  }

  let confirmed = false;
  let proUntil: string | null = null;
  let timedOut = false;
  let stopped = false;

  const render = () => {
    if (confirmed) {
      root.innerHTML = renderShell(`
        <div class="row-gap" style="margin-bottom:10px;">
          <span class="badge pro">Pro</span>
          <h1 style="margin:0;">Celera Pro is active</h1>
        </div>
        <p class="subtitle">
          Your Celera account <strong>@${escapeHtml(status.username ?? "")}</strong> now has Celera Pro${
            proUntil ? ` (valid through ${escapeHtml(new Date(proUntil).toLocaleDateString())})` : ""
          }. Unlimited Timeline Reel exports are unlocked immediately, and ApexBridge on Windows refreshes automatically within a minute (or click <strong>Restore purchase</strong> in the app).
        </p>
        <div class="row-gap">
          <a href="/timeline#studio" class="btn btn-gold btn-sm">Open Timeline Studio</a>
          <button id="cd-account" class="btn btn-secondary btn-sm" type="button">View Account</button>
          <a href="/pricing" data-nav="/pricing" class="muted">Back to pricing</a>
        </div>
      `);
      root.querySelector<HTMLButtonElement>("#cd-account")!.addEventListener("click", () => {
        navigateTo("/account");
      });
      return;
    }

    if (timedOut) {
      root.innerHTML = renderShell(`
        <h1>Payment received, still confirming</h1>
        <p class="subtitle">
          Your bank or payment provider hasn't finished confirming the payment yet. This usually takes a few seconds (or up to a minute for UPI AutoPay mandates). Check your <a href="/account" data-nav="/account">account page</a> shortly.
        </p>
        <div class="row-gap">
          <button id="cd-retry" class="btn" type="button">Check again</button>
          <a href="/account" data-nav="/account" class="btn btn-secondary">Open Account</a>
        </div>
      `);
      root.querySelector<HTMLButtonElement>("#cd-retry")!.addEventListener("click", () => {
        timedOut = false;
        void pollLoop();
      });
      return;
    }

    root.innerHTML = renderShell(`
      <h1>Confirming your Pro access...</h1>
      <p class="subtitle">Waiting for payment confirmation from the gateway. Please keep this tab open for a few seconds.</p>
      <div class="muted">Checking your Celera account...</div>
    `);
  };

  const pollOnce = async (): Promise<boolean> => {
    const sb = getSupabase();
    const nowIso = new Date().toISOString();
    const { data } = await sb
      .from("subscriptions")
      .select("status, current_period_end")
      .eq("user_id", status.userId)
      .eq("status", "active")
      .gt("current_period_end", nowIso)
      .limit(1);

    if (Array.isArray(data) && data.length > 0) {
      confirmed = true;
      proUntil = (data[0] as { current_period_end: string | null }).current_period_end ?? null;
      return true;
    }
    return false;
  };

  const pollLoop = async () => {
    render();
    const deadline = Date.now() + 60_000;
    while (!stopped && Date.now() < deadline) {
      if (await pollOnce()) {
        render();
        return;
      }
      await new Promise((r) => setTimeout(r, 2000));
    }
    if (!stopped && !confirmed) {
      timedOut = true;
      render();
    }
  };

  window.addEventListener(
    "popstate",
    () => {
      stopped = true;
    },
    { once: true },
  );

  await pollLoop();
}
