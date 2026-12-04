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

## Stint 4 (C5d, 2026-12-04; chunks 0005–0007)

Finds are given EXACTLY as they stand in `sources/pl/tei/7788.xml` (`\n` = the TEI's line break; a trailing space is part of the find
where shown; each find checked to occur ONCE; no find contains a `<pb …/>`).

| col. | sentence | TEI (find) | patch to (replace) | evidence | kind |
|---|---|---|---|---|---|
| 0857D | 0005 s30 | `qui ita proponitur; si non est` (TEI line 1757) | `qui ita proponitur: si non est` | colon in both printings: our scan p432, second printing p424 | punctuation, plate clean |
| 0859A | 0005 s45 | `complexio nullam faciet\ncessitatem:` (TEI lines 1828–1829) | `complexio nullam faciet\nnecessitatem:` | first printing (our scan p433; third copy p436): *faciet \| cessitatem*, no hyphen, no *ne-*; second printing p425 *necessitatem* clean | E11, toward the construing printing |
| 0859B | 0007 s4 | `syllogismum. In\naequimoda vero` (TEI lines 1862–1863) | `syllogismum.\nInaequimoda vero` | both printings (our scan p433 at 600 dpi; second printing p425): *In* ends the line, *aequimoda* begins the next, no hyphen; only *Inaequimoda* construes (s5 *non aequimode praedicari*) | word division at a line break |
| 0862C | 0007 s41 | `dico quia si <hi>b,</hi> \nerit <hi>c,</hi> nam quoniam ita propositum est, si est non esset <hi>a,</hi> ` (TEI lines 2046–2047, trailing spaces included) | `dico quia si est <hi>b,</hi> \nerit <hi>c,</hi> nam quoniam ita propositum est, si non esset <hi>a,</hi> ` | our scan p434 *dico quia si est b, erit c, … si non esset a*; second printing p426 the same | digitization fault (*est* moved from one clause to the other) |
| 0863B | 0007 s49 | `secundae quidem figurae in\naequimodas complexiones` (TEI lines 2096–2097) | `secundae quidem figurae\ninaequimodas complexiones` | both printings (third copy p438; second printing p427): *in* ends the line, *aequimodas* begins the next, no hyphen; only *inaequimodas* construes (*si vero aequimodae sint, nullus omnino fit syllogismus*) | word division at a line break |

Not filed (kept as the TEI has it): 856A *talis sit, ut* (first printing a comma with a speck, second printing a comma = TEI); 861A *qui
medietate* (first printing = TEI; second printing *quia*; both construe). The `[sic:]` sites 857A *lapsis* and 858B *ut si vel* are
Migne's in both printings and stay. ⚠ The two word-division entries (0859B, 0863B) are a judgement on an undecided plate: the
orchestrator confirms or declines; the English already reads "non-equimodal" at both.

✅ 2026-12-04 orchestrator: stint-4 entries folded in (all five; the two line-break word divisions 859B/863B confirmed as single words).

## Stint 5 (C5e, 2026-12-04; chunks 0008–0009)

Finds are given EXACTLY as they stand in `sources/pl/tei/7788.xml` (`\n` = the TEI's line break; each find checked to occur ONCE;
the one `<pb …/>` in a find is kept unchanged in its replacement).

