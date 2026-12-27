# ATTRIBUTION: *Sermones centum* (idno 11103, PL 177.899-1210)

Setup agent's record. It states what the Latin and Migne's own pages show and what they do not. No modern study, edition or English translation of the work was opened; only what `PLAN.md` section 3 records is relied on. Witnesses are listed, never patched. Every figure comes from the files named beside it in F = `translate/victorine-e/` (`SERMONS.tsv`, `MANNER.tsv`, `ATTRIBUTION-TABLE.tsv`, `CENSUS-SHARED.tsv`, `SHARED-SUMMARY.tsv`).

## 1. What Migne's page, heads, notes and elenchus say

- The title leaf (a54, col. 899/900, restored by patch): the end of the previous work, then a rule, "APPENDIX / AD / HUGONIS OPERA MYSTICA.", "SERMONES CENTUM.", "PRAEFATIO." The work is **anonymous**: no author's name stands on the page, in any head, or in any sermon.
- Elenchus of the 1854 volume (a54 PDF p. 9): "APPENDIX AD OPERA MYSTICA. Sermones centum ... 899". The same elenchus lists "Priorum Excerptionum libri decem ... 191". The volume's title page says "SPURIIS ET ALIENIS IN APPENDICEM AMANDATIS": the editors put the work among the *spuria* of Hugh, not among his works.
- Migne's closing note to the *Excerptiones* (11101): "Excerptionum pars II exstat supra in Appendice ad opera exegetica; pars III, sermonibus centum constans, in Appendice ad opera mystica." So **Migne himself calls the Sermones centum "pars III" of the Excerptiones**, and says it is in the Appendix to the mystical works (our work).
- Foot of every sheet (156 sheets of a54 looked at): no foot notes, no starred notes, no marginal notes. The only notes in the TEI are Scripture locators. The `fn` layer is empty; `cn` (bare conjectures) is empty.
- Heads: 100 sermons, I-C, none missing or repeated; a feast or matter is printed in every head (see the table).

## 2. What the preface says (cols. 899-901)

- The author speaks to "fratres charissimi, sociique claustrales", "qui actionis turbationibus abrenuntiavimus" (claustral, contemplative).
- He has gathered "quaedam ... de florentissimo divinae Scripturae agro documenta", "velut apes mel de diversis floribus", and proposes to set them out "in hoc sermone".
- The preface **names no author, no house, no plan and no number of sermons**. The number appears only at the end: sermon C says (1209A) "Hoc jam centesimo ... nobis sermone in hoc libello consummato, libellum ipsum hoc sermone consummandum censemus". The author calls the whole a *libellus* (also 1199A "superius in hoc libello quodam in sermone de myrrha"), and refers back to "praecedenti sermone" (903D, 1141B, 1164B) and "in aliis sermonibus" (917D, 929D, 1047C).

## 3. The promised tenth book of part two of 11101

The *Excerptiones* preface (11101, cols. 191-192) lays out part two as fourteen books: books 1-9 on the Old Testament (the ninth is Esther, Tobit, Judith), then "Decimus sermones diversos singulos de materia sua editos", then four on the New Testament; twenty-four in all.

What the text shows about the sermons against that description:

