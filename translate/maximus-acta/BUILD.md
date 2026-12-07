# BUILD brief — Maximus *Acta* (PG 90.109–222), local build (Sonnet; written by the coordinator 2026-12-07)

Do the LOCAL site build of `maximus-acta` (19 chunks: ac-001–011 Greek, ac-012–019 LATIN-ONLY) following two recipes: the Greek chunks as the *Capita theologica*
(`translate/maximus-capita-theologica/BUILD.md` and its RUN.md "Build DONE": same volume PG 90, same pipeline, built 2026-12-06), and the Latin-only chunks as the
*Opuscula*'s mo-015 / the Sophronius orations (`translate/maximus-opuscula/BUILD.md` item 4 and its RUN.md build step; `translate/sophronius-orationes/RUN.md` "Step 5 DONE";
`translate/sophronius-orationes/LATIN-ONLY-SPEC.md`). Read `~/patrologia/CLAUDE.md` first, then `translate/maximus-acta/RUN.md` whole, `ENGLISH-FIXES.md`, and both recipes.
Local only: **do NOT deploy, do NOT push, do NOT commit** (the coordinator commits). Max 3 parallel processes. If a step fails twice for the same cause, stop and report.
After any rebuild, restore `data/volumes.json`'s `generated` date with `git checkout data/volumes.json` if that is its only change.
⚠ `scripts/kt-to-site.py`, `scripts/kt-apply-latin.py` and `scripts/kt-sheet-latin.py` are SHARED: add a CONF entry / a guarded branch for this work only; any code change must leave
every other work's output byte-identical (rebuild the *Capita theologica*, the *Opuscula* and Sophronius at the end and confirm, `generated` dates aside).

