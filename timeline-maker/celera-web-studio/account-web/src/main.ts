import "./styles.css";
import { navigateTo } from "./lib/accountFlow.ts";
import { isSupabaseConfigured } from "./lib/config.ts";
import { renderShell } from "./lib/ui.ts";
import { renderAccountPage } from "./pages/account.ts";
import { renderAppLoginPage } from "./pages/appLogin.ts";
import { renderCheckoutDonePage } from "./pages/checkoutDone.ts";
import { renderForgotPasswordPage } from "./pages/forgotPassword.ts";
import { renderPrivacyPage, renderRefundsPage, renderTermsPage } from "./pages/legal.ts";
import { renderLoginPage } from "./pages/login.ts";
import { renderPricingPage } from "./pages/pricing.ts";
import { renderRedeemPage } from "./pages/redeem.ts";
import { renderSignupPage } from "./pages/signup.ts";

const appEl = document.querySelector<HTMLElement>("#app")!;

async function route() {
  if (!isSupabaseConfigured()) {
    appEl.innerHTML = renderShell(`
      <h1>Account site not configured</h1>
      <p class="subtitle">Set <code>VITE_SUPABASE_URL</code> and <code>VITE_SUPABASE_ANON_KEY</code> in <code>account-web/.env</code> (see <code>ACCOUNTS_SETUP.md</code>).</p>
    `);
    return;
  }

  const path = window.location.pathname.replace(/\/+$/, "") || "/";
  const search = new URLSearchParams(window.location.search);

  if (path === "/signup") {
    const stepParam = Number.parseInt(search.get("step") ?? "", 10);
    await renderSignupPage(appEl, Number.isFinite(stepParam) ? stepParam : undefined);
    return;
  }
  if (path === "/") {
    window.location.replace("/");
    return;
  }
  if (path === "/apexbridge") {
    window.location.replace("/apexbridge/");
    return;
  }
  if (path === "/ops-studio-7x9k") {
    window.location.replace("/ops-studio-7x9k/");
    return;
  }
  if (path === "/login") {
    await renderLoginPage(appEl);
    return;
  }
  if (path === "/forgot-password") {
    await renderForgotPasswordPage(appEl);
    return;
  }
  if (path === "/app-login") {
    await renderAppLoginPage(appEl);
    return;
  }
  if (path === "/account") {
    await renderAccountPage(appEl);
    return;
  }
  if (path === "/pricing") {
    await renderPricingPage(appEl);
    return;
  }
  if (path === "/checkout-done") {
    await renderCheckoutDonePage(appEl);
    return;
  }
  if (path === "/redeem") {
    await renderRedeemPage(appEl);
    return;
  }
  if (path === "/privacy") {
    renderPrivacyPage(appEl);
    return;
  }
  if (path === "/terms") {
    renderTermsPage(appEl);
    return;
  }
  if (path === "/refunds") {
    renderRefundsPage(appEl);
    return;
  }

  appEl.innerHTML = renderShell(`
    <h1>Page not found</h1>
    <p class="subtitle">Return to <a href="/login" data-nav="/login">log in</a> or <a href="/signup" data-nav="/signup">sign up</a>.</p>
  `);
}

document.addEventListener("click", (e) => {
  const target = (e.target as HTMLElement | null)?.closest<HTMLAnchorElement>("a[data-nav]");
  if (!target) return;
  const dest = target.dataset.nav;
  if (!dest) return;
  e.preventDefault();
  navigateTo(dest);
});

window.addEventListener("popstate", () => {
  void route();
});

void route();
