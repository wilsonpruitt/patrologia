# LETTER-SWEEP, E9 Book II (Periphyseon II, idno 90012, PL 122.523-620A)

Letter-level collation of `src/latin/90012/0000-0035` (34,125 tokens as the sweep counts them; 34,139 words by the chunker) against the plates, run 2026-12-23 (Sonnet readers), brief `data/briefs/E9-SWEEP-BRIEF.md` including its two added sections. Rows: `LETTER-SWEEP-II.tsv`; patches: `reports/SWEEP-PATCHES-II.json` (16, each `find` tested: occurs exactly once in the Book II slice of `sources/pl/tei/9177.xml`, which runs from `INCIPIT LIBER SECUNDUS` to the head of Book III; there is no `data/tei-patches/90012.json` yet); settle files `SETTLE-S06..S11.tsv`. Nothing in `src/`, `data/`, `scripts/` was touched. No commit, deploy or paid API; chunk-work not run.

## The base: Lyon
The base is Google Lyon `LN69JIR37F8C` (`PA<odd col>`), the earlier state of the plates, which the TEI follows. Archive scan, Michigan `AXTYAAAAMAAJ` and Princeton `YkVOAAAAYAAJ` are the later state. Every flagged word was read FIRST on Lyon. A difference is `P` only where Lyon differs from the file, or where Lyon = file, the file does not construe and the later state does (said in the note). Where Lyon = file and it construes and the later state differs: `state`, no patch. Pages: all 49 leaves (523-619) fetched on Lyon, Michigan and Princeton (one request at a time, 2.5-3 s pause, plain browser UA, nothing about the project); archive leaves n300-n347 except n339 (47; 601/602 and 613/614 are missing from the scan and rest on Google, Lyon first). Corners read at n300, n338, n340, n341, n345, n347: all as PAGE-MAP.

## Method as run
1. **Machine tier.** Each column cropped (body above the VARIAE LECTIONES rule) and OCR'd: archive 4 Tesseract variants + 2 Apple Vision + the archive's own `_djvu.txt`; Princeton, Michigan and **Lyon** (4x enlarged) each 3 Tesseract + 2 Vision passes; Lyon got a further 9 passes (3x, 5x, 6x, sharpened, binarised, Vision). Tokens aligned to each stream (letters and `. , ; : ? ! ( )`, speaker marks as a class); `--` split into two words. A word is machine-confirmed only if some pass reproduced it. **Lyon confirmed 32,818 of 34,125 (96.2%)**; any pass 33,813. **Flagged 1,578**: 995 not reproduced by any Lyon pass (though reproduced by a later-state pass), 171 by no pass, 141 Greek (all Greek is flagged), 270 recall, 1 with `!`. Not compared by design: I/l, u/v, ae, Greek accents, quotation marks, raised keys.
2. **Plate tier, round 1** (Lyon only): 131 composites of 740 strips, 9 Sonnet readers R01-R09 (3 at a time), every flagged word one row, every printed line of the strip read, any other difference reported. All 1,578 flagged ids have a row (checked by script).
3. **Round 2** (Lyon + archive + Michigan side by side, one word per item, 3 readers Q1-Q3): every word where Lyon was not `=`, unreadable, not pictured, or the reader wrote `tei-odd` (278 items, incl. 13 unflagged differences the first readers volunteered and 4 speaker-mark candidates). **I then looked at about 40 of those spots myself** (the sense-changing ones, the Greek, every punctuation mark that differs, the 12 not pictured).
4. **Recall pass.** Machine-confirmed words not in a strip, checked against `~/latin-lm/data/wordfreq.pkl` with 9177's own occurrences subtracted (rare = at most 2; 3+ letters; not Greek, Roman numerals or capitalised names mid-sentence): **270 words, read on Lyon: 268 ok, 1 B (*Ideoque*, d broken), 1 L; 0 P.**
5. **Speaker marks.** The machine tier compared every MAG./DISC. as a class and flagged every irregular one; an extra OCR mark in a place where the TEI has none was searched for separately over all passes (5 candidates after dropping the Book I/III text on leaves 523 and 619; 4 looked at in three copies, 0 extra; the fifth, 607.5, is DISC. as the TEI). A missing, extra or swapped mark: **0 found**. DISC. twice running at 0552C and 0554C: not touched (known).
6. **My spot check of the unflagged text:** 6 windows of about 36 words each, random leaves (599, 589, 535, 597, 553, 529), read on Lyon against the TEI: 0 differences missed (about 36 lines, 0.5% of the Book, so small; the recall pass stands in for wider sampling).

## Totals (rows in `LETTER-SWEEP-II.tsv`: 1,606 = 1,578 flagged + 28 volunteered/other)
| verdict | rows | note |
|---|---|---|
| **P** patch | 16 | all in the JSON; 8 change a word or more, see below |
| **B** plate's own broken type, TEI has the intended form | 36 | no patch. incl. `diver-/humanus` and the `34.`/`54.` section number |
| **D** copies disagree, TEI stands | 23 | mostly one point or comma on Lyon that archive and Michigan lack |
| **?** cannot tell | 48 | worn or blotted on ALL copies (word construes in the TEI); 10 are tiny Greek |
| **state** Lyon = file, later state differs, no patch | 1 | `Ratiocinationis.` (Michigan no stop) |
| **L** Lyon blurred or not pictured, the later state reads the TEI form | 98 | word level only; NOT counted as checked on Lyon; not in SETTLE |
| art. | 16 | chunker `(cont.)` heads and their section numbers (`20.`, `23.`, `28.`, `31.`) are in the chunks, not in the TEI and not on the plate |
| ok | 1,368 | Lyon prints the TEI form |
Recall: 270 rows (268 ok / 1 B / 1 L). SETTLE rows (`?`, `B`, `D`): S06 7, S07 17, S08 13, S09 21, S10 17, S11 32 = 107.

