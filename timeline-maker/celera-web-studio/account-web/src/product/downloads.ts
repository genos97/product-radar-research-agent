export const RELEASE_CONFIG = {
  owner: "genos97",
  repo: "apexbridge-releases",
  assetRegex: /^ApexBridge-Setup-[\d.]+\.exe$/,
  stableAssetName: "ApexBridge-Setup.exe",
  checksumAssetName: "SHA256SUMS.txt",
  installerSigned: false,
  cacheKey: "apexbridge_latest_release_v1",
  cacheTtlMs: 10 * 60 * 1000,
} as const;

// Set to the live Microsoft Store product URL once published.
export const MS_STORE_URL = "https://apps.microsoft.com/detail/9N670V6K3D3K";

export interface ReleaseAsset {
  name: string;
  size: number;
  browser_download_url: string;
}

export interface ReleasePayload {
  tag_name?: string;
  published_at?: string;
  html_url?: string;
  assets?: ReleaseAsset[];
}

export interface SelectedDownload {
  tagName: string;
  publishedAt: string;
  releaseUrl: string;
  downloadUrl: string;
  checksumUrl: string;
  sizeBytes: number | null;
}

const RELEASES_LATEST_URL = `https://github.com/${RELEASE_CONFIG.owner}/${RELEASE_CONFIG.repo}/releases/latest`;
const API_LATEST_URL = `https://api.github.com/repos/${RELEASE_CONFIG.owner}/${RELEASE_CONFIG.repo}/releases/latest`;

export function detectIsWindows(userAgentDataPlatform?: string, userAgent?: string): boolean {
  const plat = (userAgentDataPlatform ?? "").trim().toLowerCase();
  if (plat) {
    return plat.includes("win");
  }
  const ua = (userAgent ?? "").toLowerCase();
  if (!ua) return true;
  if (/(android|iphone|ipad|ipod|mac os x|macintosh|linux|cros)/.test(ua) && !ua.includes("windows")) {
    return false;
  }
  return ua.includes("windows");
}

export function formatBytesMb(bytes: number | null | undefined): string {
  if (!bytes || !Number.isFinite(bytes) || bytes <= 0) return "";
  return `${Math.round(bytes / (1024 * 1024))} MB`;
}

export function selectReleaseDownload(payload: ReleasePayload): SelectedDownload {
  const assets = Array.isArray(payload.assets) ? payload.assets : [];
  const stable = assets.find((a) => a.name === RELEASE_CONFIG.stableAssetName);
  const versioned = assets.find((a) => RELEASE_CONFIG.assetRegex.test(a.name));
  const checksum = assets.find((a) => a.name === RELEASE_CONFIG.checksumAssetName);

  const chosen = stable ?? versioned;
  const fallbackStableUrl = `https://github.com/${RELEASE_CONFIG.owner}/${RELEASE_CONFIG.repo}/releases/latest/download/${RELEASE_CONFIG.stableAssetName}`;

  return {
    tagName: (payload.tag_name ?? "").trim(),
    publishedAt: (payload.published_at ?? "").trim(),
    releaseUrl: payload.html_url || RELEASES_LATEST_URL,
    downloadUrl: chosen?.browser_download_url || (stable ? fallbackStableUrl : RELEASES_LATEST_URL),
    checksumUrl: checksum?.browser_download_url || RELEASES_LATEST_URL,
    sizeBytes: chosen?.size ?? versioned?.size ?? null,
  };
}

export function buildMailtoLink(downloadUrl: string): string {
  const subject = encodeURIComponent("ApexBridge for Windows download link");
  const body = encodeURIComponent(
    `Here is the ApexBridge installer link for your Windows 10/11 64-bit PC:\n\n${downloadUrl}\n\nRequirements: Windows 10/11 64-bit and an Android 5.0+ phone with USB debugging enabled.`,
  );
  return `mailto:?subject=${subject}&body=${body}`;
}

interface CachedRelease {
  savedAt: number;
  data: SelectedDownload;
}

async function fetchLatestRelease(): Promise<SelectedDownload | null> {
  try {
    const raw = sessionStorage.getItem(RELEASE_CONFIG.cacheKey);
    if (raw) {
      const parsed = JSON.parse(raw) as CachedRelease;
      if (parsed && Date.now() - parsed.savedAt < RELEASE_CONFIG.cacheTtlMs && parsed.data?.downloadUrl) {
        return parsed.data;
      }
    }
  } catch {
    // ignore storage errors
  }

  try {
    const res = await fetch(API_LATEST_URL, {
      headers: { Accept: "application/vnd.github+json" },
    });
    if (!res.ok) return null;
    const json = (await res.json()) as ReleasePayload;
    const selected = selectReleaseDownload(json);
    try {
      sessionStorage.setItem(
        RELEASE_CONFIG.cacheKey,
        JSON.stringify({ savedAt: Date.now(), data: selected } satisfies CachedRelease),
      );
    } catch {
      // ignore storage errors
    }
    return selected;
  } catch {
    return null;
  }
}

