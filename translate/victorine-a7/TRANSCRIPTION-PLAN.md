# TRANSCRIPTION PLAN — Clichtove's foot commentary, PL 196 cols 1423A–1534A (ruling C1/C2)

Setup (Sonnet), 2026-12-15. A transcription phase of its own, **before the stints** (C2), so the `cl` rows are injected before
`mark-sentences`. Nothing here has been run. Size: **56 plate pages, ≈4,710 commentary lines, ≈30,500 words (±8%), ≈260 keyed notes**
(PAGE-CENSUS.tsv per page; PROSE-TABLE.tsv per prose). The Latin introductions and the verse are in our TEI and are NOT transcribed;
only the commentary (the lower two-column block under each verse column, keyed `VERS. N. — lemma.`). The ONE unkeyed paragraph is
XIII's closing `Caeterum hujus auctor prosae…` (p755).

## Witnesses and maps (calibrated on corner numbers, see SETUP.md §1)

| copy | file (all under `raw/scans/pl196/`) | map | role |
|---|---|---|---|
| ours (Google) | `patrologiaecurs104unkngoog.pdf` | pdf page = (odd col + 41)/2 | bold, but **clips margins** (left or right edge) on many pages: never the only witness for a line end |
| cur | `w-cur196mign/patrologiaecur196mign.pdf` | (odd col + 41)/2 | complete width mostly, pale/worn patches; carries a text layer |
| **u0** | `w-u0196/patrologiaecursu0196mign.pdf` | (odd col + 45)/2 | **complete to the right edge; usually the clearest**; text layer |
| s262 | `w-s262/patrologiaecurs262unkngoog.pdf` | not linear (duplicate pages): calibrate per page | reserve only |

All are one printing (same line breaks, same misprints), so they are three photographs, not two editions. A reading stands only when
**two of the three agree on the letter**; a word one copy shows and the others do not is `[…]` plus the other copy's reading in the
note column `anchor_in_our_latin` remark or the reports file, never a guess.

## Method for an agent

1. Render each assigned page: `pdftoppm -f <p> -l <p> -r 300 -png <pdf> <prefix>` **for u0 and for cur (and ours as third)**. Read the corner numbers FIRST and
   write them into the report (col pair must equal the map; if not, stop and re-calibrate).
2. Crop the commentary block in **full page width, two column strips, top to bottom in overlapping strips of ≈60 lines** (never a narrow
   strip: notes continue across columns and across the page break; the tail of the last note of a page opens the next page). Settle a doubtful letter
   at **600 dpi** on two copies.
