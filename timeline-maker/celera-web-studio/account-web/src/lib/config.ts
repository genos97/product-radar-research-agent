export const APP_CONFIG = {
  supabaseUrl: (import.meta.env.VITE_SUPABASE_URL ?? "https://<project-ref>.supabase.co").trim(),
  supabaseAnonKey: (import.meta.env.VITE_SUPABASE_ANON_KEY ?? "<supabase-anon-key>").trim(),
  turnstileSiteKey: (import.meta.env.VITE_TURNSTILE_SITE_KEY ?? "<turnstile-site-key>").trim(),
  termsVersion: (import.meta.env.VITE_TERMS_VERSION ?? "2026-01").trim(),
  appDomain: (import.meta.env.VITE_APP_DOMAIN ?? "account.<domain>").trim(),
  pricing: {
    inr: { monthly: 49, yearly: 499, symbol: "₹", code: "INR" },
    usd: { monthly: 2, yearly: 20, symbol: "$", code: "USD" },
  },
};

export function isSupabaseConfigured(): boolean {
  return (
    Boolean(APP_CONFIG.supabaseUrl) &&
    !APP_CONFIG.supabaseUrl.includes("<project-ref>") &&
    Boolean(APP_CONFIG.supabaseAnonKey) &&
    !APP_CONFIG.supabaseAnonKey.includes("<supabase-anon-key>")
  );
}

export function isTurnstileConfigured(): boolean {
  return (
    Boolean(APP_CONFIG.turnstileSiteKey) &&
    !APP_CONFIG.turnstileSiteKey.includes("<turnstile-site-key>")
  );
}
