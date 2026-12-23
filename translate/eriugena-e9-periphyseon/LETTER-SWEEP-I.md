# LETTER-SWEEP, E9 Book I (Periphyseon I, idno 90011, PL 122.439–524B)

Letter-level collation of `src/latin/90011/0000–0030.md` (30,899 words) against the plate. Run 2026-12-23 (Sonnet), method of `../eriugena-e7-praedestinatione/LETTER-SWEEP.md` as adapted in `data/briefs/E9-SWEEP-BRIEF.md`. Detail rows: `LETTER-SWEEP-I.tsv` (every flagged word with its verdict, plus every extra difference found). Patches: `reports/SWEEP-PATCHES-I.json` (30 entries, all tested: each `find` occurs exactly once in the Book's slice of `sources/pl/tei/9177.xml`, also after the 4 patches already in `data/tei-patches/90011.json` are applied). Nothing in `src/`, `data/`, `scripts/` was touched. No commit, deploy or paid API.

## Title block (leaf n256, cols 439/440, below the rule)
Read at the plate (archive n256 at full resolution, enlarged; Google PA439 agrees). Five lines, centred, black type, no full stop at the end:

    JOANNIS SCOTI
    ΠΕΡΙ ΦΥΣΕΩΣ ΜΕΡΙΣΜΟΥ
    ID EST
    DE DIVISIONE NATURAE
    LIBRI QUINQUE

Greek in capitals, without accents or breathings. The placeholder in the existing first patch of `90011.json` reads the same words but ends `QUINQUE.` with a full stop the plate does not print. **Patch 1 of `SWEEP-PATCHES-I.json` has the same `find` as that first existing patch: use its `replace` instead of the placeholder** (it keeps `<pb n="0439"/>`). Below it stands the sigla table (A–F, set with dotted leaders; compared word by word, 0 differences) and the MONITUM AD LECTOREM. The top three lines of the leaf are the end of 9179 (excluded).
The second title on leaf n257 (`ΠΕΡΙ ΦΥΣΕΩΣ ΜΕΡΙΣΜΟΥ / ID EST / DE DIVISIONE NATURAE. / LIBER PRIMUS¹`) agrees with the TEI head.

## Totals (rows in the TSV)
| verdict | rows | note |
|---|---|---|
| **P** patch | 30 rows → 29 patches (+ the title patch) | 471.541 and 471-11 are one place |
| **B** plate's own broken or misprinted type, TEI has the intended form (no patch) | 34 rows (33 places; 441.401 = 441.r4) | |
| **D** copies disagree, TEI stands | 7 | 4 are specks in the archive copy only (439.r2–r4, 441.r6, r7); 445-08 *seipsa,/.*; 495-17 *inconcusse/ineoncusse* |
| **?** cannot tell | 170 | 64 worn or blotted on both copies; 41 one blurry copy only; 40 the word was not in the picture on any reader pass; 25 clipped on the archive copy, second copy (Michigan) reads the TEI form, letters not claimed |
| ok (checked, agrees) | 1,141 flagged words read | + about 29,300 machine-confirmed words |
| recall pass | 268 rare words read at the plate: 259 ok, 8 ?, 1 B (*Iguea*); **0 P** | |

Speaker marks: all 368 MAG./DISC. in the Book were put through the machine tier (fuzzy match of the small capitals against the plate OCR; a missing, extra or swapped mark would have been flagged), and every flagged one and the 16 on the two Google-only pages were read: **0 differences**. The irregular marks (M. at 0494A, 0512B; D. at 0494A) were read at the plate and stand as the TEI has them.

## Sense-changing P rows (quote; all patched)
- 445.522 TEI *quod ipse est, affirma esse* — plate *affirmat esse*.
- 443.532 TEI *ipse vero in suprema sursum negatione terminatur* — plate *supra sursum*.
- 447.76 TEI *exuberant* — plate *exuperant* (also in the setup's TEXT-CHECK).
- 487.310 TEI *propinquis* — plate *propinquius*.
- 491.527 TEI *clementa* — plate *elementa*; 501.733 TEI *notura* — plate *natura*; 445.543 TEI *autoritatis* — plate *auctoritatis*; 461.144 *tranferre* — *transferre*.
- 463.582 *ceteraque* — *ceteraeque*; 449.383 *Quodcunque* — *Quodcumque*; 471.140 *solummodo* — *solum modo*; 441.r2 *Anglus cum Scoto* — plate **Angelus** (setup E11 noted the TEI form construes; the plate reads Angelus).
- 471.541/471-11: TEI *vocatur, et numeros* — plate *vocatur. numeros* (no *et*; a raised key stands there; whether *numeros* is capitalised was not decidable).
- Punctuation: 459.442 TEI *est;* — plate *est :*; 461.523 *arbitror,* — *arbitror.*; 471.559 *colligat;* — *colligat,*; 439.r1 no full stop after *ferunt*; 479.r1 a full stop after *movet* (cols 479/480, Google only: punctuation claim, no letter); no comma after *his* (445.114), *ita* (449.495), *amati* (467.214), *idipsum* (495.136), *quae* (507.696); no point after *comprehensum* (481.340); extra comma after *virtutem* (489.540); *disputat,,* single (489.412); capital/lower case: *Sanctum* 455.307 (plate *sanctum*), *Θέω* 459.412 (plate *θέω*).
- Greek: 485.577 *ἐνέργειαν que* printed joined (*ἐνέργειανque*), optional patch.

B rows worth seeing: 449.244 plate *hubitante* (TEI *habitante*), 441.r1 plate *borum* for *horum*, 443.578 and 517.185 *nibil* for *nihil*, 517-06 *barmonia*, 481.89 *aetberis* and 485.709 *coadbaereant* are `?` (h or b, closed counter, undecided). Two places where the plate prints two words closed up (*sivenesciant* 505.70, *naturadiligenti* 477.372) are B.

## Method as run (differences from E7)
1. **Machine tier.** Each column cropped from the archive leaf (body only, above the VARIAE LECTIONES heading, found by OCR of the heading) and read by 6 Tesseract (`lat`) variants (native, 0.85x, 0.7x, 0.5x, binarised, sharpened 1.3x) and 2 Apple Vision passes; plus 8 Tesseract/Vision passes on the 4x-enlarged Google Princeton copy (`YkVOAAAAYAAJ`); plus the archive's own `_djvu.txt` OCR text (window-aligned). TEI words aligned to each stream with a sequence matcher (hyphen-broken lines joined; note keys and band letters stripped); a word is confirmed only when some pass reproduces it in its place, letters and `. , ; : ? ! ( )` included. Speaker marks matched as a class. Not compared at this tier: quotation marks/guillemets, `!` (always flagged), I/l, u/v, ae, Greek accents. Result: 1,028 words unconfirmed, 208 Greek, 2 with `!`, 5 irregular speaker marks, 66 sigla-table words (read in full), 268 recall words: 1,298 flagged plus the table.
2. **Plate tier.** Every flagged word read at the plate with its whole line(s) (518 strips, stacked in 162 labelled composites, 8 Sonnet readers, 3 at a time, separate contexts) against the Google copy for right edges. Because both the archive scan **and the Princeton copy are clipped at the right edge of right-hand columns** (the last 1–5 letters), a **second independent Google copy, University of Michigan `AXTYAAAAMAAJ` (clean to the edge, same `PA<odd col>` map), was fetched for all 43 pages** and used in a second round: 198 + 106 + 29 unresolved or doubtful rows (every `?`, `P`, `D`, `B` of round 1) were re-read with archive + Michigan crops. Leaves 439 and 441 (full-width Monitum, blotted left edge on 441) were then **read in full, every word**, against the archive and Michigan; the two Google-only leaves (473/479) were read in full on Michigan and Princeton.
3. **Recall pass.** All machine-confirmed words not already in a strip were checked against `~/latin-lm/data/wordfreq.pkl` (forms folded, **all of 9177's own occurrences subtracted**); rare (≤2), ≥3 letters, not Greek, not Roman numerals/capitalised names mid-sentence: 268 words, read at the plate: 0 differences of the TEI-vs-plate kind, 1 plate misprint.
4. **My spot check.** I read 1 composite (3 strips, ~13 lines) among the unflagged lines (B070): 0 missed. I re-read the Michigan image for 7 first-round P rows whose second witness had been skipped: 6 stand; 443.436 (period after *negatio*) moved to `?`. I looked at 469.752 (οὐσίας/οὐσία;) at 2x: the final glyph is `;`-like; moved to `?`. The sample is small (about 1% of the plate lines); the recall pass stands in for wider random sampling.

## What the method cannot see
- **A real word replaced by another real word that every OCR pass reproduces** (nec/non, cum/eum), unless it also sat in a flagged strip.
- **Letters inside the 25 "second copy agrees" `?` rows and the 41 "one copy only" `?` rows**: the plate's own letters are not readable (clipped or blotted); the TEI form is what the second copy shows, at word level only. The same holds for the two Google-only leaves (473/479): word-level and punctuation only, 0 letter claims, 1 patch.
- **The 40 `?` rows whose word was not in the picture** of either reader pass (strips mislocated by the machine alignment, mostly at hyphen-broken line starts and on leaf 441): these are not read at all, and their right neighbours are, so the unreadable share of Book I is ≈ 170 words of 30,899 (0.55%), the 40 being a gap in the sweep rather than damage in the plate. They should be read by a human with the TSV open (`not pictured`).
- I/l and u/v, quotation marks and guillemets, Greek accents and breathings, raised note keys: not compared by design. Footnote keys and the VL apparatus are out of the slice.
- Plate-reader reliability: 8 Sonnet agents read 518 strips; P8 (Google-only strips, first pass) finished in 23 seconds and was redone by R4 on Michigan and Princeton (R4 found 1 real difference; its 39 s for two pages is fast, so that page's "no differences" is weaker than the rest). R3 (439/441 full read) and R2 batches enlarged less than E7's readers did; my spot check found no miss.

## Odd things
- **Both the archive scan and the Princeton copy lose the right-hand end of right-column lines**; Michigan does not. Record Michigan `AXTYAAAAMAAJ` as the right-edge witness for PL 122 (`data/briefs/PL122-WITNESSES.md` calls Princeton "the best"). Left edges of left columns are blotted with black blobs on several leaves (n257, and the strips of 481, 485, 489, 493 and 469 in particular; read on Michigan).
- Leaf n257 (cols 441/442) is not a plain two-column page: the Monitum ends full-width at the top, then the title, then two columns; the first four lines of the left column have heavy blotting at the left edge.
- **Chunk artifact, not a TEI difference:** `src/latin/90011/0007.md` opens with a chunker head `## 13. (cont.)` that is not in the TEI and not on the plate (§13 simply continues on the plate). It was read as a difference by two readers; dropped.
- Plate typography: *Mag.*/*Disc.* are small capitals with a point; section numbers run on in the line (e.g. `34. Omnes igitur`).
- The setup's `TEXT-CHECK` found 3 differences in Book I (441 Anglus/Angelus, 447 exuberant/exuperant, 461 tranferre/transferre); all three are re-found here, and 27 more.
