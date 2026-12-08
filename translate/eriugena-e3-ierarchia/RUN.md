# RUN — Eriugena queue E3: *Expositiones super Ierarchiam caelestem S. Dionysii* (text 9180), PL 122.125C–266B, 43,626 words, 35 chunks.
Opened 2026-12-08 (Opus coordinator). Wilson: "e3 opus go" (est. 5–6M). Floss's text; Barbet CCCM 31 supersedes it — the page says so (gap map defect 5).
Not waiting for our PG 3 Dionysius (Wilson asked; ruled: only E8 needs it — E3 is a commentary, lemmata rendered as their Latin says, as 9181/E1).

## Stints (≈5–7.6K words each; THREE at a time, CLAUDE.md rule 5)
| stint | chunks | cols | words | round |
|---|---|---|---|---|
| A | 0000–0004 | 125C–142A | 5,068 | 1 |
| B | 0005–0009 | 142B–159D | 5,388 | 1 |
| C | 0010–0014 | 160A–178B | 5,816 | 1 |
| D | 0015–0018 | 178C–198A | 6,408 | 2 |
| E | 0019–0022 | 198B–219B | 6,807 | 2 |
| F | 0023–0028 | 219C–242C | 7,192 | 3 |
| G | 0029–0034 | 242D–266B | 7,636 | 3 |
Terms: round 1 records its Dionysian vocabulary in each cruces TERMS section; the coordinator harmonises into `GLOSSARY.md` here BEFORE round 2, which binds D–G.
Protocol: `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` + `data/briefs/E3-STINT-BRIEF.md`.

## Harmonisation (round 1 → `GLOSSARY.md`, 2026-12-08, Opus harmoniser)
`GLOSSARY.md` (this folder) now BINDS D–G and supersedes the three cruces TERMS tables. No Latin, TEI or PENDING-TEI-PATCHES file was touched. Backups of the pre-harmonisation English and TSVs are in the session scratchpad only.

