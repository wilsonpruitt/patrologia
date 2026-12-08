# RUN — Maximus the Confessor, *Vita* (BHG 1234; the Greek Life «ΒΙΟΣ ΚΑΙ ΠΟΛΙΤΕΙΑ»), PG 90.67–110, queue R7

Opened 2026-12-07 (Opus coordinator) under **Wilson's go: "Opus, go"** (burn stated ≈ 2.6–3.2M), right after R6 (*Acta*) was built and paused for his read.
Deploy / push / englishState each still wait for his OK. English exists? (setup checks; Allen–Neil translate the *Acta* dossier, and the Greek Life has had partial/other
translations: the setup agent lists what it knows WITHOUT web search; the badge defaults to the weak «New» unless a verified none-status exists — rule 8: do not hunt).
Agents THREE AT A TIME. Templates: `translate/maximus-acta/RUN.md` (same volume, same scan, same pipeline, just built) and `translate/maximus-capita-theologica/RUN.md`
(witness-based kt chain with myriobiblos).

## Setup (coordinator)
- **Scan:** `raw/pg-pdf/090.pdf`; OCR already done (`raw/kraken/pg-090/text/`). Second copy for the image check: `raw/pg-alt/wilson-dl/090--content.pdf` (page = ours + 2, R6-calibrated
  on pp. 58–114 — re-check the corners on the Vita's pages). ⚠ `raw/pg-alt/090--PatrologiaGraeca.pdf` is OUR OWN copy (not a witness).
- **Witness:** myriobiblos `raw/mirrors/myriobiblos-maximos/vita.html` (on disk) → `kt-witness.py`.
- **Edge known:** the *Acta* begin at p58 line 24 (col. 109): the Vita ends at p58 line 23. Combefis's *Notæ ad Vitam* begin at p114 line 28 (after the Acta's last line): they are the
  Vita's endnote apparatus (Opuscula precedent: Combefis's NOTÆ → cruces page with working translations), not text to translate as the work.
- ⬜ Setup (Sonnet): LAUNCHED.


## Setup DONE (Sonnet setup agent, 2026-12-07)

**Range and formula.** PG 90 pdf **p37** (title block, cols 67/68; Greek col 68) to **p58 line 23** (Ἀμήν., end of ΜΒʹ, col. 109); line 24 on = the *Acta* title. **col(left) = 2·pdf − 7 holds on every page** (corners read on the plate on pp. 35, 36 and 38-58: 63/64, 65/66, 69/70 … 109/110; **p37 is the title page and has no corner numerals**, 67/68 by the sequence from p36 = 65/66); Greek RIGHT on odd pdf pages, LEFT on even (so Greek col = 2·pdf − 6 odd / 2·pdf − 7 even: 68, 69, 72, 73, 76, 77 … 108, 109, the pairs of the myriobiblos column marks). **No duplicate or missing leaf** (word-set Jaccard of each page against its next two ≤ 0.11). `data/pg-column-maps/pg090.json`: 21 entries added (pdf 37-57; all existing entries byte-identical, `pages` 668 → 689), `work` string extended, `scanDefects.vita` added. `scripts/kt-scaffold.py`: `maximus-vita` added to WORKS (one dict entry; nothing else touched). **Front matter before the Vita (inventory only):** pp. 29-36 = Combefis's edition prelims: p29 general title of the *Opera omnia*, p30 *Epistola nuncupatoria*, pp. 31-33 *Fr. Combefisii Praefatio* (Latin), pp. 34-36 Gerasimus Vlachos's Greek letter to Combefis (Greek + Latin in parallel) with Combefis's reply (Venice, 13 June 1658) and two epigrams; **no monitum or preface to the Vita itself between p36 and the title block.** (The queue data `pg-byzantine-queue.json` gives the Vita as cols 67-108; the last lines are in col. 109.)

