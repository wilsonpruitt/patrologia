# 7774 *Interpretatio Priorum analyticorum Aristotelis*: pending TEI patches

Faults found after chunking (later stints may not re-chunk or re-stamp). First printing = our scan `raw/scans/pl064/pl064.pdf`,
page = (col + 11)/2; second printing = `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 5)/2 at cols 645–652
(calibrated at the corners: w2 p320 = 645/646, p321 = 647/648, p322 = 649/650, p323 = 651/652). Not applied. The English renders
the reading that construes; no marker fired. Later stints append below.

## Stint 2 (C8b, chunks 0003–0005, cols 645C–651C), read at the plate 2026-12-04

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0646D | 0003 / p1 s40 | `animal, inani` ⏎ `matum, album` (TEI line 557–558) | first printing `inani` at line end with NO hyphen, `matum` next line; second printing `inani-` / `matum` with the hyphen. One word, *inanimatum* (as the TEI prints it five times nearby) | p328 (300 dpi); w2 p320 |
| 7774 | 0648D | 0004 / p3 s5 | `autem sit animal, in que` (TEI line 685) | first printing `in que` (the TEI follows it); second printing `in quo` (clean). *in que* does not construe; *in quo autem c homo* is the formula of 650C *in quo b animal* and 651A *in quo autem c animal* | p329 (300 dpi); w2 p321 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk):
- `col` = `0646D`, `find` = `animal, inani\nmatum` (spans the TEI line break), `replace` = `animal, inanimatum`, `why` = "Line-break
  word division with no hyphen in the first printing (p328 col 646D, `inani` | `matum`); the second printing p320 sets `inani-` |
  `matum` with the hyphen. One word; joined per the orchestrator's line-break ruling (2026-12-04)."
- `col` = `0648D`, `find` = `autem sit animal, in que`, `replace` = `autem sit animal, in quo`, `why` = "E11 (PL 64): our scan p329
  col 648D and the TEI read `in que`, which does not construe; the second printing p321 prints `in quo`. Patched toward the
  construing printing."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`): 646A
first `necesse est fieri`, second `necesse et fieri`; 646D first `p omni r insit`, second `p omnis r in-|sit`; 648D first `tale esse b`,
second `tale esset b`; 650C first `privativa et non necessaria`, second `… non necessario`.

## Stint 3 (C8c, chunks 0006–0008, cols 651D–659A), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p323 = (651)/652, p324 = (653)/654 (left corner clipped), p325 =
655/656, **p326 = 659/660**. ⚠ The second-printing scan has NO leaf for cols 657/658 (p325 ends at 656D, p326 begins at 659A):
from 659 on its map is page = (col − 7)/2.

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0651D | 0006 / p2 s5 | `quare et opposito` ⏎ `his contingit esse` (TEI line 883–884) | first printing `opposit` + a worn final letter (an *a* by its shape, not clean); second printing `opposita` clean. *opposita his* "the opposites to these" construes with *eadem erunt*; *opposito* does not agree with anything. Digitization fault | p331 (300 dpi); w2 p323 |

