# LYON-CHECK-I: Book I Latin corrections tested against Google Lyon `LN69JIR37F8C`

Run 2026-12-23. Read-only except this file. Lyon pages fetched with the signed-src recipe (`PL122-WITNESSES.md`), one page at a time, 3 s pause, plain browser UA; every image looked at (none was the 9,103-byte placeholder; the Lyon pages were 54-87 KB, 575 px wide). Each spot was enlarged 5x (a few 8-9x) and read. The archive, Michigan and Princeton readings quoted below are the sweep's / stints' (`LETTER-SWEEP-I`, `S01-S03`), except where marked "seen": I re-looked at the archive only for 441, and for the line-break tests in Part 2.

**Resolution.** 575 px is enough for words, punctuation, capitals, and a clear e/c, n/r, l/i. It is marginal for m/n in italic, l/t, and c-before-t; it is NOT enough for Greek accents, breathings, or ξ/ζ. Marginal rows are marked (m).

## Part 1. One row per patch

Verdict key: **W** = Lyon prints our ORIGINAL file (patch withdrawn if Lyon is the base) / **K** = Lyon prints the patch (keep) / **3** = third reading / **?** = cannot be read.

| # | Source | Spot | Original TEI | Patch | Lyon prints | Verdict |
|---|---|---|---|---|---|---|
| 1 | json 1 | title block 439 | placeholder `QUINQUE.` | `LIBRI QUINQUE`, Greek caps unaccented | `LIBRI QUINQUE`, no stop; `ΠΕΡΙ ΦΥΣΕΩΣ ΜΕΡΙΣΜΟΥ / ID EST / DE DIVISIONE NATURAE` | K |
| 2 | json 5 | 439.r1 | `ferunt. Modo` | `ferunt Modo` | `ferunt.` full stop, wide gap | W |
| 3 | json 6 | 441.r2 | `Anglus cum Scoto` | `Angelus` | `Anglus` (clear at 5x). Archive, seen: `Angelus` (that line is in bolder type) | W |
| 4 | json 7 | 443.532 | `suprema sursum` | `supra sursum` | `suprema sursum` | W |
| 5 | json 8 | 445.114 | `in his, quae partim` | `his quae` | `his,` comma printed, `⁷` after `partim` | W |
| 6 | json 9 | 445.522 | `affirma / esse` | `affirmat` | `affirma` at line end, `esse` next line | W |
| 7 | json 10 | 445.543 | `autoritatis` | `auctoritatis` | `autoritatis` (m: ct/t) | W |
| 8 | json 11 | 447.76 | `exuberant` | `exuperant` | `exuve-/rant`: x-height glyph, no ascender, no descender: neither b nor p is readable | ? (leans against b) |
| 9 | json 12 | 449.383 | `Quodcunque` | `Quodcumque` | `Quodcunque` (m: n/m, italic, two-hump n at 9x) | W (m) |
| 10 | json 13 | 449.495 | `ita, ut` | `ita ut` | `ita ²⁰, ut`: comma printed after the key | W |
| 11 | json 14 | 455.307 | `Spiritum Sanctum` | `sanctum` | capital `Sanctum` | W |
| 12 | json 15 | 459.412 | `Θέω,` | `θέω,` | capital Θ (larger than the lowercase θ of `θεωρῶ` in the same line) | W |
| 13 | json 16 | 459.442 | `est;` | `est:` | spaced colon `est :` | K |
| 14 | json 17 | 461.144 | `tranferre` | `transferre` | `tranferre` | W |
| 15 | json 18 | 461.523 | `arbitror,` | `arbitror.` | comma | W |
| 16 | json 19 | 463.582 | `ceteraque` | `ceteraeque` | `ceteraque` | W |
| 17 | json 20 | 467.214 | `amati, siquidem` | `amati siquidem` | comma printed | W |
| 18 | json 21 | 471.140 | `solummodo` | `solum modo` | `solummodo,` (raised key before it) | W |
| 19 | json 22 / S02 A1 / S03 C | 471.541 | `vocatur, et numeros` | `vocatur. numeros` | `vocatur, et numeros` plain | W |
| 20 | json 23 / S03 C | 471.559 | `colligat;` | `colligat,` | `colligat ;` | W |
| 21 | json 24 / S03 A | 481.340 | `comprehensum.` | no stop | `comprehensum.` | W |
| 22 | json 25 | 485.577 | `ἐνέργειαν que` | joined | `ἐνέργειανque` joined | K |
| 23 | json 26 | 487.310 | `propinquis` | `propinquius` | `propinquius,` | K |
| 24 | json 27 | 489.412 | `disputat,,` | `disputat,` | `disputat ¹⁸,` single comma | K |
| 25 | json 28 | 489.540 | `virtutem et` | `virtutem, et` | `virtutem, et` | K |
| 26 | json 29 | 491.527 | `clementa` | `elementa` | `elementa` | K |
| 27 | json 30 | 495.136 | `idipsum, ei,` | `idipsum ei,` | `idipsum ⁵ ei,` (key, no comma before it) | K |
| 28 | json 31 | 501.733 | `notura` | `natura` | `na-` at line end (m: a/o) | K (m) |
| 29 | json 32 | 507.696 | `quae, rerum` | `quae rerum` | `quae ¹⁹, rerum`: comma after the key | W |
| 30 | json 33 | 479.r1 | `movet` | `movet.` | `me movet  MAG.` no point (Lyon has the leaf; archive does not) | W |
| 31 | S01 | 450A `[humana]` | `[humana</hi> ] <hi>natura` | `[humana] natura` | `[humana] ¹⁹ natura`, bracket then key, no stray space; italic extent not decidable | K (layout) |
| 32 | S02 B1 | 459A | `qualitales` | `qualitates` | `qualitales` (m: l/t) | W (m) |
| 33 | S02 B2 | 0458D `ἑτέρουσιον` | accent on ε | accent on ου | word reads `ἑτερουσίους/ἑτερούσιον`: accents and the ending not resolvable | ? |
| 34 | S02 B3 | 0460A `ὑπερθεός` (x2) | | `ὑπέρθεος` | accent position not resolvable | ? |
| 35 | S02 B5 | 0460B `ὑπερσόφος` | | `ὑπέρσοφος` | not resolvable | ? |
| 36 | S02 B6 | 0463A `ἕζις` | `ἕζις` | `ἕξις` | stack of strokes, ξ or ζ not decidable at 575 px (the archive at 1200 px settles it: S02) | ? |

