import { Muxer, ArrayBufferTarget } from "mp4-muxer";
import { enrichMilestoneNames, type ParsedTimelineModel, type TimelineFrameSample, type TravelMode } from "./parser.ts";

export type MapTheme = "dark-satellite" | "dark-atlas" | "vivid-satellite";

export interface RenderOptions {
  theme: MapTheme;
  width?: number;
  height?: number;
}

export interface ExportCallbacks {
  onStage?: (stage: string, pct: number) => void;
  onPreviewFrame?: (canvas: HTMLCanvasElement, frameIdx: number, totalFrames: number) => void;
  signal?: AbortSignal;
}

export interface ExportedVideoResult {
  blob: Blob;
  mimeType: string;
  filename: string;
  width: number;
  height: number;
  durationSec: number;
  sizeBytes: number;
  createdAtIso: string;
}

const MODE_COLORS: Record<TravelMode, string> = {
  MOTORCYCLE: "#FF2E7E",
  TRAIN: "#FB923C",
  FLIGHT: "#38BDF8",
  FERRY: "#FACC15",
  ROAD: "#FF2E7E",
};

function mercX(lon: number, worldSize: number): number {
  return ((lon + 180) / 360) * worldSize;
}

function mercY(lat: number, worldSize: number): number {
  const clamped = Math.max(-85.0511, Math.min(85.0511, lat));
  const rad = (clamped * Math.PI) / 180;
  return (0.5 - Math.log(Math.tan(Math.PI / 4 + rad / 2)) / (2 * Math.PI)) * worldSize;
}

function slippyZ(camZoom: number): number {
  return Math.min(8, Math.max(2, Math.round(camZoom + 1)));
}

function easeOutBack(t: number): number {
  const x = Math.max(0, Math.min(1, t));
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2;
}

export type TileBitmap = ImageBitmap | HTMLImageElement;

function closeTileBitmap(bmp: TileBitmap | null | undefined): void {
  if (bmp && typeof ImageBitmap !== "undefined" && bmp instanceof ImageBitmap) {
    try {
      bmp.close();
    } catch {
      // ignore already-closed bitmap
    }
  }
}

export class TileCache {
  private cache = new Map<string, TileBitmap | null>();
  private inflight = new Map<string, Promise<TileBitmap | null>>();
  private activeCount = 0;
  private queue: Array<() => void> = [];
  private maxEntries: number;

  constructor(maxEntries = 220) {
    this.maxEntries = maxEntries;
  }

  private runLimited<T>(fn: () => Promise<T>): Promise<T> {
    return new Promise((resolve, reject) => {
      const task = () => {
        this.activeCount += 1;
        fn()
          .then(resolve, reject)
          .finally(() => {
            this.activeCount -= 1;
            const next = this.queue.shift();
            if (next) next();
          });
      };
      if (this.activeCount < 8) task();
      else this.queue.push(task);
    });
  }

  private setCache(key: string, val: TileBitmap | null): void {
    if (this.cache.has(key)) {
      const prev = this.cache.get(key);
      if (prev !== val) closeTileBitmap(prev);
      this.cache.delete(key);
    }
    this.cache.set(key, val);
    while (this.cache.size > this.maxEntries) {
      const oldestKey = this.cache.keys().next().value;
      if (oldestKey === undefined) break;
      const oldestVal = this.cache.get(oldestKey);
      closeTileBitmap(oldestVal);
      this.cache.delete(oldestKey);
    }
  }

  getCached(key: string): TileBitmap | null | undefined {
    if (!this.cache.has(key)) return undefined;
    const val = this.cache.get(key);
    this.cache.delete(key);
    this.cache.set(key, val ?? null);
    return val;
  }

  hasCached(key: string): boolean {
    return this.cache.has(key);
  }

  clear(): void {
    for (const val of this.cache.values()) {
      closeTileBitmap(val);
    }
    this.cache.clear();
    this.inflight.clear();
    this.queue = [];
  }

  async load(
    kind: "sat" | "base" | "ref",
    z: number,
    tx: number,
    ty: number,
    signal?: AbortSignal,
  ): Promise<TileBitmap | null> {
    const key = `${kind}_${z}_${tx}_${ty}`;
    if (this.cache.has(key)) return this.getCached(key) ?? null;
    if (signal?.aborted) return null;
    const existing = this.inflight.get(key);
    if (existing) return existing;

    const url =
      kind === "sat"
        ? `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/${z}/${ty}/${tx}`
        : kind === "base"
          ? `https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/${z}/${ty}/${tx}`
          : `https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/${z}/${ty}/${tx}`;

    const fetchTileOnce = async (): Promise<{ bmp: TileBitmap | null; permanentMiss: boolean }> => {
      if (signal?.aborted) return { bmp: null, permanentMiss: false };
      if (typeof fetch !== "undefined" && typeof createImageBitmap === "function") {
        const ctrl = new AbortController();
        const timer = setTimeout(() => ctrl.abort(), 8000);
        const onAbort = () => ctrl.abort();
        signal?.addEventListener("abort", onAbort, { once: true });
        try {
          const res = await fetch(url, { mode: "cors", signal: ctrl.signal });
          if (!res.ok) {
            return { bmp: null, permanentMiss: res.status >= 400 && res.status < 500 };
          }
          const blob = await res.blob();
          const bmp = await createImageBitmap(blob);
          return { bmp, permanentMiss: false };
        } catch {
          return { bmp: null, permanentMiss: false };
        } finally {
          clearTimeout(timer);
          signal?.removeEventListener("abort", onAbort);
        }
      }

      return new Promise((resolve) => {
        const img = new Image();
        img.crossOrigin = "anonymous";
        let settled = false;
        const finish = (bmp: TileBitmap | null, permanentMiss: boolean) => {
          if (settled) return;
          settled = true;
          clearTimeout(timer);
          resolve({ bmp, permanentMiss });
        };
        const timer = setTimeout(() => finish(null, false), 8000);
        img.onload = () => finish(img, false);
        img.onerror = () => finish(null, false);
        img.src = url;
      });
    };

    const p = this.runLimited(async () => {
      let res = await fetchTileOnce();
      if (!res.bmp && !res.permanentMiss && !signal?.aborted) {
        res = await fetchTileOnce();
      }
      if (res.bmp) {
        this.setCache(key, res.bmp);
        return res.bmp;
      }
      if (res.permanentMiss) {
        this.setCache(key, null);
      }
      return null;
    }).finally(() => {
      this.inflight.delete(key);
    });

    this.inflight.set(key, p);
    return p;
  }
}

