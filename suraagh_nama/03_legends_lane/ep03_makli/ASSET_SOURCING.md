# Ep 3 — Makli — ASSET SOURCING (real photos, video, drone, paintings)

## Honest ground rules
- **There is no "5-second rule".** Copyright has no safe clip length. A 5-second clip is legal only if (a) licence allows reuse/editing, (b) you have written permission, or (c) it is genuinely fair use, which is risky on a monetised channel. Plan on (a) or (b).
- **YouTube "Creative Commons" filter** (search → Filters → Features → Creative Commons) = CC BY. Those videos may be reused and edited **with attribution**. Ordinary videos are NOT remixable: ask permission in writing.
- **Pexels / Pixabay:** free for commercial use, no attribution required, but check each file's own licence note; don't resell unaltered. Search results for Makli are probably thin; use them for **generic** shots (desert wind, dry riverbed, storm clouds, rain, candles).
- **Wikimedia Commons:** each file has its own licence. CC0/PD = free; CC BY / CC BY-SA = credit author + licence (put in description + end credits); keep a log.
- A first search found **no clearly open drone footage of Makli**; only licensed/unknown material (Heritage Foundation aerial by Suhail Zaheer Lari on Google Arts & Culture; Dailymotion uploads with no licence shown). So drone footage will likely need **permission or a commission**.
- Everything in `ASSET_LOG.csv`: `scene_id, asset, url, creator, licence, proof(screenshot path), attribution_text, status(found/asked/granted/rejected)`. No file enters a scene without a row.

## What to hunt (shot list by priority)
| # | Need | Used in | Best source order |
|---|---|---|---|
| 1 | **Aerial of whole necropolis**, ideally dawn/dusk, and a pull-back | S01, S16, S61 | (1) Heritage Foundation Pakistan / Suhail Z. Lari (ask licence), (2) local Thatta drone operators/vloggers (ask or commission), (3) YouTube CC filter, (4) Google Earth Studio flyover (coords 24.753, 67.900; **check Google's terms for monetised YouTube + required attribution before use**), (5) fallback: best still aerial + DepthFlow |
| 2 | **Drone/orbit of Isa Khan the Second's tomb** (largest-looking building) | S42 | same chain |
| 3 | **Jam Nizamuddin tomb** (wall-line where the dome never began) | S29 | Commons stills → vlogger permission |
| 4 | **Jani Beg tomb** interior tiles (macro) | S48 | Commons stills, vlogger permission |
| 5 | **Mirza Tughral Beg** tomb exterior | S43 | Commons/vlogger |
| 6 | **Shurfa Khan** inscription close-up (1638) | S49 | Commons/vlogger |
| 7 | **Mai Makli** tomb (as identified at site) | S27, S58 | vlogger/permission, local visit |
| 8 | **Abdullah Shah Ashabi** shrine and urs crowds | S13, S57 | permission needed (people on camera) |
| 9 | **Shah Jahan Mosque, Thatta** (exterior, dome interior, drone) | S50 | Commons (many stills), YouTube CC, Pakistan tourism/vloggers |
| 10 | **Thatta town** today (streets, old arches) | S08, S17, S54 | vloggers/permission, stills |
| 11 | **Kinjhar Lake** dusk, boats | S25 | Commons/Pexels (verify location), vloggers |
| 12 | **Generic**: desert wind/dust, dry riverbed, storm clouds, monsoon rain on stone, candles/lamps | S53, S59, S60 | Pexels/Pixabay |
| 13 | **Ep 2 Bhambore footage** | S56 | already ours |
| 14 | **Book plates** (public-domain scans): Cousens 1929 *Antiquities of Sind* p.111/114/118/120; Hamilton *New Account of the East Indies* (1744) p.116; Hughes *Gazetteer of Sind* p.86; Postans 1843; Elliot & Dowson vol. III ('Afif); Akbarnama; Mirza Kalich Beg (as quoted by Cousens) | S15, S24, S28, S37, S41, S47, S52–S55 | archive.org (full text OCR, `/stream/<id>/<id>_djvu.txt`), crop to a few lines, highlight the cited sentence; facts only, do not redistribute whole PDFs |

## Permission message (copy; contains no personal details)
> Subject: Request to feature a short clip in an educational Urdu documentary
> Hello, I run an Urdu history channel (**Suraagh Nama**) on Pakistan's legends and heritage sites. We are making an episode on the Makli Necropolis and would like to feature a short clip of your [drone/footage of ___] (about 5–10 seconds, credited to you with a link). Could you tell us whether you allow this, and how you'd like to be credited? We can also pay a small licence fee if you prefer. Thank you.

Send from the channel's own email, not a personal one. Keep replies as screenshots in the log.

## Commission option (if nothing open exists)
Hire a local Thatta/Karachi drone operator for **1 half-day**: brief = (a) whole-necropolis pull-back at sunrise, (b) orbit Isa Khan II tomb, (c) low pass over Jam Nizamuddin tomb, (d) Shah Jahan Mosque exterior, (e) Thatta rooftops. Ask for a **written all-rights licence for YouTube use**. **Check local rules/permission for flying at a UNESCO site before anyone flies.**

## Paintings and period art (for dynasty scenes; real first, Gemini second)
Search these open collections (check each image's reuse terms before use): Wikimedia Commons categories ("Akbarnama", "Mughal miniatures", "Timurid miniatures", "Portuguese India 16th century"), Metropolitan Museum Open Access (CC0 where marked), British Library (Flickr/Commons), V&A, Rijksmuseum (CC0), Library of Congress, Smithsonian Freer|Sackler, Chester Beatty. See `DYNASTY_VISUAL_BIBLE.md` for what to look for per dynasty. **Samma-era Sindh has few or no identified contemporary paintings**: say so in the log and use generated imagery in a Sultanate-miniature idiom, flagged "illustration".

## Fallbacks per shot type
Missing drone → Earth Studio (if terms allow) or stills + DepthFlow (tier A) · missing tomb photo → Commons still, never AI · missing crowd → hands/lamps/feet only, no faces.