export function initDownloads(): void {
  const nav = navigator as Navigator & { userAgentData?: { platform?: string } };
  const isWindows = detectIsWindows(nav.userAgentData?.platform, navigator.userAgent);

  const primaryBtns = Array.from(document.querySelectorAll<HTMLAnchorElement>("[data-download-primary]"));
  const navBtn = document.querySelector<HTMLAnchorElement>("[data-download-nav]");
  const versionEls = Array.from(document.querySelectorAll<HTMLElement>("[data-release-meta]"));
  const changelogEl = document.querySelector<HTMLAnchorElement>("[data-changelog-link]");
  const checksumLinks = Array.from(document.querySelectorAll<HTMLAnchorElement>("[data-checksum-link]"));
  const nonWinBoxes = Array.from(document.querySelectorAll<HTMLElement>("[data-non-windows-box]"));
  const winOnlyBoxes = Array.from(document.querySelectorAll<HTMLElement>("[data-windows-only]"));

  const startedPanel = document.querySelector<HTMLElement>("#download-started-panel");
  const startedClose = document.querySelector<HTMLButtonElement>("#download-started-close");
  const startedRetry = document.querySelector<HTMLAnchorElement>("#download-started-retry");
  const smartscreenStep = document.querySelector<HTMLElement>("[data-smartscreen-step]");
  const faqSmartscreen = document.querySelector<HTMLElement>("#faq-smartscreen");

  if (RELEASE_CONFIG.installerSigned) {
    smartscreenStep?.setAttribute("hidden", "");
    faqSmartscreen?.setAttribute("hidden", "");
  }

  let currentDownloadUrl = RELEASES_LATEST_URL;

  const applyReleaseLinks = (info: SelectedDownload | null) => {
    if (!info) {
      versionEls.forEach((el) => {
        el.textContent = "Windows 10/11 64-bit";
      });
      return;
    }

    currentDownloadUrl = info.downloadUrl || RELEASES_LATEST_URL;
    primaryBtns.forEach((btn) => {
      btn.href = currentDownloadUrl;
    });
    if (startedRetry) startedRetry.href = currentDownloadUrl;
    checksumLinks.forEach((a) => {
      a.href = info.checksumUrl || RELEASES_LATEST_URL;
    });
    if (changelogEl) {
      changelogEl.href = info.releaseUrl || RELEASES_LATEST_URL;
    }

    const parts: string[] = [];
    if (info.tagName) parts.push(info.tagName);
    const sizeMb = formatBytesMb(info.sizeBytes);
    if (sizeMb) parts.push(sizeMb);
    if (info.publishedAt) {
      const d = new Date(info.publishedAt);
      if (!Number.isNaN(d.getTime())) {
        parts.push(d.toLocaleDateString(undefined, { year: "numeric", month: "short", day: "numeric" }));
      }
    }
    parts.push("Windows 10/11 64-bit");
    const line = parts.join(", ");
    versionEls.forEach((el) => {
      el.textContent = line;
    });

    document.querySelectorAll<HTMLAnchorElement>("[data-email-link]").forEach((a) => {
      a.href = buildMailtoLink(currentDownloadUrl);
    });
  };

  // Microsoft Store badge
  document.querySelectorAll<HTMLAnchorElement>("[data-ms-store]").forEach((el) => {
    if (MS_STORE_URL) {
      el.href = MS_STORE_URL;
      el.removeAttribute("aria-disabled");
      el.classList.remove("is-disabled");
    } else {
      el.removeAttribute("href");
      el.setAttribute("aria-disabled", "true");
      el.setAttribute("title", "Coming soon to the Microsoft Store");
      el.classList.add("is-disabled");
    }
  });

  if (!isWindows) {
    winOnlyBoxes.forEach((el) => el.setAttribute("hidden", ""));
    nonWinBoxes.forEach((el) => el.removeAttribute("hidden"));

    if (navBtn) {
      navBtn.href = "#download";
      navBtn.addEventListener("click", (e) => {
        e.preventDefault();
        document.querySelector("#download")?.scrollIntoView({ behavior: "smooth" });
      });
    }

    document.querySelectorAll<HTMLButtonElement>("[data-copy-link]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(currentDownloadUrl);
          const orig = btn.textContent;
          btn.textContent = "Link copied";
          window.setTimeout(() => {
            btn.textContent = orig;
          }, 2000);
        } catch {
          window.prompt("Copy download link:", currentDownloadUrl);
        }
      });
    });

    document.querySelectorAll<HTMLAnchorElement>("[data-email-link]").forEach((a) => {
      a.href = buildMailtoLink(currentDownloadUrl);
    });
  } else {
    const openStartedPanel = () => {
      if (!startedPanel) return;
      startedPanel.removeAttribute("hidden");
      startedPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
      startedClose?.focus({ preventScroll: true });
    };

    primaryBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        // Do not preventDefault so the browser starts the .exe download without leaving the page.
        window.setTimeout(openStartedPanel, 150);
      });
    });

    if (navBtn) {
      navBtn.addEventListener("click", () => {
        navBtn.href = currentDownloadUrl;
        window.setTimeout(openStartedPanel, 150);
      });
    }

    startedClose?.addEventListener("click", () => {
      startedPanel?.setAttribute("hidden", "");
    });
  }

  void fetchLatestRelease().then(applyReleaseLinks);
}
