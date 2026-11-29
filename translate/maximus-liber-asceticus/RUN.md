# RUN — Maximus the Confessor, *Liber asceticus* (PG 90.911–956), queue #11

Opened 2026-11-28 (Opus coordinator) under **Wilson's standing go 2026-11-28: "Keep going on Maximus next work after this is done. No need to check"** (no burn stop;
deploy / push / englishState each still wait for his OK). Expected burn ≈2.5–3M (≈8,400 Greek words at the measured ≈300K/1,000). Models as #9/#10: Opus translation + blind read,
Opus image readers, Sonnet sweep / apparatus / build. English exists: Sherwood (ACW 21, 1955); Berthold (CWS, 1985) → weak badge only.

## Setup 2026-11-28
- **Range** p0459 top (title «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ / ΛΟΓΟΣ ΑΣΚΗΤΙΚΟΣ / Κατὰ πεῦσιν καὶ ἀπόκρισιν», col. 912; Migne's Latin *Monitum ad librum asceticum*
  is on p0458 below the Or. dom. scholia: not ours) – p0491:46 («… εἰς τοὺς αἰῶνας τῶν αἰώνων. Ἀμήν.»); *Capitum de caritate* follows on p0492.
- ⚠ **Pdf pp. 473–482 are a RE-SCAN of pp. 463–472** (Kraken text identity 0.96–1.0 page for page): reading order **459–472 + 483–491 (24 pages)**; the dup leaves
  recorded in `pg090.json` `duplicateLeaves`. **This is the "10 extra leaves" the map noted between p440 and p699.** Column map: corners read p459 = 911/912, p481 (= p471) = 935/936,
  p482 (= p472) = 937/938, p491 = 955/956, p492 = 957/958 → col = 2×page − 7 to p472, 2×page − 27 from p483. (The queue's «912–956» is right; the pg-heads table's fitted columns for 482–491 were wrong.)
- **Witness:** none (myriobiblos has no *Logos asketikos*). Lost-line audit = kt-lost + seams + the facing Latin only.
- `kt-scaffold.py` WORKS entry added. Kraken launched on the 24 pages (`htr/queue/maximus-liber-asceticus.pages`).
- ✅ Kraken 23/23 (+ p0492 for the Photius tail) → kt-rules 247 changes. **kt-lost:** 3 BODY = the title capitals (CARD gives the title); **p0464 last line LOST (2 Cor 11:27–28) → restored from the plate**;
  p0468 FOOT? = Migne's note (c) (apparatus); **p0491: the whole «ΕΚ ΤΩΝ ΦΩΤΙΟΥ» excerpt (8 lines) was in a footnote-class region → restored by hand from a 600 dpi crop** (`RESTORED-LINES.tsv`).
  ⚠ Lesson: re-running `pg-ocr.sh` on a work dir (to add p0492) re-extracts EVERY page's text/ from xml and wipes hand restorations → re-applied from RESTORED-LINES.tsv. Restore AFTER all OCR.
- **Photius excerpt** (p0491.47 – p0492.17, Bibliotheca on the Liber asceticus + the 400 chapters On Love) = part of this work's range, translated last in la-006 (`FROM PHOTIUS`).
- **CARD** (dialogue shape, numbered sections, no witness, ascetic vocabulary) · GLOSSARY = #10's. ⚠ #10's CARD term block never landed (wrong header match) — the #10 sweep enforced the list; fixed for #11.
- **Chunks** (6, page ends): la-001 p0459–0462 (1,520) · la-002 p0463–0466 (1,690) · la-003 p0467–0470 (1,588) · la-004 p0471, 0472, 0483 (1,208) · la-005 p0484–0487 (1,761) · la-006 p0488–p0492:17 (1,773) = **9,540**.

## Step 1 — translation (Opus). la-001_002 + la-003_004 LAUNCHED 2026-11-28 (beside #10's apparatus reader 1: 3-at-a-time cap); la-005_006 when a slot frees.
- ✅ Brief la-001_002 DONE (≈0.17M): la-001 1,520 → ≈1,897, 38 notes, 63 rows (37 ocr, 13 stray, 6 doubt, 5 space, 2 heading), cols 912–917, title + §1–9; la-002 1,690 → ≈2,022, 39 notes, 65 rows, cols 920–925, §9 (cont.)–19
  (§15 numeral lost, by sequence), ends «νοημά-» rendered whole (T). **p0459 (col. 912) lines 19–36: the right-hand line ends are OBLITERATED by ink damage in our scan** (coordinator saw the plate: black blots over the
  last word of each line). ≈15 line ends rebuilt from hyphenation + Latin (no witness). **Ruling (as the clipped columns): not plate-checkable → `?:blotted_scan` in the image check; the cruces page says
  col. 912's line ends are supplied conjecturally.** Brackets ×13 (all variants; sigla Fr., Al., al., M., «Εr..M. Νο.» unread) — sigla to be read at the image check.
  Least sure: p0465.30 ἄλλῳ → ἄλλως; sigla p0464.46, p0466.33.
- ✅ Brief la-003_004 DONE (≈0.17M): la-003 1,588 → ≈1,890, 36 notes, 76 rows (40 ocr, 9 space, 17 stray, 9 doubt, 1 heading), cols 928–933, §20–29 (§25 printed «κʹ» → by sequence), ends «Foreseeing this,» (προθεω-|ρῶν);
  la-004 1,208 → ≈1,540, 36 notes, 45 rows, cols 936–940 (p0471, 0472, 0483), §30–35, ends mid Isa 1:8. Brackets ×11 (variants; p0468.12 [r. μὴ ἐᾷν ἐν τῷ] keeps the negative; p0468.35 [τῷ Θεῷ] supplied «[God]»).
  Least sure: **p0468.03 παρὰ ῥάβδον — Migne's note (c) says «Nobil. πατρὸς legit»: the apparatus/fixer settles**; p0471.09 ἀκούομεν vs Latin future; p0483.01 Δηλοῖ δὲ.
- la-005_006 LAUNCHED (slot freed).
- ✅ Brief la-005_006 DONE (≈0.19M): la-005 1,761 → ≈2,076, 45 notes, **129 rows** (106 ocr …: dense), cols 941–948, §35 (tail)–40 (§37 numeral lost → by sequence), ends mid Isa 30:15;
  la-006 1,773 → ≈2,229, 47 notes, 82 rows, cols 949–957, §40–45 + Amen + FROM PHOTIUS. Brackets ×10 (variants, sigla Fr., al.; p0489.47 «οὐ παρόψει Fr. οὐχ ὑπερόψει» brackets lost in our Greek).
  **Coordinator plate p0485 foot / p0486 head: NO line lost** — the Greek runs «… οὐρανοῖς· καὶ | διὰ τὸ ἔλεος τοῦ ἁγίου σου Πνεύματος»; the Latin's «propter viscera unigeniti Filii tui» is the Latin's own plus → fixer: drop the [?], T says so.
  Least sure: p0488.40 τοῦ Ἰσραήλ (LXX + Latin Jezreel: English «Jezreel», doubt); p0484.44 ἀνοίσω (LXX ἀνήσω); p0486.20 περιέπεις; p0490.46 σεαυτόν/ἑαυτόν; p0491.39 ἕξωμεν/ἕξομεν.
- **Translation burn ≈0.53M** (0.17 + 0.17 + 0.19).

## Step 2 — sweep (Sonnet, `SWEEP.md`) LAUNCHED 2026-11-28
