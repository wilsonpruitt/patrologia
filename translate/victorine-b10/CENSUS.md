# CENSUS: B19 = idno 11530, Richard of St Victor, De Trinitate libri sex (PL 196 cols 887C-992B), setup 2026-12-25

Control: s262 (1855). The counts are mechanical (regex over the chunks as built, with the setup patches; no lemmatiser). Sections 1, 3, 6 and 7 were read by hand on the plate and in the chunks; 2, 4 and 5 come from `sweep/census11530.py` (re-runnable). The work is addressed to no named person and names almost no authorities: Richard argues from reason ("ratio necessaria") and cites Scripture, the Creed and one definition by name (Boethius).

## 1. Authorities named or used, by column

| col | what | how it appears | note for the translator |
|---|---|---|---|
| 887C | Rom 1:17 / Hab 2:4 `Justus meus ex fide vivit` | italic with `(Rom. I; Habac. II)` | opens the Prologue; the Vulgate wording is Hab 2:4 / Hbr 10:38 (`Justus meus ex fide vivit`) |
| 888C-889B | Jn 14:21, Jn 17:3, Rom 1:19-21 | italic + locator | the argument "faith, then understanding"; see section 3 |
| 893B-C | the **Athanasian Creed**, not named, in its own words (`non tres aeterni, sed unus aeternus; non tres increati, nec tres immensi... non tres omnipotentes... non tres dii... Pater non sit factus nec genitus; Filius non sit factus, sed genitus; Spiritus sanctus non sit factus, nec genitus, sed procedens`) | Richard says `audio vel lego` ("I hear or read") with no source | the "Quicumque" is the unnamed background; it is Richard's stated starting point: he has these truths and wants the reasons |
| 932B-D | **Jerome**, named: `Sabelliani haeresim declinantes, tres personas expressas sub proprietate distinguimus. Non enim nomina tantummodo, sed et nominum proprietates, id est personas, vel, ut Graeci exprimunt, hypostases, hoc est substantias, confitemur` | introduced as the authority of those who say the properties of the persons are persons (`Hieronymi auctoritatem ... adducunt`); Richard reads it otherwise (proprietates nominum) | the quotation also stands in Hugh 11091 (Summa sententiarum, 059A) and 11082 (De sacramentis, 379C); see section 7. `hypostasis` is the Greek word: Richard declines to rest on it |
| 943B-C | the three formulae (Latin `unam substantiam`; Greek `tres substantias`; `tres subsistentias et unam substantiam`; `tres personas et substantiam vel essentiam unam`) | attributed to `quidam ... alii`, no names | Caput XX (title is the plainest statement of the problem of terms) |
| 944C | **Augustine**, named: `ut scribit Augustinus (lib. VII De Trinitate, c. 4)` | on the Greek use of `substantia`; the locator is a note | De Trin. VII 4 (Greek `tres hypostases`): the locator is right |
| 944D-945B | **Boethius**, named: `definitio Boetii de persona, quod sit rationalis naturae individua substantia` | Richard criticises it at length (cap. XXI): a definition must fit all and only the thing defined; it cannot fit the divine persons | the only named authority argued against |
| 979B | **Richard himself**: `Libet me hoc loco repetere quod recolo me alias scripsisse` | repeats nearly 600 words of `De tribus appropriatis personis in Trinitate` (11546, PL 196 993D-994D) | see section 7: runs of 67, 57, 43, 41, 40 words with 11546 |
| 984D-985B | the Creed again (`non tres aeterni... omnipotentes... dii`) | Richard notes how the creed corrects itself after each affirmation | |
| 986D-987D | `multi temporibus nostris surrexere` who refuse that `persona` = substantia; `sancti Patres` | anonymous contemporaries; the Fathers invoked as `pariter clamant` | contemporary controversy; Richard names no one, so the translation names no one |
| 987C | the Creed again: `Deus est ex substantia Patris ante saecula genitus` | `universalem Ecclesiam quotidie de Christo confitentem` | Nicene/Athanasian wording |
| 0933C | "the Holy Spirit's teaching" | `sine instinctu divino et Spiritus sancti magisterio` | |

