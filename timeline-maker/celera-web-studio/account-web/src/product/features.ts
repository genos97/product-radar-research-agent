export type Tier = "free" | "pro";

export interface Feature {
  id: string;
  title: string;
  blurb: string;
  bullets: string[];
  tier: Tier;
  beta?: boolean;
  gateIds?: string[];
  media: {
    video?: string;
    pairVideo?: string;
    poster: string;
    pairPoster?: string;
    alt: string;
  };
}

export interface ComparisonRow {
  id: string;
  label: string;
  freeDesc: string;
  proDesc: string;
  gateId?: string;
}

export const FEATURES: Feature[] = [
  {
    id: "mirror",
    title: "Smooth, low-latency mirroring",
    blurb: "See your real Android screen on Windows with GPU decoding and 60, 90, or 120 fps options.",
    bullets: [
      "USB or same-network Wi-Fi mirroring",
      "60 / 90 / 120 fps preset options",
      "Hardware-accelerated GPU video decoding",
    ],
    tier: "free",
    media: {
      video: "/media/apexbridge/mirror",
      pairVideo: "/media/apexbridge/hero-ui",
      poster: "/media/apexbridge/mirror-poster.avif",
      pairPoster: "/media/apexbridge/hero-ui-poster.avif",
      alt: "Phone plugged into PC with ApexBridge mirroring live",
    },
  },
  {
    id: "keymap",
    title: "Keymap Studio",
    blurb: "Drag touch controls onto your screen and bind any key or mouse button. Free includes 1 custom config plus shipped presets; Pro adds unlimited configs.",
    bullets: [
      "Visual drag-and-drop control palette",
      "Free: 1 custom config + shipped presets",
      "Pro: unlimited custom configs",
    ],
    tier: "free",
    gateIds: ["profiles_unlimited"],
    media: {
      video: "/media/apexbridge/keymap-studio",
      poster: "/media/apexbridge/keymap-studio-poster.avif",
      alt: "ApexBridge Keymap Studio overlay and control palette",
    },
  },
  {
    id: "aim",
    title: "Aim lock and fire modes",
    blurb: "Lock your mouse for smooth camera look and bind left-click to fire, with instant cursor toggle.",
    bullets: [
      "Dedicated Aim Lock / Cursor toggle",
      "Left-click fire binding while aimed",
      "Clean HUD indicator for active mode",
    ],
    tier: "free",
    media: {
      video: "/media/apexbridge/aim-fire",
      pairVideo: "/media/apexbridge/hero-ui",
      poster: "/media/apexbridge/aim-fire-poster.avif",
      pairPoster: "/media/apexbridge/hero-ui-poster.avif",
      alt: "Mouse and keyboard aim-lock control close-up",
    },
  },
  {
    id: "scripts",
    title: "Scripts (macros)",
    blurb: "Build multi-step tap and wait sequences with the Guided Script editor and bind them to a single key.",
    bullets: [
      "Guided Script editor with tap and wait steps",
      "Reorderable macro steps and delays",
      "Trigger reliably from one keybind",
    ],
    tier: "pro",
    gateIds: ["scripts"],
    media: {
      video: "/media/apexbridge/scripts",
      poster: "/media/apexbridge/scripts-poster.avif",
      alt: "ApexBridge Guided Script macro editor",
    },
  },
  {
    id: "creator",
    title: "Record and stream",
    blurb: "Capture MP4 + AAC gameplay directly inside ApexBridge or open a clean feed window for OBS with Streamer mode.",
    bullets: [
      "In-app hardware MP4 / AAC recording",
      "Clean OBS feed window without HUD clutter",
      "Streamer mode hides overlays on capture",
    ],
    tier: "pro",
    gateIds: ["recording", "streaming"],
    media: {
      video: "/media/apexbridge/creator",
      pairVideo: "/media/apexbridge/creator-ui",
      poster: "/media/apexbridge/creator-poster.avif",
      pairPoster: "/media/apexbridge/creator-ui-poster.avif",
      alt: "Creator desk setup paired with ApexBridge recording and clean-feed window",
    },
  },
  {
    id: "audio",
    title: "Phone sound on your PC",
    blurb: "Route your Android phone's audio directly to your PC headphones or speakers with low-latency WASAPI playback.",
    bullets: [
      "Listen on PC headphones while playing",
      "Low-latency WASAPI audio output",
      "Requires Android 11 or newer",
    ],
    tier: "pro",
    gateIds: ["phone_audio"],
    media: {
      video: "/media/apexbridge/audio",
      pairVideo: "/media/apexbridge/creator-ui",
      poster: "/media/apexbridge/audio-poster.avif",
      pairPoster: "/media/apexbridge/pro-locks.avif",
      alt: "Playing with PC headphones while phone audio routes to Windows",
    },
  },
  {
    id: "screenoff",
    title: "Phone screen off while you play",
    blurb: "Keep your phone display completely dark to save battery and reduce heat while your PC monitor keeps mirroring.",
    bullets: [
      "Turns off physical phone screen",
      "Reduces phone battery drain and heat",
      "PC monitor continues mirroring normally",
    ],
    tier: "pro",
    gateIds: ["screen_off"],
    media: {
      video: "/media/apexbridge/screenoff",
      pairVideo: "/media/apexbridge/creator-ui",
      poster: "/media/apexbridge/screenoff-poster.avif",
      pairPoster: "/media/apexbridge/pro-locks.avif",
      alt: "Phone screen dark while PC monitor continues mirroring",
    },
  },
  {
    id: "gamepad",
    title: "Controller support",
    blurb: "Map XInput controllers to touch controls or pass controller input straight through with UHID.",
    bullets: [
      "XInput controller-to-touch mapping",
      "Visual controller mapping screen",
      "Early beta, improving every release",
    ],
    tier: "pro",
    beta: true,
    gateIds: ["gamepad"],
    media: {
      video: "/media/apexbridge/gamepad",
      poster: "/media/apexbridge/gamepad-poster.avif",
      alt: "ApexBridge controller mapping drawer",
    },
  },
  {
    id: "apps",
    title: "Apps and Files",
    blurb: "Launch any installed Android app from the PC drawer or drag and drop files straight onto your phone.",
    bullets: [
      "App drawer launches phone apps from PC",
      "Drag-and-drop file transfer onto the window",
      "Desktop typing support built in",
    ],
    tier: "free",
    media: {
      video: "/media/apexbridge/apps-files",
      poster: "/media/apexbridge/apps-files-poster.avif",
      alt: "ApexBridge Apps drawer and drag-and-drop file transfer",
    },
  },
  {
    id: "tuning",
    title: "Fine-tuning",
    blurb: "Dial in manual FPS, bitrate, resolution, low-delay video modes, and advanced keymap physics sliders.",
    bullets: [
      "Manual FPS, Mbps bitrate, and max size",
      "Fast / Low Delay / VSync & codec selection",
      "Accel cap, power, walk radius & delay sliders",
    ],
    tier: "pro",
    gateIds: ["stream_tuning", "advanced_video", "advanced_tuning"],
    media: {
      video: "/media/apexbridge/tuning",
      poster: "/media/apexbridge/tuning-poster.avif",
      alt: "ApexBridge stream tuning and advanced video controls",
    },
  },
  {
    id: "account",
    title: "Celera account",
    blurb: "Sign in once from the desktop app to link your PC, manage connected devices on the web, and activate Pro.",
    bullets: [
      "Free features never require an account",
      "Sign in once with browser hand-off",
      "Manage or revoke connected PCs online",
    ],
    tier: "free",
    media: {
      poster: "/media/apexbridge/pro-locks.avif",
      alt: "Celera account and ApexBridge device status",
    },
  },
];

