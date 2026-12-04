# Ep 3 — Makli — SOUND DESIGN, MUSIC & SYNC (fixes the "music/SFX not synced" problem)

**Why earlier episodes drifted:** music and effects were placed by clock time, not by the voice. From now on **every audio event is anchored to a word in the VO** and the whole sheet is regenerated from forced-alignment after the final voice is locked.

## 1. The cue sheet (`AUDIO_CUES.csv`) — single source of truth
Columns: `cue_id, section, anchor_word(VO phrase), offset_s (−0.5…+0.5), track(M/SFX/STING/SILENCE), asset, gain_dB, fade_in_s, fade_out_s, duck(yes/no), visual_scene_id, note`
Rules:
- `anchor_word` = the Urdu/Latin word from `VO_ELEVENLABS.md`; the aligner returns its start time; offset adds the tiny lead (hits land **0.1–0.3 s before** the cut).
- Visual cuts and audio hits share the same anchor: scene S31 "1520" cut = STING boom on the same anchor.
- Regenerate after any VO edit. Never nudge a cue by hand without updating its anchor.
- QC: pick 8 hits (S02, S05, S21, S31, S35, S39, S47, S61); each audible hit within **±3 frames** of its visual cut in the 480p preview.

## 2. Music beds (instrumental, local/desert, no vocals over narration)
Sindhi/desert palette: **yaktaro (ektara)** drone, **algoza** (double flute), **boreendo** clay flute, **surando/sarangi** bowed lines, **dholak/dhol + naqqara** (war), **chang/morchang**, **tanpura** drone, **oud/rubab** for Arghun-Tarkhan central-Asian colour, **shehnai** sparingly. Reverb: desert-wide, dry for evidence scenes.
| Bed | Where | Mood | Instruments |
|---|---|---|---|
| **M1 Mystery** | Cold open (S01–S09) | tension building, sparse | tanpura drone + slow naqqara pulse + distant boreendo |
| **M2 Count/Quiet** | Q1 (S11–S17) | curious, documentary | yaktaro pulse, soft rubab; drops under plates |
| **M3 Samma/River** | Q2 (S18–S30) | warm, ancient, riverine | algoza + yaktaro; dry sarangi on tomb shots |
| **M4 Black day** | S31 and conquests (S32–S36, S44, S45) | war, fate | naqqara, low drone, rhythmic dhol; **hard stop on "1520"** |
| **M5 Coffin/Mecca** | S35, S38 | solemn, distance | single sarangi/oud line, wind |
| **M6 Sea** | S39–S41 | foreboding | low brass-like drone (synth pad), wave, wooden creak |
| **M7 Evidence** | tomb and plates (S29, S42, S48–S50, S52–S55) | calm, spacious | near-silent drone + room tone; **no melody over page plates** |
| **M8 Living/Close** | Q7 (S57–S62) | hope + loss | algoza + yaktaro (reprise of M3 motif), lamps/crowd bed |
**Motif rule:** the Samma/River motif (M3) returns once in the close (M8) so the episode feels connected.
**Sourcing:** YouTube Audio Library; Pixabay Music; Free Music Archive; Incompetech (CC BY: credit) — search "Sindhi folk instrumental", "sufi desert ambient", "algoza flute", "oud ambient", "tribal drum epic". Check each track's licence and Content-ID status; log in `ASSET_LOG.csv`. Prefer **ambient instrumentals** that can be layered; avoid famous songs.
**Optional:** record a short yaktaro/algoza phrase locally (Ahmad/Hassan or a local musician with a written licence) as the channel's **signature motif**.

## 3. SFX palette (anchored)
Desert wind (constant low bed in desert shots) · camel bells/footfalls · hoof thunder (horse archers) · river water + reed rustle · boat creak · iron clash (sparingly, no gore) · distant drum · torch crackle · sand shift · page-turn/paper for every PLATE · stone tap/brush for tomb close-ups · rain on stone (S59) · shrine bells, lamp flame, murmured crowd (S57) · deep **boom** on "1520" only · **silence beats** (below).

## 4. Silence beats (designed, not accidents)
0.8 s total silence (music out, SFX out) at: after "وہ آج بھی زندہ ہے" (S05) · before "1520" (S31) · after the first coffin-to-Mecca line (S35) · before the final question (S62).

## 5. Mixing standard
- Master **−14 LUFS integrated**, true peak ≤ −1 dBTP.
- **Voice** processed first (de-noise, light EQ/comp), target ≈ **−16 LUFS short-term** before the master.
- **Music under VO = −20 to −24 dB relative to voice** (previous eps used −15 dB: too loud); **auto-duck 8–10 dB** with sidechain on every VO phrase (attack 40 ms, release 400 ms).
- **SFX** −18 to −12 dB relative to voice; one-shot hits may peak −10 dB.
- Between phrases music rises by up to 4 dB for continuity but never above −16 dB relative to voice.
- High-pass 80 Hz on everything but kick/boom; de-ess VO; avoid music mid-range clash (carve −3 dB at 1–3 kHz under voice).
- ffmpeg sketch (adapt in toolkit `audio_plan.py`): `[music][vo]sidechaincompress=threshold=0.03:ratio=8:attack=40:release=400[duck]; [duck][vo]amix…; loudnorm=I=-14:TP=-1:LRA=9`.

## 6. QC checklist (do before every HD render)
1. Cue sheet regenerated from the **final** VO alignment. 2. The 8 sync hits checked (±3 frames). 3. VO intelligibility test on **phone speaker** and **TV**. 4. No bed changes mid-sentence; crossfades land on VO pauses. 5. Silence beats present. 6. LUFS/true peak printed in the log. 7. No SFX louder than voice. 8. Credits/descriptions list every CC BY item.

## 7. Voice
Ahmad's own recording is the master (as Ep 1–2); ElevenLabs parts (`VO_ELEVENLABS.md`) are the fallback/scratch track. Record in a quiet room, same mic/distance as Ep 2; record **pickup lines** for every part ending with a pause; keep a 0.8 s room-tone clip for gaps.