export function collectVisibleTileKeys(
  fr: TimelineFrameSample,
  w: number,
  h: number,
  theme: MapTheme,
): Array<{ kind: "sat" | "base" | "ref"; z: number; tx: number; ty: number }> {
  const z = slippyZ(fr.camZoom);
  const nTiles = 1 << z;
  const tileWorld = 256 * nTiles;
  const camWorld = 512 * 2 ** fr.camZoom;
  const scale = tileWorld / camWorld;
  const cx = w * 0.5;
  const cy = h * 0.5 + ((fr.padTop - fr.padBot) * (h / 1920)) * 0.5;
  const mx = mercX(fr.camLon, tileWorld);
  const my = mercY(fr.camLat, tileWorld);

  const minTx = Math.max(0, Math.floor((mx - cx * scale) / 256) - 1);
  const maxTx = Math.min(nTiles - 1, Math.floor((mx + (w - cx) * scale) / 256) + 1);
  const minTy = Math.max(0, Math.floor((my - cy * scale) / 256) - 1);
  const maxTy = Math.min(nTiles - 1, Math.floor((my + (h - cy) * scale) / 256) + 1);

  const baseKind: "sat" | "base" = theme === "dark-atlas" ? "base" : "sat";
  const list: Array<{ kind: "sat" | "base" | "ref"; z: number; tx: number; ty: number }> = [];
  for (let ty = minTy; ty <= maxTy; ty++) {
    for (let tx = minTx; tx <= maxTx; tx++) {
      list.push({ kind: baseKind, z, tx, ty });
      list.push({ kind: "ref", z, tx, ty });
    }
  }
  return list;
}

function drawRoundedRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number,
): void {
  const rr = Math.max(0, Math.min(r, w / 2, h / 2));
  ctx.beginPath();
  ctx.moveTo(x + rr, y);
  ctx.lineTo(x + w - rr, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + rr);
  ctx.lineTo(x + w, y + h - rr);
  ctx.quadraticCurveTo(x + w, y + h, x + w - rr, y + h);
  ctx.lineTo(x + rr, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - rr);
  ctx.lineTo(x, y + rr);
  ctx.quadraticCurveTo(x, y, x + rr, y);
  ctx.closePath();
}

