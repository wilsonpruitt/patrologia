# 7789 Dialogi in Porphyrium: pending TEI patches (found after chunking; NOT applied)

Later stints may not re-chunk or re-stamp (BOETHIUS-TIER-C-BRIEF). Each fault below is recorded here and as a crux; the English
renders the reading given in "replace". The orchestrator applies these to `data/tei-patches/7789.json` and re-chunks only if it
decides to. Each `find` is given exactly as it stands in `sources/pl/tei/7789.xml` and was grepped to match once.

## Stint 2 (C6b, chunks 0002–0003)

1. **Col. 0019D, chunk 0002 s92** (E11).
   - `find`: `nisi prius esset constaret`
   - `replace`: `nisi prius esse constaret`
   - `why`: "E11: TEI 'esset constaret' does not construe (two finite verbs). It follows the FIRST printing, which prints 'nisi prius esset
     constaret' at 19D (our scan raw/scans/pl064/pl064.pdf p14). The SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf
     p14, 300 dpi) prints 'nisi prius esse constaret'. Patch toward the construing printing; no marker."
2. **Col. 0022C, chunk 0003 s7** (digitization).
   - `find`: `quae uno vocabulo apellentur,`
   - `replace`: `quae uno vocabulo appellentur,`
   - `why`: "Digitization: TEI 'apellentur' is a misspelling. The FIRST printing (our scan p15, col. 22C) and the SECOND printing (w2 p15)
     both print 'appellentur'. Patch to the plate; no marker."

✅ 2026-12-04 orchestrator: stint-2 entries 19D esse, 22C appellentur folded in.

## Stint 3 (C6c, chunks 0004–0006)

1. **Col. 0028C, chunk 0005 s7** (digitization: a word dropped).
   - `find` (two TEI lines, one line break):
     ```
     accidentibus quae
     cum principaliter individuis fuerint, in speciebus
     ```
   - `replace`:
     ```
     accidentibus quae
     cum principaliter in individuis fuerint, in speciebus
     ```
   - `why`: "Digitization: the TEI drops 'in' before 'individuis'. The FIRST printing (our scan raw/scans/pl064/pl064.pdf p18, col. 28C, read zoomed at 300 dpi) prints 'cum principaliter in individuis fuerint, in speciebus'; the SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p18) prints the same. Patch to the plate; no marker."
   - Grepped: the two-line `find` matches `sources/pl/tei/7789.xml` exactly once (lines 1290–1291).

✅ 2026-12-04 orchestrator: stint-3 28C in folded in. 28A proprietatem/unitatem left for the blind read.

## Stint 4 (C6d, chunks 0007–0009)

1. **Col. 0035C, chunk 0007 s12** (E11).
   - `find`: `aptaverit, curam et`
   - `replace`: `aptaverit, curtam et`
   - `why`: "E11: TEI 'curam et diminutam quodammodo facit rationem' does not construe ('makes the account a care and diminished'). It follows the FIRST printing, which prints 'curam et' at 35C (our scan raw/scans/pl064/pl064.pdf p21, read zoomed at 300 dpi). The SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p22) prints 'curtam et'. Patch toward the construing printing; no marker."
   - Grepped: matches `sources/pl/tei/7789.xml` once (line 1742).
2. **Col. 0036A, chunk 0007 s20** (E11).
   - `find`: `risibile: quiquid est`
   - `replace`: `risibile: quidquid est`
   - `why`: "E11: TEI 'quiquid' is a non-word. It follows the FIRST printing, which prints 'quiquid' at 36A (our scan p21, read zoomed). The SECOND printing (w2 p22) prints 'quidquid'. Patch toward the construing printing; no marker."
   - Grepped: matches once (line 1767).
3. **Col. 0038A, chunk 0008 s16** (digitization).
   - `find`: `ejus difinitio haberi`
   - `replace`: `ejus diffinitio haberi`
   - `why`: "Digitization: TEI 'difinitio'. The FIRST printing (our scan p22, col. 38A, read zoomed) and the SECOND printing (w2 p23) both print 'diffinitio'. Patch to the plate; no marker."
   - Grepped: matches once (line 1897).
4. **Col. 0042A, chunk 0009 s41** (digitization: punctuation).
   - `find`: `sit, nunquam species. et quo superius nullum`
   - `replace`: `sit, nunquam species, et quo superius nullum`
   - `why`: "Digitization: the TEI sets a period before lower-case 'et' inside the definition. The FIRST printing (our scan p24, col. 42A) and the SECOND printing (w2 p25) both print 'nunquam species, et quo superius'. Patch to the plate; no marker. (One stamp, s41, already holds both halves: no re-stamp is caused.)"
   - Grepped: matches once (line 2116).
5. **Col. 0043D, chunk 0009 p3 s3, the lemma** (E11).
   - `find` (two TEI lines, one line break):
     ```
     At vero individua quae
     ub magis speciebus sunt, infinita sunt semper.
     ```
   - `replace`:
     ```
     At vero individua quae
     sub magis speciebus sunt, infinita sunt semper.
     ```
   - `why`: "E11: TEI 'ub' is a non-word. It follows the FIRST printing, which prints 'ub magis' at the head of the line at 43D (our scan p25, read zoomed). The SECOND printing (w2 p26) prints 'sub magis'. Patch toward the construing printing; no marker."
   - Grepped: the two-line `find` matches once (lines 2192–2193).

