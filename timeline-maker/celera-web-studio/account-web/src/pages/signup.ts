import {
  fetchSetupStatus,
  getPendingAppLoginQuery,
  navigateAfterAuth,
  navigateTo,
  sanitizeNextPath,
  savePendingReturnPath,
} from "../lib/accountFlow.ts";
import { APP_CONFIG } from "../lib/config.ts";
import { mountOtpInput } from "../lib/otpInput.ts";
import { getSupabase } from "../lib/supabase.ts";
import {
  bindPasswordToggles,
  bindStrengthMeter,
  escapeHtml,
  isExpiredOtpError,
  renderShell,
  renderStepIndicator,
} from "../lib/ui.ts";
import {
  generateUsernameSuggestions,
  isValidEmailFormat,
  maskEmail,
  normalizeEmail,
  normalizeUsername,
  validatePassword,
  validateUsernameFormat,
} from "../lib/validation.ts";

export async function renderSignupPage(root: HTMLElement, initialStep?: number): Promise<void> {
  const sb = getSupabase();
  const nextParam = sanitizeNextPath(new URLSearchParams(window.location.search).get("next"));
  if (nextParam) {
    savePendingReturnPath(nextParam);
  }
  const loginPath = nextParam ? `/login?next=${encodeURIComponent(nextParam)}` : "/login";
  let step: 1 | 2 | 3 | 4 | 5 = 1;
  let email = "";
  let username = "";
  let resendCountdown = 0;
  let resendTimer: number | undefined;
  let welcomeBack = false;

  if (initialStep === 3 || initialStep === 4) {
    const status = await fetchSetupStatus();
    if (status.signedIn) {
      email = status.email;
      username = status.username ?? "";
      if (!status.username) {
        step = 3;
      } else if (!status.hasPassword) {
        step = 4;
      } else {
        navigateAfterAuth();
        return;
      }
    }
  }

  const clearTimers = () => {
    if (resendTimer !== undefined) {
      window.clearInterval(resendTimer);
      resendTimer = undefined;
    }
  };

  const render = (errorMsg = "") => {
    clearTimers();

    if (step === 1) {
      root.innerHTML = renderShell(`
        ${renderStepIndicator(1)}
        <h1>Create your Celera account</h1>
        <p class="subtitle">One Celera account gives you a free Timeline Reel export, Celera Pro billing, and Windows device sync.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <form id="signup-email-form" novalidate>
          <div class="field">
            <label for="su-email">Email</label>
            <input id="su-email" type="email" autocomplete="email" maxlength="254" required value="${escapeHtml(email)}" />
          </div>
          <label class="checkbox-row">
            <input id="su-terms" type="checkbox" required />
            <span>I agree to the <a href="/terms" data-nav="/terms">Terms of Service</a> and <a href="/privacy" data-nav="/privacy">Privacy Policy</a>.</span>
          </label>
          <button id="su-submit" class="btn" type="submit">Send 6-digit code</button>
        </form>
        <div class="footer-links">
          <span>Already have an account? <a href="${loginPath}" data-nav="${loginPath}">Log in</a></span>
        </div>
      `);

      const form = root.querySelector<HTMLFormElement>("#signup-email-form")!;
      const submitBtn = root.querySelector<HTMLButtonElement>("#su-submit")!;

      form.addEventListener("submit", async (e) => {
        e.preventDefault();
        const rawEmail = root.querySelector<HTMLInputElement>("#su-email")!.value;
        const termsChecked = root.querySelector<HTMLInputElement>("#su-terms")!.checked;

        const normalized = normalizeEmail(rawEmail);
        if (!isValidEmailFormat(normalized)) {
          render("Enter a valid email address (max 254 characters).");
          return;
        }
        if (!termsChecked) {
          render("Please agree to the Terms of Service and Privacy Policy.");
          return;
        }

        email = normalized;
        submitBtn.disabled = true;
        submitBtn.textContent = "Sending code...";

        await sb.auth.signInWithOtp({
          email,
          options: {
            shouldCreateUser: true,
          },
        });

        // Always advance with masked email so nobody can probe which emails are registered.
        resendCountdown = 60;
        step = 2;
        render();
      });
      return;
    }

    if (step === 2) {
      root.innerHTML = renderShell(`
        ${renderStepIndicator(2)}
        <h1>Check your email</h1>
        <p class="subtitle">We sent a 6-digit code to <strong>${escapeHtml(maskEmail(email))}</strong>.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <div id="otp-container"></div>
        <div class="row-gap" style="margin-top: 12px;">
          <button id="su-resend" class="btn btn-secondary" type="button" ${resendCountdown > 0 ? "disabled" : ""}>
            ${resendCountdown > 0 ? `Resend in ${resendCountdown}s` : "Resend code"}
          </button>
        </div>
        <div class="footer-links">
          <a href="#" id="su-back-email">Use a different email</a>
        </div>
      `);

      const otpBox = root.querySelector<HTMLElement>("#otp-container")!;
      const resendBtn = root.querySelector<HTMLButtonElement>("#su-resend")!;
      let verifying = false;

      if (resendCountdown > 0) {
        resendTimer = window.setInterval(() => {
          resendCountdown -= 1;
          if (resendCountdown <= 0) {
            clearTimers();
            resendBtn.disabled = false;
            resendBtn.textContent = "Resend code";
          } else {
            resendBtn.textContent = `Resend in ${resendCountdown}s`;
          }
        }, 1000);
      }

      const otp = mountOtpInput(otpBox, async (code) => {
        if (verifying) return;
        verifying = true;
        const { error } = await sb.auth.verifyOtp({
          email,
          token: code,
          type: "email",
        });
        if (error) {
          verifying = false;
          render(isExpiredOtpError(error.message) ? "Code expired, send a new one." : "That code isn't right.");
          return;
        }

        await sb.rpc("accept_terms", { p_version: APP_CONFIG.termsVersion });
        const status = await fetchSetupStatus();
        username = status.username ?? "";
        if (status.username && status.hasPassword) {
          const pending = getPendingAppLoginQuery();
          if (pending) {
            navigateTo(`/app-login${pending}`);
            return;
          }
          welcomeBack = true;
          step = 5;
          render();
          return;
        }
        step = status.username ? 4 : 3;
        render();
      });
      otp.focusFirst();

      resendBtn.addEventListener("click", async () => {
        if (resendCountdown > 0) return;
        resendBtn.disabled = true;
        await sb.auth.signInWithOtp({
          email,
          options: { shouldCreateUser: true },
        });
        resendCountdown = 60;
        render();
      });

      root.querySelector<HTMLAnchorElement>("#su-back-email")?.addEventListener("click", (e) => {
        e.preventDefault();
        step = 1;
        render();
      });
      return;
    }

    if (step === 3) {
      root.innerHTML = renderShell(`
        ${renderStepIndicator(3)}
        <h1>Choose a username</h1>
        <p class="subtitle">3 to 20 characters: lowercase letters, digits, <code>_</code> and <code>.</code>. Must start with a letter.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <form id="su-user-form" novalidate>
          <div class="field">
            <label for="su-username">Username</label>
            <div class="input-wrap">
              <span class="input-prefix" aria-hidden="true">@</span>
              <input id="su-username" class="has-prefix" type="text" maxlength="20" autocomplete="username" required value="${escapeHtml(username)}" />
            </div>
          </div>
          <div id="su-user-status" class="muted" style="min-height: 20px;"></div>
          <div id="su-user-sugs" class="suggestions"></div>
          <button id="su-user-submit" class="btn" type="submit" style="margin-top: 16px;">Continue</button>
        </form>
      `);

      const input = root.querySelector<HTMLInputElement>("#su-username")!;
      const statusEl = root.querySelector<HTMLElement>("#su-user-status")!;
      const sugsEl = root.querySelector<HTMLElement>("#su-user-sugs")!;
      const submitBtn = root.querySelector<HTMLButtonElement>("#su-user-submit")!;
      let debounceId: number | undefined;

      const showSuggestions = (base: string) => {
        const [s1, s2] = generateUsernameSuggestions(base);
        sugsEl.innerHTML = `
          <span class="muted" style="align-self:center;">Try:</span>
          <button type="button" class="chip" data-sug="${escapeHtml(s1)}">${escapeHtml(s1)}</button>
          <button type="button" class="chip" data-sug="${escapeHtml(s2)}">${escapeHtml(s2)}</button>
        `;
        sugsEl.querySelectorAll<HTMLButtonElement>("[data-sug]").forEach((btn) => {
          btn.addEventListener("click", () => {
            input.value = btn.dataset.sug ?? "";
            input.dispatchEvent(new Event("input"));
          });
        });
      };

      const checkAvail = async (val: string) => {
        const norm = normalizeUsername(val);
        const fmtErr = validateUsernameFormat(norm);
        if (fmtErr) {
          statusEl.textContent = fmtErr;
          statusEl.style.color = "var(--accent-red)";
          sugsEl.innerHTML = "";
          return;
        }
        statusEl.textContent = "Checking availability...";
        statusEl.style.color = "var(--text-secondary)";
        const { data, error } = await sb.rpc("username_available", { p_name: norm });
        if (error) {
          statusEl.textContent = "Could not check availability, please refresh or log in again.";
          statusEl.style.color = "var(--accent-red)";
          sugsEl.innerHTML = "";
          return;
        }
        if (data === true) {
          statusEl.textContent = "Available";
          statusEl.style.color = "var(--accent-green)";
          sugsEl.innerHTML = "";
        } else {
          statusEl.textContent = "Taken or reserved";
          statusEl.style.color = "var(--accent-red)";
          showSuggestions(norm);
        }
      };

      input.addEventListener("input", () => {
        if (debounceId !== undefined) window.clearTimeout(debounceId);
        debounceId = window.setTimeout(() => {
          void checkAvail(input.value);
        }, 300);
      });

      root.querySelector<HTMLFormElement>("#su-user-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        const norm = normalizeUsername(input.value);
        const fmtErr = validateUsernameFormat(norm);
        if (fmtErr) {
          render(fmtErr);
          return;
        }
        submitBtn.disabled = true;
        submitBtn.textContent = "Claiming...";
        const { error } = await sb.rpc("claim_username", { p_name: norm });
        if (error) {
          if (error.code === "23505") {
            render("Just taken, try another.");
            return;
          }
          if (error.code === "23514") {
            render("Username must be 3 to 20 chars, start with a letter, and have no '..' or trailing '.'.");
            return;
          }
          if (/username_reserved/i.test(error.message)) {
            render("That username is reserved.");
            return;
          }
          render("Could not save username. Please try another.");
          return;
        }
        username = norm;
        const status = await fetchSetupStatus();
        if (status.hasPassword) {
          const pending = getPendingAppLoginQuery();
          if (pending) {
            navigateTo(`/app-login${pending}`);
            return;
          }
          step = 5;
          render();
          return;
        }
        step = 4;
        render();
      });
      return;
    }

    if (step === 4) {
      root.innerHTML = renderShell(`
        ${renderStepIndicator(4)}
        <h1>Set a password</h1>
        <p class="subtitle">10 to 64 characters. Do not include your username or email name.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <form id="su-pw-form" novalidate>
          <div class="field">
            <label for="su-pw">Password</label>
            <div class="input-wrap">
              <input id="su-pw" type="password" minlength="10" maxlength="64" autocomplete="new-password" required />
              <button type="button" class="toggle-pw" data-toggle-pw="su-pw">Show</button>
            </div>
            <div class="strength-bar"><div id="su-pw-fill" class="strength-fill"></div></div>
            <div id="su-pw-label" class="muted">10 to 64 characters</div>
          </div>
          <div class="field">
            <label for="su-pw2">Confirm password</label>
            <div class="input-wrap">
              <input id="su-pw2" type="password" minlength="10" maxlength="64" autocomplete="new-password" required />
              <button type="button" class="toggle-pw" data-toggle-pw="su-pw2">Show</button>
            </div>
          </div>
          <button id="su-pw-submit" class="btn" type="submit">Finish account setup</button>
        </form>
      `);

      bindPasswordToggles(root);
      const pwInput = root.querySelector<HTMLInputElement>("#su-pw")!;
      bindStrengthMeter(
        pwInput,
        root.querySelector<HTMLElement>("#su-pw-fill")!,
        root.querySelector<HTMLElement>("#su-pw-label")!,
        () => [username, email],
      );

      const submitBtn = root.querySelector<HTMLButtonElement>("#su-pw-submit")!;
      root.querySelector<HTMLFormElement>("#su-pw-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        const pw = pwInput.value;
        const pw2 = root.querySelector<HTMLInputElement>("#su-pw2")!.value;
        const err = validatePassword(pw, pw2, username, email);
        if (err) {
          render(err);
          return;
        }
        submitBtn.disabled = true;
        submitBtn.textContent = "Saving...";
        const { error } = await sb.auth.updateUser({ password: pw });
        if (error && error.code !== "same_password" && !/different from the old password/i.test(error.message ?? "")) {
          render(error.message || "Could not set password.");
          return;
        }
        await sb.rpc("mark_password_set");

        const pending = getPendingAppLoginQuery();
        if (pending) {
          navigateTo(`/app-login${pending}`);
          return;
        }
        step = 5;
        render();
      });
      return;
    }

    root.innerHTML = renderShell(`
      <h1>${welcomeBack ? "Welcome back" : "Your Celera account is ready."}</h1>
      <p class="subtitle">${username ? `Signed in as <strong>@${escapeHtml(username)}</strong>.` : "You are signed in."}</p>
      <button id="su-go-account" class="btn" type="button">Open Account</button>
    `);
    root.querySelector<HTMLButtonElement>("#su-go-account")!.addEventListener("click", () => {
      navigateAfterAuth();
    });
  };

  render();
}
