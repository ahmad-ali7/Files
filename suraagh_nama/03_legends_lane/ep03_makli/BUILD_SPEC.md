# Ep 3 — Makli — BUILD SPEC (for the local Mac session)

**Read order for the local session:** this file → `ASSET_SOURCING.md` (what to find, licences) → `DYNASTY_VISUAL_BIBLE.md` (Gemini prompts, painting search) → `SOUND_DESIGN.md` (music, SFX, mixing, sync) → `VO_ELEVENLABS.md` (voice parts) → `SCRIPT_v6_READ.md` (wording; do not change).
**Pipeline:** same toolkit as Ep 2 (`PRODUCTION_SYSTEM/toolkit/`, `MOTION_SPEC.md` of Ep 2 for tiers A/B/C). Review only via 480p previews; HD last.
**Target:** ~12 min · a NEW visual every 10–15 s (intro trailer 4–6 s) · every scene has a **voice anchor** (a word/phrase from the VO, not a clock time) so sync survives re-edits.

## Rules (non-negotiable)
1. **Real evidence = real.** Makli tombs, Thatta, Kinjhar, book pages are real photos/footage/plates only. Never AI-generate or generative-animate them (tier A/B motion only).
2. **Generated (Gemini) = legend and period atmosphere only**, painterly miniature style, **no real king's face** (back, silhouette, hands, distance), **no text inside images**. Show "illustration" tag in the first use of each dynasty look.
3. **Public repo:** no video, no raw audio, no AI face images committed. Keep media local; commit specs only. Log every asset in `ASSET_LOG.csv` (see sourcing doc).
4. **Sync:** after VO is recorded, run ASR/forced-alignment and rebuild scene times and `AUDIO_CUES.csv` from the voice anchors below. Never hand-time to the script estimate.
5. **Never render without** the audio QC checklist in `SOUND_DESIGN.md`.

Legend: **R-VID** real footage · **R-PHO** real photo · **PLATE** book/manuscript page (public-domain scan, crop + highlight line) · **ARC** archive painting/miniature · **GEM** Gemini image · **B** life-layer overlay (dust, light, parallax) · **A** DepthFlow parallax. Times are estimates from ~2,000 words; anchors rule.

## Scene list

### Cold open (≈0:00–0:50, fast cuts 4–6 s, hard cuts ON drum hits)
| ID | ~t | Voice anchor | Visual | Type | Motion |
|---|---|---|---|---|---|
| S01 | 0:00 | ایک پہاڑی کے دامن میں | Aerial dawn drift over Makli hill, tombs to horizon (best drone shot) | R-VID (fallback: Earth Studio 24.753, 67.900) | slow push |
| S02 | 0:06 | چار بادشاہتیں … چڑھ دوڑتی ہیں | 4-shot flash: Samma riders · Arghun horse-archers · Tarkhan banner · Mughal elephants | GEM/ARC | A, 1.5 s each |
| S03 | 0:14 | ایک اور شہر آباد ہو رہا ہے | Ground-level tomb alley, low wide | R-VID/R-PHO | A |
| S04 | 0:21 | وہ اجڑ گیا | Painted Thatta at height → same view empty | GEM (2-frame dissolve) | B dust |
| S05 | 0:26 | وہ آج بھی زندہ ہے | **Silence beat.** Shrine lamps / visitors at a mazar | R-VID | still hold |
| S06 | 0:32 | قبروں کی گنتی | Rows of graves; number glyphs flicker (3 numbers, unlabelled) | R-PHO + B | A |
| S07 | 0:38 | ایک ہی ٹیلے پر | Tombs of different eras side by side | R-PHO | A |
| S08 | 0:43 | خالی کیسے ہو گیا | Empty arches/streets of Thatta (real) | R-PHO | A |
| S09 | 0:47 | مکہ کے نام پر | Mosque silhouette on hill at dusk | R-PHO/GEM | B |
| S10 | 0:50 | — | Title card: مکلی: وہ شہر جسے کسی نے گِنا نہیں | design | — |

