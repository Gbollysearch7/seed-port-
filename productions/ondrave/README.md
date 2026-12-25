# ONDRAVE · 45 s studio commercial

Fictional premium activewear brand. *Onda* (wave) + *brave*. Line: **strong moves softly.**
Mark: an O cut in half and slid sideways. Palette: chalk #EEF0EE, graphite #23262A, oxblood #5E1B26, slate #7C93A6, citron #D4DF3A.
Name screened 25 Dec 2026 (ondrave.com unregistered, no brand found in web search). Not a trademark search.

## Idea
Every athlete lives in one colour: outfit, wall and floor match, so the only thing that reads is the body moving.
The **zip** is the trigger: its pull is the logo, each athlete zips up, and the last zip drops the beat.
Three movements: **breathe** (0-15 s, near silence), **move** (15-30 s, the beat drops), **together** (30-45 s, all five on white, then the studio itself is revealed).

| Model | Age | Discipline | Colour |
|---|---|---|---|
| Imani | 29 | sprint | oxblood |
| Mateo | 32 | strength | slate |
| Hana | 27 | dance | citron |
| Kofi | 25 | boxing | graphite |
| Ingrid | 51 | rowing | chalk |

All models are fictional and AI-generated.

## Voice-over (sparse, close, unhurried)
- 0:02 "Before the noise... there's a breath."
- 0:13 "Then you move."
- 0:31 "Not to be louder. Not to be first."
- 0:37 "Just to feel what you can do."
- 0:41 "Ondrave. Strong moves softly."

## Files
- `brand/` logo SVG/PNG, brand card, end card
- `characters/*-sheet-v2.jpg` current cast: zip-front collection, fuller athletic builds (v1 = first pass, still the face reference)
- `products/` zip-range-v1, zip-detail-v1, wave-seam-legging-v2, kit-v1 (range-v2 = first collection without zips)
- `set/studio-v2.jpg`
- `storyboard/` current frames z01-z14 (use z08b, z13b) and `storyboard-45s.jpg`
- Stills: `python3 gen_seedream.py cast2|frames|<name>` (Atlas Cloud, Seedream 5.5; needs ATLAS_CLOUD_API_KEY). Prompts in `jobs.py`, `jobs_zip.py`

## Next: motion
Three 15 s clips on Atlas (Seedance reference-to-video) from the storyboard frames and casting sheets, then edit, music, voice-over and the vector end card.
