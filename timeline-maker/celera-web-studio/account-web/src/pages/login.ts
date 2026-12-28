import {
  fetchSetupStatus,
  navigateAfterAuth,
  navigateTo,
  sanitizeNextPath,
  savePendingReturnPath,
} from "../lib/accountFlow.ts";
import { mountOtpInput } from "../lib/otpInput.ts";
import { getSupabase } from "../lib/supabase.ts";
import {
  bindPasswordToggles,
  escapeHtml,
  isExpiredOtpError,
  renderShell,
} from "../lib/ui.ts";
import { isValidEmailFormat, maskEmail, normalizeEmail } from "../lib/validation.ts";

export async function renderLoginPage(root: HTMLElement): Promise<void> {
  const sb = getSupabase();
  const nextParam = sanitizeNextPath(new URLSearchParams(window.location.search).get("next"));
  if (nextParam) {
    savePendingReturnPath(nextParam);
  }
  const signupPath = nextParam ? `/signup?next=${encodeURIComponent(nextParam)}` : "/signup";
  let mode: "password" | "code" = "password";
  let codeSent = false;
  let email = "";
  let resendCountdown = 0;
  let resendTimer: number | undefined;

  const clearTimers = () => {
    if (resendTimer !== undefined) {
      window.clearInterval(resendTimer);
      resendTimer = undefined;
    }
  };

  const afterSignIn = async () => {
    const status = await fetchSetupStatus();
    if (!status.username) {
      navigateTo("/signup?step=3");
      return;
    }
    if (!status.hasPassword) {
      navigateTo("/signup?step=4");
      return;
    }
    navigateAfterAuth();
  };

  const render = (errorMsg = "") => {
    clearTimers();

    if (mode === "code" && codeSent) {
      root.innerHTML = renderShell(`
        <h1>Enter your sign-in code</h1>
        <p class="subtitle">We sent a 6-digit code to <strong>${escapeHtml(maskEmail(email))}</strong>.</p>
        ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
        <div id="login-otp-box"></div>
        <button id="li-resend" class="btn btn-secondary" type="button" ${resendCountdown > 0 ? "disabled" : ""}>
          ${resendCountdown > 0 ? `Resend in ${resendCountdown}s` : "Resend code"}
        </button>
        <div class="footer-links">
          <a href="#" id="li-back">Use password instead</a>
        </div>
      `);

      const resendBtn = root.querySelector<HTMLButtonElement>("#li-resend")!;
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

      let verifying = false;
      const otp = mountOtpInput(root.querySelector<HTMLElement>("#login-otp-box")!, async (code) => {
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
        await afterSignIn();
      });
      otp.focusFirst();

      resendBtn.addEventListener("click", async () => {
        if (resendCountdown > 0) return;
        await sb.auth.signInWithOtp({
          email,
          options: { shouldCreateUser: false },
        });
        resendCountdown = 60;
        render();
      });

      root.querySelector<HTMLAnchorElement>("#li-back")?.addEventListener("click", (e) => {
        e.preventDefault();
        mode = "password";
        codeSent = false;
        render();
      });
      return;
    }

    root.innerHTML = renderShell(`
      <h1>Log in to Celera</h1>
      <p class="subtitle">Manage your profile, Celera Pro plan, Timeline Reel access, and linked Windows PCs.</p>
      <div class="tabs">
        <button type="button" class="tab-btn ${mode === "password" ? "active" : ""}" id="tab-pw">Password</button>
        <button type="button" class="tab-btn ${mode === "code" ? "active" : ""}" id="tab-code">Email me a code</button>
      </div>
      ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}
      <form id="login-form" novalidate>
        <div class="field">
          <label for="li-email">Email</label>
          <input id="li-email" type="email" autocomplete="email" maxlength="254" required value="${escapeHtml(email)}" />
        </div>
        ${
          mode === "password"
            ? `
          <div class="field">
            <label for="li-pw">Password</label>
            <div class="input-wrap">
              <input id="li-pw" type="password" autocomplete="current-password" required />
              <button type="button" class="toggle-pw" data-toggle-pw="li-pw">Show</button>
            </div>
          </div>`
            : ""
        }
        <button id="li-submit" class="btn" type="submit">
          ${mode === "password" ? "Log in" : "Send 6-digit code"}
        </button>
      </form>
      <div class="footer-links">
        <a href="/forgot-password" data-nav="/forgot-password">Forgot password?</a>
        <a href="${signupPath}" data-nav="${signupPath}">Create account</a>
      </div>
    `);

    bindPasswordToggles(root);

    root.querySelector<HTMLButtonElement>("#tab-pw")!.addEventListener("click", () => {
      mode = "password";
      render();
    });
    root.querySelector<HTMLButtonElement>("#tab-code")!.addEventListener("click", () => {
      mode = "code";
      render();
    });

    const submitBtn = root.querySelector<HTMLButtonElement>("#li-submit")!;
    root.querySelector<HTMLFormElement>("#login-form")!.addEventListener("submit", async (e) => {
      e.preventDefault();
      email = normalizeEmail(root.querySelector<HTMLInputElement>("#li-email")!.value);
      if (!isValidEmailFormat(email)) {
        render(mode === "password" ? "Email or password is incorrect." : "Enter a valid email address.");
        return;
      }

      if (mode === "password") {
        const pw = root.querySelector<HTMLInputElement>("#li-pw")!.value;
        if (!pw) {
          render("Email or password is incorrect.");
          return;
        }
        submitBtn.disabled = true;
        submitBtn.textContent = "Signing in...";
        const { error } = await sb.auth.signInWithPassword({
          email,
          password: pw,
        });
        if (error) {
          // Never reveal whether an email is registered.
          render("Email or password is incorrect.");
          return;
        }
        await afterSignIn();
        return;
      }

      submitBtn.disabled = true;
      submitBtn.textContent = "Sending code...";
      await sb.auth.signInWithOtp({
        email,
        options: {
          shouldCreateUser: false,
        },
      });
      resendCountdown = 60;
      codeSent = true;
      render();
    });
  };

  render();
}