✅ 2026-12-04 orchestrator: stint-4 entries 1–5 folded in.

## Stint 5 (C6e, chunks 0010–0012)

1. **Col. 0045B, chunk 0011 s14** (digitization).
   - `find`: `ait multitado capienda`
   - `replace`: `ait multitudo capienda`
   - `why`: "Digitization: TEI 'multitado' is a non-word. The FIRST printing (our scan raw/scans/pl064/pl064.pdf p26, col. 45B, read zoomed at 300 dpi) prints 'multitudo' with a worn u (it reads ':ı' at the u, never an a); the SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p27) prints 'multitudo' clean. The next line, and s14 itself, has 'multitudo facienda'. Patch to the plate; no marker."
   - Grepped: matches `sources/pl/tei/7789.xml` once (line 2287).
2. **Col. 0045D, chunk 0011 s26** (digitization).
   - `find`: `converte, et die hoc`
   - `replace`: `converte, et dic hoc`
   - `why`: "Digitization: TEI 'die' (a c read as e). The FIRST printing (our scan p26, col. 45D, read zoomed) and the SECOND printing (w2 p27, zoomed) both print 'et dic hoc esse'. The imperative pairs with 'converte'. Patch to the plate; no marker."
   - Grepped: matches once (line 2319).
3. **Col. 0049A, chunk 0012 p5 s11** (digitization).
   - `find` (two TEI lines, one line break):
     ```
     substantia, veniens
     nationale disgregavit
     ```
   - `replace`:
     ```
     substantia, veniens
     rationale disgregavit
     ```
   - `why`: "Digitization: TEI 'nationale' (r read as n). The FIRST printing (our scan p28, col. 49A, 300-dpi crop) and the SECOND printing (w2 p29, zoomed) both print 'veniens rationale disgregavit'. The sentence is about the difference rational setting man apart from horse. Patch to the plate; no marker."
   - Grepped: the two-line `find` matches once (lines 2527–2528).

**Column marks 47B–48B (chunk 0011 end / 0012 start): NOT a TEI fault; no patch.** See cruces, Stint 5, crux 1.

✅ 2026-12-04 orchestrator: stint-5 entries 1–3 folded in. 47/48 two-tier layout confirmed: TEI marks are the plate.

## Stint 6 (C6f, chunks 0013–0015)

1. **Col. 0058C, chunk 0015 p14 s6** (E11).
   - `find`: `homo de aeque`
   - `replace`: `homo de aequo`
   - `why`: "E11: TEI 'de aeque' does not construe (an adverb governed by 'de', in a list of species 'vel bove vel cane'). The FIRST printing (our scan raw/scans/pl064/pl064.pdf p32, col. 58C, read at 600 dpi) sets 'æqu' with the last letter filled in at the line end; its notch reads as an e, as the TEI has it. The SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p33, col. 58C) prints 'de æquo' clean, the æ-spelling of 'equo' (horse); the next sentence has 'de equo'. Patch toward the construing printing; no marker."
   - Grepped: matches `sources/pl/tei/7789.xml` once (line 3132).

**Col. 0053B–C, chunk 0013 s58, ἄλογον / ἀνάλογον: NOT a TEI fault; no patch.** The TEI, the first printing (p30, 600 dpi) and the
second printing (w2 p31) all print *Porphyrius ἄλογον dixit, id est proportionale, … quasi ἀνάλογον diceret, id est irrationaliter*.
The swap is Migne's text in both printings; the English carries it with two `[cj:]` (cruces, Stint 6, crux 9).

✅ 2026-12-04 orchestrator: stint-6 58C aequo folded in.

## Stint 7 (C6g, chunks 0016–0017)

1. **Col. 0060D, chunk 0016 p7 s11** (E11).
   - `find`: `animal continuo nor`
   - `replace`: `animal continuo non`
   - `why`: "E11: TEI 'nor' is a non-word. It follows the FIRST printing, which prints 'animal continuo nor' at the end of a line at 60D (our scan raw/scans/pl064/pl064.pdf p33, read zoomed at 300 dpi). The SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p34, zoomed) prints 'animal continuo non'. Patch toward the construing printing; no marker."
   - Grepped: matches `sources/pl/tei/7789.xml` once (line 3285).
2. **Col. 0063C, chunk 0017 p5 s8** (digitization).
   - `find`: `possit accidere. Hunc accedit`
   - `replace`: `possit accidere. Huc accedit`
   - `why`: "Digitization: TEI 'Hunc accedit' (the idiom is 'Huc accedit', 'to this is added', as at 63D 'Huc accedit quod genera'). The FIRST printing (our scan p35, col. 63C) and the SECOND printing (w2 p36, zoomed) both print 'Huc accedit quod generis'. Patch to the plate; no marker."
   - Grepped: matches once (line 3464).

✅ 2026-12-04 orchestrator: stint-7 entries folded in.

## Stint 8 (C6h, chunks 0018–0019)

**None.** Cols. 66B–70D were collated word by word on the first printing (our scan pp. 36–38) and read on the second (w2 pp. 37–39);
the TEI = the first printing throughout. The second printing's variants (incl. 69C *tamen æqualiter* without *non*) are printing
differences recorded in cruces, Stint 8; no patch.
