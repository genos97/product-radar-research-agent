import {
  fetchSetupStatus,
  navigateTo,
  savePendingReturnPath,
} from "../lib/accountFlow.ts";
import { APP_CONFIG } from "../lib/config.ts";
import { getSupabase } from "../lib/supabase.ts";
import { escapeHtml, renderShell } from "../lib/ui.ts";

interface FeatureRow {
  id: string;
  product: "timeline" | "apexbridge";
  label: string;
  freeDesc: string;
  proDesc: string;
}

const PRO_FEATURE_ROWS: FeatureRow[] = [
  { id: "timeline", product: "timeline", label: "Timeline Reel (unlimited HD exports)", freeDesc: "1 free export", proDesc: "Unlimited 1080×1920 MP4s" },
  { id: "profiles_unlimited", product: "apexbridge", label: "Unlimited game configs", freeDesc: "1 custom config", proDesc: "Unlimited configs" },
  { id: "scripts", product: "apexbridge", label: "Script (macro) controls", freeDesc: "Locked", proDesc: "Full editor & runtime" },
  { id: "screen_off", product: "apexbridge", label: "Phone screen-off mode", freeDesc: "Locked", proDesc: "Keep phone screen off" },
  { id: "phone_audio", product: "apexbridge", label: "Phone audio on PC", freeDesc: "Locked", proDesc: "Low-latency WASAPI audio" },
  { id: "recording", product: "apexbridge", label: "In-app video recording", freeDesc: "Locked", proDesc: "MP4 / AAC capture" },
  { id: "streaming", product: "apexbridge", label: "OBS Clean Feed & Streamer mode", freeDesc: "Locked", proDesc: "Clean feed window" },
  { id: "advanced_video", product: "apexbridge", label: "Advanced video engine & codecs", freeDesc: "Default mode", proDesc: "Fast / Low Delay / VSync / Codec" },
  { id: "gamepad", product: "apexbridge", label: "XInput gamepad & controller mode", freeDesc: "Locked", proDesc: "Full gamepad mapping" },
  { id: "stream_tuning", product: "apexbridge", label: "Manual FPS, bitrate & resolution", freeDesc: "Presets only", proDesc: "Manual sliders" },
  { id: "advanced_tuning", product: "apexbridge", label: "Advanced keymap physics sliders", freeDesc: "Standard", proDesc: "Accel, Power, Walk Radius & more" },
];

declare global {
  interface Window {
    Razorpay?: new (options: Record<string, unknown>) => {
      open: () => void;
      on?: (event: string, cb: (resp: { error?: { description?: string } }) => void) => void;
    };
  }
}

function loadRazorpayScript(): Promise<boolean> {
  if (window.Razorpay) return Promise.resolve(true);
  return new Promise((resolve) => {
    const script = document.createElement("script");
    script.src = "https://checkout.razorpay.com/v1/checkout.js";
    script.async = true;
    script.onload = () => resolve(Boolean(window.Razorpay));
    script.onerror = () => resolve(false);
    document.head.appendChild(script);
  });
}

