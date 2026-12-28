import "./timeline.css";
import { scheduleNavAccount } from "../product/nav-account.ts";
import { trackTimelineEvent } from "./analytics.ts";
import {
  authorizeTimelineExport,
  fetchTimelineQuota,
  type TimelineQuotaStatus,
} from "./billing.ts";
import {
  detectTimelineGuidePlatform,
  enrichMilestoneNames,
  extractCompactTimelineData,
  parseTimelineJson,
  type CompactTimelineData,
  type ParsedTimelineModel,
} from "./parser.ts";
import {
  collectVisibleTileKeys,
  drawTimelineFrame,
  exportTimelineVideo,
  TileCache,
  type ExportedVideoResult,
  type MapTheme,
} from "./renderer.ts";

interface ActiveExport extends ExportedVideoResult {
  objectUrl: string;
  label: string;
}

let compactTimelineData: CompactTimelineData | null = null;
let loadedFileName = "";
let loadedFileSize = 0;
let durationSec = 24;
let theme: MapTheme = "dark-satellite";
let model: ParsedTimelineModel | null = null;
let currentFrame = 0;
let isPlaying = false;
let rafId = 0;
let lastTickMs = 0;
let isExporting = false;
let exportAbortController: AbortController | null = null;
let heroVideoWasPlaying = false;
let activeExport: ActiveExport | null = null;
let discardTimerId: number | undefined;
let lastHelpTrigger: HTMLElement | null = null;
let helpTabInitialized = false;

let quota: TimelineQuotaStatus = {
  signedIn: false,
  userId: "",
  email: "",
  plan: "free",
  proUntil: null,
  freeTrialUsed: false,
  totalExports: 0,
};

const previewTiles = new TileCache(100);

function initNav(): void {
  const nav = document.querySelector<HTMLElement>("#site-nav");
  const burger = document.querySelector<HTMLButtonElement>("#nav-hamburger");
  const sheet = document.querySelector<HTMLElement>("#mobile-sheet");
  const sheetClose = document.querySelector<HTMLButtonElement>("#mobile-sheet-close");
  if (nav) {
    const sync = () => nav.classList.toggle("is-scrolled", window.scrollY > 40);
    window.addEventListener("scroll", sync, { passive: true });
    sync();
  }
  const closeSheet = () => {
    sheet?.setAttribute("hidden", "");
    burger?.setAttribute("aria-expanded", "false");
  };
  burger?.addEventListener("click", () => {
    sheet?.removeAttribute("hidden");
    burger.setAttribute("aria-expanded", "true");
    sheetClose?.focus();
  });
  sheetClose?.addEventListener("click", closeSheet);
  sheet?.querySelectorAll("a").forEach((a) => a.addEventListener("click", closeSheet));
}

function setAlert(msg: string, kind: "error" | "success" | "" = "", showExportHelp = false): void {
  const el = document.querySelector<HTMLElement>("#tl-alert");
  if (!el) return;
  if (!msg) {
    el.setAttribute("hidden", "");
    el.textContent = "";
    el.className = "tl-alert";
    return;
  }
  el.removeAttribute("hidden");
  el.textContent = "";
  el.className = `tl-alert ${kind}`;
  const textSpan = document.createElement("span");
  textSpan.textContent = msg;
  el.appendChild(textSpan);
  if (showExportHelp) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "tl-alert-action";
    btn.textContent = "See export guide";
    btn.addEventListener("click", () => openHelpModal(btn));
    el.appendChild(btn);
  }
}

type GuideTabKey = "android" | "iphone" | "takeout";

function activateTabGroup(
  tabAttr: "data-guide-tab" | "data-help-tab",
  panelAttr: "data-guide-panel" | "data-help-panel",
  key: GuideTabKey,
): void {
  document.querySelectorAll<HTMLButtonElement>(`[${tabAttr}]`).forEach((btn) => {
    const active = btn.getAttribute(tabAttr) === key;
    btn.classList.toggle("is-active", active);
    btn.setAttribute("aria-selected", String(active));
  });
  document.querySelectorAll<HTMLElement>(`[${panelAttr}]`).forEach((panel) => {
    if (panel.getAttribute(panelAttr) === key) panel.removeAttribute("hidden");
    else panel.setAttribute("hidden", "");
  });
}

