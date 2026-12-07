# RUN — Maximus the Confessor, *Acta* (Relatio motionis, Disputatio Bizyae, letters, Hypomnesticon) + Ep. ad Anastasium, PG 90.109–222, queue R6

Opened 2026-12-07 (Opus coordinator) under **Wilson's go: "Opus go for r6"** (burn stated ≈ 7–8M).
Deploy / push / englishState each still wait for his OK. English exists (Allen–Neil 2002 OECT; 2015 OUP) → weak badge only.
Agents THREE AT A TIME (CLAUDE.md rule 5). Templates: `translate/maximus-capita-theologica/RUN.md` (same volume, same
`pg090.json` / `090_djvu.xml`) and `translate/maximus-ambigua/RUN.md` (setup parts 1 + 2, R3 lessons).

## Why R6 now (2026-12-07)
R5 (*Additamenta*, Epifanovich 1917) is NOT in Migne: moved to the print plan for vol. IV (see `MAXIMUS-CANON.md` §3a).
R6 is the next migne.app work.

## Setup 2026-12-07 (coordinator)
- **Scan:** `raw/pg-pdf/090.pdf` (757 pp.; archive.org `patrologicursus55migngoog`).
- **OCR: already done** by the whole-volume run: `raw/kraken/pg-090/text/p-NNNN.txt` (DONE flag present). No Kraken wait.
- Text grep: Acta-like headings on pdf p58 and p69; p114 holds an encomium-like piece («…Μάξιμε, ὑπέστης προθυμότατα»).
  ⚠ The front-matter map is NOT col = 2p − 7 here (that is the map at p430): the setup agent reads corners on every page.
- **Witness:** myriobiblos has NO Acta (only `vita.html`, which is R7). The Acta run without a witness: the image check carries more.
- ⚠ **Latin-only pieces likely.** Some of the dossier survives only in Anastasius Bibliothecarius's Latin (the Hypomnesticon
  and the Ep. Anastasii ad Theodosium are candidates). Migne prints Latin alone where the Greek is lost. The Kraken
  Greek model cannot read those. Setup part 1 inventories them; the coordinator rules (PL 129 TEI? plate OCR? out of scope?).
- ⬜ Setup (Sonnet): part 1 structure + part 2 kt chain, chunks, briefs: LAUNCHED.

## Setup DONE (Sonnet setup agent, 2026-12-07)

