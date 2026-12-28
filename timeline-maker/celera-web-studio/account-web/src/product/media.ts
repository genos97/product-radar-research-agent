export const MEDIA_BASE = "/media/apexbridge";

export const DEMO_VIDEO = {
  youtubeId: "",
  mp4: "",
  poster: "/media/apexbridge/demo-poster.avif",
};

export interface DemoChapter {
  title: string;
  seconds: number;
}

export const DEMO_CHAPTERS: DemoChapter[] = [
  { title: "Setup", seconds: 0 },
  { title: "Keymap", seconds: 15 },
  { title: "Aim", seconds: 32 },
  { title: "Pro features", seconds: 48 },
];

export function attachVideoSources(video: HTMLVideoElement): void {
  if (video.dataset.loaded === "true") return;
  const stem = video.dataset.videoStem;
  if (!stem) return;

  const webm = document.createElement("source");
  webm.src = `${stem}.webm`;
  webm.type = "video/webm";

  const mp4 = document.createElement("source");
  mp4.src = `${stem}.mp4`;
  mp4.type = "video/mp4";

  video.appendChild(webm);
  video.appendChild(mp4);
  video.dataset.loaded = "true";
  video.load();
}

export function initLazyMedia(): void {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const conn = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
  const saveData = Boolean(conn?.saveData);

  const videos = Array.from(document.querySelectorAll<HTMLVideoElement>("video[data-video-stem]"));
  if (videos.length === 0) return;

  if (prefersReduced || saveData) {
    // Show posters only; allow click-to-play on non-decorative videos
    videos.forEach((v) => {
      if (v.hasAttribute("data-hero-bg")) return;
      v.addEventListener("click", () => {
        attachVideoSources(v);
        void v.play().catch(() => {});
      });
    });
    return;
  }

  const playingQueue: HTMLVideoElement[] = [];

  const pauseVideo = (v: HTMLVideoElement) => {
    v.pause();
    const idx = playingQueue.indexOf(v);
    if (idx !== -1) playingQueue.splice(idx, 1);
  };

  const playVideo = (v: HTMLVideoElement) => {
    attachVideoSources(v);
    if (!playingQueue.includes(v)) {
      playingQueue.push(v);
      while (playingQueue.length > 2) {
        const oldest = playingQueue.shift();
        if (oldest && oldest !== v) oldest.pause();
      }
    }
    void v.play().catch(() => {});
  };

  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        const v = entry.target as HTMLVideoElement;
        if (entry.isIntersecting && entry.intersectionRatio >= 0.25) {
          playVideo(v);
        } else {
          pauseVideo(v);
        }
      }
    },
    { threshold: [0, 0.25] },
  );

  const startObserver = () => {
    const win = window as Window & {
      requestIdleCallback?: (cb: () => void, opts?: { timeout: number }) => number;
    };
    const run = () => {
      videos.forEach((v) => observer.observe(v));
    };
    if (typeof win.requestIdleCallback === "function") {
      win.requestIdleCallback(run, { timeout: 1200 });
    } else {
      window.setTimeout(run, 600);
    }
  };

  // Hero videos start after load so LCP image paints immediately
  if (document.readyState === "complete") {
    startObserver();
  } else {
    window.addEventListener("load", startObserver, { once: true });
  }
}

export function initDemoSection(): void {
  const stage = document.querySelector<HTMLElement>("#demo-player-stage");
  const chaptersRow = document.querySelector<HTMLElement>("#demo-chapters");
  if (!stage) return;

  const hasVideo = Boolean(DEMO_VIDEO.youtubeId || DEMO_VIDEO.mp4);

  if (DEMO_VIDEO.youtubeId) {
    void import("lite-youtube-embed/src/lite-yt-embed.css");
    void import("lite-youtube-embed/src/lite-yt-embed.js").then(() => {
      stage.innerHTML = `<lite-youtube videoid="${DEMO_VIDEO.youtubeId}" params="rel=0&modestbranding=1" style="background-image:url('${DEMO_VIDEO.poster}');" playlabel="Play ApexBridge demo video"></lite-youtube>`;
    });
  } else if (DEMO_VIDEO.mp4) {
    stage.innerHTML = `
      <video controls preload="none" poster="${DEMO_VIDEO.poster}" aria-label="ApexBridge 60 to 90 second walkthrough video" style="width:100%;height:100%;display:block;border-radius:16px;background:#0a0d13;">
        <source src="${DEMO_VIDEO.mp4}" type="video/mp4" />
      </video>
    `;
  }

  if (chaptersRow) {
    chaptersRow.innerHTML = DEMO_CHAPTERS.map((ch) => {
      if (hasVideo) {
        return `<button type="button" class="chapter-pill" data-chapter-sec="${ch.seconds}">${ch.title}</button>`;
      }
      return `<span class="chapter-pill is-static">${ch.title}</span>`;
    }).join("");

    if (hasVideo) {
      chaptersRow.querySelectorAll<HTMLButtonElement>("[data-chapter-sec]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const sec = Number.parseInt(btn.dataset.chapterSec ?? "0", 10);
          const videoEl = stage.querySelector<HTMLVideoElement>("video");
          if (videoEl) {
            videoEl.currentTime = sec;
            void videoEl.play().catch(() => {});
          }
        });
      });
    }
  }
}