Suggested patch (for `data/tei-patches/7774.json` at the next re-chunk):
- `col` = `0651D`, `find` = `quare et opposito` (unique in `sources/pl/tei/7774.xml`, confirmed), `replace` = `quare et opposita`,
  `why` = "Our scan p331 col 651D prints `opposita` (final letter worn); the second printing p323 prints `opposita` clean. The TEI's
  `opposito` is a digitization fault; the English renders the plate (\"the opposites to these\")."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`): 651D second
`manifestam` (first `manifestum`); 655A second `porpositiones` (first `propositiones`), second `simul esse necessario, sed etiam
necessarium possibile` (first `simul esse necessarium, sed etiam possibili possibile`).

## Stint 4 (C8d, chunks 0009–0011, cols 659B–666A), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p326 = 659/660, p327 = (661)/662, p328 = 663/664, p329 = (665)/666
(page = (col − 7)/2; left margin clipped on p327 and p329).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0662C | 0010 / p2 s25 | `non fit syllogismus Palam et quoniam imperfecti` (TEI line 1566) | first printing `syllogismus  Palam` with no point (the TEI follows it); second printing `syllogismus. Palam` | p336 (300 dpi); w2 p327 |
| 7774 | 0662D/0663A | 0010 / p3 s8 | `necesse est <hi>a</hi> alicui` ⏎ `<pb n="0663A"/>` ⏎ `cui <hi>b</hi>` (TEI lines 1590–1592) | first printing `necesse est a ali-` at the foot of col. 662 and `cui b contingere` at the head of col. 663 (one word, *alicui*); second printing the same (`a ali-` / `cui b`). The TEI writes the whole word before the page break and keeps the second half after it, so *cui* is doubled | p336, p337 (300 dpi); w2 p327, p328 |
| 7774 | 0664C | 0011 / p2 s11 | `quemadmodum! et in prioribus` (TEI line 1704) | first printing `quemadmodum et in prioribus` (no mark); second printing `quemadmodum est in prioribus` | p337 (300 dpi); w2 p328 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0662C`, `find` = `non fit syllogismus Palam`, `replace` = `non fit syllogismus. Palam`, `why` = "E11 (PL 64): our scan p336
  col 662C and the TEI set no point between *syllogismus* and *Palam*, and the run-on does not construe; the second printing p327
  prints `syllogismus. Palam`. Patched toward the construing printing."
- `col` = `0663A`, `find` = `alicui\n<pb n="0663A"/>\ncui <hi>b</hi>`, `replace` = `alicui\n<pb n="0663A"/>\n<hi>b</hi>`, `why` =
  "Page-break word division: both printings set `ali-` at the foot of col. 662 (p336; w2 p327) and `cui` at the head of col. 663
  (p337; w2 p328). One word, *alicui*; the TEI wrote it whole before the break and kept *cui* after it. Digitization fault."
- `col` = `0664C`, `find` = `quemadmodum! et`, `replace` = `quemadmodum et`, `why` = "Our scan p337 col 664C prints `quemadmodum et`
  with no mark (second printing p328 `quemadmodum est`); the TEI's `!` is a digitization fault."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`): 659B second
`in eo quo est` (first `in eo quod est`); 659C `illud vera` (`vero`); 659D second printing OMITS `ex necessitate alicui inesse, opponitur,
et ea quae est` (an eye-skip between two `et ea quae est ex necessitate alicui`; first printing and TEI full); 659D `continges`
(`contingens`); 661A `indefinitiae` (`indefinitae`); 661B head `necessari` (`necessarii`); 661B omits `c` before `autem omni contingere`;
661C `necessari` (`necessarii`); 661D `ut si quidem` (`ut sit quidem`); 662D `syllogismo` (`syllogismus`), `necesse et` (`necesse est`);
663A `alicui,b et` (`alicui b, et`); 663B `quemodmodum`; 664C `quemadmodum est` (`et`); 665C `illud de illo c` (`aliud de illo c`). And
one where only the second printing is legible and the TEI follows it: 660B first printing `affir-|mativ?` (final letter indeterminate in
the heavy type, an *e* by its shape), second printing and TEI `affirmativo`; both construe, nothing changes.

## Stint 5 (C8e, chunks 0012–0014, cols 666A–672C), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p329 = (665)/666, p330 = 667/668, p331 = (669)/670, p332 = 671/672
(page = (col − 7)/2; left margin clipped on p329 and p331).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0670B | 0013 / p2 s15 | `in illo omni esse dicitur,` ⏎ `Quando autem` (TEI lines 2067–2068) | both printings `dicitur. Quando` (point, capital) | p340 (300 dpi); w2 p331 |
| 7774 | 0670D | 0014 / p1 s6 | `utrorumque, nulli contingi` (TEI line 2109) | first printing `conting` + a worn final sort (600 dpi; *i* or *t* not settled); second printing `contingit` clean. *contingi* does not construe with *alteri alterum inesse* | p340 (300, 600 dpi); w2 p331 |
| 7774 | 0672B | 0014 / p1 s33 | `aut non contigentia eidem inesse` (TEI line 2201) | both printings `contingentia` | p341 (300 dpi); w2 p332 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0670B`, `find` = `in illo omni esse dicitur,\nQuando autem` (spans the TEI line break), `replace` = `in illo omni esse dicitur.\nQuando
  autem`, `why` = "Both printings print a point after *dicitur* before the capital *Quando* (p340 col 670B; w2 p331); the TEI's comma is
  a digitization fault."
- `col` = `0670D`, `find` = `utrorumque, nulli contingi`, `replace` = `utrorumque, nulli contingit`, `why` = "Our scan p340 col 670D
  prints `conting` with a worn final sort; the second printing p331 prints `contingit` clean. *contingi* does not construe; digitization
  of a worn sort, patched toward the clean printing (E11)."
- `col` = `0672B`, `find` = `non contigentia eidem`, `replace` = `non contingentia eidem`, `why` = "Both printings print `contingentia`
  (p341 col 672B; w2 p332); the TEI drops the *n*. Digitization fault."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md` crux 108): 667C
