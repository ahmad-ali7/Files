# How to use (local session)
Source: Ahmad's recorded Ep 3 VO (11:48.9). Word match to SCRIPT_v6_READ: 95% (2275/2395), so the VO follows the script; the old BUILD_SPEC clock times were estimates and are superseded.
- `TIMELINE.md`: per scene start time, what the narrator says, visual slot, type. Place assets by this.
- `SCENE_TIMING.csv`: same, machine-readable (start_s/end_s, method: anchor = matched to a spoken phrase, est = interpolated between anchors).
- `SEGMENTS.csv`: all 104 script sentences with start/end (use for sub-cuts every 10-15 s in long scenes such as S14, S15, S25, S40).
- `pauses.csv`: silences >=0.45 s (cut and music-change points). `ALIGN_REPORT.md`: weak spots.
- Scenes with ~0.8 s duration are alignment collisions, check by ear and widen from SEGMENTS.csv: S12, S16, S17, S18, S19, S32, S49, S59.
- After any new VO: `python3 tools/align_vo.py --audio <vo.m4a> --out vo_alignment` (pip install faster-whisper rapidfuzz). Regenerate AUDIO_CUES.csv anchors from SEGMENTS.csv.