### Q1 — the count (0:50–2:00)
| S11 | 0:55 | ٹھٹھہ کے پاس اُس پہاڑی پر | Ground POV on the hill, domes to horizon | R-VID | A |
| S12 | 1:08 | دس مربع کلومیٹر | Map: Makli area outline (Earth Studio/OSM) + "10+ km²" label | MAP | B |
| S13 | 1:16 | اکیس مزار | Visitors at a shrine, flowers/lamps | R-VID/R-PHO | A |
| S14 | 1:24 | تین مختلف عدد | Three number plates with sources (Dawn · UNESCO · Heritage Foundation) | design | stagger-in |
| S15 | 1:36 | Cousens … Kennedy | PLATE: Cousens 1929 p.111, "Kennedy … not less than a million" line highlighted | PLATE | slow zoom |
| S16 | 1:46 | اندازے ہی ہیں | Drone over densest tomb field | R-VID | push |
| S17 | 1:54 | قبرستان وہیں بنتے ہیں | Pull back from hill to Thatta town today | R-VID/R-PHO | A |

### Q2 — Samma era (2:00–4:00)
| S18 | 2:00 | جام نظام الدین کا نام | Thatta skyline painting, river + boats (Samma look) | GEM | A+B |
| S19 | 2:12 | ویکیپیڈیا … ڈان … رورٹی | Source cards (1495 / "fortified city") + PLATE: Cousens note quoting Raverty on the name "Thathah" (find via OCR phrase "Raverty tells us") | design+PLATE | — |
| S20 | 2:24 | کچھ کے علاقے سے راجپوت | Riders crossing dry land toward the Indus | GEM | A |
| S21 | 2:34 | Armil … 1351 | Silhouette at court + date card 1351 (no gore) | GEM | B |
| S22 | 2:46 | ایک مسجد کی بنیاد | The hill with a small mosque rising (painted) cross-dissolve to real hill | GEM→R-PHO | A |
| S23 | 2:58 | Shaikh Hammad … Jam Tamachi | Two figures from behind, hand pointing at hill | GEM | A |
| S24 | 3:08 | Burton 1851 | PLATE: Burton/Cousens note on Tamachi's mosque | PLATE | zoom |
| S25 | 3:16 | Kinjhar … Nuri | Kinjhar lake dusk, real; then painted fisher-girl at water (legend world) | R-VID→GEM | A |
| S26 | 3:30 | حاجی … مکہ | Pilgrim figure on the hill (back view) | GEM | B |
| S27 | 3:38 | Mai Makli | Real tomb photo, then goats at dusk (painted) | R-PHO + GEM | A |
| S28 | 3:48 | 'Afif / Firoz Shah | PLATE: Elliot & Dowson page (the holy woman line) + army painting | PLATE+ARC | zoom |
| S29 | 4:00 | Jam Nizamuddin کا مقبرہ | Unroofed tomb, wall-line at dome springing highlighted | R-PHO/R-VID | slow push |
| S30 | 4:12 | قاضی عبداللہ … خواب | Night sky dream (painted), figure looking up | GEM | B stars |
| S31 | 4:24 | 1520 کا سیاہ دن | Black card + single drum + tomb silhouette; **breath of silence before "1520"** | design | cut |

### Q3 — Arghun (≈4:30–5:25)
| S32 | 4:34 | Shah Beg … دریا پار | Horse archers crossing a wide river (painted) | GEM | A |
| S33 | 4:48 | Jam Feroz بھاگ نکلتا ہے | Single rider fleeing, dust (back view) | GEM | B |
| S34 | 4:58 | 1522 | Empty throne (painted) + date card | GEM | A |
| S35 | 5:08 | تابوت … مکہ | Camel caravan carrying a covered bier into the desert (back/distance) | GEM | A, **C optional** |
| S36 | 5:18 | 1553 بغاوت | Soldiers gathering, torches/banners, tent | GEM | A |

