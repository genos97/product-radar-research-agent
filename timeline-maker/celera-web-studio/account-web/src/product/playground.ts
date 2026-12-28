export function initPlayground(): void {
  const frame = document.querySelector<HTMLElement>("#playground-frame");
  const dot = document.querySelector<HTMLElement>("#playground-dot");
  const toast = document.querySelector<HTMLElement>("#playground-toast");
  if (!frame || !dot || !toast) return;

  const chips = new Map<string, HTMLElement>();
  frame.querySelectorAll<HTMLElement>("[data-key]").forEach((el) => {
    const k = el.dataset.key;
    if (k) chips.set(k.toLowerCase(), el);
  });

  let aimLock = false;
  let posX = 0;
  let posY = 0;
  const pressed = new Set<string>();
  let rafId = 0;
  let toastTimer: number | undefined;

  const showToast = (label: string) => {
    toast.textContent = label;
    toast.classList.add("is-visible");
    if (toastTimer !== undefined) window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
      toast.classList.remove("is-visible");
    }, 1200);
  };

  const setChipActive = (key: string, active: boolean) => {
    const el = chips.get(key.toLowerCase());
    if (!el) return;
    el.classList.toggle("is-active", active);
  };

  const toggleAimLock = () => {
    aimLock = !aimLock;
    frame.classList.toggle("is-aim-lock", aimLock);
    setChipActive("backquote", aimLock);
    showToast(aimLock ? "AIM LOCK" : "CURSOR");
  };

  const stepMotion = () => {
    let dx = 0;
    let dy = 0;
    if (pressed.has("w")) dy -= 1;
    if (pressed.has("s")) dy += 1;
    if (pressed.has("a")) dx -= 1;
    if (pressed.has("d")) dx += 1;

    if (dx !== 0 || dy !== 0) {
      const len = Math.hypot(dx, dy);
      posX = Math.max(-28, Math.min(28, posX + (dx / len) * 2.6));
      posY = Math.max(-28, Math.min(28, posY + (dy / len) * 2.6));
      dot.style.transform = `translate(${posX.toFixed(1)}px, ${posY.toFixed(1)}px)`;
      rafId = window.requestAnimationFrame(stepMotion);
    } else {
      // Gently return dot to center
      posX *= 0.82;
      posY *= 0.82;
      dot.style.transform = `translate(${posX.toFixed(1)}px, ${posY.toFixed(1)}px)`;
      if (Math.abs(posX) > 0.4 || Math.abs(posY) > 0.4) {
        rafId = window.requestAnimationFrame(stepMotion);
      } else {
        posX = 0;
        posY = 0;
        dot.style.transform = "translate(0px, 0px)";
        rafId = 0;
      }
    }
  };

  const ensureLoop = () => {
    if (!rafId) rafId = window.requestAnimationFrame(stepMotion);
  };

  const mapKey = (e: KeyboardEvent): string | null => {
    if (e.code === "Backquote") return "backquote";
    if (e.code === "Space") return "space";
    const k = e.key.toLowerCase();
    if (k === "w" || k === "a" || k === "s" || k === "d" || k === "r" || k === "m") return k;
    return null;
  };

  frame.addEventListener("keydown", (e) => {
    const mapped = mapKey(e);
    if (!mapped) return;
    if (mapped === "space") e.preventDefault();
    if (e.repeat) return;

    if (mapped === "backquote") {
      e.preventDefault();
      toggleAimLock();
      return;
    }

    pressed.add(mapped);
    setChipActive(mapped, true);
    ensureLoop();
  });

  frame.addEventListener("keyup", (e) => {
    const mapped = mapKey(e);
    if (!mapped || mapped === "backquote") return;
    pressed.delete(mapped);
    setChipActive(mapped, false);
    ensureLoop();
  });

  frame.addEventListener("blur", () => {
    pressed.clear();
    chips.forEach((el, k) => {
      if (k !== "backquote") el.classList.remove("is-active");
    });
    ensureLoop();
  });

  frame.addEventListener("pointerdown", (e) => {
    frame.focus({ preventScroll: true });
    const chipEl = (e.target as HTMLElement | null)?.closest<HTMLElement>("[data-key]");
    if (chipEl) {
      const k = (chipEl.dataset.key ?? "").toLowerCase();
      if (k === "backquote") {
        toggleAimLock();
        return;
      }
      pressed.add(k);
      setChipActive(k, true);
      ensureLoop();
      return;
    }
    // Clicking anywhere inside the phone frame triggers LMB fire
    setChipActive("lmb", true);
  });

  const releasePointer = () => {
    setChipActive("lmb", false);
    for (const k of ["w", "a", "s", "d", "space", "r", "m"]) {
      if (pressed.has(k)) {
        pressed.delete(k);
        setChipActive(k, false);
      }
    }
    ensureLoop();
  };

  window.addEventListener("pointerup", releasePointer);
  window.addEventListener("pointercancel", releasePointer);
}
