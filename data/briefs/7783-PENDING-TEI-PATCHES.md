# 7783 pending TEI patches (filed by stint 2, A6b, 2026-12-02)

Stints 2-3 may not re-chunk or re-stamp (cruces.md §1 Convention 3). Each site below was read at the plate this stint on
BOTH printings of PL 64 (our scan raw/scans/pl064/pl064.pdf, page = (col + 15)/2; second printing
raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf, page = (col - 13)/2). The English already renders the plate reading
(translation-style.md, "THE PLATE WHERE READ"); the Latin converges when the orchestrator applies these.

## Proposed patches (both printings contradict the TEI)

| col | sent. | TEI | plate | evidence |
|---|---|---|---|---|
| 1231D | 0003 s43 | `in line vero inebrians` | `in fine vero inebrians` | 2nd printing p609: initial has the curved head of *f* (cf. *finem* two lines below), not the straight *l* of *nulla*; our scan p623: same worn glyph with a head-tick, and *fine terminavit* (1233B, p624) prints the same shape. Sense: *primaevi temporis … in medio … in fine*. English: "at the end". |
| 1231C | 0003 s42 | `libeliis gaudeant` | `libellis gaudeant` | 2nd printing p609 prints *libellis* clean; our scan p623 at 600 dpi is worn (*li·b·el·l·is*) but the fifth letter is ascender-height like the *l* before it, not a dotted *i*. English: "little books". |

Suggested find/replace for data/tei-patches/7783.json: `"find": "in line vero inebrians", "replace": "in fine vero inebrians"`;
`"find": "libeliis gaudeant", "replace": "libellis gaudeant"`.

## Punctuation the TEI omits (both printings print a mark; low priority)

- 1228D (0002 s2) `prima colligit secunda collecta` — both printings `colligit, secunda`. The English has the comma.
- 1230D (0003 s22) `es commoditas prout facultas` — our scan `commoditas.` (point or worn comma), 2nd `commoditas,`. The English has a comma.

## NOT proposed (our plate does not settle it)

- 1230D (0003 s21) `ariocopi` — 2nd printing *artocopi* clean; our scan's third letter is a thin x-height stroke with no
  crossbar visible at 300 or 600 dpi (worn *t* or *i*). One witness only, so no patch; the English carries *ariocopi*.

# Stint 3 additions (A6c, 2026-12-02)

Read at the plate this stint on BOTH printings (our scan p625–626, second printing p611–612, corners checked). The English
already renders the plate reading.

## Proposed patches (both printings contradict the TEI)

| col | sent. | TEI | plate | evidence |
|---|---|---|---|---|
| 1236B | 0005 s37 | `causa meridiamus doctor` | `causa meridianus doctor` | our scan p625 at 600 dpi: *meridianus*; 2nd printing p611 clean *meridianus*. Cf. *meridianae disputationi* (1236A). English: "the midday doctor". |
| 1238A | 0005 s68 | `Subministrandum enim curae` | `Subministrantium enim curae` | our scan p626 at 600 dpi: worn, but the ending *-ntium* is clear; 2nd printing p612 clean *Subministrantium*. Same word as *subministrantium labor* (1237D). English: "the care of those who supply". |
| 1234C | 0004 s20 | `Fontinus uni nesciens` | `Fontinus uti nesciens` | 2nd printing p610 clean *uti*; our scan p624 prints *u␣i*, a sort-width gap with no trace of a letter at 600 dpi. Neither printing prints the TEI's *n* (the TEI filled our gap). ⚑ Weaker than the two above: our printing shows an absence, not a *t*. English: "not knowing how to use". |

Suggested find/replace for data/tei-patches/7783.json: `"find": "meridiamus doctor", "replace": "meridianus doctor"`;
`"find": "Subministrandum enim curae", "replace": "Subministrantium enim curae"`; `"find": "Fontinus uni nesciens",
"replace": "Fontinus uti nesciens"`.

## NOT proposed (our plate does not settle it)

- 1238B (0005 s75) `Cante splendideque` — 2nd printing *Caute* clean; our scan at 600 dpi shows two stems with no arch
  visible above or below (u and n indistinguishable in this face). One witness only, so no patch; the English carries
  *Cante*.

## Convention 2 sites (our printing's dropped sort, copied faithfully by the TEI; NOT patches)

- 1234C (0004 s18) `inte est` (2nd *interest*); 1237D (0005 s64) `favo is` (2nd *favoris*). Listed for the Wilson decision
  in cruces.md §1 Convention 2.

> **SUPERSEDED 2026-12-02** by the E11 extension (commit 27da30ae, `data/briefs/E11-EXTENSION-BRIEF.md`): the three held sites (*uti*, *artocopi*, *Caute*) are applied in `data/tei-patches/7783.json`. Kept as history.
