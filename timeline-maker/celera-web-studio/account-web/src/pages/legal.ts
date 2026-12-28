import { renderShell } from "../lib/ui.ts";

export function renderPrivacyPage(root: HTMLElement): void {
  root.innerHTML = renderShell(
    `
    <h1>Privacy Policy</h1>
    <p class="subtitle">Celera</p>
    <p>We store your email address, username, subscription status, terms acceptance timestamp, Timeline Reel export usage count, and hashed device session tokens for ApexBridge on Windows.</p>
    <p><strong>Timeline Reel local processing:</strong> Your exported <code>Timeline.json</code> is parsed and rendered to MP4/WebM strictly inside your browser's memory. Neither your location history nor the rendered video is uploaded to or stored on Celera servers.</p>
    <p>Payment details (cards, UPI mandates, net banking) are handled directly by Razorpay and never touch our servers.</p>
    <p>Account data is hosted in Supabase (Mumbai, <code>ap-south-1</code>). Passwords and one-time tokens are hashed and never logged.</p>
    <p><strong>Under-18 users (India DPDP Act):</strong> Verifiable parental consent is required before creating an account if you are under 18 years old.</p>
    <p>You may delete your account and all associated device tokens at any time from <a href="/account" data-nav="/account">/account</a>.</p>
    <div class="footer-links">
      <a href="/login" data-nav="/login">Back to log in</a>
      <span class="row-gap"><a href="/terms" data-nav="/terms">Terms</a><a href="/refunds" data-nav="/refunds">Refund Policy</a></span>
    </div>
  `,
    true,
  );
}

export function renderTermsPage(root: HTMLElement): void {
  root.innerHTML = renderShell(
    `
    <h1>Terms of Service &amp; Sale</h1>
    <p class="subtitle">Celera</p>
    <p>ApexBridge free features work locally without a Celera account. Creating an account lets you claim a unique handle, claim your free Timeline Reel export, link Windows devices, and subscribe to Celera Pro.</p>
    <p>Do not impersonate others, probe accounts, or abuse automated endpoints. Reserved usernames and abusive accounts may be removed.</p>
    <h2 id="sales" style="margin-top:18px;">Terms of Sale</h2>
    <p><strong>Pricing &amp; Taxes:</strong> Celera Pro is priced at <strong>₹49/month</strong> or <strong>₹499/year</strong> in India (INR, GST included) via Razorpay, available as a one-time UPI/card/net-banking pass or an auto-renewing subscription.</p>
    <p><strong>Auto-Renewal:</strong> Monthly and yearly Pro plans renew automatically at the end of each billing cycle until cancelled. For UPI AutoPay mandates, you will receive a pre-debit notification before each renewal charge.</p>
    <p><strong>Cancellation:</strong> You may cancel anytime from <a href="/account" data-nav="/account">/account</a>. Cancellation stops future renewals while keeping Pro active until the end of your current paid period.</p>
    <div class="footer-links">
      <a href="/pricing" data-nav="/pricing">Pricing</a>
      <span class="row-gap"><a href="/privacy" data-nav="/privacy">Privacy Policy</a><a href="/refunds" data-nav="/refunds">Refund Policy</a></span>
    </div>
  `,
    true,
  );
}

export function renderRefundsPage(root: HTMLElement): void {
  root.innerHTML = renderShell(
    `
    <h1>Refund &amp; Cancellation Policy</h1>
    <p class="subtitle">Celera</p>
    <p><strong>Cancellations:</strong> You can cancel your Celera Pro subscription at any time from <a href="/account" data-nav="/account">/account</a>. Your Pro features remain active until the end of the current paid billing period, and you will not be charged again.</p>
    <p><strong>Refunds:</strong> If you experience a billing error, duplicate charge, or technical issue within 7 days of an initial charge or renewal, contact support with your Celera username and payment reference. When a full refund is issued, Pro access for that subscription ends immediately.</p>
    <p><strong>Promo &amp; Gift Codes:</strong> Redeemed promo codes are non-refundable and cannot be exchanged for cash.</p>
    <div class="footer-links">
      <a href="/pricing" data-nav="/pricing">Back to pricing</a>
      <span class="row-gap"><a href="/terms" data-nav="/terms">Terms of Sale</a><a href="/privacy" data-nav="/privacy">Privacy Policy</a></span>
    </div>
  `,
    true,
  );
}
