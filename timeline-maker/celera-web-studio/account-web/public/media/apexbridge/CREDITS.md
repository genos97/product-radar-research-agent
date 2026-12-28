# ApexBridge Product Page Media & Asset Credits

## Demo App Captures (Real ApexBridge UI)
Captured from `ApexBridge.exe --demo` via `scripts/media/capture_demo.ps1` and encoded with `ffmpeg` + `sharp` (`2026-12-03`):
- `hero-ui.mp4`, `hero-ui.webm`, `hero-ui-poster.avif`, `hero-ui-poster.webp`
- `keymap-studio.mp4`, `keymap-studio.webm`, `keymap-studio-poster.avif`, `keymap-studio-poster.webp`
- `scripts.mp4`, `scripts.webm`, `scripts-poster.avif`, `scripts-poster.webp`
- `creator-ui.mp4`, `creator-ui.webm`, `creator-ui-poster.avif`, `creator-ui-poster.webp`
- `apps-files.mp4`, `apps-files.webm`, `apps-files-poster.avif`, `apps-files-poster.webp`
- `gamepad.mp4`, `gamepad.webm`, `gamepad-poster.avif`, `gamepad-poster.webp`
- `tuning.mp4`, `tuning.webm`, `tuning-poster.avif`, `tuning-poster.webp`
- `onboarding-1.avif/.webp`, `onboarding-2.avif/.webp`, `onboarding-3.avif/.webp`
- `pro-locks.avif/.webp`, `demo-poster.avif/.webp`

## AI-Generated Still Art
- `playground-bg.avif`, `playground-bg.webp`
  - Tool: Antigravity `image-generator`
  - Date: `2026-12-03`
  - Prompt: *"A dark, sleek, abstract futuristic backdrop image for a smartphone screen mockup (vertical portrait 9:16 aspect ratio). Deep obsidian-navy (#0a0d13) background with flowing cyan (#00d4ff) and cool slate-blue abstract light ribbons, geometric depth-of-field bokeh, and minimal atmospheric energy waves. Strictly no text, letters, logos, UI, game characters, or people."*
- `demo-game-bg.png` (composited inside the real `ApexBridge.exe --demo` Keymap Studio canvas behind the live HUD controls)
  - Tool: Antigravity `image-generator`
  - Date: `2026-12-03`
  - Prompt: *"16:9 landscape original stylized 3D mobile tactical action-arena gameplay screenshot: futuristic twilight rooftop courtyard arena with dark-blue/teal architecture, warm amber horizon glow, glowing cyan energy barriers, and an original armored cyber-ranger in third-person view with subtle generic touch-control silhouettes. Strictly no text, logos, or third-party game likeness."*

## AI Lifestyle Video Clips
Generated in Google Flow (`2026-12-03`, Nano Banana Pro for R1 reference image; Omni 1.2 Flash 15s 16:9 with R1 attached) and graded/encoded with `scripts/media/ai_clips.ps1` + `ffmpeg` (full prompts in `account-web/media-src/ai/PROMPTS.md`):
- `hero-ai.mp4`, `hero-ai.webm`, `hero-ai-poster.avif`, `hero-ai-poster.webp` (seamless loop + `gblur=sigma=4`)
- `mirror.mp4`, `mirror.webm`, `mirror-poster.avif`, `mirror-poster.webp`
- `aim-fire.mp4`, `aim-fire.webm`, `aim-fire-poster.avif`, `aim-fire-poster.webp`
- `creator.mp4`, `creator.webm`, `creator-poster.avif`, `creator-poster.webp`
- `screenoff.mp4`, `screenoff.webm`, `screenoff-poster.avif`, `screenoff-poster.webp`
- `audio.mp4`, `audio.webm`, `audio-poster.avif`, `audio-poster.webp`
- `setup.mp4`, `setup.webm`, `setup-poster.avif`, `setup-poster.webp`

## Open Graph Social Card
- `og-image.png` (`1200x630`): Built from `scripts/media/og-template.html` combining Celera logo, headline, and real `hero-ui-poster.webp` capture (`2026-12-03`).

## Fonts, Icons & Libraries
- **Plus Jakarta Sans** — SIL Open Font License 1.1
- **JetBrains Mono** — SIL Open Font License 1.1
- **Lucide Icons** (inline SVGs) — ISC License
- **motion** — MIT License
- **lite-youtube-embed** — MIT License
- **sharp** (build-time image conversion) — Apache-2.0 License