second `itaque` (first `est itaque`), `c ad p` (`c ad d`), `fit conclusio` (`fiat`); 667D `o esse` (`e esse`); 670D no point after
`sequentia`; 671A `c, autem omni a`; 671B omits `id` before `vero quod est g e`.

## Stint 6 (C8f, chunks 0015–0017, cols 672D–679D), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p332 = 671/672, p333 = (673, clipped)/674, p334 = 675/676 by content (the
corner numbers are cut off above the running head on this leaf), p335 = (677, clipped)/678, p336 = 679/680 (page = (col − 7)/2 holds).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0677B | 0017 / p1 s1 | `nulli enim aegritudini sapitas inest;` (TEI line 2531) | first printing `sa?itas`, the third sort broken in the 1-bit scan (the same page renders *nulli* as `pulli`; read at 300 and 600 dpi); second printing `sanitas` clean. *sapitas* is no word; *sanitas* is the term *a* of the same sentence | p344 (300, 600 dpi); w2 p335 |
| 7774 | 0678A | 0017 / p2 s1 | `aliquot es autem et falli accidet` (TEI line 2569) | first printing `aliquot:es` (one word, the *i* worn to a speck); second printing `aliquoties` clean. One word | p344 (300 dpi); w2 p335 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0677B`, `find` = `aegritudini sapitas inest`, `replace` = `aegritudini sanitas inest`, `why` = "Our scan p344 col 677B prints
  `sa?itas` with a broken third sort; the second printing p335 prints `sanitas` clean. *sapitas* is a digitization fault; the English
  renders *sanitas* (\"health\")."
- `col` = `0678A`, `find` = `aliquot es autem`, `replace` = `aliquoties autem`, `why` = "One word: our scan p344 col 678A `aliquot:es`
  (worn *i*), the second printing p335 `aliquoties` clean. The TEI's space splits the word; digitization fault."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md` crux 122): 672D
second printing omits `inerit, sed nulli inerat. Rursum quoniam alicui e` (an eye-skip from `alicui e in-` to `alicui e inest a`); 674B
`astrologica disciplinae` (first `astrologicae`); 676B `ut duximus` (first `ut diximus`), `quam est syllogismus` (first `quam et
syllogismus`); 679A `nominis causam` (first `nominis casum`). One where the first printing is worn and the TEI follows the second: 676A
first `du-|sunt` (the vowel not settled in the 1-bit scan), second `desunt` clean, TEI `desunt`; nothing changes.