**Title.** Migne's title is «Εἰς τὸν βίον καὶ τὴν ἄθλησιν τοῦ ὁσίου πατρὸς ἡμῶν καὶ ὁμολογητοῦ Μαξίμου» / *In vitam ac certamen sancti Patris nostri ac Confessoris Maximi* (not «Βίος καὶ πολιτεία»). Anonymous on the page. English title proposal: *On the life and contest of our holy father and confessor Maximus* (ἄθλησις = contest, T note).

**Structure** (`STRUCTURE.tsv`). Parallel columns Greek / Latin throughout (no Latin-only leaf; no Greek-only leaf). **42 Greek sections, numerals Αʹ-ΜΒʹ** (Combefis's division; Latin column numbers I-XLII in parallel with italic summaries and bracketed roman paragraph numbers [i]-[xxix]: apparatus, Latin column only). The Greek numerals are Kraken-garbled in about half the sections (Αʹ, Δʹ, Ηʹ, Ιʹ, ΙΓʹ, ΙΕʹ, ΙΗʹ, ΚΗʹ, Λʹ, ΛΓʹ, ΛΔʹ, ΛΖʹ, ΛΗʹ; Γʹ and Εʹ lack the tick): take by sequence. **Latin-only parts:** the italic chapter summaries, the foot notes, and one full-width Latin band on p39 (Kraken read it as garbled Greek). **Foot notes** (Latin column; letters (a)-(c) and Scripture locators): ≈25 notes on pp. 41-44, 46, 48-52, 54, 55, 57, 58; none in the Greek; none on 37-40, 45, 47, 53, 56 (apparatus step, not in the scaffolds). **Combefis's *Notae ad Vitam*: p114 line 28 (heading [xcvii] AD SANCTI MAXIMI VITAM, cols 221/222) to p118 (cols 229/230), ending at the heading AD SANCTI MAXIMI ACTA ET COLLATIONES. (≈80% down p118): ≈4.7 pages, ≈4,700 Latin words (archive OCR count 467 + 3,304 + 942), continuous two-column Latin prose with Greek citations, no parallel Greek.** Not scaffolded.

**Words and chunks.** **8,412 Kraken Greek words** (the witness has ≈8,100 words for the Life; Kraken's count is inflated by p39's garbage and the title/Latin-leak lines) in **6 chunks vi-001…vi-006** cut at section boundaries (1,344 · 1,470 · 1,597 · 1,373 · 1,336 · 1,292: ss. 1-5, 6-12, 13-18, 19-26, 27-33, 34-42) and **2 briefs of 3 chunks** (bc-01 = vi-001-003, 4,411 words, pp. 37-48, with `WITNESS-DAMAGED.md` appended; bc-02 = vi-004-006, 4,001 words, pp. 48-58). `CHUNKS.tsv`, `CHUNKS-PLAN.tsv`, `BRIEFS.tsv`, `STRUCTURE.tsv`, `CARD.md`, `GLOSSARY.md`, `WITNESS-DAMAGED.md`, `_briefs/vi-001_003.md`, `_briefs/vi-004_006.md` written. kt chain: pages copied from `raw/pg-pdf/090.pdf` (pdftoppm 600 dpi, as `htr/pg-ocr.sh`: `raw/kraken/pg-090/pages/` is EMPTY on this machine, so the images were re-rendered) + text/xml/regions from `raw/kraken/pg-090/` into `raw/kraken/maximus-vita/`; kt-rules 380 changes (glyph 223, lexical 82, accent 75); kt-lost: 8 body lines (title line 3 of p37 and its Latin title leak; p38/p44/p50 Latin running heads; **p39 three lines, y 3154/4890/4980**) + 1 FOOT? line (p58 y 3629 = the *Acta* text, not ours); no body line restored by hand (RESTORED-LINES not needed); `kt-witness` (below); `kt-scaffold --checked` run for all 6 chunks.

**Witness** (`raw/mirrors/myriobiblos-maximos/vita.html`, 8,176 words, carries the Greek col. marks (68) (69) (72) … (109)): **covers the whole Life, Αʹ to «Ἀμήν.», no gap, no skip;** the per-block match: #0 p37:1 **72.2%** · #1 p38:17 **74.6%** (these two = the p37 clipping and the p39 ruin) · #2 p39:32 91.4% · #3 98.6% · #4 94.8% · #5 96.8% · #6 96.6% · #7 97.0% · #8 98.6% · #9 98.4% · #10 94.6% · #11 98.6% · #12 96.6% · #13 96.4% · #14 97.6% · #15 98.6% · #16 (122 words, to the end) 87.7%. **242 doubt rows** (217 replace, 14 insert, 11 delete; 46 split/join only; 52 «large block» differences counted not listed: all are the 60-word window overlaps of the script or p37/p39 title/damage) → `raw/kraken/maximus-vita/checked/WITNESS.tsv` + `DOUBTS.tsv`. Rows by page: p37 41 · p38 13 · **p39 56** · p40 7 · p41 4 · p42 16 · p43 4 · p44 7 · p45 9 · p46 10 · p47 3 · p48 5 · p49 3 · p50 10 · p51 5 · p52 5 · p53 6 · p54 6 · p55 8 · p56 10 · p57 4 · p58 10 (all in lines 1-23). The witness itself errs here and there (e.g. «Μύροις» vs Kraken «Εύροις» p58.13: the witness is right: the bishop «ἐν Μύροις»).

**Damage** (looked at on the page images: p37, 39 whole; bottoms of 40-58; top corners of all; others by witness counts). (1) **p37: Greek column CLIPPED at the right edge of our scan, every line loses its last 1-4 letters** (41 witness rows; the title page is also the page with no corner numerals); the Latin title block above is whole. (2) **p39: the whole page smeared/blotted** (bold, filled-in letters): the Greek column (col. 72) is unreadable in lines 1-19 and 31-38, three lines lost, 56 witness rows, the full-width Latin band read as Greek garbage; the corner numerals read «7.» / «72». (3) **Black vertical bar at the left margin pp. 40, 42, 50** (line openings at risk; p42.01 a stray `Α`; p42 has 16 witness rows). (4) Small right-edge specks p57; print signatures `PATROL. GR. XC.` + `3` / `4` at the foot of pp. 40 and 56. (5) Garbled Greek numerals (list above). Remedy built in: `WITNESS-DAMAGED.md` (the myriobiblos text of cols. 68 and 72, appended to bc-01), the CARD's «Scan defects» and the brief's READ FIRST. **The image check (kt-sheet) must open p37 and p39 first.**

**English already published (from memory, NO web, nothing verified here).** `data/pg-toc/english-prior.tsv` row 941 (vol 90, startCol 67, 42 cols) already records **«yes — Neil & Allen, *Life of Maximus, recension 3* (2003)»**: so there is NO verified none-status and the badge is the weak **«New English translation»** (CLAUDE.md rule 8; do not hunt). Other things I recall, hedged: Sebastian Brock, «An Early Syriac Life of Maximus the Confessor», *Analecta Bollandiana* 91 (1973) (the Syriac hostile Life, a different text); Allen–Neil's *Maximus the Confessor and His Companions* (OUP 2002) translates the *Acta* dossier, not (I believe) this Greek Life; Booth, *Crisis of Empire* (2013) and Berthold's *Selected Writings* (1985) paraphrase it. Which recension Migne's text is, and how far the 2003 version overlaps with it, is not checked.

**Burn** (not a go): 8,412 Greek words × ≈340K tokens / 1,000 words ≈ 2.9M, inside the opening's 2.6-3.2M; the *Notae* are separate.

**Open questions, each with a proposal.**
1. **Notae ad Vitam** (≈4,700 Latin words, p114:28-p118): apparatus: proposal = a cruces page with working translations (Opuscula precedent), NOT a translation of the work; scaffold with `kt-scaffold-latin.py` later, only on the coordinator's go.
2. **Latin column of the Life** (chapter summaries, roman bracket numbers, foot notes): proposal = out of the English as the *Acta*'s bracket numbers; the foot notes go to the apparatus step (≈25, Latin); the italic summaries could serve as a TOC (OCR unreliable: read at the plate first) — proposal: no TOC from them.
3. **Title/author:** the page names no author; proposal: «Life» with Migne's title, no byline; the badge weak.
4. **Damaged pages:** proposal = translate p37/p39 from the witness + facing Latin (as built), image check opens them first, and the build marks those two pages' words as witness-sourced in the apparatus.
5. **Chunk size/brief size:** 6 chunks of 1,290-1,600 words in 2 briefs of ≈4.2K (R6's were 3-5K); proposal: keep, launch bc-01 and bc-02 together.
6. **Glossary § XIV and the CARD** are proposals (⬜), written from the Latin heads and a skim of the witness, NOT from a full read of the Greek: the coordinator rules the open terms (θεῖος/ὅσιος, ὑπογραφεύς «first secretary», ἄθλησις «contest», names).

**Could not do.** No kt-to-site/`WORKS` entry (not asked); no image-sheet check; no reading of every chunk's Greek (only the damaged pages, the section starts and the ends were viewed); Latin chapter summaries from OCR are unreliable.

## Coordinator rulings on the setup (2026-12-07)
1. *Notæ ad Vitam* (p114:28–p118, ≈4,700 Latin words): apparatus → cruces page with Sonnet working translations (Opuscula precedent); scaffolded AFTER translation.
   ⚠ The setup found **«AD SANCTI MAXIMI ACTA ET COLLATIONES»** on p118: Combefis's *Notæ ad Acta* belong to **R6**, which shipped its build WITHOUT them. ⬜ Owed to R6 (same
   treatment); raise with Wilson with the R6 read — it changes R6's cruces page, not its text.
2. Latin roman numbers and italic summaries: out of the English. Foot notes (Latin only, ≈25) → apparatus step.
3. Title as the GLOSSARY ruling; byline: no author (Migne's page names none).
4. p37 (clipped right) and p39 (smeared): from the witness + facing Latin; image check opens them FIRST, and on ALT2.
5. Two briefs, launched together (Opus). 6. Glossary: rulings at the head of § XIV.
Badge: weak «New» (`data/pg-toc/english-prior.tsv` row 941: Neil & Allen, *Life of Maximus*, recension 3, 2003).
- Translators T1 (bc-01, vi-001–003) and T2 (bc-02, vi-004–006) LAUNCHED (Opus).
- ✅ T1 (vi-001–003, ss. 1–18): 4,411 Greek words; 56 notes; 245 OCR rows. p37 clips filled from the witness (one row each); p39 from the witness + Latin (doubt rows).
  Negatives: p0042.42 Kraken «μάθ᾿» = μήθ᾿ (series μήθ᾿ … μήτε, Latin *nec*) → image check. Brackets: p0042.09–10 supplement (close point uncertain), p0044.30 variant, p0046.35.
  Possible misprints (witness agrees): p0044.14 διέστρεψε (κατέστρεψε?), p0046.31 Ὅσπερ (ὅπερ?). Terms decided: πρόεδρος president, φροντιστήριον monastery, ἰδίκτον edict.
- ✅ T2 (vi-004–006, ss. 19–42): 4,001 Greek words; 52 notes; 164 OCR rows; the Life ends p0058.23 «Ἀμήν». Section numerals sequence-checked. Negatives all agree with the Latin.
  Doubts for the image check: p0052.15 ἐν/ἐφ᾿ ἡμῖν; p0052.33/37 (μίαν lost?); p0051.38 (Latin adds Mesembria); p0051.14 ἔχων/ἔχον; p0057.33 ἐγκαθειρμένῳ; p0050.24 πίλοις [πτίλοις].
- **Coordinator rulings after translation:** (1) ἐνέργεια = **operation** everywhere (setup's § XIV line said «activity», against the corpus rule at GLOSSARY l.73 and the *Acta*:
  both translators followed it, 15 «activit-» hits → the sweep converts); (2) CARD's ΜΑʹ–ΜΒʹ addressee corrected: Maximus is «thou» (T2 right).
- Sweep (Sonnet) LAUNCHED.
- ✅ Sweep (Sonnet): `SWEEP.md`. 20 «activity» → operation; ὅσιος venerable / ὁ ἱερὸς ἀνήρ «the sacred man» (8); Schimaris → Schemaris (the *Acta* form); 4 duplicate P notes dropped;
  notes hygiene ≈15. **Rulings on its 7 questions:** (1) title ὁσίου → **«venerable»**: English title becomes *On the Life and Contest of Our Venerable Father and Confessor Maximus*
  (fixer applies in vi-001 and the registry); (2) generic «you» left; (3) «sacred man» adopted; (4) p37/p39 reader note: decided AFTER the image check (if the second copy reads them,
  the Greek is Migne's and no note is owed); (5) Byzantium: P note at first use (fixer); (6) «[president]» stays; (7) dates: fixer checks against the *Acta* notes.
## Step 3 — image check: `kt-sheet` → 289 rows, 13 sheets (265 word, 24 line). Brief `IMAGE-CHECK-BRIEF.md` (p37/p39 on the second copy, page = ours + 2).
Readers (Opus): A sheets 1–7, B sheets 8–13 LAUNCHED.
- ✅ Image check A (sheets 1–7, 168 slots): **R 156 · P 5 · M 1 · ? 6.** p37/p39 read on ALT2 (calibrated off its neighbours: pdf 40 = 69/70, 41 = 71/72). Every negative R
  (p0042.42 **μήθ᾿ printed**). **p0042.09–10: Migne prints NO brackets** («ᾜδει γὰρ … Ὡς δ᾿ Ἡράκλειος» is plain text) → coordinator: row .09 = R with plate «ᾜδει» (no «]»); the English
  drops its [ ] and the supplement T note. p0044.30 bracket printed whole. P: διέστρεψε, πράξοιεν, σαφῆ·, συγχυσιν, ταυτῷ. M: p0045.48 «τοῦσο» (τοῦτο). ?: 5 breathings/accent;
  **p0044.23 plate prints Πύῤῥον (acc.)**, the reading's nominative is wrong → pass 2 / fixer.
- ✅ Image check B (sheets 8–13, 121 slots): R 85 · P 4 · M 11 · ? 21. Merged `IMAGE-CHECK.tsv`: **R 241 · P 9 · M 12 · ? 27.** All negatives R. Sense rows: p0051.38 the Greek names
  no place (Mesembria is the Latin's); p0052.15 ἐν printed; p0052.33 μίαν NOT printed; p0051.14 ἔχων printed = M (ἔχον); p0057.33 ἐγκαθειρμένῳ = M. Brackets printed: p0046.35,
  p0054.24, p0050.24 (with a mark inside → pass 2).
## Pass 2: 27 `?` rows → 2 sheets (`sheets2/`). Brief `PASS2-BRIEF.md` (+ 3 extra reads). Reader (Opus) LAUNCHED.
- ✅ Pass 2 (Opus): 27 → R 9, ? 18 (all breathings, unreadable on both 1-bit copies: the translator's reading displays, as R6). Extras (`PASS2-EXTRA.md`): p0057.27 = **press variant**
  (OURS ἀπάγομένους / ALT2 ἀπαγομένους) → P + crux; p0050.24 a bare italic «f» (no point) before πτίλοις inside Migne's bracket (= *forte*, apparatus); p0042.09 no bracket, confirmed.
  ⚠ Pass 2 wrote its sheets into `sheets/` (not `sheets2/`); pass-1 sheets regenerated (289 rows), verdicts unaffected.
- **IMAGE CHECK FINAL: R 250 · P 10 · M 11 · ? 18.** kt-apply → applied 192, applied~ 18, doubt-same 17, already 3, **NOT FOUND 20** (`verify/NOT-FOUND.txt`: 12 are p37/p39
  clipped/smeared words → hand patches from ALT2 at build; «…» rows p0039.39–40 must NOT be applied literally (R6 build bug 2)).
## Step 4 — apparatus: (a) Migne's foot notes pp. 37–58 (Sonnet); (b) Combefis's *Notæ ad Vitam* + *Notæ ad Acta* (Sonnet; the R6 debt). LAUNCHED together.
- ✅ Apparatus (a), Sonnet: all 22 pages read; **23 foot notes** (18 lettered, restarting per page, no gaps; 5 numbered Scripture locators, keys illegible, refs read);
  p58 (a) belongs to the *Acta* (dropped by place.py). 5 inline bracket marks. `notes/result-1.jsonl`, `place.py`, `APPARATUS.json`. Notes bearing on the English: p57 (a)
  death date (Hypomnesticon: 24 July) vs the Life's 13 August; p52 (a) ἐν ἡμῖν deliberate; p54 (a) *casula*.
- English fixes listed (`ENGLISH-FIXES.md`, 14 items); fixer (Sonnet) LAUNCHED alongside the Notæ agent.
- ✅ English fixer (Sonnet): ENGLISH-FIXES items 1–14 applied to vi-001…006.en.md. Notes: 1 deleted (vi-002 bracket note), 5 added (Byzantium P, τοῦσο, ἔχων, διάφορον, ἐγκαθειρμένῳ), 7 reworded (vi-002 n2, vi-003 n2/n12, vi-004 n9, vi-005 n4/n5/n10 clause, vi-006 n12); heading ὁσίου → «Venerable»; OCR rows edited: 4 (p0042.05/.09/.10, p0044.23). Final note counts 12/21/22/17/17/17; every marker paired once, numbering continuous. n12 finding: 24 July is the disciple Anastasius's death (Hypomnesticon), not Maximus's: no conflict with 13 Aug.
  ⚑ Coordinator correction: ENGLISH-FIXES item 11 misread Combefis p57 (a): the 24 July is the DISCIPLE Anastasius's death (Life §39), not Maximus's; no conflict (Acta 0010/0017:
  Maximus 13 Aug 662). Fixer caught it. ⬜ Build: move the disciple's date from vi-006 n12 (§40) to a note at §39 «as his namesake has handed down».
- ✅ Combefis's notes (Sonnet): **Notæ ad Vitam** pdf 114–118 (cols 221–230), 19 notes, 4,442 La / 6,873 En → `notes/NOTAE-VITA.jsonl`; **Notæ ad Acta** pdf 118–122 (cols 229–238),
  15 notes, 3,784 La / 5,731 En → `translate/maximus-acta/notes/NOTAE-ACTA.jsonl` (the R6 debt). Continuous essays, one record per paragraph (no call marks); Combefis's 1675 page
  numbers [xcviij]… kept inline. ⬜ «AD MAXIMUM PRO ELOGIO» (p122–123, ≈1,466 words, Combefis on the eulogies) → same agent RESUMED, NV-20 on.
- `BUILD.md` written (12 items); build (Sonnet) launches when the *Pro elogio* is in.
- ✅ *Pro elogio* (p122–123, ends «ditet.»; p124 = Monitum to Ad Thalassium): NV-20…24, 1,353 La / 2,003 En (Anna Comnena's Greek read at the plate). NOTAE-VITA now 24 records.
## Step 5 — build (Sonnet, `BUILD.md`) LAUNCHED.

## Build DONE

Built LOCAL 2026-12-07 (not committed, pushed or deployed). Page `site/pg/90/vita/`, registry key `maximus-confessor-vita`, slug `vita`.
- 6 chunks (vi-001..006), 43 paragraphs / 227 sentences, alignment 100% sentence-level; 105 cruces in the kt step (129 in the index), 28 placed foot notes, 24 Combefis notes (Vita) + 15 (Acta) in the cruces pages.
- Greek patches 156 (hand 48, table 108); bands 85; breaks 43. Built Greek: 0 «…»; printed brackets only at p44.30, p46.35, p50.24, p54.24.
- plate-gate 0 markers; scan-raw-markers clean; preflight 11/12 (polarity owed).
- Acta work page byte-identical; only its cruces page changed (+15 Combefis notes). Opuscula, Capita theologica, caritate, Thalassium, Disputatio, Sophronius kt-to-site output identical to pre-edit.
- Guarded shared-script edits: kt-to-site (CONF, Combefis section, pressvariants), build-work-page-pg (plain "Anonymous" byline and bare title for key «Auctor incertus»).
- DRAFT About and RECENT line await Wilson.
- ✅ Build committed e90246f4 (local). Coordinator notes: build fixed 17 p39 «doubt-same» lines from ALT2 and a kt-apply `plate=` truncation bug (5 sites); p55.04 μεταβραχὺ left as
  printed; anonymous byline via a guarded `build-work-page-pg.mjs` branch (key «Auctor incertus»); *Acta* work page byte-identical, its cruces page +15 Combefis notes.
## Step 6 — blind read (Opus, 2 readers: R1 0001–0003, R2 0004–0006), brief `data/briefs/MAXIMUS-VITA-BLIND-READ-BRIEF.md`. LAUNCHED.

## Blind fixes + rebuild (R7, 2026-12-07; LOCAL, not committed/pushed/deployed)
- **English (vi-001.en.md, cards):** §3 «things that are lifted up» → «things that exist lifted up»; §3 the either/or recast as a denial («it is far from being so much as sayable that anything of the sort ever concerned that man, or that it became bearable to him …»), T note n5 reworded (denial, not questions); §5 «not an office rather than» → «not an office so much as an accountable service». F4 rejected (supra-essential = Maximus series rule); duplicate ⟦sN⟧ per paragraph by design.
- **Greek doublings (item 6), cause:** kt-apply's `plate=` form for a `doubt` row carried its own context word (`plate=προὔφερε· τὴν ἐνέρ-γειαν`, `plate=εἰ μία ἐνέργεια, φησὶν, δύο θείη`, `plate=οὐκ ἂν`) while the printed token `from` was only the last word(s) of that span, so the replacement re-inserted the context beside the original. Not a hand/table patch over a corrected word. Fixed at the source, `raw/kraken/maximus-vita/checked/` p-0052 l33, l37 and p-0054 l51 (the IMAGE-CHECK `plate=` comments left as they are: re-running kt-apply would regress them). Greek 0005: 1299 → 1293 words.
- **Audit (all 6 built Greek chunks, n=1..6 adjacent repeats + n>=3 repeats within 10 tokens, plus chunk joins):** the 3 fixed + 1 adjacent («Ὧν οὐσία μία, μία ἔσται», p52 l42) + 7 near repeats (p41 «καὶ ὅσον ἐν», p45 «καὶ ὅσοι τοῦ», p51 «διὰ τὴν ἕνωσιν» ×2, p52 «καὶ ὁ τῆς», p52 «καὶ τί τὸ», p55 «καὶ πρὸς τὸν»); each crop seen at the plate, all printed twice by Migne except the 3 fixed (printed once).
- **Rebuild:** place → kt-to-site → mark-sentences → WIDE_PARA align (43/43 ¶ sentence-level, 100%) → verify OK → plate-gate OK (0 markers) → build-work-page-pg → index-work-pg → build-site → build-lookup-grc; `data/volumes.json` restored; polarity recorded (6 chunks, 1 site). Guarded fix in `build-landing.mjs`: the anonymous Life's bare `<title>` (no «Author, » prefix) failed its title regex; fallback only for pg-key maximus-confessor-vita (author «Auctor incertus»; landing output unchanged). *Acta* work page byte-identical (a stray rebuild of it, date stamp only, was reverted); scan-raw-markers clean; preflight 12/12.
