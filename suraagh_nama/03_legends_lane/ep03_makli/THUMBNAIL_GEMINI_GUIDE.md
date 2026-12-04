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


## PHASE 2 — Mode C (Ahmad's Wikipedia/Commons photos → analyse, then compose a simpler Makli plate)
Use this when you have several real Makli photos (attach 4–8 in ONE chat so Gemini sees them together). Two prompts, sent one after the other in the same chat.

**Step 1: analysis (do not generate yet)**
> I am attaching real photographs of the Makli Necropolis in Sindh, Pakistan. Do not generate any image yet. Study every photo and give me a numbered **inventory of the exact architectural and landscape elements** you can see, as a reference list I can reuse: for each element give (a) which photo(s) it appears in, (b) its shape and proportions (dome profile: round, flattened or ribbed; square base height vs dome height; number of pillars and arches on chhatris; roof type), (c) the stone colour and surface (honey/yellow sandstone, weathering, brick, tile fragments), (d) carving style (geometric, floral, honeycomb capitals, calligraphy bands), (e) the ground (dry plateau, scrub, gravel, small graves), (f) the horizon and sky in each photo. Then list the **five most photogenic, most recognisable elements** to feature in one wide image, and the elements that look generic and can be dropped. Keep it factual: describe only what is visible; if something is unclear, say so.

**Step 2: composition (simpler photo, exact elements)**
> Using ONLY the elements from your inventory and reproducing them exactly as in my photos (same dome profiles, same pillar counts, same stone colour, same carving, same weathering), create one simplified, clean 16:9 photorealistic image (2560×1440) of the Makli Necropolis at blue-violet dusk. Composition: horizon at exactly 55% of the frame height. **Foreground:** a few plain low graves and dry ground at lower-left with one tiny robed figure seen from behind. **Midground:** two or three of the most recognisable tombs from the inventory, placed at different distances so they overlap in depth (one large domed mausoleum at the right third, one open pillared chhatri at the left third, one smaller tomb between them), plus a low brick enclosure wall. **Background:** rows of smaller tombs fading into thin mist to the horizon (repeat the same shapes, do not invent new styles). One small warm lamp glowing at a shrine in the midground. Deep indigo sky with a thin amber glow at the horizon, cool light from the right, long soft shadows, subtle film grain. Do not add any structure that is not in my photos. No text, no watermark, no modern objects, no wires, no vehicles, no identifiable faces. Keep the lower-right 15% dark and simple, the top 30% clean dusk sky, and let the extreme left 15% fade into soft cool mist.

**Step 3: tighten (edit prompts, one at a time)**
- "Compare the dome in the centre with Photo 2: make its profile match exactly."
- "The chhatri has the wrong number of pillars; match Photo 4 (count them)."
- "Remove any element that does not appear in my photos."
- "Make it simpler: fewer tombs in the background, more empty space and mist."
- "Match the stone colour to Photo 1."
**Reject** any result where the arches melt, domes duplicate, or carving looks like random pattern; regenerate from Step 2.

**Photo rules (Wikipedia/Commons):** each Commons file has its own licence. CC0/public-domain is free; CC BY / CC BY-SA need credit (and BY-SA can require share-alike for adaptations, which is a risk for a composite: prefer CC0/PD or ask the author). Put the file name, author and licence in `ASSET_LOG.csv` and credit them in the video description. Prefer 4–6 photos from 2–3 different authors so the result is a new composition, not a copy of any one photo.
**If you paste the photos into this cloud chat**, I can write the exact inventory myself and tailor Step 2 to those tombs (which tomb is which, what to feature).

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
| Top | `1351 → 1840` | centred, y 6–150 | ~150 px | gradient #FFFDF0→#FFE08A→#FFB43A, outline #0B0614 (14–18 px at 1280 wide) |
| Sub-title (under years) | ٹھٹھہ: مٹ گیا | centred, y ≈ 160–300 | ~104 px | same gradient |
| Bottom | مکلی: آج بھی زندہ ہے | x 70–1000, y ≈ 520–680 | ~104 px | same gradient; keep right 250 px empty |
Rules: ≤ 3 text blocks · keep bottom-right 220×90 px empty (duration badge) · Nastaliq has tall ascenders: allow 1.9 line-height so it doesn't clip · test contrast over the busiest background.


## PHASE 3 — Gemini prompts (mix the two images, then text)
Attach BOTH finished images (Thatta = left plate, Makli = right plate) in one chat. Send 3A first, check, then 3B. Gemini often garbles Urdu (Nastaliq) letters, so after 3B check every letter; if anything is wrong use the local-text fallback below.

