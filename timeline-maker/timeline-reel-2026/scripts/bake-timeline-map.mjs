import { createRequire } from 'node:module';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { join } from 'node:path';

const require = createRequire(import.meta.url);
const { chromium } = require('C:/Users/vk7mm/AppData/Roaming/npm/node_modules/@playwright/cli/node_modules/playwright-core');

const PROJECT_DIR = 'c:/Users/vk7mm/Grind/timeline-reel-2026';
const BAKE_JSON_PATH = join(PROJECT_DIR, 'assets/bake-frames.json');
const OUT_MP4 = join(PROJECT_DIR, 'assets/map-journey.mp4');
const SNAPS_DIR = join(PROJECT_DIR, 'snaps');
mkdirSync(SNAPS_DIR, { recursive: true });

const CHECK_FRAMES = new Set([0, 180, 480, 710, 810]);
const TEST_ONLY = process.argv.includes('--test-only');

const CHROME_CANDIDATES = [
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  'C:/Users/vk7mm/.cache/hyperframes/chrome/chrome-headless-shell/win64-158.0.8127.88/chrome-headless-shell-win64/chrome-headless-shell.exe',
];
const chromePath = CHROME_CANDIDATES.find((p) => existsSync(p));
if (!chromePath) {
  throw new Error('No Chrome binary found');
}
console.log('Using browser:', chromePath);

const bakeDataText = readFileSync(BAKE_JSON_PATH, 'utf8');
const bakeData = JSON.parse(bakeDataText);
const totalFrames = bakeData.frames.length;

