# Ep 3 — Makli — DYNASTY VISUAL BIBLE (periods, look, Gemini prompts)

**Status of this document:** STYLE GUIDANCE from general art-history knowledge, **not verified research**. When you pick a reference painting, check its caption/date; do not claim "this is how X dressed" on screen. Label generated images "illustration" at first use.

## Global rules for every generated image
- Style: **painted miniature / illuminated-manuscript idiom**, warm earthy palette matched to the channel look (see `PRODUCTION_SYSTEM/CHANNEL_BIBLE.md`), consistent grain and light across all scenes. 16:9, 4K if the tool allows.
- **No real king's face.** Show backs, silhouettes, hands, distance, helmets, turbans from behind. **No text/lettering in the image.** No gore.
- Same character = same outfit/colour every time (use a fixed "character card" per dynasty below).
- Every image has a **life layer plan** (dust, flag cloth, water, smoke, torch flicker) for tier B; keep sky/background separable.
- Generate **3 variants per scene**, pick one, log prompt + variant in `ASSET_LOG.csv`.
- Generated files stay local (public repo rule).

## 1. Samma (Kachh Rajputs → Sindhi rulers, c.1351–1520) — Thatta on the Indus
**Look:** river-delta kingdom: reed and brick, boats on the Indus, bazaars, sandstone-yellow city, Sultanate-era court. **Dress (guidance):** pagri/turban with tail, long jama or angarkha, sash, light cotton, darker cloak for courts; women with ajrak-like block-printed shawls (Sindhi idiom, keep generic). **Physique:** lean, riders. **War:** light cavalry, swordsmen with round shields, spears, bows; river boats. **Buildings:** brick/sandstone, Hindu-temple-like carved stonework (Cousens on Jam Nizamuddin's tomb), unfinished-dome look for Nizamuddin's tomb.
**Reference search:** Sultanate-era manuscripts (e.g. Persian/Indian 14th–15th c. illustrated texts), Rajput/Gujarat/Sindh regional painting. No contemporary Samma royal portraits known: **say so** in the log.
**Prompt A (city):** "Painted miniature panorama of a 15th-century river-delta capital on the Indus: sandstone-yellow walls, brick houses with flat roofs, wooden boats with triangular sails at a quay, merchants with camels, soft dust haze, warm afternoon light, illuminated-manuscript style, no text, no faces."
**Prompt B (riders):** "Painted miniature of Rajput-style light cavalry in turbans and long cotton coats riding across dry scrubland toward a great river at dawn, round shields and spears, viewed from behind and at a distance, dust rising, warm earth palette, manuscript style, no text."
**Prompt C (mosque on hill):** "Painted miniature of a small sandstone mosque with one dome newly built on a barren hill beside a river plain, a few figures in turbans seen from behind pointing toward the hill, evening light, manuscript style, no text."
**Prompt D (Nuri legend):** "Painted miniature of a fisher-girl in a bright shawl at the edge of a vast lake at dusk, reed boats, a prince in turban watching from a distance (back view), lotus and ripples, romantic folk-tale mood, manuscript style, no text."

## 2. Arghun (Timurid-lineage military elite from the Qandahar region, 1520–1554) — **verify origin before airing**
**Look:** steppe-and-highland cavalry aristocracy in Timurid/Herat court idiom. **Dress:** knee-length robes (chapan/qaba) with sashes, felt or turban-wrapped caps with feather/aigrette, high boots. **Physique:** broad, bearded riders. **War:** mounted archers with composite bows, lamellar/mail, curved swords, early matchlocks possible; night-camp banners. **Buildings:** Timurid-influenced glazed tile and domes.
**Reference search:** Timurid/Herat miniatures (Bihzad school), Babur-nama illustrations, Shahnama battle scenes.
**Prompt E (river crossing):** "Painted Timurid-style miniature of horse archers in knee-length robes and feathered turbans crossing a wide river in winter dawn, horses swimming, banners, seen from the opposite bank at a distance, no faces, jewel colours, manuscript style, no text."
**Prompt F (coffin to Mecca):** "Painted miniature of a small caravan: a camel carrying a cloth-draped bier, a few riders in robes, leaving a walled city across desert dunes at sunrise, seen from behind, long shadows, solemn mood, manuscript style, no text."

## 3. Tarkhan (1554–1591) — same cultural family as Arghun; soldiers' revolt, then Portuguese threat
**Look:** as Arghun, with later-16th-c. Mughal-adjacent influence in dress. **War:** cavalry, matchlocks, small cannon, river craft. **Buildings:** glazed blue-and-white tile (Jani Beg tomb tiles per Cousens), carved sandstone, large domed tombs (Isa Khan II).
**Prompt G (revolt camp):** "Painted miniature of soldiers in robes and turbans gathering around a central tent at night with torches and banners, a council of figures seen from behind, tense mood, deep blues and ambers, manuscript style, no text."
**Prompt H (empty throne):** "Painted miniature of an empty carved throne in a pillared hall, curtains stirring, a dim lamp, floor strewn with petals, no figures, regal and mournful, manuscript style, no text."

## 4. Portuguese (1557 sack; secondary sources, see sourcing flags)
**Look:** 16th-c. Estado da Índia: carracks, galleys/galliots, cannons, crosses on sails, **morion helmets, breastplates, arquebus**. **Source art:** 16th-c. Portuguese maps/chronicle plates (Livro das Armadas / Lendas da Índia) on Commons.
**Prompt I (fleet):** "Painted 16th-century style miniature of a Portuguese war fleet — carracks and oared galleys with red-cross sails — approaching a river-mouth coast under a smoky sky, cannon smoke, small boats in the foreground, no faces, nautical-chart illustration style, no text."
**Prompt J (landing):** "Painted miniature of armoured soldiers with morion helmets and arquebuses disembarking from boats onto a riverbank toward a distant domed city, shown from behind, smoke on the horizon, tense, no gore, manuscript style, no text."

## 5. Mughal (Akbar era, from 1591) — Khan-i-Khanan in Sindh
**Look:** imperial atelier style (Akbarnama) — **the best real art exists here: use real Akbarnama folios, not Gemini.** **Dress:** chakdar jama, sash, turban with sarpech (jewelled plume), shoes with upturned toes. **War:** elephants, matchlock infantry, cannon on carts, camel-mounted swivel guns, tents with red walls. **Buildings:** red sandstone, Persian-tile; Shah Jahan era (1644–47) mosque in Thatta: blue-and-white tile, domes.
**Prompt K (if no folio fits Sindh):** "Painted Mughal-atelier-style miniature of an army camp on a river plain: red-walled imperial tent, elephants with banners, matchlock infantry in turbans, a surrender scene at the tent door with figures seen from behind, rich flat colour, gold highlights, no text."

## 6. Atmosphere set (not dynasty-specific)
Camel caravans, night sky for the dream scene (**Prompt L:** "Painted miniature of a solitary robed figure on a rooftop looking up at a vast star-filled sky, crescent moon, quiet devotional mood, manuscript style, no text."), plague-year dry riverbed and empty streets (photographic, from stock), kids stoning a tomb (silhouettes only).

## Check before locking each GEM scene
1. Face check: no identifiable face · 2. No text/letters · 3. Palette matches neighbouring scenes · 4. Layer split possible (sky / midground / foreground) · 5. Not overlapping with a real-evidence scene · 6. Logged.