- **"Sermones diversos singulos de materia sua editos"** fits the form: each sermon has its own theme (a feast or a matter, printed in the head), a Scripture text, and its own close. The series is of diverse matters.
- **Place in the plan.** The promised book comes after the Old Testament books and before the New Testament books of part two. Our sermons take their texts from both Testaments and from the liturgy, so on its face they are not "a book between the Testaments". The plan says one book of part two; Migne's note says a separate part III of a hundred sermons; the sermons themselves say "libellus". These three do not agree, and the text cannot settle which is the author's own plan. **RULING needed** (see SETUP.md).
- **Overlap with the *Excerptiones* text.** Only **175 words** of the sermons stand in runs of 8 or more words with 11101 (sermon LXI 66, LXX 98, XLIX 11). The sermons are not cut out of the *Excerptiones* of part one or two as published.
- **Overlap with 90021 (Posteriores excerptiones, the part-two text we have live in English).** About **5,450 words** of the sermons (about 4.4 per cent) agree in runs with 90021, but it is not spread: sermons I-XXVII share 91 words, sermons XXVIII-XXXVIII share about 2,240, sermons XXXIX-C about 3,120. The big runs are sermons XXVIII-XXX (the Matthew and Luke material, 90021 cols. 763-766 and 800-804), LXI (the six days, 636-637), LXII and LXXI (the Ark, 672-673), and LXXXVIII-XC (658-660, 710-718). This is a **shared text, and the direction is not told by the text**: the sermons might draw on the Allegories, the Allegories might draw on the sermons, or both on one source. Listed as witnesses, not patched.
- **Esther, Tobit, Judith.** The sermons on Judith (LXXXV-LXXXVII, headed "tertius, ex eodem libro Judith") and Esther (XCI-XCIII, "ex eodem libro Esther") fall exactly where book nine of part two (Esther, Tobit, Judith, Maccabees) lies. Sermons on Balaam (LXXV-LXXX), the Ark (LXII), the six days (LXI) and Absalom and David (LIX) also treat matter that 90021 treats in its Old Testament books; the order was not tested. Whether this means "the tenth book" or only a shared way of reading those books is **not shown** by the text.
- **The break at sermon XXVIII.** The sermons close in three ways (from `MANNER.tsv`): I-XXVII (27 sermons) all end "qui vivit et regnat (per omnia saecula saeculorum. Amen / etc.)"; from XXVIII to XXXVIII (11) every sermon ends "Quod nobis praestare dignetur Jesus Christus Dominus noster, qui est Deus benedictus in saecula. Amen"; XXXIX-C use "Quod nobis praestare dignetur ..., etc." with the full "Deus benedictus" ending in about a third. Sermons I-XXVII average 864 words, XXVIII-C average about 1,400; address words ("fratres", "charissimi", "vos") are 5.2 per 1000 words in I-XXVII, 4.0 in XXVIII-XXXVIII, 2.8 in XXXIX-C; and I-XXVII share almost nothing with 90021 while XXVIII-XXXVIII share 14.6 per cent of their words with it. **The collection is not of one manner.** A first block (I-XXVII) differs from the rest at the same point where the 90021 overlap begins. The text shows the break; it does not tell whether it means a second hand, a second stage, or a compiler joining two series.
- **Dating and place.** The sermons cite Augustine, Gregory, Jerome, Ambrose, Bede, Isidore, Peter Lombard and Bernard (see `CENSUS-AUTHORITIES.tsv`, `FATHERS.tsv`; 1 mention of Bernard by name). Third-party runs include Bernard (about 1,400 words from the Cantica sermons) and Lombard (about 430). So the text is after Bernard.
- **House.** Three sermons are for St Augustine's feast (XXV, LXXXIV, XCIX). In LXXXIV the author says "beatus Augustinus, cujus hodie solemnia celebramus" and, of the judgment, "beatus Benedictus pro suis monachis; beatus Augustinus pro suis clericis" (1165B); in XCIX "Dicit autem sanctus Augustinus in Regula nostra ... quae in nostra professione specialiter continentur" (1206C-D): Augustine's Rule is "ours", and obedience and continence are named as what "our profession" contains. Sermon L has an anecdote of a priest of the province of Sens told by "abbate nostro" (1042D), and "Aderam ego" for a priest who entered a Cistercian monastery (1043B); LIII speaks of "summo praelato, scilicet abbati" (1051C); XLII-XLV speak of cloister, chapter, choir, dormitory, refectory ("conventum"); LXII says "domo nostra" (1091B); XIII lists "canonici regulares, monachi, eremitae". So the author is **a canon regular or someone who lives under Augustine's Rule in a house with an abbot** (the abbey of St Victor had an abbot). The text names no house, no Hugh, no Richard, no Paris, and **no feast of St Victor**; no sermon is for a Victorine occasion. So it shows an Augustinian cloister and an abbot; it does **not** show St Victor.
- **First person.** The first-person column counts 275 words in all, over 100 sermons: almost all of it is the plural hortatory "nos" (diximus, videamus); the singular appears in a few anecdotes ("aderam ego", "ut credo").
- **Which sermons could be a promised book of "sermones diversos singulos de materia sua editos"?** By the plan's wording any of the hundred; by the evidence of the text, the best candidate is **the whole collection read as one *libellus* of a hundred sermons** (the preface and the last sermon speak of it as one booklet, with a hundredth sermon closing it). If the plan means a book *inside* part two with its own length, the nearest fit by manner and by the 90021 overlap would be the block from XXVIII on, which is the block built on the same stuff as the part-two Allegories, while sermons I-XXVII (liturgical, short, almost no overlap) would not belong. This is a **reading of the evidence, not a proof**; the rulings are in SETUP.md.

