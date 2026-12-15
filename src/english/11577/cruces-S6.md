# 11577: Walter of St Victor, *Contra IV labyrinthos Franciae* (Bulaeus's excerpts). Cruces, stint S6

Chunks 0010–0013 (cols 1159–1172A; Lib. IV, capitula to the close, and Bulaeus's closing paragraph).
Plates: PL 199, both copies on disk, every page, corners first, 300 dpi, full page width to the foot.
- **a** = `raw/scans/pl199/patrologiaecurs145unkngoog.pdf` (1855 printing), PDF p = (odd col + 39)/2, pp 599–605 (= cols 1159/1160 … 1171/1172). a605 also carries the start of the INDEX ALPHABETICUS (not ours).
- **b** = `raw/scans/pl199/patrologiaecurs10unkngoog.pdf` (1860 printing), PDF p = (odd col + 35)/2, pp 597–603. b603 also carries the INDEX ALPHABETICUS.
- **Our TEI follows a** (it carries a's readings where a and b differ). Same rule as S4: a/b difference with both clean = **press variant**, crux only; both copies against the TEI = **TEI defect**, pending patch (`data/briefs/11577-PENDING-TEI-PATCHES-S6.md`), the English renders the plate.

## Cruces by column

### 0010 (cols 1159–1163A)
- **1159B Bulaeus's count**: *Hujusce libri decem et octo sunt capita* ("eighteen chapters"), but **26 capitula are printed** (both copies; the plate order is the TEI's order, checked item by item). Kept as printed: "eighteen" in the English, all 26 items rendered. Bulaeus's number may count chapters of the full book that he did not excerpt, or be his slip. ⚑ No marker (a real numeral, not a negation; not Scripture).
- **Head**: a `EX LIBRO QUARTO.`, b `EX LIBRO QUARTO` (no point). Press variant. → `## FROM BOOK FOUR.`
- **Capitula press variants** (a = TEI / b): item 9 `dialecticorum` / `dialectirorum` (b misprint); item 10 `illorum,` / `illorum.`; item 20 `opprimuntur,` / `opprimuntur.`; item 26 `sententia.` / `sententia,` (a's point may be a worn comma). English follows the TEI = a. Item 20 ends with a comma in the English, as a does.
- **Item 11** ends `factum esse quid` with *quid* in roman inside the italic: rendered "*…was made a* what", italic broken as the plate breaks it.
- **Item 25** `Ego et pater unum sumus`: the plate prints lower-case *pater* (both copies); rendered "the father" (lower case kept). The italic and the guillemets are as the TEI has them.
- **⭐ 1160C, second anchor**: the TEI's second `[1160C]` (in *Et Christus et Petrus est [1160C] homo*) **is 1160D on the plate.** Copy a sets the marginal D in the gutter beside the line *homo; vel, Christus et Petrus sunt homines. Alii*, exactly where the TEI's second anchor sits; copy b sets D one line lower, beside *dicunt, in quorum opinione* (b's setting differs slightly). **Reported only, anchor NOT edited** (carried verbatim as `[1160C]`). Patch for the coordinator: change the second `[1160C]` in 11577 to `[1160D]`.
- **Other band positions**: a sets C beside item 4 line 2 and D beside item 12 line 3, as the TEI's [1159C]/[1159D]; b sets them a line or two lower. Agrees.
- **1160C Damascene**: *Non est communem speciem, id est hominem, de Christo sumere, sed est de Petro*: the infinitive construction is rough but construes ("It is not [right] to take the common species … of Christ"). Rendered literally, "It is not to take…". Crux only.
- **1160C** *quod nullus*, elliptical: rendered "which no one holds" (verb supplied in plain English, no brackets). ⚑ An `[ed:]` was considered and not used: the ellipsis is the author's idiom (cf. 1161B *quod nemo dicit*, written out).
- **1161A `*? [n: (C. 2.)]*`**: our TEI prints a stray `?` inside an italic before the locator. **Both copies print only `(C. 2.) «`.** Digitization artifact: omitted in the English, pending patch. This is why `verify-english` warns "question marks 4 EN vs 5 LA" on 0010: the fifth is the stray.
- **1161B** a (= TEI) `natum ex est Virgine`, b `natum est ex Virgine`: press variant (a's transposition). "which was born of the Virgin" either way.
- **1161C** *in neutra ad essentiam*: rendered "in the neuter" (Walter's *neutra* for the grammatical neuter; Peter of Poitiers's *Sententiae* in our TEI 11777 has *in neutro*). Crux only, no marker (pattern 9, gender/orthography).
- **1161C** *plus removetur per hanc dictionem nil*: "more is removed". Peter's text has the same sense. Crux only.
- **1161D TEI defect**: TEI `Eadem ratione eum dissimiliter`, **both copies `cum`** ("since"). Pending patch; English "since *man* is said dissimilarly".
- **1161D** the dog example (*latrabile et marina bellua sunt canes*): the standard equivocation example, rendered "the barking animal and the sea-beast are dogs".
- **1161D** `[sic: *libri*]` fired: both copies print *ut Aristoteles in libri. Praedicam. ait* (a600 L foot; b598 L foot, both clean): *in libri* has no construction (read *in libro* or an abbreviation *libr.*). Rendered "as Aristotle in the book [sic: *libri*]." with the sense beside it.
- **1162A** a (= TEI) `Praedicam.`, b `Praedicam,`: press variant. a's point after the abbreviation is a sentence break in the TEI's sentence-marking (s6/s7), and the English follows the sentence ids.
- **1162D** *vel neutro illorum nobis meruit*: rendered "or by neither of them did he merit for us" (the dilemma Peter states, literally).
- **1162D–1163A** *Creditur Christus secundum quod homo redemisse … falsum est*: kept as printed: Peter's thesis followed by his own verdict "it is false". Not a negation slip.
- **1163A TEI defect**: TEI `*mortuus est Christus est non est mortuus*`, **both copies `et non est mortuus`**. Pending patch; English "*Christ died and did not die*".

### 0011 (cols 1163B–1166C)
- **1163B** a (= TEI) `collige.`, b `collige,`: press variant.
- **1163C** the plate itself sets **dashes** around *in habitu inventus ut homo* (both copies). Carried as dashes: these are the two supplied em-dashes `verify-english` counts, and they are Migne's, not ours.
- **1163C** *ibi sunt animalia, argumenta, quorum non est, nec numerus, nec exitus*: Ps 103:25 allusion with Walter's gloss *argumenta*; the doubled negation is the plate's (rendered "of which there is not, neither number, nor issue").
- **1163D** *Sicut albedine albus vere dicitur filius Joannae, quod nullatenus potest tunica, nec quidquam ex ea subsistens, et Petrus componi potest*: garbled (the sense of the comparison is lost) but every word prints in both copies. Rendered literally. ⚑ No conjecture offered.
- **1163D** *Similitudo inducta et mater est falsitatis … et magistra intelligendae veritatis*: attributed to Augustine, not traced; rendered as printed.
- **1164A** `[sic: *Humanitatis*]` fired (both copies print *Humanitatis*, genitive with no slot; the thesis is *Humanitas … non facit eum quid*, cf. 1161B). Sense "Humanity" beside it.
- **1164A** a (= TEI) `violentiam,`, b `violentiam.`: press variant.
- **1164C TEI defect**: TEI `nec quidquam eum corpore`, **both copies `cum corpore`**. Pending patch; English "with the body".
- **1164C** *Christus est non Filius, id est Verbum divinum*: printed so in both copies (the definition is ironic: Walter's reductio of his opponents). Kept literally, "Christ is not the Son". ⚑ Coordinator may judge the *non* misplaced (expected *Christus est Filius … non natura*), but the sentence construes as Walter's sarcastic definition and no marker is fired.
- **1165A TEI defect**: TEI `nec incorpore fuit`, plate **`in corpore`** (a breaks *in | corpore* at the line end; b sets *in corpore*). Pending patch; English "nor was it in the body".
- **1165B** *Humana etiam natura humana non moritur*: kept literal ("Also the human nature, as human, does not die"); the second *humana* read as predicative.
- **1165C** a (= TEI) `fabularum,`, b `fabularum.`: press variant.
- **1165C** *Non sufficio, inquit, explicare hujusmodi argutias*: from Peter of Poitiers (TEI 11777).
- **1166A** *nec in divinam naturam nec in humanam naturam* (accusative after *in*, both copies, where the series has ablatives): rendered "neither in the divine nature nor in the human nature"; crux only (pattern 9).
- **1166B** a (= TEI) `habuisse`, b `abuisse` (b misprint). Press variant.

### 0012 (cols 1166C–1168C)
- **1166C** `[sic: *Abae lardosanctus*]` fired: both copies print *De Petro Abae lardosanctus Bernardus* (split *Abae lardo* and fused *lardosanctus*: pattern 10, whole run carried). Sense: "Of Peter Abelard, Saint Bernard…".
- **1167A** a (= TEI) `augustiamini` twice (both occurrences), b `angustiamini`: press variant, b corrects. English follows the sense ("you are not straitened … you are straitened"); no marker (press variant, the TEI = a).
- **1167A** a `dilatatum est,` / b no comma: press variant.
- **1167A** *o phantastici* for the Vulgate *o Corinthii*: Walter's deliberate substitution, signalled by the address; no `[var:]`.
- **1167B** *ab [abs] ipsa corruptione*: **Migne's own bracket** (both copies), carried verbatim as `[abs]` (precedent: Migne's brackets carried). ⚑
- **1167B** a (= TEI) `a Deo. Creditis`, b no stop: press variant.
- **1167C** a (= TEI) `una persona, non sicut Petrus`, b `una persona non sicut, Petrus`: press variant (b's comma misplaced).
- **1168A** *Ipse homo assumptus, mox ut homo, et Deus; et ex quo homo esse coepit, ex illo est Deus*: attributed to Augustine *De Trin.*; our TEI of *De Trinitate* (7441) reads *ex illo est et Deus*. Condensed citation; crux only.
- **1168B** *de sanguinibus multis diebus prius corpus formatur*: rendered "the body is first formed of the bloods over many days".
- **1168B** *octavo Kal. Aprilis*: "the eighth of the Kalends of April" (25 March, the Annunciation).

### 0013 (cols 1168D–1172A)
- **1168D** *in conciliis DCCCXXX episcoporum*: numeral kept in roman as printed ("DCCCXXX").
- **1169A** *non duo Christus*: printed so (both copies; expected *Christi*); rendered "not two Christ". Pattern 9 (number/orthography), crux only.
- **1169A** Job 9:24 *quod si ille non est* then **1169B** *quod si non ille est*: Walter's two orders, both carried.
- **1169C–D** Augustine *Tract. in Joan.* 49 (our TEI 7323): *Ac per hoc ubi summa potestas est, secundum voluntatis nutum tractatur infirmitas*. Walter's condensation *Et hoc vere summa potestas est [ad] voluntatis nutum Christi* carries **Migne's bracket `[ad]`** (a; b prints no brackets around *ad*). Bracket carried verbatim; press variant noted.
- **1170A** *naribus habitum trahit* (both copies): Jerome (TEI 7170, *Comm. in Isaiam* on Isa 2:22) reads *halitum* ("breath"). Rendered "draws a habit through his nostrils", literally. ⚑ Crux only, no marker (not Scripture, not a negation). The irony, given the *habitus* controversy, may be Walter's own, or a compositor's.
- **1170A** `[cj: *voluerint*; read *noluerint*, "were unwilling"]` fired. Both copies print *voluerint*. Jerome's TEI (7170) reads *quare LXX tam perspicuam de Christo prophetiam in Graecum **noluerint** vertere*, and the whole argument (the prophecy was added to the Greek from Aquila by Origen) requires *noluerint*. A dropped negation (pattern 18 class). ⚑ Coordinator call.
- **1170B TEI defect**: TEI `minustissimorum`, **both copies `minutissimorum`**. Pending patch; English "most minute".
- **1170D TEI defect**: TEI `substilius`, **both copies `subtilius`**. Pending patch; English "subtler".
- **1170D** *ut ait Ambrosius in Hexam*: the italic opened at *Catholicis* runs on through the 1 John quotation (TEI); carried as the TEI has it.
- **1171A / 1172A**: **no band letters are printed** on cols 1171–1172 in either copy (the TEI's `[1171A]` and `[1172A]` are not marked on the plate). Anchors carried verbatim.
- **1172A–B**, the closing Bulaeus paragraph, unquoted roman (frame voice): *Haec et alia plura Gualterus*: elliptical, no verb; rendered "These things and many more did Walter write" (verb supplied in plain English).

## Sources other than Scripture

**Peter of Poitiers, *Sententiae*** (our TEI 11777; Walter's quoted theses in 0010 and through 0011): collated at 1160C, 1161B–D, 1162A–D, 1165C. Main divergences in Walter's quotation: *in neutra* (Peter *in neutro*); Walter's *divinitas* where Peter has *deitas*; the *Non sufficio explicare hujusmodi argutias* / *Sufficiat … splendorem solutionis* sentences are Peter's, condensed; *Cum ergo tunc* opening as Peter. None changes the sense; no markers.
**Augustine**: *Tract. in Joan.* 49 (1169C–D, condensed; see above); *De Trin.* (1168A, condensed).
**Jerome**, *Comm. in Isaiam* on 2:22 (1169D–1170B): *halitum* → *habitum* (crux), *noluerint* → *voluerint* (`[cj:]`).

## NOTES
- **No foot-of-page notes on any page of the range**, in either copy (PL 199 a599–a605, b597–b603, full page width checked to the foot). `FOOT-INVENTORY.tsv` agrees (no A8 notes on pp 599–605). Marginal matter = band letters only; the plate's inline locators are the TEI's `[n:]`.
- **Second `[1160C]` = 1160D** on the plate (see 0010 above). Anchor not edited.

## VULGATE
Collated against the on-disk Clementine Vulgate. Divergences of the printed quotation (none judged sense-changing; **no `[var:]` fired**):
- **Luke 1:35** (1161B): Vulg. *Ideoque et quod nascetur ex te sanctum, vocabitur Filius Dei*; Walter omits *Ideoque et*.
- **1 Tim 2:5** (1163A): *mediator Dei et hominum* only; (1169D) *mediator Dei et hominum homo Christus Jesus* = Vulg. (Vulg. *unus et mediator…*).
- **John 10:30** (capitulum 25; 1169C) = Vulg. (the capitulum prints lower-case *pater*).
- **John 21:7** (1163C): Vulg. *Simon Petrus cum audisset quia Dominus est, tunica succinxit se (erat enim nudus) et misit se in mare*; Walter *Cum audisset Petrus quia…*.
- **Phil 2:7** (1163C) *habitu inventus ut homo* = Vulg.
- **John 1:14** (1163C): *Verbum caro factum … habitavit in nobis* (omits *est*).
- **Ps 103:25** (1163C): allusion (*quorum non est numerus*).
- **1 Tim 6:4 + 1:4** (1165C): Vulg. *languens circa quaestiones, et pugnas verborum*; Walter *Languentes … vel fabularum* (*fabulis* from 1:4).
- **1 Tim 1:7** (1165C) = Vulg.
- **Mark 1:24** (1166D): Vulg. *scio qui sis, Sanctus Dei*; Walter *Tu es Christus et sanctus Dei* (conflation with John 6:70).
- **John 10:33** (1166D) = Vulg.
- **1 Cor 2:8** (1166D) = Vulg. (*nunquam* = *numquam*).
- **2 Cor 6:11–12** (1166D–1167A): *o phantastici* for *o Corinthii* (deliberate); a's *augustiamini* (press variant).
- **2 Cor 5:20** (1167A): omits *Pro Christo ergo*.
- **John 14:6** (1167A): *Ego sum veritas et vita* (Vulg. *via, et veritas, et vita*; omits *via*). Listed, not marked.
- **John 8:40 + 7:20 + 14:1** (1167B): Walter's expansion *sic unitum et compositum … disjungere et*; *Creditis in Deum, et in me credite* = Vulg.
- **Ps 91:6–7** (1168A) = Vulg.
- **John 1:1–4, 1:14** (1168B–C) = Vulg.
- **John 12:34** (1168C): Vulg. *Nos audivimus ex lege, quia Christus manet in aeternum*; Walter *ex lege audivimus quia…*.
- **Job 9:24** (1169A): Vulg. *Quod si non ille est, quis ergo est?*; Walter *quod si ille non est* (1169A), *quod si non ille est* (1169B).
- **Ps 140:10** (1169B): Vulg. *singulariter sum ego*; Walter *Singulariter ego sum*.
- **Luke 2:30** (1169B): Vulg. *quia viderunt oculi mei salutare tuum*; Walter *Oculi mei viderunt salutare tuum, Domine* (adds *Domine*).
- **John 7:15** (1169B) = Vulg.
- **Ps 41:6–7** (1169B): *Ad me ipsum* (Vulg. *Ad meipsum*), orthography only.
- **Matt 26:38** (1169C) = Vulg.
- **John 11:33** (1169C): Vulg. *infremuit spiritu, et turbavit seipsum*; Walter *Jesus fremuit spiritu* (as Augustine's text).
- **Isa 2:22** (1169D): Vulg. *in naribus ejus est, quia excelsus reputatus est ipse*; Walter omits the first *est*.
- **Gal 1:8–9** (1170D): Vulg. *Sed licet nos aut angelus de caelo evangelizet vobis praeterquam quod evangelizavimus vobis, anathema sit*; Walter *Si quis aliud dixerit, praeterquam quod evangelizavimus vobis, licet angelus, licet Petrus, anathema sit* (conflation with 1:9; *licet Petrus* is Walter's insertion, set roman).
- **1 John 5:4** (1170D–1171A): *omne quod ex Deo natum est* (order).
- **Ps 135:4 / 71:18** (1172A): *Qui facit mirabilia solus* (omits *magna*; = Ps 71:18).
- **Apoc 22:13, Rom 11:36** (1171A): allusions.

## TERMS
S4's `## TERMS` applied throughout without change. Additions and ⚑ choices in this range:
- *homo* as predicate in the *habitus* debate → **man**, italic where the plate italicizes it (*Christus est homo* → "*Christ is man*"); *quid* (the scholastic "what") → **what**, italic or roman as the plate sets it; *aliquis* → **someone**.
- *phantasticus / phantasma* → **phantasmal / phantasm**; *phantastici* (vocative) → "phantasts". ⚑
- *tunica / tunicatus* → **tunic / tunicked**; *perizoma* → **loincloth**. (*indumentum* = garment, per S4.)
- *atomi* → **atoms**; *concretio* → **concretion**.
- *argutiae* → **subtleties**; *deliramenta* → **ravings**.
- *continuatio* → **continuation** (Peter's technical term, kept).
- *Pictavinus* (1172A, frame) → "the Poitevin". ⚑
- *pseudo-scholastici* → pseudo-scholastics. *Willielmus de Conchis* → William of Conches.
- Second person: *tu* to the heretic (Peter) → **thou**, per Pattern 17 and S4's 0003; *vos* → you.
- Heads: `EX LIBRO QUARTO.` → `FROM BOOK FOUR.`; `(cont.)` left untranslated.

## Harmonisation A8 (H2, 2026-12-14)
Full record: `translate/victorine-a/HARMONISE-A8.md`; rulings: `GLOSSARY.md` § A8.
- **1161D `[sic: *libri*]` KEPT**: both copies mid-line (a600L, b598L), no break; no slot after *in*. Peter of Poitiers (TEI 11777, PL 211.1180C) reads *in libro Praedicamentorum*. ⚑ The point after *libri* leaves an abbreviation reading open (*libri[s]*); the coordinator may withdraw on that ground.
- **1164A `[sic: *Humanitatis*]` KEPT**: both mid-line (a601R, b599R); Peter's own sentence (11777) reads *non enim humanitas facit eum quid, nisi quasi per violentiam*.
- **1166C `[sic: *Abae lardosanctus*]` KEPT, break hypothesis TESTED AND FAILED.** In both copies the run sits mid-line on the FIRST line of its paragraph (a602R, b600R: *« De Petro Abæ lardosanctus Bernardus ad papam*). There is no line or column break near it. It is a displaced word space (*Abælardo sanctus* → *Abæ lardosanctus*) in two printings.
- **1170A `[cj:]` KEPT**: Jerome, TEI 7170: *quare LXX … in Graecum noluerint vertere*.
- **1160D:** the second `[1160C]` is 1160D on the plate (S6). Not edited here; the integrator patches Latin + English together.
- Term edits in 0010–0013: see HARMONISE-A8 § 1.

## Blind-read fixes A8 (fixer F2, 2026-12-14)
Full record: `translate/victorine-a/BLIND-FIXES-A8.md`. Findings come from reader C. Plate re-reads: `translate/victorine-a/BLIND-FIXES-A8-READS.json`.
- **1159C cap. 11 (C A-14)** *et quod homo, nec humanitas facta quid*: **REJECTED.** The English ("and that man, nor humanity, was made a what") mirrors a Latin that is itself elliptical. The reader's "neither man nor humanity made" would add a negation (Latin *nec* ×1) and supply a verb. Crux only.
- **1160C (C A-1) *quod nullus*: the earlier entry is superseded.** Both copies print *quod nullus.* with no *potest* (a599R, b597R). Peter of Poitiers' own text (TEI 11777, PL 211.1220B–C) reads *quod nullus potest*.
  - "which no one holds" supplied the wrong verb: it made Peter disown his own master's opinion.
  - Now "which no one [can do]", with the verb from Peter's text, bracketed.
- **1160C (C register)** Damascene *Non est … accipere … sed est … accipere* is now "One may not take … but one may take it of Peter" (impersonal *est* + infinitive). Negations 1/1.
- **1161A (C A-4, neg scope)** *non secundum quod est homo, est aliquid, sed alicujus modi* is now "God, as he is man, is not something, but of some kind".
  - Peter (TEI 11777) has the parallel *sicut Socrates non secundum quod est albus est aliquid, sed alicujus modi*, so the *non* binds *est aliquid*, against *alicujus modi*. Negations 1/1.
- **1161D `[sic: *libri*]` WITHDRAWN (R5, coordinator).** The point after *libri* leaves an abbreviation reading (*libr.* = *libro*, Peter's *in libro Praedicamentorum*) open, so the type is not proved defective. Now "as Aristotle in the book."; crux only.
- **1164A `[sic: *Humanitatis*]` → `[cj:]` (R5).**
  - The genitive is a real word and construes ("[it] does not make him a what of humanity"), but it misleads. Peter (TEI 11777) reads *non enim humanitas facit eum quid*.
  - Now "*Of humanity* [cj: *Humanitatis*; read *Humanitas*, "humanity"], they say, *does not make him a what…*".
- **1164B (C D-7)** *Vere poterat dici non esse homo, si illa duo inter se unita*: both copies print *si* (a601R, b599R). The next sentence (*Cum vero … nunquam unita fuerint*) and the preceding *qua manente non poterat dici vere non esse homo* point to *nisi*. **Crux only**: there is no source on disk.
- **1164C (C D-8)** *Christus est non Filius*: the earlier ruling (S6, H2) stands. No change.
- **1164C (C register)** *cum nec … nec … nec … quidquam fecerit* is now "since neither according to the soul, nor …, nor …, did he do anything?". Negations 3/3.
- **1165A (C register)** *Anima rationalis non est nisi hominis, sicut nec corpus humanum* is now "A rational soul belongs to no one except a man, just as neither does a human body". Negations 3/3.
- **1166C (C A-3)** Manichees: *licet negent* governs *de femina natum* only. The participles are the object of *non audent nec possunt negare*.
  - Now "although they deny that their Christ was born of a woman, because they dare not and cannot deny that he spoke, suffered and died a man, say that he simulated all things by magic". Negations 2/2.
- **1166C (C A-9)** *sicut novus evangelista*: "as does" invented a second man (the new evangelist in France is Abelard), so it is now "as the new evangelist whom we have in France". The Bernard source is not on disk.
- **1166C `[sic: *Abae lardosanctus*]` KEPT (R5)**: the run is not a Latin word.
- **1166D (C D-12)** *nos premit … nos obruit*: both copies (a602R, b600R). Crux only; no source.
- **1167B (C D-15)** *ab [abs] ipsa corruptione*: both copies print Migne's own bracket (a603L, b601L). The S6 entry stands. Crux only.
- **1168C (C A-6, neg scope)** is now "never existed as an alien being outside his person in such a way that after the assumption it could rightly be called a casting-off or a change of person". The result clause sits under *nunquam*. Negations 1/1.
- **1168C (C D-11)** *abjectio*: both copies (a603R, b601R). *adjectio* is expected beside *nihil … adauctus*. Crux only; no source.
- **1168D (C register)** *Dei dignatione*: "condescension" is now **"deigning"** (GLOSSARY A8-3, as at 1152C).
- **1169D (C D-13) → `[cj:]`.** Both copies print *non potest recte dici Dominus homo* (a604L, b602L). Augustine, Retract. I.19 (TEI 7295), has *non video utrum recte dicatur homo Dominicus qui est mediator Dei et hominum, homo Christus Jesus, cum sit utique Dominus*. Walter's own capitulum 25 reads *non debet dici Dominicus homo, qui Dominus est*.
  - Now "the Lord man [cj: *Dominus homo*; read *Dominicus homo*, "the Lord's man"]".
- **1170A (C D-14) `habitum` → `[cj:]`.** Both copies print it (a604R, b602R). Jerome (TEI 7170) reads *halitum*.
  - In a treatise on the *habitus* theory, "draws a habit through his nostrils" misleads: it reads as the theory's term.
  - Now "draws a habit [cj: *habitum*; read *halitum*, "breath"] through his nostrils". This supersedes the "crux only" entry above.