## Stint 7 (C8g, chunks 0018–0021, cols 680A–686B), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p336 = 679/680, p337 = (681, clipped)/682, p338 = 683/684, p339 = 685/686
(page = (col − 7)/2 holds). Third copy w3 p347 = 681/682 read at 681B as a legibility fallback.

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0681B | 0018 / p3 s3 | `hic enim fortassee` (TEI line 2777) | first printing `fortasse` (also w3 p347); second printing `fortasse` | p346 (300 dpi); w2 p337; w3 p347 |
| 7774 | 0681B | 0018 / p3 s5 | `dian etro symetro` (TEI line 2788) | first printing `di?? etro`, the *am* worn to fragments (also w3 p347, 400 dpi); second printing clipped at the left, `…metro` one word with no gap. *dian etro* does not construe; *diametro* with *symetro* does | p346 (300 dpi); w2 p337; w3 p347 |
| 7774 | 0682B | 0019 / p1 s14 | `Eorum autem sy logismorum` (TEI line 2840) | first printing `sy logismorum`, a broken *l* leaving a gap; second printing `syllogismorum` clean | p346 (300 dpi); w2 p337 |
| 7774 | 0682B | 0019 / p1 s15 | `cadem ratio` (TEI line 2847) | first printing `cadem`, the bar of the *e* worn; second printing `eadem` clean. *cadem* is no word | p346 (300 dpi); w2 p337 |
| 7774 | 0684A | 0020 / p2 s2 | `Similiter autem` ⏎ `tem se habent` (TEI lines 2953–2954) | first printing `Similiter au` at the line end with no hyphen, `tem se habent` on the next line; second printing `au-|tem`. One word; the TEI doubles *tem* | p347 (300 dpi); w2 p338 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0681B`, `find` = `hic enim fortassee`, `replace` = `hic enim fortasse`, `why` = "Both printings print `fortasse` (p346 col 681B; w2 p337; w3 p347); the TEI's doubled *e* is a digitization fault."
- `col` = `0681B`, `find` = `dian etro symetro`, `replace` = `diametro symetro`, `why` = "Our scan p346 col 681B wears the *am* of `diametro` to fragments (so too w3 p347); the second printing p337, clipped at the left, prints `…metro` as one word. *dian etro* is a digitization of the worn sort; patched toward the construing printing (E11)."
- `col` = `0682B`, `find` = `autem sy logismorum`, `replace` = `autem syllogismorum`, `why` = "Our scan p346 col 682B breaks the first *l* of `syllogismorum`; the second printing p337 prints it clean. Digitization of a broken sort (E11)."
- `col` = `0682B`, `find` = `cadem ratio`, `replace` = `eadem ratio`, `why` = "Our scan p346 col 682B wears the bar of the *e*; the second printing p337 prints `eadem` clean. *cadem* does not construe (E11)."
- `col` = `0684A`, `find` = `Similiter autem\ntem se habent` (spans the TEI line break), `replace` = `Similiter autem se habent`, `why` = "Line-break division: our scan p347 col 684A sets `au` at the line end and `tem` on the next line (no hyphen); the second printing p338 sets `au-|tem`. One word; the TEI doubles *tem*."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`, stint 7): 683B second
printing `quare est opposita` (first `quare et`); 684A `a quale` (first `aequale`), `in quod b`, `in quod d` (first `in quo`); 685D `In
secunda aut figura` (first `autem`), `inest b quod est e` (first `inest b ei quod est e`), `syllogismun`, `proper` (first `propter`).
One where the first printing is defective and no printing on hand construes, so nothing is patched: 681B `es e eamdem` (first printing and
w3; the second printing is clipped there).

