import "./product.css";
import { animate, inView } from "motion";
import { APP_CONFIG } from "../lib/config.ts";
import { initContactForm } from "./contact.ts";
import { initDownloads } from "./downloads.ts";
import { FEATURES, FREE_VS_PRO_ROWS } from "./features.ts";
import { attachVideoSources, initDemoSection, initLazyMedia } from "./media.ts";
import { scheduleNavAccount } from "./nav-account.ts";
import { initPlayground } from "./playground.ts";
import { initUsbGuide } from "./usbGuide.ts";

function initNav(): void {
  const nav = document.querySelector<HTMLElement>("#site-nav");
  const burger = document.querySelector<HTMLButtonElement>("#nav-hamburger");
  const sheet = document.querySelector<HTMLElement>("#mobile-sheet");
  const sheetClose = document.querySelector<HTMLButtonElement>("#mobile-sheet-close");

  if (nav) {
    const syncScroll = () => {
      nav.classList.toggle("is-scrolled", window.scrollY > 40);
    };
    window.addEventListener("scroll", syncScroll, { passive: true });
    syncScroll();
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
  sheet?.querySelectorAll("a").forEach((a) => {
    a.addEventListener("click", closeSheet);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeSheet();
  });
}

function initHeroParallax(): void {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) return;

  const stage = document.querySelector<HTMLElement>("#hero-stage");
  const hero = document.querySelector<HTMLElement>("#hero");
  if (!stage || !hero) return;

  hero.addEventListener("pointermove", (e) => {
    if (e.pointerType !== "mouse") return;
    const rect = hero.getBoundingClientRect();
    const nx = (e.clientX - rect.left) / rect.width - 0.5;
    const ny = (e.clientY - rect.top) / rect.height - 0.5;
    const tx = (nx * 10).toFixed(2);
    const ty = (ny * 10).toFixed(2);
    stage.style.transform = `translate3d(${tx}px, ${ty}px, 0)`;
  });

  hero.addEventListener("pointerleave", () => {
    stage.style.transform = "translate3d(0, 0, 0)";
  });
}

function initFeatureStory(): void {
  const cards = Array.from(document.querySelectorAll<HTMLElement>("[data-feature-id]"));
  const stageLayer = document.querySelector<HTMLElement>("#feature-stage-layer");
  const stageCaption = document.querySelector<HTMLElement>("#feature-stage-caption");
  if (cards.length === 0 || !stageLayer) return;

  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const conn = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
  const saveData = Boolean(conn?.saveData);

  let activeId = cards[0].dataset.featureId ?? "";

  const renderStage = (featId: string) => {
    const feat = FEATURES.find((f) => f.id === featId);
    if (!feat) return;

    stageLayer.classList.add("is-fading");
    window.setTimeout(() => {
      const mainMedia = feat.media.video && !prefersReduced && !saveData
        ? `<video muted loop playsinline preload="none" poster="${feat.media.poster}" aria-label="${feat.media.alt}" data-stage-video="true"><source src="${feat.media.video}.webm" type="video/webm" /><source src="${feat.media.video}.mp4" type="video/mp4" /></video>`
        : `<img src="${feat.media.poster}" alt="${feat.media.alt}" />`;

      const pairHtml = feat.media.pairPoster
        ? `<div class="feature-pair-inset">${
            feat.media.pairVideo && !prefersReduced && !saveData
              ? `<video muted loop playsinline preload="none" poster="${feat.media.pairPoster}" aria-label="Real ApexBridge UI capture"><source src="${feat.media.pairVideo}.webm" type="video/webm" /><source src="${feat.media.pairVideo}.mp4" type="video/mp4" /></video>`
              : `<img src="${feat.media.pairPoster}" alt="Real ApexBridge UI capture" />`
          }</div>`
        : "";

      stageLayer.innerHTML = `${mainMedia}${pairHtml}`;
      stageLayer.querySelectorAll<HTMLVideoElement>("video").forEach((v) => {
        attachVideoSources(v);
        void v.play().catch(() => {});
      });
      if (stageCaption) stageCaption.textContent = feat.title;
      stageLayer.classList.remove("is-fading");
    }, 120);
  };

  const setActive = (featId: string) => {
    if (!featId || featId === activeId) return;
    activeId = featId;
    cards.forEach((c) => {
      c.classList.toggle("is-active", c.dataset.featureId === featId);
    });
    renderStage(featId);
  };

  cards.forEach((c) => {
    c.addEventListener("click", () => {
      const id = c.dataset.featureId;
      if (id) setActive(id);
    });
  });

  const obs = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          const id = (entry.target as HTMLElement).dataset.featureId;
          if (id) setActive(id);
        }
      }
    },
    { rootMargin: "-35% 0px -45% 0px", threshold: 0.1 },
  );

  cards.forEach((c) => obs.observe(c));
}

function initPricingComparison(): void {
  const priceEl = document.querySelector<HTMLElement>("#pro-price-display");
  const taxEl = document.querySelector<HTMLElement>("#pro-tax-note");
  const rowsHost = document.querySelector<HTMLElement>("#free-vs-pro-rows");
  const freeRowsHost = document.querySelector<HTMLElement>("#free-rows");

  if (freeRowsHost && rowsHost) {
    freeRowsHost.innerHTML = FREE_VS_PRO_ROWS.map((r) => {
      const ok = r.freeDesc !== "Pro only";
      return `<li><span>${ok ? `<span class="check-plain" aria-hidden="true">&#10003;</span>` : `<span class="muted" aria-hidden="true">-</span> `}<strong>${r.label}</strong></span><span class="muted">${r.freeDesc}</span></li>`;
    }).join("");

    rowsHost.innerHTML = FREE_VS_PRO_ROWS.map((r) => {
      return `<li><span><span class="check-gold" aria-hidden="true">&#10003;</span><strong>${r.label}</strong></span><span class="muted">${r.proDesc}</span></li>`;
    }).join("");
  }

  let cycle: "monthly" | "yearly" = "yearly";

  const btnMo = document.querySelector<HTMLButtonElement>("#cmp-cyc-monthly");
  const btnYr = document.querySelector<HTMLButtonElement>("#cmp-cyc-yearly");

  const sync = () => {
    const p = APP_CONFIG.pricing.inr;
    const amt = cycle === "yearly" ? p.yearly : p.monthly;
    const suffix = cycle === "yearly" ? "/ year" : "/ month";
    if (priceEl) {
      priceEl.innerHTML = `${p.symbol}${amt} <span>${suffix}</span>`;
    }
    if (taxEl) {
      taxEl.textContent = "INR, tax-inclusive (GST). UPI, cards, or net banking.";
    }
    btnMo?.classList.toggle("active", cycle === "monthly");
    btnYr?.classList.toggle("active", cycle === "yearly");
  };

  btnMo?.addEventListener("click", () => {
    cycle = "monthly";
    sync();
  });
  btnYr?.addEventListener("click", () => {
    cycle = "yearly";
    sync();
  });

  sync();
}

function initScrollReveals(): void {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) return;

  document.querySelectorAll<HTMLElement>("[data-reveal]").forEach((el) => {
    el.style.opacity = "0";
    el.style.transform = "translateY(16px)";
    inView(
      el,
      () => {
        animate(el, { opacity: 1, transform: "translateY(0px)" }, { duration: 0.45, ease: "easeOut" });
      },
      { amount: 0.15 },
    );
  });
}

initNav();
initHeroParallax();
initFeatureStory();
initPlayground();
initPricingComparison();
initDemoSection();
initDownloads();
initUsbGuide();
initContactForm();
initLazyMedia();
initScrollReveals();
scheduleNavAccount();
