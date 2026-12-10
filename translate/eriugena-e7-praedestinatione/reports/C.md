# E7 stint C report: 9179 *De divina praedestinatione*, chunks 0010–0014 (PL 122.377A–390C)

2026-12-09, Opus. Brennan was not consulted, and no other translation was either. Nothing was committed, no sub-agents or API calls were used, and nothing outside my own files was written.

## Chunks written
`src/english/9179/0010.md`–`0014.md`. Each file's frontmatter is verbatim from its Latin twin.

Word ratios with markers stripped: 1.44, 1.47, 1.41, 1.43, 1.39.

Contents of the range:
- end of Cap. V (§§ IV–IX)
- Cap. VI
- Cap. VII
- Cap. VIII
- Cap. IX head and § I

## verify-english: the expected k per chunk until merge
"note markers — Latin 0, English k": 0010 3, 0011 3, 0012 4, 0013 2, 0014 2. No other complaint.

I ran a dry run in a scratch copy of the tree, injecting my TSV as `data/plate-notes/9179.tsv`. The injector placed 66 of 66 notes and skipped none. verify-english then reported nothing for 0010–0014. The real tree was not injected.

## Leaves read (with corners)
`leaf = (odd col + 73)/2` held on every leaf.

| Leaf | Corners | Note |
|---|---|---|
| n224 | 375/376 | Seam with stint B. I read only the three lines of col 376D that open 0010. They carry no key. |
| n225 | 377/378 | |
| n226 | 379/380 | |
| n227 | 381/382 | |
| n228 | 383/384 | |
| n229 | 385/386 | |
| n230 | 387/388 | |
| n231 | 389/390 | Seam with stint D. |

For every leaf the second witness was Google Princeton YkVOAAAAYAAJ, PA375–PA389. The fetch worked this session, and I used it for every line end the archive clips and for every foot.

Method on each leaf:
- both columns read in strips
- the foot cropped full width
- tesseract column OCR diffed against the twin

All leaf images have been deleted.

## VL / NOTAE against the inventory
| Leaf | VL | NOTAE | Note |
|---|---|---|---|
| n225 | 3 | 3 (a, b prose, c) | |
| n226 | 8 | 2 (a, b prose) | |
| n227 | 9 | 1 | |
| n228 | 12 | 3 | The inventory's "11?" doubt is resolved: there are 12 keys and 12 entries. |
| n229 | 7 | 2 | VL 7 is `vl-prose`. |
| n230 | 11 | 0 | The NOTAE zero is checked on both copies. The key-9 doubt is resolved: PA387 prints the numeral. |
| n231 | 3 of 5 | 2 of 5 (a, b prose) | Seam leaf. |

n225–n230 give 50 VL and 11 NOTAE, which matches the inventory's C total. With n231 added, the TSV holds 66 rows: 52 vl, 1 vl-prose and 13 fn.

There were no starred keys. Nothing is unplaced.

## Seam leaves
- **n224:** every note on it (VL 1–6 and NOTA a) belongs to B.
- **n231:** I took VL 1–3 and NOTAE a and b. I left to D the keys that fall in chunk 0015's text: VL 4 (*accidentia*), VL 5 (*revelatum est*), and NOTAE c (Isa 53:1), d (Job 10:8) and e (Ps 33:16).

## Negation counts (Latin tokens / English)
| Chunk | Latin | English | Note |
|---|---|---|---|
| 0010 | 78 | 82 | The extra English hits come from "unwilling" and from "neither" in a *nec … nec* pair. |
| 0011 | 45 | 44 | *nihilominus* is rendered "nonetheless". |
| 0012 | 61 | 61 | |
| 0013 | 34 | 33 | *nisi* is rendered "but". |
| 0014 | 35 | 35 | |

I checked every chunk sentence by sentence. No negation was added or dropped, and the small differences are lexical. Two slips found in drafting were fixed: an added "nor" and an added "because".

## TEI/plate differences: 3 filed in `data/briefs/9179-PENDING-TEI-PATCHES-C.md`
In all three, both copies agree, and each find string occurs exactly once. None is in the letter sweep.

1. **0382A:** *praelatus est.* The TEI has no full point. Punctuation; the English carries the point.
2. **0382B:** *male utitur. Quis* The TEI has no full point. Punctuation; the English carries the point.
3. **0381D:** *quamdam* where the TEI has *quandam*. Spelling only, with no effect on the English, so this patch is optional.

Not filed:
- *Audite*/*Audito* at 0378D is the sweep's D row. The TEI stands under E11.
- The dashes at 0389B and 0390A are printed as em-dashes, and the twin has `--`. That is encoding only.

## Markers fired
- `[var:]`: none. The one Scripture quotation, Rom 7:25, is the Clementine cut short.
- `[sic:]`, `[cj:]`, `[d:]`: none.
- `[nt:]`: 14 in all, for the 13 fn rows and 1 vl-prose row.

## TERMS ⚑ (full table in `src/english/9179/cruces-C.md` under `## TERMS`)
- ***auctoritas*** is rendered "authorship" at 0378A, where it means responsibility for sins, and "authority" elsewhere.
- ***supplicium*** is rendered "torment", following the proposed row. That over-colours its one site (0389A, Augustine), where it means punishment.
- ***rationalis*** "rational" and ***rationabilis*** "reasonable" are kept apart, because n229 VL 5 records M.'s *rationali* against the text's reading.
- ***substitutio*** is rendered "establishment". The vl-prose note keeps *substitutione* and *institutione* in Latin.
- ***libertas*** is "freedom" and ***libera voluntas*** is "free will". The second is kept apart from *liberum arbitrium* "free choice", because the argument at 0389B depends on the difference.
- ***donum*** and ***munus*** are both "gift"; ***animus*** and ***mens*** are both "mind".
- Augustine's title is rendered *On Free Choice*.

## Cruces that need a human
1. **0386B** *ac si humana voluntas non solum sua substitutione accepit, ut sit, sed etiam ut libera sit*. Read as printed, this states the hypothesis the argument rejects. I rendered it as printed (7a).
2. **0388A** *altera vera inferior*. Both copies print *vera*, where the sense wants *vero*. I rendered "the other true, inferior". A `[cj:]` was considered and not fired.
3. **0383D** *Voluntas … imperat prima et magna hominis bona*: "commands" is strained, but it is what the plate prints.
4. **0381C–D** The plate closes Augustine's guillemets before *Quid autem quisque sectandum …*, so it is unclear whether that sentence is still Augustine. The English follows the plate.
5. **0381D–0382A** *hoc uno genere* is printed twice. I rendered it twice, with no `[d:]`.
6. **Floss's apparatus oddities**, transcribed as printed:
   - n226 VL 7 *con paratione*
   - n231 VL 2 *notus* (presumably for *motus*)
   - n225 NOTA b *ma'a*
   - VL entries that give the same form as the text (n226 VL 4, n228 VL 8)

## Chunks found clean at the plate
- **0013 and 0014:** clean, word for word.
- **0010:** clean apart from the known D row (*Audite*).
- **0011 and 0012:** the three filed differences fall in these two chunks.

## Files
- `src/english/9179/0010.md`–`0014.md`
- `src/english/9179/cruces-C.md`
- `data/briefs/9179-PLATE-NOTES-C.tsv`
- `data/briefs/9179-PLATE-READS-C.json`
- `data/briefs/9179-PENDING-TEI-PATCHES-C.md`
- `translate/eriugena-e7-praedestinatione/reports/C.md`