## Stint 8 (C8h, chunks 0022–0024, cols 686B–692A), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p339 = 685/686, p340 = 687/688, p341 = 689/690, p342 = 691/692 (page =
(col − 7)/2 holds).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0688D | 0022 / p1 s45 | `autem alicui <hi>c a</hi> non inerit; ergo conclusio` (TEI line 3266) | both printings `autem alicui c a alicui c non inerit ; ergo conclusio` (first printing read at 600 dpi). The TEI drops the second `alicui c` inside the line | p349 (300 and 600 dpi); w2 p340 |
| 7774 | 0689C | 0023 / p2 s10 | `si sumatur <hi>a</hi> to i <hi>b</hi> inesse` (TEI line 3309) | first printing `to i`, the second *t* worn away (300 and 600 dpi); second printing `toti` clean | p350; w2 p341 |
| 7774 | 0689C | 0023 / p2 s12 | `ergo sumator <hi>a b</hi>` (TEI line 3315) | both printings `sumatur` (first printing at 600 dpi, the *a* clear) | p350; w2 p341 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0688D`, `find` = `autem alicui <hi>c a</hi> non inerit`, `replace` = `autem alicui <hi>c a</hi> alicui <hi>c</hi> non inerit`, `why` = "Both printings print `alicui c a alicui c non inerit` (our scan p349 col 688D, read at 600 dpi; second printing p340). The TEI drops the second `alicui c`, a digitization eye-skip."
- `col` = `0689C`, `find` = `<hi>a</hi> to i <hi>b</hi>`, `replace` = `<hi>a</hi> toti <hi>b</hi>`, `why` = "Our scan p350 col 689C wears the second *t* of `toti` away; the second printing p341 prints `toti` clean. Digitization of a worn sort (E11)."
- `col` = `0689C`, `find` = `ergo sumator`, `replace` = `ergo sumatur`, `why` = "Both printings print `sumatur` (our scan p350 col 689C at 600 dpi; second printing p341). The TEI's `sumator` is a digitization fault."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`, stint 8): 686D second
printing `a onni c` (first `omni`); 687A `nulli enim inerat a eorum quae sunt c` (first `earum`); 690D `similite. ;` (first `similiter :`);
691A `utraque` (first `utraeque`). Printed so in both printings, no patch: 687D `at genus ex alio genere` (crux 164).

## Stint 9 (C8i, chunks 0025–0028, cols 692B–699D), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p342 = 691/692, p343 = 693/694, p344 = 695/696, p345 = 697/698, p346 =
699/700 (page = (col − 7)/2 holds throughout; no shift).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0699A | 0028 / p1 s24 | `neutro modo contingit ratum facere. enim necessarium,` (TEI line 3920) | both printings `ratum facere. Neque enim ne-|cessarium` (first printing p355, left column, first line; second printing p346, first line `… ratum facere. Neque enim`). The TEI drops *Neque*, a printed negative; *enim* after a point with no word before it does not construe | p355 (300 dpi); w2 p346 |
| 7774 | 0695B | 0026 / p2 s5 | `similiter: ostendatur, enim <hi>a</hi>` (TEI line 3687) | both printings `similiter : ostendatur enim a`, no comma | p353 (300 dpi); w2 p344 |
| 7774 | 0695D | 0026 / p2 s12 | `quod ex principio, contingit, enim alicui inesse,` (TEI line 3715) | both printings `contingit enim alicui in-|esse`, no comma after *contingit* | p353 (300 dpi); w2 p344 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0699A`, `find` = `ratum facere. enim necessarium`, `replace` = `ratum facere. Neque enim necessarium`, `why` = "Both printings print `ratum facere. Neque enim necessarium` (our scan p355 col 699A; second printing p346). The TEI drops *Neque*, a printed negative; the English renders the plate (\"For it is neither necessary …, nor probable …\")."
- `col` = `0695B`, `find` = `ostendatur, enim`, `replace` = `ostendatur enim`, `why` = "Both printings set no comma after *ostendatur* (our scan p353 col 695B; second printing p344). Digitization fault."
- `col` = `0695D`, `find` = `contingit, enim alicui`, `replace` = `contingit enim alicui`, `why` = "Both printings set no comma after *contingit* (our scan p353 col 695D; second printing p344). Digitization fault."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`, stint 9): 694A second
printing `quemadmodum et universalibus` (first `et in universalibus`); 695B `detruere` (first `destruere`); 696C `prædictiva` (first
`prædicativa`); 696C `neutra propositionem` (first `propositionum`); 697A `nam si a omni, b, et omni c` (first `a omni b, et b omni c`); 697A
`particularis et in prædicativa` (first `et prædicativa`); 698C `altera proposito` (first `propositio`). Printed so in both printings, no patch:
694A `non ostenditur a propositio`; 694B `quandoque vero non inerit`; 695C `b autem omni b, non omni c` and `b autem omni a, non omni b`
([cj:]); 696C `non si b omni c` ([cj:]) and `a erit autem alicui`; 698C `si a d b sumatur`.

