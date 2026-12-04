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