export async function renderPricingPage(root: HTMLElement): Promise<void> {
  const params = new URLSearchParams(window.location.search);
  const fromFeature = params.get("from") ?? "";

  const status = await fetchSetupStatus();
  let cycle: "monthly" | "yearly" = "yearly";
  let payMode: "onetime" | "subscription" = "onetime";
  let errorMsg = "";
  let busy = false;

  const activeAutoSub =
    status.subscriptions.find(
      (s) => s.status === "active" && !s.cancel_at_period_end,
    ) ?? null;

  const render = () => {
    const p = APP_CONFIG.pricing.inr;
    const priceNum = cycle === "yearly" ? p.yearly : p.monthly;
    const cycleSuffix = cycle === "yearly" ? "/ year" : "/ month";
    const taxNote =
      payMode === "onetime"
        ? "INR, tax-inclusive (GST). Pay once via any UPI app (QR, GPay, PhonePe, Paytm), card, or net banking. No AutoPay mandate."
        : "INR, tax-inclusive (GST). Auto-renews via eligible UPI AutoPay bank account or card. Cancel anytime.";

    const ctaHtml = activeAutoSub
      ? `<button id="pr-manage" class="btn btn-gold" type="button">Manage billing</button>`
      : `<button id="pr-upgrade" class="btn btn-gold" type="button" ${busy ? "disabled" : ""}>${
          busy
            ? "Starting checkout..."
            : !status.signedIn
              ? "Sign in to Upgrade"
              : status.plan === "pro"
                ? "Extend Pro"
                : "Upgrade to Pro"
        }</button>`;

    const payModeHtml = `
      <div class="pill-switch" role="group" aria-label="Payment mode" style="margin:6px 0 4px;">
        <button id="pr-mode-onetime" type="button" class="${payMode === "onetime" ? "active" : ""}">UPI / Card (One-time)</button>
        <button id="pr-mode-sub" type="button" class="${payMode === "subscription" ? "active" : ""}">Auto-renew</button>
      </div>
    `;

    root.innerHTML = renderShell(
      `
      <div class="row-gap" style="justify-content:space-between;margin-bottom:8px;">
        <div>
          <h1 style="margin:0;">Celera <span class="badge pro" style="vertical-align:middle;">Pro</span></h1>
          <p class="subtitle" style="margin:4px 0 0;">Unlock unlimited Timeline Reel exports plus every ApexBridge Pro control, audio, and recording feature.</p>
        </div>
      </div>

      ${errorMsg ? `<div class="alert error">${escapeHtml(errorMsg)}</div>` : ""}

      <div class="pricing-controls">
        <div class="pill-switch" role="group" aria-label="Billing cycle">
          <button id="pr-cyc-monthly" type="button" class="${cycle === "monthly" ? "active" : ""}">Monthly</button>
          <button id="pr-cyc-yearly" type="button" class="${cycle === "yearly" ? "active" : ""}">Yearly (Save ~15%)</button>
        </div>
      </div>

      <div class="pricing-grid">
        <div class="plan-card">
          <div class="setting-label">Free</div>
          <div class="plan-price">${p.symbol}0 <span>forever</span></div>
          <div class="muted">Try both Celera products before upgrading.</div>
          <ul class="feature-list">
            <li class="feature-group-head">Timeline Reel</li>
            <li>✓ 1 free 1080×1920 MP4 export (browser RAM only)</li>
            <li class="feature-group-head">ApexBridge (Windows &amp; Android)</li>
            <li>✓ Full-quality mirroring &amp; aim lock</li>
            <li>✓ 1 custom config + shipped presets</li>
            <li>✓ Apps, Files &amp; Desktop typing</li>
          </ul>
          <div class="muted" style="margin-top:auto;">Included across Celera</div>
        </div>

        <div class="plan-card pro-card">
          <div class="row-gap" style="justify-content:space-between;">
            <span class="setting-label" style="color:var(--premium-gold);">Celera Pro</span>
            <span class="badge pro">Pro</span>
          </div>
          <div class="plan-price">${p.symbol}${priceNum} <span>${cycleSuffix}</span></div>
          ${payModeHtml}
          <div class="muted">${taxNote}</div>
          <ul class="feature-list">
            <li class="feature-group-head">Timeline Reel</li>
            ${PRO_FEATURE_ROWS.filter((f) => f.product === "timeline")
              .map((f) => {
                const hl = fromFeature && f.id === fromFeature;
                return `<li class="${hl ? "highlight-row" : ""}"><span class="gold-check">✓</span><span><strong>${escapeHtml(
                  f.label,
                )}</strong> <span class="muted">(${escapeHtml(f.proDesc)})</span></span></li>`;
              })
              .join("")}
            <li class="feature-group-head">ApexBridge (Windows &amp; Android)</li>
            ${PRO_FEATURE_ROWS.filter((f) => f.product === "apexbridge")
              .map((f) => {
                const hl = fromFeature && f.id === fromFeature;
                return `<li class="${hl ? "highlight-row" : ""}"><span class="gold-check">✓</span><span><strong>${escapeHtml(
                  f.label,
                )}</strong> <span class="muted">(${escapeHtml(f.proDesc)})</span></span></li>`;
              })
              .join("")}
          </ul>
          ${ctaHtml}
        </div>
      </div>

      <div class="footer-links">
        <span class="row-gap"><a href="/redeem" data-nav="/redeem">Redeem a code</a><a href="${
          status.signedIn ? "/account" : "/login"
        }" data-nav="${status.signedIn ? "/account" : "/login"}">${status.signedIn ? "Account" : "Log in"}</a></span>
        <span class="row-gap"><a href="/terms#sales" data-nav="/terms">Terms of Sale</a><a href="/refunds" data-nav="/refunds">Refund Policy</a></span>
      </div>
    `,
      true,
    );

    root.querySelector<HTMLButtonElement>("#pr-cyc-monthly")!.addEventListener("click", () => {
      cycle = "monthly";
      render();
    });
    root.querySelector<HTMLButtonElement>("#pr-cyc-yearly")!.addEventListener("click", () => {
      cycle = "yearly";
      render();
    });

    root.querySelector<HTMLButtonElement>("#pr-mode-onetime")?.addEventListener("click", () => {
      payMode = "onetime";
      render();
    });
    root.querySelector<HTMLButtonElement>("#pr-mode-sub")?.addEventListener("click", () => {
      payMode = "subscription";
      render();
    });

    root.querySelector<HTMLButtonElement>("#pr-manage")?.addEventListener("click", () => {
      navigateTo("/account");
    });

    root.querySelector<HTMLButtonElement>("#pr-upgrade")?.addEventListener("click", async () => {
      if (!status.signedIn) {
        savePendingReturnPath(`/pricing${window.location.search}`);
        navigateTo("/login");
        return;
      }

      busy = true;
      errorMsg = "";
      render();

      const planId = cycle === "yearly" ? "pro_yearly" : "pro_monthly";
      const country = "IN";
      const sb = getSupabase();
      const { data, error } = await sb.functions.invoke<{
        provider?: "razorpay" | "mor";
        mode?: "onetime" | "subscription";
        key_id?: string;
        subscription_id?: string;
        order_id?: string;
        amount?: number;
        currency?: "INR" | "USD";
        url?: string;
        error?: string;
      }>("billing-checkout", {
        body: { plan_id: planId, country, mode: payMode },
      });

      if (error || !data?.provider || (!data?.subscription_id && !data?.order_id)) {
        busy = false;
        errorMsg =
          data?.error === "already_subscribed"
            ? "You already have an active Pro subscription."
            : "Could not start checkout. Please try again.";
        render();
        return;
      }

      if (data.provider === "mor" && data.url) {
        window.location.assign(data.url);
        return;
      }

      if (data.provider === "razorpay" && data.key_id) {
        const loaded = await loadRazorpayScript();
        if (!loaded || !window.Razorpay) {
          busy = false;
          errorMsg = "Could not load Razorpay Checkout. Check your connection and try again.";
          render();
          return;
        }
        const desc =
          payMode === "onetime"
            ? cycle === "yearly"
              ? "Celera Pro (1-Year Pass)"
              : "Celera Pro (1-Month Pass)"
            : cycle === "yearly"
              ? "Celera Pro (Yearly)"
              : "Celera Pro (Monthly)";
        const rzpOpts: Record<string, unknown> = {
          key: data.key_id,
          name: "Celera",
          description: desc,
          prefill: { email: status.email },
          theme: { color: "#e5b84b" },
          handler: () => {
            navigateTo("/checkout-done?provider=razorpay");
          },
          modal: {
            ondismiss: () => {
              busy = false;
              render();
            },
          },
        };
        if (data.order_id) {
          rzpOpts.order_id = data.order_id;
          rzpOpts.amount = data.amount;
          rzpOpts.currency = data.currency;
        } else {
          rzpOpts.subscription_id = data.subscription_id;
        }
        const rzp = new window.Razorpay(rzpOpts);
        rzp.on?.("payment.failed", (resp) => {
          busy = false;
          errorMsg = resp?.error?.description
            ? `Payment failed: ${resp.error.description}`
            : "Payment failed. Please try another UPI app, card, or net banking.";
          render();
        });
        rzp.open();
        return;
      }

      busy = false;
      errorMsg = "Unexpected checkout response.";
      render();
    });
  };

  render();
}