function openHelpModal(trigger?: HTMLElement | null): void {
  lastHelpTrigger = trigger ?? (document.activeElement as HTMLElement | null);
  if (!helpTabInitialized) {
    helpTabInitialized = true;
    activateTabGroup("data-help-tab", "data-help-panel", detectTimelineGuidePlatform());
  }
  const chooseBtn = document.querySelector<HTMLButtonElement>("#tl-help-choose-btn");
  if (chooseBtn) {
    chooseBtn.textContent = quota.signedIn ? "Choose Timeline.json" : "Sign in to open Studio";
  }
  openModal("#tl-export-help-modal");
  document.querySelector<HTMLButtonElement>("#tl-help-close-btn")?.focus();
}

function closeHelpModal(): void {
  closeModal("#tl-export-help-modal");
  if (lastHelpTrigger && document.contains(lastHelpTrigger)) {
    lastHelpTrigger.focus();
  }
  lastHelpTrigger = null;
}

function openModal(id: string): void {
  const backdrop = document.querySelector<HTMLElement>(id);
  if (!backdrop) return;
  backdrop.removeAttribute("hidden");
  requestAnimationFrame(() => {
    backdrop.classList.add("is-open");
  });
}

function closeModal(id: string): void {
  const backdrop = document.querySelector<HTMLElement>(id);
  if (!backdrop) return;
  backdrop.classList.remove("is-open");
  backdrop.setAttribute("hidden", "");
}

