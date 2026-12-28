import {
  fetchSetupStatus,
  navigateTo,
  savePendingReturnPath,
} from "../lib/accountFlow.ts";
import { isTurnstileConfigured } from "../lib/config.ts";
import { getSupabase } from "../lib/supabase.ts";
import { mountTurnstile, type TurnstileHandle } from "../lib/turnstile.ts";
import { escapeHtml, renderShell } from "../lib/ui.ts";

function formatPromoInput(raw: string): string {
  const clean = raw.toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 12);
  const parts: string[] = [];
  for (let i = 0; i < clean.length; i += 4) {
    parts.push(clean.slice(i, i + 4));
  }
  return parts.join("-");
}

export async function renderRedeemPage(root: HTMLElement): Promise<void> {
  const status = await fetchSetupStatus();
  if (!status.signedIn) {
    savePendingReturnPath("/redeem");
    navigateTo("/login");
    return;
  }

  let errorMsg = "";
  let successUntil: string | null = null;
  let busy = false;

  const render = () => {
    if (successUntil) {
      root.innerHTML = renderShell(`
        <div class="row-gap" style="margin-bottom:10px;">
          <span class="badge pro">Pro</span>
          <h1 style="margin:0;">Code redeemed</h1>
        </div>
        <p class="subtitle">
          Celera Pro is active on <strong>@${escapeHtml(status.username ?? "")}</strong> until <strong>${escapeHtml(
            new Date(successUntil).toLocaleDateString(),
          )}</strong>. Unlimited Timeline Reel exports are ready now; in ApexBridge on Windows, click <strong>Restore purchase</strong> to sync immediately.
        </p>
        <div class="row-gap">
          <a href="/timeline#studio" class="btn btn-gold btn-sm">Open Timeline Studio</a>
          <button id="rd-account" class="btn btn-secondary btn-sm" type="button">Open Account</button>
          <a href="/pricing" data-nav="/pricing" class="muted">View Pro features</a>
        </div>
      `);
      root.querySelector<HTMLButtonElement>("#rd-account")!.addEventListener("click", () => {
        navigateTo("/account");
      });
      return;
    }

    root.innerHTML = renderShell(`
      <h1>Redeem a Pro code</h1>
      <p class="subtitle">Enter your 12-character promo or gift code to activate Celera Pro on <strong>@${escapeHtml(
        status.username ?? "",
      )}</strong>.</p>
      ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
      <form id="rd-form" novalidate>
        <div class="field">
          <label for="rd-code">Promo / Gift Code</label>
          <input id="rd-code" class="code-input" type="text" maxlength="14" placeholder="XXXX-XXXX-XXXX" autocomplete="off" required />
        </div>
        <div id="rd-turnstile"></div>
        <button id="rd-submit" class="btn btn-gold" type="submit" ${busy ? "disabled" : ""}>${
          busy ? "Redeeming..." : "Redeem code"
        }</button>
      </form>
      <div class="footer-links">
        <a href="/account" data-nav="/account">Back to account</a>
        <a href="/pricing" data-nav="/pricing">Pricing</a>
      </div>
    `);

    const codeInput = root.querySelector<HTMLInputElement>("#rd-code")!;
    codeInput.addEventListener("input", () => {
      const formatted = formatPromoInput(codeInput.value);
      if (codeInput.value !== formatted) codeInput.value = formatted;
    });

    const tsHost = root.querySelector<HTMLElement>("#rd-turnstile");
    let tsHandle: TurnstileHandle | null = null;
    if (tsHost && isTurnstileConfigured()) {
      tsHandle = mountTurnstile(tsHost);
    }

    root.querySelector<HTMLFormElement>("#rd-form")!.addEventListener("submit", async (e) => {
      e.preventDefault();
      busy = true;
      errorMsg = "";
      const codeVal = codeInput.value;
      const captchaToken = tsHandle ? tsHandle.getToken() : "";
      render();

      const sb = getSupabase();
      const { data, error } = await sb.functions.invoke<{
        ok?: boolean;
        pro_until?: string;
        error?: string;
      }>("billing-redeem", {
        body: { code: codeVal, captchaToken },
      });

      busy = false;
      if (error || !data?.ok || !data.pro_until) {
        errorMsg = "That code is invalid, expired, or has already been redeemed.";
        render();
        return;
      }

      successUntil = data.pro_until;
      render();
    });
  };

  render();
}
