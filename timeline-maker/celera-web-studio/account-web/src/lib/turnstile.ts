import { APP_CONFIG, isTurnstileConfigured } from "./config.ts";

declare global {
  interface Window {
    turnstile?: {
      render: (
        container: HTMLElement,
        opts: {
          sitekey: string;
          theme?: "dark" | "light" | "auto";
          callback: (token: string) => void;
          "expired-callback"?: () => void;
          "error-callback"?: () => void;
        },
      ) => string;
      reset: (widgetId?: string) => void;
    };
  }
}

export interface TurnstileHandle {
  getToken: () => string;
  reset: () => void;
}

export function mountTurnstile(container: HTMLElement): TurnstileHandle {
  let token = "";
  let widgetId: string | undefined;

  if (!isTurnstileConfigured()) {
    container.innerHTML = `<div class="muted">Captcha (Turnstile) will appear here once <code>VITE_TURNSTILE_SITE_KEY</code> is configured.</div>`;
    return {
      getToken: () => "",
      reset: () => {
        token = "";
      },
    };
  }

  const tryRender = () => {
    if (window.turnstile && !widgetId) {
      widgetId = window.turnstile.render(container, {
        sitekey: APP_CONFIG.turnstileSiteKey,
        theme: "dark",
        callback: (t) => {
          token = t;
        },
        "expired-callback": () => {
          token = "";
        },
        "error-callback": () => {
          token = "";
        },
      });
    } else if (!window.turnstile) {
      window.setTimeout(tryRender, 150);
    }
  };
  tryRender();

  return {
    getToken: () => token,
    reset: () => {
      token = "";
      if (window.turnstile && widgetId) {
        window.turnstile.reset(widgetId);
      }
    },
  };
}