const HTML_PAGE = `<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <link href="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.css" rel="stylesheet" />
  <script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0A0F18; }
    #map { position: absolute; inset: 0; width: 1080px; height: 1920px; }
    #trail-canvas { position: absolute; inset: 0; width: 1080px; height: 1920px; pointer-events: none; z-index: 5; }
    .maplibregl-control-container { display: none !important; }
  </style>
</head>
<body>
  <div id="map"></div>
  <canvas id="trail-canvas" width="1080" height="1920"></canvas>
  <script>
    const MODE_COLORS = [
      '#FF2E7E', // 0: MOTORCYCLE
      '#FB923C', // 1: TRAIN
      '#38BDF8', // 2: FLIGHT
      '#FACC15', // 3: FERRY
      '#FF2E7E', // 4: ROAD
    ];

    let DATA = null;
    let map = null;
    const canvas = document.getElementById('trail-canvas');
    const ctx = canvas.getContext('2d');

    window.initScene = async function () {
      const res = await fetch('/bake-frames.json');
      DATA = await res.json();

      const f0 = DATA.frames[0];
      map = new maplibregl.Map({
        container: 'map',
        style: {
          version: 8,
          sources: {
            'esri-sat': {
              type: 'raster',
              tiles: [
                'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
              ],
              tileSize: 256,
              maxzoom: 19
            },
            'esri-ref': {
              type: 'raster',
              tiles: [
                'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{y}/{x}'
              ],
              tileSize: 256,
              maxzoom: 16
            }
          },
          layers: [
            { id: 'bg', type: 'background', paint: { 'background-color': '#0A0F18' } },
            { id: 'esri-sat-layer', type: 'raster', source: 'esri-sat', paint: { 'raster-brightness-max': 0.56, 'raster-contrast': 0.16, 'raster-saturation': -0.20 } },
            { id: 'esri-ref-layer', type: 'raster', source: 'esri-ref', paint: { 'raster-opacity': 0.72 } }
          ]
        },
        center: [f0.camLon, f0.camLat],
        zoom: f0.camZoom,
        padding: { top: f0.padTop, bottom: f0.padBot, left: 80, right: 80 },
        pitch: 0,
        bearing: 0,
        interactive: false,
        attributionControl: false,
        fadeDuration: 0,
        preserveDrawingBuffer: true,
        maxTileCacheSize: 150
      });

      await new Promise((resolve) => {
        if (map.loaded()) resolve();
        else map.once('load', resolve);
      });
      return DATA.frames.length;
    };

    function waitForTiles(maxWaitMs) {
      return new Promise((resolve) => {
        const start = performance.now();
        function check() {
          let ready = false;
          try {
            ready = map.areTilesLoaded();
          } catch (_) {
            ready = false;
          }
          if (ready || performance.now() - start > maxWaitMs) {
            requestAnimationFrame(() => requestAnimationFrame(resolve));
          } else {
            setTimeout(check, 25);
          }
        }
        check();
      });
    }

    function drawRoundedRect(x, y, w, h, r) {
      ctx.beginPath();
      ctx.moveTo(x + r, y);
      ctx.lineTo(x + w - r, y);
      ctx.quadraticCurveTo(x + w, y, x + w, y + r);
      ctx.lineTo(x + w, y + h - r);
      ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
      ctx.lineTo(x + r, y + h);
      ctx.quadraticCurveTo(x, y + h, x, y + h - r);
      ctx.lineTo(x, y + r);
      ctx.quadraticCurveTo(x, y, x + r, y);
      ctx.closePath();
    }

    window.renderFrame = async function (idx) {
      const fr = DATA.frames[idx];
      map.jumpTo({
        center: [fr.camLon, fr.camLat],
        zoom: fr.camZoom,
        padding: { top: fr.padTop, bottom: fr.padBot, left: 80, right: 80 },
        pitch: 0,
        bearing: 0
      });

      await waitForTiles(idx === 0 ? 10000 : 4500);

      ctx.clearRect(0, 0, 1080, 1920);

      // Subtle top & bottom dark vignette for HUD and Reels caption contrast
      const topGrad = ctx.createLinearGradient(0, 0, 0, 520);
      topGrad.addColorStop(0, 'rgba(6, 9, 15, 0.72)');
      topGrad.addColorStop(1, 'rgba(6, 9, 15, 0.0)');
      ctx.fillStyle = topGrad;
      ctx.fillRect(0, 0, 1080, 520);

      const botGrad = ctx.createLinearGradient(0, 1220, 0, 1920);
      botGrad.addColorStop(0, 'rgba(6, 9, 15, 0.0)');
      botGrad.addColorStop(0.55, 'rgba(6, 9, 15, 0.55)');
      botGrad.addColorStop(1, 'rgba(6, 9, 15, 0.85)');
      ctx.fillStyle = botGrad;
      ctx.fillRect(0, 1220, 1080, 700);

      const path = DATA.path;
      const rawEndIdx = idx === 0 ? Math.max(12, fr.pathIdx) : fr.pathIdx;
      const endIdx = Math.min(path.length - 1, rawEndIdx);
      const boost = fr.finaleBoost || 0;

      // Project points up to endIdx
      const projX = new Float32Array(endIdx + 1);
      const projY = new Float32Array(endIdx + 1);
      for (let i = 0; i <= endIdx; i++) {
        const p = map.project([path[i][0], path[i][1]]);
        projX[i] = p.x;
        projY[i] = p.y;
      }

      // Draw completed route segments grouped by mode
      const drawPass = (isGlow) => {
        ctx.save();
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        if (isGlow) {
          ctx.globalCompositeOperation = 'lighter';
          ctx.lineWidth = 7.5 + boost * 2.5;
          ctx.globalAlpha = 0.20 + boost * 0.14;
        } else {
          ctx.globalCompositeOperation = 'source-over';
          ctx.lineWidth = 2.4 + boost * 0.6;
          ctx.globalAlpha = 0.72 + boost * 0.22;
        }

        let curMode = path[0][2];
        ctx.beginPath();
        ctx.moveTo(projX[0], projY[0]);
        for (let i = 1; i <= endIdx; i++) {
          const m = path[i][2];
          if (m !== curMode) {
            ctx.strokeStyle = MODE_COLORS[curMode] || '#FF2E7E';
            if (curMode === 2 && !isGlow) ctx.setLineDash([7, 6]);
            else ctx.setLineDash([]);
            ctx.stroke();

            ctx.beginPath();
            ctx.moveTo(projX[i - 1], projY[i - 1]);
            curMode = m;
          }
          ctx.lineTo(projX[i], projY[i]);
        }
        ctx.strokeStyle = MODE_COLORS[curMode] || '#FF2E7E';
        if (curMode === 2 && !isGlow) ctx.setLineDash([7, 6]);
        else ctx.setLineDash([]);
        ctx.stroke();
        ctx.restore();
      };

      drawPass(true);
      drawPass(false);

      // Active comet tail + beacon
      if (fr.showBeacon && endIdx >= 1) {
        const tailStart = Math.max(0, endIdx - 120);
        const tailLen = endIdx - tailStart;
        ctx.save();
        ctx.globalCompositeOperation = 'lighter';
        ctx.lineCap = 'round';
        for (let i = tailStart + 1; i <= endIdx; i++) {
          const t = (i - tailStart) / Math.max(1, tailLen);
          const color = MODE_COLORS[path[i][2]] || '#FF2E7E';
          ctx.strokeStyle = color;
          ctx.globalAlpha = 0.15 + 0.75 * (t * t);
          ctx.lineWidth = 2.5 + 5.0 * t;
          ctx.beginPath();
          ctx.moveTo(projX[i - 1], projY[i - 1]);
          ctx.lineTo(projX[i], projY[i]);
          ctx.stroke();
        }

        const bx = projX[endIdx];
        const by = projY[endIdx];
        const headColor = MODE_COLORS[path[endIdx][2]] || '#FF2E7E';
        const pulse = 1 + 0.18 * Math.sin((idx / 30) * Math.PI * 3);

        // Soft halo
        const halo = ctx.createRadialGradient(bx, by, 2, bx, by, 28 * pulse);
        halo.addColorStop(0, headColor);
        halo.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = halo;
        ctx.globalAlpha = 0.85;
        ctx.beginPath();
        ctx.arc(bx, by, 28 * pulse, 0, Math.PI * 2);
        ctx.fill();

        // Outer ring
        ctx.globalCompositeOperation = 'source-over';
        ctx.globalAlpha = 1;
        ctx.fillStyle = headColor;
        ctx.beginPath();
        ctx.arc(bx, by, 9.5, 0, Math.PI * 2);
        ctx.fill();

        // Crisp white core
        ctx.fillStyle = '#FFFFFF';
        ctx.beginPath();
        ctx.arc(bx, by, 4.8, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }

      // Milestone City Pins & Labels
      ctx.save();
      ctx.font = '700 16px Inter, system-ui, sans-serif';
      ctx.textBaseline = 'middle';
      for (const m of DATA.milestones) {
        if (idx < m.hitFrame) continue;
        const age = idx - m.hitFrame;
        const p = map.project([m.lon, m.lat]);
        if (p.x < -80 || p.x > 1160 || p.y < 140 || p.y > 1600) continue;

        // Expanding arrival ring (first 21 frames = 0.7s)
        if (age >= 0 && age <= 21) {
          const u = age / 21;
          ctx.strokeStyle = m.color;
          ctx.globalAlpha = (1 - u) * 0.9;
          ctx.lineWidth = 2.5;
          ctx.beginPath();
          ctx.arc(p.x, p.y, 6 + u * 34, 0, Math.PI * 2);
          ctx.stroke();
        }

        // Pin dot
        const pinAlpha = Math.min(1, (age + 1) / 6);
        ctx.globalAlpha = pinAlpha;
        ctx.fillStyle = m.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 5.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = '#0A0F18';
        ctx.lineWidth = 2;
        ctx.stroke();

        // Pill label
        const label = m.name.toUpperCase();
        const tw = ctx.measureText(label).width;
        const pw = tw + 16;
        const ph = 24;
        const rawLx = m.dx >= 0 ? p.x + m.dx : p.x + m.dx - pw;
        const lx = Math.max(16, Math.min(1080 - pw - 16, rawLx));
        const ly = Math.max(16, Math.min(1920 - ph - 16, p.y + m.dy - ph / 2));

        ctx.fillStyle = 'rgba(10, 15, 24, 0.86)';
        drawRoundedRect(lx, ly, pw, ph, 6);
        ctx.fill();
        ctx.strokeStyle = 'rgba(248, 250, 252, 0.18)';
        ctx.lineWidth = 1;
        ctx.stroke();

        ctx.fillStyle = '#F8FAFC';
        ctx.fillText(label, lx + 8, ly + ph / 2 + 0.5);
      }
      ctx.restore();
    };
  </script>
</body>
</html>`;

