import { navigateTo } from "../lib/accountFlow.ts";
import { mountOtpInput } from "../lib/otpInput.ts";
import { getSupabase } from "../lib/supabase.ts";
import {
  bindPasswordToggles,
  bindStrengthMeter,
  escapeHtml,
  isExpiredOtpError,
  renderShell,
} from "../lib/ui.ts";
import { isValidEmailFormat, normalizeEmail, validatePassword } from "../lib/validation.ts";

export async function renderForgotPasswordPage(root: HTMLElement): Promise<void> {
  const sb = getSupabase();
  let step: 1 | 2 | 3 | 4 = 1;
  let email = "";

  const render = (errorMsg = "") => {
    if (step === 1) {
      root.innerHTML = renderShell(`
        <h1>Reset your password</h1>
        <p class="subtitle">Enter your email address and we'll send a 6-digit recovery code.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <form id="fp-form" novalidate>
          <div class="field">
            <label for="fp-email">Email</label>
            <input id="fp-email" type="email" autocomplete="email" maxlength="254" required value="${escapeHtml(email)}" />
          </div>
          <button id="fp-submit" class="btn" type="submit">Send recovery code</button>
        </form>
        <div class="footer-links">
          <a href="/login" data-nav="/login">Back to log in</a>
        </div>
      `);

      const submitBtn = root.querySelector<HTMLButtonElement>("#fp-submit")!;
      root.querySelector<HTMLFormElement>("#fp-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        email = normalizeEmail(root.querySelector<HTMLInputElement>("#fp-email")!.value);
        if (!isValidEmailFormat(email)) {
          render("Enter a valid email address.");
          return;
        }
        submitBtn.disabled = true;
        submitBtn.textContent = "Sending...";
        await sb.auth.resetPasswordForEmail(email);
        step = 2;
        render();
      });
      return;
    }

    if (step === 2) {
      root.innerHTML = renderShell(`
        <h1>Enter recovery code</h1>
        <p class="subtitle">If an account exists for that email, we sent a code.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <div id="fp-otp-box"></div>
        <div class="footer-links">
          <a href="#" id="fp-back">Try a different email</a>
        </div>
      `);

      let verifying = false;
      const otp = mountOtpInput(root.querySelector<HTMLElement>("#fp-otp-box")!, async (code) => {
        if (verifying) return;
        verifying = true;
        const { error } = await sb.auth.verifyOtp({
          email,
          token: code,
          type: "recovery",
        });
        if (error) {
          verifying = false;
          render(isExpiredOtpError(error.message) ? "Code expired, send a new one." : "That code isn't right.");
          return;
        }
        step = 3;
        render();
      });
      otp.focusFirst();

      root.querySelector<HTMLAnchorElement>("#fp-back")?.addEventListener("click", (e) => {
        e.preventDefault();
        step = 1;
        render();
      });
      return;
    }

    if (step === 3) {
      root.innerHTML = renderShell(`
        <h1>Choose a new password</h1>
        <p class="subtitle">10 to 64 characters. Changing your password signs out every other browser and PC.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <form id="fp-pw-form" novalidate>
          <div class="field">
            <label for="fp-pw">New password</label>
            <div class="input-wrap">
              <input id="fp-pw" type="password" minlength="10" maxlength="64" autocomplete="new-password" required />
              <button type="button" class="toggle-pw" data-toggle-pw="fp-pw">Show</button>
            </div>
            <div class="strength-bar"><div id="fp-pw-fill" class="strength-fill"></div></div>
            <div id="fp-pw-label" class="muted">10 to 64 characters</div>
          </div>
          <div class="field">
            <label for="fp-pw2">Confirm new password</label>
            <div class="input-wrap">
              <input id="fp-pw2" type="password" minlength="10" maxlength="64" autocomplete="new-password" required />
              <button type="button" class="toggle-pw" data-toggle-pw="fp-pw2">Show</button>
            </div>
          </div>
          <button id="fp-pw-submit" class="btn" type="submit">Update password</button>
        </form>
      `);

      bindPasswordToggles(root);
      const pwInput = root.querySelector<HTMLInputElement>("#fp-pw")!;
      bindStrengthMeter(
        pwInput,
        root.querySelector<HTMLElement>("#fp-pw-fill")!,
        root.querySelector<HTMLElement>("#fp-pw-label")!,
        () => [email],
      );

      const submitBtn = root.querySelector<HTMLButtonElement>("#fp-pw-submit")!;
      root.querySelector<HTMLFormElement>("#fp-pw-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        const pw = pwInput.value;
        const pw2 = root.querySelector<HTMLInputElement>("#fp-pw2")!.value;
        const err = validatePassword(pw, pw2, null, email);
        if (err) {
          render(err);
          return;
        }
        submitBtn.disabled = true;
        submitBtn.textContent = "Updating...";
        const { error } = await sb.auth.updateUser({ password: pw });
        if (error) {
          render(error.message || "Could not update password.");
          return;
        }
        await sb.rpc("mark_password_set");
        await sb.auth.signOut({ scope: "others" });
        await sb.rpc("revoke_all_devices");
        step = 4;
        render();
      });
      return;
    }

    root.innerHTML = renderShell(`
      <h1>Password updated</h1>
      <p class="subtitle">All other browsers and linked Windows PCs have been signed out.</p>
      <button id="fp-go-account" class="btn" type="button">Continue to Account</button>
    `);
    root.querySelector<HTMLButtonElement>("#fp-go-account")!.addEventListener("click", () => {
      navigateTo("/account");
    });
  };

  render();
}
