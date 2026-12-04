# Ep 3 — Thumbnail T1 — 3-phase Gemini workflow (Thatta · Makli · blend + text)

Locked title: `1351 The Rise and Fall of Thatta Sindh | Living Dead city Makli`. Layout: `thumbnail_mockup_T1.png`.

## Honest approach (what gives the most real, mysterious, grounded result)
1. **Left half (Thatta 1351) is a reconstruction.** No picture of Thatta in 1351 exists, so any image is interpretive. Aim for **"cinematic matte-painting realism"** (photographic light and materials, painterly edges), not a fake photograph. Label it "illustration/reconstruction" in the video where it first appears. This keeps the channel rule (legend/period = painted; evidence = real) and avoids a misleading "photo of the past".
2. **Right half (Makli today) should be REAL if you can.** Best result: a **licensed real dusk/aerial photo** (see `ASSET_SOURCING.md`) graded in the same palette. If none is licensed, generate it, but use real Makli tomb photos as **reference** so domes, chhatris and carved stone look right (Gemini invents architecture if left alone).
3. **Never ask Gemini to write the Urdu.** Text is added locally (Noto Nastaliq Urdu, or your Nastaliq font).
4. **Match the two images before blending**: same horizon height, same camera height, same grain, opposite light colour (warm left, cool right). This matters more than detail.

## Shared "look bible" (paste at the top of EVERY prompt)
> 16:9 landscape, final image 2560×1440. Camera: 35 mm lens look, eye-level slightly low, horizon line at exactly 55% of image height (this is critical, the image will be merged with another). Cinematic matte-painting realism: photographic materials and light, subtle film grain, soft atmospheric haze, no oversharpening, no HDR look. No text, no letters, no numbers, no logos, no watermark, no modern objects (no wires, cars, signs, plastic), no identifiable faces (people only as tiny distant silhouettes or from behind). Keep the **lower-right 15%** of the frame dark and simple (empty ground/shadow). Keep the **top 30%** clean sky for large text.

## PHASE 1 — Thatta at its height (LEFT half)
**Prompt 1 (main):**
> [look bible] A wealthy 14th-century river-delta capital on the Indus, seen from the river at late-afternoon golden hour. In the middle distance, a fortified city of sandstone and baked-brick: crenellated walls, a great arched gate, flat-roofed multi-storey houses with wooden balconies, and one large domed mosque with a slender minaret (plain early-Sultanate style, carved stone, no blue tiles, no 17th-century decoration). On the foreground water, wooden river boats with triangular lateen sails and a busy stone quay with bales and clay jars, tiny distant figures in turbans and long cotton robes. A camel caravan on the bank at left. Warm low sun from the **left**, long amber shadows, dust haze, a few cooking-smoke threads, a huge soft glowing sky. Rich amber, ochre and terracotta palette. Depth in layers: foreground boats, midground quay and walls, background dome and haze. **The extreme right 20% of the image dissolves into pale dusty haze and empty warm sky** (so it can fade into a darker image). Mood: prosperous, alive, slightly elegiac, as if about to be lost.
**Variations to request:** (a) more river/boats, (b) more caravan/gate, (c) wider with sky, (d) lower sun with stronger rays. Generate 6, keep 2.
**Fix-up edit prompts (use "edit this image"):**
- "Remove any text, letters or signs."
- "Make the right edge fade into pale dusty haze, no buildings in the last 20%."
- "Lower the horizon to 55% of the frame height without changing the city."
- "Make the dome plain sandstone, remove any blue tiles."
- "Make the people tiny and faceless."

## PHASE 2 — Makli today (RIGHT half)
**Mode A (best): real photo → relight.** Upload a licensed real photo of Makli (tombs, domes, chhatris). Prompt:
> Keep every structure, dome, chhatri and carving exactly as in the photo (do not add, remove or redesign any tomb). Relight the scene as blue-violet dusk after sunset: deep indigo sky with a faint amber glow on the horizon, cool shadows, a soft mist in the distance, subtle film grain. Add one small warm lamp glowing at a shrine in the mid-ground. Extend the tomb field to the horizon at exactly 55% frame height, 16:9, 2560×1440. No text, no people except one tiny distant silhouette from behind, no modern objects, no wires, no vehicles. Keep the lower-right 15% dark and simple, the top 30% clean dusk sky. The extreme **left** 15% fades into soft cool mist.
**Mode B (if no licensed photo): generate with reference.** Upload 2–4 real Makli photos as style/architecture reference, then:
> [look bible] The Makli necropolis in Sindh at blue-violet dusk: a vast stony plateau covered to the horizon with hundreds of yellow-sandstone tombs, domed mausolea on square bases, open pillared chhatris, carved stone panels, low brick enclosure walls, scattered ordinary graves in the foreground. Use the architecture of the reference photos exactly (proportions, domes, carving), do not invent a new style. A huge cool indigo sky fading to a thin amber line at the horizon, thin low mist among the tombs, one small warm lamp glowing at a shrine in the mid-ground, one tiny robed figure seen from behind at lower-left among the graves. Quiet, ancient, mysterious, slightly eerie but beautiful. Cool light from the **right/above**, long soft shadows. The extreme left 15% fades into soft cool mist.
**Variations:** (a) deeper indigo, (b) more mist, (c) closer foreground graves, (d) tomb silhouette larger at right. Generate 6, keep 2.
**Fix-up edits:** "Keep the tombs, but add mist between rows." · "Make the sky darker and cooler, keep the amber horizon line thin." · "Remove any text or signs." · "Make the dome shape rounder / flatter like the reference."

