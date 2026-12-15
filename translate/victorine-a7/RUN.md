# RUN — Victorine queue A7: Adam of St Victor, *Sequentiae* (11514, PL 196.1423A–1534A) + *Epitaphium* (11328, PL 185.569)
Opened 2026-12-15 (Opus coordinator). Wilson: "Opus go" on the pilot's estimate **≈ 7–9.5M** (verse + introductions +
Clichtove's foot commentary, recovered and translated). Rules: `translation-style.md` LV1–LV11 + **LS1–LS12**; anchor
`ANCHOR.en.md`; glossary `GLOSSARY.md`; scope `PILOT.md`. Pipeline: `translation-runbook.md`; precedent
`translate/victorine-a/RUN.md` (its rulings R1–R5 apply here unchanged). Badge "New English translation" (Wrangham 1881).

## Coordinator rulings (opening)
- **C1. The commentary is a plate-notes layer**, the 9185 Floss precedent: one row per *VERS.* note in
  `data/plate-notes/11514.tsv`, layer **`cl`** (Clichtove), injected at its lemma line by `inject-plate-notes.mjs`,
  with a translated `[nt:]` in the English (LS9). Not `[cn:]`, not `[fn:]`. The note's own column (where its text
  starts on the plate) is recorded in the TSV.
- **C2. Transcription is its own phase**, after setup and before the stints, so injection precedes `mark-sentences`
  (the injector refuses stamped chunks). Stints translate verse, introductions and the notes of their range in one
  pass, and read every page of their range at the plate (one visit, all layers).
- **C3. Nothing on one witness** (LS10). Setup finds the second copy before transcription starts.

## Log
- 2026-12-15: run opened; setup launched with `SETUP-BRIEF.md`.
- 2026-12-15: **setup DONE** (Sonnet, ≈1.2M): `SETUP.md`, `PAGE-CENSUS.tsv`, `PROSE-TABLE.tsv`, `CHUNKS.tsv` (18 chunks, 4 stints),
  `BUILDER-SPEC.md`, `PENDING-TEI-PATCHES.md`, `TRANSCRIPTION-PLAN.md` (8 agents × 7 pp). Commentary ≈30.5K words, ≈260 notes.
  Remaining burn ≈5.2M (4.2–6.8M); run total ≈6.4M, inside the 7–9.5M go.

## Coordinator rulings on setup (2026-12-15)
- **W1** copy order u0 → cur → ours, s262 reserve. Accepted.
- **W2 PL 196 is ONE printing in all three copies** (same breaks, same misprints). Tier A's R2 ("two printings") does not apply to
  A7, and LS10 is amended: a misprint in all copies is **Migne's type**. So the five pilot cases (*Penetra*, *pluvit*, *imtepuit*,
  *Jordana*, *Haec qui*) are plate text: patch the TEI to the plate (the Latin converges on the plate, locked rule of 2026-09-04),
  and the English carries the marker R5 gives: `[sic:]` for a non-word or a word with no grammatical slot (all five, on present
  evidence), `[cj:]` for a real word that misleads. Each only after the 600 dpi read on two copies (plate gate). The ANCHOR's notes
  saying "TEI followed, crux only" are superseded by this ruling.
- **W3** the work ends 1534A (p787); Joscelinus is not ours. Accepted.
- **W5** the *Epitaphium* stands on one witness: no `[sic:]`/`[var:]` on it; the About says so. Accepted.
- **S1/S2** transcribers also return per-page verse structure (`stanzas.tsv`: each verse line's printed indent level and marginal
  numeral). Accepted; it replaces setup's unfinished stanza count.
- **C1a** keys `<prose>:<VERS. key as printed>` (`XVII:57`; ranges `XXIX:12-13`). **C1b** layer `cl`. **C1c** `XIII:end`. Accepted.
- **C2** indent levels: as many as the plate shows (stanzas.tsv decides; expected 2). **C3** marginal numerals shown once, on the
  Latin row; the English rows align to it.
- **P1** banner = one `<head type="book-title">` (ADAMI A SANCTO VICTORE SEQUENTIAE) + the source line as its own line under it.
  **P2** *Halelu ia* carried as printed in the Latin; English "Alleluia" (LS4). **P3** plate beats TEI `n=` (LS11: slips carried as printed).