## 4. Table by sermon

Columns: address = words of address (fratres, charissimi, dilectissimi, o homo, vos); 1st pers. = first-person words; close = V, B or Q as defined in `ATTRIBUTION-TABLE.tsv`; the last four columns are words in runs of 8 or more shared with the named file (11052 rest = the part of 11052 that is not the 90021 span; `CENSUS-SHARED.tsv` has every run).

| no | head (our file) | words | address | 1st pers. | close | 11101 | 90021 | 11052 rest | 11082 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | SERMO PRIMUS In Dedicatione ecclesiae historice. | 752 | 5 | 1 | V | 0 | 11 | 0 | 0 |
| 2 | SERMO II. In Dedicatione ecclesiae tropologice. | 805 | 2 | 14 | V | 0 | 0 | 0 | 0 |
| 3 | SERMO III. Dedicatione Ecclesiae anagogice. | 892 | 3 | 0 | V | 0 | 0 | 0 | 0 |
| 4 | SERMO IV. In Nativitate beatae Mariae. | 1296 | 10 | 0 | V | 0 | 0 | 0 | 0 |
| 5 | SERMO V. In adventu Domini. | 768 | 7 | 3 | V | 0 | 0 | 0 | 0 |
| 6 | SERMO VI. In festo cujuslibet sancti. | 602 | 5 | 0 | V | 0 | 0 | 0 | 0 |
| 7 | SERMO VII. In festo Apostolorum. | 714 | 3 | 3 | V | 0 | 0 | 0 | 0 |
| 8 | SERMO VIII. In festivitate cujuslibet sancti. | 703 | 3 | 0 | V | 0 | 0 | 0 | 0 |
| 9 | SERMO IX. n festivitate Conceptionis B. Virginis, sed magis in d | 651 | 3 | 2 | V | 0 | 0 | 0 | 0 |
| 10 | SERMO X. De timore Dei. | 1138 | 12 | 1 | V | 0 | 13 | 0 | 0 |
| 11 | SERMO XI. De spirituali sanitate. | 737 | 5 | 13 | V | 0 | 20 | 0 | 8 |
| 12 | SERMO XII. De spiritualibus montibus et arboribus Israel. | 489 | 3 | 1 | V | 0 | 0 | 0 | 0 |
| 13 | SERMO XIII. In anno novo. | 590 | 1 | 3 | V | 0 | 0 | 0 | 0 |
| 14 | SERMO XIV. In synodo, aut in festo confessorum sacerdotum, de ve | 606 | 5 | 0 | V | 0 | 0 | 0 | 0 |
| 15 | SERMO XV. In LXX. De vinea Dominica. | 460 | 4 | 1 | V | 0 | 0 | 0 | 0 |
| 16 | SERMO XVI. In festo martyrum. De spirituali agricultura. | 529 | 2 | 0 | V | 0 | 0 | 0 | 0 |
| 17 | SERMO XVII. In Epiphania Domini. | 532 | 1 | 0 | V | 0 | 0 | 0 | 0 |
| 18 | SERMO XVIII In Annuntiatione Dominica. | 663 | 10 | 0 | V | 0 | 0 | 0 | 0 |
| 19 | SERMO XIX. De uno quovis confessore. | 521 | 3 | 1 | V | 0 | 0 | 0 | 0 |
| 20 | SERMO XX. De qualibet fideli anima. | 360 | 1 | 0 | V | 0 | 0 | 0 | 0 |
| 21 | SERMO XXI. De membris humanis. | 690 | 3 | 0 | V | 0 | 0 | 0 | 0 |
| 22 | SERMO XXII. De populo et terra Domini. | 1079 | 3 | 1 | V | 0 | 0 | 0 | 0 |
| 23 | SERMO XXIII. Ad sacerdotes in synodo. | 2074 | 11 | 2 | V | 0 | 0 | 0 | 0 |
| 24 | SERMO XXIV. In Nativitate Domini. | 1420 | 5 | 2 | V | 0 | 0 | 0 | 11 |
| 25 | SERMO XXV. In festivitate cujuslibet sancti, et praecipue August | 544 | 0 | 0 | V | 0 | 0 | 0 | 0 |
| 26 | SERMO XXVI. De antiquo Judaeorum populo, et hodiernis justis. | 2294 | 8 | 2 | V | 0 | 17 | 0 | 36 |
| 27 | SERMO XXVII. In festivitate Paschali, et corporis Christi. | 1426 | 4 | 0 | V | 0 | 30 | 0 | 19 |
| 28 | SERMO XXVIII. In festo Omnium Sanctorum. | 1456 | 8 | 2 | ? | 0 | 1012 | 0 | 0 |
| 29 | SERMO XXIX. De homine a legione possesso. | 892 | 2 | 1 | B | 0 | 582 | 0 | 0 |
| 30 | SERMO XXX. In festivitate unius confessoris. | 769 | 3 | 7 | B | 0 | 565 | 0 | 0 |
| 31 | SERMO XXXI. De tabernaculis filiorum Israel. | 1241 | 1 | 4 | B | 0 | 0 | 0 | 0 |
| 32 | SERMO XXXII. De apostolis, vel aliis praedicatoribus. | 1535 | 7 | 1 | B | 0 | 0 | 0 | 0 |
| 33 | SERMO XXXIII. In Annuntiatione Dominica. | 1863 | 9 | 5 | B | 0 | 0 | 0 | 0 |
| 34 | SERMO XXXIV. In nativitate, vel Assumptione beatae Mariae semper | 770 | 6 | 0 | B | 0 | 0 | 0 | 0 |
| 35 | SERMO XXXV. De quolibet confessore episcopo, aut alioqui populi  | 2607 | 15 | 6 | B | 0 | 34 | 0 | 377 |
| 36 | SERMO XXXVI. In Epiphania Domini. | 1212 | 2 | 10 | B | 0 | 0 | 0 | 324 |
| 37 | SERMO XXXVII. De sacrificiis, et holocaustis et oblationibus, et | 1289 | 5 | 2 | B | 0 | 47 | 0 | 85 |
| 38 | SERMO XXXVIII. De Babylone, id est saeculari conversatione per s | 1719 | 4 | 4 | ? | 0 | 0 | 0 | 11 |
| 39 | SERMO XXXIX. De civitate sancta Jerusalem secundum sensum tropol | 1611 | 6 | 3 | Q | 0 | 0 | 0 | 0 |
| 40 | SERMO XL. De custodibus Jerusalem civitatis sanctae. | 1425 | 5 | 4 | B | 0 | 10 | 0 | 0 |
| 41 | SERMO XLI. In Purificatione beatae Mariae semper Virginis de pur | 1121 | 2 | 0 | B | 0 | 14 | 0 | 0 |
| 42 | SERMO XLII. In purificatione B. Mariae, de purificatione Ecclesi | 1163 | 5 | 1 | Q | 0 | 0 | 0 | 0 |
| 43 | SERMO XLIII. In Septuagesima, aut alio poenitentiae tempore, de  | 1238 | 6 | 4 | B | 0 | 27 | 0 | 0 |
| 44 | SERMO XLIV. In medio Quadragesimae, de Jerusalem pro sancta Eccl | 1772 | 7 | 9 | Q | 0 | 0 | 0 | 0 |
| 45 | SERMO XLV. De cella vinaria per allegoriam accepta pro Ecclesia. | 1810 | 10 | 10 | ? | 0 | 0 | 0 | 0 |
| 46 | SERMO XLVI. In Assumptione beatae Mariae. | 835 | 2 | 0 | Q | 0 | 0 | 0 | 55 |
| 47 | SERMO XLVII. In Assumptione beatae Mariae semper Virginis. | 1148 | 2 | 3 | Q | 0 | 0 | 0 | 0 |
| 48 | SERMO XLVIII. In natali Domini. | 2043 | 5 | 3 | Q | 0 | 0 | 0 | 0 |
| 49 | SERMO XLIX. In Circumcisione Domini. | 2047 | 9 | 1 | Q | 11 | 0 | 0 | 52 |
| 50 | SERMO L. De quibuslibet apostolis. | 1676 | 7 | 3 | ? | 0 | 0 | 0 | 10 |
| 51 | SERMO LI. In Septuagesima. | 1232 | 4 | 2 | Q | 0 | 0 | 0 | 0 |
| 52 | SERMO LII. Item in Septuagesima. | 922 | 3 | 0 | B | 0 | 33 | 0 | 0 |
| 53 | SERMO LIII. De confessione facienda, et votis reddendis. | 3329 | 16 | 7 | B | 0 | 0 | 0 | 642 |
| 54 | SERMO LIV. In Quadragesima. | 1265 | 5 | 1 | B | 0 | 10 | 0 | 0 |
| 55 | SERMO LV. In festo beatae Mariae. | 1289 | 2 | 9 | B | 0 | 118 | 10 | 0 |
| 56 | SERMO LVI. De anima obediente. | 2411 | 7 | 11 | B | 0 | 43 | 0 | 0 |
| 57 | SERMO LVII. De quolibet praelato, vel doctore. | 1522 | 3 | 5 | ? | 0 | 0 | 0 | 0 |
| 58 | SERMO LVIII. Quod significent necessaria vitae humanae. | 1773 | 3 | 2 | B | 0 | 17 | 0 | 0 |
| 59 | SERMO LIX. De Absalon significante Judaeos, et de David signific | 1731 | 2 | 4 | B | 0 | 0 | 0 | 0 |
| 60 | SERMO LX. De omnibus sanctis. | 1903 | 3 | 4 | B | 0 | 0 | 0 | 0 |
| 61 | SERMO LXI. De operibus sex dierum. | 1115 | 7 | 0 | B | 66 | 312 | 0 | 88 |
| 62 | SERMO LXII. De arca Noe. | 852 | 6 | 4 | B | 0 | 74 | 0 | 0 |
| 63 | SERMO LXIII. De Gedeone in nativitate Domini. | 2446 | 7 | 9 | Q | 0 | 26 | 0 | 0 |
| 64 | SERMO LXIV. De apostolis Petro et Paulo. | 1875 | 3 | 3 | B | 0 | 65 | 0 | 11 |
| 65 | SERMO LXV. In nativitate beatae Mariae. | 1254 | 3 | 5 | B | 0 | 0 | 0 | 0 |
| 66 | SERMO LXVI. De Deo laudando, in festo cujuslibet sancti. | 1085 | 2 | 1 | B | 0 | 0 | 0 | 0 |
| 67 | SERMO LXVII. De quatuor regum adversus quinque reges pugnantium  | 868 | 4 | 0 | Q | 0 | 0 | 0 | 0 |
| 68 | SERMO LXVIII. De octo terris diversarum rerum plenis moraliter. | 1435 | 3 | 2 | B | 0 | 19 | 0 | 24 |
| 69 | SERMO LXIX. In Ascensione Domini, de laudando Deo per omnem crea | 2148 | 5 | 1 | Q | 0 | 0 | 0 | 131 |
| 70 | SERMO LXX. In die Pentecostes | 1622 | 13 | 1 | ? | 98 | 193 | 0 | 282 |
| 71 | SERMO LXXI. De apostolis et aliis praedicatoribus. | 1181 | 3 | 0 | Q | 0 | 527 | 0 | 0 |
| 72 | SERMO LXXII. In anno novo, vel in festo sancti Joannis Baptistae | 2197 | 4 | 1 | Q | 0 | 0 | 0 | 0 |
| 73 | SERMO LXXIII. In festo sancti Joannis Baptistae. | 912 | 2 | 0 | Q | 0 | 0 | 0 | 0 |
| 74 | SERMO LXXIV. In festo ejusdem sancti Joannis Baptistae. | 705 | 4 | 3 | Q | 0 | 0 | 0 | 0 |
| 75 | SERMO LXXV. De Balaam, et filiis Israel in festo quorumlibet san | 1292 | 2 | 4 | B | 0 | 0 | 0 | 0 |
| 76 | SERMO LXXVI. Ex verbis ejusdem Balaam in festo quorumlibet sanct | 1167 | 2 | 8 | Q | 0 | 26 | 0 | 0 |
| 77 | SERMO LXXVII. In festo quorumlibet sanctorum de ejusdem Balaam v | 1566 | 4 | 5 | B | 0 | 0 | 0 | 0 |
| 78 | SERMO LXXVIII. In festo quorumlibet sanctorum, de tertia benedic | 1342 | 3 | 3 | Q | 0 | 0 | 0 | 20 |
| 79 | SERMO LXXIX In festo quorumlibet sanctorum. De eadem tertia bene | 1665 | 2 | 3 | Q | 0 | 8 | 0 | 0 |
| 80 | SERMO LXXX. De eadem historia, et benedictione Balaam. In festo  | 1114 | 1 | 8 | Q | 0 | 0 | 0 | 0 |
| 81 | SERMO LXXXI. In festo S. Gregorii de candelabro, de quo Exod. XX | 1552 | 2 | 4 | Q | 0 | 0 | 0 | 0 |
| 82 | SERMO LXXXII. In festo Omnium Sanctorum.--Expositio tropologica  | 1214 | 2 | 1 | Q | 0 | 0 | 0 | 0 |
| 83 | SERMO LXXXIII. In festo Omnium Sanctorum.--Expositio anagogica p | 1157 | 1 | 2 | B | 0 | 14 | 0 | 8 |
| 84 | SERMO LXXXIV. In festo sancti Augustini. De perfectione et gaudi | 1398 | 2 | 4 | Q | 0 | 0 | 0 | 58 |
| 85 | SERMO LXXXV. In festo sancti Michaelis primus.--Ex historia libr | 1253 | 3 | 0 | Q | 0 | 0 | 0 | 0 |
| 86 | SERMO LXXXVI. In festo sancti Michaelis secundus.--Item ex libro | 1091 | 2 | 1 | Q | 0 | 0 | 0 | 0 |
| 87 | SERMO LXXXVII. In festo sancti Michaelis tertius.--Ex eodem libr | 958 | 1 | 0 | B | 0 | 0 | 0 | 0 |
| 88 | SERMO LXXXVIII. De mandato dilectionis. | 692 | 6 | 0 | Q | 0 | 401 | 0 | 0 |
| 89 | SERMO LXXXIX. In prima Dominica Quadragesimae. | 1039 | 0 | 0 | Q | 0 | 646 | 0 | 0 |
| 90 | SERMO XC. In purificatione beatae Mariae. | 659 | 0 | 0 | Q | 0 | 483 | 0 | 0 |
| 91 | SERMO XCI. De spirituali Christi convivio primus.--Ex libro Esth | 1080 | 2 | 4 | Q | 0 | 8 | 0 | 0 |
| 92 | SERMO XCII. De spirituali Christi convivio secundus.--Ex eodem l | 879 | 2 | 0 | Q | 0 | 0 | 0 | 0 |
| 93 | SERMO XCIII. De spirituali Christi convivio tertius.--Ex eodem l | 1166 | 4 | 2 | Q | 0 | 36 | 0 | 0 |
| 94 | SERMO XCIV. In die sancto Paschae. | 1589 | 5 | 7 | Q | 0 | 0 | 0 | 22 |
| 95 | SERMO XCV. De mensa propositionis ex libro Exodi ad laudem sacra | 1422 | 1 | 0 | Q | 0 | 0 | 0 | 0 |
| 96 | SERMO XCVI. De quolibet sancto. | 941 | 1 | 0 | Q | 0 | 0 | 0 | 0 |
| 97 | SERMO XCVII. In festo sancti Joannis Baptistae. | 569 | 0 | 0 | B | 0 | 0 | 0 | 0 |
| 98 | SERMO XCVIII. In Ascensione Domini. | 1062 | 0 | 0 | Q | 0 | 0 | 0 | 10 |
| 99 | SERMO XCIX. In festo sancti Augustini. | 695 | 3 | 6 | Q | 0 | 12 | 0 | 0 |
| 100 | SERMO C. In festo sanctae Crucis. | 838 | 5 | 5 | B | 0 | 0 | 0 | 0 |


