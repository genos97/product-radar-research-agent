export interface PhoneUsbGuide {
  id: string;
  brand: string;
  models: string;
  shortModels: string;
  importantStep3?: boolean;
  steps: [string, string, string, string];
}

export const PHONE_USB_GUIDES: readonly PhoneUsbGuide[] = [
  {
    id: "samsung",
    brand: "Samsung",
    models: "Galaxy S24 / S23 / A55 / A35 / M / Z (One UI 6/7)",
    shortModels: "Galaxy S · A · M · Z",
    steps: [
      "Open Settings → About phone → Software information.",
      "Tap Build number 7 times and enter your screen PIN/pattern until 'Developer mode has been enabled.' appears.",
      "Go back to main Settings (scroll to the bottom) → Developer options → turn ON USB debugging.",
      "Plug in your USB cable, check 'Always allow from this computer', and tap Allow.",
    ],
  },
  {
    id: "xiaomi",
    brand: "Xiaomi",
    models: "Xiaomi 14 / 13 / Mi Series (HyperOS & MIUI)",
    shortModels: "14 · 13 · HyperOS",
    importantStep3: true,
    steps: [
      "Open Settings → About phone (or My device) at the top.",
      "Tap OS version (HyperOS) or MIUI version 7 times until 'You are now a developer!' shows.",
      "Go to Settings → Additional settings → Developer options and turn ON both USB debugging AND USB debugging (Security settings) (requires Mi Account + Wi-Fi/SIM for PC mouse & touch control).",
      "Wait out the countdown prompt, tap OK, plug in USB, and tap 'Always allow from this computer'.",
    ],
  },
  {
    id: "redmi",
    brand: "Redmi",
    models: "Note 13 / 12 / Redmi A / C (HyperOS & MIUI)",
    shortModels: "Note 13 · 12 · MIUI",
    importantStep3: true,
    steps: [
      "Open Settings → About phone at the top of the menu.",
      "Tap OS version (HyperOS) or MIUI version 7 times until 'You are now a developer!' appears.",
      "Go to Additional settings → Developer options and turn ON both USB debugging AND USB debugging (Security settings) (Mi Account + internet needed for PC mouse/touch).",
      "Accept the countdown prompt, plug in USB, and tap Allow on the USB debugging dialog.",
    ],
  },
  {
    id: "poco",
    brand: "POCO",
    models: "F6 / X6 / M6 / C65 (HyperOS & MIUI)",
    shortModels: "F6 · X6 · M6 · C65",
    importantStep3: true,
    steps: [
      "Open Settings → About phone at the top.",
      "Tap OS version / MIUI version 7 times until Developer options are unlocked.",
      "Go to Additional settings → Developer options and turn ON both USB debugging AND USB debugging (Security settings) (Mi Account + data/Wi-Fi needed for touch injection).",
      "Confirm the countdown prompt, plug in USB, and tap Allow on your phone.",
    ],
  },
  {
    id: "oneplus",
    brand: "OnePlus",
    models: "12 / 12R / Nord 4 / Nord CE (OxygenOS 14/15)",
    shortModels: "12 · Nord · OxygenOS",
    importantStep3: true,
    steps: [
      "Open Settings → About device (or About phone) → Version.",
      "Tap Build number (or Version number) 7 times and enter your lock screen PIN.",
      "Go to Additional settings (or System & updates) → Developer options → turn ON USB debugging AND 'Disable permission monitoring' (or 'Disable system optimization' on newer builds).",
      "Plug in USB cable, choose File Transfer if asked, and tap 'Always allow from this computer'.",
    ],
  },
  {
    id: "oppo",
    brand: "OPPO",
    models: "Reno 12 / 11 / Find X / F / A (ColorOS 14/15)",
    shortModels: "Reno · Find · F · A",
    importantStep3: true,
    steps: [
      "Open Settings → About device (or About phone) → Version.",
      "Tap Build number (or Version number) 7 times and confirm your PIN.",
      "Go to Additional settings / System & updates → Developer options → turn ON USB debugging AND 'Disable permission monitoring' (or 'Disable system optimization' for touch control).",
      "Plug in USB cable and tap Allow on the 'Allow USB debugging?' dialog.",
    ],
  },
  {
    id: "realme",
    brand: "realme",
    models: "GT 6 / 12 Pro+ / Narzo / C (realme UI 5/6)",
    shortModels: "GT · 12 Pro · Narzo",
    importantStep3: true,
    steps: [
      "Open Settings → About device (or About phone) → Version.",
      "Tap Build number (or Version number) 7 times until 'You are now in developer mode!' appears.",
      "Go to Additional settings → Developer options → turn ON USB debugging AND 'Disable permission monitoring' (or 'Disable system optimization' if shown).",
      "Plug in USB cable and check 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "vivo",
    brand: "vivo",
    models: "V30 / X100 / T3 / Y Series (Funtouch OS 14/15)",
    shortModels: "V30 · X100 · T3 · Y",
    importantStep3: true,
    steps: [
      "Open Settings → About phone → Software information (or Version info).",
      "Tap Software version (or Build number) 7 times and enter your lock screen PIN.",
      "Go to Settings → System → Developer options → turn ON USB debugging AND 'USB debugging (Security settings)' / 'Permit simulated input' if shown.",
      "Plug in USB cable and tap 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "iqoo",
    brand: "iQOO",
    models: "12 / Neo 9 Pro / Z9 (Funtouch OS 14/15)",
    shortModels: "12 · Neo 9 · Z9",
    importantStep3: true,
    steps: [
      "Open Settings → About phone → Software information (or Version).",
      "Tap Software version (or Build number) 7 times until 'You are now in developer mode' appears.",
      "Open Settings → System → Developer options → turn ON USB debugging AND 'USB debugging (Security settings)' / 'Permit simulated input' if shown.",
      "Plug in USB cable and tap Allow on the USB debugging prompt.",
    ],
  },
  {
    id: "pixel",
    brand: "Google Pixel",
    models: "Pixel 9 / 8 / 7 / 6a (Android 14/15)",
    shortModels: "Pixel 9 · 8 · 7 · 6a",
    steps: [
      "Open Settings and scroll all the way down to About phone.",
      "Scroll to the bottom, tap Build number 7 times, and enter your device PIN.",
      "Go back to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable, check 'Always allow from this computer', and tap Allow.",
    ],
  },
  {
    id: "motorola",
    brand: "Motorola",
    models: "Edge 50 / Moto G84 / G54 / Razr",
    shortModels: "Edge · Moto G · Razr",
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number 7 times at the bottom and enter your PIN if prompted.",
      "Go to Settings → System → Developer options (or near bottom of Settings) and turn ON USB debugging.",
      "Plug in USB cable and tap 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "nothing",
    brand: "Nothing / CMF",
    models: "Phone (2) / (2a) / CMF Phone 1 (Nothing OS)",
    shortModels: "Phone (2) · (2a) · CMF",
    steps: [
      "Open Settings → About phone → Software info.",
      "Tap Build number 7 times and enter your lock screen PIN.",
      "Go back to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap Allow on the USB debugging dialog.",
    ],
  },
  {
    id: "honor",
    brand: "HONOR",
    models: "Magic 6 / 200 / X9b (MagicOS 8)",
    shortModels: "Magic 6 · 200 · X9b",
    importantStep3: true,
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number 7 times and enter your lock screen PIN or password.",
      "Go to Settings → System & updates → Developer options → turn ON USB debugging (keep 'Always prompt when connecting to USB' ON; leave charge-only ADB OFF).",
      "Plug in USB, swipe down notification shade → change 'Charge only' to 'Transfer files (MTP)', then tap OK.",
    ],
  },
  {
    id: "huawei",
    brand: "Huawei",
    models: "Pura 70 / Mate / Nova (EMUI)",
    shortModels: "Pura 70 · Mate · Nova",
    importantStep3: true,
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number 7 times consecutively and enter your PIN.",
      "Go to Settings → System & updates → Developer options → turn ON USB debugging and 'Always prompt when connecting to USB' (leave charge-only ADB OFF).",
      "Plug in USB, swipe down notification shade → switch 'Charge only' to 'Transfer files (MTP)', then tap OK.",
    ],
  },
  {
    id: "infinix",
    brand: "Infinix",
    models: "GT 20 Pro / Note 40 / Hot 40 (XOS)",
    shortModels: "GT 20 · Note 40 · Hot",
    steps: [
      "Open Settings → My phone (or About phone on older models).",
      "Tap Build number 7 times and enter your PIN if prompted.",
      "Go back to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "tecno",
    brand: "TECNO",
    models: "Camon 30 / Pova 6 / Spark 20 (HiOS)",
    shortModels: "Camon · Pova · Spark",
    steps: [
      "Open Settings → My phone (or About phone).",
      "Tap Build number 7 times and enter your PIN until 'You are now a developer!' shows.",
      "Go to Settings → System → Developer options and toggle ON USB debugging.",
      "Plug in USB cable and tap Allow on the USB debugging dialog.",
    ],
  },
  {
    id: "itel",
    brand: "itel",
    models: "P55 / S24 / A70 (itel OS)",
    shortModels: "P55 · S24 · A70",
    steps: [
      "Open Settings → My phone (or About phone).",
      "Scroll down to Build number and tap it 7 times; enter PIN if prompted.",
      "Open Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap Allow on your phone.",
    ],
  },
  {
    id: "asus",
    brand: "ASUS",
    models: "ROG Phone 8 / Zenfone 11",
    shortModels: "ROG Phone · Zenfone",
    steps: [
      "Open Settings → System → About phone → Software information (or About phone directly).",
      "Tap Build number 7 times and confirm your PIN.",
      "Go back to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap 'Always allow from this computer' → OK.",
    ],
  },
  {
    id: "sony",
    brand: "Sony",
    models: "Xperia 1 VI / 5 V / 10 VI",
    shortModels: "Xperia 1 · 5 · 10",
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number at the bottom 7 times and enter your PIN.",
      "Go to Settings → System → Developer options (or Advanced → Developer options) and enable USB debugging.",
      "Plug in USB cable and tap Allow on the USB debugging prompt.",
    ],
  },
  {
    id: "nokia",
    brand: "Nokia / HMD",
    models: "HMD Pulse / Nokia G42 / XR21",
    shortModels: "Pulse · G42 · XR21",
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number 7 times until 'You are now a developer!' appears.",
      "Go to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "redmagic",
    brand: "RedMagic",
    models: "9 Pro / 8S Pro (REDMAGIC OS)",
    shortModels: "9 Pro · 8S Pro",
    steps: [
      "Open Settings and scroll to About phone (or Software info if hidden).",
      "Tap Build number 7 times and enter your PIN until Developer options unlock.",
      "Open System / System & updates → Developer options and toggle ON USB debugging.",
      "Plug in USB cable and accept the 'Allow USB debugging?' prompt.",
    ],
  },
  {
    id: "nubia",
    brand: "Nubia / ZTE",
    models: "Z60 Ultra / Neo 2 (MyOS)",
    shortModels: "Z60 Ultra · Neo 2",
    steps: [
      "Open Settings and tap About phone (or Software info if hidden).",
      "Tap Build number 7 times and enter your lock screen PIN.",
      "Open Settings → System / System & updates → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap Allow on the prompt.",
    ],
  },
  {
    id: "lava",
    brand: "Lava",
    models: "Agni 2 / Blaze / Storm",
    shortModels: "Agni 2 · Blaze · Storm",
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number 7 times until Developer options are enabled.",
      "Go to Settings → System → Developer options and toggle ON USB debugging.",
      "Plug in USB cable and tap 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "tcl",
    brand: "TCL",
    models: "TCL 50 / 40 NxtPaper",
    shortModels: "TCL 50 · 40",
    steps: [
      "Open Settings → System → About phone (or About phone directly).",
      "Tap Build number 7 times and enter your PIN if requested.",
      "Go to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap Allow on the prompt.",
    ],
  },
  {
    id: "fairphone",
    brand: "Fairphone",
    models: "Fairphone 5 / 4",
    shortModels: "Fairphone 5 · 4",
    steps: [
      "Open Settings and scroll down to About phone.",
      "Tap Build number 7 times and confirm your PIN.",
      "Go to Settings → System → Developer options and turn ON USB debugging.",
      "Plug in USB cable and tap 'Always allow from this computer' → Allow.",
    ],
  },
  {
    id: "lenovo",
    brand: "Lenovo",
    models: "Legion / Tab P12 / K14",
    shortModels: "Legion · Tab P12 · K14",
    steps: [
      "Open Settings → System → About phone/tablet (or About tablet directly).",
      "Tap Build number (or Software version on ZUI) 7 times until 'You are now a developer!' shows.",
      "Open Settings → System → Developer options and toggle ON USB debugging.",
      "Plug in USB cable and tap Allow on the USB debugging dialog.",
    ],
  },
  {
    id: "other",
    brand: "Other Android",
    models: "Any Android 5.0–15 Phone",
    shortModels: "Android 5.0–15",
    steps: [
      "Open Settings → About phone (or My phone / Software information).",
      "Tap Build number (or OS/Version number) 7 times and enter your PIN if prompted.",
      "Open Settings → System (or Additional settings) → Developer options → turn ON USB debugging.",
      "Plug in USB cable, choose 'Always allow from this computer', and tap Allow.",
    ],
  },
];

