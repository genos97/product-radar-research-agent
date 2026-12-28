import { fetchSetupStatus, navigateTo } from "../lib/accountFlow.ts";
import { mountOtpInput } from "../lib/otpInput.ts";
import { getSupabase } from "../lib/supabase.ts";
import {
  bindPasswordToggles,
  bindStrengthMeter,
  escapeHtml,
  isExpiredOtpError,
  renderShell,
} from "../lib/ui.ts";
import {
  isValidEmailFormat,
  maskEmail,
  normalizeEmail,
  normalizeUsername,
  validatePassword,
  validateUsernameFormat,
} from "../lib/validation.ts";

interface DeviceRow {
  id: string;
  device_name: string | null;
  app_version: string | null;
  created_at: string;
  last_seen_at: string | null;
  revoked_at: string | null;
}

type OpenSection = "none" | "username" | "email" | "password" | "delete";

export async function renderAccountPage(root: HTMLElement): Promise<void> {
  const sb = getSupabase();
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

  let devices: DeviceRow[] = [];
  let timelineUsage = { free_trial_used: false, total_exports: 0 };
  let openSection: OpenSection = "none";
  let deleteOtpSent = false;
  let bannerMsg = "";
  let bannerKind: "success" | "error" | "" = "";
  let billingBusy = false;

  const activeSub =
    status.subscriptions.find(
      (s) => s.status === "active" || s.status === "past_due" || s.status === "cancelled",
    ) ?? null;

  const loadDevices = async () => {
    const [devRes, tlRes] = await Promise.all([
      sb.rpc("list_my_devices"),
      sb
        .from("timeline_usage")
        .select("free_trial_used, total_exports")
        .eq("user_id", status.userId!)
        .maybeSingle(),
    ]);
    devices = Array.isArray(devRes.data) ? (devRes.data as DeviceRow[]) : [];
    if (tlRes.data) {
      timelineUsage = {
        free_trial_used: Boolean(tlRes.data.free_trial_used),
        total_exports: Number(tlRes.data.total_exports ?? 0),
      };
    }
  };
  await loadDevices();

  const toggleSection = (sec: OpenSection) => {
    openSection = openSection === sec ? "none" : sec;
    if (openSection !== "delete") deleteOtpSent = false;
    bannerMsg = "";
    render();
  };

  const render = () => {
    const activeDevices = devices.filter((d) => !d.revoked_at);
    const uname = status.username ?? "";
    const initial = uname.charAt(0).toUpperCase() || "C";

    root.innerHTML = renderShell(
      `
      <div class="profile-hero">
        <div class="profile-ident">
          <div class="avatar-lg${status.plan === "pro" ? " is-pro" : ""}" aria-hidden="true">${escapeHtml(initial)}</div>
          <div>
            <div class="row-gap" style="gap: 8px;">
              <h1 style="margin: 0;">@${escapeHtml(uname)}</h1>
              <span class="badge ${status.plan === "pro" ? "pro" : ""}">${escapeHtml(status.plan)}</span>
            </div>
            <div class="muted">${escapeHtml(status.email)}</div>
          </div>
        </div>
        <button id="ac-signout-btn" class="btn btn-secondary btn-sm" type="button">Sign out</button>
      </div>

      ${bannerMsg ? `<div class="alert ${bannerKind}">${escapeHtml(bannerMsg)}</div>` : ""}

      <div class="plan-banner ${status.plan === "pro" ? "is-pro" : ""}">
        <div class="setting-row">
          <div class="setting-meta">
            <div class="setting-label">Celera Plan</div>
            <div class="setting-value">
              ${
                status.plan === "pro"
                  ? `<span class="badge pro" style="margin-right:6px;">PRO</span>${
                      activeSub?.plan_id === "pro_yearly"
                        ? "Yearly"
                        : activeSub?.plan_id === "pro_monthly"
                          ? "Monthly"
                          : "Promo / Gift"
                    }`
                  : "Free"
              }
            </div>
            <div class="muted" style="margin-top:4px;">
              ${
                status.plan === "pro" && status.proUntil
                  ? `${
                      activeSub?.cancel_at_period_end || activeSub?.status === "cancelled" || activeSub?.provider === "promo"
                        ? "Ends on "
                        : "Renews on "
                    }${escapeHtml(new Date(status.proUntil).toLocaleDateString())}${
                      activeSub?.provider === "razorpay"
                        ? activeSub.provider_sub_id.startsWith("order_")
                          ? " via Razorpay (One-time pass)"
                          : " via Razorpay (Auto-renew)"
                        : activeSub?.provider === "mor"
                          ? " via Dodo Payments"
                          : activeSub?.provider === "promo"
                            ? " via Promo Code"
                            : ""
                    }`
                  : "Includes 1 free Timeline Reel export plus free core mirroring and keymapping in ApexBridge."
              }
            </div>
            ${
              activeSub?.status === "past_due"
                ? `<div class="muted" style="color:var(--accent-orange);margin-top:4px;">Renewal payment failed, you are in a 3-day grace window. Update your payment method with your provider.</div>`
                : ""
            }
          </div>
          <div class="row-gap">
            ${
              status.plan !== "pro"
                ? `<a href="/pricing" data-nav="/pricing" class="btn btn-gold btn-sm">Upgrade to Pro</a>`
                : activeSub && (activeSub.provider === "razorpay" || activeSub.provider === "mor")
                  ? activeSub.cancel_at_period_end || activeSub.status === "cancelled"
                    ? activeSub.provider === "mor"
                      ? `<button id="ac-bill-resume" class="btn btn-secondary btn-sm" type="button" ${billingBusy ? "disabled" : ""}>Resume</button>`
                      : `<a href="/pricing" data-nav="/pricing" class="btn btn-secondary btn-sm">${
                          activeSub.provider === "razorpay" && activeSub.provider_sub_id.startsWith("order_")
                            ? "Extend Pro"
                            : "Resubscribe"
                        }</a>`
                    : `<button id="ac-bill-cancel" class="btn btn-secondary btn-sm" type="button" ${billingBusy ? "disabled" : ""}>Cancel at period end</button>`
                  : ""
            }
            <a href="/redeem" data-nav="/redeem" class="btn btn-secondary btn-sm">Redeem code</a>
          </div>
        </div>
      </div>

      <div class="panel-card" style="margin-bottom: 16px;">
        <div class="setting-row">
          <div class="setting-meta">
            <div class="setting-label">Timeline Reel</div>
            <div class="setting-value">
              ${
                status.plan === "pro"
                  ? "Unlimited 1080×1920 exports (Celera Pro)"
                  : !timelineUsage.free_trial_used
                    ? "1 free export available"
                    : "Free export used — Upgrade to Celera Pro for unlimited videos"
              }
            </div>
            <div class="muted" style="margin-top:4px;">Total exports rendered: ${timelineUsage.total_exports}</div>
          </div>
          <a href="/timeline" class="btn btn-secondary btn-sm">Open Studio</a>
        </div>
      </div>

      <div class="panel-card">
        <div class="panel-card-title">Profile &amp; Security</div>
        <div class="section-card">
          <div class="setting-row">
            <div class="setting-meta">
              <div class="setting-label">Username</div>
              <div class="setting-value">@${escapeHtml(uname)}</div>
            </div>
            <button id="ac-toggle-user" class="btn btn-secondary btn-sm" type="button">
              ${openSection === "username" ? "Cancel" : "Edit"}
            </button>
          </div>
          ${
            openSection === "username"
              ? `
            <div class="dropdown-panel">
              <p class="muted" style="margin:0 0 10px;">Free to change for 24 hours after signup, then once every 30 days.</p>
              <form id="ac-user-form" class="row-gap" novalidate>
                <input id="ac-username" type="text" maxlength="20" value="${escapeHtml(uname)}" />
                <button class="btn btn-sm" type="submit">Save</button>
              </form>
              <div id="ac-user-hint" class="muted" style="margin-top:6px;"></div>
            </div>`
              : ""
          }
        </div>

        <div class="section-card">
          <div class="setting-row">
            <div class="setting-meta">
              <div class="setting-label">Email</div>
              <div class="setting-value">${escapeHtml(status.email)}</div>
            </div>
            <button id="ac-toggle-email" class="btn btn-secondary btn-sm" type="button">
              ${openSection === "email" ? "Cancel" : "Change email"}
            </button>
          </div>
          ${
            openSection === "email"
              ? `
            <div class="dropdown-panel">
              <p class="muted" style="margin:0 0 10px;">Both your current and new email addresses must confirm the change.</p>
              <form id="ac-email-form" class="row-gap" novalidate>
                <input id="ac-email" type="email" maxlength="254" placeholder="new@example.com" required />
                <button class="btn btn-sm" type="submit">Send confirmation</button>
              </form>
            </div>`
              : ""
          }
        </div>

        <div class="section-card">
          <div class="setting-row">
            <div class="setting-meta">
              <div class="setting-label">Password</div>
              <div class="setting-value">••••••••••••</div>
            </div>
            <button id="ac-toggle-pw" class="btn btn-secondary btn-sm" type="button">
              ${openSection === "password" ? "Cancel" : "Change password"}
            </button>
          </div>
          ${
            openSection === "password"
              ? `
            <div class="dropdown-panel">
              <form id="ac-pw-form" novalidate>
                <div class="field">
                  <label for="ac-cur-pw">Current password</label>
                  <div class="input-wrap">
                    <input id="ac-cur-pw" type="password" autocomplete="current-password" required />
                    <button type="button" class="toggle-pw" data-toggle-pw="ac-cur-pw">Show</button>
                  </div>
                </div>
                <div class="field">
                  <label for="ac-new-pw">New password</label>
                  <div class="input-wrap">
                    <input id="ac-new-pw" type="password" minlength="10" maxlength="64" autocomplete="new-password" required />
                    <button type="button" class="toggle-pw" data-toggle-pw="ac-new-pw">Show</button>
                  </div>
                  <div class="strength-bar"><div id="ac-pw-fill" class="strength-fill"></div></div>
                  <div id="ac-pw-label" class="muted">10 to 64 characters</div>
                </div>
                <div class="field">
                  <label for="ac-new-pw2">Confirm new password</label>
                  <div class="input-wrap">
                    <input id="ac-new-pw2" type="password" minlength="10" maxlength="64" autocomplete="new-password" required />
                    <button type="button" class="toggle-pw" data-toggle-pw="ac-new-pw2">Show</button>
                  </div>
                </div>
                <button class="btn btn-sm" type="submit">Update password</button>
              </form>
            </div>`
              : ""
          }
        </div>
      </div>

      <div class="panel-card">
        <div class="row-gap" style="justify-content: space-between; margin-bottom: 12px;">
          <div class="panel-card-title" style="margin:0;">Connected PCs (ApexBridge)</div>
          ${
            activeDevices.length > 0
              ? `<button id="ac-signout-all" class="btn btn-secondary btn-sm" type="button">Sign out everywhere</button>`
              : ""
          }
        </div>
        ${
          activeDevices.length === 0
            ? `<div class="empty-state">No PCs connected yet. <a href="/apexbridge#download">Download ApexBridge</a> and sign in on Windows to link a PC.</div>`
            : activeDevices
                .map(
                  (d) => `
              <div class="device-row">
                <div class="device-info">
                  <span class="device-icon" aria-hidden="true">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>
                  </span>
                  <div>
                    <div style="font-size:13.5px;font-weight:600;">${escapeHtml(d.device_name || "Windows PC")}</div>
                    <div class="muted">App v${escapeHtml(d.app_version || "?")} / Last seen ${escapeHtml(
                      new Date(d.last_seen_at || d.created_at).toLocaleString(),
                    )}</div>
                  </div>
                </div>
                <button class="btn btn-secondary btn-sm" type="button" data-revoke-id="${escapeHtml(d.id)}">Sign out</button>
              </div>
            `,
                )
                .join("")
        }
      </div>

      <div class="danger-card">
        <div class="setting-row">
          <div class="setting-meta">
            <div class="setting-label" style="color: var(--accent-red);">Delete account</div>
            <div class="muted">Permanently removes your profile, linked PCs, and sign-in codes.</div>
          </div>
          <button id="ac-toggle-delete" class="btn btn-danger btn-sm" type="button">
            ${openSection === "delete" ? "Cancel" : "Delete account"}
          </button>
        </div>
        ${
          openSection === "delete"
            ? `
          <div class="dropdown-panel" style="border-color: var(--accent-red);">
            ${
              !deleteOtpSent
                ? `
              <form id="ac-delete-confirm-form" novalidate>
                <div class="field">
                  <label for="ac-delete-uname">Type <strong>${escapeHtml(uname)}</strong> to confirm</label>
                  <input id="ac-delete-uname" type="text" autocomplete="off" placeholder="${escapeHtml(uname)}" required />
                </div>
                <button id="ac-delete-send" class="btn btn-danger btn-sm" type="submit" disabled>Send verification code</button>
              </form>
            `
                : `
              <p class="subtitle" style="margin-bottom:8px;">Enter the 6-digit code sent to <strong>${escapeHtml(
                maskEmail(status.email),
              )}</strong> to permanently delete your account.</p>
              <div id="ac-delete-otp"></div>
            `
            }
          </div>`
            : ""
        }
      </div>

      <div class="footer-links">
        <span class="row-gap"><a href="/pricing" data-nav="/pricing">Pricing</a><a href="/redeem" data-nav="/redeem">Redeem</a></span>
        <span class="row-gap"><a href="/timeline">Timeline Reel</a><a href="/apexbridge">ApexBridge</a><a href="/">Celera Home</a></span>
      </div>
    `,
      true,
    );

    root.querySelector<HTMLButtonElement>("#ac-signout-btn")!.addEventListener("click", async () => {
      await sb.auth.signOut();
      navigateTo("/login");
    });

    root.querySelector<HTMLButtonElement>("#ac-bill-cancel")?.addEventListener("click", async () => {
      billingBusy = true;
      bannerMsg = "";
      render();
      const { error } = await sb.functions.invoke("billing-cancel");
      billingBusy = false;
      if (error) {
        bannerKind = "error";
        bannerMsg = "Could not cancel subscription. Please try again.";
        render();
        return;
      }
      if (activeSub) activeSub.cancel_at_period_end = true;
      bannerKind = "success";
      bannerMsg = "Auto-renewal cancelled. You keep Pro until the end of your current period.";
      render();
    });

    root.querySelector<HTMLButtonElement>("#ac-bill-resume")?.addEventListener("click", async () => {
      billingBusy = true;
      bannerMsg = "";
      render();
      const { error } = await sb.functions.invoke("billing-resume");
      billingBusy = false;
      if (error) {
        bannerKind = "error";
        bannerMsg = "Could not resume subscription.";
        render();
        return;
      }
      if (activeSub) {
        activeSub.cancel_at_period_end = false;
        activeSub.status = "active";
      }
      bannerKind = "success";
      bannerMsg = "Subscription resumed. Auto-renewal is active.";
      render();
    });

    root.querySelector<HTMLButtonElement>("#ac-toggle-user")!.addEventListener("click", () => toggleSection("username"));
    root.querySelector<HTMLButtonElement>("#ac-toggle-email")!.addEventListener("click", () => toggleSection("email"));
    root.querySelector<HTMLButtonElement>("#ac-toggle-pw")!.addEventListener("click", () => toggleSection("password"));
    root.querySelector<HTMLButtonElement>("#ac-toggle-delete")!.addEventListener("click", () => toggleSection("delete"));

    if (openSection === "username") {
      const userInput = root.querySelector<HTMLInputElement>("#ac-username")!;
      const userHint = root.querySelector<HTMLElement>("#ac-user-hint")!;
      let debounceId: number | undefined;
      userInput.focus();
      userInput.addEventListener("input", () => {
        if (debounceId !== undefined) window.clearTimeout(debounceId);
        debounceId = window.setTimeout(async () => {
          const norm = normalizeUsername(userInput.value);
          if (norm === uname) {
            userHint.textContent = "";
            return;
          }
          const fmtErr = validateUsernameFormat(norm);
          if (fmtErr) {
            userHint.textContent = `✗ ${fmtErr}`;
            return;
          }
          const { data } = await sb.rpc("username_available", { p_name: norm });
          userHint.textContent = data === true ? "✓ Available" : "✗ Taken or reserved";
        }, 300);
      });

      root.querySelector<HTMLFormElement>("#ac-user-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        const norm = normalizeUsername(userInput.value);
        const fmtErr = validateUsernameFormat(norm);
        if (fmtErr) {
          bannerKind = "error";
          bannerMsg = fmtErr;
          render();
          return;
        }
        const { error } = await sb.rpc("claim_username", { p_name: norm });
        if (error) {
          bannerKind = "error";
          if (error.code === "23505") bannerMsg = "Just taken, try another.";
          else if (/username_cooldown/i.test(error.message)) bannerMsg = "Username can only be changed once every 30 days.";
          else if (/username_reserved/i.test(error.message)) bannerMsg = "That username is reserved.";
          else bannerMsg = "Could not update username.";
          render();
          return;
        }
        status.username = norm;
        openSection = "none";
        bannerKind = "success";
        bannerMsg = `Username updated to @${norm}.`;
        render();
      });
    }

    if (openSection === "email") {
      const emailInput = root.querySelector<HTMLInputElement>("#ac-email")!;
      emailInput.focus();
      root.querySelector<HTMLFormElement>("#ac-email-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        const nextEmail = normalizeEmail(emailInput.value);
        if (!isValidEmailFormat(nextEmail)) {
          bannerKind = "error";
          bannerMsg = "Enter a valid new email address.";
          render();
          return;
        }
        const { error } = await sb.auth.updateUser({ email: nextEmail });
        if (error) {
          bannerKind = "error";
          bannerMsg = error.message || "Could not start email change.";
        } else {
          openSection = "none";
          bannerKind = "success";
          bannerMsg = "Confirmation emails sent to both your current and new email addresses.";
        }
        render();
      });
    }

    if (openSection === "password") {
      bindPasswordToggles(root);
      bindStrengthMeter(
        root.querySelector<HTMLInputElement>("#ac-new-pw")!,
        root.querySelector<HTMLElement>("#ac-pw-fill")!,
        root.querySelector<HTMLElement>("#ac-pw-label")!,
        () => [uname, status.email],
      );
      root.querySelector<HTMLInputElement>("#ac-cur-pw")!.focus();

      root.querySelector<HTMLFormElement>("#ac-pw-form")!.addEventListener("submit", async (e) => {
        e.preventDefault();
        const curPw = root.querySelector<HTMLInputElement>("#ac-cur-pw")!.value;
        const newPw = root.querySelector<HTMLInputElement>("#ac-new-pw")!.value;
        const newPw2 = root.querySelector<HTMLInputElement>("#ac-new-pw2")!.value;
        const err = validatePassword(newPw, newPw2, uname, status.email);
        if (err) {
          bannerKind = "error";
          bannerMsg = err;
          render();
          return;
        }

        const { error: verifyErr } = await sb.auth.signInWithPassword({
          email: status.email,
          password: curPw,
        });
        if (verifyErr) {
          bannerKind = "error";
          bannerMsg = "Current password is incorrect.";
          render();
          return;
        }

        const { error: updErr } = await sb.auth.updateUser({ password: newPw });
        if (updErr) {
          bannerKind = "error";
          bannerMsg = updErr.message || "Could not update password.";
          render();
          return;
        }
        await sb.rpc("mark_password_set");
        await sb.auth.signOut({ scope: "others" });
        await sb.rpc("revoke_all_devices");
        await loadDevices();
        openSection = "none";
        bannerKind = "success";
        bannerMsg = "Password updated and all other sessions/PCs signed out.";
        render();
      });
    }

    root.querySelectorAll<HTMLButtonElement>("[data-revoke-id]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const id = btn.dataset.revokeId;
        if (!id) return;
        btn.disabled = true;
        await sb.rpc("revoke_device", { p_id: id });
        await loadDevices();
        bannerKind = "success";
        bannerMsg = "Device signed out.";
        render();
      });
    });

    root.querySelector<HTMLButtonElement>("#ac-signout-all")?.addEventListener("click", async () => {
      await sb.rpc("revoke_all_devices");
      await sb.auth.signOut({ scope: "global" });
      navigateTo("/login");
    });

    if (openSection === "delete") {
      if (!deleteOtpSent) {
        const delInput = root.querySelector<HTMLInputElement>("#ac-delete-uname")!;
        const delBtn = root.querySelector<HTMLButtonElement>("#ac-delete-send")!;
        delInput.focus();
        delInput.addEventListener("input", () => {
          delBtn.disabled = normalizeUsername(delInput.value) !== uname;
        });
        root.querySelector<HTMLFormElement>("#ac-delete-confirm-form")!.addEventListener("submit", async (e) => {
          e.preventDefault();
          if (normalizeUsername(delInput.value) !== uname) return;
          delBtn.disabled = true;
          delBtn.textContent = "Sending code...";
          await sb.auth.signInWithOtp({
            email: status.email,
            options: { shouldCreateUser: false },
          });
          deleteOtpSent = true;
          bannerMsg = "";
          render();
        });
      } else {
        let deleting = false;
        const otp = mountOtpInput(root.querySelector<HTMLElement>("#ac-delete-otp")!, async (code) => {
          if (deleting) return;
          deleting = true;
          const { error: otpErr } = await sb.auth.verifyOtp({
            email: status.email,
            token: code,
            type: "email",
          });
          if (otpErr) {
            deleting = false;
            bannerKind = "error";
            bannerMsg = isExpiredOtpError(otpErr.message) ? "Code expired, send a new one." : "That code isn't right.";
            render();
            return;
          }
          const { error: delErr } = await sb.functions.invoke("delete-account");
          if (delErr) {
            deleting = false;
            bannerKind = "error";
            bannerMsg = "Could not delete account. Please request a fresh code and try again.";
            render();
            return;
          }
          await sb.auth.signOut();
          navigateTo("/login");
        });
        otp.focusFirst();
      }
    }
  };

  render();
}