Note on S02 A: its reversals of 0472B, 0462B, 0471B and S03's of 0481D are all confirmed by Lyon (rows 19, 15, 18, 21). S03 C's 0472B `colligat;` is confirmed (row 20). S02 B4 duplicates B3 (second `ὑπερθεός`). Not filed rows (S01 `nonnisi`, `πρώτοτυπα`, S02 C broken sorts) not tested.

### Lists
- **WITHDRAW (Lyon = our original), 20 of the 30 json patches:** 439.r1, 441.r2, 443.532, 445.114, 445.522, 445.543, 449.383 (m), 449.495, 455.307, 459.412, 461.144, 461.523, 463.582, 467.214, 471.140, 471.541, 471.559, 481.340, 507.696, 479.r1; plus S02 B1 `qualitates` (m).
- **KEEP (Lyon = patch), 9 json + S01:** title block, 459.442, 485.577, 487.310, 489.412, 489.540, 491.527, 495.136, 501.733 (m); S01 `[humana]`.
- **Cannot be read:** 447.76; S02 B2, B3 (x2), B5, B6.
- **Third reading:** none.

## Part 2. Is Lyon another typesetting?

Method: Lyon page vs archive leaf, side by side, left column (plus right where noted), first and last words of 20-23 lines per page. Archive right edges are clipped (known), so right-column ends were compared as far as visible, starts in full.