## The work
1. **Pages 58–114, col(left) = 2·pdf − 7** (`data/pg-column-maps/pg090.json`), Greek LEFT on even pdf pages, RIGHT on odd; pp. 70–71, 89–92, 98–104 carry Latin-only text (no
   Greek column, or Greek on part of the page only: read `CHUNKS.tsv`, `STRUCTURE.tsv`). Base: `raw/kraken/maximus-acta/checked/` (kt-apply, passes 1+2, already run). The work
   begins at p0058 line 24 (above it = the end of the *Vita*: must not leak in) and ends at p0114 line 27 (below = Combefis's *Notæ ad Vitam*: must not leak in).
2. **READING ORDER (the registry's chunk order; the page interleaves Greek and Latin-only pieces):**
   ac-001, ac-002, ac-003, **ac-012** (p70–71, Anastasius's covering letter, after the Ep. ad Anastasium ends at p70 line 1), ac-004 … ac-008 (Disputatio, ends p89 line 25),
   **ac-013** (p89: the Latin doxology «Gloria tibi…», then the letter to Theodosius), ac-014, **ac-015 split in two**: **ac-015** = § XVI only (p93 top; English line 3, «[179] **XVI.** …»,
   and its notes), then **ac-009** (the Greek fragments of Hippolytus, p93–97, §§ 17.–24.), then **ac-015b** (the *Syllogismi* heading and §§ XXV–XXIX, p97 lower–p98), ac-016,
   ac-017, ac-018, ac-019 (p104 top), then ac-010 (p104 Greek, *Adv. Constantinopolitanos* + Office I), ac-011 (Office II, canon, exapostilaria, synaxarion).
   **The split of ac-015:** make `ac-015b.md` / `ac-015b.en.md` (+ `.lines.tsv` rows of pp. 97–98) from the p97–98 part; renumber both files' notes from 1 (markers and
   definitions; cross-references «see note N, ac-015» elsewhere in the work must follow: grep and fix). If the pipeline cannot take a chunk id with a letter, use `ac-020` and say
   so. Report the exact cut.
3. **Latin-only chunks (ac-012–019, ac-015b):** the Sophronius Latin-only page type, Latin = Migne's Latin column facing the English (Wilson's requirement: «latin facing english on the
   passages with no greek»). Source = the scaffold lines (`ac-0NN.lines.tsv`, re-scaffolded 2026-12-07 with the column tops and feet restored: `raw/kraken/maximus-acta/LATIN-RESTORED-LINES.tsv`
   is already IN them — do not add it twice) with the image-check verdicts applied: adapt `kt-apply-latin.py` (it discovers chunks with `pages:` and no `range:`; it is
   Sophronius-hardcoded in DROPS / FOOT_DROPS / CALL: add a guarded maximus-acta branch): **R rows applied**; **P rows: the printed form stands** (and every `[w9284: …]` fill
   that a verdict withdrew comes OUT of the Latin: ac-013 p0089.R.03 «sanctum et», ac-014 p0091.R.13 «(Habac. III,», ac-015 p0098.R.03 «et», ac-016 p0099.L.29 «id», p0099.R.47
   «(III Reg. XVIII,», ac-017 p0101.R.25 «et ipsis», ac-018 p0102.L.51 «tribus», p0103.R.03 «eorum», ac-019 p0104.R.25 «et»); **confirmed fills lose their bracket** (they are Migne's
   text); **M rows → PRINT-ERRORS (Latin), never applied**. Verdict files: `IMAGE-CHECK-LATIN-ac-0NN.tsv` + `verify/LATIN-PASS2.tsv` (pass 2 REPLACES the `?` rows by tag).
   Write `verify/LATIN-HEADS.tsv` from `verify/LATIN-HEADS-PLATE.md` (the coordinator's plate reads of every heading band: «ANASTASIUS.» p70; the doxology p89; the letter heading p89;
   the Hypomnesticon heading p100) and `verify/LATIN-OVERRIDES.tsv` from the P/M/? rows as the Sophronius build did. Lettered note calls «(a)» «(b)» and raised numerals in the
   Latin are CALLS (strip from the text, record in LATIN-CALLS.tsv); bracketed roman numerals «[xliij]» etc. are section numbers (drop from the displayed Latin, as Migne's apparatus).
4. **Greek patches** (`verify/GREEK-PATCHES.tsv`, write it): the 10 kt-apply NOT FOUND in `verify/NOT-FOUND.txt` (the fixer's resolution of each is in RUN.md: p0072.36 stays as
   printed; p0078.51's word is already at .52; p0089.10–12 the bracket in full); the 4 `RESTORED-LINES.tsv` lines (check `checked/` and insert any that is absent, minding line shifts);
   the OCR tables' stray / heading / numeral rows: running heads «ACTA.», «S. MAXIMI CONFESSORIS», leaked Latin headings and Latin foot-note lines (e.g. p0069.45 «Μxvι,»), band letters,
   lone «]» at line ends on pp. 78–89 (column-rule artefacts: DROP), note calls in the Greek (p0060.36, p0060.39, p0078.09 «(a)», p0094.45, p0106 «[.», p0111 «(.»: strip and record);
   section numerals as the plate prints them (ΙΗʹ p0094.03; «λόγου ζʹ» p0096.24; the Disputatio's numerals, readers' `plate=`); the headings p0112.37 «Ὠδ. ϛʹ. Ὁ εἱρμός. Χιτῶνά μοι»,
   p0114.15–16 «ΕΞΑΠΟΣΤΕΙΛΑΡΙΟΝ.», the two «Θεοτ.» (p107, p114). **Migne's brackets stay in the Greek as printed** (p0072.19 «ὥρισεν [προώρισεν]», p0078.09–12, p0082.21, p0089.10–12,
   p0105 ×3, p0106.09–10, p0107.14–15). The M rows (`verify/PRINT-ERRORS.tsv`, 48) are NOT applied.
5. **Paragraph breaks** = each title/heading, each numbered § of the Relatio (1–15) and the Disputatio (1–33), each fragment 17.–24., each troparion / heirmos / theotokion heading in
   the offices; matched by sequence to the English; list any you placed by hand.
6. **Apparatus**: copy `translate/maximus-capita-theologica/notes/place.py` → `translate/maximus-acta/notes/place.py` (FILES = result-1 58–69, -2 70–81, -3 82–93, -4 94–104, -5 105–114;
   drop `none`, `orphanCall`, `unread`, `outsideWork`; join `continued`). Numbered (Scripture locators) keyed in the Latin and every lettered/asterisk note → the cruces page with its
   `en`; `bracket-inline` → cruces page only. **The English already carries T notes for the notes that bear on a rendering** (the fixer did it): do not duplicate them into the English.
   p99 (a): the text is «… Num consules, vel tempus, aut defectum.» (coordinator's plate read; reader 4's «Nun[c]» is wrong). Report counts per file.
7. **plate-reads.json** for every page with a PRINT-ERRORS row (Greek and Latin) and every page of the work (all 57 were read in the image check and the apparatus): depth `read`,
   note «image check + apparatus 2026-12-07». **plate-gate must pass with ZERO new unread markers** (the ratchet). Never `--freeze`.
8. **[?] in the English**: list what remains after the fixer (expected few: ac-016 n.8 *pene*; others the fixer kept). [sic:] layer = PRINT-ERRORS only.
9. **Registry** `data/pg-works.json`: key `maximus-confessor-acta`, slug `acta`, volume 90, author "Maximus the Confessor", title "Acta" (Migne's running head), titleEn "The Acts of
   Maximus: Trial, Dispute and Exile" — ⬜ coordinator will confirm the English title with Wilson; use it for now —, citRange "PG 90, 109–222", greekSource "ours-kraken", chunks in
   the READING ORDER of item 2, NO `englishState`, status "TRANSLATED 2026-12-07 (kt method, Opus; Greek and Latin image-checked, two passes; apparatus; LOCAL BUILD, not shipped)",
   `translationStatus` exists-shape (complete English: Pauline Allen and Bronwen Neil, *Maximus the Confessor and his Companions: Documents from Exile* (Oxford Early Christian Texts,
   2002)), note ending «Ships the WEAK claim 'New English translation' (never 'First'). Do NOT set 'none'.». Place it after the *Capita theologica* entry.
   **About** (`data/work-about.json`, prefixed «DRAFT (Wilson to read). ») and a **DRAFT RECENT line** at the top of `scripts/build-landing.mjs`: write FROM THE ENGLISH (read ac-001,
   ac-004, ac-013, ac-017, ac-010): the dossier of Maximus's trial and exile — the account of his trial at Constantinople (655), the dispute with Theodosius of Caesarea at Bizya (656),
   the letters of Anastasius the disciple and of Anastasius the apocrisiarius, with the Greek fragments of Hippolytus and the *Syllogismi*, the *Hypomnesticon* of Theodosius of Gangra
   on the sufferings and deaths of Maximus and his companions, the piece against the Constantinopolitans, and two liturgical offices of Maximus with a synaxarion. Say that the Latin-only
   pieces survive only in the Latin of Anastasius Bibliothecarius and are given with that Latin facing the English; the Greek is our own OCR of Migne's plates, every doubtful reading
   checked against the page image. English: Allen–Neil exists (name it); this is a new translation. Reuse the Maximus bio. **Do not name an editor of PG 90** (Migne's notes may be
   quoted as Migne's). Check every detail against the English.
10. **Chain** as the *Capita theologica* (CONF `maximus-acta`, prefix `ac`, Latin-only support as the *Opuscula*) → place → kt-to-site → mark-sentences → `WIDE_PARA=1` align-sentences →
    verify-english-pg → plate-gate → build-work-page-pg → index-work-pg → `node scripts/build-site.mjs` → build-lookup-grc.py → `node scripts/preflight.mjs` (target: all checks but
    polarity — polarity after the blind read). Check the anchors: every column 109–222 present once, in order, in the reading order of item 2 (the Greek and Latin-only chunks share
    pages: say how the column anchors fall where a page holds both).
11. **Read the built page** (`site/pg/90/acta/`): title, the Relatio §§1–15, the letter to Anastasius, «ANASTASIUS.» + the letter to the Calaritani with Latin facing, the Disputatio
    §§1–33 with speaker labels, the doxology, the letter to Theodosius §§ I–XVI, fragments 17.–24. (Greek), §§ XXV–XXIX, the Hypomnesticon I–IX (IX at the foot of col. 200 / end of
    ac-018), the Adv. Constantinopolitanos, both offices; no leaked running heads / Latin foot lines / «]»; the cruces page. `scripts/scan-raw-markers.mjs`.
12. **Report**: each step's result, every deviation, the counts (chunks, cruces, placed notes, drops, patches, alignment %, preflight), and what you could not do; append «## ✅ Build
    DONE» to RUN.md.
13. **Cross-references and chunk ids in notes** («see note 11, ac-003»; «Λαζικὴν at ac-010»): the *Capita theologica* English carries the same form and its built page shows none — do
    whatever that build did, and confirm `grep -c "ac-0[0-9][0-9]" site/pg/90/acta/index.html` = 0. After the ac-015 split, «ac-015» references must point to the right half.
