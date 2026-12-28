import { describe, expect, it } from "vitest";
import { sanitizeNextPath } from "../src/lib/accountFlow.ts";
import { validateContactForm } from "../src/product/contact.ts";
import {
  buildMailtoLink,
  detectIsWindows,
  formatBytesMb,
  selectReleaseDownload,
} from "../src/product/downloads.ts";
import { FEATURES, FREE_VS_PRO_ROWS } from "../src/product/features.ts";
import { PHONE_USB_GUIDES } from "../src/product/usbGuide.ts";

const SHIPPED_FEATURE_GATE_IDS = new Set([
  "profiles_unlimited",
  "scripts",
  "screen_off",
  "phone_audio",
  "recording",
  "streaming",
  "advanced_video",
  "gamepad",
  "stream_tuning",
  "advanced_tuning",
]);

describe("sanitizeNextPath", () => {
  it("allows safe same-site paths", () => {
    expect(sanitizeNextPath("/apexbridge")).toBe("/apexbridge");
    expect(sanitizeNextPath("/pricing?from=scripts")).toBe("/pricing?from=scripts");
    expect(sanitizeNextPath("/account#devices")).toBe("/account#devices");
  });

  it("rejects open redirects and malformed values", () => {
    expect(sanitizeNextPath("//evil.com")).toBeNull();
    expect(sanitizeNextPath("https://evil.com/phish")).toBeNull();
    expect(sanitizeNextPath("/\\evil.com")).toBeNull();
    expect(sanitizeNextPath("javascript:alert(1)")).toBeNull();
    expect(sanitizeNextPath("")).toBeNull();
    expect(sanitizeNextPath(null)).toBeNull();
  });
});

describe("downloads helpers", () => {
  it("detects Windows vs non-Windows platforms", () => {
    expect(detectIsWindows("Windows", "")).toBe(true);
    expect(detectIsWindows("", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)")).toBe(true);
    expect(detectIsWindows("macOS", "")).toBe(false);
    expect(detectIsWindows("Android", "")).toBe(false);
    expect(detectIsWindows("", "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)")).toBe(false);
  });

  it("prefers stable ApexBridge-Setup.exe and falls back to versioned installer", () => {
    const withVersionedOnly = selectReleaseDownload({
      tag_name: "v2.1.1",
      published_at: "2026-12-03T10:50:45Z",
      html_url: "https://github.com/genos97/apexbridge-releases/releases/tag/v2.1.1",
      assets: [
        {
          name: "ApexBridge-Setup-2.1.1.exe",
          size: 11089212,
          browser_download_url: "https://github.com/genos97/apexbridge-releases/releases/download/v2.1.1/ApexBridge-Setup-2.1.1.exe",
        },
        {
          name: "SHA256SUMS.txt",
          size: 176,
          browser_download_url: "https://github.com/genos97/apexbridge-releases/releases/download/v2.1.1/SHA256SUMS.txt",
        },
      ],
    });
    expect(withVersionedOnly.downloadUrl).toContain("ApexBridge-Setup-2.1.1.exe");
    expect(withVersionedOnly.checksumUrl).toContain("SHA256SUMS.txt");
    expect(formatBytesMb(withVersionedOnly.sizeBytes)).toBe("11 MB");

    const withStable = selectReleaseDownload({
      tag_name: "v2.1.2",
      assets: [
        {
          name: "ApexBridge-Setup-2.1.2.exe",
          size: 11200000,
          browser_download_url: "https://github.com/genos97/apexbridge-releases/releases/download/v2.1.2/ApexBridge-Setup-2.1.2.exe",
        },
        {
          name: "ApexBridge-Setup.exe",
          size: 11200000,
          browser_download_url: "https://github.com/genos97/apexbridge-releases/releases/download/v2.1.2/ApexBridge-Setup.exe",
        },
      ],
    });
    expect(withStable.downloadUrl).toContain("ApexBridge-Setup.exe");
    expect(buildMailtoLink(withStable.downloadUrl)).toContain("mailto:?subject=");
  });
});

describe("features & copy truth", () => {
  it("matches shipped FeatureGate IDs and avoids game trademarks", () => {
    for (const f of FEATURES) {
      for (const id of f.gateIds ?? []) {
        expect(SHIPPED_FEATURE_GATE_IDS.has(id)).toBe(true);
      }
    }
    for (const row of FREE_VS_PRO_ROWS) {
      if (row.gateId) {
        expect(SHIPPED_FEATURE_GATE_IDS.has(row.gateId)).toBe(true);
      }
    }

    const forbidden = /\b(free fire|bgmi|pubg|codm|call of duty)\b/i;
    expect(forbidden.test(JSON.stringify(FEATURES))).toBe(false);
    expect(forbidden.test(JSON.stringify(FREE_VS_PRO_ROWS))).toBe(false);
  });

  it("pairs every AI lifestyle video feature with a real UI capture", () => {
    const aiIds = ["mirror", "aim", "creator", "audio", "screenoff"];
    for (const id of aiIds) {
      const feat = FEATURES.find((f) => f.id === id);
      expect(feat?.media.pairPoster).toBeTruthy();
      expect(feat?.media.pairVideo).toBeTruthy();
    }
  });

  it("includes 25+ phone brands with 4 USB debugging steps each", () => {
    expect(PHONE_USB_GUIDES.length).toBeGreaterThanOrEqual(25);
    for (const g of PHONE_USB_GUIDES) {
      expect(g.brand.length).toBeGreaterThan(0);
      expect(g.steps).toHaveLength(4);
    }
  });
});

describe("contact form validation", () => {
  it("validates required fields, email, max length, and consent", () => {
    const bad = validateContactForm({
      name: "",
      email: "not-an-email",
      topic: "Support",
      message: "a".repeat(2001),
      consent: false,
    });
    expect(bad.valid).toBe(false);
    expect(bad.errors.name).toBeTruthy();
    expect(bad.errors.email).toBeTruthy();
    expect(bad.errors.message).toBeTruthy();
    expect(bad.errors.consent).toBeTruthy();

    const good = validateContactForm({
      name: "Alex",
      email: "alex@example.com",
      topic: "Support",
      message: "Quick question about Wi-Fi pairing.",
      consent: true,
    });
    expect(good.valid).toBe(true);
  });
});