## Stint 10 (C8j, chunks 0029–0031, cols 700A–706A), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p346 = 699/700, p347 = 701/702, p348 = 703/704, p349 = 705/706
(page = (col − 7)/2 holds throughout; no shift).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0700D | 0029 / p2 s16 | `Rursum in` ⏎ `ter ia figura ostensum sit` (TEI lines 4048–4049) | first printing `in` at the line end, `ter ia figura` with the second *t* worn away; second printing `Rursum in` ⏎ `tertia figura` clean | p355 (300 dpi); w2 p346 |
| 7774 | 0704D | 0031 / p1 s10 | `propter hypothes in erit falsum?` (TEI line 4312) | first printing `hypothe-in` set as one word, the *s* worn; second printing `hypothesin` one word | p357 (300 dpi); w2 p348 |
| 7774 | 0705D | 0031 / p3 s7 | `necesse` ⏎ `est syllogismus esse; cum autem` (TEI lines 4375–4376) | both printings `ne-|cesse est syllogismum esse ;` | p358 (300 dpi); w2 p349 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0700D`, `find` = `ter ia figura`, `replace` = `tertia figura`, `why` = "Our scan p355 col 700D wears the second *t* of `tertia` away; the second printing p346 prints `tertia` clean. Digitization of a worn sort (E11)."
- `col` = `0704D`, `find` = `hypothes in erit`, `replace` = `hypothesin erit`, `why` = "Both printings set `hypothesin` as one word (our scan p357 col 704D, the *s* worn; second printing p348). The TEI's split is a digitization fault."
- `col` = `0705D`, `find` = `est syllogismus esse;`, `replace` = `est syllogismum esse;`, `why` = "Both printings print `necesse est syllogismum esse` (our scan p358 col 705D; second printing p349). The TEI's nominative is a digitization fault; the English renders the plate (\"it is necessary that there be a syllogism\")."

Printing differences where the TEI follows a printing and construes (nothing changes; recorded in `cruces.md`, stint 10): 700D second
printing `hapothesis`, `nrn inesse` (first `hypothesis`, `non`); 701A `possibila` (first `possibile`), `syllogismi. iis` (first no point);
701A first printing `syllogismi. ad` (worn comma or point), second `syllogismi,ad` as TEI; 703A first `quidem est., nulla` as TEI, second
`est, nulla`; 703C second `Si autem b ad sic se` (omits *c*), `principum` (first `principium`); 704A first printing no point after
`opinionem` at the chapter end, second `opinionem.` as TEI; 704A second `negativos syllogismus` (first `syllogismos`); 704D second `nec si
semper` (first `nec sic`); 705B second `falsum: aut` (first `falsum ; aut`), `non detur his idem` (first `bis`). Printed so in both
printings, no patch: 701A `non hypothesis quidem erit` ([cj:]); 703C `petat autem i inesse b` ([cj:]); 705B `ut sic quidem per a b`;
705C `a d e f`, `b e d e`, `non si b e` (crux).

## Stint 11 (C8k, chunks 0032–0035, cols 706A–712C), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p349 = 705/706, p350 = 707/708, p351 = 709/710, p352 = 711/712
(page = (col − 7)/2 holds to the end of the work).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0706B | 0032 / p1 s5 | `sit medium; secundum utrumque` (TEI line 4405) | both printings `sit medium , secundum` / `sit medium, secundum`: a comma | p358 (600 dpi); w2 p349 |
| 7774 | 0707B | 0032 / p1 s16 | `ac um disciplinam` (TEI line 4466) | first printing `ac·um`, the *t* worn; second printing `actum` clean | p359 (600 dpi); w2 p350 |
| 7774 | 0707B | 0032 / p1 s16 | `fallacis in universali` (TEI line 4468) | first printing `fallaci` + a worn last sort with the shape of an *a*; second printing `fallacia` clean. *fallacis* does not construe | p359 (600 dpi); w2 p350 |
| 7774 | 0707D | 0033 / p1 s5 | `cui <hi>a b,</hi> e cui <hi>c d,</hi>` (TEI line 4505) | first printing `e` + a worn sort; second printing `et cui` clean | p359 (600 dpi); w2 p350 |
| 7774 | 0708A | 0033 / p1 s8 | `b et idem dese et de c` | first printing `de se` as two words, with the *s* worn; second printing set tight (`deseetde`), so it does not settle the spacing. *dese* is no word | p359 (600 dpi); w2 p350 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk; each `find` confirmed unique in `sources/pl/tei/7774.xml`):
- `col` = `0706B`, `find` = `sit medium; secundum`, `replace` = `sit medium, secundum`, `why` = "Both printings set a comma after *medium* (our scan p358 col 706B; second printing p349). Digitization fault."
- `col` = `0707B`, `find` = `ac um disciplinam`, `replace` = `actum disciplinam`, `why` = "Our scan p359 col 707B wears the *t* of `actum`; the second printing p350 prints `actum` clean. Digitization of a worn sort (E11)."
- `col` = `0707B`, `find` = `fallacis in universali`, `replace` = `fallacia in universali`, `why` = "Our scan p359 col 707B wears the last letter (shape of an *a*); the second printing p350 prints `fallacia` clean. *fallacis* does not construe (E11); the English renders `fallacia` (\"the contrary fallacy\")."
- `col` = `0707D`, `find` = `b,</hi> e cui`, `replace` = `b,</hi> et cui`, `why` = "Our scan p359 col 707D prints `e` and a worn sort; the second printing p350 prints `et cui` clean (E11)."
- `col` = `0708A`, `find` = `idem dese et`, `replace` = `idem de se et`, `why` = "Our scan p359 col 708A sets `de se` as two words (the *s* worn); the second printing p350 runs the line tight. *dese* is no word; the English renders *de se* (\"of itself\")."

NOT patched (crux 226): 709A `necesse est <hi>c</hi> inesse`. The second printing p351 prints a clean italic *e*. Our scan p360 (600 dpi;
w3 p361 is the same plate) has an italic sort not settled between *c* and *e*. Neither letter construes, so E11 gives no patch. The English
renders the TEI's *c* with a `[cj:]` reading *a*. If a re-chunk patches *c* → *e*, change the `[cj:]` printed form in `src/english/7774/0033.md`
in the same pass.

Printing differences where the TEI follows a printing and construes (nothing changes; recorded in `cruces.md`, stint 11):
- 706C: first printing `contrarium e t;` (a gap the width of one sort); second printing `et;`, as the TEI. Neither printing prints
  `est`, so no patch (crux 227).
- 707A: second printing `nisi et in universali` (first printing `ut`).
- 707B: second printing `et e a` (first printing `c a`).
- 708D: second printing `per prædialectici` (first printing `prædictas`), `simplicitea` (`simpliciter`), `est, ex inductione` (omits
  *et*), `per alterum extremitatem` (`alteram`).
- 712A: first printing `ver?m`, the vowel worn; second printing `veram`, as the TEI (crux 233).
- 712C: first printing `b omni. sed` (a worn comma or a point); second printing `omni, sed`, as the TEI.
- 712C: first printing ends `signum` with no point; second printing `signum.`, as the TEI.

Printed so in both printings, no patch: 708B `Similiter enim sequendum a`; 708D `omne enim quod sibi cholera est` ([cj:]); 708D `ergo si
inductio`; 710A `non in universalibus syllogismus`; 712C `sed; convertitur si autem non, non erit`.