## PHASE 3 — Mix + text
### 3a. Blend (two ways; try A first)
**A. Local composite (most control):** Photopea / Photoshop / Affinity / Krita.
1. Canvas 2560×1440. Place Thatta (left) and Makli (right) so both horizons sit at y = 792 px (55%).
2. Make a slanted seam: line from (1330, 0) to (1190, 1440). Use a layer mask on Makli with a 200 px soft gradient along the seam so Thatta's haze fades into Makli's mist.
3. Add a **seam light**: a thin pale-gold slanted glow (3–6% opacity strip + 40 px blur) along the seam to read as "time cut".
4. Grade both with one colour lookup: lift shadows to a shared deep brown-violet, add the same film grain (4–6%) and a faint vignette. Warm left, cool right stays.
5. Add dust particles drifting from left to right across the seam (stock overlay, screen mode, 20%).
**B. Gemini blend:** upload both finished images and prompt:
> Merge these two images into one 16:9 composition: the warm golden image on the left half and the cool blue-violet image on the right half, joined along a slanted glowing seam from upper-center to lower-left of center. The warm city dissolves into dusty haze and mist at the seam, as if time is passing from left to right. Keep both scenes exactly as they are (do not redraw the buildings or tombs), keep the horizon continuous at 55% height, add a thin pale-gold light line at the seam. No text, no new objects, lower-right 15% stays dark, top 30% stays clean sky.
Gemini may redraw details: inspect and reject if domes/tombs changed.

### 3b. Text (always local, 2560×1440 then export 1280×720)
Font: Noto Nastaliq Urdu Bold (or your Nastaliq); numerals: Anton (or a heavy condensed sans). Everything white with 4 px black outline + soft dark shadow.
| Element | Content | Position (on 1280×720) | Size | Colour |
|---|---|---|---|---|
| Top | `1351 → 1840` | centred, y 14–140 | ~128 px (cap height) | white, arrow gold (#FFD45A) |
| Left label | ٹھٹھہ: مٹ گیا | x 20–580, y ≈ 380–520 | ~76 px | warm cream (#FFE2A0) |
| Right label | مکلی: آج بھی زندہ | x 660–1260, y ≈ 380–520 | ~76 px | cool ice-blue (#BFE6FF) |
| Bottom | چار بادشاہتیں، ایک پہاڑی | x 170–760, y ≈ 655–700 | ~42 px | white |
Rules: ≤ 3 text blocks · keep bottom-right 220×90 px empty (duration badge) · Nastaliq has tall ascenders: allow 1.9 line-height so it doesn't clip · test contrast over the busiest background.

## QC checklist (before locking)
1. Horizons match and the seam looks like one world (not two stickers). 2. Light direction consistent: warm from left, cool from right. 3. Tombs/domes look like real Makli (compare with 3 real photos), no melted arches or extra domes. 4. Thatta has no 17th-century elements (no blue tiles, no Shah Jahan-style mosque). 5. No text/logos/watermark artefacts. 6. No faces. 7. At **168×94** the year range and both labels are readable. 8. Phone and TV preview check. 9. Make the T2 variant (`کتنی قبریں؟ / کوئی نہیں جانتا`) on the same plate for A/B. 10. Log prompts and chosen variants in `ASSET_LOG.csv`.

## Tips for Gemini image tools
- Say "16:9" and the exact size; if it returns another ratio, ask "extend/outpaint to 16:9, keep content". - Ask for 4–6 variants, change one element at a time. - Reference photos beat adjectives: always attach real Makli photos. - If it adds text or a watermark, use the edit prompt to remove it, or retouch locally. - Keep generated files local (public repo rule); commit only prompts.
