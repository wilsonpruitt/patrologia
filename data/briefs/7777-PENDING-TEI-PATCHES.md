# 7777 · pending TEI patches (for the orchestrator to apply to `data/tei-patches/7777.json` and re-chunk)

## Stint 2 (C9b, 2026-12-04), chunks 0002–0004 (77B–86A)

These were read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 42–46). They
were also read on the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on
pp. 43, 45, 46, 47). The English (`src/english/7777/0002.md`, `0004.md`) ALREADY follows the plate at each site below. The Latin twin
converges when these patches land. No marker was fired for either site: the English is the same either way. Each find string is copied
from `sources/pl/tei/7777.xml`, with line breaks as in the TEI, and occurs exactly once there. ⚠ Each patch touches a single word or
point inside a sentence, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0081D",
  "find": "speciem sine genera et differentia",
  "replace": "speciem sine genere et differentia",
  "why": "TEI 'sine genera' (ablative required after 'sine'). Our scan p44, col. 81D, read at 600 dpi, prints 'sine genere'; the second printing w2 p45 also prints 'sine genere'. Digitization fault; patched toward both printings; no marker. Crux 7777 stint 2 no. 1."
 },
 {
  "col": "0083A",
  "find": "divelli nequeant aut,\nseparari, aut si",
  "replace": "divelli nequeant aut\nseparari, aut si",
  "why": "TEI has a comma after 'aut' that neither printing sets: our scan p45, col. 83A, prints 'divelli nequeant aut | separari,', and w2 p46 prints 'nequeant aut | separari,aut si'. Punctuation only (digitization); no marker. Crux 7777 stint 2 no. 2."
 }
]
```

## Stint 3 (C9c, 2026-12-04), chunks 0005–0008 (86B–95B)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 46–51) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 47–52). Both
sites are E11 cases: our scan prints the same non-word as the TEI, and the second printing prints the word that construes. Under E11 as
extended to PL 64, the TEI is patched TOWARD the construing printing. The English (`src/english/7777/0007.md`) ALREADY renders the
construing word at both sites, with no marker. Each find string is copied from `sources/pl/tei/7777.xml` and occurs exactly once
there. ⚠ Each patch touches a single word inside a sentence, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0091C",
  "find": "cum supponitur illice species fit",
  "replace": "cum supponitur illico species fit",
  "why": "E11 (PL 64): our scan p49, col. 91C, prints the non-word 'illice' (as the TEI); the second printing w2 p50 prints 'illico'. Patched toward the printing that construes; no marker. Crux 7777 stint 3 no. 9."
 },
 {
  "col": "0091D",
  "find": "significemus evemplo, hoc modo",
  "replace": "significemus exemplo, hoc modo",
  "why": "E11 (PL 64): our scan p49, col. 91D, prints the non-word 'evemplo' (as the TEI); the second printing w2 p50 prints 'exemplo'. Patched toward the printing that construes; no marker. Crux 7777 stint 3 no. 10."
 }
]
```