export const FREE_VS_PRO_ROWS: ComparisonRow[] = [
  { id: "mirroring", label: "Real-time USB & Wi-Fi mirroring", freeDesc: "Included", proDesc: "Included" },
  { id: "aim", label: "Aim lock, fire mode & HUD", freeDesc: "Included", proDesc: "Included" },
  { id: "apps", label: "Apps drawer, files & desktop typing", freeDesc: "Included", proDesc: "Included" },
  { id: "profiles_unlimited", label: "Custom game configs", freeDesc: "1 custom + presets", proDesc: "Unlimited configs", gateId: "profiles_unlimited" },
  { id: "scripts", label: "Scripts (macros)", freeDesc: "Pro only", proDesc: "Guided editor & runtime", gateId: "scripts" },
  { id: "phone_audio", label: "Phone audio on PC", freeDesc: "Pro only", proDesc: "WASAPI (Android 11+)", gateId: "phone_audio" },
  { id: "screen_off", label: "Phone screen-off mode", freeDesc: "Pro only", proDesc: "Included", gateId: "screen_off" },
  { id: "recording", label: "In-app video recording", freeDesc: "Pro only", proDesc: "MP4 / AAC capture", gateId: "recording" },
  { id: "streaming", label: "OBS Clean Feed & Streamer mode", freeDesc: "Pro only", proDesc: "Included", gateId: "streaming" },
  { id: "advanced_video", label: "Advanced video engine & codecs", freeDesc: "Default mode", proDesc: "Fast / Low Delay / VSync", gateId: "advanced_video" },
  { id: "stream_tuning", label: "Manual FPS, bitrate & resolution", freeDesc: "Presets only", proDesc: "Manual sliders", gateId: "stream_tuning" },
  { id: "advanced_tuning", label: "Advanced keymap physics sliders", freeDesc: "Standard", proDesc: "Accel, Power, Walk Radius", gateId: "advanced_tuning" },
  { id: "gamepad", label: "Controller support (beta)", freeDesc: "Pro only", proDesc: "XInput & UHID", gateId: "gamepad" },
];