## 5. What the review of the edition says (coordinator, 2026-12-27)
R. Javelet, review of J. Châtillon's edition (Vrin, 1958), *Revue des sciences religieuses* 35 (1961) 68-69, read in full on Persée. The part after the first ten books holds a commentary on the historical books of the Old Testament, then **27 sermons**, then commentaries on the Gospels; the 27 are "identiques aux vingt-sept premières pièces de la collection *Sermones centum*". The two manuscripts of the *Sermones centum* have from the *Liber* only the first 27 sermons and nos. 28-30, 88-90. (These six are the sermons whose text stands as chapters in our 90021: § 3.) So the tenth book promised in the prologue = sermons I-XXVII, and our setup saw the same break from the text alone. The review does NOT say who wrote sermons XXVIII-C, gives no date and no grounds for Richard's authorship.

## 6. A thread across the break (S159; checked by the coordinator in the Latin, 2026-12-27)
XXXVI (0990D), in the second series, on myrrh: "Hujus quoque, ut **in alio quodam sermone digessimus**, diversae sunt species": grief, fear, compunction, confession, satisfaction, compassion ... Sermon XVII (0932B-0933A), in the first series, has these: grief, fear, compunction, confession, satisfaction, in the same order (then exercise, labor, subjection, compassion, passion). XCVI (1199A): "superius in hoc libello quodam in sermone de myrrha ... plurima diximus". By word search no other sermon divides myrrh into kinds. So the preacher of the second series speaks of one of the 27 as his own. That is a claim made in the text, not a proof: a compiler could write "we". Other cross-references: 0048 (1024B-C), 0057, 0079 (1106B, the trumpets), 0081, 0119.