## Stint 4 (C9d, 2026-12-04), chunks 0009–0011 (95B–102B)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 51–54) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 52–55). Both are
digitization faults: BOTH printings print the patched reading and only the TEI differs. The English (`src/english/7777/0010.md`,
`0011.md`) ALREADY follows the plate at each site, with no marker. Each find string is copied from `sources/pl/tei/7777.xml` and occurs
exactly once there (checked with `grep -o … | wc -l` = 1). ⚠ Each patch touches a single word or point inside a sentence, so a re-chunk
shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0099A",
  "find": "eum ordinem, collocavit quem",
  "replace": "eum ordinem collocavit quem",
  "why": "TEI has a comma after 'ordinem' that neither printing sets: our scan p53, col. 99A, prints 'in quo eum ordinem collocavit quem', and w2 p54 prints the same. Punctuation only (digitization); no marker. Crux 7777 stint 4 no. 2."
 },
 {
  "col": "0100A",
  "find": "propter obsecuritatem ejus",
  "replace": "propter obscuritatem ejus",
  "why": "TEI non-word 'obsecuritatem'. Our scan p53, col. 100A, prints 'propter obscuritatem ejus'; the second printing w2 p54 also prints 'obscuritatem'. Digitization fault; patched toward both printings; no marker. Crux 7777 stint 4 no. 3."
 }
]
```

## Stint 5 (C9e, 2026-12-04), chunks 0012–0014 (102B–111C)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 54–59) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 55–60). 102D is a
digitization fault (both printings print the comma; only the TEI has the semicolon). 105B and 110C are E11 cases: our scan prints the
same reading as the TEI, which does not construe, and the second printing prints the word that does; the TEI is patched TOWARD the
construing printing. The English (`src/english/7777/0012.md`, `0014.md`) ALREADY follows the patched reading at each site, with no marker.
Each find string is copied from `sources/pl/tei/7777.xml` and occurs exactly once there (checked with `grep -o … | wc -l` = 1). ⚠ Each
patch touches a single word or point inside a sentence, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0102D",
  "find": "collatae sunt species; inferioribus",
  "replace": "collatae sunt species, inferioribus",
  "why": "TEI has a semicolon that neither printing sets: our scan p54, col. 102D, prints 'collatæ sunt species, inferioribus vero' (600 dpi), and w2 p55 prints the same comma. Punctuation only (digitization); no marker. Crux 7777 stint 5 no. 3."
 },
 {
  "col": "0105B",
  "find": "ab illis contincatur",
  "replace": "ab illis contineatur",
  "why": "E11 (PL 64): our scan p56, col. 105B (lemma, italic), prints the non-word 'contincatur' (600 dpi), as the TEI; the second printing w2 p57 prints 'contineatur'. Patched toward the printing that construes; no marker. Crux 7777 stint 5 no. 4."
 },
 {
  "col": "0110C",
  "find": "usque ac specialissima",
  "replace": "usque ad specialissima",
  "why": "E11 (PL 64): our scan p58, col. 110C (lemma, italic), prints 'usque ac specialissima' (600 dpi), as the TEI, which does not construe; the second printing w2 p59 prints 'usque ad specialissima'. Patched toward the printing that construes; no marker. Crux 7777 stint 5 no. 5."
 }
]
```