function formatFileSize(bytes: number): string {
  if (bytes <= 0) return "";
  if (bytes < 1024 * 1024) return `${Math.max(1, Math.round(bytes / 1024))} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function syncLoadedFileUi(): void {
  const dropzone = document.querySelector<HTMLElement>("#tl-dropzone");
  const fileCard = document.querySelector<HTMLElement>("#tl-file-card");
  const loadedNameEl = document.querySelector<HTMLElement>("#tl-loaded-name");
  const loadedSizeEl = document.querySelector<HTMLElement>("#tl-loaded-size");
  const emptyStage = document.querySelector<HTMLElement>("#tl-empty-stage");
  const canvas = document.querySelector<HTMLCanvasElement>("#tl-preview-canvas");
  const playBtn = document.querySelector<HTMLButtonElement>("#tl-play-btn");
  const scrub = document.querySelector<HTMLInputElement>("#tl-scrub");
  const timeEl = document.querySelector<HTMLElement>("#tl-time-code");
  const summaryEl = document.querySelector<HTMLElement>("#tl-data-summary");

  if (!model) {
    dropzone?.removeAttribute("hidden");
    fileCard?.setAttribute("hidden", "");
    emptyStage?.removeAttribute("hidden");
    canvas?.setAttribute("hidden", "");
    if (playBtn) {
      playBtn.disabled = true;
      playBtn.textContent = "Play";
    }
    if (scrub) {
      scrub.disabled = true;
      scrub.value = "0";
    }
    if (timeEl) timeEl.textContent = "0.0s";
    if (loadedNameEl) loadedNameEl.textContent = "";
    if (loadedSizeEl) loadedSizeEl.textContent = "";
    if (summaryEl) summaryEl.textContent = "";
  } else {
    dropzone?.setAttribute("hidden", "");
    fileCard?.removeAttribute("hidden");
    emptyStage?.setAttribute("hidden", "");
    if (!activeExport) {
      canvas?.removeAttribute("hidden");
    }
    if (playBtn) playBtn.disabled = false;
    if (scrub) {
      scrub.disabled = false;
      scrub.max = String(Math.max(1, model.totalFrames - 1));
      scrub.value = String(currentFrame);
    }
    if (loadedNameEl) loadedNameEl.textContent = loadedFileName || "Timeline.json";
    if (loadedSizeEl) loadedSizeEl.textContent = formatFileSize(loadedFileSize);
    if (summaryEl) {
      summaryEl.textContent = `${model.stats.totalKm.toLocaleString("en-US")} km, ${model.stats.tripsCount} trips, ${model.stats.activeDays} days (${model.stats.minDate} to ${model.stats.maxDate})`;
    }
  }

  updateQuotaUi();
}

function syncAuthGateUi(): void {
  const authGate = document.querySelector<HTMLElement>("#tl-auth-gate");
  const workspace = document.querySelector<HTMLElement>("#tl-studio-workspace");
  const heroCta = document.querySelector<HTMLAnchorElement>("#tl-hero-cta");
  const freeCta = document.querySelector<HTMLAnchorElement>("#tl-free-cta");

  if (quota.signedIn) {
    authGate?.setAttribute("hidden", "");
    workspace?.removeAttribute("hidden");
    if (heroCta) {
      heroCta.href = "#studio";
      heroCta.textContent = "Open Studio";
    }
    if (freeCta) {
      freeCta.href = "#studio";
      freeCta.textContent = "Open Studio";
    }
    syncLoadedFileUi();
    if (quota.plan !== "pro" && !quota.freeTrialUsed && quota.userId) {
      const seenKey = `celera_tl_trial_seen_${quota.userId}`;
      try {
        if (!localStorage.getItem(seenKey)) {
          openModal("#tl-trial-modal");
        }
      } catch {
        // ignore storage errors
      }
    }
  } else {
    authGate?.removeAttribute("hidden");
    workspace?.setAttribute("hidden", "");
    if (heroCta) {
      heroCta.href = "/login?next=%2Ftimeline%23studio";
      heroCta.textContent = "Sign in to create";
    }
    if (freeCta) {
      freeCta.href = "/signup?next=%2Ftimeline%23studio";
      freeCta.textContent = "Create free account";
    }
  }
}

function updateQuotaUi(): void {
  const pill = document.querySelector<HTMLElement>("#tl-quota-pill");
  const sub = document.querySelector<HTMLElement>("#tl-quota-sub");
  const exportBtn = document.querySelector<HTMLButtonElement>("#tl-export-btn");
  if (!pill || !sub || !exportBtn) return;

  pill.className = "tl-quota-status";
  if (quota.plan === "pro") {
    pill.classList.add("is-pro");
    pill.textContent = "Celera Pro — Unlimited exports";
    sub.textContent = "Unlimited 1080×1920 HD video generations included with your plan.";
    exportBtn.disabled = !model || isExporting;
    exportBtn.textContent = isExporting
      ? "Exporting reel..."
      : model
        ? "Export HD MP4"
        : "Upload Timeline.json to export";
  } else if (!quota.freeTrialUsed) {
    pill.textContent = "First video free";
    sub.textContent = "Your first 1080×1920 export is free. Additional videos require Celera Pro.";
    exportBtn.disabled = !model || isExporting;
    exportBtn.textContent = isExporting
      ? "Exporting reel..."
      : model
        ? "Export free video"
        : "Upload Timeline.json to export";
  } else {
    pill.classList.add("is-locked");
    pill.textContent = "Free export used";
    sub.textContent = "Upgrade to Celera Pro for unlimited 1080×1920 generations.";
    exportBtn.disabled = isExporting;
    exportBtn.textContent = isExporting ? "Exporting reel..." : "Upgrade to Celera Pro";
  }
}

async function ensurePreviewTiles(fIdx: number): Promise<void> {
  if (!model) return;
  const fr = model.frames[Math.min(model.frames.length - 1, Math.max(0, fIdx))];
  const keys = collectVisibleTileKeys(fr, 540, 960, theme);
  await Promise.all(keys.map((k) => previewTiles.load(k.kind, k.z, k.tx, k.ty)));
}

function renderPreviewFrame(): void {
  if (!model) return;
  const canvas = document.querySelector<HTMLCanvasElement>("#tl-preview-canvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  drawTimelineFrame(ctx, model, currentFrame, previewTiles, {
    theme,
    width: 540,
    height: 960,
  });

  const slider = document.querySelector<HTMLInputElement>("#tl-scrub");
  const timeEl = document.querySelector<HTMLElement>("#tl-time-code");
  if (slider) slider.value = String(currentFrame);
  if (timeEl) timeEl.textContent = `${(currentFrame / model.fps).toFixed(1)}s`;
}

function tickPlayback(now: number): void {
  if (!isPlaying || !model) return;
  if (!lastTickMs) lastTickMs = now;
  const dt = now - lastTickMs;
  if (dt >= 1000 / model.fps) {
    lastTickMs = now;
    currentFrame = (currentFrame + 1) % model.totalFrames;
    void ensurePreviewTiles(currentFrame).then(() => {
      if (!isExporting) renderPreviewFrame();
    });
  }
  rafId = requestAnimationFrame(tickPlayback);
}

function togglePlayback(force?: boolean): void {
  if (!model) {
    isPlaying = false;
    cancelAnimationFrame(rafId);
    return;
  }
  const btn = document.querySelector<HTMLButtonElement>("#tl-play-btn");
  isPlaying = force !== undefined ? force : !isPlaying;
  if (btn) btn.textContent = isPlaying ? "Pause" : "Play";
  if (isPlaying) {
    lastTickMs = 0;
    rafId = requestAnimationFrame(tickPlayback);
  } else {
    cancelAnimationFrame(rafId);
  }
}

function rebuildModelFromControls(): void {
  if (!compactTimelineData) {
    model = null;
    syncLoadedFileUi();
    return;
  }

  const titleInput = document.querySelector<HTMLInputElement>("#tl-title-input");
  const startInput = document.querySelector<HTMLInputElement>("#tl-start-date");
  const endInput = document.querySelector<HTMLInputElement>("#tl-end-date");
  const privacyCheck = document.querySelector<HTMLInputElement>("#tl-privacy-cap");

  const built = parseTimelineJson(compactTimelineData, {
    title: titleInput?.value || "My 2026 in motion",
    startDate: startInput?.value || undefined,
    endDate: endInput?.value || undefined,
    durationSec,
    privacyCap: privacyCheck?.checked ?? true,
  });
  model = built;

  currentFrame = 0;
  syncLoadedFileUi();
  void ensurePreviewTiles(0).then(renderPreviewFrame);
  void enrichMilestoneNames(built).then((changed) => {
    if (changed && model === built) renderPreviewFrame();
  });
}

const RING_CIRCUMFERENCE = 276.46;

function setRenderRing(pct: number, phaseText: string): void {
  const clamped = Math.max(0, Math.min(100, Math.round(pct)));
  const ring = document.querySelector<SVGCircleElement>("#tl-ring-progress");
  const pctEl = document.querySelector<HTMLElement>("#tl-ring-pct");
  const phaseEl = document.querySelector<HTMLElement>("#tl-render-phase");
  if (ring) {
    ring.style.strokeDashoffset = (RING_CIRCUMFERENCE * (1 - clamped / 100)).toFixed(2);
  }
  if (pctEl) pctEl.textContent = `${clamped}%`;
  if (phaseEl) phaseEl.textContent = phaseText;
}

function setRenderingState(active: boolean): void {
  const overlay = document.querySelector<HTMLElement>("#tl-render-overlay");
  const bgVideo = document.querySelector<HTMLVideoElement>("#tl-render-bg-video");
  const heroVideo = document.querySelector<HTMLVideoElement>("#tl-hero-video");
  const cancelBtn = document.querySelector<HTMLButtonElement>("#tl-cancel-export-btn");
  const canvas = document.querySelector<HTMLCanvasElement>("#tl-preview-canvas");
  const outVideo = document.querySelector<HTMLVideoElement>("#tl-output-video");
  const emptyStage = document.querySelector<HTMLElement>("#tl-empty-stage");
  const outBar = document.querySelector<HTMLElement>("#tl-output-actions");
  const scrubRow = document.querySelector<HTMLElement>("#tl-scrub-row");

  const lockControls = (locked: boolean) => {
    ["#tl-title-input", "#tl-start-date", "#tl-end-date", "#tl-privacy-cap", "#tl-replace-file-btn", "#tl-file-clear-btn"].forEach(
      (sel) => {
        const el = document.querySelector<HTMLInputElement | HTMLButtonElement>(sel);
        if (el) el.disabled = locked;
      },
    );
    document.querySelectorAll<HTMLButtonElement>("[data-duration], [data-theme]").forEach((btn) => {
      btn.disabled = locked;
    });
  };

  if (active) {
    togglePlayback(false);
    heroVideoWasPlaying = Boolean(heroVideo && !heroVideo.paused);
    heroVideo?.pause();
    lockControls(true);
    if (cancelBtn) {
      cancelBtn.disabled = false;
      cancelBtn.textContent = "Cancel export";
    }
    canvas?.setAttribute("hidden", "");
    outVideo?.setAttribute("hidden", "");
    emptyStage?.setAttribute("hidden", "");
    outBar?.setAttribute("hidden", "");
    scrubRow?.setAttribute("hidden", "");
    setRenderRing(0, "Preparing map tiles");
    overlay?.removeAttribute("hidden");
    bgVideo?.play().catch(() => {});
  } else {
    bgVideo?.pause();
    if (heroVideoWasPlaying) {
      heroVideo?.play().catch(() => {});
      heroVideoWasPlaying = false;
    }
    overlay?.setAttribute("hidden", "");
    lockControls(false);
    if (activeExport) {
      showOutputVideo(activeExport);
    } else {
      scrubRow?.removeAttribute("hidden");
      showCanvasPreview();
    }
  }
}

function showCanvasPreview(): void {
  const emptyStage = document.querySelector<HTMLElement>("#tl-empty-stage");
  const canvas = document.querySelector<HTMLCanvasElement>("#tl-preview-canvas");
  const outVideo = document.querySelector<HTMLVideoElement>("#tl-output-video");
  const outBar = document.querySelector<HTMLElement>("#tl-output-actions");
  const scrubRow = document.querySelector<HTMLElement>("#tl-scrub-row");
  if (!canvas || !outVideo || !outBar) return;
  outVideo.pause();
  outVideo.setAttribute("hidden", "");
  outBar.setAttribute("hidden", "");
  scrubRow?.removeAttribute("hidden");
  if (model) {
    emptyStage?.setAttribute("hidden", "");
    canvas.removeAttribute("hidden");
    renderPreviewFrame();
  } else {
    canvas.setAttribute("hidden", "");
    emptyStage?.removeAttribute("hidden");
  }
}

function discardActiveExport(statusMessage?: string): void {
  if (discardTimerId !== undefined) {
    window.clearTimeout(discardTimerId);
    discardTimerId = undefined;
  }
  if (activeExport) {
    URL.revokeObjectURL(activeExport.objectUrl);
    activeExport = null;
  }
  const outVideo = document.querySelector<HTMLVideoElement>("#tl-output-video");
  if (outVideo) {
    outVideo.pause();
    outVideo.removeAttribute("src");
    outVideo.load();
  }
  const dlBtn = document.querySelector<HTMLButtonElement>("#tl-download-btn");
  if (dlBtn) dlBtn.disabled = false;
  showCanvasPreview();
  if (statusMessage) {
    setAlert(statusMessage, "success");
  }
}

function showOutputVideo(item: ActiveExport): void {
  const emptyStage = document.querySelector<HTMLElement>("#tl-empty-stage");
  const canvas = document.querySelector<HTMLCanvasElement>("#tl-preview-canvas");
  const outVideo = document.querySelector<HTMLVideoElement>("#tl-output-video");
  const outBar = document.querySelector<HTMLElement>("#tl-output-actions");
  const outMeta = document.querySelector<HTMLElement>("#tl-output-meta");
  const scrubRow = document.querySelector<HTMLElement>("#tl-scrub-row");
  const dlBtn = document.querySelector<HTMLButtonElement>("#tl-download-btn");
  if (!canvas || !outVideo || !outBar || !outMeta || !dlBtn) return;

  togglePlayback(false);
  emptyStage?.setAttribute("hidden", "");
  canvas.setAttribute("hidden", "");
  scrubRow?.setAttribute("hidden", "");
  outVideo.removeAttribute("hidden");
  outVideo.src = item.objectUrl;
  outVideo.play().catch(() => {});
  outMeta.textContent = `${item.width}×${item.height}, ${item.durationSec}s, ${(item.sizeBytes / 1048576).toFixed(1)} MB (browser RAM only)`;
  dlBtn.disabled = false;
  outBar.removeAttribute("hidden");
}

async function runExportPipeline(): Promise<void> {
  if (isExporting) return;
  setAlert("");

  if (!quota.signedIn) {
    window.location.assign("/login?next=%2Ftimeline%23studio");
    return;
  }

  if (quota.plan !== "pro" && quota.freeTrialUsed) {
    openModal("#tl-premium-modal");
    return;
  }

  if (!model) {
    setAlert("Choose or drop your Timeline.json file first.", "error");
    return;
  }

  const exportBtn = document.querySelector<HTMLButtonElement>("#tl-export-btn");
  if (exportBtn) exportBtn.disabled = true;
  const auth = await authorizeTimelineExport();
  if (!auth.allowed) {
    if (exportBtn) exportBtn.disabled = false;
    quota = {
      ...quota,
      freeTrialUsed: auth.freeTrialUsed,
      totalExports: auth.totalExports,
    };
    updateQuotaUi();
    openModal("#tl-premium-modal");
    return;
  }

  quota = {
    ...quota,
    plan: auth.isPro ? "pro" : quota.plan,
    freeTrialUsed: auth.freeTrialUsed,
    totalExports: auth.totalExports,
  };

  discardActiveExport();
  previewTiles.clear();
  isExporting = true;
  exportAbortController = new AbortController();
  updateQuotaUi();
  setRenderingState(true);

  try {
    const result = await exportTimelineVideo(
      model,
      { theme },
      {
        signal: exportAbortController.signal,
        onStage: (_stage, pct) => {
          const phase =
            pct < 20 ? "Preparing map tiles" : pct < 95 ? "Rendering HD video" : "Finalizing MP4";
          setRenderRing(pct, phase);
        },
      },
    );

    const objectUrl = URL.createObjectURL(result.blob);
    activeExport = {
      ...result,
      objectUrl,
      label: model.title,
    };
    trackTimelineEvent("reel_generated", {
      durationSec: model.durationSec,
      theme,
      label: quota.plan === "pro" ? "pro" : "free_trial",
    });
    setAlert("Your 1080×1920 MP4 is ready. Play it above or click Download MP4.", "success");
  } catch (err) {
    if (exportAbortController?.signal.aborted) {
      setAlert("Export cancelled.", "success");
    } else {
      setAlert(err instanceof Error ? err.message : "Export failed. Please try again.", "error");
    }
  } finally {
    exportAbortController = null;
    isExporting = false;
    setRenderingState(false);
    updateQuotaUi();
  }
}

function initInteractions(): void {
  const dropzone = document.querySelector<HTMLElement>("#tl-dropzone");
  const fileInput = document.querySelector<HTMLInputElement>("#tl-file-input");
  const chooseBtn = document.querySelector<HTMLButtonElement>("#tl-choose-file-btn");
  const replaceBtn = document.querySelector<HTMLButtonElement>("#tl-replace-file-btn");
  const clearBtn = document.querySelector<HTMLButtonElement>("#tl-file-clear-btn");

  const openPicker = () => {
    if (!fileInput) return;
    fileInput.value = "";
    fileInput.click();
  };

  const handleFile = async (file: File) => {
    setAlert(`Parsing ${file.name} (${formatFileSize(file.size)})...`, "success");
    await new Promise((r) => setTimeout(r, 20));
    try {
      const text = await file.text();
      const json = JSON.parse(text) as unknown;
      const compact = extractCompactTimelineData(json);
      const titleInput = document.querySelector<HTMLInputElement>("#tl-title-input");
      const startInput = document.querySelector<HTMLInputElement>("#tl-start-date");
      const endInput = document.querySelector<HTMLInputElement>("#tl-end-date");
      const privacyCheck = document.querySelector<HTMLInputElement>("#tl-privacy-cap");

      const parsed = parseTimelineJson(compact, {
        title: titleInput?.value || "My 2026 in motion",
        durationSec,
        privacyCap: privacyCheck?.checked ?? true,
      });

      compactTimelineData = compact;
      loadedFileName = file.name;
      loadedFileSize = file.size;
      model = parsed;

      if (titleInput && /^My \d{4} in motion$/i.test(titleInput.value.trim())) {
        const yr = parsed.stats.maxDate.slice(0, 4);
        if (/^\d{4}$/.test(yr)) {
          titleInput.value = `My ${yr} in motion`;
          model = { ...parsed, title: titleInput.value };
        }
      }
      if (startInput) startInput.value = model.stats.minDate;
      if (endInput) endInput.value = model.stats.maxDate;

      currentFrame = 0;
      discardActiveExport();
      syncLoadedFileUi();
      trackTimelineEvent("timeline_extracted", {
        durationSec: model.durationSec,
        theme,
        label: "parsed",
      });
      void ensurePreviewTiles(0).then(renderPreviewFrame);
      void enrichMilestoneNames(model).then((changed) => {
        if (changed) renderPreviewFrame();
      });
      setAlert("");
    } catch (err) {
      trackTimelineEvent("extract_failed", { label: "parse_error" });
      setAlert(err instanceof Error ? err.message : "Could not parse Timeline JSON.", "error", true);
    }
  };

  window.addEventListener("dragover", (e) => e.preventDefault());
  window.addEventListener("drop", (e) => e.preventDefault());

  chooseBtn?.addEventListener("click", (e) => {
    e.stopPropagation();
    trackTimelineEvent("upload_click", { label: "choose_btn" });
    openPicker();
  });

  replaceBtn?.addEventListener("click", () => {
    trackTimelineEvent("upload_click", { label: "replace_btn" });
    openPicker();
  });

  dropzone?.addEventListener("click", () => {
    trackTimelineEvent("upload_click", { label: "dropzone_click" });
    openPicker();
  });
  dropzone?.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      openPicker();
    }
  });
  dropzone?.addEventListener("dragenter", (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.add("is-drag");
  });
  dropzone?.addEventListener("dragover", (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.add("is-drag");
  });
  dropzone?.addEventListener("dragleave", () => dropzone.classList.remove("is-drag"));
  dropzone?.addEventListener("drop", (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.remove("is-drag");
    const f = e.dataTransfer?.files?.[0];
    if (f) void handleFile(f);
  });
  fileInput?.addEventListener("change", () => {
    const f = fileInput.files?.[0];
    if (f) void handleFile(f);
  });

  clearBtn?.addEventListener("click", () => {
    compactTimelineData = null;
    loadedFileName = "";
    loadedFileSize = 0;
    model = null;
    currentFrame = 0;
    const startInput = document.querySelector<HTMLInputElement>("#tl-start-date");
    const endInput = document.querySelector<HTMLInputElement>("#tl-end-date");
    if (startInput) startInput.value = "";
    if (endInput) endInput.value = "";
    if (fileInput) fileInput.value = "";
    togglePlayback(false);
    discardActiveExport();
    syncLoadedFileUi();
    setAlert("");
  });

  document.querySelectorAll<HTMLButtonElement>("[data-duration]").forEach((btn) => {
    btn.addEventListener("click", () => {
      durationSec = Number(btn.dataset.duration || 24);
      document.querySelectorAll<HTMLButtonElement>("[data-duration]").forEach((b) => {
        const active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-checked", String(active));
      });
      rebuildModelFromControls();
    });
  });

  document.querySelectorAll<HTMLButtonElement>("[data-theme]").forEach((btn) => {
    btn.addEventListener("click", () => {
      theme = (btn.dataset.theme as MapTheme) || "dark-satellite";
      document.querySelectorAll<HTMLButtonElement>("[data-theme]").forEach((b) => {
        const active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-checked", String(active));
      });
      rebuildModelFromControls();
    });
  });

  ["#tl-title-input", "#tl-start-date", "#tl-end-date", "#tl-privacy-cap"].forEach((sel) => {
    document.querySelector(sel)?.addEventListener("change", rebuildModelFromControls);
  });

  document.querySelector("#tl-play-btn")?.addEventListener("click", () => {
    showCanvasPreview();
    togglePlayback();
  });

  const onScrub = (e: Event) => {
    if (!model) return;
    togglePlayback(false);
    currentFrame = Number((e.target as HTMLInputElement).value);
    showCanvasPreview();
    void ensurePreviewTiles(currentFrame).then(renderPreviewFrame);
  };
  const scrubEl = document.querySelector<HTMLInputElement>("#tl-scrub");
  scrubEl?.addEventListener("input", onScrub);
  scrubEl?.addEventListener("change", onScrub);

  document.querySelector("#tl-download-btn")?.addEventListener("click", () => {
    if (!activeExport) return;
    const dlBtn = document.querySelector<HTMLButtonElement>("#tl-download-btn");
    if (dlBtn) dlBtn.disabled = true;
    const a = document.createElement("a");
    a.href = activeExport.objectUrl;
    a.download = activeExport.filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    trackTimelineEvent("reel_downloaded", {
      durationSec: activeExport.durationSec,
      theme,
      label: "download_mp4",
    });
    discardTimerId = window.setTimeout(() => {
      discardActiveExport("Download started. Temporary browser video cache has been cleared.");
    }, 1500);
  });

  document.querySelector("#tl-discard-btn")?.addEventListener("click", () => {
    discardActiveExport("Temporary browser video cache cleared.");
  });

  document.querySelector("#tl-export-btn")?.addEventListener("click", () => {
    trackTimelineEvent("button_click", { label: "export_btn" });
    void runExportPipeline();
  });

  document.querySelector("#tl-cancel-export-btn")?.addEventListener("click", () => {
    const cancelBtn = document.querySelector<HTMLButtonElement>("#tl-cancel-export-btn");
    if (cancelBtn) {
      cancelBtn.disabled = true;
      cancelBtn.textContent = "Cancelling...";
    }
    exportAbortController?.abort();
  });

  // First-video free trial notice modal
  const markTrialSeen = () => {
    if (quota.userId) {
      try {
        localStorage.setItem(`celera_tl_trial_seen_${quota.userId}`, "1");
      } catch {
        // ignore
      }
    }
    closeModal("#tl-trial-modal");
  };
  document.querySelector("#tl-trial-ok-btn")?.addEventListener("click", markTrialSeen);
  document.querySelector("#tl-trial-close-btn")?.addEventListener("click", markTrialSeen);
  document.querySelector("#tl-trial-modal")?.addEventListener("click", (e) => {
    if (e.target === e.currentTarget) markTrialSeen();
  });

  // Celera Premium paywall modal
  const closePremium = () => closeModal("#tl-premium-modal");
  document.querySelector("#tl-premium-close-btn")?.addEventListener("click", closePremium);
  document.querySelector("#tl-premium-cancel-btn")?.addEventListener("click", closePremium);
  document.querySelector("#tl-premium-modal")?.addEventListener("click", (e) => {
    if (e.target === e.currentTarget) closePremium();
  });

  // Export help modal triggers
  document.querySelector("#tl-gate-help-btn")?.addEventListener("click", (e) => {
    trackTimelineEvent("button_click", { label: "help_gate" });
    openHelpModal(e.currentTarget as HTMLElement);
  });
  document.querySelector("#tl-drop-help-btn")?.addEventListener("click", (e) => {
    e.stopPropagation();
    trackTimelineEvent("button_click", { label: "help_dropzone" });
    openHelpModal(e.currentTarget as HTMLElement);
  });
  document.querySelector("#tl-empty-help-btn")?.addEventListener("click", (e) => {
    trackTimelineEvent("button_click", { label: "help_empty_stage" });
    openHelpModal(e.currentTarget as HTMLElement);
  });
  document.querySelector("#tl-help-close-btn")?.addEventListener("click", closeHelpModal);
  document.querySelector("#tl-help-done-btn")?.addEventListener("click", closeHelpModal);
  document.querySelector("#tl-export-help-modal")?.addEventListener("click", (e) => {
    if (e.target === e.currentTarget) closeHelpModal();
  });
  document.querySelector("#tl-help-choose-btn")?.addEventListener("click", () => {
    closeHelpModal();
    if (quota.signedIn) {
      openPicker();
    } else {
      window.location.assign("/login?next=%2Ftimeline%23studio");
    }
  });

  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      if (!document.querySelector("#tl-export-help-modal")?.hasAttribute("hidden")) closeHelpModal();
      if (!document.querySelector("#tl-trial-modal")?.hasAttribute("hidden")) markTrialSeen();
      if (!document.querySelector("#tl-premium-modal")?.hasAttribute("hidden")) closePremium();
    }
  });

  // Hero video controls
  const heroVideo = document.querySelector<HTMLVideoElement>("#tl-hero-video");
  const heroPlayBtn = document.querySelector<HTMLButtonElement>("#tl-hero-play-btn");
  heroPlayBtn?.addEventListener("click", () => {
    if (!heroVideo) return;
    if (heroVideo.paused) {
      heroVideo.play().catch(() => {});
      heroPlayBtn.textContent = "Pause";
      heroPlayBtn.setAttribute("aria-label", "Pause sample video");
    } else {
      heroVideo.pause();
      heroPlayBtn.textContent = "Play";
      heroPlayBtn.setAttribute("aria-label", "Play sample video");
    }
  });

  // Guide tabs (Android vs iPhone vs Old Takeout) for both on-page section & modal
  const wireTabGroup = (
    tabAttr: "data-guide-tab" | "data-help-tab",
    panelAttr: "data-guide-panel" | "data-help-panel",
  ) => {
    const tabs = Array.from(document.querySelectorAll<HTMLButtonElement>(`[${tabAttr}]`));
    tabs.forEach((btn, idx) => {
      btn.addEventListener("click", () => {
        const key = (btn.getAttribute(tabAttr) as GuideTabKey) || "android";
        activateTabGroup(tabAttr, panelAttr, key);
      });
      btn.addEventListener("keydown", (e) => {
        if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
        e.preventDefault();
        const nextIdx = e.key === "ArrowRight" ? (idx + 1) % tabs.length : (idx - 1 + tabs.length) % tabs.length;
        const nextBtn = tabs[nextIdx];
        const key = (nextBtn.getAttribute(tabAttr) as GuideTabKey) || "android";
        activateTabGroup(tabAttr, panelAttr, key);
        nextBtn.focus();
      });
    });
  };
  wireTabGroup("data-guide-tab", "data-guide-panel");
  wireTabGroup("data-help-tab", "data-help-panel");
  activateTabGroup("data-guide-tab", "data-guide-panel", detectTimelineGuidePlatform());

  document.querySelector("#tl-hero-cta")?.addEventListener("click", () => {
    trackTimelineEvent("button_click", { label: "hero_cta" });
  });
  document.querySelector("#tl-free-cta")?.addEventListener("click", () => {
    trackTimelineEvent("button_click", { label: "pricing_free_cta" });
  });

  window.addEventListener("pagehide", () => discardActiveExport());
}

initNav();
initInteractions();
syncAuthGateUi();
syncLoadedFileUi();
scheduleNavAccount("/timeline");
trackTimelineEvent("page_view", { page: "/timeline" });
void fetchTimelineQuota().then((q) => {
  quota = q;
  syncAuthGateUi();
  if (q.signedIn) updateQuotaUi();
});
