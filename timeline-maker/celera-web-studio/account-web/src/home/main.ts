import "./home.css";
import { animate, inView } from "motion";
import { scheduleNavAccount } from "../product/nav-account.ts";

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
initScrollReveals();
scheduleNavAccount("/");