- **G1** *clarus* "bright" in both works; in the *Epitaphium* *Clarae Valles* is "the Bright Valleys" with one crux note that it is
  Clairvaux. **merces** recompense, **praemium** reward, **praeconium** proclamation: accepted.
- **K1** chunks 7–8 under 600 words: accepted.
- **T1 Opus agents**, not the API: Wilson's go was on agents, and API spend needs his own OK on a low balance.

- 2026-12-15: transcription round 1 (T1–T3) launched with `TRANSCRIPTION-BRIEF.md`.
- 2026-12-15: **T3 DONE** (pp 746–752, VIII–XIII): 33 notes, 3,906 words, 0 OPEN; 19 plate-vs-TEI items; XII needs 16 `indent2`
  lines, the other proses one level. *Jordana* and *Haec qui* read at 600 dpi on all three copies (W2: Migne's type).
  Rulings: **T3-1** XI:29 *e-|Filius* (sense *et*): carried as printed `e- Filius`; the stint renders "and" with `[sic: *e-*]` (R5,
  non-word). **T3-2** XI:16 *pœnitentia* (sense *potentia*): carried as printed; the stint fires `[cj: *pœnitentia*; read
  *potentia*, "power"]` (R5: a real word that misleads). **T3-3** a key slip anchors at its LEMMA's line (XII:35 → line 33);
  the key is carried as printed and the crux says so. **T3-4** indents in the Latin follow the plate (IX 2 indented as printed);
  the LS1 stanza unit follows the plate's stanza starts as Clichtove counts them, and a stray indent is a crux, not a stanza.
  T4 launched.
- 2026-12-15: **T2 DONE** (pp 739–745, IV–VIII): 36 notes, ≈4,438 words, 1 OPEN (VIII:53 *sanctific…t*, a/e). 19 plate-vs-TEI items
  + 9 punctuation/case: 4 TEI errors (V intro *graviter*, VI 11 *meriti*, VII 42 *deletur*, VIII 53 *Aquæ ditans*), 9 Migne
  misprints (*pachalem*, *Eam*, *faucidus*, *Dætis*, *Arædam*, *pcpulo*, *æstiva*, *tuo*, *multo*). Tails: IV:22 tail top of p739 is T1's;
  VIII:57 tail on p746 is T2's (T3 skipped it: consistent).
  Rulings: **T2-1** broken type common to all copies (one printing) is restored ONLY where the visible strokes admit one Latin word;
  each restoration listed in the row's remark; no English marker (it is damaged type, not a wrong sort). Where two completions remain
  (*sanctific…t*) the row keeps `…`, the note stays OPEN, and the stint renders by sense with a crux. **T2-2** a real word is never
  `[sic:]` (R5): *æstiva* gets `[cj: *æstiva*; read *festiva*, …]` only if the stint finds it misleads; if it construes, crux only.
  **T2-3** *tuo*/*multo* re-classed as Migne's misprints: accepted (the patch is the same). **T2-4** VII 1–2 flush: accepted.
  **T2-5 (all eight files)** `note_text` excludes the `VERS. N. —` key (it is `note_no`); the merge normalises French spacing
  (no space before `: ; ? !`) in note text only. Verse and introductions keep the TEI's spacing.
- 2026-12-15: **T1 DONE** (pp 732–738, I–IV): 38 notes, 3,871 words (+99 tail on p739), 0 OPEN. 7 Migne misprints (verse *Penetra*,
  *pluvit*, *Fondis*, *imtepuit*; intros *postrenis*, *modulantis*, *quodam*), 11 TEI departures (II intro *exultavit*, I intro
  *creberrima.*, 9 verse points). IV 9 *volubilis.* is the plate's: no patch (the ANCHOR's comma note is superseded). I 44: plate
  prints 45 there itself: carried. Rulings: **T1-1** = T3-3 (III:45 anchors at line 44). **T1-2** = T2-1 (*numerum*, *cæteros*
  restored, listed). **T1-3** *quodam*: patch TEI to plate; `[cj:]` only if it misleads (R5). **T1-4** *creberrima.* patched to the
  plate. **T1-5** drop the TEI's `n="20"` at I 20 (P3). **T1-6** all plate-vs-TEI patches go to the TEI at prep.
- 2026-12-15: **T4 DONE** (pp 753–759, XIII–XVII): 33 rows (32 keyed + XIII:end), 3,340 words, 0 OPEN. 17 TEI errors, 10 Migne
  misprints (*Varias*, *tecto*, *Andræ*, *ejudem*, *Ab summa*, *præcedens*, *consonatia*, *vicessimus*, *Præsidiis*, *Si*). Key slips:
  XVII:57 (= 67), XV:60-61 (lemma 61–62). XIII:70 missed by census/PROSE-TABLE. **s262 is a different printing (a reprint)**: it can
  confirm that a word exists, never Migne's type.
  Rulings: **T4-R1** XIII:70 *millium,* comma (cur), crux records u0's point. **T4-R2** s262 = reprint, reserve only, never a witness to
  Migne's type (W1 amended). Where cur and ours both clip (p757 left line starts), u0 alone stands for the TRANSCRIPTION, and **no
  `[sic:]`/`[cj:]` may rest on a u0-only letter** (R1). **T4-R3** marker class for each W2 case is the stint's, at its read, by R5;
  T4's table is advice. **T4-R4** XVII 50 `n="60"` as printed (P3, LS11). **T4-R5** one crux per prose where the plate's numerals
  run ahead and the keys follow them (XIV, V), not one per note. **T4-R6** prep adds XIII:70 to PAGE-CENSUS/PROSE-TABLE.
- 2026-12-15: **T5 DONE** (pp 760–766, XVII–XXII): 37 notes, 3,834 words, 0 OPEN; 29 plate-vs-TEI items (6 TEI errors, 11 misprints in
  our three copies). PROSE-TABLE misses XXII:1, XXII:19. **s262 is a CORRECTED printing and the TEI's copy-text appears to be it**
  (s262 prints *Germinans*, *Nec sic*, the TEI's points, where u0/cur/ours print *Germinaus*, *Nec si*).

## ⚑ RULING W2 WITHDRAWN → tier A's R2 applies to A7 (2026-12-15, after T4 + T5)
PL 196 is TWO printings after all: u0 = cur = ours (one printing, "the plate") and s262 (a corrected printing, the TEI's source).
So, exactly as tier A's R2 (E11 by analogy):
- **Plate misprint, s262 = TEI correct** → a plate-only misprint: the TEI stands, **crux only, no `[sic:]`, no `[cj:]`, no patch**.
- **All four copies carry it (s262 too)** → Migne's type in both printings: patch the TEI to the plate, marker by R5.
- **Plate clean and construes, differs from TEI** → patch the TEI to the plate (the plate is the text, 2026-09-04), crux naming
  s262's reading where s262 sides with the TEI.
- So **every misprint candidate must be read in s262 too** (by the stint, at its plate read; s262's map is per page, T4 calibrated
  p830 = 1473/1474). s262 never witnesses a letter of the plate printing; it only decides which class a divergence is.
- The ANCHOR's original pilot notes ("TEI followed, crux only") are RIGHT for any misprint s262 corrects; LS10 reverts accordingly.
T5 rulings: **T5-1/2/3** by the above: marker only where s262 also carries it, then R5. **T5-4** indents follow the plate (T3-4).
**T5-5** fusions carried as printed in note text (`auctorpenultinam`); the English renders the words. **T5-6** p761 corner "148":
plate defect, recorded, no action.
- 2026-12-15: **T6 DONE** (pp 767–773, XXII–XXVI): 33 notes, 3,508 words, 0 OPEN; 14 TEI errors to patch; numerals exact; one indent level.
  Rulings (under R2): **T6-1** XXIII 84–85 swapped nouns, **T6-2** XXV 25 *humilis* dropped, XXVI intro *finati*: each is a plate-only
  misprint IF s262 = TEI (then TEI stands, crux only); if s262 carries it too, patch + R5 marker. The stint reads s262. **T6-3** XXIII:10
  anchors at line 10 (lemma *Itidem*, crux). **T6-4** *victute*, *iberatus* carried as printed (no visible strokes, T2-1); class by
  s262 as above. **T6-5** indents follow the plate (XXIII 1, XXV 1 get indents).
- 2026-12-15: **T7 DONE** (pp 774–780, XXVI–XXXI): 28 notes, 3,370 words, 0 OPEN; 14 TEI errors, 5 plate misprints (*Ecelesiæ*,
  *trangressores*, *Quam*, *Angelique*, and *paschalti* in XXXII's intro on p780); census XXX:43 is printed 45.
  Rulings: **T7-1** XXVI line 55 `n="35"` as printed (P3, LS11 slips carried). **T7-2** every misprint's class (crux-only vs marker)
  is decided by s262 under R2 (W2 withdrawn), at the stint's read; *Angelique*, *Quam* included. **T7-3** *paschalti* goes to the
  patch list under XXXII (T8 is told it is recorded). **T7-4** XXVIII:11 *facta* (sense *falsa*): real word; the stint fires `[cj:]`
  only if it misleads and s262 does not correct it, else crux. **T7-5** prep part 2 corrects census/PROSE-TABLE (XXX:45, XIII:70,
  XXII:1, XXII:19, IX:1, XII:35). **T7-6** XXXI head without final stop, as the plate.
- 2026-12-15: **PREP part 1 DONE** (Opus; `PREP-1.md`): layer `cl` in injector/verifier/builder/scan-raw-markers; `indent2`
  (`verseIndent2`), marginal numerals (`lineNumbers` → `verseNum`), `a7-merge-transcription.mjs`, `a7-stanza-patches.mjs`,
  `pl-verse-entries.json`. Regressions byte-identical (4,509 verse chunk runs, 210 verify runs, 278K segment lines, 4 rebuilt works;
  styles.css +5 rules). Merge T1–T6: 210 rows; placement 209/210 (VII:42 places after its TEI patch), 8 CHECK.
  Rulings: **P1-1** the `segment.mjs` edit (`cl` masked from sentence stamping) is RATIFIED (0 diffs over 278,431 lines). **P1-2**
  labels accepted: Latin "Vers. N. —", English "Verse N. —"/"Verses N-M. —", none on `:end`. **P1-3** patch order as proposed
  (text patches first, then stanza patches with `--base-patches`). **P1-4** `index-work`, `align-sentences`, `lemma-inventory` learn
  `cl` in part 2, before stamping/indexing. **P1-5** banner incipit quirk left (9185 parity). **P1-6** pre-existing 11613 drift
  (one chunk vs HEAD rechunk; pages lacking `shelves.js`) logged, not this run's.
- 2026-12-15: **T8 DONE** (pp 781–787, XXXII–XXXVI): 30 notes, 2,992 words, 0 OPEN. **Transcription COMPLETE: 8 agents, 268 rows
  (≈28.7K words), 0 OPEN.** T8 classed by R2 with s262 read: 12 plate-clean patches, 6 plate-only misprints (crux), 1 in all four
  copies (XXXVI 66 *Nestra*, patch + R5 marker). Census misses XXXIII:13.
  Rulings: **T8-1** XXXV intro eye-skip (plate omits *versus in eodem inter se conveniunt initio, ad*): TEI stands, crux: "The plate
  printing omits these words (an eye-skip); the corrected printing has them and so does our Latin; translated as there." **T8-2**
  *succurat* crux only. **T8-3** *terminatique*: patch to the plate only if it construes (R2), else TEI + crux: the stint decides at its
  read; XXXIV 44 missing point: crux only (a dropped sort in one printing); *ungentum* construes (medieval spelling): patch to the
  plate (R2). **T8-4** XXXV `n="30"` on line 29 (P3). **T8-5** XXXVI 72 indent added. **T8-6** XXXV's fourth lines `indent2`.
- 2026-12-15: prep part 2 launched (`PREP-BRIEF-2.md`).
- 2026-12-15: **PREP part 2 DONE** (Opus; `PREP-2.md`): 154 TEI patches (118 text + 36 stanza: 744 stanza `<p>` = plate in all 36
  prosae, 728 indent-1, 30 indent-2, 460 numerals); `data/plate-notes/11514.tsv` 268 rows ≈29.4K words, **268 placed, 0 skipped, 0
  CHECK**; 18 chunks 0000–0017 (S1 0000–0003, S2 0004–0008, S3 0009–0013, S4 0014–0017); stamps 2,423 ⟦p⟧ / 2,651 ⟦s⟧, 0 inside `[cl:]`;
  `MISPRINTS.tsv` 60 rows; `cl` taught to index-work/align-sentences/lemma-inventory (outputs byte-identical on 3 works); pl-verse +2,
  coverage 11514 `full`, 11328 `spot`; volumes.json md5 unchanged.
  Rulings: **P2-1** the XXXV stanza rule (flush after indent-2 starts a stanza) and `cl` masking in index-work are RATIFIED.
  **P2-2** 11328 patched by the coordinator (`data/tei-patches/11328.json`): plate head *S. BERNARDI EPITAPHIUM, / Auctore Adamo de
  Sancto-Victore.* and a **0568** anchor at line 1 (lines 1–6 are at the foot of col. 568 on the plate); rechunked (0568–0569, 2
  marks, 83 words conserved), restamped (10 ⟦p⟧), English frontmatter recopied; volumes.json md5 unchanged. ⚑ the work now starts at
  568, a column it shares with Baptista Mantuanus's *Carmen*: the resolver's chooser is checked at build. **P2-3** numerals: each stint
  checks every printed numeral of its range at its plate read (only T1's six were re-checked by prep).
- 2026-12-15: stints S1 (0000–0003 + 11328), S2 (0004–0008), S3 (0009–0013) launched, Opus, brief `data/briefs/VICA7-STINT-BRIEF.md`. S4 (0014–0017) follows.
- 2026-12-15: **S3 DONE** (0009–0013, XIX–XXVIII): 71 `[nt:]` = 71 `[cl:]`, verify clean on its chunks, 16 pages read (u0 + cur/ours, s262
  for class). 18 MISPRINTS rows classed (15 plate-only in verse/intros, 2 in notes, 1 both printings). Negations: no add/drop.
  Rulings: **N1 NO MARKER INSIDE AN `[nt:]`.** Every parser in the corpus reads markers flat (`[^\]]*`, 12 regexes in 10 scripts); a
  nested `[var:]`/`[sic:]`/`[cj:]` cuts the note at its first `]` and spills it into the text, and verify cannot see it. So a
  divergence or misprint inside Clichtove's note is: translated (by sense where R5 would fire), and recorded in the cruces `## NOTES`
  / `## VULGATE` with its plate evidence (the cruces page is public). The ~9 nested in S1/S2 chunks are converted at harmonise; S1/S2
  told mid-run; S4's brief amended. (Nesting support is a corpus-wide parser change: not this run.) **S3-2** prep's XIX 21 *virorum*
  and XX 31 *sacramento* patches are REVERTED at integration (plate-only misprints, s262 = TEI). **S3-5** Clichtove's locators stay
  as printed (*Psal. LXXXIV*), like Migne's `[n:]`; a wrong locator is a crux; the ANCHOR's anglicized forms are conformed at harmonise.
- 2026-12-15: **S2 DONE** (0004–0008, X–XVIII): 69 `[nt:]` = 69 `[cl:]`, verify clean (0004 warns ratio 1.69, one `?`). N1 applied (6
  nested markers removed → cruces). Markers standing: `[sic: *Varias*]` XIII 49, `[cj: *ex animis*…]` XVII intro, `[sic: *emitum*]`
  XVIII 54 (all in both printings). Rulings: **S2-1** revert prep patches X 17 *Te*, XVIII 2 *Triumphante*, XVIII 32 *Causas*
  (plate-only, s262 = TEI); XIII 34 *Huc*: kept as the plate only if it construes (R2), the harmoniser judges and cruxes. **S2-2**
  XVII:57 key stays as printed (C1a; the plate printing prints 57, s262 67): crux, no TSV change. **S2-3** *asylum* "sanctuary",
  *refugium* "refuge", *tutela* "safeguard" (glossary row changed; harmoniser conforms). **S2-4** cross-stint terms (*Dominus virtutum*,
  *pius/pietas*) settled at harmonise against all four TERMS lists.
- 2026-12-15: **S1 DONE** (0000–0003, I–IX, + 11328): 79 `[nt:]` = 79 `[cl:]`; 0000, 0002, 11328 verify OK; 0001/0003 each clear once
  its patch lands (III 31 *Fondis*, VIII 19 *aestiva*). Markers: `[sic: *unusquisquam*]` I intro, `[cj: *laeta*…]` III intro,
  `[sic: *Fondis*]` III 31, `[cj: *virgo*…]` III 39, `[cj: *aestiva*…]` VIII 19 (s262 *estiva*: neither printing has *f*). N1 applied
  (3 removed from 0000).
  Rulings: **S1-1** an eye-skip inside a note (II:34, VI:33; S2's XV:58): the `[cl:]` row stays the plate as printed; the English
  translates s262's full words and the crux names them (a negation they bring is explained there). **S1-2** VIII:53 *sanctificat* (s262):
  accepted, crux. **S1-3** revert T1-4 *creberrima.* (s262 corrects; plate-only). Prep's *Fide duo*, *liquore.* stand. **S1-4**
  *Clarae Valles* "the Bright Valleys" in the verse, "Clairvaux" in the prose note: accepted (G1).
- 2026-12-15: **S4 DONE** (0014–0017, XXIX–XXXVI): 49 `[nt:]` = 49 `[cl:]`, verify clean; marker `[sic: *Nestra*]` XXXVI 66; 11 MISPRINTS
  rows classed (+ XXIX intro *ad* omission, class 1); patches B1 XXX 63 *vivi.*, B2 XXXV 19 *etiam.*; 5 note markers held (N1).
  **ALL FOUR STINTS DONE: 268 `[nt:]` = 268 `[cl:]`.** Verify fails only on 0001/0003, which clear with S1's patches.
  ⚑ S4's "both printings" for XXXIII:9 *videndi* and XXXIII:46 *Setbim* rests on s262's OCR line: in notes no marker fires anyway
  (N1), so the crux says "s262 by its OCR text only" unless a blind reader zooms it.
- 2026-12-15: `TERMS-RULING.md` written; harmonisers H1 (0000–0008 + 11328) and H2 (0009–0017) launched, Opus, `HARMONISE-BRIEF.md`.
- 2026-12-15: **H2 DONE** (0009–0017): 74 changes; verify clean in range; sweep of 1,221 verse rows, all intros, 120 notes; negations
  none added/dropped; N1 clean; notes ≥1.20× their Latin. Rulings: **H2-1** *virtus* "virtue" throughout (verse, notes, Scripture
  quoted), *potentia* alone "power", *Dominus virtutum* "Lord of hosts": accepted; H1 told to match. **H2-2** Job 7:1 *militia* "warfare"
  (a Scripture quotation; the two-sense rule is for Adam's verse). **H2-3** *tormentum* torment, *cruciari* be tormented, *torqueo*
  family torture/torturer: accepted. **H2-4** *clarissimus vir* as an honorific is "most illustrious" (G1 is the poems' light-word,
  not a title): revert that one. **H2-5** *gaudia* "joys" as the ANCHOR (English bears the plural): accepted.
- 2026-12-15: **H1 DONE** (0000–0008 + 11328): 112 rows / 129 replacements (46 point fixes, terms, names, locators, Pattern 17);
  structure, N1, LS9, « » all clean; negations none added/dropped. 11328 unchanged.
  Rulings: **H1-1** strict LS5 over the ANCHOR's vocative/appositive commas: accepted; the chunks supersede the ANCHOR's rows (header
  note added to ANCHOR.en.md). **H1-2** *potestates* "powers" (spirits) and idioms keep "power": accepted. **H1-3** *clarus/clare* in
  Clichtove's sense of exposition is "clear(ly)": accepted (G1 is the poems' light-word). **H1-4** Scripture quotations keep received
  adjectives for *potens*/*fortis*: accepted. **H1-5** *impetus* "onset" (VII:24), so *vis* alone is "force": integration applies it.
  **H1-6** " " around an unmarked antiphon (X:40) is ours: allowed (Pattern 6). **H1-7** *imperium* "command" where it is an order:
  accepted. **S2-1 settled: *Huc* does not construe → revert to *Hic*.** Six line-end full stops (III 6, 15, 28, 40; IV 13; V 51)
  owe cruces (integration).
- 2026-12-15: integration launched (`INTEGRATION-BRIEF.md`).
- 2026-12-15: **INTEGRATION DONE** (Sonnet; `INTEGRATION.md`): 7 patches in (*Fondis*, *aestiva*, XIX 44, XX 47 *lecytus*, XX 70, XXX 63, XXXV 19),
  7 reverted to the TEI (*creberrima,*, X 17 *Tu*, XIII 34 *Hic*, XVIII 2 *Triumphale*, XVIII 32 *Causa*, XIX 21, XX 31), all hand-applied to
  stamped chunks; 154 rows, every find unique. plate-reads +59 (11514) +2 (11328) by insertion. Gates: verify OK ×2, plate-gate OK ×2
  (11514: 5 markers on 59 reads), align 2,422/2,423 (100.0%) and 10/10. patch-audit's 37 "failures" are col labels of the stanza and
  banner rows (unresolvable labels such as "1529 (prosa XXXV)"): cosmetic, predate integration, fixed before ship if preflight reads it.
  Coordinator: H2-4 was already applied (0015 reads "most illustrious man"); XXVI:25 *victute* note → "virtue and help" (+ cruces-S3);
  VIII:53 row keeps the plate's `…` (S1-2 crux).
- 2026-12-15: **BLIND READS DONE** (A, B, C, Opus, full work each, three orders). Serious: XXIV 31–33 negation scope under *nescit*
  (B, C); V:25 pleonastic *ne* doubled (A, B); VI:1 *quam Sabbatum … sequitur* subject/object reversed (A); XXVI 157 infinitives hung on
  the wrong verb (B); XXII 67–68 agency (C); XXVI:29 *Deum suum* = their (false) god (C); XVII 37–38 referent (C); *dignos … munere*,
  *luctum*, *fomentum*, *praematura* (A, C split). Silent repairs in notes: all logged (N1). Fixers F1 (0000–0008 + 11328) and F2
  (0009–0017) launched, `BLIND-FIXES-BRIEF.md`.
  ⚑ For Wilson after ship: N1 means a corrected misprint INSIDE a Clichtove note shows no marker on the page (the evidence is on the
  cruces page). Showing it needs nested-marker support in ~12 corpus-wide parsers: a separate, small engineering job.
- 2026-12-15: **F1 DONE** (0000–0008 + 11328): FIXED 11 (VI:1 subject/object; V:25 pleonastic *ne*; IX 39–40 "of the gift"; XVII 37–38;
  XVIII 38 agency; III 10 *luctum*; XII 35; …), REJECTED 7, LOGGED 16. s262 read: II:34 *nullæ*, XV:58 *non tamen* — both English
  negations stand. 0002 negations 14→13 (the ruled V:25 *ne*). Coordinator: dropped the doubled ⟦s1⟧ at 0005 ⟦p16⟧ (the Latin has one);
  *pigmentum* "spice" in both 0008 and 0012 (F2 told); XII 35 "she being one" accepted.
- 2026-12-15: **F2 DONE** (0009–0017): FIXED 17 (XXIV 31–33 scope under *nescit*; XXVI 15–16; XXII 67–68 *Christus* subject; XXVI:29
  "their god"; XXXVI 69–70; 15 glosses of ours after classical verse removed), REJECTED 7 (*aetate praematura* "past its time" stands:
  Clichtove reads old age; crux), LOGGED 31. New cruces XXIV:15 *id* (plate-only), XXXIV intro *Laudamus* (both). Negations equal; three
  chunks −1 each = a gloss of ours removed. Rulings: **F2-1** glosses on Adam's variant readings and on words discussed as words STAY
  (the note's argument needs them; the rule was about verse quotations). **F2-2** XXV:15 *aromata, pigmenta* → "aromatics, spices"
  (coordinator, to match *pigmentum* "spice"). F1+F2 reads (7) merged into plate-reads.json by insertion (98 lines, 0 deletions); gate OK.
- 2026-12-15: **BUILD DONE** (Sonnet; `BUILD.md`): preflight 13/13, volumes md5 held; 253 = 253 anchors; 268 Clichtove notes labelled
  (267 + `XIII:end`); badges "New English translation". DRAFT About ×2, bio ×1 (Adam). Coordinator corrected two About claims: the notes
  are keyed to verses = stanzas, not lines; the epitaph's day is "at the martyrdom of Magnus" (as the English renders it, not an
  inferred date). Resolver: /pl/185/568 has no chooser because 11345 (Baptista Mantuanus, 567B–568C) is not built, so 568A–C lands on the
  epitaph: open note, harmless until 11345 ships. **A7 awaits Wilson: read About/bio, strip DRAFT, rebuild, then one deploy (OK), push
  (OK), englishState ours ×2 (OK).**
