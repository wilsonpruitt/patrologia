# Kraken OCR queue — the Palestine block first

Written 2026-10-18. **Run:** `htr/run-queue.sh` (all pending entries, in order, unattended; safe to
re-run — finished pages are skipped). Output per work in `raw/kraken/<work>/text/p-NNNN.txt`
(Greek column, one printed line per line). OCR is local and free; the model is the PG 88-validated
fine-tune (CER 0.50–1.08% on gap pages, `benchmark/RESULTS.md` 2026-10-17).

**What this output is and is not.** It is the base text for the Palestine-block works, which until
now had no Greek at all (`pg-paired-pilot.md` §8a.D gate). It does **not** replace the every-page
plate read before shipping (exhaustiveness rule, plate gate). The vision-model reading becomes the
second witness, and where the two disagree is the plate stint's checklist.

## Order (Wilson's §8a.D order; columns from DCO's *Rerum Conspectus*, §8a.E)

| # | work | PG | cols | pdf pages | pages | ≈ time | status |
|---|---|---|---|---|---|---|---|
| 1 | Dorotheus, *Doctrinae diversae* | 88 | 1611–1835 | `queue/dorotheus-doctrinae.pages` (836–970, 22 re-scanned leaves skipped per `data/pg-column-maps/pg088.json`) | 113 | 1.2 h | ✅ 1 h 03 |
| 2 | Moschus, *Pratum Spirituale* | 87.3 | 2851–3115 | 39–173 | 135 | 1.4 h | ✅ 1 h 20 |
| 3 | Sophronius, *Epistola synodica* + *Orationes I–IX* | 87.3 | 3147–3365 | 187–298 | 112 | 1.2 h | ✅ 1 h 10 |
| 4 | Sophronius, *Anacreontica* (verse) | 87.3 | 3733–3839 | 480–535 | 56 | 0.6 h | ✅ 57 m |
| 5 | Procopius, *Panegyricus*, *Descriptio S. Sophiae*, *Monodia* | 87.3 | 2793–2843 | 9–38 | 30 | 0.3 h | ✅ 16 m |

**Total ≈ 446 pages ≈ 4.7 h — one night.** Already done, not queued: Antiochus *Ep. ad Eustathium*
(PG 89, our vision OCR) and Dorotheus *Epistolae* (PG 88, shipped). Maximus *Epistulae* (PG 91) is
not OCR work any more: its checked base text is closed (resume note, 2026-10-15).

**Run 2026-10-18/19:** 21:03→01:49, 446/446 pages, no failures. 22 pages give no Greek and were
checked at the plate: Latin-only (Sophronius Or. I *In Christi Natalitia* and other Latin-only stretches,
Ballerini's *Monitum* to Or. II) or the Latin *Notatio*/notes at the ends of Moschus and Procopius.
Empty is correct there; the next step is the every-page plate read against this output.

## Plate check, work by work (the "every page" step)

> ⚠ **2026-10-27: superseded for works not yet checked.** Translation + flagged-row image check replaces the blind read + every-line check (Dorotheus pilot, `translate/dorotheus-doctrinae/PILOT.md`). Dorotheus below stays as done.

**Method** (`scripts/pg-plate-api.py <work> strips|read|diff|check`, Opus 5.5 via the Batch API, key in Keychain):
a blind vision read of the Greek column, a diff against this queue's Kraken text, then an every-line check of
the read against the plate with that diff as a checklist only (the Maximus 0i pipeline, `pg-paired-pilot.md`).
Band letters are captured in both passes as `[b: X]` at the start of the line they stand beside. One check pass,
no third reading (Wilson's Maximus ruling, 2026-10-15): the remaining doubt travels in `checked/DOUBTS.tsv` and
the translation stint settles it at the plate, only where it changes the English.

### 1. Dorotheus, *Doctrinae* — ✅ DONE 2026-10-19, $18.29
Base text = `raw/kraken/dorotheus-doctrinae/checked/p-NNNN.txt` (113 pages, 6,105 lines, 444 band markers),
ledgers beside each page. Read vs Kraken: median 3.8% of words flagged (Maximus vs generic CLLG: 10.5%).
The check made 228 changes (88 at Kraken flags, 110 `[?]` resolved, 22 band markers, 8 unflagged); **103
doubts** (102 uncertain, 1 illegible: p-0837 l.1 μέ[?]ων, the word carried over from p. 836).
⚠ **Crop lesson (cost the redo, ~$4 of the total):** the first strips were cut to the region model's boxes and
those run tight. 28 pages lost a line edge, a centred heading the model never boxed (p-0839, Doctrina I), or
full-width Greek at the page foot (pp. 955/959/962). Fixed in the script: 100 px margins, unboxed stretches that
cross the gutter go full width, the crop ends at the lowest text box of either language, strip cuts look ±150 px
for a blank row. **The test that settles it is text, not geometry:** every Kraken line of 4+ words must be found
in the checked text (`scripts/pg-plate-missing.py`, `fuzz.partial_ratio` ≥ 75); 0 misses on the final run. Run that test on every work.
Superseded crops and reads kept in `superseded-crop{1,2,3}/`.

## Page maps
- **PG 88** (`raw/pg088/088.pdf`): use the column map, never a formula — the scan repeats three blocks.
- **PG 87.3** (`raw/pg087c/087c.pdf`, archive.org `patrologia-volumes/087c.pdf`, 712 pp., 1-bit
  JBIG2 600 ppi): **pdf page = (left column − 2771) / 2**, read off the running heads at pp. 100,
  200 … 600 and at 172 (3115), 297 (3365), 481 (3733), 534 (3839). Work-opening pages carry titles,
  not heads, so each range has a one-page margin; Procopius/Moschus starts (pp. 9–40) are
  unverified by a head. ⚠ Confirm each boundary at the plate before chunking.

## Scope rulings carried forward (§8a.D / 8a.E)
- Sophronius: the *Miracula Cyri et Joannis* (cols 3423–3675) are **excluded** — not queued.
- Procopius: his letters are **not in Migne**; his rhetorical works are in **87.3**, not 87.1–2.
  The OT commentaries stay excluded.
- The *Anacreontica* are verse: a Fable mini-pilot and a `translation-style.md` section come before
  any translating agent touches them. OCR can run now; line breaks in the output follow the print.
- Badges: Dorotheus = "New" (Wheeler's Cistercian English, acknowledged); others per rule 8.

## After this block
Not ordered yet — Wilson's call. Candidates: the other PG 87.3 works; the 134 gap tomes outside
Calfa (`data/gap-map.json`), less those First1KGreek already covers; and Kraken as an independent
third witness on the Byzantine queue (PG 100–161), where Greek already exists from Calfa or OGL.

## 2026-12-08 — the 25 "no archive.org item" tomes
The full-PG run (finished 12-07 06:57) SKIPPED 25 tomes (67–69, 71–76, 78, 79, 97, 98, 100, 103, 105, 110, 125, 126, 130, 137, 142, 149, 150, 152) because no
archive.org item matched. PDFs for all 25 were later put in `raw/pg-pdf/` (Google Books scans, "Google Books PDF Converter", 28 Nov–5 Dec), but only 67, 68, 69
and 97 were OCRed — the rest arrived after the queue had passed them. **Re-run started 2026-12-08** (`nohup ./htr/pg-volumes.sh`, detached; it uses the local
PDF first and skips DONE tomes): 21 tomes, est. 4–8 days at 5–12 h a tome. Stop cleanly: `touch raw/kraken/STOP`. ⚠ Google Books copies: calibrate column maps
per tome before any plate use (different scans from the archive copies; Google watermark/cover pages at the front).