## Stint 6 (C9f, 2026-12-04), chunks 0015–0017 (111C–119D)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 59–63) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 60–64). 112D is a
digitization fault (neither printing sets the comma). 116D is an E11 case: our scan fuses *internarium* mid-line, as the TEI, which does
not construe; the second printing prints *in | ternarium* across a line end. The English (`src/english/7777/0015.md`, `0017.md`) ALREADY
follows the patched reading at each site, with no marker. Each find string is copied from `sources/pl/tei/7777.xml` and occurs exactly
once there (checked in Python with `xml.count(find)` = 1). ⚠ The 112D find string contains the TEI's line break (`\n`) between
*Sophronisci,* and *filius*. Each patch touches a single word or point inside a sentence, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0112D",
  "find": "hic veniens Sophronisci,\nfilius",
  "replace": "hic veniens Sophronisci\nfilius",
  "why": "TEI has a comma that neither printing sets: our scan p59, col. 112D (lemma, italic), prints 'et hic veniens Sophro-|nisci filius, si solus' (600 dpi), and w2 p60 prints the same with no comma. Punctuation only (digitization); no marker. Crux 7777 stint 6 no. 3."
 },
 {
  "col": "0116D",
  "find": "internarium",
  "replace": "in ternarium",
  "why": "E11 (PL 64): our scan p61, col. 116D, prints 'internarium' fused mid-line (300 dpi), as the TEI, which does not construe; the second printing w2 p62 prints 'in' at a line end and 'ternarium' at the head of the next line. Patched toward the printing that construes ('in ternarium numerum ... colligit', 'gathers into a threefold number'; cf. 120A 'in ternarium' in both); no marker. Crux 7777 stint 6 no. 2."
 }
]
```

## Stint 7 (C9g, 2026-12-04), chunks 0018–0020 (119D–128D)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 63–67) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 64–68). 126A and
126C are digitization faults (BOTH printings print a colon; only the TEI has a semicolon). 127C is an E11 case: our scan prints *æræ*,
as the TEI, which does not construe; the second printing prints *ærea*. The English (`src/english/7777/0020.md`) ALREADY follows the
patched reading at each site, with no marker. Each find string is copied from `sources/pl/tei/7777.xml` and occurs exactly once there
(checked in Python with `xml.count(find)` = 1). Each patch touches a single word or point inside a sentence, so a re-chunk shifts no
`⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0126A",
  "find": "non habere; et unde",
  "replace": "non habere: et unde",
  "why": "TEI has a semicolon that neither printing sets: our scan p66, col. 126A, prints 'non habere : et unde', and w2 p67 prints 'non habere: et unde'. Punctuation only (digitization); no marker. Crux 7777 stint 7 no. 5."
 },
 {
  "col": "0126C",
  "find": "quia sedere potest;",
  "replace": "quia sedere potest:",
  "why": "TEI has a semicolon that neither printing sets: our scan p66, col. 126C, read at 600 dpi, prints 'sed quia sedere potest :', and w2 p67 prints 'sedere potest :'. Punctuation only (digitization); no marker. Crux 7777 stint 7 no. 5."
 },
 {
  "col": "0127C",
  "find": "quidem est aerae, forma",
  "replace": "quidem est aerea, forma",
  "why": "E11 (PL 64): our scan p67, col. 127C (lemma, italic), prints 'est æræ' (600 dpi), as the TEI, which does not construe ('of a counter'); the second printing w2 p68 prints 'est ærea' ('is bronze'). Patched toward the printing that construes; no marker. Crux 7777 stint 7 no. 4."
 }
]
```

## Stint 8 (C9h, 2026-12-04), chunks 0021–0024 (128D–136D)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 67–71) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 68–72). 130D is an
E11 case: our scan (p68, read at 600 dpi) sets NO point after *differentia*, as the TEI, which leaves the capital *Genus* stranded and
two sentences run together; the second printing (w2 p69) prints *differentia. Genus*. The English (`src/english/7777/0022.md` s3)
ALREADY has the stop, with no marker. The find string is copied from `sources/pl/tei/7777.xml`, with the line break as in the TEI, and
occurs exactly once there (checked in Python with `xml.count(find)` = 1). The patch adds a point inside sentence s3, so a re-chunk shifts
no `⟦p⟧`; ⚠ the segmenter MAY then split s3 at the new point (the English already gives two sentences under one ⟦s3⟧).

```json
[
 {
  "col": "0130D",
  "find": "et differentia\nGenus quidem",
  "replace": "et differentia.\nGenus quidem",
  "why": "E11 (PL 64): our scan p68, col. 130D, read at 600 dpi, prints 'nisi genus, species, et differentia | Genus quidem' with NO point, as the TEI, which strands the capital 'Genus'; the second printing w2 p69 prints 'et differentia. | Genus quidem'. Patched toward the printing that construes; no marker. Crux 7777 stint 8 no. 2."
 }
]
```

## Stint 9 (C9i, 2026-12-04), chunks 0025–0027 (136D–145B)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 71–76) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 72–77). 138C is an
E11 case: our scan (p72, read at 600 dpi) prints *lice.* (a point where the *t* should stand), as the TEI, which is not a word; the
second printing (w2 p73) prints *licet cum aliis*. The English (`src/english/7777/0026.md` s2) ALREADY renders "although", with no
marker. The find string is copied from `sources/pl/tei/7777.xml` and occurs exactly once there (checked in Python with `xml.count(find)`
= 1). The patch replaces one word inside sentence s2 and removes a point before a lower-case word the segmenter did not split at, so a
re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0138C",
  "find": "continent differentiam, lice. cum aliis",
  "replace": "continent differentiam, licet cum aliis",
  "why": "E11 (PL 64): our scan p72, col. 138C, read at 600 dpi, prints 'lice. cum aliis' (a point for the final t), as the TEI, which is not a word; the second printing w2 p73 prints 'licet cum aliis'. Patched toward the printing that construes; no marker. Crux 7777 stint 9 no. 1."
 }
]
```