**Range and formula.** PG 90 pdf p58 line 24 (col 109, Relatio title, below the end of the Vita) to pdf p114 line 27 (col 221/222; line 28 is Combefis's *Notae ad Vitam* heading, not this work). col(left) = 2*pdf - 7 on all 57 pages (corners read on every page, no duplicate or missing leaves); Greek LEFT on even pdf pages, RIGHT on odd. Column-map entries added to `data/pg-column-maps/pg090.json` (pdf 58-114; the 611 existing entries byte-identical, `scanDefects.acta` added); `maximus-acta` added to `scripts/kt-scaffold.py` WORKS.

**Piece inventory.** GREEK: Relatio motionis (p58:24-p70:1), Ep. ad Anastasium (p69-70:1), Disputatio Bizyae (p71-89:25), Hippolytus Greek fragments (p93-97:22), Adv. Constantinopolitanos + Officium, canon of John, Exapostilaria, Synaxarion (p104-114:27). LATIN-ONLY (not scaffolded): letter to the Calaritani (p70-71 run), Ep. ad Theodosium (pp. 89-92, 98-100, around the Hippolytus fragments), Hypomnesticon (p100-104); also pp. 90-92 and 98-103 entirely. PL 129 TEI idno 9284 holds the Latin: Calaritani at 0623A-0626C (~7,964 words incl. adjacent text), Hypomnesticon from 0681D, Ep. Theodosium near 0664-0681; fuzzy match to the archive OCR 0.7-0.8, a rigorous diff is still owed.

**Greek words and chunks.** 16,488 Greek words in 11 chunks (ac-001..011), 4 briefs (bc-01..04); `CHUNKS.tsv`, `CHUNKS-PLAN.tsv`, `STRUCTURE.tsv`, `BRIEFS.tsv`, `CARD.md`, `GLOSSARY.md`, `_briefs/` written. kt chain: kt-rules done (567 changes); no witness exists, so `checked/` = copy of `ruled/` with an empty DOUBTS.tsv header; kt-lost run.

**Damage.** p83 right foot; dark left-margin stripe pp. 82-87; p58 italic sub-title lost; two lines lost on p70; p85 garbled line; p93 Hippolytus heading partly lost; p110 Exapostilarion heading garbled.

**Open questions (each with a proposal).**
1. Latin-only pieces: proposal = take the Latin from PL 129 TEI 9284 (after a rigorous diff against the plate OCR), translate nothing now.
2. Combefis's Notae: proposal = out of scope.
3. Hymnography (p104-114): proposal = in, as verse, transliterated genre words.
4. Hippolytus fragments: proposal = testimonia in ac-009, quoted in « ».
5. Roman bracket numbers: proposal = apparatus, out of English; Greek numerals = bold section numbers.
6. Speaker labels: proposal = MAXIMUS. / THEODOSIUS. capitalised, narrative speakers inside prose (CARD.md).

**Could not do.** No witness, so no kt-witness step; PL TEI Latin diff only fuzzy; the draft glossary Acta section (XIII) and card are proposals, not read against the full Greek; no page-image checks of damage beyond the survey; last-line counts of p114 and p89 from the line table.

## Coordinator 2026-12-07 — setup accepted; rulings
1. **Latin-only pieces: IN this work, translated** (Wilson's go names the Hypomnesticon and Ep. Anastasii; R6 = the dossier as
   Migne prints it). Source = Migne's PG 90 Latin, scaffolded with `scripts/kt-scaffold-latin.py` (Sophronius *Orationes*
   precedent, PG 87.3), NOT PL 129. ⚠ That script drops words and whole lines at column tops (Sophronius RUN): **PL 129 TEI 9284
   (Collectanea, untranslated in PL) is the second witness** for every Latin chunk, a clean text to diff against. Pieces: letter
   to the Calaritani (p70–71), Ep. ad Theodosium (pp. 89–92, 98–100, with the Greek Hippolytus fragments inside it),
   Hypomnesticon (pp. 100–104). Latin scaffold = a Sonnet setup step (part 3), beside the Greek translators.
   ⚑ Later, not now: our English of these pieces could also serve 9284 on the PL side (one translation, one home: link, don't re-host).
2. Combefis's *Notae* (p114 line 28 on): OUT (they annotate the Vita; R7's question).
3. Hymnography (p104–114): IN; lines as printed; `translation-style.md` "Greek verse" V-rules where they apply; genre words
   transliterated (troparion, kontakion, oikos, heirmos, theotokion, exapostilarion) with a T note first time.
4. Hippolytus fragments: as proposed (« », S note, in ac-009).
5. Bracketed roman numbers: apparatus, not in the English. Greek numerals = section numbers, by sequence.
6. Speakers: as the CARD (the Disputatio cum Pyrrho convention).
**Burn revised:** 16.5K Greek + ≈10K Latin (estimate) ≈ 8.5–9.5M, vs 7–8M stated (the queue's 21K was low). Reported to Wilson.

## Translators (Opus, three at a time)
- bc-01 (ac-001–003), bc-02 (ac-004–006) LAUNCHED + Latin scaffold (Sonnet, part 3). bc-03, bc-04 as slots free.
- ✅ **Wilson 2026-12-07: "carry on regardless of the cost. i would like to have the latin facing english on the passages with
  no greek."** → burn cap lifted for R6; Latin-only chunks build per `LATIN-ONLY-SPEC.md` (Migne's Latin = the source column,
  as Sophronius so-019–021 / Opusc. mo-015). Part 3 agent told.
