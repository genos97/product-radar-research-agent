import { copyFileSync, mkdirSync } from "node:fs";
import { resolve } from "node:path";
import { defineConfig, type Plugin } from "vite";

const ACCOUNT_SPA_ROUTES = [
  "login",
  "signup",
  "forgot-password",
  "app-login",
  "account",
  "pricing",
  "checkout-done",
  "redeem",
  "privacy",
  "terms",
  "refunds",
];

function celeraMpaPlugin(): Plugin {
  const spaSet = new Set(ACCOUNT_SPA_ROUTES.map((r) => `/${r}`));

  const rewrite = (reqUrl: string | undefined): string | null => {
    if (!reqUrl) return null;
    const [pathname, query] = reqUrl.split("?");
    const clean = pathname.replace(/\/+$/, "") || "/";
    if (clean === "/apexbridge") {
      return `/apexbridge/index.html${query ? `?${query}` : ""}`;
    }
    if (clean === "/timeline") {
      return `/timeline/index.html${query ? `?${query}` : ""}`;
    }
    if (clean === "/ops-studio-7x9k") {
      return `/ops-studio-7x9k/index.html${query ? `?${query}` : ""}`;
    }
    if (spaSet.has(clean)) {
      return `/account-shell.html${query ? `?${query}` : ""}`;
    }
    return null;
  };

  return {
    name: "celera-mpa-rewrite",
    configureServer(server) {
      server.middlewares.use((req, _res, next) => {
        const nextUrl = rewrite(req.url);
        if (nextUrl) req.url = nextUrl;
        next();
      });
    },
    configurePreviewServer(server) {
      server.middlewares.use((req, _res, next) => {
        const nextUrl = rewrite(req.url);
        if (nextUrl) req.url = nextUrl;
        next();
      });
    },
    closeBundle() {
      const distShell = resolve(__dirname, "dist/account-shell.html");
      try {
        copyFileSync(distShell, resolve(__dirname, "dist/404.html"));
        for (const route of ACCOUNT_SPA_ROUTES) {
          const dir = resolve(__dirname, "dist", route);
          mkdirSync(dir, { recursive: true });
          copyFileSync(distShell, resolve(dir, "index.html"));
        }
      } catch {
        // ignore during vitest/non-build runs
      }
    },
  };
}

export default defineConfig({
  plugins: [celeraMpaPlugin()],
  server: {
    port: 5173,
    strictPort: true,
  },
  build: {
    rollupOptions: {
      input: {
        home: resolve(__dirname, "index.html"),
        apexbridge: resolve(__dirname, "apexbridge/index.html"),
        timeline: resolve(__dirname, "timeline/index.html"),
        ops: resolve(__dirname, "ops-studio-7x9k/index.html"),
        account: resolve(__dirname, "account-shell.html"),
      },
    },
  },
  test: {
    environment: "node",
    include: ["tests/**/*.test.ts"],
  },
});