No other Father, scholastic or contemporary is named in the 106 columns (checked: searched for Ambrose, Gregory, Dionysius, Bernard, Anselm, Isidore, Origen: none present). `Graeci`, `Latini` appear as parties (932C-D, 943C). No addressee is named in the Prologue; the Prologue is in the first person singular ("Justus meus ex fide vivit... quod intendimus").

## 2. Term table (mechanical regex counts over `src/latin/11530/*.md`, case-folded, no lemmatiser, markers stripped)

Alphabetic words: 41,521 (chunk files; the TEI body is 41,610 words by the chunker count). A form hit is an occurrence, not proof of a sense; verb forms are listed apart from the nouns. Columns are printed column numbers (band letters dropped) unless stated. Script `translate/victorine-b10/sweep/census11530.py`.

| term | total | Pro | I | II | III | IV | V | VI | first col | where (columns, or the 8 densest) |
|---|---|---|---|---|---|---|---|---|---|---|
| persona | 551 | 0 | 8 | 1 | 119 | 174 | 178 | 71 | 0893B | top columns: 0917x14, 0921x15, 0932x14, 0935x14, 0936x18, 0941x15, 0945x18, 0953x14 |
| personalis/-iter/-itas | 17 | 0 | 1 | 0 | 3 | 10 | 2 | 1 | 0893B | 0893, 0920x2, 0922, 0935, 0936x2, 0941x6, 0946, 0953, 0957, 0992 |
| substantia | 396 | 0 | 51 | 60 | 28 | 147 | 16 | 94 | 0893B | top columns: 0907x17, 0908x16, 0936x15, 0943x18, 0945x15, 0986x15, 0987x25, 0990x17 |
| substantialis/-iter | 38 | 0 | 5 | 10 | 4 | 19 | 0 | 0 | 0893A | top columns: 0893x1, 0898x2, 0907x4, 0908x3, 0920x3, 0936x2, 0940x7, 0942x4 |
| supersubstantialis | 12 | 0 | 0 | 1 | 0 | 9 | 2 | 0 | 0913C | 0913, 0940x3, 0941x4, 0942x2, 0948x2 |
| essentia | 36 | 0 | 5 | 2 | 4 | 19 | 4 | 2 | 0896C | top columns: 0896x3, 0898x1, 0913x2, 0928x4, 0937x3, 0942x2, 0943x6, 0944x5 |
| essentialis/-iter | 5 | 0 | 0 | 2 | 0 | 0 | 0 | 3 | 0913D | 0913x2, 0988x3 |
| existentia | 113 | 0 | 3 | 0 | 0 | 78 | 32 | 0 | 0895B | top columns: 0938x11, 0939x8, 0940x10, 0941x14, 0942x8, 0945x8, 0946x9, 0954x8 |
| existens/existere (verb forms) | 18 | 0 | 1 | 1 | 0 | 10 | 5 | 1 | 0894D | 0894, 0909, 0937, 0938x3, 0943, 0946x5, 0949, 0951, 0954, 0955, 0962, 0982 |
| subsistentia | 23 | 0 | 0 | 1 | 0 | 22 | 0 | 0 | 0912B | 0912, 0932x5, 0933x4, 0942, 0943x7, 0944x5 |
| subsistere (verb forms) | 19 | 0 | 2 | 1 | 8 | 6 | 1 | 1 | 0892A | top columns: 0892x1, 0896x1, 0914x1, 0923x1, 0925x1, 0926x4, 0927x2, 0931x1 |
| proprietas | 185 | 0 | 2 | 12 | 9 | 77 | 54 | 31 | 0893B | top columns: 0932x6, 0934x9, 0935x6, 0940x7, 0941x14, 0943x7, 0959x8, 0963x7 |
| incommunicabilis | 73 | 0 | 2 | 18 | 0 | 35 | 18 | 0 | 0898D | top columns: 0907x5, 0908x9, 0909x4, 0940x7, 0941x19, 0945x4, 0949x3, 0952x4 |
| communicabilis (positive) | 13 | 0 | 0 | 5 | 0 | 1 | 7 | 0 | 0907A | 0907x3, 0908x2, 0941, 0950, 0952, 0954, 0955, 0965x2, 0966 |
| processio | 43 | 0 | 0 | 0 | 0 | 0 | 17 | 26 | 0953A | 0953x11, 0954, 0956x3, 0968x3, 0969x5, 0971x5, 0972x4, 0973x3, 0974x2, 0981, 0982x4, 0983 |
| procedere (verb forms) | 135 | 0 | 3 | 0 | 3 | 1 | 63 | 65 | 0893C | top columns: 0958x13, 0959x16, 0962x6, 0968x14, 0972x8, 0973x10, 0981x7, 0982x10 |
| amor (forms) | 128 | 2 | 0 | 0 | 39 | 0 | 64 | 23 | 0889B | top columns: 0917x12, 0919x4, 0927x7, 0961x14, 0962x25, 0963x11, 0965x6, 0978x10 |
| diligere/dilectio (forms) | 145 | 4 | 2 | 3 | 69 | 9 | 40 | 18 | 0888C | top columns: 0917x7, 0919x9, 0920x9, 0922x9, 0923x8, 0925x9, 0927x6, 0963x12 |
| charitas (forms) | 72 | 6 | 0 | 0 | 55 | 0 | 7 | 4 | 0887C | top columns: 0888x3, 0916x11, 0917x10, 0919x9, 0922x7, 0923x5, 0924x4, 0954x4 |
| condilectus/condilectio | 20 | 0 | 0 | 0 | 13 | 0 | 1 | 6 | 0923A | 0923, 0925x4, 0927x8, 0955, 0971x2, 0972x3, 0982 |
| consocialis/-ius | 7 | 0 | 0 | 0 | 6 | 0 | 1 | 0 | 0927C | 0927x4, 0928x2, 0950 |
| gratuitus (forms) | 39 | 0 | 0 | 0 | 1 | 0 | 33 | 5 | 0917D | 0917, 0961x5, 0962x12, 0963x8, 0964x4, 0965x2, 0966x2, 0978x3, 0979x2 |
| debitus (forms, adj./noun) | 35 | 0 | 0 | 1 | 1 | 0 | 27 | 6 | 0916A | 0916, 0917, 0961x4, 0962x8, 0963x8, 0964x3, 0965, 0966x3, 0978x4, 0979x2 |
| summus (adj.) | 317 | 0 | 51 | 58 | 131 | 13 | 53 | 11 | 0891D | top columns: 0896x15, 0897x12, 0910x13, 0911x19, 0912x18, 0919x23, 0928x19, 0963x14 |
| summe (adv.) | 117 | 0 | 12 | 17 | 57 | 8 | 19 | 4 | 0891D | top columns: 0900x5, 0911x7, 0912x7, 0919x9, 0923x5, 0924x5, 0925x7, 0928x8 |
| plenitudo | 180 | 0 | 19 | 8 | 73 | 0 | 61 | 19 | 0897D | top columns: 0901x8, 0917x13, 0918x7, 0923x8, 0924x8, 0926x14, 0961x9, 0962x16 |
| bonitas | 61 | 0 | 0 | 9 | 28 | 1 | 5 | 18 | 0910C | top columns: 0913x6, 0916x4, 0917x5, 0919x4, 0923x6, 0924x2, 0979x7, 0980x6 |
| felicitas | 36 | 0 | 0 | 4 | 29 | 0 | 3 | 0 | 0910C | 0910x3, 0912, 0917x7, 0918, 0919x3, 0923x6, 0924x3, 0925x2, 0926x5, 0928x2, 0949x2, 0950 |
| gloria | 20 | 3 | 0 | 0 | 13 | 0 | 1 | 3 | 0888C | 0888, 0890x2, 0918x5, 0919, 0923, 0924x4, 0928x2, 0966, 0977, 0978x2 |
| gloriosus/glorificare | 9 | 1 | 0 | 0 | 5 | 1 | 2 | 0 | 0889B | 0889, 0918x3, 0919, 0925, 0933, 0966x2 |
| necessarius (forms) | 28 | 0 | 7 | 0 | 5 | 7 | 9 | 0 | 0892C | top columns: 0892x4, 0895x2, 0897x1, 0917x1, 0919x1, 0935x4, 0942x2, 0956x2 |

