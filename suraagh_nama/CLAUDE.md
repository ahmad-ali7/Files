# Suraagh Nama — working rules (read this, not the whole repo)

Urdu YouTube channel: Pakistan's legends/mysteries + their REAL places + checkable evidence, told with dastangoi craft (never labeled as such). Owner: Ahmad (records own voice). Editor: Hassan.

## Status
- Ep 1 Saiful Malook: LIVE. K2 porter video: LIVE (handoff archived).
- Ep 2 Sassi-Punnu: script LOCKED, local session building visuals. See `03_legends_lane/ep02_sassi_punnu/STATE.md`. Its ending teases Makli as the next story.
- Ep 3 = MAKLI: script LOCKED v6; local-session package ready. Start at `03_legends_lane/ep03_makli/BUILD_SPEC.md` (see `STATE.md`).
- Parked, unassigned: `ranikot_research/`, `ep04_pichal_pairi/` (research v1 only).

## Source of truth (read only what the task needs)
| Need | File |
|---|---|
| Channel rules/voice/look | `PRODUCTION_SYSTEM/CHANNEL_BIBLE.md` |
| How to run a build | `PRODUCTION_SYSTEM/RUNBOOK.md`, `WORKFLOW.md` |
| Ep 2 locked script | `ep02_sassi_punnu/SCRIPT_v5_READ.md` |
| Ep 2 scene-by-scene visuals | `ep02_sassi_punnu/BUILD_SPEC.md` |
| Ep 2 TTS script | `ep02_sassi_punnu/VO_ELEVENLABS.md` |

## Token rules (strict)
- NEVER read `_archive/` folders or old script versions unless asked.
- Read files in ranges (offset/limit) or grep first; don't re-read a file already in the chat.
- Large docs: read the one section needed, not the whole file.
- Mechanical tasks: act, report in 2-3 lines. Deep research only when asked.
- Web search: standard mode by default; extended only if thin.
- One chat per phase; when a phase locks, update that episode's STATE.md and start fresh.

## Hard constraints
- Public repo: no video, no raw audio, no AI face assets. Never redistribute copyrighted PDFs (facts only).
- Never put personal details (email) into external services. No model names in commits/pushed files.
- Cloud = think, Local (Mac) = build. Review via small 480p previews only.