**Floss VL layer (coordinator ruling applied; the rule is in GLOSSARY.md's preamble).** Fourteen TSV rows were flipped, each with its English twin added or removed:
- A, `9180-PLATE-NOTES-0000.tsv`, **vl → vl-prose, `[nt:]` added:** n103 ²⁵ (*recens manus* B, *quod Dei Patris Verbum in universitatem cet.*, 0003), n104 ¹⁵ (B, *De quo agitur in libro sequenti …*, 0003), n104 ²³ (B\*, *De quo agitur in libro tertio …*, 0003), n105 ¹¹ (B\* *theletarcis vocatur pater*, 0004), n105 ²⁰ (B\* *Not. numerat operationes …*, 0004).
- A, **vl-prose → vl, `[nt:]` removed** (the bare "(punct. B\* adj. videtur)" formula, which B and C class `vl` in about a dozen rows): n102 ²¹ (0002), n103 ⁵ (0003), n105 ²⁵, n106 ¹¹, n106 ¹³, n107 ⁶ (0004).
- B, `…-0005.tsv`, **vl-prose → vl:** n108 ² *epygrama est i. e. superscriptio* (a word gloss; `[nt:]` removed from 0006).
- C, `…-0010.tsv`, **vl → vl-prose, `[nt:]` added:** n120 ²⁴ *omnium om., addidi ex vers. et text. graec.* (0011), n122 ¹ *dicit om. ABC, add. ex coni.* (0012).
- Kept `vl`, as borderline cases: A n104 ⁸ / ⁹ (*De … in hoc libro*; *De prophetica visione … et quare sic fit revelatio*: *De* headings) and C n120 ³² (*Ego sum vermis et non homo*: a tag repeating the verse). Kept vl-prose: C n120 ³⁰ (*Not. morum (?) ad humilitatem*: a *nota* injunction).
- Layer totals now: A 197 vl / 19 vl-prose / 1 fn · B 240 / 19 · C 267 / 16 / 1 fn. So `[nt:]`-paired VL rows per chunk: 0001 2, 0002 1, 0003 7, 0004 9 (+1 fn), 0005 1, 0006 8, 0007 7, 0009 3, 0010 5, 0011 4, 0012 3, 0013 3 (+1 fn), 0014 1.
- Two other TSV fixes: **A n101 ¹³** anchor widened to *numerositatem multiplicata. Qua (13) autem ratione*, because *Qua autem ratione* recurs at 0238A (chunk 0028) and the injector skipped it as ambiguous work-wide. **C n124 ²³** had an English remark inside `note_text`, which would have been injected into the Latin. The note text is now `A *e?f?cit*.` and the remark has moved to column 6.

**English changes per chunk** (86 renderings; frontmatter, column anchors, `[n:]/[var:]/[sic:]/[d:]`, sentence stamps all unchanged, checked by diff):
- **0000, 0001, 0005:** none.
- **0002 (5):** `[nt:]` n102 ²¹ removed; *eloquia* utterances → oracles ×3; Floss *om.* "is lacking in" → "is omitted by".
- **0003 (6):** `[nt:]` n103 ⁵ removed; `[nt:]` added for n103 ²⁵, n104 ¹⁵, n104 ²³; *eloquia* → oracles ×1; *Ac si plane diceret* "As if he said plainly:" → "As if he plainly said:" (E2).
- **0004 (15):** `[nt:]` n105 ²⁵, n106 ¹¹, n106 ¹³, n107 ⁶ removed; `[nt:]` added for n105 ¹¹, n105 ²⁰; *luculentia* brightness → brilliance ×2 (lemma and Eriugena's "we have put"); *eloquia* → oracles ×2; *manuductio* "leading by the hand" → manuduction ×2; *hostia* "purgative victim" → "purgative sacrifice"; Floss formula in the n107 ⁸/¹² twins ×2: "is lacking in" → "is omitted by", "on the faith of" → "on the authority of", "J. Scottus's" → "John Scotus's".
- **0006 (4):** `[nt:]` n108 ² removed; similitude → likeness ×2; "As if he said openly:" → "As if he openly said:".
- **0007 (5):** similitude(s) → likeness(es) ×5.
- **0008 (1):** "As though he said openly:" → "As though he openly said:".
- **0009 (6):** similitude(s) → likeness(es) ×5; *substitutiones* "substitutions" → "establishments" (0157C).
- **0010 (11):** similitude(s) → likeness(es) ×10; *adunationis* "adunation" → "unification".
- **0011 (10):** `[nt:]` added for n120 ²⁴ (the lemma's italic run is split around it); similitude → likeness ×2; *species* "appearance" → "species" ×3 (*leonis … speciem*, *vermis specie*, *in specie vermis*) and "sight" → "species" ×1 (*clarissima species … Theophaniae*); *ceterarumque virtutum, quae … peregit* "virtues" → "powers" (as B 0142C); *adunatio* "adunation" → "unification" ×2.
- **0012 (21):** `[nt:]` added for n122 ¹; similitude(s) → likeness(es) ×7; *intellectus*, plural, for the beings the symbols figure: "understandings" → "intellects" ×10 (*sancti intellectus sanctorum*, *ipsis intellectibus per eam significatis*, *veris intellectibus / veros intellectus*, *sanctorum intellectuum* ×2, *divini intellectus pervii*, *divinorum intellectuum formationibus / excelsitudines / margaritas*). "understanding" stays for *litterae*, *spiritualis*, *mysticus intellectus*, *paupertas* and the sacraments' *intellectus*. Also *eloquia* → oracles ×2 and "As if he said openly:" → "As if he openly said:".
- **0013 (1):** *notitia* "notice" → "notion" (0174B).
- **0014 (1):** *aduno* "I adunate" → "I make one" (0177B).

**Scratch dry run** (a copy of `scripts/`, `src/latin/9180`, `src/english/9180` and `coverage.json` in the session scratchpad; the three TSVs merged into a scratch `data/plate-notes/9180.tsv`; the real tree was never injected): `inject-plate-notes 9180` placed **760 / 760**, 0 skipped. Before the n101 ¹³ anchor fix it was 759 / 1 ambiguous. `verify-english 9180` on 0000–0014 gave **0 errors** and 2 warnings, the question marks in 0007 and 0009 (B's rhetorical questions, explained in cruces-0005). The run's only failures are "MISSING English chunk" for 0015–0034, which are not yet translated. The earlier pre-merge warnings (0004 ratio and guillemets, 0013 ratio) clear once the notes are injected.
⚑ For the merge: concatenate the three TSVs (one header) into `data/plate-notes/9180.tsv`, then inject. The stints' cruces "expected mismatch" counts are stale after the flips; use the per-chunk counts above.

## Harmonisation (rounds 2–3: stints D–G → `GLOSSARY.md`, 2026-12-08, Opus harmoniser)
No Latin, TEI, `data/tei-patches/` or real `data/plate-notes/` file was touched; nothing was injected into the real tree. Backups of every edited file are in the session scratchpad only (`e3h2/bak/`).

**1. Google read for E (`data/briefs/9180-GOOGLE-READS-0019.md`) applied to `9180-PLATE-NOTES-0019.tsv`.** Required items 1–8 all made: n146 ¹³ (word *haec* recovered, A *sed haec*), n146 ⁴ (*supra*), ⁶ (*Pro*; `Si[c]` kept bracketed), ⁸ (*C, ab*), ¹¹ (*Sic*); n136 ⁹ `B *concipiunt* (*sus* supra scr., punct. subj.)` (archive n136 consistent: stint E had already recorded the superscript in its flag column); n141 ⁸ `propri[a?]s`; flag-only for n137 ³⁴, n142 ²⁷, n141 ⁴, ¹⁸. Each flag now cites Princeton PA<n>. **Optional letter-level edits, all three applied, each after checking the archive copy:** n137 ³¹ `B*` (archive n137 re-fetched and zoomed: a straight heavy stem with raised star, the shape of this fount's B, not its round C); n141 ⁴ `ips[a?]s` (archive n141: five letters, final *s* present, fourth soft); n145 ²⁶ `(*s* supra scr.)` (stint E had recorded the *s* on the archive). The "second witness REFUSED" wording is corrected in `9180-PLATE-READS-0019.json` (`second_witness` + every `source`/`found`), `9180-PENDING-TEI-PATCHES-0019.md` and `cruces-0019.md` (header, clip list, 0202B, 0203A, 0206B *de-|formi*, 0215A, 0218C), all citing the Google brief.

**2. Floss VL layer.** Every vl-prose row in D–G was re-read, and every `vl` row carrying a verb, *videtur*, *graec.*, *versio* or a sentence. Clarifications written into the GLOSSARY preamble. **Five flips, all vl-prose → vl, English `[nt:]` removed:**
- D n129 ¹¹ (*in textu graeco legis* παναῤῥεπής: a Greek-text collation, as *om. text. graec.*), 0015;
- D n132 ¹⁷ (*Sic AB, in Graeco* Θεός *deest*: same class), 0017;
- D n131 ² (*B\* quod punct. insignivit et ad marg. adscr.* et) and D n134 ³⁹ (*B\* voci* quae *puncta subj., et supra scr.* per): corrections reported as marks, the class E (n136 ²², n146 ⁶) and F (n146 ⁴⁰) already keep `vl`; 0016, 0018;
- F n147 ¹⁶ (B\*'s *i. e. singillatim vel ut expressius dicatur unam uni …*): an *i. e.* gloss with alternatives, no reason given (stint F's named call), 0023.
- **Named calls kept vl-prose:** E n136 ³¹ (summary/cross-reference sentence), E n138 ³⁰ (a *De* heading that asserts, with the *Quod …* sentences n138 ³², n139 ⁹), F n154 ¹⁵ (*Exspectes*), G n161 ¹¹ (*forte* ut). Also kept: D n129 ¹⁷ (*forte leg.*), n131 ¹⁸ (*uno hoc loco excepto*), n132 ¹⁶, n133 ²⁰ (*quae cum textu graeco ad verbum conveniunt*), n134 ⁶ (*ut legas*), n135 ²; G n159 ³² (*supervacaneum esse videtur*), n164 ¹⁷ (*quae vox forte … respicit*). No `vl` row needed flipping up (*extat in versione*, *B habuisse videtur*, *rad. corr.*, *De …* topic headings, *Quaestio*, the B\* restorations of omitted lemma words all stay `vl`).
- Layer totals now: D 269 vl / 10 vl-prose / 1 fn · E 295 / 18 / 2 · F 372 / 5 / 4 · G 334 / 9 / 2. The stints' cruces "expected mismatch" counts for D and F are stale by these flips.

**3. TEI patch rulings** (written into each PENDING file as "COORDINATOR:"):
- D (4): all APPLY. E (5): all APPLY (all CONFIRMED on Princeton).
- F (8): APPLY 0219C/D *tuam*, 0223A point (re-copy 0024 `incipit:` after re-chunk), 0224B, 0227A, 0235A, 0239B. **DECLINE 0227D** *impendent→impendunt* (one copy legible at letter level; crux). **DECLINE 0241A** comma: F records the comma's absence on the archive copy only (its PA241 fetch was for the foot).
- G (6): APPLY 0243A *uiuminativam*, 0244B, 0246D, 0248A, 0264B. **DECLINE 0243A *nou/non*** as a patch: the copies differ (damaged sort / press variant, no one to accuse); the English keeps "not", crux. The declines are also noted in cruces-0023 (0227D, 0241A) and cruces-0029 (0243A).
- Total: D 4 + E 5 + F 6 + G 5 = **20 APPLY, 3 DECLINE.**

**4. GLOSSARY.** New section "Rounds 2–3 additions" (≈40 rows) with a general rule for coinages (Latin-letter Greek and Latin calques → English calques of the same shape). Rulings of note: *-archia* "-archy" (thearchy, kyriarchy, exusiarchy, theletarchy, taxiarchy); *teletarchicus / teletharchicus / theletarchicus* kept apart as printed; theodoch; *monas/enas* italic as words, monad/henad predicated; superplace; *Principes* "Princes" vs *Principatus*; singular "a Seraphim", "one Cherubim"; orders capitalised even where Migne prints them lower case; ***virtus* in the Virtues passage (0196B–0197A) = "power"** (δύναμις; *potentificam virtutem* "power-making power", *virtuti similem* "like to power", *virtutis datricem* "giver of power"; *virtutiformis* stays "virtutiform"), matching F's Ch. XI and the three-way rule; *intuitus* "look" / *contuitus* "gaze" / *respectus* "regard"; *speculamen* "spectacle" vs *speculatio* "speculation"; *conditus* "founded", *conditor* "founder"; *dissimilitudo* "dissimilitude" (as round 1); *unificus* "unifying"; *-formis* "-form" (humaniform, igniform); *superapparitio* "super-appearance"; *claritas* "clarity" enforced. No "similitude" remains in 0015–0034.

**English changes per chunk (D–G)** (frontmatter, column anchors and every non-`[nt:]` marker unchanged, checked against the backups):
- **0020, 0021, 0025, 0026, 0027, 0029, 0030, 0031, 0034:** none.
- **0015 (1):** `[nt:]` n129 ¹¹ removed.
- **0016 (1):** `[nt:]` n131 ² removed.
- **0017 (5):** `[nt:]` n132 ¹⁷ removed; *unifica* "unific" → "unifying" ×3; *universitatis infra se conditae* "established" → "founded".
- **0018 (17):** `[nt:]` n134 ³⁹ removed; Virtues passage *virtus* "virtue(s)" → "power(s)" ×15 (incl. 0198A *proprias … virtutes* "powers"); *similiter subaudis* "likewise understand:" → "likewise thou understandest:".
- **0019 (1):** *secunda speculamina* "speculations" → "spectacles".
- **0022 (1):** *intuitum* "regard" → "look".
- **0023 (1):** `[nt:]` n147 ¹⁶ removed.
- **0024 (3):** *ierarchia virtutum, potestatum, et dominationum* → "Virtues, Powers, and Dominations"; the singular order list "a throne another throne, a virtue a virtue …" capitalised (Throne … Angel); *claritas* "brightness" → "clarity".
- **0028 (6):** *claritas* "brightness" → "clarity" ×4; *superapparitio* "super-appearing" → "super-appearance" ×2.
- **0032 (3):** *humaniformes* "human-formed" → "humaniform" ×2; *igniformes* "fire-formed" → "igniform".
- **0033 (2):** lemma *speculamina* "contemplations" → "spectacles"; *dissimilitudinum* "unlikenesses" → "dissimilitudes".

**5. Scratch proof** (`scratchpad/e3h2/tree/`: copies of `scripts/`, `src/latin/9180`, `src/english/9180`, `data/plate-notes/coverage.json`, `data/emdash/labels.tsv`; the seven TSVs merged, one header, into a scratch `data/plate-notes/9180.tsv`; the real tree was never injected): `inject-plate-notes 9180` placed **2081 / 2081, 0 skipped** (A 217, B 259, C 284, D 280, E 315, F 381, G 345). Three G rows were placed on a narrower window than their full anchor (n162 ¹² 0251C, 3 words; n162 ²⁸ 0252C, 4 words; n164 ¹² 0255C, 2 words): placed correctly, but the anchors should be tidied when convenient. `verify-english 9180` on all 35 chunks: **verify OK, 0 errors**, 2 warnings (the known question marks in 0007 and 0009, B's rhetorical questions).
⚑ For the merge: concatenate the seven TSVs (one header) into `data/plate-notes/9180.tsv`, apply the 20 APPLY patches, re-chunk/inject, then re-copy 0024's frontmatter (F 0223A).

## Merge DONE (2026-12-08, Sonnet)
- **Plate notes:** `data/plate-notes/9180.tsv` = **2081 rows** (A 217, B 259, C 284, D 280, E 315, F 381, G 345; seven stint TSVs under one header); **2081/2081 injected, 0 skipped**. Anchors adjusted in the merged file only (the stint TSVs in `data/briefs/` are untouched): the three narrow-match G rows (n162 ¹² 0251C, n162 ²⁸ 0252C, n164 ¹² 0255C) lost a stray leading `*` and now place on their full phrase; four anchors patch-proofed for the TEI patches: n99 ¹ (`SUPER Ierarchias sancti Dionysii (1)`), n118 ³ (`sufficientem (3), strenuam`), n122 ¹⁴ (`vel ut (14) expressius transfertur`), n141 ² (anchored from the italic `*et alias ierarchice duci, …`, because the same sentence recurs in the gloss). Coverage 9180 → `full` (2081/2081); the `coverage.json` diff is the one new 9180 entry (chunk-work writes it; it was not in the file before).
- **Plate reads:** `data/plate-reads.json` `works.9180` inserted as text (pure addition after 9174): **77 reads** (9/10/10/11/12/12/13). Seam leaves n107, n116, n125, n135, n146, n157 were read by two stints on disjoint columns; both entries kept, so no exact duplicate needed removing. Per-stint page_map and second_witness texts are joined under `[Stint A]`…`[Stint G]`; floss_notae = stints C and D lists; `unplaced_starred_keys` (empty) dropped. ⚑ Stint C's range (PA160–PA178) has no second witness (the Princeton fetch was refused); recorded in the work's note.
- **TEI patches:** `data/tei-patches/9180.json` = **34 patches** (banner + 33): A 6 + banner, B 2, C 5, D 4, E 5, F 6, G 5. A, B, C carried no coordinator ruling (all PROPOSED, none declined) and are filed; D–G are the 20 APPLY. Declined, not filed: 0227D, 0241A, 0243A *nou/non*. All 34 matched exactly once (chunker: "applied 34"). The **0125C banner** is a second `<head type="book-title">` right after Corpus Corporum's own work-title head, inside the one div1 unit (not directly under an empty div); it survives into Latin 0000 as the first paragraph (`JOANNIS SCOTI EXPOSITIONES SUPER IERARCHIAM CAELESTEM S. DIONYSII.`, above the CC head, as for 21405/9174). English 0000 gained the matching paragraph (`JOHN SCOTTUS'S EXPOSITIONS ON THE CELESTIAL HIERARCHY OF SAINT DIONYSIUS.`). Coordinator's call left as filed: the banner does NOT replace CC's head. Multi-line finds 0239B, 0244B, 0264B matched. The sigla table stays a table (stint A's flag, no patch).
- **Re-chunk:** 35 chunks, column ranges identical to the stint table (0000 null; 0001 0125C–0129D … 0034 0265B–0266B); 548 column marks, 44,174 words conserved. English frontmatter re-copied from the Latin twins in 9 chunks (0000, 0012, 0013, 0015, 0022, 0023, 0024, 0029, 0033; frontmatter only; 0024's incipit now `In hoc capitulo trium caelestium ierarchiarum expositio repetitur`).
- **Cruces:** `src/english/9180/cruces.md` = the seven stints under one H1, each stint's own heading demoted to `##`, content unchanged, `---` between; `cruces-0000.md` `git mv`'d, the other six `git rm`'d (staged, not committed).
- **Gates:** `verify-english 9180` OK (0 errors; 3 warnings: 0000 ratio 0.97, the question marks in 0007 and 0009); `plate-gate 9180` OK; `mark-sentences 9180` 35 chunks, 84 paragraphs / 1648 sentences; `align-sentences 9180 --write` **82/84 paragraphs sentence-level (97.6%)**, ratio 1.11. Paragraph-level fallbacks: **9180.7.1** (29 Latin / 29 English sentences) and **9180.9.1** (57 / 56; the question-mark parity break); ragged groups: 9180.19.1 (1:4), 9180.21.1 (1:2), 9180.22.1 (1:2) aligned at sentence level.
- `data/volumes.json` backed up and unchanged (byte-identical). `data/pg-heads/*` untouched. No commits, no build.

## Build DONE (2026-12-08, consolidator + builder agent)
- **Cruces:** the three reports' `## CRUCES additions` merged into `src/english/9180/cruces.md` (107 report items: 21 replaced in place, 86 inserted in column order inside the right chunk section; backup in the session scratchpad). Stale TERMS rows for *superapparitio* (F), *subaudis* "so that thou understandest" (F), *humaniformis · igniformis* (G) marked "superseded by GLOSSARY" (text kept). Replaced entries (column): 0127B (the "Throughout, *datio*" standing line), 0129A, 0134A, 0144A, 0149C, 0152B, 0156C/D (*postremae*), 0162B (R1); 0184A, 0188A, 0188D, 0190A, 0195A, 0196B–0197A (stale *virtus*/*potestas*), 0206B, 0216D (R2); 0228A (head NOTA), 0228C, 0234B, 0256B, 0259A, 0265A (R3).
- **GLOSSARY:** § "Round 4 additions" + two amended rows (*illuminare* never "illumine"; *videlicet* "namely" exceptions) + "Open: conflicts and questions" list (sacrificium/hostia, existimare, infimitas, aestimamus 0012, concupiscere, videlicet exceptions). Unresolved, for Wilson.
- **Gates:** `align-sentences 9180 --write` 82/84 sentence-level (97.6%), ratio 1.11 (unchanged; 0019.md restamped); `verify-english` OK (2 known question-mark warnings); `plate-gate` OK.
- **Builder fix (`scripts/build-work-page.mjs`):** Floss's sigla `B*` / `B**` and `(*?)` carry literal asterisks in 472 Latin markers; bare, `B* *dionisii*` mispaired the italics (and crossed spans inside an italic lemma, which stopped the build at 0000). `ital()` now turns sigla stars into U+2217 first.
- **About text** `data/work-about.json` "9180" (DRAFT prefix; sigla A, B/B*/B**, C; Barbet CCCM 31 note; links to 9181, E6 Ambigua, Mystica). **workStatus null, englishState null** on work 4156 (texts.length 1); not set.
- **Build:** build-lookup (collatinus-arm) + `build-site.mjs 9180`; RECENT prepended in build-landing. Page `/pl/122/expositiones-super-ierarchiam-caelestem-s-dionysii/`, cruces `/cruces/pl/122/expositiones-super-ierarchiam-caelestem-s-dionysii/`. `scan-raw-markers` 0. Polarity recorded (`--chunks 35 --sites 10`). `preflight` 13/13. `volumes.json` restored; no commit, no deploy.

## Coordinator: sigla stars (2026-12-08)
The builder had patched `ital()` in `build-work-page.mjs` to turn Floss's `B*`/`B**`/`(*?)` into ∗. Checked across the corpus: the pattern also matched bold closes after column refs (`**0689B**`) and italic closes in other works (Boethius *hoc esse A quod B*), so it would have changed other pages on their next rebuild. **Reverted.** Instead the stars were converted to U+2217 in 9180's OWN data, inside markers only: 934 chars across the Latin/English chunks, 901 rows of `data/plate-notes/9180.tsv` (so a re-chunk re-injects the same). The sigla table in 0000's body keeps its literal `B*`/`B**` (unpaired, renders fine). Rebuilt; lookup rebuilt; preflight 13/13.

## SHIPPED 2026-12-08 — 9180 ours, deployed dpl_BSz58oJFcQus746YSbZtrerwufEV (Wilson: "Approve the text. Mark as ours push deploy")
Open (not blocking): GLOSSARY "Open" conflicts (sacrificium/hostia, existimare/arbitrari, infimitas/humilitas, aestimamus 0012, concupiscere); 0229B *proprietatatem* ([d:]?); 0248B *inconversabiles* [cj:] vs his own form; 0184A missing *sicut* (crux).