### 2b. Phrases

- **amor ... gratuitus (within 2 words)**: 24 (by book: III 1, V 19, VI 4); 0917, 0961x4, 0962x10, 0963, 0964x2, 0965, 0966, 0978x2, 0979x2
- **amor ... debitus (within 2 words)**: 18 (by book: III 1, V 12, VI 5); 0917, 0961x2, 0962x7, 0963x2, 0964, 0978x4, 0979
- **ratio ... necessaria (within 2 words)**: 3 (by book: I 2, V 1); 0892x2, 0952
- **summum bonum (summum/summi/summo + bonum/boni/bono)**: 17 (by book: II 14, III 3); 0910x6, 0911x4, 0912x4, 0916, 0917, 0927
- **persona ... incommunicabilis (within 6 words)**: 25 (by book: IV 17, V 8); 0934, 0940x2, 0941x8, 0944, 0945x4, 0946, 0947, 0948, 0949x2, 0952x2, 0958, 0966
- **existentia ... incommunicabilis (within 4)**: 28 (by book: IV 20, V 8); 0939, 0940x5, 0941x10, 0944, 0945x3, 0949, 0950, 0952x4, 0957, 0958


## 3. Scripture quotations, collated with sources/vulgate/clementine-flat.txt

26 italic segments of three or more words, 15 with a `<note>` locator; the TEI carries 24 `<note>` locators in all (23 Scripture, one Augustine). Method: `tools/scrip.py`, `tools/scrip2.py` (n-gram match to the Clementine text; the scratch output is in the session scratchpad). Printed locators checked: all agree with the Clementine reference except the one marked WRONG.