### Q4 — Tarkhan + Portuguese (≈5:25–7:10)
| S37 | 5:30 | Shah Husain … تین مہینے | Real Makli tomb/mausoleum shot + Kalich Beg PLATE | R-PHO+PLATE | A |
| S38 | 5:42 | دو سال بعد … مکہ | Second bier on camel (reuse S35 style, different framing) | GEM | A |
| S39 | 5:52 | سمندر سے آتی ہے | Horizon of ships (16th-c. carracks/galleys), painted sea | ARC/GEM | **C candidate** |
| S40 | 6:04 | پرتگالی کون تھے | Goa-harbour feel: ships, cannon, crosses on sails | ARC/GEM | A |
| S41 | 6:18 | Couto … آٹھ ہزار | PLATE: Cousens, *Antiquities of Sind*, Outline of History (p.35 per his index): 700 men / Pedro Barreto Rolim / expenses refused / "above 8,000"; text only, no gore | PLATE | zoom |
| S42 | 6:28 | Isa Khan the Second | Real tomb (largest-looking building), drone orbit | R-VID | orbit |
| S43 | 6:42 | Tughral Beg کی قبر | Real tomb + boys' silhouettes lobbing stones (painted overlay, no faces) | R-PHO+GEM | A |
| S44 | 6:56 | دلّی کے تخت سے نیا لشکر | Dust cloud on horizon, standards | GEM | B |

### Q5 — Mughal (≈7:10–8:20)
| S45 | 7:12 | Akbar … Khan-i-Khanan | Akbarnama-style army with elephants, cannons (public-domain miniature) | ARC | A |
| S46 | 7:26 | Jani Beg ہتھیار ڈال دیتا ہے | Surrender in a tent (figures from behind) | GEM/ARC | A |
| S47 | 7:38 | 23 جنوری 1601 | Date card + Akbarnama PLATE | PLATE | — |
| S48 | 7:48 | نیلی اور سفید ٹائلیں | Macro of Jani Beg tomb tiles, light sweep | R-PHO | A+B |
| S49 | 8:00 | Shurfa Khan 1638 | Inscription close-up | R-PHO | slow zoom |
| S50 | 8:08 | Shah Jahan مسجد | Shah Jahan Mosque, Thatta (real/drone) | R-VID | push |
| S51 | 8:18 | چاروں بادشاہتیں | Four-tomb montage (one per dynasty) on the hill | R-PHO | wipe |

### Q6 — fall of the living city (≈8:20–9:20)
| S52 | 8:22 | 1699 Hamilton | PLATE: Hamilton p.116 "very large and rich City" | PLATE | zoom |
| S53 | 8:34 | تین برس تک بارش نہیں ہوئی تھی | Cracked dry riverbed / cloudless sky (real stock) | R-VID stock | A |
| S54 | 8:46 | وبا … اسّی ہزار | PLATE: Hamilton "above 80000"; Thatta empty street (real) | PLATE+R-PHO | — |
| S55 | 8:58 | Hughes 1840 / Postans 1843 | PLATE Hughes p.86 + old map pointing to Karachi | PLATE+MAP | B |
| S56 | 9:10 | Bhambore | **Reuse Ep 2 Bhambore footage** (same grade) | R-VID (Ep 2) | A |

### Q7 — today + close (≈9:20–11:30)
| S57 | 9:22 | اکیس مزار … عرس | Urns/lamps/flags, people (permission needed) | R-VID | A |
| S58 | 9:36 | نگران … مائی مکلی | Hands arranging flowers at Mai Makli tomb (no face) | R-VID/R-PHO | A |
| S59 | 9:48 | UNESCO … 2022 | PLATE: UNESCO decision text; monsoon rain on tombs (stock) | PLATE+R-VID | B rain |
| S60 | 10:02 | تلواروں سے نہ مٹی | Slow wide of the hill under storm clouds | R-VID stock | B |
| S61 | 10:14 | ایک ہی پہاڑی پر ساتھ ساتھ | Final tomb montage → single drone pull-back over entire necropolis | R-VID | long pull |
| S62 | 10:30 | آپ بتائیے | Comment question card (Urdu) + end screen 20 s | design | — |

## Shorts (3) — cut from the same footage
1. "Nobody counted" (Q1, 40 s) · 2. "Three coffins left for Mecca" (Q3–Q4, 50 s) · 3. "The tomb with no dome" + "stoned for a century" (Q2/Q4, 45 s).

## Build order
VO (Ahmad records or ElevenLabs) → ASR/align → asset gathering (`ASSET_SOURCING.md`) → Gemini sets (`DYNASTY_VISUAL_BIBLE.md`) → audio cue sheet (`SOUND_DESIGN.md`) → scenes → 480p preview → send preview to cloud → HD → captions (Urdu + Hindi) / chapters → thumbnail → upload Unlisted.
