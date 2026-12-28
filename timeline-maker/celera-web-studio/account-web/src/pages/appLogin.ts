import {
  clearPendingAppLoginQuery,
  fetchSetupStatus,
  navigateTo,
  savePendingAppLoginQuery,
} from "../lib/accountFlow.ts";
import { getSupabase } from "../lib/supabase.ts";
import { escapeHtml, renderShell } from "../lib/ui.ts";
import { validateAppLoginParams } from "../lib/validation.ts";

export async function renderAppLoginPage(root: HTMLElement): Promise<void> {
  const params = new URLSearchParams(window.location.search);
  const validated = validateAppLoginParams(params);
  if (!validated.ok) {
    root.innerHTML = renderShell(`
      <h1>Invalid sign-in link</h1>
      <div class="alert error">${escapeHtml(validated.error)}</div>
      <p class="subtitle">Return to ApexBridge and click Sign in again.</p>
    `);
    return;
  }

  const { port, state, challenge } = validated.value;
  savePendingAppLoginQuery(window.location.search);

  const status = await fetchSetupStatus();
  if (!status.signedIn) {
    navigateTo("/login");
    return;
  }
  if (!status.username) {
    navigateTo("/signup?step=3");
    return;
  }
  if (!status.hasPassword) {
    navigateTo("/signup?step=4");
    return;
  }

  const renderConfirm = (errorMsg = "") => {
    root.innerHTML = renderShell(`
      <div style="display:flex;align-items:center;gap:12px;margin-bottom:14px;">
        <span class="brand-badge" style="width:42px;height:42px;border-radius:12px;">
          <img src="/apexbridge-logo.svg" alt="ApexBridge" width="26" height="26" />
        </span>
        <div>
          <div style="font-size:12px;font-weight:600;color:var(--accent-cyan);">Desktop hand-off</div>
          <div style="font-size:13px;color:var(--text-secondary);">ApexBridge for Windows</div>
        </div>
      </div>
      <h1>Sign in to ApexBridge on this PC as @${escapeHtml(status.username ?? "")}?</h1>
      <p class="subtitle">Only continue if you just clicked Sign in inside ApexBridge on this Windows PC.</p>
      ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
      <div class="row-gap" style="margin-top: 16px;">
        <button id="app-continue" class="btn" type="button">Continue</button>
        <button id="app-cancel" class="btn btn-secondary" type="button">Cancel</button>
      </div>
      <div class="footer-links">
        <a href="/account" data-nav="/account">Manage account</a>
      </div>
    `);

    const contBtn = root.querySelector<HTMLButtonElement>("#app-continue")!;
    const cancelBtn = root.querySelector<HTMLButtonElement>("#app-cancel")!;

    contBtn.addEventListener("click", async () => {
      contBtn.disabled = true;
      cancelBtn.disabled = true;
      contBtn.textContent = "Signing in...";

      const sb = getSupabase();
      const { data, error } = await sb.functions.invoke<{ code?: string; error?: string }>("app-code-create", {
        body: { challenge },
      });

      if (error || !data?.code) {
        renderConfirm("Could not create a desktop sign-in code. Please try again.");
        return;
      }

      clearPendingAppLoginQuery();
      const callbackUrl = new URL(`http://127.0.0.1:${port}/callback`);
      callbackUrl.searchParams.set("code", data.code);
      callbackUrl.searchParams.set("state", state);
      window.location.assign(callbackUrl.toString());
    });

    cancelBtn.addEventListener("click", () => {
      clearPendingAppLoginQuery();
      root.innerHTML = renderShell(`
        <h1>Sign-in cancelled</h1>
        <p class="subtitle">You can close this tab and return to ApexBridge.</p>
        <button id="app-go-acct" class="btn btn-secondary" type="button">Go to Account</button>
      `);
      root.querySelector<HTMLButtonElement>("#app-go-acct")?.addEventListener("click", () => {
        navigateTo("/account");
      });
    });
  };

  renderConfirm();
}
