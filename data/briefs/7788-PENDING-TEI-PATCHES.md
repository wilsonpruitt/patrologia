# 7788 *De syllogismo hypothetico*: PENDING TEI patches (filed by later stints; NOT applied)

Stints after stint 1 may not re-chunk or re-stamp. Each entry below is a divergence between our TEI twin and Migne's plate (or an E11
printing choice) found while collating; the English already renders the reading on the right. Apply to `data/tei-patches/7788.json`
at the next patch pass (orchestrator), then re-chunk WITHOUT re-stamping only if the pipeline allows it. Details in
`src/english/7788/cruces.md` § "Stint 2".

## Stint 2 (C5b, 2026-12-03; s125–s287 + chunk 0001)

| col. | sentence | TEI (find) | patch to (replace) | evidence | kind |
|---|---|---|---|---|---|
| 0839C | 0000 s132 | `ita proponuntur; Socrates vere` | `ita proponuntur: Socrates vere` | colon in both printings: our scan p423, second printing p415 | punctuation, plate clean |
| 0839D | 0000 s134 | `quarum quidem et quae inesse significat` | `quarum quidem ea quae inesse significat` | first printing (our scan p423, third copy p426): *e* + worn stub, not certifiable as *t*; second printing p415 *ea*; TEI *et* does not construe (answered by s135 *Ea vero quae*) | E11, toward the construing printing |
| 0841D | 0000 s165 | `quinquie, affirmativa` | `quinquies affirmativa` | first printing p424 (600 dpi): *quinquies*, *s* damaged to a comma-like mark, no comma; second printing p416 *quinquies,* | digitization fault (worn sort read as a comma) |
| 0843B | 0000 s191 | `ad termium versum` | `ad tertium versum` | our scan p425 *tertium*; second printing p417 *tertium* | digitization fault |
| 0844A | 0000 s203 | `propositionis enuntiate consequentia` | `propositionis enuntiatae consequentia` | first printing p425 *enuntiat:e* (worn æ); second printing p417 *enuntiatæ* | worn sort |
| 0845D | 0000 s238 | `atqui non est a, est igitur haec conclusio rursus` (TEI with `a` italic as in the chunk) | `atqui non est a, est igitur b; igitur haec conclusio rursus` (`b` italic) | our scan p426, last line of col. 845: *non est a, est igitur b ; igitur hæc conclusio rursus*; the TEI skipped *igitur*→*igitur* | digitization fault (eye-skip, two words lost) |
| 0849C | 0001 list line 1 | `Si sit, a, cum sit b, est c.` | `Si sit a, cum sit b, est c.` | no comma after *sit* in either printing: our scan p428, second printing p420 | punctuation, plate clean |

Not filed (kept as the TEI has it): 839D *ullas* (stint 1's patch stands; the second printing's *nullas* is recorded in the crux);
845A *protinus* (first printing's *o* filled with ink, second printing clean *protinus*).

✅ 2026-12-03 orchestrator: all seven stint-2 entries folded in (finds span the TEI line breaks; re-chunk dry run matches every chunk).

## Stint 3 (C5c, 2026-12-03/04; chunks 0002–0004)

Finds are given EXACTLY as they stand in `sources/pl/tei/7788.xml` (each checked to occur once).

| col. | sentence | TEI (find) | patch to (replace) | evidence | kind |
|---|---|---|---|---|---|
| 0850C | 0002 s16 | `<pb n="0850C"/> <hi>c.</hi> ` (TEI line 1275, trailing space included) | `<pb n="0850C"/> <hi>c</hi> ` | no point after *c* in either printing: our scan p428 (*tum c cum non fuerit b*), second printing p420 | punctuation, plate clean |
| 0853A | 0003 p10 | `ponendus est, ut de quibus loquamur lector agnosca.` (TEI line 1446) | `ponendus est, ut de quibus loquamur lector agnoscat.` | first printing (our scan p430, 600 dpi) *agno-\|sca*, no *t*, no point; second printing p422 *agno-\|scat.* | E11, toward the construing printing |

Not filed (kept as the TEI has it): 852A *igitur est a.* and 852B *est igitur a.* (first printing p429 sets a comma at both, second
printing p421 a point = TEI; the TEI construes); 853A *ponendus est, ut* (first printing's mark ambiguous, second printing comma = TEI).
No `0853B`/`0854B` anchor is proposed: the first printing (p430) prints no B on 853/854.

✅ 2026-12-04 orchestrator: stint-3 entries folded in. 850C: the proposed find would have DELETED the <pb n="0850C"/> anchor; folded instead as <pb …/> <hi>c</hi>, anchor kept. 853A agnoscat. denegare: s160 "is denied" left (sense is plain negation there).
