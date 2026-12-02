# Ep 2 — MOTION_SPEC (how every shot moves)

**Rule:** move the CAMERA, not the subject, unless the subject must move. Faces stay locked. One bad AI clip is worse than a still frame, so reject, don't accept "good enough".
Scene IDs/images match `BUILD_SPEC.md` and `IMAGE_GEN_GUIDE_EP2.md`. City spelling: بھنبھور.

## Tiers
- **A** DepthFlow 2.5D parallax (local, free, unlimited). Tool: `pip install depthflow` (do NOT clone the bare repo; docs: depth.tremeschin.com). Check flags with `depthflow --help` before scripting; they change between versions.
- **B** Life layers via the existing toolkit (`real.html`, numpy, ffmpeg): flame/candle flicker, water shimmer, dust, haze, god-rays, heat shimmer. Local, unlimited.
- **C** Masked AI image-to-video, budget **6 clips total**. Kling free (primary), Google Flow Veo 3.1 Lite (overflow, 50 credits/day). Verify current limits on their pages.

## Per-scene plan
| Scene | Image | Tier | Camera / effect | Notes |
|---|---|---|---|---|
| S01 | P01 | A+B+**C** | Slow dolly-in; haze, chimney smoke. C: dhow sails + crowd murmur, 4s | Opening shot, spend a C clip here |
| S02 | P02 | A+B | Gentle push; water sparkle at ghat | Child's face still |
| S03 | P02 | A | Hold, very slow push; title plate on top | |
| S04 | P03 | A+B | Slow drift; lamp flicker, warm pulse | |
| S05 | P04 | A+B | Creep toward the najumi; candle flicker | Silence beat: slow it down |
| S06 | P05 | A+B | Slow lateral; moon shimmer on water | |
| S07 | P06 | A+B | Long lateral travel along river; mist, ripples | Optional real satellite delta cut (toolkit map script) |
| S08 | P07 | A+B | Push-in on box; water glints | Baby still |
| S09 | P08 | A+B | Slow orbit; ghat water | Young Sassi face still |
| S09 | P09 | **C** fallback A+B | C: caravan walking, dust, 4s. Fallback: lateral + dust layer | |
| S10 | P10 | A+B | Slow dolly-in to Punnu (the glimpse); dust motes | Face locked |
| S11 | P11 | A+B | Push; water ripples at hands | |
| S12 | P12 | A+B | Slow drift; lamp/marigold glow flicker | Warm, festive |
| S13 | real | Toolkit | Name cards + pan/zoom on old map | No AI |
| S14 | P13 | A+B | Creep toward gate; torch flicker | Ominous |
| S15 | P14 | **C** fallback A+B | C: camel slipping into dark, 4s. Fallback: camera creep + torch flicker | |
| S16 | P15 | A+B | Slow push; light shaft from door, dust in beam | |
| S17 | P16 | **C** fallback A+B | C: Sassi running, mask face+body low amplitude, cloth/hair/dust only. Fallback: low-angle drift + heat shimmer + blown sand | HERO shot, also cold-open flash |
| S18 | P17 | A+B | Soft push; rising dust and light | Suggestive, do not animate the "swallowing" with AI |
| S19 | P18 | A+B | Slow pull-back; wind-blown dust | |
| S20 | real | A (subtle) | Ken Burns on shrine photo | Credit the photographer |
| S21 | real | Toolkit | Satellite/map animation: river swings away, sea retreats (flood2d/map) | No AI |
| S22 | real | Toolkit | Cousens 1929 page on lamp-lit desk, lamp flicker, highlight "Sassui-jo-Takar" | Public domain, show it |
| S23 | real | A (subtle) / Ken Burns | Dig photos: slow push, layer reveals | |
| S24 | real | Ken Burns | Partition Wall, mosque, Kufic stones with date callouts 727 / 906 | |
| S25 | real | Toolkit | Name-debate card, two camps | |
| S26 | real | footage | Bhit Shah footage/photos, no on-screen Sindhi verse | |

**Counts:** 18 generated images on A (+B where listed), 4 clips on C (S01, S09 caravan, S15, S17), 2 C clips spare for retakes. Real-evidence scenes never use generative motion.

## DepthFlow rules (painted images)
- Small amplitude only (a few percent of frame). Painted art breaks first at depth edges: check for stretched or smeared edges around heads and limbs.
- Render at 2x then downscale; add subtle vignette and grain to match the grade.
- If the depth map is wrong (flat face, warped background), fix the depth map or switch to plain pan/zoom. Don't ship warping.
- Hold each shot for the line's duration; ease in/out, no constant-speed drift.
- Save outputs as `motion/S##_<image>.mp4` (keep out of the repo: no video in the public repo).

## Tier C protocol (AI clips)
1. Upload the painted still as the first frame. Prompt: "slow, subtle, cinematic, minimal movement, [only what moves], painted style, locked camera". Never ask for new people, new objects or text.
2. 3-5 s, 720p is enough. Mask or negative-prompt to keep faces still; motion in cloth, hair, dust, water, background only.
3. Judge the **exported file**, not the preview. Reject on: face drift, extra limbs/hands, melting patterns, changed clothing, flicker, garbled text.
4. Watermark: free tiers watermark. Place C clips where a corner crop is acceptable, or crop 4-6% on import and re-upscale. Check commercial-use terms before upload; if unclear, use the fallback (A+B) for that scene.
5. If two takes fail, use the fallback. Log each attempt in `motion/LOG.md`.

## Build order
1. DepthFlow all 18 images (A) with a standard preset, review one 480p contact sheet.
2. B layers on flame/water/dust shots.
3. Tier C for S17 first (hero), then S01, S15, S09.
4. Real-evidence scenes via toolkit.
5. Send a 480p preview back for cloud review. Report which C clips were rejected.
