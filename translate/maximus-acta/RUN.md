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

## Setup part 3 (Latin-only) DONE (Sonnet setup agent, 2026-12-07)

**Chunks (ac-012–019, 9,616 Latin words, all marked LATIN-ONLY in CHUNKS.tsv; ac-001–011 untouched).** Scaffolds `ac-0NN.md` + `ac-0NN.lines.tsv` (tags pNNNN.L|R.LL; header `pages:` and no `range:`, so `kt-to-site.py`'s Latin branch picks them up).

| chunk | piece | pages (cols) | Latin words | 9284 match* | fills |
|---|---|---|---|---|---|
| ac-012 | Letter to the Calaritani (+ Anastasius's covering note) | p70 below the Ep. ad Anastasium, p71 to "vestri." (133–136) | 1,053 | 83.5% | 0 |
| ac-013 | Ep. ad Theodosium 1, with Migne fn (a) to the Disputatio (a Latin doxology, p89 foot of the Greek) | p89 lower, p90 (171–174) | 1,093 | 80.5% | 1 |
| ac-014 | Ep. ad Theodosium 2 | p91–92 (175–178) | 1,565 | 83.5% | 1 |
| ac-015 | Ep. ad Theodosium 3: p93 top (sect. XVI) | HIPPOLYTUS FRAGMENTS (not here, = ac-009), then p97 from "Syllogismi" (sect. XXV), p98 (179/180, 187/188, 189/190) | 1,334 | 62.4% | 2 |
| ac-016 | Ep. ad Theodosium 4, to its Amen | p99, p100 top (191–194) | 1,188 | 82.4% | 2 |
| ac-017 | Hypomnesticon 1 | p100 from the heading, p101 (193–196) | 1,280 | 84.7% | 2 |
| ac-018 | Hypomnesticon 2 | p102–103 (197–200) | 1,576 | 84.8% | 1 |
| ac-019 | Hypomnesticon end (Amen) | p104 above the Greek heading (201/202) | 527 | 87.9% | 1 |
\*share of the scaffold's normalised words that align with 9284 (OCR and printing differences make up the rest). Briefs: bc-05 `_briefs/ac-012_014.md`, bc-06 `ac-015_017.md`, bc-07 `ac-018_019.md` (READ FIRST + CARD + new `CARD-LATIN.md` + glossary + scaffolds); BRIEFS.tsv has the rows (greek_words = 0; Latin counts in the notes column).

**Method.** `scripts/kt-scaffold-latin.py` gained (guarded; Sophronius so-019/020/021 regenerated into a scratch copy and `cmp`'d byte-identical, .md and .lines.tsv) the `maximus-acta` entry and a new spec syntax for specs that contain a comma or end `:f`/`:c`: `pdf:lo:hi[:c|:f],lo:hi[:c|:f],…` = y-segments read in the order given, each as its own L-then-R block, line numbers running on per page and side. `:c` = two columns by the page's own gutter, **ignoring Kraken's boxes** (they start below the first lines of some columns: p90 L would have lost its first ~3 lines with the box method; no `:c` column lost a line); `:f` = a full-width band read as one block (headings Kraken did not class as column text, with a skew correction); y-limits chosen per page to leave out running heads (above) and foot notes (below). Foot-of-page apparatus (Combefis's notes, Scripture locators) is NOT in the scaffolds, as in Sophronius. New `scripts/acta-latin-witness.py <cid> [--write]` aligns each scaffold with TEI 9284 (difflib on normalised tokens, window found by unique 4-gram anchors, runs split where the page jumps = the Hippolytus gap), writes `verify/LATIN-WITNESS-ac-0NN.tsv` (tag, scaffold, 9284, kind: OCR / furniture / real-variant? / dropped-line / dropped-word / boundary? / witness-extra?) and, with `--write`, fills `[w9284: …]` inline. Rule for a fill: 9284 has words the scaffold lacks AND three matched words stand on each side (and, for a line, a y-gap or column break in the scaffold there).

**Findings.**
- **No whole line was dropped in any chunk** (no y-gap beyond heading bands, no witness-only run of ≥4 words between matched text). Only **10 words/phrases** were dropped and are filled: p0089.R.03 *sanctum et*, p0091.R.13 *(Habac. III,*, p0097.L.07 *duas*, p0098.R.03 *et*, p0099.L.29 *id*, p0099.R.47 *(III Reg. XVIII,*, p0100.L.05 *quod*, p0101.R.25 *et ipsis*, p0103.R.03 *eorum*, p0104.R.25 *et* (the two bracketed ones are Scripture locators Migne may print in the margin: the plate decides).
- **ac-015's 62% is real, not a bug:** on p97 lower and p98 PL 129 reads the Latin of the *Syllogismi* differently (~100 real-variant rows; Combefis's footnote on p93 says his Latin is part patched, "puriori stylo"). Elsewhere every difference class is OCR (≈105–145 rows/chunk: z/æ, u/n, c/e, Greek letters inside Latin words, band letters, hyphen joins) or orthography. PL 129 also has extra words Migne's Latin lacks (e.g. p0071.R.32 *et nostrae ad Deum deductionis praevii*, p0090.R.31 *memoriam eorum qui se orthodoxe…*): all logged `witness-extra?`/`real-variant?`, never filled.
- The Latin-only text is NOT one stretch on p70, p89, p93, p97, p100: boundaries use bands (p70: from y 1400; p71 to y 3740; p89 from y 3100; p93 to y 1400; p97 from y 3120; p100 split at y 3100/3300).

**Could not do / defects.**
- **Heading bands are partly garbled:** `[xliij]` is read `[iiij]` (p0070.L.09), the Hypomnesticon heading (p0100.L.01–10) is a skewed italic band whose lines Kraken cuts irregularly (`quod`/`Patribus` stranded on L.06): the coordinator's page-image read of heads (spec §1, LATIN-HEADS.tsv) must cover p0070.L.01/09–10, p0089.L.09–11, p0100.L.01–10, p0097.L.01.
- **Not produced (the build path needs them): `raw/kraken/maximus-acta/latin-checked/<cid>.tsv`, `verify/LATIN-HEADS.tsv`, Latin-column foot notes (`APP['latin']`, place.py), the OCR tables (the translators' work).** `scripts/kt-apply-latin.py` is hard-coded to the Sophronius tags (DROPS, FOOT_DROPS, CONF) and will need an Acta variant; I did not touch it. `kt-to-site.py` has no `CONF` entry or Latin-chunk list for maximus-acta; Greek and Latin chunks interleave by column (the sort key is `(first page, line)` and Latin chunks start at line 0, so ac-012 sorts before ac-003's last page: check p70).
- **Anchors:** `latin_source` emits a `[col]` anchor once per (page, side). On p70 (left column resumes after the heading band) and nowhere else, text of col 133 follows an anchor of col 134, so the second left run reads under `[134]` unless the build re-emits anchors when the side changes. The briefs tell translators to re-state the anchor; the builder needs the same rule.
- **Tag overlap:** p100 is shared by ac-016 (p0100.L.01–25, R.01–24) and ac-017 (p0100.L.01–30, R.01–22): same tags in two chunks (each file is self-consistent; the image check must key on chunk+tag). p70, p71, p89, p93, p97, p104 are shared with Greek chunks, whose tags have another shape (pNNNN.LL), so no clash.
- ac-012 (1,053) and ac-019 (527) are under the 1,200 floor: ac-012 because the letter is a closed piece, ac-019 is the Hypomnesticon's tail. Merging ac-019 into ac-018 would make 2,103; I kept them apart so each translator brief stays inside the 1,800 ceiling.

**Open questions (each with a proposal).**
1. **Migne's footnote (a) on p89** (*Gloria tibi, unigenite Deus…*, the Latin doxology Anastasius added to the Disputatio; classed Latin main text by Kraken): proposal = translate it (it is in ac-013 as p0089.L.01–08, an italic note paragraph) and attach it to the end of the Disputatio (ac-008) at assembly.
2. **Anastasius's Syllogismi (p97 lower, section XXV on) quote Hippolytus's Latin again** in italics: proposal = translate as « » quotation inside the Syllogismi; the ac-009 translator's rendering is the match for the same words (sweep for consistency).
3. **p70 anchors** (above): proposal = the build re-emits the anchor whenever (page, side) changes between consecutive rows; the English from bc-05 carries `[133] [134] [133] [134]`.
4. **Hypomnesticon authorship** and the Latin translator of the Hypomnesticon are not stated in the scaffold text; the brief says "do not guess".
5. ⚑ Later (coordinator's note stands): this English could also serve PL 129 (9284), one translation one home, link not re-host.
- ✅ bc-02 (ac-004–006, Disputatio §1–20, cols 136–156): 1676/1224/1270 Gk → ≈2109/1496/1602; notes 28/29/10; rows 77/56/39.
  Numerals by sequence (Αʹ lost; Η→Μ, Ι→«v.»; ΙΑ–ΙΓ misread; ΙΖ lost; ΙΗ absent from the scaffold, placed from Latin XVIII + T).
  Brackets: p0072.19 «ὥρισεν [προώρισεν]» (printed followed, T); **p0078.09–12 a whole exchange in Migne's square brackets** (kept in
  [ ], T: supplement or deletion? → image check + apparatus); ~12 line-end «]» = stray. ⚑ **Lost line after p0081.43 «καθὼς οἱ Πατέρες
  εἰρήκασι» supplied from the Latin-column OCR leak → image check FIRST.** Least sure: p0072.36 verbless clause (Latin «in nobis sunt»);
  p0076.05 (δέξασθέ με?); p0076.21 (Latin adds «mei similis»). Negatives: none on the Latin alone; p0078.56 οὐ carried across 005/006.
  p0078.51–52 Gk ἐνέργειαν ὑποστατικήν vs Latin *voluntatem personalem* (Greek followed, T).
  SWEEP: πρόεδρος president; μελλοπατρίκιοι patricians-designate; ἄρχοντες magistrates; ἔννοια notion (R1 ruling: ἔννοια notion /
  νόημα concept); διάνοια sense; τὸ κύριον πνεῦμα governing spirit (Latin *Dominum*); ἐνέργεια operation; *homoousion*; Typos/typos;
  μετάνοια prostration; ἑτεροθελής of other will. ⬜ «ΤΟΜΟΣ Βʹ» p0071.01 kept «TOME II» + T (Combefis's division? rule at sweep).
- bc-03 (ac-007–009) LAUNCHED.
- ✅ bc-01 (ac-001–003, Relatio §1–15 + Ep. ad Anastasium, cols 109–133): ≈1421/1632/1497 Gk → ≈1820/2110/1970; notes 26/21/21;
  rows 74/61/48. Numerals by sequence (p60.46 «Αʹ» = Δʹ; p64.33 «Ιʹ» = Ηʹ; §12 no numeral; ΙΓ–ΙΕ misread). Relatio has no bare speaker
  labels: turns stay in narrative. Bracket p60.36 «λεγομένου [, τὸν ἐπίκλην Χιλὰ» unclosed (doubt). ⚑ **p70 two lost lines rendered
  from Greek letters leaking into the Latin OCR («πατράσι ἐμῶν ἁγίοις γνώριμα καταστῆσαι ταῦτα … χάριν αἰτίας»), [?] → image check
  FIRST** (plate seen by coordinator at the p70 head: «πατράσιν ἡμῶν ἁγίοις γνώριμα καταστῆσαι ταῦτα, / τῆς αὐτῆς χάριν αἰτίας.»).
  Least sure: p60.39 «βυτία ποιῶν καὶ λαιβία» (Latin *butiens et ridiculo traducens*); «Θείῳ» name vs «uncle» (Migne's note (a));
  sense repairs p60.01, p61.04, p64.31. ac-003 opens «εκρίθη» (Ἀπ- at p65 foot, outside the scaffold: image check).
  Negatives: none on the Latin alone. SWEEP: κίνησις motion; πολιτεία commonwealth; βασιλεία reign/empire/kingship (rule);
  θελητικός/ἐνεργητικός volitive/operative; ὑπερούσιος supra-essential (vs Epistulae «superessential»: rule); ἀνυπόστατος without
  hypostasis; δῆμοι factions; honorifics modesty/serenity/might; προσκυνέω make obeisance; Latin forms libellus, secretum, asecretis,
  *tu vincas*.
- bc-04 (ac-010–011) LAUNCHED.
- ✅ bc-03 (ac-007–009, Disputatio §21–33 + Hippolytus fragments, cols 157–188): 1605/1448/1669 Gk → ≈2050/1760/2240; notes 16/21/20;
  rows 99/79/80. Disputatio ends p89.25 «…ἐν Λαζικῇ». Fragments numbered **17.–24. = the letter's own numerals** (ΙΖʹ–ΚΔʹ; §§1–16 Latin)
  — ACCEPTED; no HIPPOLYTUS. label (headings attribute) — ACCEPTED. Brackets: p0082.21 «ἀπέφηνε [ἐπέφηνε]»; p0089.10–12
  «[Μάξιμον … Ἀναστασίου]» supplement kept in [ ]. Negatives: p0086.51 Gk καὶ μὴ ὁμολογοῦντας vs Latin *non eos qui confitentur*
  (Greek followed, T); **p0093.20 «μὴν» read μὴ ON THE LATIN (*inexpers motionis*) → image check**. Least sure: p0083.06 προσίεται;
  p0086.45 «δόοὰς» (Latin *duas naturales*); p0096.38 «Μένομα» → ἰδίωμα. §23 «[took away]» from Latin *tulit*.
  SWEEP: νοερός noetic; περιχώρησις interpenetration; θέλησις volition; φαντασία by sense («pomp and display» §25, «phantasm»
  Valentinus) — RULED: by sense + T (the caritate «image» is the ascetic sense); ἐνουσιόω enousiate; ταυτουργός identical in operation;
  ἀνάθεμα καὶ κατάθεμα; τοποτηρητής lieutenant; ἡ σὴ ἐνδοξότης thy glory.
  ⚠ agent: harness reported ac-009.en.md changed on disk after its note-fix script (its own edit: «(CPG 1916)» removed from n.4).
- bc-06 (ac-015–017, Latin) LAUNCHED.
- ✅ bc-05 (ac-012–014, Latin: covering note + letter to the Calaritani; doxology + Ep. ad Theodosium I–XV, cols 133–136, 171–178):
  ≈1053/1093/1565 La → ≈1400/1450/2050; notes 23/20(+1 nt)/31; rows 109/151/187. Doxology + headings per LATIN-HEADS-PLATE.
  Garbled words [?] + T (ac-014: «reialam», «ardae», «atéwuinem», «Wider omniom»). Terms: *deivirilis* theandric; *subsistentia*
  subsistence; *phantasia* (heretics) «semblance»; *Dei Genitrix* Theotokos. P-note dates 662/663/666 computed by the translator (check).
  ⚠⚠ **The translator found LOST TEXT the setup said did not exist:** p0090.L.01 (top of col 173 lost «ad Theodosium presbyterum
  Gangrensem et mona-») and p0090.R.01 (top of col 174 lost «cimo … Kalendarum Augustarum deducti su-»): both confirmed in 9284.
  **Cause: `acta-latin-witness.py` filed multi-word 9284 surpluses as «real-variant?», not dropped text** (the Sophronius
  column-top drop, again). Coordinator triage → `verify/LATIN-GAPS.tsv`: **20 rows** where 9284 has ≥3 more words (chunk-edge
  «boundary?» rows excluded); mostly column tops/feet (e.g. p0098.L.02: 5 words vs 39). Rule: every row is read at the plate FIRST
  in the image check; translators supply from 9284 as `[w9284: …]` + doubt row; ac-012–014 gaps go to the English fixer.
- ✅ bc-04 (ac-010–011, Adv. Constantinopolitanos + Office I (stichera, canon 1–9, kathisma, synaxarion, exapostilarion) + Office II
  (stichera, apolytikion, canon of John, acrostic «Ὁ παμμέγιστος Μάξιμος δοξάζεται», exapostilarion, synaxarion of the translation),
  cols 201–221, p104–p114.27): ≈1351/1695 Gk → ≈1700/2100; notes 39/34; rows ≈80/≈110. Hymns line for line as printed (V1).
  Acrostic confirms Μανίᾳ, Ξηραίνεται, ᾌδεται. Brackets: ἀνίας [λύπης]; αὐτοῖς [αὐτῶν]; σκιρήντριον [σκιριτήριον]; εἰσέδυς [εἰσδὺς]
  (bracket form rendered: needed); **Μακαρίου [Ἀναστασίου] — RULED: English follows the printed «Macarius», note quotes the bracket +
  Latin *Anastasii* (R1 I.74 precedent).** Line supplied p113.35 «Lord» (refrain + Latin) → doubt. Ode 3 heirmos printed «Οὐκ ἔστιν
  ἅγιος ὁ Κύριος;» (question; kept). Brief error: garbled exapostilarion heading is p114.15–16 (Latin leak), not p110.
  SWEEP: ὅσιος venerable vs ἅγιος holy; vocative epithets; Θεοτόκε Theotokos; ὑπέρθεος supra-divine; καθηγητής superior/guide —
  RULED by sense; ἀκολουθία office; tones «Plagal fourth tone».
- **ALL 11 GREEK CHUNKS TRANSLATED.** Latin bc-06, bc-07 running.

## Step 3 — image check (Greek): `kt-sheet` → **549 rows, 23 sheets** (530 word, 15 line, 4 MISSING). Brief `IMAGE-CHECK-BRIEF.md`.
Readers ONE AT A TIME (Opus): A 001–008 LAUNCHED; then B 009–016, C 017–023. Latin rows (pNNNN.L|R) are a separate pass (kt-sheet-latin).
- ✅ **Supplied lines read at the plate by the coordinator — all CONFIRMED** → `raw/kraken/maximus-acta/RESTORED-LINES.tsv` (gitignored
  raw/; the build must restore them in the Greek): p0070 lines 1–2 «πατράσιν ἡμῶν ἁγίοις γνώριμα καταστῆσαι ταῦτα, / τῆς αὐτῆς
  χάριν αἰτίας.» (Kraken's line 1 «AΝΑΣΤΑΣς.» is the Latin heading leaked); after p0081.43 «καθὼς οἱ Πατέρες εἰρήκασι.»; after
  p0113.35 «ριον.» (italic). English: drop the [?] / doubt wording on these at the fixer step.
- ✅ bc-07 (ac-018–019, Hypomnesticon end, cols 197–202): 1576/527 La → ≈2140/735; notes 34/12; rows 184/48. §IX missing (top of col 201).
  ⚠⚠ **6 MORE column-edge losses NOT in LATIN-GAPS.tsv** (they were classed «boundary?», which my filter excluded): p0102.L.01,
  p0102.R.01, **p0103.L.01 (supplies a NEGATIVE «terram non» from 9284)**, p0104.L.01 (≈25 words), + p0103.L.56–R.02 (listed). p0102.R.15
  = real variant (PG followed). p0102.L.51 «tribus» filled mid-column (low; maybe a variant). ⚠ p0102.L.01 fill may double ac-017's
  col-196 foot: check at the join. Least sure: p0103.R.08 *expertes* (rendered «experienced[?]»: → blind read); **p0102.R.07 *Juliano*
  rendered «Justinian» (9284 + history): plate must say scan vs Migne**; garbled names p0102.R.37, p0103.L.34.
  ⇒ **RULING: the gap list is not a complete detector. EVERY column top and foot of every Latin-only column is read at the plate**
  (exhaustive, CLAUDE.md), first+last 3 lines each, against the scaffold: `verify/LATIN-EDGES.tsv`. Opus reader LAUNCHED.
- ✅ Reader A (sheets 001–008, 192 slots, pp. 58–76): **R 156 · P 12 · M 12 · ? 12.**
  **Foot-note layer (Combefis, «Anast. legit …») present on these pages → apparatus step; several answer translator doubts:**
  p0060.36 «[,» = note call (a) «Anast. legit γενομένου» (NO bracket); p0060.39 βυτία (b) ποιῶν καὶ λαιβία, note «Anast. *mutiens* … Malim
  legere βιτία et λεβία, quae sint voces merae Latinae» (row ?:blotted); p0064.31 νομοθετοῦντας (a) «Forte νεωτερίζοντας»; p0069.04
  Πεντηκοστὴ (a) «Μεσοπεντηκ. legit Anastasius» (P; source of the Latin *Mediae Pentecostes*); **p0069.45 «Μxvι,» = OCR of that Latin
  foot note, row withdrawn**; p0072.36 (a) «Legit Anast., quem sequor, κἂν αἱ ποιητικαὶ τούτων» (the verbless clause); p69 «* Anast.
  addit *discipulum suum*»; p76 Latin-side (a).
  Sense rows: **p0062.41 plate ἡμῶν (not ὑμῶν): English «your» → «our»**; M: p0063.44 διὰ τοῦτο (sense τοῦ), p0063.20 ψόφος (ψόγος),
  p0060.27 ἀλήθευσαν; P (translator's conjecture withdrawn): p0061.04 εἶναι, p0062.44 no lost word, p0072.56 περιπατήσωσι, **p0076.05
  no με** (only the Latin has *me*); p0058.25 «lost subtitle» is Latin full-width (no Greek lost). Negatives R (p0064.40 first οὔτε
  blotted). p0072.15 Βυζύης/Βιζύης ?:blotted. p0069.44 Θείῳ capital. ΤΟΜΟΣ Βʹ R. p0074.35 numeral Ηʹ (OCR Μʹ). 7 punctuation M.
- Reader B (009–016) LAUNCHED.
- ✅ bc-06 (ac-015–017, Latin: Ep. ad Theodosium XVI + Syllogismi XXV–end; Hypomnesticon heading + 1–3, cols 179–180, 187–196):
  ≈1334/1188/1280 La → ≈1707/1440/1697; notes 26/13/27; rows 185/133/121. LATIN-GAPS: only 2 of 9 rows = lost text (p0098.L.56→R.01,
  supplied from 9284 incl. a NEGATIVE «non confitentur»; p0101.L.56); the other 7 = 9284's different Latin (scaffold followed;
  **p0098.L.02 «5 vs 39» = a different Latin, the scaffold construes**). 16 Hippolytus quotations in the Syllogismi: 4 = ac-009 wording,
  12 differ (Latin translated, T). Unfilled suspect losses (ac-015/016 page turn; p0100.L.25–27; p0100.L.32→R.01; p0100.R.22→p0101.L.01;
  p0099.R.17 *pene*) → sent to the edges reader. ⚠ ac-016 rows p0100.R.08, R.18: kind cells to check (escaped «|»).
  Terms: *Dei Genitrix* Theotokos vs *Mater Dei* Mother of God (§ XXIX turns on it); *quaternitas* tetrad; *insubstantialis/inessentialis*.
- **ALL 19 CHUNKS TRANSLATED** (11 Greek + 8 Latin). Next: image check B/C (Greek), Latin edges pass, then Latin image check
  (kt-sheet-latin), sweep, apparatus, English fixer, build, blind read.
- Sweep (Sonnet, `SWEEP.md`) LAUNCHED (beside image check B and the Latin edges reader).

## Latin column edges read at the plate (Opus, 2026-12-07) → `verify/LATIN-EDGES.tsv` (84 rows: 38 column edges + 6 bands + 5 mid spots)
**17 LOST at the plate** (verdict LOST, plate text given). TWO causes: (a) column-top lines cut to a word or dropped (the Sophronius
defect); (b) **NEW: the scaffold page specs stop at y 5940 but columns print 1–3 lines below it** (feet of p98, p100, p101, p103, L and R).
English status: missing ×7 (p90 L/R tops, p91 L top, p98 R foot, p100 L/R feet, p101 R foot), differs ×4 (p91 R top «cimi-|liarcha» =
cimeliarch, not «when he came[?]»; p98 L foot fill adds «thus»/*taliter* the plate lacks; p101 R top «Mezembriæ … conver-»; p103 R foot
«IX. Quibus …» belongs to col 200 before the [201] anchor, numeral IX printed), matches ×6.
Special checks: **p0103 L top «mons super terram non est» — the NEGATIVE is Migne's (plate).** **p0102 R.07 the plate prints «sub Juliano
imperatore»** → RULED: an M (Migne's slip: the Fifth Council sat under Justinian; 9284 *Justiniano*): English «Justinian» stands with a T
note «Migne prints *Juliano*; PL 129 *Justiniano*». Cols 196/197: «multa sanctorum opuscula dignatus est nobis exhi-» = last line of col
196 (ac-017, missing there); col 197 opens «bere, qui» → ac-018's fill moves: once, break after «exhi-». p100 L.25–27 nothing lost («cum ab
in-|tus abscissæ fuerint»). p100 R foot «… lo-|quebatur» (the «40εἰ δῖαν» row); p100 prints «patricius Lazicæ» (English omits).
**p99 R.17 «pene»: Migne's own foot note (a) «Athan. De synod. … Sed mendum in voce pene. Num consules, vel tempus, aut defectum.»**
Withdraw 3 PL 129 fills NOT on the plate: p0089.R.03 «sanctum et», p0098.R.03 «et», p0103.R.03 «eorum». p92 L.01 «πί» = «ut».
p70 heading prints «[xliij]».
⇒ The LATIN SOURCE must be repaired before the build, not only the English: re-scaffold the affected pages with y-max to the real column
foot, and restore the top lines from the plate text in LATIN-EDGES (never from 9284). Then the English fixer works from LATIN-EDGES.

## Latin source repaired (Sonnet, 2026-12-07)
Scaffolds `ac-013/014/015/017/018.md` + `.lines.tsv` patched IN PLACE (backups of the pre-repair files in the session scratchpad); `ac-012/016/019` untouched; no `.en.md` touched; `kt-scaffold-latin.py` NOT patched (nothing needed: only the page specs changed, so the Sophronius guard is moot). Every changed line is listed in `raw/kraken/maximus-acta/LATIN-RESTORED-LINES.tsv` (26 rows).
**Cause and fix.** Two spec defects, both curable by the OCR itself, so NO line had to be typed from the plate (no `⟦plate:LATIN-EDGES⟧` marker is needed anywhere): (1) page specs started at y 830 but the first printed line of several columns sits at y 807-830 (skewed), so the line was cut to the one word that landed below 830: lowered to **790** (running heads end at y <= 772); (2) the foot limit 5940 sat 1-3 lines above the real column foot (Kraken boxes run to ~6070-6290): p98 -> 6300, p100 second segment -> 6100, p101 -> 6050, p103 -> 6240 (locators/notes below those limits stay out). New specs are in each chunk's `pages:` header and section headings. The scaffold was re-run into a scratch copy and spliced into the existing files so the fills and headers were kept; **tags unchanged** (fragment lines replaced under the same tag; the two wholly missing top lines are `.00a`; foot lines continue the numbering).
- **ac-013:** p0090.L.00a «sd Tbeodosium presbyterum Gangrensem οἱ mona- A» (OCR; plate «ad Theodosium … et mona-»); p0090.R.01 «namque» -> «cimo namque Kalendarum Augustarum dedacti su-»; fill «sanctum et» removed at p0089.R.03.
- **ac-014:** p0091.L.01 «receptum» -> «receptum a jam memorato castro Phustuensium. Et»; p0091.R.00a «A liareba sanctissimz illius Ecclesiz fuit, venientem» (OCR for «liarcha … Ecclesiæ»; the English «cimeliarch» reading is right).
- **ac-015:** p0098.L.57-59 («operationem dogmatizant … aposto -») and p0098.R.57-59 («Jantur. Hi vero … Christo», OCR for «lantur»); fill «et» removed at p0098.R.03.
- **ac-016:** none. (p99/p100 top already matched at the plate; p100 foot belongs to ac-017.)
- **ac-017:** p0100.L.33-34 («cuncta produxit … hujusce- / modi crudelitate … fluxu,»); p0100.R.23 («invisibili expedite … lo-»); p0101.L.57 («ibidem, quam … Trapezunti»); p0101.R.01 «et patratis,» -> «videlicet et Mezembriz patratis, plurimisque conver-»; p0101.R.57 «multa sanctorum opuscula dignatus est nobis exbhi-» (plate «exhi-»).
- **ac-018:** p0102.L.01 «pergebamus» -> «bere, qui pergebamus illuc ad visitationem et ado-»; p0102.R.01 -> «A semper et solam sanctam catholicam et apostolicam»; p0103.L.01 -> «mons super terram non est, difficultatem, et tempus A» (the negative is Migne's); p0103.L.57 «rante» -> «rante ipso, qui eripuit … ma-» + L.58-59; p0103.R.01 «parentum» -> «rat nobis ex parentum benediclione sicut in Do-»; p0103.R.57-59 «IX. Quibus sufficere … veraci-» (now at the foot of col 200 in ac-018; ac-019 never carried it in the scaffold, so only the ac-019 ENGLISH needs the move); fill «eorum» removed at p0103.R.03.
- **Seam cols 196/197:** «multa sanctorum opuscula dignatus est nobis exhi-» exists once, as the last line of col 196 = ac-017 p0101.R.57; col 197 opens ac-018 p0102.L.01 «bere, qui …». The ENGLISH of ac-018 must drop its first fill's «multa … exhi-» (it stays once, in ac-017).
- **Verification.** Each of the 17 LOST plate texts (and the lines around them) is in the scaffold exactly once, in its column and order (difflib per line against LATIN-EDGES: identical or OCR-spelling only, æ->z/ae, c->b/l, u->v, e.g. «Mezembriz», «exbhi-», «liareba», «quz»; word-level OCR faults only in the two new `.00a` lines and p0102.L.02-03, p0103.L.02, p0103.R.57-58, which the latin-checked pass corrects). Diff old vs new: **ac-013 3 lines changed/added (+1 fill removed); ac-014 3; ac-015 6 added (+1 fill removed); ac-017 7; ac-018 15 (incl. 1 fill removed); `.md` headers (`pages:`, `latin_words`, section y-ranges) updated; no other line differs.** `.lines.tsv` rows added/replaced to match (boxes from the new OCR run).
- **Still open (not Latin source):** the English tables/fills must follow (LATIN-EDGES `english` column); `verify/LATIN-WITNESS-*.tsv` and `LATIN-GAPS.tsv` were not regenerated (they still list the withdrawn fills); the OCR-level garble above is for the latin-checked step.
- ✅ Reader B (sheets 009–016, 192 slots, pp. 76–93): **R 136 · P 7 · M 23 · ? 26.**
  **p0093.20 μὴ PRINTED (R; «ν» = the η's tail): the negative is the plate's.** p0086.51 μὴ R; p0086.45 «δόοὰς» = δύο (R); p0078.56 οὐ
  present. Brackets whole: p0078.09–12 «[ (a) ΜΑΞ. Εἰπέ μοι … τὴν διάνοιαν αὐτῆς.]» (note (a) «Ex Anast. petita.»: a SUPPLEMENT from the
  Latin, Combefis's); p0082.21 «ἀπέφηνε [ἐπέφηνε],»; p0089.10–12 «[Μάξιμον, καὶ Ἀναστάσιον καὶ Ἀναστάσιον, τὸ ὄργανον τῆς ὑμῶν Μαξίμου
  καὶ Ἀναστασίου καὶ Ἀναστασίου]»; parentheses p0083.12–14. Line-final «]» on pp. 78–89 = column-rule artefacts.
  P: p0083.06 προ-|ἵεται (no σ: «προΐεται»; Latin *Occurrit … mihi*: fixer weighs), p0076.21 δι᾿ ἐμὲ (construes). M: p0083.40 no verb
  (Latin *tulit*: «[took away]» stands, T says Migne prints no verb), p0076.23 ἡμῶν (Latin *vestrum*), p0081.04 εἴπερ (Latin *potius*),
  + 19 misprints (table in IMAGE-CHECK-B). Third forms: p0076.28 ἀνακύψας; p0085.11 τυ[πω]θέντα; p0086.12 εἰρηνεύωμεν.
  Foot notes p83 (a) «οἰκτρόν, ἐν ἄλλῳ.», (b) «Vitae auct. τριβώνιον, pallium.». New damage: **p88 left margin blotted** (lines 13, 27,
  29, 47); p85 lines 37–48 heavy ink.
- Reader C (017–023) LAUNCHED.
- ✅ Sweep DONE (Sonnet, 4e9565d8): Ps locators LXX (Heb.) throughout; *homoousion*; προσκυνέω «make obeisance» incl. divine objects
  (ac-001 §4, ac-002 §6, ac-004 §8 — ⬜ Wilson may prefer «worship» for God: easy revert); «supra-essential» ×6; ὅσιος venerable (ac-011);
  duplicate P/S notes → cross-refs; Bizya/Lazica/Schemaris/Euprepius one form + T; ac-017 sections «I. II. III.» (Migne's roman, ac-018
  continues IV–VIII); restored lines' notes say «read at the plate». Seams all clean. Left: ὁμοούσιος adjective «consubstantial»;
  Menas/Mennas as printed; ac-005 n15 dangling «; cf.» and ac-009 n4 double «S.» → fixer. [?] list in the agent report (ac-001 1,
  ac-012 1, ac-013 3, ac-014 6, ac-015 1, ac-016 3, ac-017 5, ac-018 2).
- Latin sheets: ac-016 built after a guard in kt-sheet-latin (printed cell beginning «/»): **965 Latin rows, 52 sheets** in all.
  L1 (ac-012–014) and L2 (ac-015–017) running; L3 (ac-018–019) next.
- ✅ L1 (ac-012–014, 20 sheets, 384 rows): ac-012 R92 P2 M1 ?3 · ac-013 R116 P7 M3 ?0 · ac-014 R148 P5 M1 ?6.
  M: p0071.R.28 «qui præter» (sense quid); p0090.L.40 «Abasgoiam» (Abasgiæ); p0090.R.45 «Misimia-|mæ» (Misimianæ); p0090.R.54 «illi»
  (ille); p0092.L.53 «misericordi Dei» (Deo). P (English changes): p0070.L.14 no «in» — it is note call (b) «Mollienda versio, si
  Græca suppeterent.»; p0089.L.04 «confundis»; p0090.L.13 «illis»; p0090.L.47 «Sunias» as printed; p0090.R.29 «sancti,» voc.;
  p0090.R.43 «requiem»; **p0091.L.56/R.01 «cimeliarch»**; p0092.L.25 «r?tulam» (rotulam?); p0092.L.50 «ibidem omnium»; p0092.L.52
  «coram Deo dico». Negatives R (p0070.R.06 non; p0092.R.50 nec…nec). Dates R: «vi Idus Junias, v Indict.»; «Quintodecimo …
  Kalendarum Augustarum» (no «die»); p0090.R.17 «quintæ» + note (b) «Male Sirm. quintodecimæ». [w9284] P ×2 (p0089.R.03 «sanctum et»
  withdrawn; p0091.R.13 Habacuc = foot locator «Habac. iii, 8.»). ? ×9 (blot/wear) → pass 2.
- L3 (ac-018–019) LAUNCHED.
- ✅ L3 (ac-018–019, 11 sheets, 201 rows): ac-018 R147 P10 M5 ?1 · ac-019 R36 P1 ?1.
  **p0103.R.08 «salvantis expertes eo-|rum … doctrinæ» PRINTED** → RULED: render *expertes* in its own sense («without share in»), T note;
  the fixer reads the whole sentence (the translator's «experienced[?]» goes). p0102.R.37 «Μέγι-|στος» (Greek inline: Megistus);
  p0103.L.34 «Ba-|tararu» (printed; 9284 *Bavararu*); «Euprepius requiescit» printed. Dates R (16 Sept ind. 14; 13 Aug ind. 5; 20 Aug
  ind. 11). M: p0103.L.12 «quintodecim» (quindecim); p0103.R.45 «voluptate» (voluntate Dei); p0103.R.26 «illius» (illis); «abcisæ».
  P: tibi, scribat, reliquis (not reliquiis), «illatis quoque illi», copiosæque gen., «fideles· fideliter».
  [w9284]: **p0102.L.51 «tribus» WITHDRAWN (plate «in annis et ultra», no numeral)**; p0103.R.03 «eorum», p0104.R.25 «et» withdrawn;
  p0102.L.01 words are col 196's foot «nobis exhi-|bere» (order); others R. IX. printed at col 200 foot (English omits it).
  Foot notes: p0102 (a) at «caligis» «Compagi et caligæ singulares Romani pontificis. Hos ambigens Mich. Cerularius, sopitum schisma
  suscitavit.»; (b) at «typum condidit» «Hinc Synaxarii auctor Pogonato tribuit, cum sit Constans ejus pater.»; a superscript ⁵²/⁵³
  locator p0102.R.34. ? ×2 → pass 2.
- ✅ Reader C (sheets 017–023, 165 slots, pp. 93–97, 104–114): **R 102 · P 18 · M 10 · ? 35.** **GREEK IMAGE CHECK COMPLETE (549 rows:
  R 394 · P 37 · M 45 · ? 73).** Negatives all printed (ode-3 heirmos «Οὐκ ἔστιν ἅγιος ὁ Κύριος;»; οὐ κατεπλάγης ×2; bush «οὐ φλεγομένην»
  / «καὶ μὴ φλεγομένην»; μὴ τραπέντα; μὴ γέγονε). Brackets whole: «ἀνίας [λύπης.]», «αὐτοῖς [αὐτῶν]», «σκιρήν-|τριον [σκιριτήριον]»,
  «Μακαρίου [Ἀναστασίου].», «εἰ-|σέδυς [εἰσδὺς]». P: p0096.03 μεταποιήσει (not μεταπτώσει: English back to the printed). M: p0113.37
  δεδογμένος (sense δεδεγμένος), ἑαυτὸ (ταὐτὸ), ἑτεροφανοῦς, πιότητι, ὑμνοῦτάς … Numerals: p0094.03 ΙΗʹ; p0096.24 «λόγου ζʹ» (ζ dropped).
  p0106.04 «ἡ αἰώνιος» (not ἄ-vιος). **Foot notes bearing on rows: p94 (a) at «μὲν» «Anast. legerit μή.»**; p97 (a) Dionys. ep. 4; p106 (a)
  «Ex Tiliano antiquo cod. 13 Aug.»; p108 (a) «Ex edit.», (b) «Imo Constante ejus patre.»; p110 (a) Menaea, (b) Mazarin cod.; p111 (a).
  New damage: p106.37–38; p110.5, 38–44, 51; p112 line starts 7, 15, 25, 30, 35.

## Step 4 — apparatus (Sonnet, 5 readers by page range; `notes/task-1…5.md`, 198 tiles via mp-note-crops.py). Two at a time.
- ✅ L2 (ac-015–017, 21 sheets, 380 rows): ac-015 R145 P4 M6 ?13 · ac-016 R91 P4 M6 ?6 · ac-017 R91 P1 M8 ?5.
  **LATIN IMAGE CHECK COMPLETE (965 rows: R 866 · P 34 · M 30 · ? 35).**
  English changes: **p0098.R.19 «puri / per hoc hominis … matrem»: «mother of a MERE man» (not «per»)**; p0098.L.48 «autem» (not solum);
  p0098.L.12 «divinis» printed; p0097.L.30 «deitas,»; p0099.R.40 «futurum» (not «fictorum»); p0099.L.37 «quæ»; p0099.L.29 «id» fill
  withdrawn; p0101.R.25 «et ipsis» fill withdrawn; p0099.R.47 III Reg. = foot locator. M: p0097.R.29 «eumdem» (eamdem); p0099.R.08
  «templi» (Vulg. templo); p0100.L.12 doublet «illius sacræ illius sacri epistolæ»; p0101.L.50 «Octimbrii»; «theodorus». p0100.L.32–R.01
  no word lost (drop «[?]» before «cauterio»: L.33–34 restored lines run on); p0101.L.01 «lo-|quebatur»; p0100.L.25 «ab in-|tus»;
  p0101.R.01 «videlicet et Mezembriæ». Long fill p0098.L.56–R.01 printed but: NO «taliter», «et absque», no comma after «prophetas».
  «pene» R + note (a) text. ? numerals «tertio» p0101.L.35, «nono» p0101.R.39 → pass 2. Edge dots on p98/p99 R = scan specks (?).
- Apparatus reader 3 (pp. 82–93) LAUNCHED (1, 2 running).
- ✅ Apparatus 1 (pp. 58–69): 12 pages, 0 unread; numbered 13, lettered 8, asterisk 1; p67 none; 4 markers illegible (p65 ×1, p68 ×3).
  All the image checkers' sightings present (p60 (a) «Anast. legit γενομένου.» = the p0060.36 «[,» call; (b) βυτία/βιτία note; p63 (a)
  date note; p64 (a) «Forte νεωτερίζοντας»; p65 (a) Bebbas; p66 (a) thymelicus; p69 * «Anast. addit discipulum suum.»; p69 (a)
  Μεσοπεντηκ.). p58 (a) «Anast. coram principibus.» is at «principes»: check `outsideWork` at merge. Reader 4 (pp. 94–104) LAUNCHED.
- ✅ Apparatus 2 (pp. 70–81): 12 pages, 0 unread; lettered 20, numbered 18, bracket-inline 2; pp. 74, 79, 81 none; 0 illegible.
  p70 carries THREE (a) (end of Ep. ad Anastasium «Sic et Anast. Forte tamen est appellativum, deestque nomen proprium.» at «Thio»;
  mid-page «Anastasii Collect. Nobis desiderata Græca.» on the ANASTASIUS heading; foot «Anast. Bibl. Collect.») + (b) «Mollienda
  versio…». Combefis's notes against Morin's Latin («Male Morin.», «Non bene Morin.») pp. 73–80: fixer weighs each that bears on a
  rendering — p76 (b) «Anast., tollere, qui verus sensus»; p77 (b) ἀχαλινώτου στόματός σου; **p77 (c) «Legit Anast., ἐκαινοτομήσατε»
  at ἐνοσήσατε**; p73 (a) μελλοπατρίκιοι «futuri patricii» (agrees with our «patricians-designate»); p76 (d) Nicaea in Bithynia.
  Reader 5 (pp. 105–114) LAUNCHED.
- ⚠ Apparatus 3 (pp. 82–93) first report: lettered 17, numbered 10 (10 numerals blotted, not completed: right), bracket-inline 3, 2
  orphan calls (both second calls of recorded notes). New sense-bearing: p82 (a) «Legit Anast., πτῶσις.» at μείωσις; p85 (c)
  σφαιρισμοῖς «Anast., direptionibus…»; p88 (a) «λαμπρὸν, ἢ μέλαν, ἢ περκνόν.»; p90 (a) «Num Antiochiæ, quæ sic Θεόπολις dicta?»;
  p92 (a) Theodosius of Gangra = author of the Hypomnesticon; p93 (a) «Mutila Sirm. edita, nec sensu sana…». **GAPS → resumed same
  agent:** it took p93 as Latin-only (ac-009 has 51 Greek lines there: Greek column unchecked) and did not scan p87's body for calls;
  retry the blotted p91 (a), p92 (a).
- ✅ Apparatus 3 repair: p93 Greek column read whole at 600 dpi: NO marks (its apparatus is Latin-side only: ⁴⁴ Isa. i, 22; (a) Mutila
  Sirm.); p87 body both columns checked: none; p90, p92 Latin-only confirmed; p91 (a) stays «De di[...]n. [...]m.» and p92 (a) [...]
  (not completed from sense). ACCEPTED.
- ✅ Apparatus 5 (pp. 105–114): 10 pages, 0 unread; numbered 7, lettered 6, bracket-inline 5; pp. 109, 114 none; 2 locator numerals
  illegible (p107, p112; not completed). Agrees with reader C's sightings: p106 (a) «Ex Tiliano antiquo cod. 13 Aug.»; p108 (a) «Ex edit.»
  on the «Λέγεται…» paragraph, (b) «Imo Constante ejus patre.» at Pogonato (Latin side); p110 (a) «Menæa edita 13 Augusti et 21 Januarii,
  qua perinde agunt festum sancti Maximi.», (b) «Ex cod. Em. card. Maz. 21 Januar.»; **p111 (a) «Jun. 21 Ποίημα Ἰωάννου ὕτ Δαμασκηνοῦ.
  Sed non videtur.»** (the second office ascribed to John of Damascus; editor doubts it; «ὕτ» as printed). All five Greek brackets recorded.
- ✅ Apparatus 4 (pp. 94–104): 11 pages, 0 unread; numbered 12 (8 numerals blotted, not completed), lettered 8; pp. 95, 96, 98, 103 none.
  p94 (a) «Anast. legerit μή.» at μὲν; (b) «Male ed. cognatam.» at enatam; (c) «Spiritus τὸ νοητόν, in Christo, ipsa Deitas…»; p97 (a)
  Dionys. ep. 4; p99 (a) pene note (reader gives «Nun[c]»: coordinator's plate read was «Num»: use «Num»); p102 (a), (b) as L3; **p104 (a)
  «Ex Seguieriano codice.» at συγγραφέν** (the source of the Adv. Constantinopolitanos). **APPARATUS COMPLETE: 57 pages, 0 unread.**

## Step 5 — pass 2 on the `?` rows (Opus ×2) with TWO alternate PG 90 copies (calibrated by the coordinator at the corners)
- ALT1 `raw/pg-alt/090--PatrologiaGraeca.pdf` page = ours − 2; ALT2 `raw/pg-alt/wilson-dl/090--content.pdf` page = ours + 2.
- Greek merged → IMAGE-CHECK.tsv (549: R 394 · P 37 · M 45 · ? 73); `kt-sheet --redo` → sheets2/ (73 rows, 4 sheets). Latin ? → verify/LATIN-PASS2-ROWS.tsv (35).
- ✅ Latin pass 2 (35 rows → verify/LATIN-PASS2.tsv): **R 28 · M 3 · P 1 · ? 3.** ⚠ **ALT1 (090--PatrologiaGraeca.pdf) = THE SAME PHYSICAL COPY AS OURS**
  (identical blots letter for letter): not a witness. ALT2 (wilson-dl/090--content.pdf, N+2, corners checked on every page used) decided 26 rows.
  Greek pass-2 reader told. Sense-bearing: p0092.L.29 **P: plate «ardue»** (not «iste?»); p0092.L.42 M «cum bunc» (hunc); p0097.R.05 plate «Qua» →
  RULED: not M unless it fails to construe; the fixer renders «Qua operatus et passus, quæ erant carnis» as printed if it construes; p0091.L.36 M
  «iilum» (illum); p0101.R.39 «nono» R; p0098.L.41 «habeat». ? left: p0098.L.02, p0099.R.04 (worn in both copies), p0098.L.26 («ac», not «et»).
  No press variants.
- ✅ Greek pass 2 (73 rows): **R 40 · P 1 · M 1 · ? 31** (all settled rows on ALT2; ALT1 = our copy, never used). Coordinator: **p0064.40 «εὖτε … οὔτε» viewed: M (the
  second οὔτε is printed; English negative correlative stands)**; p0082.03 ἕξει and p0108.49 οἰκείαις: letter uninked in both copies → RULED M. Final IMAGE-CHECK.tsv
  (549): **R 434 · P 38 · M 48 · ? 29**. kt-apply → checked/ (57 pages): applied 375, applied~ 38, doubt-same 13, already 4, **NOT FOUND 10** (verify/NOT-FOUND.txt → GREEK-PATCHES).
- ENGLISH-FIXES.md complete (A–G, 53 items). English fixer (Opus) LAUNCHED.
- ✅ English fixer (Opus): all 53 items; notes renumbered and cross-refs rechecked. **Coordinator check: p0098.R.03 viewed: plate «quinimo loquitur»,
  NO «et»** (L2's R was the «et» after «anathematizant»; LATIN-EDGES was right) → verdict P; ac-015 «nay rather also speaks» → «nay rather speaks».
  Not construing as printed (notes say so): ac-001 n.18 εἶναι; ac-011 n.24 point after ἀνεκήρυξας; ac-016 n.8 *pene*, n.10 *a se futurum*; ac-018 §VIII.
  GREEK-PATCHES list = verify/NOT-FOUND.txt (fixer's report: p0072.36 stays as printed; p0078.51 already at .52). **For Wilson:** (1) προσκυνέω «make
  obeisance» with God as object; (2) ac-018 *expertes* «without share in» rendered as printed though context wants «experienced in»; (3) ac-013
  «according to Gregory, great in theology» (*secundum* + acc.); (4) ac-010 «everlasting kingdom» (glossary αἰώνιος); (5) ac-013 «presbyter» (glossary);
  (6) ac-018 §V word order «the one, ever and sole, holy, catholic and apostolic, glorious Church».
- Note wording cleanup (Sonnet) LAUNCHED: notes that speak of our OCR/tools → speak of Migne's page.
- ✅ Note wording cleanup (Sonnet): every note that spoke of our OCR / tools now speaks of Migne's page («not legible in our copy of the page» where the
  printed form is not established). Coordinator: dropped the 4 seam-only notes (ac-004 n.28, ac-005 n.31, ac-006 n.10, ac-009 n.24: all last notes, no
  renumbering); trimmed ac-008 n.20 to the Lazica forms and ac-009 n.1 to the heading.

## Step 6 — build (Sonnet, `BUILD.md`) LAUNCHED. Reading order interleaves Latin-only and Greek; ac-015 split (§ XVI | fragments ac-009 | §§ XXV–XXIX).

## ✅ Build DONE (2026-12-07, builder; LOCAL, nothing deployed, pushed or committed)

**Chain:** ac-tables (Greek: 281 patches incl. 57 speaker `¶`, 223 breaks, 20 drops, 13 note calls to GREEK-CALLS.tsv) -> kt-apply-latin (acta branch, 0 NOT FOUND) -> place (130 notes; 38 of 59 Scripture locators mirrored into English) -> kt-to-site `maximus-acta` (CONF entry, 20 chunks in reading order, `ac-015b` taken with a letter id, no `ac-020`) -> mark-sentences (335 para, 1101 sent.) -> `WIDE_PARA=1` align-sentences (261/335 sentence-level; Disputatio short turns fall back to paragraph level) -> verify-english-pg OK -> plate-gate OK (0 markers, 57 reads) -> build-work-page-pg (82 column blocks) -> index-work-pg (24 scripture, 423 cruces) -> build-site -> build-lookup-grc -> preflight 11 of 12 (only NOT POLARITY-CHECKED). scan-raw-markers clean; `grep -c "ac-0[0-9][0-9]" site/pg/90/acta/index.html` = 0.
**Cut of ac-015 / ac-015b:** § XVI only in ac-015; the *Syllogismi* heading and §§ XXV-XXIX in ac-015b (p97 lower-p98). The sentence «But those who ... are piously» (Latin p98.R.57 «Hi vero ... in Salvatore nostro Christo») was moved from the head of ac-016.en to the foot of ac-015b.en so the English boundary matches the Latin one (ac-016 now opens «[191] said [to be] ...», Latin *dicuntur*); ac-016 n.1 reworded to say so. ac-017.en lost a redundant second `[193]`.
**Shared scripts (all guarded):** kt-to-site CONF + `letterchunks`/`latin_acta` keys; kt-apply-latin ACTA branch; kt-latin-residue glob. Capita theologica, Opuscula, Sophronius: kt-to-site and kt-apply-latin outputs byte-identical old vs new; their src restored from git. `data/volumes.json` restored.
- ✅ Build committed (428d0610): 20 site chunks (ac-015 split → ac-015b), preflight 11/12 (polarity owed), plate-gate 0 markers / 57 reads, 130 apparatus notes,
  cruces 423, alignment 261/335 sentence-level, `ac-0` ids 0 in the page. 3 Latin `?` rows display the translator's reading (p0098.L.02, .L.26, p0099.R.04).

## Step 7 — blind polarity read (Opus ×4; `data/briefs/MAXIMUS-ACTA-BLIND-READ-BRIEF.md`): R1 0001–0005, R2 0006–0010, R3 0011–0015 LAUNCHED; R4 0016–0020 when a slot frees.
- ✅ Blind R2 (0006–0010: Dispute to §33, doxology, letter to Theodosius opening): **0 findings, all five chunks clean**; every negative listed per chunk in
  the report; 12 candidates rejected (6 already in the cruces). R4 (0016–0020) LAUNCHED.
- ✅ Blind R3 (0011–0015): 3 findings, ALL ACCEPTED → BLIND-FIXES.md: **F1 §XXVII «solum … non abnegant» = «all but deny» (μόνον οὐ calque; the English had
  «not only … but»)**; F2 §XXX *qui* = the adversaries; F3 *tantum* untranslated. Term: «phantasm» in the heresy triad. **Build bug: our Latin 0014 repeats the p98 foot
  lines (restored twice) and [0190] is 4 lines late** → fix at source, check all Latin-only chunks.
- ✅ Blind R1 (0001–0005): 0 polarity; 4 findings ALL ACCEPTED (F1 ὧν χωρίς antecedent; F2 who adulterates; **F3 the letter's heading «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΑΒΒΑ ΜΑΞΙΜΟΥ» printed
  clean (plate p69), English dropped it**; F4 the motion is what is altered). **Build bug 2 (coordinator): the builder applied the translators' unchecked OCR-table rows as
  patches; two readings were «…» shorthand applied literally (p0069.1, p0072.55 — the built Greek lost «ἐπαχθῆναι, τὸν ὑπερήφανον»).** 145 word-level OCR-table patches
  screened: the rest are spaces / band letters / labels / numerals / rebuilt headings; p0095.1 τὸν→τὸ and p0107.1 θεορῆμον→θεορρῆμον need the plate. → BLIND-FIXES 11.
- ✅ Blind R4 (0016–0020): 0 polarity; F1 *summi* dropped (accepted); F2 θαυματωθήσεται subject = the book (accepted); F3 Euprepes logged. **Build bug 3: Latin 0016 lost
  *Lazicæ* (col. 195) and has *Plurimi* for the printed *Plutimi* (col. 196)** → audit of unchecked Latin table rows.
- **Blind read total: 1 polarity-class finding (R3 F1, «solum … non» = «all but») in 20 chunks; 10 other findings accepted; 3 build bugs.** Blind fixes + rebuild (Sonnet) LAUNCHED.

## ✅ Blind fixes + rebuild DONE 2026-12-07 (Sonnet; LOCAL, nothing deployed, pushed or committed)
English: BLIND-FIXES 1-4, 6-9, 12, 13 applied to ac-002/003/010/014/015b/016/018 (T notes 16 of ac-003, 19 of ac-015b, 12 of ac-016, 28 of ac-014, 12 of ac-010 reworded; no note added, no renumbering). Greek: ac-tables skips any table reading holding «…»; hand patches p0069.1 (one title paragraph), p0072.55, p0095.1 (σαι τὸν, plate), p0107.1 (θεορῆμον, one ρ, plate), p0082.4 (ἔστι kept); p0068.40 and p0106.37 left as printed. Latin: LATIN-HAND p0098.L.56 row removed (foot lines doubled), hand rows p0101.L.02 *Lazicæ*, p0097.L.10 *incœptam*, p0103.L.11 *prædixisset*, p0097.R.21 *aut*; LATIN-RESIDUE-FIXES: Plutimi, eleemosymis removed, przbyteri→præbyteri, Jantur→lantur (propa-|lantur); kt-apply-latin ACTA: line-end «word -» closed to «word-» (cause of [0190] four lines late). Chain rerun; polarity recorded (1 site); preflight 12/12.

## ⚠ 2026-12-07 (post-ship) — kt-apply `plate=` doubling bug found by R7's blind read; the LIVE *Acta* has it too
Coordinator plate-read (OURS p85, p93): Migne prints «τυπω-|θέντα» and «Τὸ | γὰρ Θεῖον» ONCE; the shipped Greek doubles both (0008, 0013). English unaffected.
Repair agent (Sonnet) LAUNCHED: fix + audit all multi-token `plate=` rows + rebuild (English and page otherwise identical) + Part B scan of the other shipped kt works (report only).
Ships with R7's deploy (Wilson's OK owed).
- ✅ Repair (Sonnet): both doublings fixed in checked/ and rebuilt; every multi-token `plate=` row audited (p89 «Ἀναστάσιον καὶ Ἀναστάσιον» plate-confirmed genuine); page diff = the two
  Greek lines only; preflight 12/12.
- ⚠ **ALSO LIVE: the About paragraph shipped with «DRAFT (Wilson to read).»** The 2026-12-07 ship ran `build-site.mjs` with no work key after the About was approved, so the work page
  was not regenerated. Rebuilt with `build-site.mjs maximus-confessor-acta` (diff = the prefix only). ⬜ Ships with R7's deploy. Lesson: preflight does not check for DRAFT text
  on an englishState-ours page (proposal to Wilson: add that check).
- **Part B (report only):** the same `plate=` pattern may sit in other shipped works: Ad Thalassium ≈14 spots, Ambigua ≈12, Computus 1 (p0630.50 «πρώ-την / την», in built text),
  Capita theologica / Diversa capita / Liber asceticus candidates NOT in the built text. All unverified (no plate reads). List in the agent report, scripts `scratchpad/partb.py`.
