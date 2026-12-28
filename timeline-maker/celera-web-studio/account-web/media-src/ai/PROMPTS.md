# Gemini Video Prompts — ApexBridge Product Page

## Owner Steps

1. Open Gemini's video generator (Veo — in the Gemini app's video tool or Google Flow).
2. Settings: **16:9 landscape, highest quality available, 15 seconds** if offered.
   - If the tool only makes **8-second** clips, run each prompt twice: once as **`PART A – seconds 0–8`** (beats 1–2) and once as **`PART B – continue the same shot, seconds 8–15`** (beats 2–3). `scripts/media/ai_clips.ps1` joins them automatically.
3. Paste the **World bible first**, then the shot prompt. Put the **Avoid** line in the negative-prompt box if one exists.
4. Make 2–3 takes per prompt and keep the most realistic one. Check: no readable text, no logos, nothing resembling a real game, hands with five normal fingers, natural motion.
5. Download as MP4. Save to `account-web/media-src/ai/<id>.mp4` (or `<id>-a.mp4` + `<id>-b.mp4` for split clips).
6. If the tool accepts a **reference image**, first generate still **R1** and attach it to every video prompt so Alex and the desk stay consistent.
7. **Rights & watermarks**: confirm your Gemini plan allows commercial use and exports clean files (never crop or blur a watermark if terms forbid it).

---

## World bible (paste before every prompt)

> Photorealistic live-action footage, as if shot on a professional cinema camera with a 35 mm lens, 24 fps, natural motion blur, realistic skin texture, realistic reflections and light falloff. Setting: a modern, tidy gaming desk in a city apartment at night; dark charcoal walls; a thin cyan LED strip glowing softly behind the desk; a warm desk lamp on the left; a potted plant out of focus in the background. Devices: a 27-inch black monitor with very thin bezels and no logo; a black low-profile mechanical keyboard with soft white backlight and keycaps without visible letters; a black wireless mouse on a large dark mousepad; a black Android smartphone with no visible logo, in a slim matte black case, standing in landscape on a small black phone stand to the left of the keyboard, connected to the PC by a braided black USB-C cable. Person: Alex, a white man in his mid-20s, short brown hair, light stubble, charcoal-grey hoodie, calm and focused. Every screen shows only abstract, colourful, fast-moving light and shapes, slightly out of focus – never readable text, interface elements, game characters or logos. Audio: quiet room tone and soft keyboard and mouse clicks only; no music, no speech.

## Avoid (negative prompt)

> readable text, letters, numbers, logos, brand names, watermarks, subtitles, user interfaces, real video-game characters, extra or distorted fingers, warped keyboards, flicker, morphing objects.

---

## R1 – reference still (image tool)

> Same world bible. One photorealistic still: a medium shot of Alex seated at the desk, three-quarter view from his right, both hands on the keyboard and mouse, the monitor glowing with abstract colourful light, the phone on its stand lit by the same colours.

---

## V1 `hero-ai` (15 s, hero background loop)

> Locked-off medium-wide shot from behind Alex's right shoulder, slightly above eye level; the camera never moves. Beat 1 (0–5 s): Alex sits relaxed, hands resting on the keyboard and mouse; the monitor and the phone on its stand glow with the same moving abstract colours. Beat 2 (5–10 s): he leans in; his fingers press keys on the left of the keyboard and the mouse makes quick, small flicks; the colours on both screens sweep and pulse together. Beat 3 (10–15 s): he settles back into exactly the starting posture, hands resting as at the start, so the clip can loop. Cyan rim light from the LED strip on his shoulders and hair, warm lamp fill from the left, deep cinematic shadows.

## V2 `mirror` (15 s)

> Close-up starting on the phone on its stand, shallow depth of field, slow dolly-in. Beat 1 (0–5 s): Alex's hand plugs the braided USB-C cable into the phone, and the phone screen glows with moving abstract colours. Beat 2 (5–10 s): rack focus from the phone to the monitor behind it; the monitor lights up and shows the same moving colours in perfect sync with the phone. Beat 3 (10–15 s): both of his hands move onto the keyboard and mouse in the foreground while the patterns on the phone and monitor keep moving in sync. Cool cyan light and warm lamp light, rich contrast.

## V3 `aim-fire` (15 s)

> Macro close-up at desk level on Alex's right hand on the black mouse, very shallow depth of field, the monitor glow as soft colourful bokeh behind. Beat 1 (0–5 s): small, precise mouse movements, index finger resting on the left button. Beat 2 (5–10 s): a fast flick to the right and two crisp left clicks; the mousepad texture and the mouse's subtle reflections are visible. Beat 3 (10–15 s): a slow pan left to his left hand on the keyboard, fingers tapping four keys on the left side in a quick rhythm. Cyan rim light on his knuckles.

## V4 `creator` (15 s)

> Medium shot facing Alex at a streaming setup: a podcast microphone on a black boom arm in front of him, a small black webcam on top of the monitor with a tiny red indicator light, a soft key light from the right. Beat 1 (0–5 s): he adjusts the microphone and smiles at the webcam. Beat 2 (5–10 s): he talks animatedly towards the webcam while playing, lips moving, no audible speech; the monitor behind shows soft out-of-focus colourful motion. Beat 3 (10–15 s): he gives the webcam a quick thumbs-up while the red indicator light glows steadily. Slow push-in. No chat windows, no on-screen text.

## V5 `screenoff` (15 s)

> Shot from slightly above the desk at 45 degrees: the phone on its stand sharp in the foreground, the monitor soft in the background; slow slide to the right. Beat 1 (0–5 s): the phone screen shows bright moving colours, the same as the monitor. Beat 2 (5–10 s): the phone screen smoothly fades to complete black and stays dark, as if switched off, while the monitor keeps showing bright moving colours. Beat 3 (10–15 s): Alex's hands keep playing on the keyboard and mouse; the phone stays dark and still while the monitor keeps moving. Calm, premium mood.

## V6 `audio` (15 s)

> Medium close-up of Alex from the front-left, the monitor glow lighting his face with shifting colours. Beat 1 (0–5 s): he picks up black over-ear headphones from the desk. Beat 2 (5–10 s): he puts them on and his expression turns to delighted focus, with a small nod to the rhythm. Beat 3 (10–15 s): he goes back to playing, head moving slightly to the beat, while the phone on its stand stays silent in the foreground. Audio: a muffled game soundtrack as heard through headphones, no speech.

## V7 `setup` (15 s)

> Wide shot of the empty desk; the camera slowly arcs from left to right. Beat 1 (0–5 s): Alex walks in and sets the phone into the stand in landscape. Beat 2 (5–10 s): he plugs in the USB-C cable and the monitor wakes up with soft moving colours. Beat 3 (10–15 s): he pulls the chair in, sits down and places his hands on the keyboard and mouse, ready to play. City lights faintly visible through a window behind.
