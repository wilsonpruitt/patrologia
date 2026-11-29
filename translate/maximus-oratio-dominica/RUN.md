# RUN — Maximus the Confessor, *Expositio orationis dominicae* (PG 90.872–909), queue #10

Opened 2026-11-28 (Opus coordinator). **Wilson's go 2026-11-28: "Opus go"**, given on a ≈0.75M figure (the queue's old 115K/1,000-word rate);
the measured rate on recent works is ≈250K/1,000 (resume note) and #9 ran ≈3.3M for 8.7K words → realistic **≈1.6–2.4M** for ≈6.4K words.
⚠ Restated to Wilson before any agent launches. Models: Opus translation + Opus blind read, Sonnet volume steps. Work dir / Kraken key `maximus-oratio-dominica`.
English exists: **George C. Berthold, *Maximus Confessor: Selected Writings* (Paulist, CWS, 1985)** → weak badge only.

## Setup 2026-11-28
- **Column map** `pg090.json` extended to p458: corners read p450 = 893/894, p458 = 909/910 (Greek left) → col = 2×page − 7 holds (p440 = 873/874 already verified).
- **Range** p0439:25 (title «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ / ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ ΤΟΥ ΠΑΤΕΡ ΗΜΩΝ, ΠΡΟΣ ΕΝΑ ΦΙΛΟΧΡΙΣΤΟΝ / ΕΡΜΗΝΕΙΑ ΣΥΝΤΟΜΟΣ»,
  below the end of Ps 59 «αἰῶνας. Ἀμήν.») – p0458:34, incl. **Migne's Greek ΣΧΟΛΙΑ αʹ–ηʹ** (p0458.05–34, after «Ἀμήν.»). *Liber asceticus* begins p0459 (not ours).
- **Witness**: myriobiblos `raw/mirrors/myriobiblos-maximos/paterhmon.html`.
- `kt-scaffold.py` WORKS entry added.
- Kraken launched 2026-11-28 on pp. 439–458 (20 pages) beside the whole-PG run (PG 119).
- ✅ Kraken 20/20 → kt-rules 253 changes (glyph 148, accent 78, lexical 27).
- **Lost-line audit:** kt-lost: 2 BODY = garbled Latin heads (not ours); FOOT? p0446 y=6121 = Migne's note (l) (apparatus, correct). **p0439: the first two Greek lines of
  the prologue were lost** (one never segmented, one misclassed FOOT?): **restored by hand from the plate** (`RESTORED-LINES.tsv`), kt-rules re-run.
  Witness scan (every run of ≥5 myriobiblos words absent from the base): only myriobiblos's own page header/footer → **no other body loss**.
- Witness `kt-witness.py` paterhmon: 13 blocks, 92–99% matched → **193 rows** in `checked/DOUBTS.tsv` (36 large blocks skipped).
- Plate seen at p450/458 corners: p0446 foot carries a lettered note «(l) Τὴν παγίαν καὶ ἀμετάθετον. Male Cat. παναγίαν …» → a lettered apparatus layer exists (read at the apparatus step).
- **CARD** (`CARD.md`, from Q&D's: treatise shape, lemmata, the seven mysteries' fixed English, SCHOLIA αʹ–ηʹ in od-006) · **GLOSSARY** = Q&D's + its sweep rulings at the head.
- **Chunks** (6, page ends): od-001 p0439:29–p0442 (1,071) · od-002 p0443–0445 (945) · od-003 p0446–0448 (1,208) · od-004 p0449–0451 (1,143) · od-005 p0452–0454 (1,151) ·
  od-006 p0455–p0458:34 (1,391, incl. the 8 scholia) = **6,909**. Briefs `_briefs/od-001_002`, `od-003_004`, `od-005_006` (≈13K words each).
- ⏸ **STOPPED before Step 1 for Wilson's OK on the corrected burn** (≈2–2.5M all-in, not 0.75M).