## 7. Date (S160, coordinator)
XL (1004A-B) quotes "the venerable and praiseworthy Bernard of Clairvaux, in the book *On Consideration*" (written about 1148-1153), without calling him saint (canonized 1174). So the sermon is after about 1150, and nothing in the title given him points past 1174. Richard died in 1173.

## 8. The house, from XLII-XLV (S161; `reports/S161.md` has the list with columns)
Six common places (refectory, labor, cloister, choir, dormitory, chapter, 1017B-C); the chapter of faults (1018A-1019C). **1018D uses the words of Augustine's Rule without naming it:** "etiamsi non abscesserit, de societate projiciatur. Nec hoc fit crudeliter, sed misericorditer, ne contagione pestifera plurimos perdat". With XCIX ("in Regula nostra", 1206C-D): a house under Augustine's Rule. 1023D repeats a sentence of XXIV (first series). No house, abbot or saint is named here.

## 9. "Our masters" (S162; checked by the coordinator)
XLVII (1030C): through cognition and the rest, "**secundum magistrorum nostrorum assertionem** in nobis divina reformatur **imago**; per ista [dilection and the rest] divina **similitudo**". This is Hugh, *De sacramentis* I, VI, 2 (11082, 0264C-D): "imago secundum cognitionem veritatis, similitudo secundum amorem virtutis". The same teaching stands in the first series (XXIII, 0942A) and in the *Book of Selections* (11101, 0193A). So the preacher of the second series counts a doctrine of Hugh's as that of "our masters": the strongest sign in the text that he is of Hugh's school. It names nobody, and others may have taught it. XLIX (1036C): "we who live in a congregation, and have professed community, chastity, obedience". XLVI (1024C) cites XXXIV (0980C).

