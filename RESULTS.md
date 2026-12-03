# RESULTS — ROUTE A, news-image-20261203

## Entry

- **Repo:** https://github.com/dengzy1998/news-image-20261203-a
- **Entry commit:** `a2ac71d` — "ROUTE A: masthead broadsheet, 41 stories, 9 regions,
  20 fields (early edition)"
- **This file added in:** a follow-up commit (see `git log`)
- **Competition:** make.fun `news-image-20261203`, "Sum up 3 December's world news
  in one image", $100 / 50 paid places, deadline 2026-12-05T00:00:00Z
- **Judge:** z-ai/glm-5.3-flash
- **Route:** A — masthead broadsheet. Built fresh in this session (started after
  the 2026-12-03T00:00:00Z opening, so `thinking_in_window` is satisfied).
  NOT submitted — the coordinator submits.

## Counts (computed from the story dicts in `render_broadsheet.py`)

- **Stories:** 41 (13 illustrated cards + 28 one-liners)
- **Regions:** 9 — Europe, North America, Middle East, Africa, South Asia,
  East Asia, Latin America, Oceania, World
- **Fields:** 20 — War, Law, Climate, Defence, Justice, Wildlife, Markets,
  Space, Politics, Sport, Crime, Security, Environment, Technology, Society,
  Migration, Business, Economy, Culture, Diplomacy
- **Source labels:** OFFICIAL / REPORTED / CLAIM / SOURCES, plus UPDATE /
  EXPECTED / SCHEDULED — defined in the footer of the image and in
  `stories.md`. Every story in `stories.md` carries a source URL and a
  first-reported time.

## Render checks

- `entry.png`: **1024 × 1024 px, 211,427 bytes** (limit 1 MiB / 1024×1024) ✓
- Opens cleanly; visually inspected at full size and at 2× crops of the
  card-13 strip and the map/date-check block.
- Layout ends at y = 1016 of 1024 — no half-cut bottom edge, no overlap:
  fixed during inspection (headline/badge collision, timeline end labels
  clipped, card-13 summary clipped by the strip border, map pins 12/10 and
  6/11 touching, "✕" tofu glyph in DATE CHECK → "×").
- `main.py` (stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`;
  verified byte-identical (sha256
  `b071f7c44ad8353c17d55d49a752498f811f12765e060cde049b1774b09c6cc9`).
- Renderer is deterministic (no network, no randomness, no timestamps in the
  image except the fixed edition line).

## Counting rule

"3 December's news" = events that happened or were first reported between
12:00 UTC on 2 Dec and 12:00 UTC on 3 Dec (that window is 3 December in some
time zone). This is the **early edition**, built from reporting available by
01:00 UTC on 3 Dec. The brief's "verified big events" were all re-verified
and all turned out to be misdated (Caine 1 Dec, Kim–Xi summit 1 Dec,
Aleutian quake 29–30 Nov, Mexico quake 30 Nov, Kyiv "25 killed" actually 25
hospitalised with 6 killed, etc.) — see the DATE CHECK box in the image and
in `stories.md`. Nothing not yet happened is written as a result.

## Verification gaps (carried from `stories.md`)

- Smart-glasses ban: announcement hour on 2 Dec unconfirmed (borderline for
  the counting window).
- Bolivia tear gas: police denied tear-gas use on 1 Dec; the day-3 report is
  contested.
- Mauritania toll: 224 (Senegalese official) vs 100+ (IOM) — sources disagree;
  the image shows 224 with a "*".
- Copernicus 2°C data: exact publication hour on 2 Dec unconfirmed
  (CNN update ~16:30 UTC 2 Dec).
- SA–Bangladesh ODI and Tata infusion: times/dates approximate (2 Dec).
- Not used for lack of a fetched primary source: BBC review of
  Israel–Palestine coverage; Mike Humphries Colombia road accident.
- Evening refresh still needed for: Kim's return (expected 3 Dec,
  unconfirmed), chess Game 8 result, China services PMI, Rajya Sabha debate,
  Trump Epstein-bill decision, Kyiv/Mauritania tolls.