## Sense-changing P rows (all patched)
- **607.322** TEI *unum sumus, trinitatem in ejusdem* omits eight words printed in Lyon, archive and Michigan: *unum sumus, / **non aliter intelligeremus, nisi trium substantiarum** / trinitatem in ejusdem essentiae unitate subsistentem*. (Where the 0607D mark falls against the inserted line is unknown; left where it was.)
- **571.610** TEI *Tres universales **notus** animae sunt* — all three copies *motus* (m clear on the Lyon enlargement).
- **605.474** TEI *aliorum **effectum** infra se sequentium* — all three *effectuum*; **605.482** *asseres* — all three *assereres*.
- **609.789** TEI *ut mens nesciat seipsam **nosse*** — Lyon **posse** (descender of p clear), archive and Michigan *nosse*. The TEI follows the LATER state here; I patched to Lyon as the brief says, but *nosse* construes better: the editor should choose (as with *affirmat* in Book I).
- **603.710** TEI *nutrius?* — all three *nutritus?*; **545.339** TEI *suls* — all *suis*; **529.44** *abosolute* — *absolute*; **567.279** *corum* — *eorum*; **533.584** *gravilate* — *gravitate* (Lyon prints *gravilate* = file, a non-word from a t without crossbar; archive and Michigan *gravitate*: second criterion).
- **551.390** TEI *nosse velimutrum* (two words joined at the line end) — Lyon and Michigan *velim / utrum*; patch *velim, utrum* (the mark is a comma on Michigan, a blot on Lyon).
- **553.181** *quae-circa* — no hyphen in any copy; **569.241** *Τήρια,* — tiny lowercase *τήρια,* in all three; **579.736** *in* — capital *In* after the semicolon; **565.51** *est,* — no comma after *est* (the comma follows *essentiam*); **553.590** head `20.` — printed `20`, no stop.

## B rows worth seeing (not patched)
- **527.744** TEI *diverhumanus* is exactly what the plate prints: *diver-* ends a line, *humanus* begins the next, in all three copies. A word or words are missing before the plate (*diversas ... species?*): a crux for the stint, not a typo of ours.
- **611.771** section number: Lyon prints `54.` (flat-topped 5), archive `34.`; the sequence is 33, 34, 35, so Lyon has a misprint the later state corrected. TEI `34.` stands (`B`).
- **611.178** Lyon *me-/psum* (i missing at the break), later *me-/ipsum*; TEI *meipsum* stands. **543.210** all three print a mid-height point for the space in *quicquid jam*. **615.203** all three print *infecundum* closed up (TEI *in fecundum*). **527.395** *nop* for *non* (all three). Broken sorts as in Book I: *nibil*, *baec*, *suat* (n shut), *Nune*, *candemque*, *so* (for se), *linem*, *isie*, *iudagationem*, *incoguitum*, *a!yssum*, *praece·lens*, *vi·lelicet*, *val·le*, *san^torum*, *I·leoque*, *ang·licas*, *exolanationem* (p as o).

## What the method cannot see
- **Lyon is 575 px wide.** 98 rows (`L`) rest on the later state at word level because Lyon was blurred (d, m, t, u reduced to dots on many pages: 609, 611, 613, 615 worst) or not pictured: for twelve of them the word is split across a column break and its second half sits at the top of the next column, which the Lyon crop did not reach (*ob-/tinent*, *ar-/bitror* at 535, 541, 571, and so on; the first half was read on Lyon). They are not verified on Lyon.
- **State differences are not a complete catalogue.** A word is flagged only if no OCR pass reproduced it; where Lyon and the later state differ in a letter that a pass still read as the TEI form, nothing flagged it. Book I's 21 state differences were found by the same method; Book II turned up far fewer (1 `state` row), so the TEI follows Lyon even more than there, but I cannot prove no later-state-only reading is left among the 32,818 Lyon-confirmed words.
- A real word replaced by another real word that every pass reproduces (nec/non). I/l, u/v, ae, quotation marks, Greek accents and breathings, raised keys: not compared. Tiny Greek italic (141 words, 10 `?`): letter-level doubt on Lyon.
- Punctuation on Lyon: a comma, a stop and a speck are close at this size; where Lyon alone shows a mark the later copies lack, I filed `D` (23), never `P`.
- Leaves 523 and 619 hold Book I's end and Book III's start; only the Book II lines were checked (523: 175 tokens, 619: 58).
- Readers: 9 + 3 Sonnet readers, 3 at a time. Round 1 readers took 2.5-4.5 minutes for 15 batches each, with 30-85 tool calls; they reported no difference in about 85% of rows and my spot check found no miss.

## Odd about the plate
- Lyon vs the later state: the same plates; here the later state mostly mends broken sorts (*gravitate*, *meipsum*, the `34.` number) and Lyon's punctuation is cleaner than its letters.
- Sections `20.`, `23.`, `28.`, `31.` etc. begin with a printed number, but the section numbers that the chunker repeats as `(cont.)` heads are not in the plate.
- Printed *Ratiocinationis.* breaks as *Ratiocinatio-/nis.*; the VARIAE LECTIONES rule sits close under the last body line on 535, 541, 571 (words cross it into the next column).

## Cost
Sonnet readers (their own reported totals): round 1 R01-R09 1,377,246 tokens; round 2 Q1-Q3 655,119 tokens; **2,032,365 in all**. My own tokens not visible to me.
