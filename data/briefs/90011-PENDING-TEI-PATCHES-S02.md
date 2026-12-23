# 90011 *De divisione naturae* I: pending TEI patches, stint S02 (chunks 0006–0012, cols 0454D–0472B)

Plates n264–n272 (archive), Michigan PA455–PA471, Princeton PA463, PA469, PA471 for single spots. Every `find` occurs exactly once in `sources/pl/tei/9177.xml`. The English already follows each `replace` and each reversal.

## A. Reverse three patches of the letter sweep (delete them from `data/tei-patches/90011.json`)

- **0472B** `'vocatur, et numeros in species,'` → `'vocatur. numeros in species,'`. E11 (binding): the scanned printing sets a point after *vocatur* and a damaged raised mark where *et* belongs (archive, Michigan, Princeton read; no note answers it at the foot, whose keys 13, 14, 15 are all placed elsewhere). The TEI's *vocatur, et numeros in species, et species in genera* construes, and is what the damaged spot must have been. A patch may not run toward the defective printing. The English already renders *vocatur, et numeros*.
- **0462B** `'Proinde, ut arbitror,\nfateri'` → `'Proinde, ut arbitror.\nfateri'`. The mark after *arbitror* is a comma that has lost its tail: the same worn mark stands at line ends all down this column (*asserens*, *quid sit*), where our file rightly keeps the comma. The sentence reads on. English: comma.
- **0471B** `'dicitur solummodo, et aliud'` → `'dicitur solum modo, et aliud'`. There is no word division: *solum* + a sort broken to a speck + *odo* is *solummodo* with its second m broken (E12). The TEI had *solummodo*. English "only" either way.

## B. New patches

```json
[
 {
  "col": "0459A",
  "find": "aut per qualitales naturales",
  "replace": "aut per qualitates naturales",
  "why": "n266 + Michigan PA459: qualitates, both copies; our file's own slip (l for t)"
 },
 {
  "col": "0458D",
  "find": ">ἑτέρουσιον,<",
  "replace": ">ἑτερούσιον,<",
  "why": "n265 (letters clear at 1200 px): accent on the second ου, not on ε; accent only, archive decides, Michigan too small. Low priority"
 },
 {
  "col": "0460A",
  "find": "non videns: igitur <foreign xml:lang=\"greek\">ὑπερθεός,<",
  "replace": "non videns: igitur <foreign xml:lang=\"greek\">ὑπέρθεος,<",
  "why": "n266: accent on ε, clear; Michigan agrees as far as it can be read. Accent only"
 },
 {
  "col": "0460A",
  "find": "Erit igitur <foreign xml:lang=\"greek\">ὑπερθεός,<",
  "replace": "Erit igitur <foreign xml:lang=\"greek\">ὑπέρθεος,<",
  "why": "as the last"
 },
 {
  "col": "0460B",
  "find": ">ὑπερσόφος,<",
  "replace": ">ὑπέρσοφος,<",
  "why": "n266: accent on ε, clear. Accent only"
 },
 {
  "col": "0463A",
  "find": "πρός τι, κεῖσθαι, ἕζις,",
  "replace": "πρός τι, κεῖσθαι, ἕξις,",
  "why": "n268: the third letter is a stack of three short strokes, the skeleton of ξ, not ζ; ἕζις is no word, ἕξις is *habitus*. Settles SETTLE row 463.60"
 }
]
```

## C. Checked, not filed
- 0455A *contr.dicere*, 0457C *pe.sona*, *substanti liter*, 0458C *cat -goriae*, *eni n*, 0460A ὑπεραλ?θής, 0468C *su' sistunt*, 0471C *subsi tentia*, 0471D οὐσί? : broken sorts, the same on both copies; our file prints the word meant (E12).
- 0471B *praedicitur*: both copies; carried, with `[cj:]`.
- 0462A, between *fateor.* and *MAG.*, the plate leaves a blank line inside § 14: layout only.