| Page | Archive leaf | Lines compared | Result |
|---|---|---|---|
| PA441 | n257 | 23 (both cols, + the Monitum tail) | same setting |
| PA455 | n264 | 21 right col + 20 left | same setting |
| PA463 | n268 | 22 | same setting |
| PA471 | n272 | 22 | same setting |
| PA477 | n275 | 23 | **differs locally**: line 2 Lyon `dum, regendum, diversisque rationibus variorum` / line 3 `corporum singulorum ...`; archive line 2 ends `variorum cor-`, line 3 `|orum singulorum ...`. Line 1 and lines 4-23 agree to the word |
| PA485 | n279 | 22 | same setting |
| PA497 | n285 | 22 | same setting |
| PA509 | n291 | 22 | same setting |
| PA521 | n299 | 22 | same setting |
| PA599 | n338 | 22 | same setting |
| PA741 | n407 | 23 | same setting |
| PA861 | n467 | 21 | same setting |
| PA1007 | n542 | 21 | same setting |

12 of 13 pages identical line for line; 1 page (477) re-set in two lines. (The RUN's "0480B-C" is on PA479, which the archive lacks; not testable against the archive.)

**Conclusion: Lyon is NOT another typesetting. It is the same plates in a different state.** The archive copy looks like a later impression with corrections made on the plates: on 441 the line `Angelus cum Scoto ...` and its neighbours are in visibly bolder, patched type; on 477 two lines were re-set; and the 21 differing readings in Part 3 are mostly improvements in the archive/Michigan/Princeton state (`Angelus`, `transferre`, `auctoritatis`, `affirmat`, `supra`, `ceteraeque`, lower-case `sanctum`). Lyon is the earlier, uncorrected state. (Hypothesis from the pattern, not proved; Migne's firm corrected plates in this way.)

**Lyon title page** (PP7 = series title, PP9 = work title): both say **1853**, `Excudebatur et venit apud J.-P. Migne ... in via dicta d'Amboise`; Joannis Scoti Opera, ed. Floss, `Tomus unicus`; library stamp Bibliotheque des Fontaines (Chantilly). The year does not distinguish it from the others.

**Leaves the archive lacks, on Lyon:** PA473 (head 473/474, LIBER PRIMUS), PA479 (479/480, JOANNIS SCOTI), PA601 (601/602, LIBER SECUNDUS), PA613 (613/614), PA621 (621/622, LIBER TERTIUS), PA689 (689/690): all six present and legible, no placeholder.

## Part 3. Does the evidence support "our file transcribes Lyon's printing"?

Spots where Lyon and the archive/Michigan/Princeton state differ (as found by the sweep and stints, each re-read on Lyon here): **21** (the 20 W rows of the json, plus row 32). At **21 of 21** our original file follows Lyon (the 20 withdraw rows + `qualitales`); at none does it follow the archive state. Row 30 (479) is read on Lyon against Michigan/Princeton, since the archive lacks the leaf.

So the evidence supports "our file is a transcription of the Lyon-state (uncorrected) text", with two qualifications:
1. It is not letter-perfect to Lyon. At 9 further spots the file differs from BOTH printings (`propinquis`, `clementa`, `notura`, `disputat,,`, `est;`, `virtutem et`, `idipsum,`, joined Greek, title stop): the keep rows. These are the file's own slips and the patches are right.
2. Lyon-as-base means taking the uncorrected readings (`Anglus`, `tranferre`, `suprema sursum`, `affirma esse`, `autoritatis`, `Quodcunque`, `ceteraque`). Several are plainly worse Latin than the archive state's. Whether the base should be the Lyon state (our file's own) or the later corrected state is the coordinator's E11 call. Withdrawing the 20 means the Latin keeps Migne's uncorrected plate; keeping them means correcting toward the later impression. The English already follows whichever the stints chose.

Limits: m-rows rest on 575 px; the archive-side readings were taken from the sweep, not re-read here (except 441, where I saw `Angelus`); Greek accent rows are unresolved.
