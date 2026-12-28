import { evaluatePasswordStrength } from "./validation.ts";

export function escapeHtml(str: string): string {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

export function renderShell(cardHtml: string, wide = false): string {
  return `
    <header class="account-nav">
      <div class="account-nav-inner">
        <a class="brand-link" href="/" aria-label="Celera home">
          <span class="brand-badge">
            <img src="/celera-logo.svg" alt="Celera" width="20" height="20" />
          </span>
          <span class="brand-name">Celera</span>
          <span class="brand-sep" aria-hidden="true">/</span>
          <span class="brand-sub">Account</span>
        </a>
        <nav class="account-nav-links" aria-label="Account navigation">
          <a href="/">Home</a>
          <a href="/apexbridge">ApexBridge</a>
          <a href="/timeline">Timeline Reel</a>
          <a href="/pricing" data-nav="/pricing">Pricing</a>
          <a href="/account" data-nav="/account">Account</a>
        </nav>
      </div>
    </header>
    <main class="page-shell">
      <div class="card${wide ? " wide" : ""}">
        ${cardHtml}
      </div>
      <footer class="account-global-footer">
        <span>© Celera</span>
        <span class="account-global-links">
          <a href="/privacy" data-nav="/privacy">Privacy</a>
          <a href="/terms" data-nav="/terms">Terms</a>
          <a href="/refunds" data-nav="/refunds">Refunds</a>
        </span>
      </footer>
    </main>
  `;
}

export function renderStepIndicator(current: 1 | 2 | 3 | 4): string {
  const labels = ["Email", "Verify", "Handle", "Password"];
  return `
    <ol class="step-tracker" aria-label="Signup progress">
      ${labels
        .map((label, idx) => {
          const stepNum = idx + 1;
          const cls = stepNum < current ? "is-done" : stepNum === current ? "is-current" : "";
          return `<li class="${cls}"><span class="step-dot">${stepNum < current ? "✓" : stepNum}</span><span class="step-lbl">${label}</span></li>`;
        })
        .join("")}
    </ol>
  `;
}

export function bindPasswordToggles(root: HTMLElement): void {
  root.querySelectorAll<HTMLButtonElement>("[data-toggle-pw]").forEach((btn) => {
    const targetId = btn.dataset.togglePw;
    if (!targetId) return;
    const input = root.querySelector<HTMLInputElement>(`#${targetId}`);
    if (!input) return;
    btn.addEventListener("click", () => {
      const next = input.type === "password" ? "text" : "password";
      input.type = next;
      btn.textContent = next === "password" ? "Show" : "Hide";
    });
  });
}

export function bindStrengthMeter(
  pwInput: HTMLInputElement,
  fillEl: HTMLElement,
  labelEl: HTMLElement,
  getUserInputs: () => string[] = () => [],
): void {
  const colors = ["#ef4444", "#f59e0b", "#e5b84b", "#22c55e", "#00d4ff"];
  const update = () => {
    const { score, label, warning } = evaluatePasswordStrength(pwInput.value, getUserInputs());
    const ratio = pwInput.value ? (score + 1) / 5 : 0;
    fillEl.style.transform = `scaleX(${ratio})`;
    fillEl.style.backgroundColor = colors[score] ?? colors[0];
    labelEl.textContent = pwInput.value
      ? `${label}${warning ? ` (${warning})` : ""}`
      : "10 to 64 characters";
  };
  pwInput.addEventListener("input", update);
  update();
}

export function isExpiredOtpError(message: string): boolean {
  return /expired|invalid or expired/i.test(message);
}