async function main() {
  const server = createServer((req, res) => {
    if (req.url === '/bake-frames.json') {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(bakeDataText);
      return;
    }
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(HTML_PAGE);
  });

  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const port = server.address().port;
  const url = `http://127.0.0.1:${port}/`;
  console.log('Local baker server:', url);

  const browser = await chromium.launch({
    executablePath: chromePath,
    headless: true,
    args: [
      '--no-sandbox',
      '--disable-dev-shm-usage',
      '--enable-webgl',
      '--ignore-gpu-blocklist',
      '--use-gl=angle',
    ],
  });

  const page = await browser.newPage({
    viewport: { width: 1080, height: 1920 },
    deviceScaleFactor: 1,
  });

  page.on('pageerror', (err) => console.error('PAGEERROR:', err.message));
  await page.goto(url, { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => typeof window.initScene === 'function');
  const count = await page.evaluate(() => window.initScene());
  console.log('MapLibre loaded. Baking', count, 'frames...');

  if (TEST_ONLY) {
    await page.evaluate((idx) => window.renderFrame(idx), 0);
    const pngBuf = await page.screenshot({ type: 'png' });
    writeFileSync(join(SNAPS_DIR, 'bake-f000.png'), pngBuf);
    await browser.close();
    server.close();
    console.log('Test-only frame 0 saved to snaps/bake-f000.png');
    return;
  }

  const ffmpeg = spawn('ffmpeg', [
    '-y',
    '-f', 'image2pipe',
    '-vcodec', 'mjpeg',
    '-r', '30',
    '-i', '-',
    '-c:v', 'libx264',
    '-pix_fmt', 'yuv420p',
    '-g', '1',
    '-crf', '15',
    '-preset', 'fast',
    '-movflags', '+faststart',
    '-an',
    OUT_MP4,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const t0 = Date.now();
  for (let f = 0; f < totalFrames; f++) {
    await page.evaluate((idx) => window.renderFrame(idx), f);
    if (CHECK_FRAMES.has(f)) {
      const pngBuf = await page.screenshot({ type: 'png' });
      const snapPath = join(SNAPS_DIR, `bake-f${String(f).padStart(3, '0')}.png`);
      writeFileSync(snapPath, pngBuf);
    }
    const jpgBuf = await page.screenshot({ type: 'jpeg', quality: 95 });
    const ok = ffmpeg.stdin.write(jpgBuf);
    if (!ok) {
      await new Promise((r) => ffmpeg.stdin.once('drain', r));
    }
    if ((f + 1) % 120 === 0 || f === totalFrames - 1) {
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      console.log(`Baked ${f + 1}/${totalFrames} frames (${elapsed}s)`);
    }
  }

  ffmpeg.stdin.end();
  await new Promise((resolve, reject) => {
    ffmpeg.on('close', (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited ${code}`))));
  });

  await browser.close();
  server.close();
  console.log('Done:', OUT_MP4);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