const QUICK_BRAND_IDS = [
  "samsung",
  "xiaomi",
  "redmi",
  "poco",
  "oneplus",
  "oppo",
  "realme",
  "vivo",
  "iqoo",
  "pixel",
  "motorola",
  "nothing",
];

function escapeHtml(s: string): string {
  return s
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export function initUsbGuide(): void {
  const pillsEl = document.querySelector<HTMLElement>("#usb-quick-pills");
  const searchEl = document.querySelector<HTMLInputElement>("#usb-brand-search");
  const select = document.querySelector<HTMLSelectElement>("#usb-brand-select");
  const activeMetaEl = document.querySelector<HTMLElement>("#usb-active-meta");
  const stepsList = document.querySelector<HTMLOListElement>("#usb-brand-steps");
  if (!select || !stepsList) return;

  let activeId = PHONE_USB_GUIDES[0].id;

  const populateSelect = (filterText: string) => {
    const q = filterText.trim().toLowerCase();
    const list = q
      ? PHONE_USB_GUIDES.filter((g) =>
          `${g.brand} ${g.models} ${g.shortModels}`.toLowerCase().includes(q),
        )
      : PHONE_USB_GUIDES;

    const effective = list.length > 0 ? list : [PHONE_USB_GUIDES[PHONE_USB_GUIDES.length - 1]];
    select.innerHTML = effective
      .map((g) => `<option value="${g.id}">${escapeHtml(g.brand)} (${escapeHtml(g.models)})</option>`)
      .join("");

    if (effective.some((g) => g.id === activeId)) {
      select.value = activeId;
    } else {
      activeId = effective[0].id;
      select.value = activeId;
    }
  };

  const renderPills = () => {
    if (!pillsEl) return;
    pillsEl.innerHTML = QUICK_BRAND_IDS.map((id) => {
      const g = PHONE_USB_GUIDES.find((x) => x.id === id);
      if (!g) return "";
      const isAct = g.id === activeId;
      return `<button type="button" class="usb-brand-pill${isAct ? " is-active" : ""}" data-usb-brand="${g.id}">${escapeHtml(g.brand)}</button>`;
    }).join("");

    pillsEl.querySelectorAll<HTMLButtonElement>("[data-usb-brand]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.usbBrand;
        if (!id) return;
        activeId = id;
        if (searchEl && searchEl.value) {
          searchEl.value = "";
          populateSelect("");
        } else {
          select.value = id;
        }
        renderSteps();
        renderPills();
      });
    });
  };

  const renderSteps = () => {
    const guide = PHONE_USB_GUIDES.find((g) => g.id === activeId) ?? PHONE_USB_GUIDES[0];
    if (activeMetaEl) {
      activeMetaEl.textContent = `${guide.brand}: ${guide.models}`;
    }
    stepsList.innerHTML = guide.steps
      .map((s, idx) => {
        const isImp = idx === 2 && Boolean(guide.importantStep3);
        return `<li class="usb-step-item${isImp ? " is-important" : ""}">
          <span class="usb-step-num">${idx + 1}</span>
          <span class="usb-step-body">${
            isImp ? `<span class="usb-imp-tag">Important</span> ` : ""
          }${escapeHtml(s)}</span>
        </li>`;
      })
      .join("");
  };

  populateSelect("");
  renderPills();
  renderSteps();

  select.addEventListener("change", () => {
    activeId = select.value;
    renderPills();
    renderSteps();
  });

  searchEl?.addEventListener("input", () => {
    populateSelect(searchEl.value);
    renderPills();
    renderSteps();
  });
}
