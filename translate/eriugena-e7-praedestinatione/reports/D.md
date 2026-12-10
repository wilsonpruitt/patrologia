# E7 stint D report: 9179 *De divina praedestinatione*, chunks 0015–0019 (PL 122.390D–405A)

2026-12-09, Opus, round 2. I consulted no translation, Brennan's included. Nothing was committed, no sub-agents or API
calls were used, and nothing was written outside my own files. The real tree was not injected.

## Chunks written
`src/english/9179/0015.md`–`0019.md`. Each file's frontmatter is verbatim from its Latin twin. Every column anchor and
`## ` head is carried in order. The range runs from Cap. IX § II to Cap. XII § V.

Word ratios with markers stripped: 1.45, 1.41, 1.47, 1.41, 1.47.

## verify-english: the expected k per chunk until merge
"note markers — Latin 0, English k": 0015 9, 0016 4, 0017 5 (this count includes the `vl-prose` n235 10), 0018 22, 0019 11.

I ran a dry run in a scratch copy of the tree, injecting my TSV as `data/plate-notes/9179.tsv`. The injector placed
122 of 124 notes and skipped 2, n232 g and h, which are unplaced by design. verify-english then reported nothing for
0015–0019.

Three question marks I had supplied were removed to match the plate. The verifier's count flagged them.

## Leaves read (with corners)
`leaf = (odd col + 73)/2` held on every leaf. For every leaf, Google Princeton PA389–PA405 was the second witness. It
supplied every clipped line end or start and every foot. Column OCR was diffed against the twin on both columns.

| Leaf | Corners | VL | NOTAE | vs inventory |
|---|---|---|---|---|
| n231 | 389/390 | 4–5 (of 5) | c, d, e | seam: VL 1–3 and NOTAE a, b are C's |
| n232 | 391/392 | 1–6 | a–h | = (but g and h are unplaced, see below) |
| n233 | 393/394 | 1–8 | a, b (prose) | = |
| n234 | 395/396 | 1–15 | a, b, c (prose) | = (doubts on 12–14 settled) |
| n235 | 397/398 | 1–17 (VL 10 `vl-prose`) | a | = (doubts on 1 and 10 settled) |
| n236 | 399/400 | 1–6 | a–o | = |
| n237 | 401/402 | 1–6 | a–i | = |
| n238 | 403/404 | 1–12 | a–j | = (doubts on 5 and 10 settled on Princeton) |
| n239 | 405/406 | none in my lines | a (prose) | seam: VL 1–14 and NOTAE b–l are E's |

Totals: 124 rows (71 `vl`, 1 `vl-prose`, 52 `fn`). They are in `data/briefs/9179-PLATE-NOTES-D.tsv`, sorted in text
order. Each anchor was checked to be unique across all 32 Latin chunks. Reads are in `data/briefs/9179-PLATE-READS-D.json`.

## For the coordinator
1. **n232 NOTAE g and h: the keys are misprinted on the plate.** Both copies print the text keys d e f **f** g. There is
   a second *f* after *fecit* (0392A, 2 Cor 5:21) and a *g* after *justus* (0392C, Ps 111:7). The foot has g = II Cor. V,
   21 and h = Psalm. CXI, 7.
   - Both rows are filed `found = no`, with unique content-proposed anchors.
   - The English carries no `[nt:]` for either.
   - To place them, flip the rows and add "[nt: 2 Corinthians 5:21.]" and "[nt: Psalm 111:7.]" at the sites named in
     `cruces-D.md`.
2. **Seams.** n231 c, d, e and VL 4–5 were taken (C left them). n239 NOTA a was taken: it is keyed at 0405A inside
   0019's last sentence. Everything else on n239 is E's.

## Negations (7a)
Counted by script per §, Latin against English. They are equal in every chunk: 0015 42, 0016 65, 0017 54, 0018 45,
0019 38. `cruces-D.md` gives the counts per § and how *nesciendo*, *noluit* and *nihilum* were handled.

## [var:] fired: 6
- 0392A *pependit* (Vulgate *pendet*)
- 0392A *Deus* omitted (Rom 9:5)
- 0394A *secundum propositum gratiae suae* added (Rom 8:29)
- 0398D *sancti* omitted (Rom 8:28)
- 0399A *placitum* for *propositum* (Eph 1:5)
- 0404A *per* for *secundum electionem* (Rom 11:5)

The other Old Latin wording in Eph 1:3–11 is listed in the cruces and not marked. ⚑ The coordinator may want more.

No `[sic:]`, `[cj:]` or `[d:]` was fired.

## TEI and plate differences
None was filed (`data/briefs/9179-PENDING-TEI-PATCHES-D.md`). Three sites were considered:
- **0394C *ille*.** Both copies print *illa*, which does not construe. The English follows the TEI (E11).
- **Cap. X head *peccuta*.** This is the archive only; Princeton prints *peccata*, the same as the TEI.
- **0404A *inter,ellat*.** Both copies print a broken p. Under E12 the English renders the sense, *interpellat*, and the
  site is logged as a crux.

## TERMS ⚑ (full table in `cruces-D.md`)
- *a contrario*: "by contrast" (GLOSSARY B) as the trope, but "from the contrary" where it names the dialectical
  *locus*/*sedes* (0390D, 0391B, 0393B, 0394A).
- *a simili* "from the like".
- *pragmata* kept untranslated in italic (0392B).
- *abusio* "abusion".
- *interitus* "destruction".
- *delicta* "offences".
- *sacramentum* "sacrament" (Eph 1:9).
- *constitutio mundi* "constitution of the world" ("foundation" is avoided because of *condere*).
- *tractatores* "treaters".
- *nesciendo* "by unknowing".

## Cruces for a human
- **0393A** *aliter in eo sunt ea, quae ipsa est in eis, quae sub illo sunt*: *ipsa* is feminine and its referent is
  unclear. Rendered literally.
- **0394B** *Non enim vident lumen oculorum interiorum pendentes*: rendered "hanging in suspense".
- **0398C** *non quidem verba in sibi convenientia, sed plane resistentia violenter retorsit*: the construction is unclear.
- **0393D** *Indictum est* is read as "it has been stated".
- **Floss's printed slips**, transcribed as printed: *Gal. III, 13, 4.*; *Rom. IX, 9.* (for 9:5); *Rom. VII., 30.* (for
  8:30); n234 VL 2 *Corr. B,*; n236 VL 5 *succure[u?]ntur*.

## Clean chunks
All five chunks, 0015–0019, match the twin word for word on both copies. The only exceptions are the three plate-level
letter sites above, and none of them is ours.
