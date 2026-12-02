# Boethius, *Confessio fidei* (PL 64.1333A–1338C), cruces

Two chunks, translated 2026-12-02 in the single A4 Opus stint (plate read, notes, re-chunk, anchors, translation, verify).
`verify-english.mjs 7779`: OK (one warning: 0001 ratio 1.61, a short chunk whose Latin is dense participial narrative; no padding).

**Apparatus fired: 2 `[nt:]` (Migne's two asterisk foot notes, one per chunk) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]`.**

**Plate: every page read this stint, word by word.** Our copy `raw/scans/pl064/pl064.pdf` (archive.org `patrologiaecurs16goog`),
PDF page = (column + 35)/2, corners first: p684 (133[3, last digit worn so it reads like 5] / [1]334), p685 (1335 / 1336),
p686 (1337 / [1]338); p687 (1339 / 1340) viewed only to confirm the bounds. 300 dpi for the text, 600 dpi for the Greek of the
second note. Second witness `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, PDF page = (column − 13)/2, re-calibrated on the
printed corners for these columns: p660 = 1333/1334, p661 = 1335/1336, p662 = 1337/1338 (a different setting: line breaks differ,
notes keyed (a)). **Our TEI agrees with the plate at every word on all three pages.** No TEI patch is proposed. Reads in
`data/briefs/7779-PLATE-READS.json`.

## Titles (reported, NOT changed)

- **Plate head (p684, mid-page, under the tail of the preceding work):** `AN. MANL. SEV. BOETII` / `* BREVIS FIDEI CHRISTIANÆ COMPLEXIO.`, with Migne's raised asterisk before BREVIS keyed to the authorship note.
- **Running heads:** p684 `AN. MANL. SEV. BOETII CONFESSIO FIDEI.`; p685 `AN. MANL. SEV. BOETII`; p686 `LIBER DE PERSONA ET NATURIS DUABUS.` (the next work's, which begins mid-page on p686).
- **Our TEI / works.json:** *Confessio fidei*, apparently from the p684 running head. The English head renders our TEI head ("Confession of Faith") and nothing was retitled. The authorship note quotes Trithemius as calling it *de Fide*. The brief calls it *Opuscula sacra* VI; in the usual numbering of the tractates *De fide catholica* is IV. Nothing on the plate numbers it. Wilson decides the site title.

## Migne's notes (both asterisk layer, both `[cn: * | …]` in the Latin with a translated `[nt:]`)

1. **p684, at the work's title (col 1333).** The attribution note, quoted exactly as our copy prints it:
   *Opusculum hoc, quod nunc primum publici juris facimus, Boetii esse, ipse orationis stylus et mysteriorum religionis Christianæ series compendiosa sic confirmant, ut addere minime necesse sit exstare ejus nomine illud in meo, Fossatensi, Regio et S. Victoris codicib., ut eos taceam ex quibus idem jam olim monuerat Tritemius, qui librum de Fide vocat.* (*de Fide* in italic.)
   Our copy prints *S. Vjctoris* with a sunk *i*; the second witness prints *Victoris* cleanly and the TSV carries *Victoris*. *Tritemius* is printed so on both witnesses and is carried. Our TEI has no title line, so the note sits at our head, `## [cn: * | …] Confessio fidei` (the 7790 precedent). The "we" and "my manuscript" are the first editor's voice, which Migne reprints.
2. **p686, col 1338C, at *cibus, opus \*, laus perpetua Creatoris*.** A long note on the heavenly *opus* of praise (Athanasius; Junilius Africanus; Epictetus in Arrian, in Greek with Migne's Latin version). Set mid-page, under the last line of the work and above the title of *Liber de persona et duabus naturis*; it runs from the foot of col 1337 into col 1338. Transcribed whole; the Greek was read at 600 dpi on our 1-bit copy and checked word by word against the second witness.
   - Our copy prints **αἶνος ὔπαυστος** (υ with the smooth breathing and acute that belong to ἄπαυστος); the second witness prints **ἄπαυστος**. The TSV and the Latin `[cn:]` carry our copy's form; the English `[nt:]` carries the Greek as printed and translates Migne's Latin version (*laus … indefessa*), which is unaffected.
   - **ἐφόσου ἂν δίδοται** is printed so on BOTH witnesses and carried as printed.
   - Our copy's mark after the first κύκνος reads at 600 dpi as a stop; it is a comma that lost its tail (comma on the second witness, and *deseram,* in the same block shows the same wear). Carried as a comma.
   - Small press differences between the two printings (second witness *et Τί γὰρ*, *εἰμι·*, no stop after the second κύκνου) are not ours to choose between; the TSV follows our copy.
   - In the English `[nt:]` the Greek stays Greek (7792's convention for Greek in this volume) and each Greek passage is followed by the English of Migne's own italic Latin rendering.

`inject-plate-notes.mjs 7779 --dry-run`: 2 injected, 0 skipped. Re-chunk placed both (`[cn: *` after `##` in 0000; after *opus* in 0001).

## §0 · GLOSSARY: one English rendering per term

| Latin | English | note |
|---|---|---|
| *fides* | faith | |
| *substantia* / *natura* | substance / nature | kept apart throughout |
| *persona* | person | |
| *genitus* / *generans* / *generatio* | begotten / begetting / generation | |
| *processio*, *procedere* | procession, proceed | |
| *progenies* | progeny | |
| *coaeternus* | coeternal | |
| *Unigenitus* | Only-begotten | |
| *auctoritas* | authority | |
| *instrumentum* (*vetus instrumentum*) | instrument (the old instrument) | kept distinct from *Testamentum* "Testament" |
| *instructio* | instruction | 1333C and 1338A |
| *informo*, *informatio* | inform, information | 1333C, 1338A, 1338B |
| *religio* | religion | |
| *Conditor* / *Creator* / *auctor* / *formator* | Maker / Creator / author / fashioner | four printed words, four renderings |
| *fabricare* | to build | |
| *sacramentum* | sacrament | *futuri sacramenti* (twice) and *medicinalia sacramenta* |
| *praevaricatio*, *praevaricator* | transgression, transgressor | |
| *poena* / *supplicium* | penalty / punishment | kept apart |
| *meritum (naturae)* | merit (of nature) | |
| *gratia* | grace | |
| *contumacia* / *pervicacia* | contumacy / stubbornness | |
| *historialis* / *allegoricus* | historical / allegorical | |
| *traditio* | tradition | |
| *supernus* | supernal | |
| *Scripturae* (1335C *divinarum Scripturarum*, 1338A) | the Holy Scriptures, the Scriptures | style Pattern 3 |
| Names | Moses, Pharaoh, Noah, Judah, Jerusalem (*Hierosolyma*), **Jesus the son of Nave** | the corpus's usual English forms; *Jesu filio Nave* kept as printed, not "Joshua son of Nun" |

## Cruces

- **1333C *Quis sit tantum processionis istius modus ita non possumus evidenter dicere*.** *tantum* sits awkwardly; rendered "simply" (we are simply not able). Not emended; both negations carried (*non possumus … non potest*).
- **1333C *Haec autem ut credantur, vetus ac nova informat instructio*.** No object is printed for *informat*; "[us]" supplied.
- **1334C *ei quoque divinitatem promittens adfuturam*.** *ei* has no gender in Latin; the nearest antecedent is *comparem* (the consort), and Genesis has the serpent speak to the woman, so "her". A reader who refers *ei* to the man loses nothing of the argument.
- **1335B *humanum genus … erupit …, qui felicitatem Paradisi … perdiderat*.** Masculine *qui* after neuter *genus* (sense agreement with man). No English exponent; Pattern 9, no marker. The relative is moved next to "the human race" so it cannot attach to "misery".
- **1335B–C, segmenter.** `mark-sentences` did not break before *[1335C] Impletus est* (column mark after the stop); the English repeats `⟦s6⟧` for the two sentences.
- **1335D *Idem quoque duodecim patriarchas*.** No verb printed; "[begot]" supplied from *genuit* in the sentence before.
- **1335D *transigendi causa*.** Elliptical ("for the sake of getting through [a time]"); rendered "for the sake of passing [the time]".
- **1335D–1336A *multitudo concrescens coeperunt*.** Singular subject, plural verb (sense agreement). Rendered so the plural is visible ("the multitude growing …, they began"), not smoothed.
- **1336A *Postea igitur, pro eorum egressione … Aegyptus plagis vastata est*.** The plagues are told after the crossing of the Red Sea. Rendered in the printed order.
- **1336A *venit per deserta eremi*.** Singular verb without an expressed subject (the army or people); "it came".
- **1336B *perventumque est per eam civitatem quae nunc Hierosolyma vocatur*.** Impersonal passive with *per*; "they made their way through to that city".
- **1336C *per hominem Deum*.** Literally "through man God"; rendered "through the God-man".
- **1336D *atque hominis factus est idemque Dei filius*.** No noun after *hominis*; "he was made [the son] of man, and the same [is] the son of God". *filius* is lower case on the plate here (cf. *Dei Filius* 1336D above); the English uses lower case to match.
- **1338A *resurrectura corpora nostra, praeter corruptionem ad regna coelestia pollicetur*.** No verb of motion; "[shall come]" supplied.
- **1338A *qui vero male*.** Elliptical; "[has lived]" supplied.
- **1338C, the note on *opus*.** See note 2 above.

## Polarity read (my own chunks, 0000 and 0001, read pair against pair after verify)

Negations checked one by one and carried: 1333B *non tamen tres Deos*; *ut non sit idem*; *neque Patrem aliquando fuisse Filium*; *neque Filium … aliquando fieri Patrem*; *neque Patrem esse neque Filium*; *nulla natura neque genitum neque generantem*; 1333C *non possumus … non potest*; *non tres existentes personas*; 1333D *non credunt*; *nihil aliud … nisi*; *nec Vetus … neque in integro Novum*; 1334A *non recipit*, *non vult admittere*; *sine aliqua mutabilitate*; *cum omnino non esset*; *nec ex substantia*; *neque aliunde*; *neque ab ipso factum esset*; 1334B *noluit*; 1334C *sine peccato*; *non ferens*; *non meruit*; 1334D *nihil aliud nisi*; *ut non illi possit*; 1335A *nesciret … nec sentiret*; 1335B *non admittens*; *Nec tamen … defuerunt*; 1335C *non destitit*; 1335D *non jam diluvio*; *non reputante Deo*; 1336A *nunquam ante natura ulla* (one negation: "no nature had ever"); *cum nollet*; 1336C *non prophetas neque alios*; *Nec vile videatur*; 1336D *nec humanum corpus*; 1337A *non ferebat*; *nunquam defuisse*; *non permiserat*; *non jam in una tantum gente*; 1337B *nec saluti suae erat idoneum*; *nihil aliud nisi*; *nullis meritis*; *nec gratia diceretur*; 1338A *non solum animas non perire* (both carried); *praeter corruptionem*.
Comparatives and agency checked: 1333C *minorem tamen Patre* (less than the Father); 1334C *superior … ima / inferior … ad superna*; 1335C *per justum potius hominem … quam manere protervum*; 1335D *maluitque*; 1337B *aliud … aliud*.
**Result: 0 sites. Both chunks (0000, 0001) read and clean.** No contradiction between neighbours in the plate's text was found.

## §3 · Blind polarity read (Opus, 2026-12-02): no defects, one unverified hint

The blind reader read both chunks sentence by sentence without the cruces or the plate (about 72 negation and restriction
sites, including every orthodox-formula negation: not three Gods, the Spirit neither begotten nor begetting, Sabellius's
"not three but one", Arius's "less than") and found no sense reversal in either direction. One observation, NOT verified
here and not a polarity matter: at the end of the Trinity paragraph the plate prints *nulla natura neque genitum neque
generantem*; the reader recalls the received text of this tractate as *in illa natura nec genitum nec generantem*, so *nulla*
may be a misreading in Migne's source. The negation is doubled either way and nothing is reversed; the English renders the
printed words ("in no nature either begotten or begetting"). Compare an independent edition before any claim is made.