3. Transcribe every keyed note in printed order: left column then right column, then the tail at the top of the next page appended to the
   note it continues (the key's `page`/`col` are those of the key). Hyphenated line breaks are rejoined; the Latin is transcribed
   as printed, **ligatures as printed in this repo's convention (æ œ kept, `ae` not substituted)**, abbreviations as printed.
4. A second pass in the SAME visit: collate the page's TSV against the second copy (Nothing on one witness, C3).
5. **Keys**: `note_no` is the printed `VERS.` number with the prose prefix: `XVII:58`; ranges `XXIX:12-13`; a misprinted key as printed
   (`XVII:57`) with `crux=` in the remark; an unreadable key `XVII:?` with the page+column and both witnesses described: never inferred from the
   sequence. Unkeyed closing paragraph: `XIII:end`.
6. **Italics** (convention): lemma (the words after the key) is italic as on the plate: `*lemma*`; Scripture/authority references
   in parentheses as printed, `(*Gen.* III)`, `(*ibid.*)`; quoted authors' names and titles in italics as the plate; Virgil/other hexameters
   set off by the plate are kept on one line with ` / ` at the line end and their locator after them. No `[` or `]` anywhere in `note_text`
   (the injector converts them to parentheses; write parentheses). No other markers (`[n:]`, `[f:]`) inside a note.
7. **Illegible**: the word is `[…]`, never a guess; the TSV row gets `…` and the report names the witness pages; if both copies are bad,
   the note is marked in the report as OPEN and the stint translates around it (`[…]` is carried; no conjecture enters Clichtove's voice).
8. Greek, Hebrew and transliterated words (a few in the commentary): transcribe as printed in the plate's own script; if script cannot
   be read, `[…]` plus a description.
9. Output: one TSV per agent at `translate/victorine-a7/transcription/<agent>.tsv`, columns exactly
   `page	col	note_no	note_text	anchor_words	anchor_in_our_latin	layer` as `data/plate-notes/9185.tsv`:
   `page` = the cur/ours pdf page (map `(odd col + 41)/2`), never the u0 number, so every file agrees;
   `col` = column and band letter of the key (`1425B`); `note_no` as step 5; `note_text`; `anchor_words` = the lemma as printed + the last two
   words of the verse line it stands on in the plate's own spelling; `anchor_in_our_latin` = `yes — lemma found at TEI line N of prose X` or
   `no — plate reads …, TEI reads …` (any plate-vs-TEI divergence goes also into the report and PENDING-TEI-PATCHES.md); `layer` = `cl`.
   A merge script (written by the coordinator's prep step, not by the agents) concatenates the eight files in page order into
   `data/plate-notes/11514.tsv`.
10. Verify per agent before finishing: every key on the pages appears once; per prose the keys rise (a non-rising pair is reported as a
    suspected slip: **XVII prints 57 for the 67th line**), and the page's `VERS.` count equals the PAGE-CENSUS.tsv count (the census lists keys
    in order; a miss is a detector). Word counts per page vs PAGE-CENSUS.tsv `comm_words_est` within ±15% or explained.

## The 8 transcription agents (Opus, max 3 at a time)

| agent | pdf pages (cur map) | cols | proses (commentary) | est. words |
|---|---|---|---|---|
| T1 | 732–738 | 1423–1436 | I–IV | 3,968 |
| T2 | 739–745 | 1437–1450 | IV–VIII | 4,532 |
| T3 | 746–752 | 1451–1464 | VIII–XIII | 4,110 |
| T4 | 753–759 | 1465–1478 | XIII–XVII | 3,704 |
| T5 | 760–766 | 1479–1492 | XVII–XXII | 3,914 |
| T6 | 767–773 | 1493–1506 | XXII–XXVI | 3,662 |
| T7 | 774–780 | 1507–1520 | XXVI–XXXI | 3,367 |
| T8 | 781–787 | 1521–1534 | XXXI–XXXVI | 3,217 (p787: only the top third is ours; the rest is Joscelinus, not ours) |

(Word estimates from PAGE-CENSUS.tsv lines × 6.47 words/line, 4,711 lines.) Three rounds: T1–T3, T4–T6, T7–T8. A note that crosses an agent's page boundary
is transcribed by the agent that holds its KEY page, which must read the next page's top for the tail (T-agents get one overlap page).

## Burn

No measured transcription rate exists in the runbook; this is an estimate from the stint rates (`translation-runbook.md`: 58K/chunk translation
only, 73K/chunk with inline plate reads, one stint's plate reads ≈ 15K per chunk of ≈ 1,200 words, i.e. a page read ≈ 3-5K). Per agent: 7 pages x
(2 copies x ≈8 crop views x ≈1.8K tokens) ≈ 200K reading; + 600 dpi settles ≈ 40K; + TSV output ≈ 4,000 words ≈ 10K; + verification and
overhead ≈ 40K → **≈ 300K per agent, ≈ 2.4M for 8 agents (range 1.8–3.2M)**. Under the API route (`reference_api-vs-agent-cost`: ≈ 4x cheaper for
per-item vision work) ≈ 0.6M-equivalent, but that is an API spend and needs Wilson's per-action OK (**RULING T1**).
Two further reads are NOT in this number and are named here so they are not discovered later: the blind read of the transcription (a third
copy check on the 15% of notes whose lemmas were `?`), and the harmoniser's re-check of the TSV against the Latin.
