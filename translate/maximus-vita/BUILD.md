# BUILD brief — Maximus *Vita* (R7), PG 90.67–110. Coordinator: Opus, 2026-12-07

**Model to copy: `translate/maximus-acta/BUILD.md` (read it all) and the R6 rebuild lessons in `translate/maximus-acta/BLIND-FIXES.md` items 5, 11, 15.** Same volume, same scan,
same scripts. Every shared-script change is GUARDED by work name, and other works stay byte-identical (rebuild nothing else except the *Acta* cruces page, item 6).
LOCAL only: do NOT deploy, push or commit.

## The work
1. **Pages 37–58** (p58 to line 23 «Ἀμήν.»), col(left) = 2·pdf − 7, Greek RIGHT on odd pdf pages, LEFT on even; Greek and Latin in parallel throughout (NO Latin-only chunks).
   Six chunks vi-001…vi-006 (`CHUNKS.tsv`), cards `vi-00N.en.md` (translated, swept, fixed). 42 sections Αʹ–ΜΒʹ = bold section numbers by sequence.
2. **Greek patches** (`verify/GREEK-PATCHES.tsv`, write it): the 20 kt-apply NOT FOUND (`verify/NOT-FOUND.txt`). 12 are p37/p39 words clipped or smeared on our copy: the image
   check read p37/p39 on the second copy (`raw/pg-alt/wilson-dl/090--content.pdf`, page = ours + 2; `IMAGE-CHECK.tsv` comments `alt2`): patch each to the verified reading.
   ⛔ **R6 build bug 2: never apply a reading containing «…» literally** (p0039.39, p0039.40): patch each word separately from what the plate/ALT2 shows; if a word was not
   verified, leave the scaffold word and list it. ⛔ The OCR-table rows the translators wrote but the image check did not verify (kinds stray/space/heading are fine): any
   that changes a LETTER must match a verdict or be left printed (R6 item 11 audit): list them. Built Greek must have **0 «…»**.
3. **M rows** (11, `verify/PRINT-ERRORS.tsv`): the Greek keeps Migne's form; cruces page lists them. **p0057.27 = press variant** (OURS ἀπάγομένους / ALT2 ἀπαγομένους): crux
   wording «press variant», no [sic:]. 18 `?` rows: the translator's reading displays.
4. **p0042.09–10: no brackets printed** — the built Greek must not carry «[» «]» there. Line-end «]» on pp. 42, 44, 46, 50, 54 = column rule: none in the built Greek.
   Printed brackets that stay: p0044.30 «[ὑποθάλποντα καὶ αὐτὸν]», p0046.35 ἀποβαλ[λ]όμενοι, p0050.24 «πίλοις [f πτίλοις]», p0054.24 προβαλ[λ]όμενοι.
5. **English, one move:** vi-006 n12 (at §40) carries the disciple Anastasius's death date (24 July) as well as Maximus's: move the disciple's sentence to a new note at §39
   («as his namesake has handed down» or the clause that mentions him), renumber, keep pairs exact.

## Apparatus
6. `notes/place.py` (written) → `notes/APPARATUS.json` (23 foot notes; p58 (a) belongs to the *Acta*, dropped). **Combefis's endnotes:** `notes/NOTAE-VITA.jsonl` (19 + the *Pro
   elogio* essay NV-20…) and `translate/maximus-acta/notes/NOTAE-ACTA.jsonl` (15): append each set to its work's `APP['unplaced']` in its `place.py` (guarded), and in
   `kt-to-site.py`'s unplaced rendering, for `series == 'notae'` print the lemma and `refersTo.where` instead of «marker illegible» (guarded so the *Opuscula* page is
   byte-identical — or, if the *Opuscula* notae records carry markers, check its built page is unchanged). Then rebuild the **Acta's cruces page too** (its text and
   alignment must not change: diff `site/pg/90/acta/index.html` before/after = identical; only `site/cruces/pg/90/acta/` changes). Heading on both cruces pages: «Combefis's
   notes (Latin as printed, with a working translation)».
7. `data/plate-reads.json`: every page 37–58 (all read in the image check + apparatus), and pp. 114–123 for the notes.

## Registry and page
8. `data/pg-works.json`: key `maximus-confessor-vita`, slug `vita`, volume 90, citRange «PG 90, 67–110», title = Migne's («Εἰς τὸν βίον καὶ τὴν ἄθλησιν …» / the Latin
   *In vitam ac certamen …* as the registry's title field takes it), **titleEn «On the Life and Contest of Our Venerable Father and Confessor Maximus»**; **no author on the
   page** — follow the precedent of an anonymous work in the registry for the author/byline fields (find one; say which); authorNote may say the Life is anonymous and is
   Maximus's (recension 3, BHG 1234). `translationStatus: "exists"`, note: Pauline Allen and Bronwen Neil, *The Life of Maximus the Confessor, Recension 3* (2003). NO
   `englishState` (Wilson's OK). Status «TRANSLATED 2026-12-07 … LOCAL BUILD, not shipped». ktRecord `translate/maximus-vita/`.
9. DRAFT About (`data/work-about.json` `pg:maximus-confessor-vita`, prefix «DRAFT (Wilson to read).», 2–4 sentences in the *Acta* About's register) and DRAFT RECENT line
   (`scripts/build-landing.mjs`, the same DRAFT comment form as R6 had). Badge: «New» (english-prior row 941).

## Chain and checks
10. Chain as the *Acta* (CONF `maximus-vita`, prefix `vi`, `showen` True; NO latin_acta/letterchunks): place → kt-to-site → mark-sentences → `WIDE_PARA=1` align-sentences →
    verify-english-pg → plate-gate → build-work-page-pg → index-work-pg → build-site → build-lookup-grc. `data/volumes.json`: restore if a builder rewrites it (R6 did).
11. Checks: «…» 0 in the built Greek; `scan-raw-markers` clean; plate-gate 0 markers; `node scripts/preflight.mjs` → 11/12 expected (polarity owed: the blind read comes next).
12. Read the built page `site/pg/90/vita/`: title, §1 opening, p37/p39 sections, §§41–42 «thou», the notes. Report: every step, deviations, counts (chunks, cruces, placed
    notes, patches, alignment %, preflight), the item-2 lists, and what you could not do.