## 10. "Our abbot" (S163; read by the coordinator)
L (1042D-1043B): "a thing that is recent, which we know most certainly, since **our abbot told it to us and wrote it**": a priest of the province of Sens confessed to his archbishop, "alone to the archbishop alone"; "I was present" is most plainly the abbot's own word (*Ait itaque*). So the abbot of the house stood close enough to an archbishop (of Sens, by the sense) to be present. LIII (1051C): graver sins go "to our highest prelate, namely the abbot". L (1042B-C): preacher and hearers are priests and deacons. The sermon is WRITTEN ("rem vobis recentem scribimus"). No name.

## 11. "Our prelate, and would that he may be Gideon, not Abimelech" (S166; coordinator, 2026-12-27)
LXIII (1095B-C, 1096B): "we have also **our prelate**, who discharges his [Christ's] office in his place ... **Qui utinam sit Gedeon, non Abimelech** ... nos utinam habeamus Gedeonem". Abimelech: "a prelate reprobate and iniquitous, who seeks the things that are his own ... destroys his brothers through his hardness". So the preacher is not the prelate of the house, and he is not at ease about him. (LVII, 1072D-1073A: a bad prelate is to be borne with. XL: the ape on the temple.)
**What Migne prints about the abbots of Saint Victor in Richard's last years** (read in the files):
- Alexander III to the canons of Saint Victor (11589, PL 200, 876D-877A): abbot **Ervisius** has resigned, "**cujus culpa** status ejus fuerat in parte non modica **deformatus**"; the archbishops of Bourges and **Sens** had worked for the reform; the canons have elected Guarinus.
- William, archbishop of **Sens** and legate (11753, PL 209, 826C-827A), to the bishop of Paris: "brother E., once abbot of Saint Victor", by his "disordered acts" brought the Church and all the brothers into ruinous confusion; "**cum sanctos, qui secum erant, pro viribus impugnaverit, et sanctitatem persecutus fuerit**". The same archbishop to the abbot and chapter before that (826A-B): he will come "not with a father's blows, but a mother's words".
So at Saint Victor the wish would have had a plain meaning, and L (an abbot present with an archbishop, in the province of Sens) fits the same house. **It is a fit, not a proof:** the wish is a commonplace, no name is given, and the date of LXIII is unknown.
1091B-C: "in our own third story or upper room, that is, in our house". 1105A "let us turn our pen": written sermons.