function drawCeleraLogo(
  ctx: CanvasRenderingContext2D,
  cx: number,
  cy: number,
  size: number,
): void {
  ctx.save();
  ctx.translate(cx - size / 2, cy - size / 2);
  ctx.scale(size / 100, size / 100);

  const grad = ctx.createLinearGradient(8, 50, 87, 50);
  grad.addColorStop(0, "#00D4FF");
  grad.addColorStop(1, "#F0F5FF");
  ctx.fillStyle = grad;

  const outer: Array<[number, number]> = [
    [8, 50], [31, 12], [76, 12], [87, 25], [77.5, 39], [63, 39], [72.5, 24], [38, 24],
    [23, 50], [38, 76], [72.5, 76], [63, 61], [77.5, 61], [87, 75], [76, 88], [31, 88],
  ];
  ctx.beginPath();
  ctx.moveTo(outer[0][0], outer[0][1]);
  for (let i = 1; i < outer.length; i++) ctx.lineTo(outer[i][0], outer[i][1]);
  ctx.closePath();
  ctx.fill();

  const inner: Array<[number, number]> = [
    [33, 50], [47, 29], [59, 29], [45, 50], [59, 71], [47, 71],
  ];
  ctx.beginPath();
  ctx.moveTo(inner[0][0], inner[0][1]);
  for (let i = 1; i < inner.length; i++) ctx.lineTo(inner[i][0], inner[i][1]);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

function drawCeleraOutro(
  ctx: CanvasRenderingContext2D,
  w: number,
  h: number,
  s: number,
  localT: number,
  outroDurationSec: number,
): void {
  const easeOut = (t: number) => 1 - (1 - Math.max(0, Math.min(1, t))) ** 3;
  const scrimP = easeOut(localT / 0.45);
  const badgeP = easeOut((localT - 0.08) / 0.42);
  const textP = easeOut((localT - 0.18) / 0.42);
  const pillP = easeOut((localT - 0.28) / 0.42);
  const tailFade =
    localT > outroDurationSec - 0.25
      ? Math.max(0, Math.min(1, (localT - (outroDurationSec - 0.25)) / 0.25))
      : 0;

  ctx.save();

  // 1. Obsidian scrim softly revealing the finished route map underneath
  ctx.fillStyle = `rgba(9, 9, 11, ${(0.92 * scrimP).toFixed(3)})`;
  ctx.fillRect(0, 0, w, h);

  // 2. Subtle centered cyan ambient glow behind badge
  const cx = w * 0.5;
  const badgeCy = 800 * s;
  const glow = ctx.createRadialGradient(cx, badgeCy, 10 * s, cx, badgeCy, 260 * s);
  glow.addColorStop(0, `rgba(0, 212, 255, ${(0.14 * badgeP).toFixed(3)})`);
  glow.addColorStop(1, "rgba(0, 212, 255, 0)");
  ctx.fillStyle = glow;
  ctx.fillRect(0, badgeCy - 280 * s, w, 560 * s);

  // 3. Hardware Obsidian badge with Celera mark
  const badgeSize = 156 * s;
  const badgeScale = 0.94 + 0.06 * badgeP;
  const badgeYOffset = (1 - badgeP) * 22 * s;
  ctx.save();
  ctx.globalAlpha = badgeP;
  ctx.translate(cx, badgeCy + badgeYOffset);
  ctx.scale(badgeScale, badgeScale);
  drawRoundedRect(ctx, -badgeSize / 2, -badgeSize / 2, badgeSize, badgeSize, 34 * s);
  ctx.fillStyle = "#141418";
  ctx.fill();
  ctx.strokeStyle = "rgba(255, 255, 255, 0.16)";
  ctx.lineWidth = 2 * s;
  ctx.stroke();

  // Specular top edge
  ctx.strokeStyle = "rgba(255, 255, 255, 0.22)";
  ctx.lineWidth = 1.5 * s;
  ctx.beginPath();
  ctx.moveTo(-badgeSize / 2 + 28 * s, -badgeSize / 2 + 1.5 * s);
  ctx.lineTo(badgeSize / 2 - 28 * s, -badgeSize / 2 + 1.5 * s);
  ctx.stroke();

  drawCeleraLogo(ctx, 0, 0, 92 * s);
  ctx.restore();

  // 4. Staggered brand typography inside 9:16 safe zone
  ctx.save();
  ctx.globalAlpha = textP;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  const tyShift = (1 - textP) * 16 * s;

  ctx.font = `600 ${Math.round(24 * s)}px "JetBrains Mono", monospace`;
  ctx.fillStyle = "#94A3B8";
  ctx.fillText("CREATED BY", cx, 944 * s + tyShift);

  ctx.font = `700 ${Math.round(68 * s)}px "Space Grotesk", sans-serif`;
  ctx.fillStyle = "#F4F4F6";
  ctx.fillText("Celera Studio", cx, 1012 * s + tyShift);

  ctx.font = `500 ${Math.round(30 * s)}px "DM Sans", sans-serif`;
  ctx.fillStyle = "#A1A1AA";
  ctx.fillText("Timeline Reel", cx, 1072 * s + tyShift);

  // Thin horizontal cyan accent rule expanding from center
  const ruleW = 140 * s * textP;
  ctx.fillStyle = "rgba(0, 212, 255, 0.55)";
  ctx.fillRect(cx - ruleW / 2, 1114 * s + tyShift, ruleW, 2 * s);
  ctx.restore();

  // 5. Compact domain pill
  ctx.save();
  ctx.globalAlpha = pillP;
  const pillYShift = (1 - pillP) * 12 * s;
  ctx.font = `600 ${Math.round(26 * s)}px "JetBrains Mono", monospace`;
  const urlText = "account.celera.cc/timeline";
  const tw = ctx.measureText(urlText).width;
  const pw = tw + 48 * s;
  const ph = 54 * s;
  const px = cx - pw / 2;
  const py = 1146 * s + pillYShift;
  drawRoundedRect(ctx, px, py, pw, ph, ph / 2);
  ctx.fillStyle = "#141418";
  ctx.fill();
  ctx.strokeStyle = "rgba(0, 212, 255, 0.3)";
  ctx.lineWidth = 1.5 * s;
  ctx.stroke();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillStyle = "#00D4FF";
  ctx.fillText(urlText, cx, py + ph / 2 + 1 * s);
  ctx.restore();

  // 6. Clean tail fade to canvas ground for seamless reel loop
  if (tailFade > 0) {
    ctx.fillStyle = `rgba(9, 9, 11, ${tailFade.toFixed(3)})`;
    ctx.fillRect(0, 0, w, h);
  }

  ctx.restore();
}

interface PrecomputedPath {
  mxNorm: Float64Array;
  myNorm: Float64Array;
  sxBuf: Float32Array;
  syBuf: Float32Array;
}

const precomputedPathCache = new WeakMap<ParsedTimelineModel, PrecomputedPath>();

function getPrecomputedPath(model: ParsedTimelineModel): PrecomputedPath {
  const cached = precomputedPathCache.get(model);
  if (cached) return cached;
  const len = model.path.length;
  const mxNorm = new Float64Array(len);
  const myNorm = new Float64Array(len);
  for (let i = 0; i < len; i++) {
    mxNorm[i] = mercX(model.path[i].lon, 1);
    myNorm[i] = mercY(model.path[i].lat, 1);
  }
  const entry: PrecomputedPath = {
    mxNorm,
    myNorm,
    sxBuf: new Float32Array(len),
    syBuf: new Float32Array(len),
  };
  precomputedPathCache.set(model, entry);
  return entry;
}

export function drawTimelineFrame(
  ctx: CanvasRenderingContext2D,
  model: ParsedTimelineModel,
  fIdx: number,
  tiles: TileCache,
  opts: RenderOptions,
): void {
  const w = opts.width ?? 1080;
  const h = opts.height ?? 1920;
  const s = w / 1080;
  const fr = model.frames[Math.min(model.frames.length - 1, Math.max(0, fIdx))];

  ctx.save();
  ctx.fillStyle = "#0A0F18";
  ctx.fillRect(0, 0, w, h);

  // 1. Draw Web Mercator tiles
  const z = slippyZ(fr.camZoom);
  const nTiles = 1 << z;
  const tileWorld = 256 * nTiles;
  const camWorld = 512 * 2 ** fr.camZoom;
  const scale = tileWorld / camWorld;
  const screenPerTilePx = 1 / scale;
  const cx = w * 0.5;
  const cy = h * 0.5 + (fr.padTop - fr.padBot) * s * 0.5;
  const mx = mercX(fr.camLon, tileWorld);
  const my = mercY(fr.camLat, tileWorld);

  const minTx = Math.max(0, Math.floor((mx - cx * scale) / 256));
  const maxTx = Math.min(nTiles - 1, Math.floor((mx + (w - cx) * scale) / 256));
  const minTy = Math.max(0, Math.floor((my - cy * scale) / 256));
  const maxTy = Math.min(nTiles - 1, Math.floor((my + (h - cy) * scale) / 256));

  const baseKind: "sat" | "base" = opts.theme === "dark-atlas" ? "base" : "sat";
  const tileDrawSize = 256 * screenPerTilePx + 0.75;

  for (let ty = minTy; ty <= maxTy; ty++) {
    for (let tx = minTx; tx <= maxTx; tx++) {
      const img = tiles.getCached(`${baseKind}_${z}_${tx}_${ty}`);
      if (img) {
        const dx = cx + (tx * 256 - mx) * screenPerTilePx;
        const dy = cy + (ty * 256 - my) * screenPerTilePx;
        ctx.drawImage(img, dx, dy, tileDrawSize, tileDrawSize);
      }
    }
  }

  if (opts.theme === "dark-satellite") {
    ctx.fillStyle = "rgba(6, 10, 18, 0.44)";
    ctx.fillRect(0, 0, w, h);
  } else if (opts.theme === "vivid-satellite") {
    ctx.fillStyle = "rgba(6, 10, 18, 0.16)";
    ctx.fillRect(0, 0, w, h);
  }

  ctx.globalAlpha = opts.theme === "dark-atlas" ? 0.85 : 0.72;
  for (let ty = minTy; ty <= maxTy; ty++) {
    for (let tx = minTx; tx <= maxTx; tx++) {
      const refImg = tiles.getCached(`ref_${z}_${tx}_${ty}`);
      if (refImg) {
        const dx = cx + (tx * 256 - mx) * screenPerTilePx;
        const dy = cy + (ty * 256 - my) * screenPerTilePx;
        ctx.drawImage(refImg, dx, dy, tileDrawSize, tileDrawSize);
      }
    }
  }
  ctx.globalAlpha = 1;

  // Subtle top/bottom vignette
  const topGrad = ctx.createLinearGradient(0, 0, 0, 260 * s);
  topGrad.addColorStop(0, "rgba(6, 9, 15, 0.55)");
  topGrad.addColorStop(1, "rgba(6, 9, 15, 0)");
  ctx.fillStyle = topGrad;
  ctx.fillRect(0, 0, w, 260 * s);

  const botGrad = ctx.createLinearGradient(0, h - 720 * s, 0, h);
  botGrad.addColorStop(0, "rgba(6, 9, 15, 0)");
  botGrad.addColorStop(0.45, "rgba(6, 9, 15, 0.55)");
  botGrad.addColorStop(1, "rgba(6, 9, 15, 0.88)");
  ctx.fillStyle = botGrad;
  ctx.fillRect(0, h - 720 * s, w, 720 * s);

  // 2. Project path vertices using precomputed normalized Mercator + reusable buffers
  const worldCam = 512 * 2 ** fr.camZoom * s;
  const mxCam = mercX(fr.camLon, worldCam);
  const myCam = mercY(fr.camLat, worldCam);
  const endIdx = Math.min(model.path.length - 1, fIdx === 0 ? Math.max(8, fr.pathIdx) : fr.pathIdx);

  const pre = getPrecomputedPath(model);
  const sxArr = pre.sxBuf;
  const syArr = pre.syBuf;
  for (let i = 0; i <= endIdx; i++) {
    sxArr[i] = pre.mxNorm[i] * worldCam - mxCam + cx;
    syArr[i] = pre.myNorm[i] * worldCam - myCam + cy;
  }

  const drawPass = (isGlow: boolean) => {
    ctx.save();
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    if (isGlow) {
      ctx.globalCompositeOperation = "lighter";
      ctx.lineWidth = (7.5 + fr.finaleBoost * 2.5) * s;
      ctx.globalAlpha = 0.22 + fr.finaleBoost * 0.14;
    } else {
      ctx.globalCompositeOperation = "source-over";
      ctx.lineWidth = (2.4 + fr.finaleBoost * 0.6) * s;
      ctx.globalAlpha = 0.76 + fr.finaleBoost * 0.2;
    }

    let curMode = model.path[0].mode;
    let lastX = sxArr[0];
    let lastY = syArr[0];
    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
    for (let i = 1; i <= endIdx; i++) {
      const m = model.path[i].mode;
      const sx = sxArr[i];
      const sy = syArr[i];
      if (m !== curMode) {
        ctx.strokeStyle = MODE_COLORS[curMode];
        ctx.setLineDash(curMode === "FLIGHT" && !isGlow ? [7 * s, 6 * s] : []);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(sxArr[i - 1], syArr[i - 1]);
        curMode = m;
        ctx.lineTo(sx, sy);
        lastX = sx;
        lastY = sy;
      } else if (i === endIdx || Math.abs(sx - lastX) + Math.abs(sy - lastY) >= 1.2) {
        ctx.lineTo(sx, sy);
        lastX = sx;
        lastY = sy;
      }
    }
    ctx.strokeStyle = MODE_COLORS[curMode];
    ctx.setLineDash(curMode === "FLIGHT" && !isGlow ? [7 * s, 6 * s] : []);
    ctx.stroke();
    ctx.restore();
  };

  if (endIdx >= 1) {
    drawPass(true);
    drawPass(false);
  }

  // 3. Active comet tail + pulsing beacon
  if (fr.showBeacon && endIdx >= 1) {
    const tailStart = Math.max(0, endIdx - 90);
    const tailLen = Math.max(1, endIdx - tailStart);
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    ctx.lineCap = "round";
    for (let i = tailStart + 1; i <= endIdx; i++) {
      const t = (i - tailStart) / tailLen;
      ctx.strokeStyle = MODE_COLORS[model.path[i].mode];
      ctx.globalAlpha = 0.15 + 0.75 * t * t;
      ctx.lineWidth = (2.5 + 4.8 * t) * s;
      ctx.beginPath();
      ctx.moveTo(sxArr[i - 1], syArr[i - 1]);
      ctx.lineTo(sxArr[i], syArr[i]);
      ctx.stroke();
    }

    const bx = sxArr[endIdx];
    const by = syArr[endIdx];
    const headColor = MODE_COLORS[model.path[endIdx].mode];
    const pulse = 1 + 0.18 * Math.sin((fIdx / model.fps) * Math.PI * 3);
    const halo = ctx.createRadialGradient(bx, by, 2 * s, bx, by, 28 * pulse * s);
    halo.addColorStop(0, headColor);
    halo.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = halo;
    ctx.globalAlpha = 0.85;
    ctx.beginPath();
    ctx.arc(bx, by, 28 * pulse * s, 0, Math.PI * 2);
    ctx.fill();

    ctx.globalCompositeOperation = "source-over";
    ctx.globalAlpha = 1;
    ctx.fillStyle = headColor;
    ctx.beginPath();
    ctx.arc(bx, by, 9 * s, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.beginPath();
    ctx.arc(bx, by, 4.5 * s, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  // 4. Milestone pins, smart non-colliding outward fan-out pills, leader lines & active stop spotlights
  ctx.save();
  const activeSpotlights: Array<{
    m: ParsedTimelineModel["milestones"][number];
    px: number;
    py: number;
    age: number;
  }> = [];
  const settledMilestones: Array<{
    m: ParsedTimelineModel["milestones"][number];
    px: number;
    py: number;
    age: number;
  }> = [];
  const drawnBoxes: Array<[number, number, number, number]> = [];
  const spotlightBoxes: Array<[number, number, number, number]> = [];

  for (let mi = 0; mi < model.milestones.length; mi++) {
    const m = model.milestones[mi];
    if (fIdx < m.hitFrame) continue;
    const age = fIdx - m.hitFrame;
    const px = mercX(m.lon, worldCam) - mxCam + cx;
    const py = mercY(m.lat, worldCam) - myCam + cy;
    if (px < -80 * s || px > w + 80 * s || py < 80 * s || py > h - 360 * s) continue;

    const nextHit = mi + 1 < model.milestones.length ? model.milestones[mi + 1].hitFrame : Infinity;
    const spotlightWindow = Math.min((m.dwellFrames || 10) + 16, Math.max(4, nextHit - m.hitFrame - 1));
    if (age <= spotlightWindow && fIdx <= model.journeyFrames) {
      activeSpotlights.push({ m, px, py, age });
      continue;
    }
    settledMilestones.push({ m, px, py, age });
  }

  // Reserve spotlight card bounding boxes so settled pills never overlap them
  for (const sp of activeSpotlights) {
    const { m, px, py } = sp;
    const title = m.name.toUpperCase();
    const modeLbl = m.mode === "FERRY" ? "SHIP" : m.mode === "MOTORCYCLE" ? "MOTO" : m.mode;
    const sub = `${m.region || "STOP"} · ${modeLbl}`;
    ctx.font = `800 ${Math.round(38 * s)}px "Space Grotesk", "DM Sans", system-ui, sans-serif`;
    const titleW = ctx.measureText(title).width;
    ctx.font = `700 ${Math.round(18 * s)}px "JetBrains Mono", monospace`;
    const subW = ctx.measureText(sub).width;
    const cw = Math.max(titleW, subW) + 44 * s;
    const ch = 84 * s;
    const cardX = Math.max(24 * s, Math.min(w - cw - 24 * s, px - cw / 2));
    const aboveY = py - ch - 26 * s;
    const cardY = aboveY < 110 * s ? Math.min(1220 * s, py + 26 * s) : Math.min(h - 620 * s, aboveY);
    spotlightBoxes.push([cardX - 6 * s, cardY - 6 * s, cardX + cw + 6 * s, cardY + ch + 12 * s]);
  }

  // Pass A1: Always draw pin dots for all reached settled milestones
  for (const item of settledMilestones) {
    const { m, px, py, age } = item;
    ctx.globalAlpha = Math.min(1, (age + 1) / 6);
    ctx.fillStyle = m.color;
    ctx.beginPath();
    ctx.arc(px, py, 6 * s, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#06090F";
    ctx.lineWidth = 2.2 * s;
    ctx.stroke();
  }

  // Pass A2: Priority-sorted smart outward fan-out pill placement with leader lines
  const isOverview = fr.camZoom < 5.6 || fIdx > model.journeyFrames;
  const fontPx = Math.round((isOverview ? 17 : 21) * s);
  const ph = (isOverview ? 28 : 34) * s;
  const dotPad = (isOverview ? 11 : 13) * s;
  const padX = (isOverview ? 20 : 24) * s;

  const sortedForLabels = [...settledMilestones].sort(
    (a, b) => (b.m.priority ?? 0) - (a.m.priority ?? 0) || a.m.hitFrame - b.m.hitFrame,
  );
  const dys = [0, -24, 24, -48, 48, -72, 72, -96, 96].map((v) => v * s);
  const dists = [14, 42, 74, 112, 154].map((v) => v * s);

  ctx.font = `700 ${fontPx}px "Space Grotesk", "DM Sans", system-ui, sans-serif`;
  ctx.textBaseline = "middle";

  for (const item of sortedForLabels) {
    const { m, px, py, age } = item;
    const pillAlpha = Math.min(1, (age + 1) / 6);
    const label = m.name.toUpperCase();
    const tw = ctx.measureText(label).width;
    const pw = tw + padX + dotPad;

    const preferLeft = Boolean(m.preferLeft);
    const sides = preferLeft ? [-1, 1] : [1, -1];
    const cands: Array<{ score: number; lx: number; ly: number }> = [];
    for (const dy of dys) {
      for (const sd of sides) {
        for (const dist of dists) {
          const lx = sd > 0 ? px + dist : px - dist - pw;
          const ly = py + dy - ph * 0.5;
          const wrongSidePenalty = (sd < 0) === preferLeft ? 0 : 85 * s;
          const score = Math.abs(dy) * 1.05 + dist * 0.38 + wrongSidePenalty;
          cands.push({ score, lx, ly });
        }
      }
    }
    cands.sort((a, b) => a.score - b.score);

    let chosen: { lx: number; ly: number } | null = null;
    for (const cand of cands) {
      const { lx, ly } = cand;
      if (lx < 14 * s || lx + pw > w - 14 * s || ly < 92 * s || ly + ph > 1335 * s) continue;
      const hitBox = drawnBoxes.some(
        ([bx0, by0, bx1, by1]) => !(lx + pw + 4 * s < bx0 || lx > bx1 + 4 * s || ly + ph + 4 * s < by0 || ly > by1 + 4 * s),
      );
      if (hitBox) continue;
      const hitSpot = spotlightBoxes.some(
        ([sx0, sy0, sx1, sy1]) => !(lx + pw < sx0 || lx > sx1 || ly + ph < sy0 || ly > sy1),
      );
      if (hitSpot) continue;
      const hitPin = settledMilestones.some(
        (q) =>
          q.m.name !== m.name &&
          q.px >= lx - 4 * s &&
          q.px <= lx + pw + 4 * s &&
          q.py >= ly - 4 * s &&
          q.py <= ly + ph + 4 * s,
      );
      if (hitPin) continue;
      chosen = { lx, ly };
      break;
    }
    if (!chosen) continue;

    const { lx, ly } = chosen;
    drawnBoxes.push([lx, ly, lx + pw, ly + ph]);

    // Draw crisp leader line when pill is fanned out away from its pin
    const edgeX = lx > px ? lx : lx + pw;
    const horizDist = Math.abs(edgeX - px);
    const vertDist = Math.abs(ly + ph / 2 - py);
    if (horizDist > 18 * s || vertDist > 16 * s) {
      ctx.save();
      ctx.globalAlpha = 0.55 * pillAlpha;
      ctx.strokeStyle = m.color;
      ctx.lineWidth = 1.5 * s;
      ctx.beginPath();
      ctx.moveTo(px, py);
      ctx.lineTo(edgeX, ly + ph / 2);
      ctx.stroke();
      ctx.restore();
    }

    ctx.globalAlpha = pillAlpha;
    ctx.fillStyle = "rgba(6, 9, 15, 0.90)";
    drawRoundedRect(ctx, lx, ly, pw, ph, (isOverview ? 7 : 9) * s);
    ctx.fill();
    ctx.strokeStyle = "rgba(248, 250, 252, 0.24)";
    ctx.lineWidth = 1.5 * s;
    ctx.stroke();

    ctx.fillStyle = m.color;
    ctx.beginPath();
    ctx.arc(lx + (isOverview ? 11 : 14) * s, ly + ph / 2, (isOverview ? 3.8 : 4.5) * s, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#F8FAFC";
    ctx.fillText(label, lx + (isOverview ? 11 : 14) * s + dotPad, ly + ph / 2 + 0.5 * s);
  }

  // Pass B: Active Stop Spotlight Card & double shockwave rings (flips below pin near top edge)
  for (const sp of activeSpotlights) {
    const { m, px, py, age } = sp;
    const totalWin = (m.dwellFrames || 10) + 18;

    if (age <= 24) {
      const u1 = age / 24;
      ctx.strokeStyle = m.color;
      ctx.globalAlpha = (1 - u1) * 0.9;
      ctx.lineWidth = 3 * s;
      ctx.beginPath();
      ctx.arc(px, py, (8 + u1 * 56) * s, 0, Math.PI * 2);
      ctx.stroke();
    }
    if (age >= 5 && age <= 29) {
      const u2 = (age - 5) / 24;
      ctx.strokeStyle = "#FFFFFF";
      ctx.globalAlpha = (1 - u2) * 0.72;
      ctx.lineWidth = 2.2 * s;
      ctx.beginPath();
      ctx.arc(px, py, (6 + u2 * 40) * s, 0, Math.PI * 2);
      ctx.stroke();
    }

    const halo = ctx.createRadialGradient(px, py, 2 * s, px, py, 36 * s);
    halo.addColorStop(0, m.color);
    halo.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = halo;
    ctx.globalAlpha = 0.7;
    ctx.beginPath();
    ctx.arc(px, py, 36 * s, 0, Math.PI * 2);
    ctx.fill();

    ctx.globalAlpha = 1;
    ctx.fillStyle = m.color;
    ctx.beginPath();
    ctx.arc(px, py, 10 * s, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.beginPath();
    ctx.arc(px, py, 5 * s, 0, Math.PI * 2);
    ctx.fill();

    const popScale = age < 8 ? 0.72 + 0.28 * easeOutBack(age / 8) : 1;
    const cardAlpha = age > totalWin - 10 ? Math.max(0, (totalWin - age) / 10) : Math.min(1, (age + 1) / 4);

    const title = m.name.toUpperCase();
    const modeLbl = m.mode === "FERRY" ? "SHIP" : m.mode === "MOTORCYCLE" ? "MOTO" : m.mode;
    const sub = `${m.region || "STOP"} · ${modeLbl}`;

    ctx.font = `800 ${Math.round(38 * s)}px "Space Grotesk", "DM Sans", system-ui, sans-serif`;
    const titleW = ctx.measureText(title).width;
    ctx.font = `700 ${Math.round(18 * s)}px "JetBrains Mono", monospace`;
    const subW = ctx.measureText(sub).width;

    const cw = Math.max(titleW, subW) + 44 * s;
    const ch = 84 * s;
    const cardX = Math.max(24 * s, Math.min(w - cw - 24 * s, px - cw / 2));
    const aboveY = py - ch - 26 * s;
    const placedBelow = aboveY < 110 * s;
    const cardY = placedBelow ? Math.min(1220 * s, py + 26 * s) : Math.min(h - 620 * s, aboveY);

    ctx.save();
    ctx.globalAlpha = cardAlpha;
    ctx.translate(cardX + cw / 2, placedBelow ? cardY : cardY + ch);
    ctx.scale(popScale, popScale);
    ctx.translate(-(cardX + cw / 2), -(placedBelow ? cardY : cardY + ch));

    ctx.fillStyle = "rgba(6, 9, 15, 0.94)";
    drawRoundedRect(ctx, cardX, cardY, cw, ch, 14 * s);
    ctx.fill();

    ctx.save();
    ctx.globalAlpha = 0.22 * cardAlpha;
    ctx.strokeStyle = m.color;
    ctx.lineWidth = 6 * s;
    ctx.stroke();
    ctx.restore();

    ctx.strokeStyle = m.color;
    ctx.lineWidth = 2.2 * s;
    ctx.stroke();

    // Pointer stem toward pin
    const tipX = Math.max(cardX + 20 * s, Math.min(cardX + cw - 20 * s, px));
    ctx.fillStyle = "rgba(6, 9, 15, 0.94)";
    ctx.beginPath();
    if (placedBelow) {
      ctx.moveTo(tipX - 9 * s, cardY + 1 * s);
      ctx.lineTo(tipX + 9 * s, cardY + 1 * s);
      ctx.lineTo(tipX, cardY - 11 * s);
    } else {
      ctx.moveTo(tipX - 9 * s, cardY + ch - 1 * s);
      ctx.lineTo(tipX + 9 * s, cardY + ch - 1 * s);
      ctx.lineTo(tipX, cardY + ch + 11 * s);
    }
    ctx.closePath();
    ctx.fill();

    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.font = `700 ${Math.round(18 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = m.color;
    ctx.fillText(sub, cardX + 22 * s, cardY + 25 * s);

    ctx.font = `800 ${Math.round(38 * s)}px "Space Grotesk", "DM Sans", system-ui, sans-serif`;
    ctx.fillStyle = "#F8FAFC";
    ctx.fillText(title, cardX + 22 * s, cardY + 58 * s);
    ctx.restore();
  }
  ctx.restore();

  // 5. Discreet attribution pill
  ctx.save();
  ctx.font = `500 ${Math.round(16 * s)}px "DM Sans", system-ui, sans-serif`;
  const attrText = "Esri, Maxar, Earthstar Geographics";
  const aw = ctx.measureText(attrText).width + 22 * s;
  ctx.fillStyle = "rgba(10, 15, 24, 0.72)";
  drawRoundedRect(ctx, 48 * s, 56 * s, aw, 30 * s, 8 * s);
  ctx.fill();
  ctx.fillStyle = "#CBD5E1";
  ctx.textBaseline = "middle";
  ctx.fillText(attrText, 59 * s, 71 * s);
  ctx.restore();

  // 6. Lower-third overlays (never block the map view!)
  const tSec = fIdx / model.fps;
  const finaleStartSec = (model.journeyFrames + Math.round(model.outroStartFrame * 0.08)) / model.fps;
  const outroStartSec = model.outroStartFrame / model.fps;

  if (tSec < 2.0) {
    const fadeOut = tSec > 1.65 ? Math.max(0, 1 - (tSec - 1.65) / 0.35) : 1;
    ctx.save();
    ctx.globalAlpha = fadeOut;
    ctx.fillStyle = "rgba(10, 15, 24, 0.84)";
    drawRoundedRect(ctx, 64 * s, 1365 * s, 830 * s, 185 * s, 22 * s);
    ctx.fill();
    ctx.strokeStyle = "rgba(248, 250, 252, 0.16)";
    ctx.lineWidth = 1.5 * s;
    ctx.stroke();

    ctx.font = `700 ${Math.round(28 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = "#38BDF8";
    ctx.fillText("GOOGLE MAPS TIMELINE", 92 * s, 1412 * s);

    ctx.font = `800 ${Math.round(54 * s)}px "Space Grotesk", sans-serif`;
    ctx.fillStyle = "#F8FAFC";
    ctx.fillText(model.title.toUpperCase().slice(0, 24), 92 * s, 1474 * s);

    ctx.font = `700 ${Math.round(26 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = "#FF2E7E";
    ctx.fillText(
      `${model.stats.minDate.slice(0, 7)} – ${model.stats.maxDate.slice(0, 7)} · ${model.stats.activeDays} DAYS`,
      92 * s,
      1522 * s,
    );
    ctx.restore();
  } else if (fIdx <= model.journeyFrames + 12) {
    const fadeIn = Math.min(1, (tSec - 2.0) / 0.3);
    const fadeOut = fIdx > model.journeyFrames - 8 ? Math.max(0, 1 - (fIdx - (model.journeyFrames - 8)) / 20) : 1;
    ctx.save();
    ctx.globalAlpha = fadeIn * fadeOut;

    if (fr.banner) {
      ctx.fillStyle = "rgba(10, 15, 24, 0.86)";
      drawRoundedRect(ctx, 64 * s, 1348 * s, 520 * s, 48 * s, 14 * s);
      ctx.fill();
      ctx.fillStyle = MODE_COLORS[fr.mode];
      ctx.fillRect(64 * s, 1348 * s, 6 * s, 48 * s);
      ctx.font = `700 ${Math.round(26 * s)}px "JetBrains Mono", monospace`;
      ctx.fillStyle = "#F8FAFC";
      ctx.fillText(fr.banner, 86 * s, 1380 * s);
    }

    ctx.fillStyle = "rgba(10, 15, 24, 0.82)";
    drawRoundedRect(ctx, 64 * s, 1412 * s, 830 * s, 142 * s, 20 * s);
    ctx.fill();
    ctx.strokeStyle = "rgba(248, 250, 252, 0.16)";
    ctx.lineWidth = 1.5 * s;
    ctx.stroke();

    ctx.font = `700 ${Math.round(36 * s)}px "Space Grotesk", sans-serif`;
    ctx.fillStyle = "#F8FAFC";
    ctx.fillText(`${fr.monthLabel} · ${fr.dateStr}`, 90 * s, 1466 * s);

    ctx.font = `700 ${Math.round(36 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = MODE_COLORS[fr.mode];
    ctx.textAlign = "right";
    ctx.fillText(`${fr.cumKm.toLocaleString("en-US")} km`, 868 * s, 1466 * s);

    ctx.textAlign = "left";
    ctx.font = `700 ${Math.round(26 * s)}px "DM Sans", sans-serif`;
    ctx.fillStyle = "#CBD5E1";
    ctx.fillText(fr.cityLabel.slice(0, 32), 90 * s, 1522 * s);

    ctx.textAlign = "right";
    ctx.font = `700 ${Math.round(26 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = "#F8FAFC";
    ctx.fillText(fr.mode === "MOTORCYCLE" ? "MOTO" : fr.mode, 868 * s, 1522 * s);
    ctx.restore();
  } else if (tSec >= finaleStartSec - 0.15 && fIdx < model.outroStartFrame) {
    const localT = Math.max(0, tSec - finaleStartSec);
    const fadeIn = Math.min(1, localT / 0.4);
    const fadeOut =
      tSec > outroStartSec - 0.3
        ? Math.max(0, (outroStartSec - tSec) / 0.3)
        : 1;
    const alpha = fadeIn * fadeOut;
    const countP = Math.min(1, localT / 0.9);
    const easedP = 1 - (1 - countP) ** 3;
    const shownKm = Math.round(model.stats.totalKm * easedP);

    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.fillStyle = "rgba(10, 15, 24, 0.88)";
    drawRoundedRect(ctx, 64 * s, 1355 * s, 830 * s, 260 * s, 22 * s);
    ctx.fill();
    ctx.strokeStyle = "rgba(248, 250, 252, 0.16)";
    ctx.lineWidth = 1.5 * s;
    ctx.stroke();

    ctx.font = `700 ${Math.round(26 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = "#38BDF8";
    ctx.fillText("TIMELINE WRAPPED", 90 * s, 1402 * s);

    ctx.textAlign = "right";
    ctx.font = `700 ${Math.round(26 * s)}px "DM Sans", sans-serif`;
    ctx.fillStyle = "#94A3B8";
    ctx.fillText(model.stats.routeHeadline.slice(0, 26), 868 * s, 1402 * s);

    ctx.textAlign = "left";
    ctx.font = `800 ${Math.round(64 * s)}px "Space Grotesk", sans-serif`;
    ctx.fillStyle = "#F8FAFC";
    ctx.fillText(`${shownKm.toLocaleString("en-US")} km`, 90 * s, 1474 * s);

    ctx.textAlign = "right";
    ctx.font = `700 ${Math.round(26 * s)}px "JetBrains Mono", monospace`;
    ctx.fillStyle = "#FACC15";
    ctx.fillText(`${model.stats.tripsCount} TRIPS · ${model.stats.activeDays} DAYS`, 868 * s, 1472 * s);

    const tilesData = [
      { val: `${model.stats.trainKm.toLocaleString("en-US")} km`, lbl: "TRAIN", color: "#FB923C" },
      { val: `${model.stats.motoKm.toLocaleString("en-US")} km`, lbl: "MOTO", color: "#FF2E7E" },
      {
        val: `${model.stats.flightKm.toLocaleString("en-US")} km`,
        lbl: `${model.stats.flightCount} ${model.stats.flightCount === 1 ? "FLIGHT" : "FLIGHTS"}`,
        color: "#38BDF8",
      },
    ];
    ctx.textAlign = "left";
    tilesData.forEach((td, i) => {
      const tx = (90 + i * 264) * s;
      const ty = 1506 * s;
      ctx.fillStyle = "rgba(248, 250, 252, 0.05)";
      drawRoundedRect(ctx, tx, ty, 248 * s, 86 * s, 14 * s);
      ctx.fill();
      ctx.fillStyle = td.color;
      ctx.fillRect(tx, ty, 5 * s, 86 * s);

      ctx.font = `700 ${Math.round(28 * s)}px "JetBrains Mono", monospace`;
      ctx.fillStyle = "#F8FAFC";
      ctx.fillText(td.val, tx + 16 * s, ty + 38 * s);

      ctx.font = `700 ${Math.round(24 * s)}px "DM Sans", sans-serif`;
      ctx.fillStyle = "#94A3B8";
      ctx.fillText(td.lbl, tx + 16 * s, ty + 70 * s);
    });
    ctx.restore();
  }

  if (fIdx >= model.outroStartFrame) {
    const outroLocalT = (fIdx - model.outroStartFrame) / model.fps;
    drawCeleraOutro(ctx, w, h, s, outroLocalT, model.outroFrames / model.fps);
  }

  ctx.restore();
}

async function prefetchFrameRange(
  model: ParsedTimelineModel,
  startF: number,
  endF: number,
  w: number,
  h: number,
  theme: MapTheme,
  tiles: TileCache,
  onProgress?: (pct: number) => void,
  signal?: AbortSignal,
): Promise<void> {
  const unique = new Map<string, { kind: "sat" | "base" | "ref"; z: number; tx: number; ty: number }>();
  const sIdx = Math.max(0, startF);
  const eIdx = Math.min(model.frames.length - 1, endF);
  for (let i = sIdx; i <= eIdx; i += 3) {
    const items = collectVisibleTileKeys(model.frames[i], w, h, theme);
    for (const it of items) {
      const key = `${it.kind}_${it.z}_${it.tx}_${it.ty}`;
      if (!tiles.hasCached(key)) {
        unique.set(key, it);
      }
    }
  }
  const missing = Array.from(unique.values());
  if (missing.length === 0) {
    onProgress?.(100);
    return;
  }
  let done = 0;
  await Promise.all(
    missing.map(async (it) => {
      if (signal?.aborted) return;
      await tiles.load(it.kind, it.z, it.tx, it.ty, signal);
      done += 1;
      if (done % 6 === 0 || done === missing.length) {
        onProgress?.(Math.round((done / missing.length) * 100));
      }
    }),
  );
}

async function encodeWithWebCodecs(
  model: ParsedTimelineModel,
  options: RenderOptions,
  canvas: HTMLCanvasElement,
  ctx: CanvasRenderingContext2D,
  tiles: TileCache,
  codec: string,
  hardwareAcceleration: "no-preference" | "prefer-software",
  bitrate: number,
  w: number,
  h: number,
  callbacks: ExportCallbacks,
): Promise<ExportedVideoResult> {
  const muxer = new Muxer({
    target: new ArrayBufferTarget(),
    video: { codec: "avc", width: w, height: h },
    fastStart: "in-memory",
  });

  let encoderErr: Error | null = null;
  const encoder = new VideoEncoder({
    output: (chunk, meta) => muxer.addVideoChunk(chunk, meta),
    error: (err) => {
      encoderErr = err instanceof Error ? err : new Error(String(err));
    },
  });

  encoder.configure({
    codec,
    width: w,
    height: h,
    bitrate,
    framerate: model.fps,
    hardwareAcceleration,
  });

  const frameDurationUs = Math.round(1_000_000 / model.fps);
  const maxQueue = 4;
  let lastYieldMs = performance.now();
  let lastPrefetchedUntil = Math.min(model.totalFrames - 1, 120);

  try {
    for (let f = 0; f < model.totalFrames; f++) {
      if (callbacks.signal?.aborted) {
        throw new Error("Export cancelled.");
      }
      if (encoderErr) throw encoderErr;

      if (f % 30 === 0 && lastPrefetchedUntil < model.totalFrames - 1) {
        const nextEnd = Math.min(model.totalFrames - 1, f + 90);
        if (nextEnd > lastPrefetchedUntil) {
          await prefetchFrameRange(model, lastPrefetchedUntil + 1, nextEnd, w, h, options.theme, tiles, undefined, callbacks.signal);
          lastPrefetchedUntil = nextEnd;
        }
      }

      const queueWaitStart = performance.now();
      while (encoder.encodeQueueSize > maxQueue) {
        if (callbacks.signal?.aborted) throw new Error("Export cancelled.");
        if (encoderErr) throw encoderErr;
        if (encoder.state !== "configured") throw new Error("Video encoder closed unexpectedly.");
        if (performance.now() - queueWaitStart > 12_000) {
          throw new Error("Video encoder stalled.");
        }
        await new Promise((r) => setTimeout(r, 8));
      }

      drawTimelineFrame(ctx, model, f, tiles, { ...options, width: w, height: h });
      const vf = new VideoFrame(canvas, {
        timestamp: f * frameDurationUs,
        duration: frameDurationUs,
      });
      try {
        encoder.encode(vf, { keyFrame: f % 60 === 0 });
      } finally {
        vf.close();
      }

      const now = performance.now();
      if (now - lastYieldMs >= 16 || f === model.totalFrames - 1) {
        callbacks.onPreviewFrame?.(canvas, f + 1, model.totalFrames);
        const pct = 20 + Math.round(((f + 1) / model.totalFrames) * 75);
        callbacks.onStage?.(`Rendering HD frame ${f + 1} / ${model.totalFrames}`, pct);
        await new Promise((r) => setTimeout(r, 4));
        lastYieldMs = performance.now();
      }
    }

    callbacks.onStage?.("Finalizing MP4...", 97);
    await Promise.race([
      encoder.flush(),
      new Promise<never>((_, reject) => setTimeout(() => reject(new Error("Video encoder flush timed out.")), 20_000)),
    ]);
    if (encoderErr) throw encoderErr;
    muxer.finalize();

    const buffer = (muxer.target as ArrayBufferTarget).buffer;
    const blob = new Blob([buffer], { type: "video/mp4" });
    return {
      blob,
      mimeType: "video/mp4",
      filename: `celera-timeline-${Date.now()}.mp4`,
      width: w,
      height: h,
      durationSec: model.durationSec,
      sizeBytes: blob.size,
      createdAtIso: new Date().toISOString(),
    };
  } finally {
    try {
      if (encoder.state !== "closed") encoder.close();
    } catch {
      // ignore close errors
    }
  }
}

export async function exportTimelineVideo(
  model: ParsedTimelineModel,
  options: RenderOptions,
  callbacks: ExportCallbacks = {},
): Promise<ExportedVideoResult> {
  const w = 1080;
  const h = 1920;
  const canvas = document.createElement("canvas");
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext("2d", { alpha: false });
  if (!ctx) throw new Error("Canvas2D context unavailable.");

  const tiles = new TileCache(220);

  try {
    callbacks.onStage?.("Resolving destination names...", 2);
    await enrichMilestoneNames(model, callbacks.signal).catch(() => false);
    if (callbacks.signal?.aborted) throw new Error("Export cancelled.");

    callbacks.onStage?.("Preparing map tiles...", 5);
    const initialEnd = Math.min(model.totalFrames - 1, 120);
    await prefetchFrameRange(
      model,
      0,
      initialEnd,
      w,
      h,
      options.theme,
      tiles,
      (pct) => callbacks.onStage?.(`Preparing map tiles (${pct}%)`, Math.round(5 + pct * 0.12)),
      callbacks.signal,
    );
    if (model.outroStartFrame > initialEnd + 1) {
      await prefetchFrameRange(
        model,
        Math.max(0, model.outroStartFrame - 2),
        Math.max(0, model.outroStartFrame - 1),
        w,
        h,
        options.theme,
        tiles,
        undefined,
        callbacks.signal,
      );
    }
    if (callbacks.signal?.aborted) throw new Error("Export cancelled.");

    if (typeof VideoEncoder !== "undefined" && typeof VideoFrame !== "undefined") {
      const hwCandidates = ["avc1.64002a", "avc1.640028", "avc1.4d002a", "avc1.42002a"];
      const swCandidates = ["avc1.42002a", "avc1.4d002a", "avc1.64002a"];

      const pickCodec = async (
        candidates: string[],
        hardwareAcceleration: "no-preference" | "prefer-software",
        bitrate: number,
      ): Promise<string | null> => {
        for (const codec of candidates) {
          const supported = await VideoEncoder.isConfigSupported({
            codec,
            width: w,
            height: h,
            bitrate,
            framerate: model.fps,
            hardwareAcceleration,
          })
            .then((r) => Boolean(r.supported))
            .catch(() => false);
          if (supported) return codec;
        }
        return null;
      };

      const hwCodec = await pickCodec(hwCandidates, "no-preference", 6_500_000);
      if (hwCodec) {
        try {
          return await encodeWithWebCodecs(
            model,
            options,
            canvas,
            ctx,
            tiles,
            hwCodec,
            "no-preference",
            6_500_000,
            w,
            h,
            callbacks,
          );
        } catch (err) {
          if (callbacks.signal?.aborted) throw err;
          // Fall back to software H.264 encoder if GPU encoder stalls or fails
        }
      }

      const swCodec = await pickCodec(swCandidates, "prefer-software", 5_000_000);
      if (swCodec) {
        return await encodeWithWebCodecs(
          model,
          options,
          canvas,
          ctx,
          tiles,
          swCodec,
          "prefer-software",
          5_000_000,
          w,
          h,
          callbacks,
        );
      }
    }

    // Fallback: MediaRecorder for browsers without WebCodecs H.264
    const mimeType = MediaRecorder.isTypeSupported("video/mp4")
      ? "video/mp4"
      : MediaRecorder.isTypeSupported("video/webm;codecs=vp9")
        ? "video/webm;codecs=vp9"
        : "video/webm";
    const ext = mimeType.includes("mp4") ? "mp4" : "webm";
    const stream = canvas.captureStream(model.fps);
    const recorder = new MediaRecorder(stream, { mimeType, videoBitsPerSecond: 6_500_000 });
    const chunks: Blob[] = [];
    recorder.ondataavailable = (e) => {
      if (e.data.size > 0) chunks.push(e.data);
    };

    const donePromise = new Promise<Blob>((resolve) => {
      recorder.onstop = () => resolve(new Blob(chunks, { type: mimeType }));
    });

    recorder.start(250);
    const frameMs = 1000 / model.fps;
    let lastPrefetchedUntil = initialEnd;
    for (let f = 0; f < model.totalFrames; f++) {
      if (callbacks.signal?.aborted) {
        recorder.stop();
        throw new Error("Export cancelled.");
      }
      if (f % 30 === 0 && lastPrefetchedUntil < model.totalFrames - 1) {
        const nextEnd = Math.min(model.totalFrames - 1, f + 90);
        if (nextEnd > lastPrefetchedUntil) {
          await prefetchFrameRange(model, lastPrefetchedUntil + 1, nextEnd, w, h, options.theme, tiles, undefined, callbacks.signal);
          lastPrefetchedUntil = nextEnd;
        }
      }
      drawTimelineFrame(ctx, model, f, tiles, { ...options, width: w, height: h });
      if (f % 6 === 0 || f === model.totalFrames - 1) {
        callbacks.onPreviewFrame?.(canvas, f + 1, model.totalFrames);
        callbacks.onStage?.(
          `Recording HD frame ${f + 1} / ${model.totalFrames}`,
          20 + Math.round(((f + 1) / model.totalFrames) * 75),
        );
      }
      await new Promise((r) => setTimeout(r, frameMs));
    }
    recorder.stop();
    const blob = await donePromise;
    return {
      blob,
      mimeType,
      filename: `celera-timeline-${Date.now()}.${ext}`,
      width: w,
      height: h,
      durationSec: model.durationSec,
      sizeBytes: blob.size,
      createdAtIso: new Date().toISOString(),
    };
  } finally {
    tiles.clear();
    canvas.width = 0;
    canvas.height = 0;
  }
}