| col. | sentence | TEI (find) | patch to (replace) | evidence | kind |
|---|---|---|---|---|---|
| 0863D/0864A | 0009 s6 | `omnes figurae tertiae in\n<pb n="0864A"/>\naequimodas propositiones:` (TEI lines 2137–2139) | `omnes figurae tertiae\n<pb n="0864A"/>\ninaequimodas propositiones:` | first printing (third copy p438): *in* ends col. 863D, *æquimodas* begins col. 864A, no hyphen; second printing p427: *tertiæin* ends the line, *æquimodas* begins the next, no hyphen; only *inaequimodas* construes (s5 *ut non aequimodae propositiones ponantur*; s8–s96 are the non-equimodal modes) | word division at a column break (same class as stint 4's 859B/863B) |
| 0864A | 0009 s9 | `a secundae, figurae primodo\nmodo.` (TEI lines 2150–2151) | `a secundae figurae primo\nmodo.` | third copy p438: *a secundæ figuræ pri-\|mo modo.*, no comma; second printing p427 the same | digitization fault (comma inserted; *primo* + *modo* run together) |
| 0867C | 0009 s96 | `tali demonstratur exemplo; si sit` (TEI line 2360) | `tali demonstratur exemplo: si sit` | colon in both printings: third copy p440, second printing p429 | punctuation, plate clean |

Not filed (kept as the TEI has it): the list 863C (0008), whose printed line breaks run the four *si non est a* complexions across
lines 3–5 (= both printings); 865B *inanimatnm* on the first printing (turned *u*; = TEI *inanimatum*); 867A *firma conclusio;*
(first printing = TEI; second printing a colon).

✅ 2026-12-04 orchestrator: stint-5 entries folded in (864A inaequimodas with the pb kept, 864A primo, 867C colon).

## Stint 6 (C5f, 2026-12-04; chunks 0010–0011)

Finds are given EXACTLY as they stand in `sources/pl/tei/7788.xml` (each checked to occur ONCE; no find contains a `<pb …/>`; a
leading or trailing space is part of the find where shown).

| col. | sentence | TEI (find) | patch to (replace) | evidence | kind |
|---|---|---|---|---|---|
| 0868B | 0010 `⟦p11⟧` (list line 1) | `<item>Si cum est <hi>a,</hi> est <hi>b,</hi> sit <hi>c,</hi> est <hi>d.</hi> </item>` (TEI line 2418) | `<item>Si cum est <hi>a,</hi> est <hi>b,</hi> cum sit <hi>c,</hi> est <hi>d.</hi> </item>` | first printing (third copy p440, 600 dpi) *Si cum est a, est b, cum sit c, est d.*; second printing p429 the same | digitization fault (*cum* dropped) |
| 0872A | 0011 s57 | `hoc igitur superius positatarum` (TEI line 2656) | `hoc igitur superius positarum` | first printing (third copy p442) *posita-\|tarum*, syllable doubled across the line break; second printing p431 *posi-\|tarum* clean | E11, toward the construing printing |
| 0874A | 0011 s90 | ` non est <hi>d,</hi> cum igitur non sit <hi>a,</hi> est <hi>b;</hi> vel ita,` (TEI line 2739, leading space included) | ` non est <hi>d,</hi> cum igitur non sit <hi>a,</hi> est <hi>c;</hi> vel ita,` | first printing (third copy p443, 600 dpi): an x-height italic letter, filled, no ascender (not *b*); second printing p432 *est c ;* clean | digitization fault (the TEI's *b* is not on the plate; the English carries `[cj: *c*; read *b*]`) |

Not filed (kept as the TEI has it): 873A–B (s86) the first syllogism of the thirteenth without *igitur* (both printings); 873B (s88)
*est d, cum* (first printing point or comma, second printing comma = TEI); 873A *quarta decima* (first printing hyphenated). The five
`[cj:]` sites other than 874A (870D *a*, 871A *homo*, 872C s71 *non est d*, 872C s76 *est d*, 873B s90 *est d*) are Migne's in both
printings and stay. **The repeated `0873B` / `0874B` anchors and the bare `0873`** (TEI lines 2733/2780, 2755/2806, 2761): only the
marks repeat, the Latin does not (crux, "Stint 6"); no patch proposed.

✅ 2026-12-04 orchestrator: stint-6 entries folded in. The repeated 0873/0873B/0874B anchors are the digitizer resuming columns below the full-width list (plate tiers): left as they are.

## Stint 7 (C5g, 2026-12-04; chunk 0012)

Finds are given EXACTLY as they stand in `sources/pl/tei/7788.xml` (each checked with `grep -F` to occur ONCE; no find contains a
`<pb …/>`).

| col. | sentence | TEI (find) | patch to (replace) | evidence | kind |
|---|---|---|---|---|---|
| 0873C | 0012 s1 | `ficta sint. Hi vero` (TEI line 2782) | `dicta sint. Hi vero` | first printing (third copy p443, 600 dpi): first letter an ink-filled sort, not certifiable as *f* or *d*; second printing p432 *dicta sint* clean; *dicta* is the work's section-closing formula (876B *dicta sunt*, 876C *dictum est*) | E11, toward the clear printing (as 839D *ea*); orchestrator to confirm |
| 0874C | 0012 s12 | `sive negativo modo, sive affirmativo.` (TEI line 2821) | `sive negativo modo, sive affirmativo,` | a comma in both printings: third copy p443 (600 dpi), second printing p432; the point leaves *faciet syllogismum* without a subject | punctuation, plate clean |
| 0875A | 0012 s16 | `negahitur hoc modo:` (TEI line 2834) | `negabitur hoc modo:` | third copy p444 *negabitur*; second printing p433 *negabitur* | digitization fault |

Not filed (kept as the TEI has it): 875B *in collectibiles* (two words mid-line in BOTH printings: Migne's division; the English
carries `[cj: *in collectibiles*; read *incollectibiles*]`); 874D *si b non fuerit, non erit a* (both printings; `[cj:]`); 876A
*sit b. Sed* (first printing a comma, second printing a point = TEI; construes) and *accidere. Et* (second printing a point = TEI);
the list at 873/874 (= TEI on the first printing in all sixteen lines). The repeated `0873`/`0873B`/`0874B` anchors: as ruled.

✅ 2026-12-04 orchestrator: stint-7 entries folded in (873C dicta confirmed under E11).