## 12. The order (S167)
LXX (1123A): "our Fathers, namely the holy apostles, **from whose acts our order has been taken**": the canons regular's account of themselves. LXVII (1115B) quotes Augustine's Rule under Augustine's name. LXIX (1118A): Psalm 148 every night of the year; "ours, specially, is the ministry of praising the Lord". LXVI cites XL (1106B, trumpets) and 1112C cites XXXIV.

## 13. Hugh's definition, and the house by the noise (S168; checked by the coordinator)
- LXXII (1131A-B) gives thought, meditation and contemplation in the words of **Hugh, *Homilies on Ecclesiastes*** (11065, 0116D-0117A), almost unchanged, without a name. **Richard quotes the same definition of contemplation in *Benjamin Major* I, IV** (11527, 0067D) as that of "that chief theologian of our time".
- 1131B: "what it [contemplation] is, as regards experience, I do not know at all." "Rams too we are not, because we do not lead the Lord's flock": he and his hearers are not prelates.
- **1130C-D:** "we ... who are far removed from the desert, and almost joined to the world"; "we dwell ... between the boundary of the spiritual life, and the boundary of the worldly life. We hear ... the games, shouts, songs, and tumults of men". A house at the edge of a town. (Saint Victor stood outside the walls of Paris.)
- 1127B: Carthusians, Cistercians, Premonstratensians, Grandmont as the hermits of "today": others, not his own order.
- 1129C-1130B: the rich abbot next door, the poor monk who gets eggs, the sick brother with no power in the house: abuses in his own house.