**3A: mix (no text)**
> Merge the two attached images into ONE seamless 16:9 image (2560×1440). Use the warm golden Thatta image for the left side and the cool blue-violet Makli image for the right side, joined along a slanted seam running from the top at about x=52% down to the bottom at about x=46%. At the seam the warm city dissolves into dusty haze and cool mist, as if time is passing from left to right, and a thin pale-gold line of light follows the seam. Keep both scenes exactly as they are: do not redraw or change any building, tomb, boat or person. Keep one continuous horizon at exactly 55% of the frame height. Match grain and contrast between the two halves, but keep warm light on the left and cool light on the right. A few golden dust particles drift from left to right across the seam. No text, no letters, no numbers, no watermark, no new objects. Keep the lower-right 15% dark and simple and the top 30% clean sky.

**3B: add the text (only after 3A looks right) — layout v2 (Ahmad): 3 text blocks, much bigger**
> First analyse the background of the merged image: note the colour and brightness of the sky behind the top-centre text (warm amber on the left half, deep indigo on the right half, a bright seam in the middle) and of the dark ground behind the bottom text. Then add the text below, choosing fills that contrast strongly with what is directly behind each line. Use a **warm cream-to-gold vertical gradient fill (#FFFDF0 at top, #FFE08A middle, #FFB43A bottom)**, a **thick near-black outline (#0B0614, about 6% of the text height)** and a soft dark drop shadow, so the text stays readable over both the bright amber side and the dark indigo side, and at tiny sizes. Make the text LARGE. Do not change anything else in the image.
> 1. **Top centre**, very large bold condensed sans-serif numerals, taking about 45% of the image width and the top 20% of the frame: `1351 → 1840` (the arrow may be pure white or gold).
> 2. **Directly under it, centred**, large Urdu Nastaliq calligraphy, about 70% of the height of the numerals, same gradient and outline: `ٹھٹھہ: مٹ گیا`
> 3. **Bottom centre-left**, very large Urdu Nastaliq calligraphy, same gradient and outline, ending before the last 18% of the width so the **bottom-right corner (about 220×90 px at 1280×720) stays completely empty**: `مکلی: آج بھی زندہ ہے`
> Write the Urdu exactly as given, letter for letter, right-to-left, with correct joining and dots; do not translate or change any word. Do not add any other text, logo or watermark. Leave generous space above and below the Nastaliq lines so the tails do not clip.

**3C: fix wrong text (repeat until exact)**
- "The second line must read exactly: ٹھٹھہ: مٹ گیا. Correct only that line."
- "The bottom line must read exactly: مکلی: آج بھی زندہ ہے. Correct only that line."
- "Make all text 20% larger and thicker so it is readable at 168×94 pixels."
- "The year range must read exactly 1351 → 1840."
- "The text is hard to read over the bright seam; darken the outline and brighten the fill behind it, change nothing else."
**Colour logic (why this gradient):** the top text sits across a bright amber sky (left) and dark indigo (right): a bright cream-gold fill with a near-black outline reads on both. The bottom text sits on dark ground/graves: the same bright fill pops even more. One gradient for all three lines keeps the thumbnail unified. If the background changes (e.g., a darker left half), keep the fill bright and thicken the outline; do not use blue or purple text.

**Fallback (recommended for the FINAL file):** ask Gemini only for 3A, then add the text locally (Noto Nastaliq Urdu Bold + Anton, positions in the table above). Local text is always spelled correctly and sharper. Use Gemini's text only as a layout reference.
**Final checks:** spell every Urdu word aloud against the script; confirm numerals; confirm bottom-right empty; view at 168×94; save as PNG 1280×720 (under 2 MB for YouTube).

## QC checklist (before locking)
1. Horizons match and the seam looks like one world (not two stickers). 2. Light direction consistent: warm from left, cool from right. 3. Tombs/domes look like real Makli (compare with 3 real photos), no melted arches or extra domes. 4. Thatta has no 17th-century elements (no blue tiles, no Shah Jahan-style mosque). 5. No text/logos/watermark artefacts. 6. No faces. 7. At **168×94** the year range and both labels are readable. 8. Phone and TV preview check. 9. Make the T2 variant (`کتنی قبریں؟ / کوئی نہیں جانتا`) on the same plate for A/B. 10. Log prompts and chosen variants in `ASSET_LOG.csv`.

## Tips for Gemini image tools
- Say "16:9" and the exact size; if it returns another ratio, ask "extend/outpaint to 16:9, keep content". - Ask for 4–6 variants, change one element at a time. - Reference photos beat adjectives: always attach real Makli photos. - If it adds text or a watermark, use the edit prompt to remove it, or retouch locally. - Keep generated files local (public repo rule); commit only prompts.