## Stint 10 (C9j, 2026-12-04), chunks 0028–0029 (145B–150D)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 76–78) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 77–79). Four
patches. 147D is a digitization fault: BOTH printings print *differentiis* (p77 at 600 dpi; w2 p78) where the TEI has *differentia*.
148A is an E11 case: our scan (p77, 600 dpi) prints the non-word *diflerat*, as the TEI; w2 p78 prints *differat*. 146A and 149D are
punctuation only: at 146A our scan (p76, 600 dpi) sets a colon *nigrum : et si*, w2 p77 nothing, and the TEI's semicolon is in neither;
at 149D both printings set a comma *multiplico, fient* (p78; w2 p79 *multiplico,fiunt*) that the TEI lacks. The English
(`src/english/7777/0028.md` p2 s6, `0029.md` p1 s3, s14, s29) ALREADY renders the plate, with no marker. Each find string is copied
from `sources/pl/tei/7777.xml`, with the line breaks as in the TEI, and occurs exactly once there (checked in Python with
`xml.count(find)` = 1 for each). No patch adds or removes a sentence-ending point, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0146A",
  "find": "nigrum; et si",
  "replace": "nigrum: et si",
  "why": "Punctuation (PL 64): our scan p76, col. 146A, read at 600 dpi, sets a colon 'nigrum : et si'; the second printing w2 p77 sets nothing ('nigrum et si'); the TEI's semicolon is in neither. Patched to the first printing. Crux 7777 stint 10 no. 4."
 },
 {
  "col": "0148A",
  "find": "diflerat\nigitur",
  "replace": "differat\nigitur",
  "why": "E11 (PL 64): our scan p77, col. 148A, read at 600 dpi, prints the non-word 'diflerat' (a broken ff), as the TEI; the second printing w2 p78 prints 'differat'. Patched toward the printing that construes; no marker. Crux 7777 stint 10 no. 2."
 },
 {
  "col": "0147D",
  "find": "quatuor\ndifferentia, quas supra",
  "replace": "quatuor\ndifferentiis, quas supra",
  "why": "Digitization fault (PL 64): both printings print 'quatuor differentiis, quas supra jam diximus' (our scan p77, col. 147D, read at 600 dpi; w2 p78); the TEI's 'differentia' is in neither. No marker. Crux 7777 stint 10 no. 1."
 },
 {
  "col": "0149D",
  "find": "quater multiplico\nfient duodecim",
  "replace": "quater multiplico,\nfient duodecim",
  "why": "Punctuation (PL 64): both printings set a comma after 'multiplico' (our scan p78, col. 149D; w2 p79 'multiplico,fiunt'); the TEI has none. Crux 7777 stint 10 no. 5."
 }
]
```

## Stint 11 (C9k, 2026-12-04), chunks 0030–0032 (150D–158D, end of the work)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 78–82) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 80–83). Three
patches, all E11 (our scan and the TEI share a reading that does not construe; the second printing prints the one that does). 156A:
our scan (p81, 600 dpi) sets *ejus quod es* at the line end, as the TEI; w2 p82 prints *ejus quod est accidens*. 158C: our scan (p82,
600 dpi) sets *in-|ter sionibus* (a broken *n*), and the TEI has the non-word *intersionibus*; w2 p83 prints *intensionibus*. 155C:
our scan (p81) sets *Natura itaque species; ut proprium*, as the TEI, which cuts the sentence; w2 p82 sets no point (*Natura itaque
species ut proprium semper subjectis adest*). The English (`src/english/7777/0031.md` p5 s6, p3 s9; `0032.md` p1 s7) ALREADY renders
the construing reading, with no marker. Each find string is copied from `sources/pl/tei/7777.xml`, with the line breaks as in the TEI,
and occurs exactly once there (checked in Python with `xml.count(find)` = 1 for each). No patch adds or removes a sentence-ending
point, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0155C",
  "find": "itaque species;\nut proprium",
  "replace": "itaque species\nut proprium",
  "why": "E11 (PL 64), punctuation: our scan p81, col. 155C, sets 'Natura itaque species; ut proprium semper subjectis adest', as the TEI, which leaves 'Natura itaque species' without a verb; the second printing w2 p82 sets no point ('species ut proprium'), which construes ('by nature species, as property, is always present to subjects'). Patched toward the printing that construes; no marker. Crux 7777 stint 11 no. 4."
 },
 {
  "col": "0156A",
  "find": "quod es\naccidens",
  "replace": "quod est\naccidens",
  "why": "E11 (PL 64): our scan p81, col. 156A, read at 600 dpi, sets 'et ejus quod es' at the line end (the t not printed), as the TEI; the second printing w2 p82 prints 'et ejus quod est accidens'. Patched toward the printing that construes; no marker. Crux 7777 stint 11 no. 1."
 },
 {
  "col": "0158C",
  "find": "atque intersionibus",
  "replace": "atque intensionibus",
  "why": "E11 (PL 64): our scan p82, col. 158C, read at 600 dpi, sets 'in-|ter sionibus' (a broken n), and the TEI has the non-word 'intersionibus'; the second printing w2 p83 prints 'intensionibus'. Patched toward the printing that construes; no marker. Crux 7777 stint 11 no. 2."
 }
]
```