| col | printed | quotation | Vulgate / difference |
|---|---|---|---|
| 887C | (Rom. I; Habac. II) | Justus meus ex fide vivit | Hab 2:4 / Rom 1:17 (the Vulgate has `Justus autem meus ex fide vivit` at Hbr 10:38; Migne omits `autem`). Locator right |
| 888C | (Joan. XIV) | Si quis diligit me diligetur a Patre meo... | Jn 14:21 (ok) |
| 889A | (Joan. XVII) | vita aeterna, cognoscere te verum Deum | Jn 17:3: `ut cognoscant te solum verum Deum`; Richard's wording is looser (ok) |
| 889B | (Rom. I) | quia, cum cognovissent Deum, non sicut Deum glorificaverunt | Rom 1:21 (ok); also `Quod enim notum est Dei manifestum est illis` = Rom 1:19 with `quia` / `in illis` dropped |
| 890A | (Act. I) | Sic veniet quemadmodum vidistis eum euntem in coelum | Act 1:11 (ok) |
| 890C | (Isa. LVII) | quia solus habitat aeternitatem | Is 57:15 (`qui habitat aeternitatem`); paraphrase, locator ok |
| 891B | (Isa. VII) | Nisi credideritis non intelligetis | Is 7:9 in the Old Latin/LXX form; the Vulgate has `Si non credideritis, non permanebitis`. Cited again at 987C as `Si non credideritis, non intelligitis` |
| 895A, 895C, 952D, 979C, 981D | (Rom. I) | Invisibilia (enim) Dei (a creatura mundi) per ea quae facta sunt intellecta conspiciuntur | Rom 1:20 (ok); the clause `a creatura mundi` is dropped or kept in different places; `Dei` for `ipsius`; `conspiciantur` at 979C |
| **967D** | **(Rom. VIII)** | Sed quoniam invisibilia Dei, per ea quae facta sunt intellecta conspiciuntur | **WRONG locator as printed (Rom 8): the quotation is Rom 1:20.** Kept as printed (Migne's); do not correct in the Latin. The TEI note is `(Rom. VIII)`, plate reads the same |
| 974A | (Joan. XX.) | Accipite Spiritum sanctum | Jn 20:22 (ok) |
| 977A | (Joan. XVI) | Non enim loquetur a semetipso, sed quaecunque audiet, loquetur | Jn 16:13 (`quaecumque`); ok |
| 977B | (Psal. XLIV) | Eructavit cor meum verbum bonum | Ps 44:2 (Vulgate numbering; ok) |
| 977D | (Joan. XVII) | Sed, sicut Filius clarificat Patrem suum... clarificat Filium suum | Jn 17:1,4 paraphrased; chapter ok |
| 977D | (Matth. XVI) | Beatus es, Simon Barjona... | Mt 16:17 (ok) |
| 978D | (Rom. V) | Charitas Dei diffusa est in cordibus nostris per Spiritum sanctum, qui datus est nobis | Rom 5:5 (ok) |
| 984C | (Gen. V) | Quod genuerit ad imaginem et similitudinem suam | Gn 5:3 `genuit`; `genuerit` is Richard's subjunctive of the reported statement (ok) |
| 986A | (Joan. IV) | Quoniam Spiritus est Deus | Jn 4:24 (`Spiritus est Deus`; ok) |
| 986D | (Hebr. I) | Figura paternae substantiae | Heb 1:3 `figura substantiae ejus`; `paternae` is Richard's gloss (ok). The full stop before the locator in the TEI was removed (patch 11) |
| 987C | (Isa. VII) | Si non credideritis, non intelligitis | Is 7:9 Old Latin form again (Vulgate `permanebitis`) |

Locator forms: Roman chapter numbers throughout, `Psal.` for psalm numbers in Vulgate numbering. Wrong locators in all: one (967D). The Vulgate-vs-Migne wording differences above are Migne's text; the translator must not harmonise Is 7:9 to the Vulgate.

## 4. Negatives per chunk (a count of *non*, *nec/neque*, *nisi*, *nihil*, *nullus*-forms, *nemo*, *nusquam* etc.)

Why it is here: PL 196 is known to drop or add *non*. All 68 sweep flags of type neg1 were viewed on the plate (FLAGS.tsv); the one place where a missing *non* shows is X01 (906D, all four copies agree, Migne's own). The table is for the translator's own sense check: a chunk whose negation count is far out of line, or a sentence whose sense inverts, should be checked against the plate.

| chunk | words | non | nec/neque | nisi | nihil/nullus/nemo… | all | per 1000 |
|---|---|---|---|---|---|---|---|
| 0000 | 1167 | 20 | 1 | 6 | 5 | 32 | 27.4 |
| 0001 | 1287 | 47 | 15 | 2 | 18 | 82 | 63.7 |
| 0002 | 1184 | 24 | 5 | 8 | 19 | 56 | 47.3 |
| 0003 | 1148 | 35 | 4 | 8 | 9 | 56 | 48.8 |
| 0004 | 1061 | 31 | 1 | 9 | 14 | 55 | 51.8 |
| 0005 | 1137 | 33 | 6 | 9 | 11 | 59 | 51.9 |
| 0006 | 1094 | 48 | 4 | 14 | 10 | 76 | 69.5 |
| 0007 | 1188 | 31 | 12 | 15 | 14 | 72 | 60.6 |
| 0008 | 1270 | 19 | 5 | 2 | 19 | 45 | 35.4 |
| 0009 | 1128 | 34 | 3 | 1 | 9 | 47 | 41.7 |
| 0010 | 1132 | 28 | 6 | 3 | 27 | 64 | 56.5 |
| 0011 | 1205 | 22 | 7 | 9 | 4 | 42 | 34.9 |
| 0012 | 1259 | 38 | 6 | 0 | 16 | 60 | 47.7 |
| 0013 | 1322 | 23 | 4 | 4 | 13 | 44 | 33.3 |
| 0014 | 1276 | 39 | 6 | 3 | 18 | 66 | 51.7 |
| 0015 | 1188 | 21 | 6 | 7 | 11 | 45 | 37.9 |
| 0016 | 1166 | 14 | 5 | 3 | 6 | 28 | 24.0 |
| 0017 | 1020 | 15 | 1 | 4 | 10 | 30 | 29.4 |
| 0018 | 1108 | 19 | 1 | 5 | 9 | 34 | 30.7 |
| 0019 | 938 | 19 | 3 | 2 | 5 | 29 | 30.9 |
| 0020 | 1163 | 9 | 6 | 1 | 12 | 28 | 24.1 |
| 0021 | 1055 | 25 | 12 | 2 | 8 | 47 | 44.5 |
| 0022 | 1269 | 18 | 1 | 1 | 9 | 29 | 22.9 |
| 0023 | 1148 | 31 | 7 | 11 | 10 | 59 | 51.4 |
| 0024 | 1121 | 24 | 5 | 5 | 8 | 42 | 37.5 |
| 0025 | 1208 | 31 | 4 | 3 | 16 | 54 | 44.7 |
| 0026 | 1188 | 14 | 6 | 1 | 17 | 38 | 32.0 |
| 0027 | 1118 | 17 | 3 | 3 | 10 | 33 | 29.5 |
| 0028 | 1100 | 9 | 6 | 3 | 5 | 23 | 20.9 |
| 0029 | 1004 | 17 | 8 | 3 | 4 | 32 | 31.9 |
| 0030 | 1036 | 14 | 7 | 4 | 6 | 31 | 29.9 |
| 0031 | 1180 | 18 | 2 | 4 | 11 | 35 | 29.7 |
| 0032 | 882 | 24 | 10 | 1 | 4 | 39 | 44.2 |
| 0033 | 831 | 26 | 7 | 0 | 4 | 37 | 44.5 |
| 0034 | 774 | 13 | 7 | 1 | 1 | 22 | 28.4 |
| 0035 | 1207 | 27 | 13 | 0 | 6 | 46 | 38.1 |
| 0036 | 959 | 11 | 9 | 4 | 1 | 25 | 26.1 |
| all | 41521 | 888 | 214 | 161 | 379 | 1642 | 39.5 |

## 5. Love words by column (am = amor forms, dil = diligere/dilectio/dilectus forms, ch = charitas forms, cd = condilect-)

Only columns with at least one hit. `0961 am 6 dil 4 ch 1` means column 961 in all four bands. The doctrine of *amor gratuitus / debitus* is in cols 961-966 (Book V Caput XVI-XXIV).

```
0887  am  0  dil  0  ch  1  cd  0
0888  am  0  dil  4  ch  3  cd  0
0889  am  2  dil  0  ch  2  cd  0
0891  am  0  dil  1  ch  0  cd  0
0892  am  0  dil  1  ch  0  cd  0
0903  am  0  dil  1  ch  0  cd  0
0905  am  0  dil  1  ch  0  cd  0
0913  am  0  dil  1  ch  0  cd  0
0915  am  0  dil  1  ch  0  cd  0
0916  am  2  dil  1  ch 11  cd  0
0917  am 12  dil  7  ch 10  cd  0
0918  am  0  dil  0  ch  3  cd  0
0919  am  4  dil  9  ch  9  cd  0
0920  am  0  dil  9  ch  2  cd  0
0922  am  2  dil  9  ch  7  cd  0
0923  am  2  dil  8  ch  5  cd  1
0924  am  1  dil  4  ch  4  cd  0
0925  am  4  dil  9  ch  2  cd  4
0926  am  4  dil  4  ch  0  cd  0
0927  am  7  dil  6  ch  0  cd  8
0928  am  1  dil  2  ch  2  cd  0
0929  am  0  dil  1  ch  0  cd  0
0932  am  0  dil  1  ch  0  cd  0
0933  am  0  dil  1  ch  0  cd  0
0934  am  0  dil  1  ch  0  cd  0
0936  am  0  dil  1  ch  0  cd  0
0937  am  0  dil  1  ch  0  cd  0
0941  am  0  dil  1  ch  0  cd  0
0945  am  0  dil  1  ch  0  cd  0
0946  am  0  dil  1  ch  0  cd  0
0951  am  0  dil  1  ch  0  cd  0
0953  am  0  dil  2  ch  0  cd  0
0954  am  1  dil  2  ch  4  cd  0
0955  am  0  dil  2  ch  0  cd  1
0957  am  0  dil  1  ch  0  cd  0
0959  am  0  dil  1  ch  0  cd  0
0960  am  0  dil  1  ch  0  cd  0
0961  am 14  dil  3  ch  1  cd  0
0962  am 25  dil  5  ch  0  cd  0
0963  am 11  dil 12  ch  1  cd  0
0964  am  3  dil  3  ch  0  cd  0
0965  am  6  dil  5  ch  1  cd  0
0966  am  3  dil  1  ch  0  cd  0
0967  am  1  dil  1  ch  0  cd  0
0968  am  0  dil  2  ch  0  cd  0
0970  am  0  dil  1  ch  0  cd  0
0971  am  3  dil  1  ch  0  cd  2
0972  am  2  dil  5  ch  1  cd  3
0974  am  1  dil  1  ch  0  cd  0
0975  am  2  dil  0  ch  0  cd  0
0978  am 10  dil  2  ch  2  cd  0
0979  am  4  dil  1  ch  1  cd  0
0982  am  1  dil  1  ch  0  cd  1
0984  am  0  dil  1  ch  0  cd  0
0986  am  0  dil  1  ch  0  cd  0
0988  am  0  dil  1  ch  0  cd  0
0989  am  0  dil  1  ch  0  cd  0
```

## 6. Definitions Richard gives, with columns

**Persona** (the definitions in order of reading):
- 934B-935C (Caput V-VIII): `Nunquam autem dicitur persona, nisi de rationali substantia`; `cum nominamus personam, nunquam intelligimus nisi unam solam substantiam et singularem aliquam`; `Ad nomen autem personae proprietas individualis, singularis, incommunicabilis` (verb lacking: crux X05).
- 941A-D (Caput XVII-XVIII): the heart of the argument: `Proprietas personalis pro certo est incommunicabilis ... Quot igitur in divinitate personae, tot incommunicabiles existentiae`, then `quantum ad divina nihil aliud est persona quam incommunicabilis existentia` (941C-D; repeated 949A).
- 944D-945B (Caput XXI): **criticism of the definition of Boethius** (`rationalis naturae individua substantia`): cannot fit the divine substance (individua or not).
- 945B-D (Caput XXII): **`persona divina sit divinae naturae incommunicabilis existentia`** (the Trinitarian definition; 945C). A definition for the divine persons only.
- 946A-C (Caput XXIII): `quaelibet creata persona est rationalis naturae individua substantia ... quaelibet persona increata est rationalis naturae individua existentia`.
- 946C-D (Caput XXIV): **`persona sit existens per se solum juxta singularem quemdam rationalis existentiae modum`** (the general definition, creaturely and divine; 946C, repeated 946D).

**Existentia / existere**:
- 937A-938C (Caput XI-XIII): `Nomen existentiae trahitur a verbo quod est existere` (937C); `sistere` = what pertains to substance, `ex` = what pertains to origin (`alicunde`); `Obtinentiam dico hoc loco modum quo quis obtinet quod substantialiter est, vel naturaliter habet` (937B); the three modes of existence (938A-C): from itself and from eternity; from another and from eternity; from another and in time.
- 945C: existentia = `quod substantiale quid sit et alicunde`.
- 981A (Caput XVII): `generatio ... large accipitur ... productio existentis de existente secundum operationem naturae` (crux X11 `existens de existendi` at 982D).

**Substantia / essentia / subsistentia** (Caput XX, 943B-944C): the Latin `una substantia` (Latins), the Greek `tres substantias` (Graeci), `tres subsistentias et unam substantiam`; Richard keeps `una substantia, tres personae`; `substantia` = what is common (`substantialiter`), `existentia` = what is proper (`personaliter`). Cf. 932D (`subsistentias` read as `substantias`: F222).

**Amor gratuitus / debitus** (Book V Caput XVI-XXIV, 961C-966D; the chapter titles are the evidence, the body was not summarised here): XVII `Cui conveniat in Trinitate personae solius gratuiti amoris plenitudinem possidere`; XVIII `... debiti amoris plenitudinem habere`; XIX `... tam gratuiti quam debiti`; XX no fourth person; XXII `plenitudo amoris gratuiti esse in solo dando, plenitudo debiti in solo accipiendo`, which Richard says is `operatio naturae`, not `opus gratiae` (cols 964-965); XXIII `amor summus et unus` in all (965C); XXIV no difference of love or dignity (966A). `condilectus` / `condilectio`: 923A-927C, 955, 971D-972B, 982.


## 7. Shared runs of 8 or more words with other Victorine TEI and with works live in English

Method: runs of 8+ consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11530 (with the setup patches) and every other Victorine TEI on disk (Hugh 11052-11093, Richard 11526-11556; 11530 itself excluded). Overlapping 8-grams merged. Result: **60 runs, 848 words** (`CENSUS-SHARED.tsv`). Almost all are Scripture (Rom 1:20, Rom 5:5, Rom 1:21, Mt 16:17, Act 1:11, Col 3:4) or the Jerome extract (932C `nominum proprietates, id est personas, vel ut Graeci exprimunt hypostases`, shared with Hugh 11091 at 059A and 11082 at 379C).

Two short non-Scripture runs: `et ubi locus est et ubi locus non est` (913D; 9 words; Richard, Benjamin major 11527 at 157C) and `non tam Filius a Patre quam Pater a Filio` (986A; 9 words; 11555 *Quomodo Spiritus Sanctus est amor Patris et Filii*, 1011A, whose English is live). Neither reaches excerpting length.

**One true parallel, not Scripture: `De tribus appropriatis personis in Trinitate` (11546, PL 196 992C-994D, the next work in the volume, live in English).** Eight runs of 8-67 words, 0979B-0980B here vs 0993D-0994D there: 67 words (`forma quaedam et imago summae Trinitatis exprimitur. Et quoddam nobis velut speculum proponitur, ut invisibilia Dei...`), 57, 43, 41, 40, 27, 21, 20 words. The passage is Book VI Caput XV (979B-980B) and the matching chapter of 11546: Richard writes at 979B `Libet me hoc loco repetere quod recolo me alias scripsisse`, i.e. he repeats himself. **Consequence for translators: S47 chunk 0031 (cols 977D-980B) overlaps a text whose English is already live (11546). Their sentences are Richard's own; the English of 11546 may inform terminology but is not to be copied (one translation, one home), and the stint must say so in its notes.** The `existens/existentia` terms are Richard's technical coinage across both.

Works among the matching list whose English is live in `src/english` (column `other_live_in_english` in the TSV): 11054, 11062, 11063, 11065, 11066, 11072, 11081, 11083, 11085, 11087, 11088, 11528, 11529, 11534, 11535, 11536, 11537, 11538, 11540, 11542, 11543, 11544, 11545, 11546, 11547, 11549, 11550, 11554, 11555, 11556. The quotations shared with them are Scripture: translate fresh from our own Latin; do not harmonise.
