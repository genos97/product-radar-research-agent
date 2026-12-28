# Visual & Craft Review — `timeline-reel-2026` (v2)

## 1. Layout & Sync Updates (v2)
- **Lower-band card placement**: Moved `#hook-box`, `#hud-banner` + `#hud-card`, and `#finale-card` down to `y: 1350..1610` (`left: 64px, width: 830px`) so the entire India map view stays unobstructed across all 32 seconds (including full Delhi-to-Rameswaram view on the finale).
- **Removed bottom scrubber**: Deleted `#scrubber-box` (`FEB–DEC` progress bar) from `compositions/hud-overlay.html`.
- **Fixed HUD sync**: Removed the `+1.8s` offset in `hud-overlay.html` (`hf-seek` already passes global composition time), so `DEC 2026 · DEC 17 / DELHI NCR` aligns exactly with the Delhi beacon at `23.5s`.
- **Attribution**: Moved `Esri, Maxar, Earthstar Geographics` to `left: 48px, top: 64px` (`data-layout-ignore="true"`).

## 2. Measured vs. Inspected
- **Measured (`hyperframes check --json`)**: `errorCount: 0` across `lint`, `runtime`, `layout`, `contrast` (`28/28` passed), `craft` (`0` warnings), and `audio`.
- **Inspected visually (`read_file`)**: `snaps_v2/contact-sheet.jpg` and individual frames `frame-00-at-0s.png`, `frame-04-at-16s.png`, `frame-05-at-23.5s.png`, `frame-07-at-29.5s.png`.
- **Measured, not heard**: Audio loudness and SFX peaks verified via `hyperframes audio` (SFX-only, ready for native IG/YT music).

## 3. Warnings Kept on Purpose
- `outside_safe_zone` (18 layout warnings, bottom edge on `y: 1350..1610`): Kept intentionally per the user's explicit request to move the top overlay down so it does not block the map view.