## 14. Richard's own commentary on the Apocalypse (S170; measured by the coordinator)
LXXXV (1171B-1172B), on Michael and the dragon, has **332 words in runs of ten or more in common with Richard, *On the Apocalypse*** (11552; live), and not the verse only: the exegesis too, sentence after sentence ("in coelo, id est in Ecclesia"; "sed vincitur, quia praedestinatis ad vitam etiam malum in bonum cooperatur"; "draco per ardorem invidiae, magnus per excellentiam superbiae, serpens per astutiae calliditatem, antiquus per peccandi veternam consuetudinem"). It is not named as borrowed. **36 eight-word probes were run over all 5,276 PL files: the exposition stands in these two texts and in no third** (others have the verses only). In all the *Sermones* share 868 words with 11552 (LXXXV 332, LXX 98, LXIX 42 ...). Richard's authorship of the commentary is not in doubt. Who used whom, the text does not show; either Richard used himself, or a man of his house used him.
LXXXII (1162A-1163A): subjects who do not hold back a bad prelate, "but with reverence", share his guilt: beside LXIII.
LXXXIII (1165B): "blessed Benedict for his monks; blessed Augustine for his clerics".

## 15. The end of the book (S172)
XCIX (1206C-D): "Now Saint Augustine says **in our Rule**, or rather the Holy Spirit says by his tongue ... continence, obedience, community, which are specially contained in **our profession**." C (1209A-1210A): "This hundredth sermon ... being now consummated by us in this little book". XCV (1192C): his method: "we hunt certain senses, as it were new and more rarely heard ... and dispense them to our hearers in a certain new and unaccustomed manner of speaking". XCVI (1199A) cites a sermon on myrrh "above in this little book": XVII fits best. XCIV (1193D-1194D) is mostly Odo of Cluny (9426), unnamed: "in our times" there is Odo's.
