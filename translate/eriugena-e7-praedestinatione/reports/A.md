# E7 stint A report: 9179, chunks 0000–0004 (PL 122.347–362C)

## Chunks written
`src/english/9179/0000.md`–`0004.md`. Each copies its Latin frontmatter verbatim. Every column anchor is in order
(14 in 0003, 13 in 0004, 3 + 2 in the Monitum chunks). Cruces are in `src/english/9179/cruces-A.md`, which ends with
`## TERMS`.

## Leaves read (both witnesses, corners checked first on each)
The archive copy is `patrologiaecurs113unkngoog`, with leaf = (odd col + 73)/2, which held on every leaf. The second
witness is Google Princeton `YkVOAAAAYAAJ` PA<odd col>.

| Leaf | Columns | What was read |
|---|---|---|
| n210 | 347/348 | Title and Monitum opening. Top half is 9176 (seam): none of its notes taken. |
| n211 | 349/350 | |
| n212 | 351/352 | |
| n213 | 353/354 | Monitum foot (a)–(g) |
| n214 | 355/356 | |
| n215 | 357/358 | |
| n216 | 359/360 | |
| n217 | 361/362 | Seam with B: text read through 0362C *non potest*. |

The reads are recorded in `data/briefs/9179-PLATE-READS-A.json` (8 entries, depth full, dated 2026-12-09).

## `[var:]` fired (3)
- 0353 Prov 10:19: printed *non effugies*, Vulg. *non deerit peccatum*.
- 0359A 1 Cor 11:19: printed *oportet multas haereses… inter vos*, Vulg. *Nam oportet et haereses… in vobis*.
- 0361A Col 2:3: printed *scientiae, et sapientiae*, Vulg. *sapientiae et scientiae*.

## Apparatus: `data/briefs/9179-PLATE-NOTES-A.tsv`, 42 rows
A scratch dry run of the injector placed 41 of the 42 rows.

| Leaf | Placed | Unplaced | Against FOOT-INVENTORY |
|---|---|---|---|
| n210 | — | — | Checked zero (9179 part) |
| n211 | — | — | Checked zero |
| n212 | — | — | Checked zero |
| n213 | Monitum notes (a)–(g), layer fn | — | Inventory had no Floss NOTAE, correctly: these are Monitum notes. SETUP's "(a)–(d) on n212" is wrong; all 7 are keyed on n213. |
| n214 | VL 1–6 (VL 1 is vl-prose) | — | Inventory said 5 VL; the plate prints 6. |
| n215 | VL 1, 3–6 (VL 3 is vl-prose); NOTAE a–c | VL 2 (*quadruvio*): key not visible on either copy | Matches 6/3 |
| n216 | VL 1–8; NOTAE a–e | — | Matches |
| n217 | VL 1–2; NOTAE a–e | — | Matches. All are keyed in 361A–362C, so all are stint A's; B's 0362D has none. |

On the Cap. I head (n215), the TSV order is set so that the vl-prose 3 note lands before fn b.

## Seam leaves
- **n210:** the top half belongs to 9176, and none of its notes were taken.
- **n217:** shared with B. Every note on it is A's.

## Negation counts (Latin → English, from a lexical count, then a context check)
| Chunk | Latin | English | Notes |
|---|---|---|---|
| 0000 | 0 | 0 | |
| 0001 | ≈55 | ≈56 | Correlative *nec… nec* pairs become "neither… nor"; *vix* "scarcely" is not counted. |
| 0002 | 27 | 27 | Checked site by site. |
| 0003 | ≈38 | ≈38 | *nesciri* becomes "unknown"; *non possunt* becomes "cannot". |
| 0004 | ≈46 | ≈46 | Checked site by site. |

No negation was added or dropped at any checked site.

## TERMS ⚑
- *gratia praeveniens* is rendered "preventing" (old sense). A later stint may prefer "prevenient".
- *conditor* at 0362C is rendered "Creator", against the GLOSSARY's "founder".
- *supplicium* and *tormentum* are both rendered "torment".
- *destinare* is kept distinct from *praedestinare*.
- *quadrivium* is kept in Latin.

## TEI against the plate
- There are no new word-level differences beyond the letter sweep's.
- The sweep's B rows (*totem*, *indicandum*, *viraciter*, *quadririo*, *contrintent*, and the comma before
  *praecipitia*) are plate misprints. The TEI already has the intended form, and the English renders by sense.
- One D row: the Monitum's note (b) ends with a comma on the archive copy and a stop on Princeton. The TEI stands.
- 0351: the TEI's longer text (*humillimaque eruditione*; *de cetero meditaturum, nunquam*) is logged in the cruces as
  a possible other-printing reading. The English follows the plate.

## TEI divergences filed
None. See `data/briefs/9179-PENDING-TEI-PATCHES-A.md`, which notes the D row and records that the 351 deletions were
already applied.

## Cruces that need a human
- 0358B *saphrophilum*, a coinage carried untranslated.
- 0351, the TEI's longer readings (E11 provenance).
- The Monitum's note (f), which cites *II Tim. IV, 4, 5* where the quotation is vv. 3–4.
- n215 VL 2, unplaced.
- 0351 *Si multis enim non verba…*, a protasis with no apodosis, left hanging as printed.
- 0362C, the order of the two *sine* phrases.
- 0360D, *conditor* rendered "Creator".

## Chunks found clean
0000 and 0001 have no apparatus and no `[var:]`.

## verify-english
`node scripts/verify-english.mjs 9179` gives these expected failures for my range:
- 0002: k = 7 (Monitum notes a–g)
- 0003: k = 6 (n214 VL 1+, n215 fn a, VL 3+, fn b, fn c, n216 fn a)
- 0004: k = 9 (n216 fn b–e, n217 fn a–e)

0000 and 0001 have k = 0. The warning "0003 ratio 1.68" comes from the 6 `[nt:]` twins counted against a Latin that is
not yet injected; it should clear on merge.
