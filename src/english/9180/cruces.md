# Cruces — 9180, *Expositiones super Ierarchiam caelestem S. Dionysii* (PL 122.125C–266B)

Seven stints (A–G), merged 2026-12-08; each stint's cruces follow under its own heading, unchanged.

## Cruces — 9180, stint A: chunks 0000–0004 (cols 0125C–0142A)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint A, 2026-12-08.
Governed by `translation-style.md` (Pattern 7/7a, E1–E14), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` and
`data/briefs/E3-STINT-BRIEF.md`. Lemmata are rendered as Eriugena's Latin version prints them, never
conformed to the Greek; no `[gr:]`. Where Eriugena himself cites the Greek, it is carried in Greek script (E3).

**Plate.** Every column of the range was read at the archive plate, leaves n99–n107 (corners read on every
leaf; `leaf = (odd column + 73)/2` held throughout), with Google Books Princeton `YkVOAAAAYAAJ` PA125–PA141
as second witness at word level on every leaf. Reads: `data/briefs/9180-PLATE-READS-0000.json`. Floss rows:
`data/briefs/9180-PLATE-NOTES-0000.tsv` (217: 198 `vl`, 18 `vl-prose`, 1 `fn`; a scratch-tree dry run of the
injector placed 217/217). TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0000.md`.

**Expected verifier mismatch until the merge** ("note markers Latin 0, English k"): 0001 k=2, 0002 k=2,
0003 k=5, 0004 k=12 (11 `vl-prose` + 1 `fn`). Run against the scratch-injected Latin, `verify-english`
reports nothing for 0000–0004. 0004 also warns ratio 1.63 and guillemets 2/1 until the merge: both come
from Floss's NOTA *a* (its « memoriam »), which the Latin twin does not yet carry. Ratio with all notes
stripped: 0001 1.41, 0002 1.37, 0003 1.42, 0004 1.40.

## Standing decisions for this range

- **Head and banner (0000).** The twin's `## Expositiones super Ierarchiam caelestem S. Dionysii` is Corpus
  Corporum's title, and it is translated "Expositions on the Celestial Hierarchy of Saint Dionysius",
  matching the 9181 rendering. The plate's own banner, JOANNIS SCOTI / EXPOSITIONES / SUPER IERARCHIAM
  CAELESTEM S. DIONYSII., is missing from the twin (patch proposed). Once it lands, 0000 needs a matching
  head line ("JOHN SCOTTUS / EXPOSITIONS / ON THE CELESTIAL HIERARCHY OF SAINT DIONYSIUS."). The sigla
  lines stay verbatim, including the twin's stray `C.]`. The incipit is translated, and its blackletter
  *Terarchias* (a digitization slip for *Ierarchias*, patch proposed) is rendered "Hierarchies".
- **The VL / vl-prose line, as applied in this range.** A note counts as `vl-prose` when it contains
  **Floss's own** statement or judgment: *addidi*, *fortasse legendum*, *supple*, *quod sensu caret*,
  *ita ut legendum sit*, *(puncta B\* adjec.) videtur*, *sic … finiunt … terminatur*, *punct. indicat … delendum
  esse*, *quae vox ita scripta est, ut …*. Bare readings, omissions, *Corr.*, *Conj.* with nothing more,
  and *sic ubique* formulae stay `vl`.
  ⚑ **Codex marginalia that Floss only reports stay `vl` here, even when the reported text is a sentence.**
  Examples: n105-20 B\* *Not. numerat operationes …*; n105-11 B\* *theletarcis vocatur pater*;
  n103-25 *recens manus … quod Dei Patris Verbum in universitatem cet.*; and the B\* rubrics *De quibus agit
  in hoc libro*, *De prophetica visione … et quare sic fit revelatio*. **Stint C ruled the other way**: its
  cruces-0010 classes B\*'s marginal sentences as `vl-prose`. The coordinator should pick one rule for the
  whole work. If C's rule wins, the rows to flip are n105-11 and n105-20 (plus n103-25 if a fragment
  counts), and each needs an English `[nt:]` written in 0004 / 0003.
  Two rows were reclassed to `vl-prose` in a consistency audit before delivery: n102-5 (*addidi ex conj.*)
  and n103-10 (*fortasse legendum*).
- **Ac si diceret** → "As if he said:" with no quotation marks (E2). **Hoc est / id est** → "that is," (E1).
  **Notandum quod** → "it is to be noted that" (E5).
- **Lemmata** are set in italics as the twin prints them. The twin sometimes splits one lemma into two
  italic runs (`*…*`, `*…*`), and the English keeps that split exactly.

## 0000

- `C.]`: carried verbatim. It looks like a digitization artifact. The plate was read for the table's
  content (380; ditto dashes on the B\*\* row), but the bracket was not separately settled. Patches file.

## 0001 (cols 0125C–0129D)

- **0127D Gn 1:31 `[var:]` fired.** The page reads *Et vidit Deus, et ecce omnia bona valde*; the Clementine
  has *Viditque Deus cuncta quae fecerat, et erant valde bona*. The wording is the Vetus Latina type. Stint
  C fired the same verse at 0160A.
- 0127A–B Jas 1:17 (lemma): matches the Clementine *Omne datum optimum … a Patre luminum*. Eriugena's own
  "word for word" alternative *omnis datio optima* is his, and is rendered "every best giving".
- **0128A–0129A, 0169A (standing).** *condere / conditus* "found / founded" (GLOSSARY ⚑), kept apart from *substitutio* "establishment" in the same paragraph (R1 F4).
- **0128C.** *condita lumina … oportet praedicari*: *condita* agrees with *lumina* (accusative neuter plural), not with *intellectualibus*. Rendered "that founded lights … ought to be predicated" of the intellectual and rational things. No quotation marks, because the page prints none (R1 F4, F6).
- 0129A Mt 11:25 *Confiteor tibi, Domine Pater caeli et terrae*: the Clementine order is *Pater, Domine*.
  Word order only, so logged, no `[var:]`.
- 0129A Rom 1:20 *Invisibilia ejus … per ea, quae facta sunt, intellecta conspiciuntur*: the Clementine has
  *enim ipsius*. Logged, no `[var:]`.
- **0129A.** Now "that is, the Father" (ruling 1).
- 0129A *lucubrationes* "lamps" (night-lamps). Floss key 2 gives AB *[l?]uqubrationes*.
- **0127B.** *datio* "giving", *donatio / donum* "gift", *datum* "thing given" (pl. "things given"), with no exception. The lemma is "*Every best thing given*". It had been "gift", conformed to the familiar Jas 1:17 (7a″), in the very sentence whose argument is that *datum* and *donum* differ. *data* is "things given" at 0129C, 0130A, 0130B ×2 (blind fix R1 F1).

## 0002 (cols 0130A–0132C)

- 0130A lemma: plate *luminum*, twin *uminum* (patch). Rendered "lights".
- 0130A *volens scribere praefata theologica, theoriam orsus est*: the reading taken is "began from the
  aforesaid theological sentence his *theoria*". *praefata theologica* are James's words just expounded.
  "wishing to write" governs *de caelesti ierarchia*. A human may prefer "began the *theoria* of the
  aforesaid theological matters".
- 0130C–D Eriugena's etymologies (πατήρ = πάντα τηρῶν; Θεός from θέω) are carried in Greek, with his Latin
  glosses translated.
- **0130C.** *Qua autem ratione πατροκίνητος, id est, pater motus a Graecis dicatur*: no subject is expressed. πατροκίνητος is taken as the subject of *dicatur* ("by what reason πατροκίνητος … is said by the Greeks"). That leaves open whether the Father or the procession is meant, as the Latin does (R1 F8).
- 0131A Ps 147:4 Clementine (Heb. 147:15) *Velociter currit sermo ejus*: matches.
- 0131A Jn 14:24 *Et sermo … non est meus, sed mittentis me Patris*: a paraphrase of the Clementine *Et
  sermonem, quem audistis, non est meus: sed ejus qui misit me, Patris*. Logged. *inquit* stays inside the
  guillemets (Pattern 5).
- 0131A *coeessentialem*: printed so on both copies. E12: no `[sic:]`. Rendered "coessential".
- 0131B plate *sensus*, twin *sersus* (patch). Rendered "sense".
- 0131B ἀναπλᾷν: Eriugena's two renderings, *replet* "fills" and *complicat* "folds together", are kept
  distinct because his argument turns on them.
- **0131C Rom 11:36 `[var:]` fired.** The lemma (Dionysius via Eriugena) reads *Etenim ex ipso omnia et in
  ipsum*; the Clementine has *Quoniam ex ipso, et per ipsum, et in ipso sunt omnia*. This is scripture
  inside a lemma, so the `[var:]` stands (run brief: fire on scripture in lemmata, never on lemma vs Greek).
- 0131D plate *principale*, twin *pricipale* (patch). Rendered "principal".
- 0131D–0132A Jn 1:9 inside the lemma *quod illuminat omnem hominem venientem in mundum*: the Clementine
  has *in hunc mundum*. A one-word omission that changes nothing, so no `[var:]`.
- 0132B Jn 14:9 *Philippe, qui me videt, et Patrem meum videt*: the Clementine has *qui videt me, videt et
  Patrem*. Eriugena adds *meum* and changes the order. Logged, no `[var:]` (not substantive). The allusions
  to Jn 14:10 and 10:30 that follow are not quotations.
- 0132A–C The long parenthesis (*inaccessibilis enim erat … unum sumus*) is kept as one parenthesis, so
  the period's main verb *respiciemus* lands after it, as in the Latin.

## 0003 (cols 0132D–0136C)

- 0132C *aliquando ei pura, aliquando dissimilia et confusa*: printed so (plate n102). *ei* does not
  construe well; *et* ("sometimes [like] and pure") is the obvious emendation, but it is not ours to make.
  Rendered literally, "sometimes pure to it".
- 0133B the period's *principalem … ex divina procedentem claritate* lacks its noun. Floss's own note 10
  conjectures *ex divino Patre procedentem claritatem*. Rendered literally, with Floss's note given in
  English (`vl-prose`).
- **0133B, 0133C.** Floss's readings are kept in Latin inside the `[nt:]`, with an English gloss (*ex divino Patre procedentem claritatem*; *Filii per generationem* / *deitas*). Translated, "which lacks sense" has nothing to refer to (R1 F16).
- **0133B, 0159C.** *obtutus* "beholding(s)", kept apart from *contuitus* "gaze". *non titubantibus* "unfaltering", kept apart from *vacillantis* "wavering" (R1 F17).
- 0133C plate *refertur*, twin *retertur* (patch). Rendered "referred".
- 0133C *ad purum transferri* "translated cleanly".
- **0134A.** *θεαρχικῷ Patre*: the Greek adjective is kept in Greek and his Latin noun rendered: "θεαρχικῷ Father" (E3; R1 F14).
- 0134A *intellecta reponimus* "we lay up the things understood".
- 0135A *sui simul uniformis fixus* "at once uniform with itself and fixed".
- **0135C.** *ut comprehensibilis nobis esset, qui aliter comprehendi non potest*: *qui* is the ray, the subject of *esset*, and not *nobis*. The negation stays on the ray (R1 F15, polarity).
- 0135D–0136A Eph 4:13 (*donec occurramus in virum perfectum*): an allusion, not a quotation; no `[var:]`.
- 0136A the list of prophetic likenesses (*electrina, fluviali, rotali*) is rendered adjectivally: "of
  electrum, of a river, of wheels".
- 0136B *peripetesmata radii* "the coverings of the ray". The Greek word is Latinized in the twin, not
  set in Greek script, so it is translated.
- 0136C *ipse radius secundum carnem suam suimet secundum Deitatem maximum velamen est*: "the ray itself
  according to its flesh is the greatest veil of itself according to the Deity". This is literal; the
  Christological point is Eriugena's.

## 0004 (cols 0136C–0142A)

- 0137A plate *iudicavit*, twin *indicavit* (patch; confirmed on Princeton PA137). Rendered "judged".
- 0137B the plate has a full stop after τελετάρχη that the twin lacks. Punctuation only; the English
  follows the construing sentence.
- 0137A–C *τελετάρχις / τελετάρχη / τελετηάρχις / τελετωάρχη / τελεταρχία*: Eriugena's (and his scribes')
  forms are carried exactly as printed, in Greek script. Floss's notes 3 and 10 comment on the endings
  (`vl-prose`, translated). *teletarchicum sacerdotium* is in Latin letters, so it is rendered "the
  teletarchic priesthood".
- 0137C the question *Cur autem summa Trinitas tali nomine … ac per hoc sancta Trinitas dicitur unus Deus?*
  is awkward in the Latin: *Trinitas … nomine* has no verb before the parenthesis, and *ac per hoc … unus
  Deus* is attached. Rendered literally, keeping both members.
- 0138B *dilectorum errorum* "beloved errors". Floss key 27: *dilectorum* is B\*'s correction of
  *delictorum*.
- **0139A.** *a superioribus subditur* is "it is supplied from the preceding:". *subditur* is not *subauditur* (R1 F22).
- 0139B *dividicationis*: printed so, and Floss says *Sic ABC*. Rendered "distinguishing".
- 0139C *διεξοδικάς* "passable", and *decursativas* "running-down". Eriugena's image is of waters running
  down into one river-bed, so the literal sense is kept.
- 0140A Ps 1:3: matches the Clementine.
- 0140A *diciplinarum*: printed so. Rendered "disciplines".
- **0140A.** Lemma *Et adunati ad divina et ordinati habitus earum, quae hic sunt, dispositionum ordines*: *earum* goes with *dispositionum*, and *habitus* is genitive under the understood *imagines* (gloss: *ordines dispositionum … imagines esse … habitudinis*). Rendered in Latin order: "And of the habit made one to divine things and ordered, the orders of the dispositions which are here" (R1 F24).
- 0140B–C the Eucharist passage is rendered literally, including *typicam esse similitudinem* "is a
  typical likeness" and *solo intellectu gustamus* "we taste by intellect alone". Floss's NOTA *a* (keyed
  after *natura* at 0141A) defends the passage's orthodoxy. It is translated whole as `[nt:]`, keeping its
  *non etiam recedere* as "does not in fact seem even to depart" (Pattern 7a: the negation is kept; the
  *etiam* is odd but printed so on both copies) and its elision dots *nostram..... ineffabilem*.
- **0140B.** Lemma *Et Jesu participationis ipsam divinissimae eucharistiae assumptionem*: Latin order keeps the genitive visible ("And of the participation of Jesus the very taking …"). His gloss reads it as [an image] of the participation (R1 F25).
- 0141A *absolutos* "loosed" (E4: never "absolved").
- **0141A.** Floss NOTA a, *quum … invehatur*, is concessive: "although in this place he inveighs …" (R1 F28).
- 0141B lemma *conrationobilem*: printed so. Eriugena's paraphrase at 0141C prints *conrationabilem*, and
  both are rendered "co-rational". Floss supplied the lemma's *nostram* (key 8) and *ierarchiam nostram*
  (key 12) from the Greek and from Eriugena's version (notes translated).
- 0142A *consortem*: Floss's conjecture (key 21, translated). The codices have *eam sortem / et… sortem /
  juxta sortem*. The English follows the printed text: "their consort".
- **Seam.** The chunk ends at *subveheret* (0142A). The VL keys 26–33 of leaf n107 (from *θέωσις est (26)*
  at the foot of 142A, which already sits in chunk 0005) are stint B's and were not taken.

## TERMS

| Latin / Greek | English | Note |
|---|---|---|
| ierarchia | hierarchy | E4; also ἱεραρχία carried in Greek where printed |
| episcopatus | episcopate | Eriugena's gloss on *ierarchia* |
| theophania / θεοφανία | theophany / Greek kept | E4 |
| theoria | *theoria* (italic) | E4 |
| contemplatio | contemplation | E4 |
| deificatio / θέωσις | deification / Greek kept | E4 |
| symbolum | symbol | E4 |
| superessentialis, -iter | superessential, -ly | E4 |
| humanatus (*ipso humanato*) | humanated | E4 *humanatio* "humanation" |
| virtus (orders) | power; *caelestes virtutes* "heavenly powers" | E4; *virtutes* opposite *vitia* "virtues" (0139A) |
| absolutus | loosed | E4 |
| Verbum | Word (capital only for the Son) | E4 |
| sermo (Ps 147, Jn 14) | speech | kept apart from *Verbum* because Eriugena calls both the Father's motion |
| illuminatio | illumination | |
| claritas | clarity | Eriugena's choice for φωτοδοσία; kept literal because he discusses the choice |
| luculentia | brightness | Eriugena's other choice for φωτοδοσία (0139B) |
| datio / donatio / datum / donum | giving / gift / thing given / gift | Jas 1:17 distinction (0127B–C) |
| substitutio / substituere | establishment / establish | not "substitution" |
| conditio (naturae) | condition (of nature) | i.e. creation |
| adunatio / adunare | unification / make one | |
| unificus / unificare | unifying / unify | |
| simplus / simplicare | simple / make simple | |
| anagoge / anagogicus / anagogice | anagoge / anagogic / anagogically | |
| contemperantia | tempering together | |
| velamen / circumvelare | veil / veil round | |
| manuductio | leading by the hand | |
| eloquia (divina, sacratissima) | utterances | |
| theologus | theologian | for both the Psalmist and James, Eriugena's usage |
| τελετάρχις ἱεροθεσία | Greek kept; *sacrorum positio* "placing of sacred things" | |
| intellectus (pl., beings) | intellects | |
| analogia | analogy | |
| phantasma | phantasm | |
| arbitrans / arbitrari | reckoning / reckon | the lemma's governing participle, kept constant across 0138C–0140B |
| disciplinae liberales | liberal disciplines | |
| διεξοδικός / decursativus | Greek kept / running-down | |
| eucharistia | eucharist | lower case, as the Latin |

> **Superseded (2026-12-08):** this TERMS table and the VL/vl-prose call above are harmonised in `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds D–G. The changes made to this range are listed in that folder's `RUN.md` § Harmonisation.

---

## Cruces — 9180, stint B: chunks 0005–0009 (cols 0142B–0159D)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint B, 2026-12-08.
This range is governed by `translation-style.md` (Pattern 7, E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` and
`data/briefs/E3-STINT-BRIEF.md`. The lemmata are rendered as Eriugena's Latin version prints them, italic as
printed, and never conformed to the Greek; there is no `[gr:]`. Where Eriugena himself cites Greek, it is carried in Greek script (E3).

**Plate.** Every column of the range was read at the archive plate, on leaves n107–n116. The corners were read on every
leaf, and `leaf = (odd column + 73)/2` held throughout. The second witness, Google Books Princeton `YkVOAAAAYAAJ`,
was consulted on every leaf (PA141–PA159). Reads are in `data/briefs/9180-PLATE-READS-0005.json`; the Floss rows (259)
are in `data/briefs/9180-PLATE-NOTES-0005.tsv`; the TEI divergences are in `data/briefs/9180-PENDING-TEI-PATCHES-0005.md`.

**Seams.** n107 (141/142) is shared with stint A, and this stint took VL keys 26–33 only. Key 26 is printed in band
142A, but its lemma (*deificat*) lies inside chunk 0005. Keys 1–25 and NOTA (a) are left to stint A. n116 (159/160) is shared
with stint C. This stint took col 159 only, keys 1–23; keys 24–31 (col 160) are left to stint C.

## Standing decisions for this range

- **Floss's VL layer** (A Vat., B Mon. with the later hand B∗, C Brug.): bare readings, omissions, corrections,
  collation formulae (*Sic C*, *Sic vers. et text. graec.*, *Ex vers.*, *Conj.*, *Emend.*) are `vl`, Latin-only,
  nothing in the English.
- ⚑ **`vl-prose`, flagged for the coordinator.** Two classes get an English `[nt:]` twin at the key:
  (1) notes in which Floss's own verb is spelled out (*addidi ex conj.*, *supplevi ex vers.*, *supple aiunt*,
  a sentence describing the corrector's erasures or marks); (2) **the corrector's marginal sentences or questions**
  (*B∗ marg. adscr. Notat hic distinctionem triplicis visionis*; *utrum angeli habeant corpora*). Class (2)
  was first ruled `vl` here and then **flipped to agree with stint C's ruling** (`cruces-0010.md`), so that the work
  reads one way. Word-level glosses (*i. e. thearchiae*, *i. e. ymnologia*) stay `vl`. That gives 20 twins:
  0005 ×1, 0006 ×9, 0007 ×7, 0008 ×0, 0009 ×3. Verify reports the note-marker counts as Latin 0 against English
  1/9/7/0/3. That is expected: there is one `[nt:]` per vl-prose row.
- **Starred sigla** are written B∗ (U+2217) throughout the TSV and the twins, because a literal `*` would be paired by the
  builder's italic regex. Uncertain letters are flagged in parentheses, e.g. *(u? a?)*, never brackets.
- **Floss's bracketed supplements** (*[quas]* 0143A, *[arbitrentur]* 0147B, *[videri]* 0156A, *[dicere]* 0159B)
  are carried as brackets around the English word: "[which]", "[think]", "[seen]", "[says]". At 0149B Floss
  supplies *est* without brackets (VL ⁹), so there is no bracket in the English either.
- *Ac si diceret* is rendered "As if he said:", *Veluti / Velut diceret* "As though he said:", and *Ac si aperte diceret*
  "As if he said openly:". None of them takes quotation marks.
- *velut expressius transfertur / transferri potest* is rendered "as it is (can be) translated more expressly". These are Eriugena's
  notes on his own version and are rendered as his.
- The rhetorical questions at 0149A (*Quae enim major injuria est …*) and 0155C (*quid mirum, si …*) are printed with a
  full point in the Latin and take a question mark in the English. The verify warnings on 0007 and 0009 (question marks EN
  against LA) come from these two and from the *(u? a?)* letter flags inside the 0150C twin.

## 0005 (cols 0142B–0143A)

- **0142C *evangelicas parabolas, omnesque*.** Both copies print a comma; the twin has a full point. The TEI patch is filed and
  the English follows the plate.
- 0142B θέωσις and τελεταρχία are carried in Greek with Eriugena's glosses (*deificatio*, *exordium*).
- 0142C *virtutes, quas Dominus in carne peregit* is rendered "the powers which the Lord performed", keeping *virtus*
  as "power" (the mighty works). The earlier *manifestat virtutes* means the heavenly powers.
- 0142B *Nullus … ordo, cujus ratio non praecedat in ipsa, et ab ipsa non procedat …, vel in ipsam non revocetur*:
  all three negatives are kept (Pattern 7a).
- **Clean** apart from the 0142C point.

## 0006 (cols 0143B–0146C)

- **0143C *suasque speciales definitiones ab laudatoribus*.** The clause has no verb on the plate or in the twin. It is rendered as
  printed: "and their own special definitions from the praisers". Floss's VL ¹¹ at the following lemma records
  his conjecture *veniamus* against the codices' *humanus*; that is `vl` with no English.
- **0144A.** *subaudis a superioribus: oportet* → "thou understandest from the preceding: it is needful" (GLOSSARY; ruling 2).
- 0144C lemma *ad boum pecudalitatem* is rendered "to the cattle-nature of oxen".
- 0145A the six wings, *una quidem in duas … altera in duas … tertia in duas*, are rendered "the first pair … the second
  pair … the third pair". The Latin *in duas* ("into two") is carried by "pair".
- **0145B.** Lemma *Et rotas quasdam igneas super caelum imaginemus*: *imaginemus* continues the *ut non … existimemus* clause of 0144C, and Eriugena makes it explicit three times (*Et ut non imaginemus …*, 0145C). Rendered "And imagine …", carrying the verb on from "that we too may not … suppose". It had been "let us imagine", which made it a positive jussive. **No negation is supplied, because none is printed here** (R1 F30, polarity).
- 0145C Ἀρχιστρατηγός / ἀρχῶν τοῦ στρατοῦ ἡγεμών are carried in Greek. *archistrategos* in the lemma is rendered
  "archistrategi", since Eriugena goes on to etymologise it.
- **0146A lemma *valde artificialiter*.** Floss's VL ²¹ notes that the Greek has ἀτεχνῶς ("artlessly") against
  Eriugena's "very artfully". The English renders his Latin, so this is a crux only, with no `[gr:]`.
- 0146B *poetria* is rendered "a kind of poetry"; *grandaevitas* "ripe old age"; *relevans* "relieving", with Eriugena's own gloss
  *consulens* "taking counsel for".
- **Clean**: there is no word divergence between plate and twin in 0143A–0146C.
- **0146C.** *ita theologica veluti quaedam poetria*: the adjective, set against *ars poetica*, so "the theological [art]" (R1 F32).

## 0007 (cols 0146D–0151C)

- **0147A *sacras descriptiones. Postquam*.** Both copies print no stop after the lemma. The twin's full point
  construes, so the English follows it (E11) and no patch is filed toward the printing.
- 0147B *nec sic in spiritibus eorum apparere debere* is an accusative and infinitive with no governing verb. Floss's VL ⁵
  says "supply *aiunt*". The English renders it "nor ought they so to appear", and the `[nt:]` twin carries his instruction.
- 0147B *non sanctos … intellectus accipiendos, verum etiam …* is rendered "not holy intellects are to be understood, but also
  …". The negation is kept as printed, although the sense is "not only".
- 0147C *multos in uno conformans* is rendered "conforming many in one" (speaking of the many as one objector).
- **0148A *Et si ille, inquit, qui … existimat, theologos … debuisse … formare*.** The period has no main verb. It is rendered
  as printed, with the accusative and infinitive introduced by a colon ("And if he … : that the theologians … ought to have formed
  them …").
- **0148B *divinis videlicet scriptis ad nostrum animum erudiendum mundare*.** The plate prints *mundare* ("to
  cleanse") on both copies, and *mandare* ("to commit") would read more easily. A single letter is not grounds for `[sic:]` (E12), so
  the word is rendered literally, "to cleanse", and left for a human.
- 0148C *quomodo et supereminentibus essentiis* is rendered "as also supereminent essences", which follows Eriugena's own gloss
  (*eo scilicet modo, quo supereminentium essentiarum imagines fieri oportet*).
- 0148C lemma *Hoc quidem et nostrum sublimius futurum esset* is rendered "This indeed would also have been more sublime for ours". The
  lemma is elliptical, and Eriugena's gloss supplies *animum*.
- **0149C.** The page prints *pro quo transtulimus **laudem** oratione* (accusative singular, a real word), while his lemma two lines up, and the next clause, have *laudum*. Pattern 18 (ruling 4): "*praise by oration* [cj: *laudem*; read *laudum*, "oration of praises"]" (R1 F35).
- **0149D comma after *deformes*.** The archive copy may set one and Princeton does not settle it. It does not affect the English,
  so this is a crux only.
- 0150B *prophetizas*: Floss's VL ²¹ reports ABC *propheticas*. The English renders Floss's text ("prophesy").
- 0150C *grano sinapeos* is rendered "a grain of mustard" (Mt 13:31 by allusion, not quoted, so there is no `[var:]`).
- **0150D.** *causam esse, nostram videlicet proportionem*: "namely" is kept, the one exception to ruling 1 in 0000–0011. "is, that is, our proportion" would read as a gloss on the copula (R1 F53).
- 0151A *cogitationibusque gravatarum* is rendered "and … thought-burdened". *gravatarum* is Floss's conjecture (VL ⁷,
  twinned). Both the conjecture and *cogitationibus* (B∗ corr. *cognitionibus*) are rendered as printed.
- 0151B *gnostica summae contemplationis virtute* is rendered "by the gnostic power of the highest contemplation".
- 0151B VL ¹⁰ twin: B∗'s margin names "this gloss of J° Scotus and J° Sarracenus". The abbreviation J° is kept as printed.
- **Clean**: apart from the 0147A stop, there is no word divergence in 0146D–0151C.

## 0008 (cols 0151D–0154A)

- **0152A Sap 1:4 `[var:]` fired.** The page reads *in malivolam animam non intrat sapientia* (present tense), and the Clementine reads
  *in malevolam animam non introibit sapientia* (future). It is rendered "wisdom does not enter …".
- **0152A 1 Cor 13:12 `[var:]` fired.** The page reads *nunc videmus per speculum et aenigmate, tunc autem videbimus facie ad
  faciem*, and the Clementine reads *Videmus nunc per speculum in aenigmate: tunc autem facie ad faciem*. The page has *et* for *in* and
  adds *videbimus*. Floss's VL ¹⁹ reports C *in aenigmate*. It is rendered "through a mirror and an enigma".
- 0153A Is 6:1 (*Vidi Dominum sedentem super solium*) and Apc 12:1 (*Mulier amicta sole, et luna sub pedibus ejus*)
  agree with the Clementine and are truncated quotations, so there is no `[var:]`. *Iratus est Dominus* is verbatim in several places
  (Zach 1:2, 3 Rg 11:9). *exarsit furor ejus* is a stock phrase (*ut saepissime legitur*) with no single source verse in the
  Clementine, so there is no `[var:]`.
- 0151C lemma *Est enim non omnis sacer, neque omnium … scientia* (1 Cor 8:7 behind the Dionysius) is rendered as
  Eriugena's Latin, "For not every one is sacred, nor … is knowledge of all". It is a lemma, so there is no `[var:]`.
- **0152B.** Lemma *dehonestari dicens referri sit turpes formationes …*: *sit* is a real word and the clause does not construe. The English is no longer silently *si* ("when"). It is rendered as printed with Pattern 18: "saying that [they] are dishonoured, to be referred is [cj: *sit*; read *si*, "if"] foul formations to the deiform and most holy dispositions". The internal control is the gloss's *si eis turpes tales formationes … referantur* (0152C) (R1 F38; ruling 4).
- 0152C *quasi consequens* is Floss's text "ex textu versionis" (VL ³⁰). It is rendered "as it were consequent".
- 0153B lemma θεαρχίας is carried in Greek and later rendered by Eriugena's gloss (*summae Deitatis*). *thearchica* (0153D) is
  rendered "thearchic".
- 0153D lemma *deficientibus et sic thearchica ad veritatem similitudine* is rendered "and failing even so in thearchic likeness
  to the truth". This follows his gloss (*deficiunt tamen … divina similitudine … dum veritas consulitur*).
- 0154A *caracterizante* is rendered "characterizing", with his gloss "figuring or forming".
- 0153C a possible faint comma after *laudatur* (archive copy only) does not affect the English and is not filed.
- **Clean**: there is no word divergence in 0151D–0154A.

## 0009 (cols 0154B–0159D)

- 0154C *invia, et investigabilis* is rendered "impassable, and unsearchable": *investigabilis* in the negative series means
  "not to be tracked out" (as Rom 11:33 *investigabiles viae*).
- 0155B *depulsiones* / *intentiones* are rendered "depulsions" / "intentions", and kept apart from Eriugena's glosses *negationes* /
  *affirmationes* ("negations" / "affirmations") and the Greek ἀποφάσεις / καταφάσεις (carried in Greek).
- 0155B *non autem intentiones … compactae et convenientes sunt* is rendered "and not the intentions … are compact and
  fitting". The negation stays where the Latin puts it, and the full stop before *Vere enim* is kept, so the protasis
  (*Si … verae sunt …*) finds its apodosis only at *Profecto … aptior est*. Rendered as printed.
- **0156C.** *de aquila humana vultu configurata*: *humana* does not agree with *vultu*. One letter from *humano*, the only word the phrase can be, so E12 applies: "with a human face", no marker (R1 F45).
- **0157B *decora indulos vestimenta*.** The twin has *indulos*. The plate (n115) and Princeton PA157 print *indutos*. The TEI patch is filed and the
  English renders it "clothed in comely garments".
- **0156D.** The formula is rendered in its own shape, "as it is translated expressly, last,". The old English made "last" the word being translated (R1 F42).
- **0157B.** Lemma *reducunt magis dissimiles … similitudines*: *magis* goes with *reducunt*, per his gloss (*dissimiles … similitudines magis quam similes … animum nostrum reducere*), and *bene sapientum* is "rightly wise". *velut significantius transfertur* "as it is translated more significantly" (R1 F41).
- 0157C *intelligibiles naturaliter substitutiones* is rendered "the naturally intelligible substitutions"; *substitutio* is his word.
- 0158C προσύλον ἡμῶν and 0158D ἀνωφερὲς τῆς ψυχῆς are carried in Greek (E3). *sursum versus animam* is rendered "the
  upward-turned soul" in both the lemma and his comment on his own translation.
- 0158C lemma *tanquam neque justo neque vero probante esse, neque valde materialibus* is rendered "as though neither the just
  nor the true approved it to be so, nor the very material things". This follows his gloss at 0159A–B.
- **0159B *neque valde res ipsae materiales fiunt incircumscriptibilium spirituum, similes sibi esse supercaelestes
  essentias approbant*.** The two finite verbs have no connective, and *similes* is Floss's conjecture (VL ¹⁰; ABC *similia*).
  It is rendered as printed without supplying a "nor": "nor very much do the material things themselves of the uncircumscribable spirits
  become, approve that …". Flagged for a human.
- 0159A Rom 7:25 *mente servio legi Dei, carne autem legi peccati* agrees with the Clementine (*Igitur ego ipse*
  dropped by the quotation), so there is no `[var:]`.
- 0159A *subpungens seu substimulans* is rendered "pricking from beneath, or goading from beneath".
- 0159C *ut Abraham et Tobiae* is rendered "as to Abraham and Tobias" (the angels of Gn 18 and Tb 5, by allusion).
- **Clean** apart from the 0157B word.

## TERMS

| Latin | English as used |
|---|---|
| *ierarchia* | hierarchy |
| *theophania* | theophany (not in this range) |
| *symbolum* | symbol |
| *superessentialis* / *superessentialitas* | superessential / superessentiality |
| *anagogicus* | anagogic |
| *theologia* | theology |
| *theologi* | theologians |
| *formatio* / *reformatio* | formation / re-formation |
| *reformare* | re-form |
| *descriptio* | description |
| *figmentum* | figment |
| *figuratio* | figuration |
| *imaginatio* | imagination |
| *compositio* | composition |
| *deiformis* | deiform |
| *intellectus* | intellect (pl. the heavenly intellects); "understanding" only for *intellectus aperitur* (0145C) |
| *animus* | mind (*animi caelestes / divini* "heavenly / divine minds") |
| *anima* | soul |
| *virtus* | power (heavenly powers; the Lord's mighty works, 0142C); virtue (of mustard, 0150C) |
| *essentia* / *substantia* / *subsistentia* | essence / substance / subsistence |
| θεαρχία, *thearchicus* | θεαρχία in Greek; thearchic |
| *Deitas* / *Divinitas* | Deity / Divinity |
| *depulsio* / *intentio* | depulsion / intention |
| *negatio* / *affirmatio* | negation / affirmation |
| *eloquia* | oracles |
| *dissimilis similitudo* | dissimilar similitude |
| *speculatio* | speculation |
| *contemplatio* | contemplation |
| *contuitus* | gaze |
| *phantasia* / *phantasma* / *phantastice* | phantasy / phantasm / phantastically |
| *absolutus* | absolute (bare predicate); "loosed" with ablative of separation (0145A) |
| *passibilis* / *passibiliter* | passible / passibly |
| *reductio* | reduction |
| *manuductio* | manuduction |
| *proportio* / *analogia* | proportion / analogy |
| *gnosticus* | gnostic |
| *supermundanus* / *supermundalis* | supermundane |
| *supercaelestis* | supercelestial |
| *archistrategus* | archistrategus (pl. archistrategi) |
| *poetria* | poetry |
| *substitutio* | substitution |
| *aenigma* | enigma |
| *figura* / *forma* / *species* / *effigies* | figure / form / species / effigy |

> **Superseded (2026-12-08):** this TERMS table and the VL/vl-prose call above are harmonised in `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds D–G. The changes made to this range are listed in that folder's `RUN.md` § Harmonisation.

---

## Cruces — 9180, stint C: chunks 0010–0014 (cols 0160A–0178B)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint C, 2026-12-08.
Governed by `translation-style.md` (Pattern 7, E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` and
`data/briefs/E3-STINT-BRIEF.md`. Lemmata are rendered as Eriugena's Latin version prints them, never
conformed to the Greek; no `[gr:]`. Where Eriugena himself cites the Greek, it is carried in Greek script (E3).

**Plate.** Every column of the range was read at the archive plate, leaves n116–n125 (corners read on every
leaf; `leaf = (odd column + 73)/2` held throughout). Reads: `data/briefs/9180-PLATE-READS-0010.json`.
Floss rows: `data/briefs/9180-PLATE-NOTES-0010.tsv`. TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0010.md`.
⚠ **The second witness (Google Books Princeton `YkVOAAAAYAAJ`) was NOT consulted**: the signed-src fetch the
witnesses brief prescribes was refused by this session's permission classifier. Every read below is the
archive copy alone. That matters for letter-level claims (none are made: E12) and for the `[var:]` the
run brief wants a second witness for at word level; the `[var:]` fired here are multi-word, clean on the
archive plate, and the coordinator may want the Princeton pages fetched before ship.

## Standing decisions for this range

- **Floss's VL layer, three manuscripts (A Vat. 652, B Mon. 580 with B* and B** later hands, C Brug. 1).**
  Bare readings, omissions, corrections and collation formulae (*Sic C*, *Sic text. graec. et versio*,
  *animatis om. textus graecus et versio*) are `vl`, Latin-only.
- ⚑ **Stint call, flagged for the coordinator: the B* corrector's marginal SENTENCES are `vl-prose`.**
  B's second hand writes glosses in the margin, some of them full sentences or questions (*Not. quod in
  angelis rationabilitas dic.*; *quid est ira in feris? Est cet.*; *Argumentum hic quod ignis in parte
  superiori non comburit …*). By the content test (E13, the asterisk ruling) they say something, so they
  get an English `[nt:]`. Word-level glosses (*i. e. imitantur*, *vel pantherae*) and rubric-like
  headings (*De superbia laudabili*) stay `vl`. The single-codex works (9176, 21405) never met this class;
  peers A/B may have ruled the other way, and the layer column is the only thing to flip if so (plus the
  English twin).
- *immitis* "unmeek", *mitis* "meek": kept as one word-pair because Eriugena's argument (0161B–C) turns
  on *Beati mites* against *immitem quietem*.
- *Est* + infinitive at the head of a lemma (0160B *Est ergo ex omnibus intelligere*, 0164A *Est itaque
  non dissonas reformare*) is rendered literally, "It is therefore … to …", not "It is possible": Eriugena
  glosses the bare *Est* with *hoc est oportet* (0164B), and the English must leave him something to gloss.

## 0010 (cols 0160A–0165A)

- **0160A Gn 1:31 `[var:]` fired.** The page: *et vidit Deus, et ecce omnia bona valde*; Clementine *Viditque
  Deus cuncta quae fecerat, et erant valde bona*. The lemma just above (Dionysius's *omnia bona valde*) is
  where the wording comes from.
- **0160B, 0164A (standing).** Lemma *reformare* "to re-form". Eriugena's note at 0164B (*maxime hae tres: re, et, ad*) has to have its *re* visible (R1 F46).
- **0161B.** *severa et inflexibilis in amore caelestium virtutum incommutabilisque possessio*: the genitive goes with *amore* (R1 F50b). *primaque bona, summoque bono proxima*: one group, "the goods both first and nearest to the highest good" (R1 F50c).
- 0161C Mt 5:4, Eph 4:26, Col 3:2: agree with the Clementine. 0163C 1 Cor 1:25 *Stultum Dei sapientius est
  hominibus* against Vulg. *quod stultum est Dei, sapientius est hominibus*: a compression, same sense; no `[var:]`.
- **0162B.** *formicam* is a real word ("ant"). Pattern 18 (ruling 4): "the invisible and ant [cj: *formicam*; read *formificam*, "form-making"] beauty". The sense control is his gloss *ex qua omnis forma et pulchritudo facta est* (0162C). Floss prints no VL at the word (R1 F49).
- 0162B *Et potentiam excipit quidem in sufficienti*: rendered "And power it receives indeed in the
  sufficient", the construction Eriugena's gloss assumes (*puritatem suscipit in sufficienti, hoc est forti
  …*). Floss's VL ³³ (n117, translated as `[nt:]`) says Eriugena read ἐκλάβοι μέν for Corderius's ἐκλάβοιμεν;
  the Greek accents in that note are not settled on the 1-bit scan.
- 0162C *τὸ ἀκρατές*: Eriugena's "ambiguous Greek", carried in Greek (E3); his two Latin renderings,
  *potentiam* "power" and *puritatem* "purity", kept distinct.
- 0163A *catholicam reductionem*: "catholic reduction", his word, where the lemma had *universalem
  revocationem* "universal recall".
- 0163A *sufficientem.,*: the stray point is Floss's VL key ³ as digitized (plate n118); TEI patch filed; no
  effect on the English.
- **0164A.** *et eisdem non similiter, … proprietatibus definitis*: an ablative absolute ("the properties … being defined"), per his gloss *eisdem similitudinibus non eodem modo consideratis … proprietas definitur* (R1 F48).
- 0164B *re, et, ad; ἀνά, καί, πρός; κατά*: carried as printed (the Latin *re, et, ad* italic). Eriugena's
  three Latin "prepositions" are his equivalents of the Greek; *et* answering καί is his, not ours to fix.
- 0164C ἀπηχήματα and ἀρχετυπίας carried in Greek (E3), his glosses *resonantias / resultationes*
  "resonances / reboundings" translated. Floss's VL ³² reports ABC ἀρχιτυπίας.
- 0162B "drawn from the natural [properties] of material things": the Latin *ex materialium rerum … naturalibus*
  has a substantival neuter plural with no noun; the bracket is the English-required word (E15 by analogy).
- **Clean**: no word divergence between plate and twin anywhere in 0160A–0165A except the 0163A point.

## 0011 (cols 0165B–0169B)

- **0166C "I am a consuming fire" `[var:]` fired.** The page puts it in the first person (*qui de seipso ait:
  « Ego sum ignis consumens »*); Dt 4:24 and Hbr 12:29 say it of God in the third. The marker names both.
- **0167A Ct 1:11 `[var:]` fired.** Plate n120 prints *nardus in ea dedit odorem suum* (clean, two words);
  Clementine *nardus mea*. Floss prints no VL note there. Rendered "the spikenard in her", which the
  gloss's *sub figura Ecclesiae* fits.
- 0166C Jo 7:38, 0167B Eph 2:14, 0168C Is 53:8, 0169A Ps 138:15, Gal 1:1: agree with the Clementine
  (Eph 2:14 *est enim* / Vulg. *enim est*, order only). 0167C Gal 3:28 *In Christo enim … non est masculus
  neque femina*: Eriugena's compression of the verse, same sense; no `[var:]`. 0168C Ps 21:7 lacks *autem*;
  0168A 1 Tm 2:4 (unquoted) has *in agnitionem* for *ad agnitionem*: no `[var:]`.
- 0165B the lemma's italic is broken by Eriugena's own *videlicet Deitatem* and *hoc est mundi partibus*;
  the English keeps the three italic runs where the Latin has them (the verb *laudant* moves into the first
  run by English order).
- 0166A *gnostica virtute*: "gnostic power". *practicae … physicae … Theologiae*: "practice … physics …
  Theology", the three Maximian stages, capital *T* as printed.
- 0166A *quae sola divina, omnem intellectum superantia, … considerat*: *superantia* (Floss's conjecture,
  VL ¹³: the codices *superant a gnostica* / *agnostica* / *superat*) agrees with *divina*; rendered
  "which considers divine things alone, surpassing all intellect".
- 0167B *angulositatem* (0167B) and *angularitatis* (0167C) kept apart as "angulosity" / "angularity";
  Floss reports C *anguloritatem*. 0167D *angularem* is Floss's conjecture (VL ¹⁵).
- 0167B *Judaei perfidi*: "the faithless Jews" (E4, Pattern 7).
- 0168A **pantheri** (*Mysticus quoque pantheri est. Pantheri quippe dicitur quasi panther, hoc est
  bestialissimus*): the form is printed twice, clean on the plate; Floss's VL ¹⁸ *Sic ABC* confirms all three
  codices. It is Eriugena's etymology (πᾶν + θήρ, "all-beast"), so the form is carried in italics and *panther*
  likewise; the lemma's genitive *pantheris* is "a panther". *pardalis / pardalin* "leopard", *ursa* "she-bear".
- 0168A περὶ φύσεων: carried in Greek (E3): Eriugena's citation of his own *Periphyseon*.
- 0168B *Addam vero et quod omnium vilius esse et magis significare visum est*: "viler than all and to
  signify more"; Eriugena's alternative translation (*vel ut expressius transfertur, magis obscurum vel
  dissimile*) rendered as his.
- 0168C *Ego sum vermis, et non homo vermis*: "I am a worm, and not a man-worm", the reading his second
  interpretation needs.
- 0169A *Esse enim omnium est, superesse Divinitatis*: "For the being of all things is the superbeing of
  the Divinity" (the genitives are predicative).
- **Clean**: no word divergence between plate and twin in 0165B–0169B.

## 0012 (cols 0169C–0174A)

- **Three twin defects, all ours, all patched (`9180-PENDING-TEI-PATCHES-0010.md`), the English renders the plate:**
  0171A *neque valet neque valet neque vult* (plate n122: one *neque valet*; dittography in our twin, so
  no `[d:]`); 0171C *vel ut transfertur* (plate *vel ut ¹⁴ expressius transfertur*: our twin lost
  *expressius*; Floss's VL ¹⁵ *vel ut — similitudines om. A* spans the word); 0173C *unformia* (plate
  *uniformia*; Eriugena's comment at 0174A repeats *uniformia*). The *expressius* loss was missed by the
  visual pass and caught by a tesseract-vs-twin diff run over every leaf afterwards (it re-confirmed the
  other leaves clean).
- 0171A *[dicit]* is Floss's own bracketed supplement (on the plate; his VL ¹: *dicit om. ABC, add. ex
  coni.*). The English keeps it as "[says]": it reads like an E15 bracket but is Floss's.
- 0171A 2 Cor 3:6 *Littera occidit, spiritus autem vivificat*: Vulg. *littera enim occidit*; a dropped
  connective, no `[var:]`. 0173C Mt 7:6 (*ut eloquia aiunt, in porcos projicere*) is Dionysius's allusion
  inside the lemma, not a quotation; no `[var:]`.
- *agalma / agalmata* kept (the passage is an etymology of the word); ἄγαν ἅλμα carried in Greek (E3).
  0170C εὐχείρωτα carried, *tractabilia* kept in italics with its gloss, as the Latin makes it the subject.
- 0172B lemma *Non enim fortassis aeque non nos in quaestionem … veniremus*: rendered literally with both
  negations ("we would not equally not come", 7a), because Eriugena's comment (*enim vacat; veniremus, et
  aeque non veniremus*) takes the double negative apart and needs it in front of him.
- *pontificatus* "pontificate", *specialis ierarchia* "special hierarchy" (0173B).
- 0172A *qui figuram bestialem ipsi circumdat … ipsum imaginat. Putat enim eum sic subsistere; non autem
  decipitur*: the two subjects (the one who images God in human splendour; the one who gives him bestial
  forms) are made visible as "[the latter] … [the former]" in brackets (E15): the Latin has no
  pronoun, and without one the English reads as if the same man both thinks and is not deceived.
- 0172B *Non fortassis, inquit; … enim, vacat; veniremus, et aeque non veniremus*: rendered "would we come, and equally would we not come", inverted, so that *veniremus* stays under the *Non fortassis* it completes (Eriugena re-assembles the lemma with *enim* struck out). A free-standing "we would come" asserted the opposite of the clause it belongs to. (R2 F7.)

## 0013 (cols 0174A–0176B)

- **Head, Floss's NOTA a** (n123, the first NOTAE row in this range): the heading words *Cujus praefatio
  — utilitas* are his supplement *ex coni. et ad fidem J. Scoti versionis*; translated `[nt:]` in the head
  line (precedent 21405/0003, 8382/0009).
- 0174A lemma *juxta inditas et divinitus illuminationes*: rendered as printed, "the illuminations implanted and divinely". The *et* does not construe; Eriugena's own repetition at 0175B reads *juxta inditas ei divinitus illuminationes* ("implanted in it divinely"), so *et* may be *ei*. No VL; not a negation, not marked. (R2 F12.)
- 0175A–0176A *sacrificium* (lemma, "sacrifice") and *hostia* (gloss, "sacrifice") share one English; the GLOSSARY fixes *hostia*. See the GLOSSARY proposal. (R2 F14.)
- **0175B lemma *ut optima, ut τελεταρχικά*:** plate n124 prints three *ut*; our twin has two. Patch
  filed; the English renders the plate ("as simple, as best, as τελεταρχικά").
- **0176A 1 Jo 1:7 `[var:]` fired.** The page: « *Sanguis Christi filii ejus, Patris videlicet, mundat nos ab
  omni delicto* »; Clementine *sanguis Jesu Christi, Filii ejus, emundat nos ab omni peccato*. Three word
  differences (*Jesu* lacking, *mundat*, *delicto*), clean on the plate. *Patris videlicet* is Eriugena's own
  gloss inside Migne's guillemets; left inside them, as printed.
- 0176A *in negationibus mysticae theologiae … « Neque hostia est »*: Dionysius, *De mystica theologia*,
  not Scripture; nothing to collate.
- τελεταρχικά / τελεταρχική / τελετὴ ἀρχῆς carried in Greek (E3); *hostia* "sacrifice" (Eriugena's
  etymology turns on it), *purgativa* "purgative".
- **0176A–B lacuna.** The leader dots are carried exactly as the twin has them (9 + 27), and Floss's
  bracketed italic note is translated in place, its quoted Latin (*ipsa videlicet divina*, *luminum
  dationis acceptivum*) kept with an English gloss so the reader can see the join he describes. Floss's
  VL ²¹ (B* and a fifteenth-century hand on the lacuna) is translated as `[nt:]`.
- *scientia* "knowledge", *notitia* "notice", *cognitio* "cognition" kept apart (0174B).
- verify warns ratio 1.75 on this chunk: the long Floss note and the [var:] are counted; no padding.
- Collation otherwise clean.

## 0014 (cols 0176C–0178B)

- **Seam with stint D at n125:** this stint took VL 1–14 (cols 177A–178B); VL 15ff. and cols 178C–D are D's
  and were not read here.
- Head `## CHAPTER VII.` and the opening leader dots (27) carried as the twin has them.
- 0176B–C *deividam*: carried as a coinage, "the deivid", with Eriugena's own gloss following (*Deum videlicet
  considerantem speculationem*). Floss's VL ²² reports B* *et nudam*. *tereticam* "theoretic".
- 0177A lemma: elliptical in the Latin (*Ipsa autem … sedium … exaltari … ferens … collocatum*); Eriugena
  supplies *nominatio* and *docet* himself (*superioribus similiter subauditur: nominatio*; *docet hoc
  diligenter*), so the English supplies "[naming]" and "[teaches]" in brackets (E15) and leaves the
  participles as they stand. The same in his re-translation at 0177A (*In hac sententia patet, quaedam …*).
- 0177B ἐπηρμένων, ἐπάρω, ἐπαίρω carried in Greek (E3), clean on the plate; *compango vel aduno* "I compact
  or I adunate", *sustollo* "I lift up". Floss's VL ⁹ (his own argued conjecture *sublevo*) translated as
  `[nt:]`, as n117 ³³ was.
- *suggestum* "platform", *sedile* "seat", *deiferum / deigeram* "God-bearing / God-carrying".
- Collation clean (177A–178B).

## Chunks found clean at the plate

0010 (except the stray point at 0163A, no effect on the English), 0011, 0014. 0012 and 0013 carry the four
twin defects above, all ours, all patched; none is a claim against Floss or Migne, so no `[sic:]` anywhere.

## TERMS (stint C choices; ⚑ = may clash with a peer stint)

| Latin | English | note |
|---|---|---|
| hierarchia / ierarchia | hierarchy | |
| theologia / theologus | theology / theologian | |
| theosophi | theosophers | ⚑ |
| animus | mind | |
| mens | mind | (both "mind"; context decides) |
| similitudo | similitude | ⚑ (not "likeness") |
| imago | image | |
| imaginatio | imagination | |
| forma / figura / figuratio | form / figure / figuration | |
| species | appearance; *per speciem* "by sight" | ⚑ |
| speculatio / contemplatio | speculation / contemplation | |
| virtus | power (heavenly powers); virtue (moral) | ⚑ |
| intellectualis / intelligibilis | intellectual / intelligible | |
| intellectus | understanding (of a text, a symbol); intellect (the faculty, the angels) | ⚑ |
| essentia / substantia / subsistentia | essence / substance / subsistence | |
| furor / ira | fury / wrath | |
| concupiscentia / desiderium / concupiscibile | concupiscence / desire / the concupiscible | |
| passibilitas / passibilis | passibility / passible | |
| rationabilis / irrationabilis / rationabilitas | rational / irrational / rationality | |
| insensualitas | insensibility | |
| mitis / immitis | meek / unmeek | ⚑ |
| quies / quietudo | repose / quietude | |
| superessentialis | superessential | |
| adunatio / aduno | adunation / adunate | |
| resonantiae / resultationes | resonances / reboundings | |
| Theophania | Theophany | |
| symbolum / sacramentum / mysterium | symbol / sacrament / mystery | |
| agalma | *agalma* (kept) | |
| anagoge | anagoge | |
| angulositas / angularitas | angulosity / angularity | |
| pardalis / ursa / pantheri | leopard / she-bear / *pantheri* (kept) | |
| inconversibilis | inconvertible | |
| revocatio / reductio | recall / reduction | |
| luculentia / luculentus | brilliance / brilliant | |
| gnostica virtus | gnostic power | |
| practica / physica / Theologia | practice / physics / Theology | |
| pontificatus | pontificate | |
| scientia / notitia / cognitio | knowledge / notice / cognition | ⚑ |
| hostia | sacrifice | ⚑ (not "victim", not "host") |
| suggestum / sedile | platform / seat | |
| deiferus / deigerus | God-bearing / God-carrying | |
| deivida | the deivid (coinage kept) | |
| Judaei perfidi | the faithless Jews | |
| *Est* + infinitive (lemma) | "It is … to …" | ⚑ |
| *hoc est* / *id est* / *videlicet* / *scilicet* | that is (all four; E1) | |
| *Ac si diceret* | As if he said: (E2) | |
| *Notandum, quod* | It is to be noted that (E5) | |

> **Superseded (2026-12-08):** this TERMS table and the VL/vl-prose call above are harmonised in `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds D–G. The changes made to this range are listed in that folder's `RUN.md` § Harmonisation.

---

## Cruces — 9180, stint D: chunks 0015–0018 (cols 0178C–0198A)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint D, 2026-12-08.
Governed by `translation-style.md` (Pattern 7, E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`,
`data/briefs/E3-STINT-BRIEF.md` (with "Added after round 1") and `translate/eriugena-e3-ierarchia/GLOSSARY.md`.
Lemmata are rendered as Eriugena's Latin version prints them, never conformed to the Greek; no `[gr:]`.
Where Eriugena himself cites the Greek, it is carried in Greek script (E3).

**Plate.** Every column of the range was read at the archive plate (leaves n125–n135, corners read first on
every leaf; `leaf = (odd column + 73)/2` held throughout) AND on the second witness, Google Books Princeton
`YkVOAAAAYAAJ` (`pg=PA<odd col>`, signed `jscmd=click3` fetch, fresh cookie jar per page; every fetch
succeeded, no refusal; corners read on each). Each leaf: columns read by eye in strips, foot cropped full width,
and a tesseract `-l lat` OCR of each column diffed word by word against the twin, every hit checked at the
plate. Reads: `data/briefs/9180-PLATE-READS-0015.json`. Floss rows: `data/briefs/9180-PLATE-NOTES-0015.tsv`.
TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0015.md`.

## Standing decisions for this range

- Floss's VL layer: vl / vl-prose by the GLOSSARY preamble ruling. Two vl-prose rows in this range so far
  (n129 ¹¹ *in textu graeco legis …*, n129 ¹⁷ *forte leg. dici*), each with an English `[nt:]`. No NOTAE
  (lettered) layer on any leaf of the range: checked zero on every leaf.
- Floss's apparatus letters are flagged where neither copy settles them (`[s?]`, `[c?]`, `[u/e?]`), never
  supplied. Greek accents inside Floss's notes are left off where the 1-bit archive scan and the 575-px Google
  render do not settle them (said per row in column 6).
- *aestimare* "esteem", *existimare* "deem", *arbitrari* "reckon" (GLOSSARY), *judicare* "judge", *ducere* "hold":
  kept apart because Eriugena glosses one by another (*Aestimandum est, judicandum plane*; *aestimandum vel
  ducendum*; *existimandum, vel sicut planius transfertur, dicendum*).
- *A superioribus subauditur* "From the preceding it is to be understood:"; *suppletur* "it is supplied".
- *thearchia* in Latin letters "thearchy"; *kyriarchia*, *exusiarchia*, *theletarchia* likewise anglicised
  ("kyriarchy", "exusiarchy", "theletarchy"); Greek-script τελεταρχία, ἐξουσιαρχία kept in Greek (E3). ⚑ new terms.

## 0015 (cols 0178C–0186A)

- **Seam with stint C at n125:** this stint took VL 15–21 (178B–D; ¹⁵ and ¹⁶ stand in band B, below C's ¹⁴);
  C took 1–14. Col 178 from § 2 read and collated: clean.
- 0178B–C lemma *Omnis … speculationem … dependentem inflexibiliter esse*: rendered "That the speculation of every
  hierarchy … is inflexibly dependent", and Eriugena's gloss, which takes the words one by one (*Omnis, inquit,
  hoc est, universalis ierarchiae speculationem, definitionem plane, … inflexibiliter esse*), is rendered word
  for word in his order ("Of every, he says, … the speculation, plainly the definition, … to be inflexible").
- 0178D *negotiationem* "business": his plainer rendering of the lemma's *actionem*.
- 0179B lemma *collocatae* [sunt] *et veluti in, vestibulis*: Floss's square-bracketed supplement *[sunt]* is in
  his text (VL ⁶: *sunt* om. AB, extat in versione) and is carried "[are]". The comma after *in* is in the twin, and
  the archive plate (n126) shows a low mark after *in* consistent with it (Princeton's 575-px render does not
  settle a point); carried (Pattern 8): "as it were in, its vestibules ordered".
- 0179B *substantificam* "substance-making"; *superexcellentes* "superexcelling"; *supereminent* "are supereminent over".
- **0179D *vanisque imaginationibus*:** both copies print *vanisque*; our twin has *vanique*. The plate construes
  (*falsis … vanisque imaginationibus*, "the false and vain imaginations"), the twin does not. English follows
  the plate; TEI patch filed. The archive copy's *viveus* two lines below is worn type on that copy only
  (Princeton prints *vivens*, = twin): no patch, nothing in the English.
- 0179C–0180B *superfirmato templo … supercollocatas* "superplaced above every superfirmed temple". Eriugena's
  gloss (0180B) has the superlative *deiformosissimis virtutibus* where the lemma has *deiformibus*: plate and
  Princeton both print *deiformosissimis*; rendered "the most deiform-beautiful powers" (a *deiformis* +
  *formosus* compound, his, not a misprint).
- 0179D–0180A *Neque sicut nos, materialibus phantasiis … recipimur, ipsae recipiuntur*: "Nor, as we are
  received by material phantasies …, are they received": the lemma's *materialibus receptas phantasiis* taken
  as he takes it, literally.
- 0180A *contemptibili … vilitate et extremitate*: *contemptibili* agrees with *vilitate*, not *rerum*; rendered "…things, which is contemptible in comparison with …". (R2 F22.)
- 0180B *flecti enim non potest*: no expressed subject; rendered "for it cannot be bent", as printed.
- 0180C *motus stabilis et status mobilis* "a stable motion and a mobile state" (again 0191A).
- 0181A *omne quod a superiori se creatura non movetur … a nullo moveri non immerito dicitur*: both negations
  carried ("not moved by a creature higher than itself", "not undeservedly said to be moved by none").
- 0181A–B αὐτοκινητοί / αὐτοκινητός carried in Greek (E3) with his gloss *per se moti* "moved through themselves".
- **0181C *constitutaesint*:** our twin fuses two words; plate and Princeton set *constitutae | sint* across a line
  break. Our digitisation's fusion at the break (the class CLAUDE.md warns of); TEI patch filed; English
  "are constituted".
- 0181C lemma *incasualem ut et intransmutabilem … collocationem* "unfalling as also untransmutable … placing";
  *specialitas* "speciality" (calque; ⚑ new term). Eriugena glosses *incasualem* by *quod nunquam ruit*.
- 0181C–D *Propria plane deiformis specialitas, quam omnis appetit creatura, …, omnino casu et transmutabilitate
  caret, nulli creaturae … infert*: two finite verbs with no connective (asyndeton, or a lost *et* / *quae*). Clean
  on both copies; rendered as printed, "… altogether lacks fall and transmutability, brings neglect …".
- 0182A lemma *Contemplativasque iterum sensibilium symbolorum, aut intellectualium speculationis*: Eriugena then
  offers two construals (0182A *sensibilium … aut intelligibilium … speculationis*; 0182C *contemplativas
  sensibilium symbolorum … aut contemplativas speculationis … intellectualium*). The English keeps the Latin order
  ("contemplative, of sensible symbols or of intellectual ones, of speculation") so that both construals stay open.
- ⚑ 0182B *intimos divinos intellectus perspiciant* (what the angels see IN the theophanies, "the intellectual
  symbols"): by GLOSSARY *intellectus* test (2) this is the sense a symbol carries, so "the inmost divine
  understandings", although the phrase *divini intellectus* is otherwise listed under test (1). Likewise 0178D
  *divinorum intellectuum scientia* and 0183A *divinos deseruit intellectus* ("understandings"). 0179A
  *excelsissimos (divinos) intellectus* (the orders) = "intellects". Coordinator to confirm.
- 0182D *Elisaeus Naaman Syrum se in Jordane lavantem spirituali oculo vidit*: name as printed; an allusion to
  2 Kgs 5, not a quotation: no `[var:]`.
- 0183A: a second raised mark stands after *lucentis* at the line-end of the lemma (*et ² superessentialis et ter
  lucentis ·*), on BOTH copies. Floss's notes on the page run 1–29 with every key placed elsewhere; no note answers
  this mark. Not placed, not guessed (it may be a displaced key ² or a printer's mark).
- 0183A–B lemma *formificae et principalis pulchritudinis et superessentialis et ter lucentis contemplationis*:
  rendered in the Latin order; Eriugena's own gloss refers *superessentialis* and *ter lucens* both to the
  contemplation and to the hierarchy (0183B), and the English does not decide between them.
- 0183B *triluce* (italic, his rendering) and *triluca* carried as Latin coinages, italic.
- 0183C *in Verbo, per quod omnia* "in the Word, through which are all things" (neuter relative as printed).
  *in dono* "in the gift", lower case as printed.
- 0183C κάλλους (*formae* / *pulchritudinis*) carried; Floss's VL ¹² (*Emend., AB καλλου, C καλλοι*) is vl.
- 0184A *Non siquidem adhuc veluti parvuli in symbolis sanctisque figmentis divinam similitudinem … in nobis formamur, sed ut vere … approximantes … sunt*: rendered literally, "For not, still like little children, in symbols and holy figments, are we formed in ourselves to the divine likeness, …; but as truly … they are …". As printed, *Non* negates *formamur* and the sentence denies that *we* are formed in symbols, against s67 (*sicut nos*) and the chapter. The sense wants a comparison (*Non sicut nos … formamur, [ita illae] …*), but no printed word has gone wrong: what is absent is a *sicut* with no answering member, which is outside Pattern 18a's classes, so no `[cj:]` (put to the coordinator). B\*'s *formabimur* (VL ²¹) shows a reader meeting the same difficulty. The earlier "For it is not as we … are formed" was a repair by construction and is withdrawn. (R2 F23.)
- 0184A *qua nunc in fide deificamur, et in specie deificabimur*: *species* (1), "in sight" (GLOSSARY).
- 0184B *subjectissime* "most subjectly"; *praeoperatrix virtus* "pre-operating power" (as C 0176C).
- 0184C–0185A ἐπιστήμην, ἀναλυτική, διαιρετική, ἀναλυτικῇ carried in Greek (E3); *diaeretica vis* "diaeretic force".
  *reductiva seu reditiva* "reductive or returning".
- 0185A *Creatoris sui gratia praeventa* "anticipated … by the grace of its Creator" (prevenient grace).
- 0185C–0186A Eriugena's notes on his own version (ἀῤῥεπές, εὐπρέπεια, θεμιτόν, μυοῦμαι / μυοῦνται, τελεταρχὶα)
  rendered as his; the Greek carried as the twin prints it (accents not adjudicated at the plate).
- 0185C VL ¹¹ (vl-prose, `[nt:]`): AB *ἀρεπης* with π set above, C *panarepes*, and Floss's *in textu graeco legis
  παναῤῥεπής*. 0185D VL ¹⁷ (vl-prose, `[nt:]`): *forte leg. dici*; the `[nt:]` stands where the key does, after
  "can be translated", i.e. before the word Floss's codices garble (*transferri*: ABC *fieri*).
- **0186A *nuic loco*:** our twin's non-word; plate and Princeton print *huic loco*. TEI patch filed; English "this place".
- Expected verify mismatch: `note markers — Latin 0, English 2` (the two vl-prose twins) until merge.

## 0016 (cols 0186B–0190B)

- Leaves n129 (rest of col 186), n130, and n131 down to 0190B. Collation: CHECKED ZERO word divergences in
  cols 187–190B on both copies.
- **0187B–C `[var:]` Is 63:1:** *Ego … disputo justitiam et judicium Salutaris* (Dionysius' text in Eriugena's version)
  against Vulg. *Ego qui loquor justitiam, et propugnator sum ad salvandum*.
- 0187B lemma *Jesum in medietate docentem*: rendered "in mediacy", Floss's text (E9). The gloss twice says the opposite (s15 *immediate semper esse*, s16 *docentem eas immediate*), and B's *immedietatem* (VL ⁵) and Dionysius's ἀμέσως construe with it. Not a negation site; no `[cj:]`. (R2 F24.)
- **0188A `[var:]` Is 63:2, fired twice:** *quare tui rubra vestimenta?* and then *quare tui coccinea vestimenta?*
  against Vulg. *Quare ergo rubrum est indumentum tuum*. There is one marker for each quotation.
- 0187C Ps 100:1 *Misericordiam et judicium cantabo tibi, Domine* matches the Vulgate, so no marker.
- 0188A *quia ipse, dum … supereminent …, quaestiones reverenter appetunt*: rendered as printed, "he himself". The plural verbs want *ipsae* (the first essences); the nearest antecedent of *ipse* is Jesus (*ab ipso*). Number/pronoun class: declined under Pattern 18a (precedent 11064 @1064B), so the `[cj:]` was **demoted to this crux** by coordinator ruling 3. *Read ipsae*, "they themselves".
- 0188B the two Is 63:2 `[var:]`: both stand, because the second marks Eriugena's *coccinea* (from *meliora exemplaria*), which also departs from the Vulgate's *rubrum … indumentum*. *vel simpliciter transfertur* (no *ut*) is "or it is translated simply". (R2 F26, declined.)
- 0188D lemma *Non ergo prima … ierarchia … purgatur, et illuminatur, et perficitur*: `[cj: *Non*; read *Nonne*, "Is not …?"]` kept (ruling 3); English keeps the printed "Not". Reasons: the printed *Non* makes the English deny what the whole of § 3 asserts (s41–55); Eriugena's own *Ordo verborum* (s40) opens *Nonne*; Floss's VL ²⁹ has *B\* corr. Nonne*. Unverified suggestion only (no PG 3 Greek in the repo): the printed *Non ergo* may be Eriugena's word-for-word rendering of Dionysius's inferential οὐκοῦν (CH VII.3), which his *Ordo* then construes as *Nonne*; if so it is his calque, not a slip, and the marker still stands because the reader meets a false denial.
- 0188D VL ³¹ (vl-prose, `[nt:]`): *extenditur om. AB, addidi ex vers. et text. graec.*
- 0189A VL ² (vl-prose, `[nt:]`): ABC *quod*, where B\* put points under *quod* and wrote *et* in the margin. 0189B VL ⁷ (vl-prose,
  `[nt:]`): *et om. AB, add. ex vers. et text. graec.*
- 0190A *Discis quippe semper ab ipsa Deitate divina mysteria, quae eam latent*: rendered as printed, "thou learnest" (Pattern 17). *quae eam latent* shows the subject should be the first hierarchy (*Discit*). Person slip: declined under Pattern 18a (precedent 11064 @1154C), so the `[cj:]` was **demoted to this crux** by coordinator ruling 3. *Read Discit*, "it learns".
- 0186C *rex gloriae* / *Dominus virtutum*: an allusion to Ps 23:10, no marker. 0186D–0187A *in domo Patris mei
  mansiones multae* is an allusion (Jn 14:2), no marker.
- 0189A ἀπλέτου, 0189C οὐκ ἀπεικότως, 0188A εὐλαβῶς / Εὐλαβεία are carried in Greek (E3).
- 0189A *pontificata* "pontificated" (Eriugena calls the rendering *inusitatius* himself). *theletarchia*
  "theletarchy" ⚑.
- Expected verify mismatch: `note markers — Latin 0, English 3`.
- 0190A *perfectiorque earum scientia*: *earum* is the *doctrinae*; "the knowledge of them". (R2 F29.)

## 0017 (cols 0190C–0194B)

- Leaves n131 (from 0190B §4), n132, and n133 to 0194B. Collation: CHECKED ZERO word divergences.
- **0190D `[var:]` 1 Cor 2:10:** *spiritus enim scrutatur etiam profunda Dei*, where the Vulgate has *omnia*.
- 0191B–C lemma *ad eam … similitudine*, gloss *videlicet ad eam, communionem plane*: *eam* is feminine and cannot be God; Eriugena names the antecedent (*communionem*). Rendered "to it" and "to it, plainly the communion". (R2 F32.)
- 0191D–0193A *piissimam* "most pious" (×4), *valde laudabilem* "very praiseworthy": kept apart from *sanctissimus* "most holy". (R2 F35.)
- **0192A `[var:]` Ez 3:12:** *ex loco suo*, Vulg. *de loco suo*.
- **0192A `[var:]` Is 6:3:** *Dominus Deus Sabaoth, plena est omnis terra gloriae ejus*, Vulg. *Deus exercituum …
  gloria ejus*.
- 0190C VL ¹⁸ (vl-prose, `[nt:]`): Floss's sentence on B's correcting habit (*circumitu* / *circuitu*).
- 0192A VL ¹⁶ (vl-prose, `[nt:]`): the omitted lemma words *in quibus mirabiliter — eminentia*, which B's margin
  wrongly marks for insertion here. VL ¹⁷ (vl-prose, `[nt:]`): *in Graeco Θεός deest*.
- 0192C lemma *Quia theologicam scientiam … illuminata est* and s33 *illuminor a te artem*: the bare accusative is kept ("illuminated theological knowledge", "I am illuminated an art by thee"), because s33 defends exactly that construction (*est enim rata*). The paraphrase *in theologicam scientiam* keeps "into". (R2 F37.)
- 0193A VL ¹ and 0193B VL ⁶ (vl-prose, `[nt:]`): *add. ex vers. et text. graec.*
- 0191C VL ⁸: *Conj., AB et*, so the printed *est justum* is Floss's conjecture. It is rendered as printed ("as is just").
- 0193A–B *theodochis*, "theodoch" ⚑, kept as a loanword because Eriugena glosses it himself (θεοῦ δοχός,
  *Dei receptor*). 0193B–C *monas* / *enas* are italic as words where he discusses the words. Where they are
  predicated ("is a monad … a henad") they are rendered "monad" / "henad" ⚑.
- 0193D *intendit bonitatem suam* is printed (plate = twin), against the lemma's *extendens*. It is rendered "directs".
- 0194A *διειμι* is carried as printed (unaccented, as on the plate).
- 0194B *Finit capitulum septimum. Incipit octavum.* is italic as printed: "Here ends … Here begins …".
- Expected verify mismatch: `note markers — Latin 0, English 5`.

## 0018 (cols 0194C–0198A)

- Leaves n133 (from the chapter VIII head), n134, and n135 to 0198A. **Seam with stint E at n135:** only col 197 and 198A
  (keys 1–24) are taken. **Keys 25 onward (198B on, the §2 lemma *auditum* …) are left to stint E.**
- **Floss NOTA (a)** at the chapter VIII head (0194B), on the red-letter titles of A and B and B\*'s foot-of-leaf
  title. It is an fn row, with the English `[nt:]` in the head line (precedent 0174A, stint C).
- 0194D *Ignominiosum quippe est et minorationis et subjectionis, id est, servitutis indicium, pede ingredi*: *Ignominiosum* agrees with *indicium*; "it is an ignominious sign both of diminution and of subjection". *ex qua libera et absoluta*: ablative of separation, "loosed". (R2 F42.)
- 0196A *Videntium enim dicit pro visorum*: rendered "*videntium*, 'of the seeing', for *visorum*, 'of the seen'", so the active-for-passive point of the note stays visible. (R2 F46.)
- **0196B *reliquentem* → *relinquentem*:** our twin has lost a letter, and both copies print *relinquentem*. TEI patch filed;
  the English renders "not abandoning".
- 0195A *Non assimilat tyrannicarum dissimilitudinum ullo modo,* hoc est, *se tingit vel colorat illarum altitudo, unam esse tyrannicarum dissimilitudinum*: `[cj: *se tingit*; read *non se tingit*, "does not tinge itself"]` **fired** (coordinator ruling 3, decided on the construction). The gloss has its own subject (*illarum altitudo*), its own finite verbs and its own complement (*unam esse …*): it is a clause re-stating the lemma, not a gloss of the lemma's verb under the lemma's *Non … ullo modo*, so the negation cannot be shown governing it. Read alone it affirms what the lemma and s10–11 deny. Precedent 7561 @0648 (a dropped negation is glossable; the marker opens on the printed words). Floss's VL ²: *Sic C, A set ingit, B fringit, rad. corr. fingit*. The lemma's finite *assimilat* is now "Does not assimilate". (R2 F43.)
- 0194C VL ²⁰ (vl-prose, `[nt:]`): Floss compares the version (*cognominatio Dei imitatorias earum significat
  deiformes proprietates*) with the Greek.
- 0195A VL ⁶ (vl-prose, `[nt:]`): *ut legas irrepressibilem*. 0196C VL ³⁹ (vl-prose, `[nt:]`): B\* sets points under
  *quae* and writes *per* above. 0197A VL ² (vl-prose, `[nt:]`): the codices write δυναμοειδῆ so that it reads as
  δυναμοσίαν.
- 0195A VL ⁵ (*B minuti. B\* supra adscr. -ve*): the added syllable is faint on both copies (*-ve*, perhaps *-re*).
- 0195B–C κυρία (a Greek word) and *kyrian* (Eriugena's Latin accusative) are kept: *kyria* italic. Also *kyriarchia* "kyriarchy",
  *exusiarchia* "exusiarchy" ⚑, ἐξουσιοποιός / ἐξουσιαρχία carried in Greek.
- 0195D ὊΝ (capitals as printed in the lemma), and ὂν / ὄν / ὦν, carried.
- 0196A δόκομαι carried as printed (the verb is δοκέω; Eriugena's form). *videntium* "of the seeming" / *visorum* "of the seen".
- ("*virtus* is 'virtue' throughout … Under 'Powers', *potestas* is 'power'"): the English follows the GLOSSARY (coordinator ruling 5): *virtus* "power" in the Virtues passage, the order alone "Virtues"; *potestas* "authority" (0197B *intellectualis potestatis*, 0197C *abusiva potestate*, *potestates facit*, *potestatum princeps*), the order alone "Powers"; *potestativa virtus* "potestative power". (R2 F48.)
- 0196C *in superessentialem, divinam plane virtutem, quae se potentem facit*: rendered "which makes itself powerful" (direct reflexive). The clause glosses *potentificam* ("power-making"), so *se* may be indirect (the divine power makes the Virtues' strength powerful); B\* puts points under *quae* and writes *per* above (VL ³⁹), a reader resisting "makes itself". (R2 F47.)
- 0197C *quae … in ficta similitudine … praecipitatur*: *in ficta* as printed, where Floss's VL ¹⁴ has AB *inficta*.
- Expected verify mismatch: `note markers — Latin 0, English 5`.

## Chunks found clean

No chunk is wholly clean of divergence. The CLEAN COLUMNS (collation zero on both copies, at every word) are
178, 180, 182–185, 187–195, 197 and 198A. The divergences are 0179D, 0181C, 0186A and 0196B, all
filed as TEI patches.

## TERMS (stint D choices; ⚑ = may clash with a peer stint)

| Latin | English | note |
|---|---|---|
| aestimare / existimare / arbitrari / judicare / ducere | esteem / deem / reckon / judge / hold | |
| a superioribus subauditur | from the preceding it is to be understood: | |
| thearchia / kyriarchia / exusiarchia / theletarchia | thearchy / kyriarchy / exusiarchy / theletarchy | ⚑ |
| collocatio | placing | |
| incasualis / intransmutabilis | unfalling / untransmutable | |
| specialitas | speciality | ⚑ |
| supercollocare / superfirmatus | superplace / superfirmed | ⚑ |
| substantificus / deificus | substance-making / deific | ⚑ |
| negotiatio | business | ⚑ |
| formositas / decor | shapeliness / comeliness | ⚑ |
| deiformosissimus | most deiform-beautiful | ⚑ |
| theodochus | theodoch | ⚑ |
| ornatus | adornment | |
| praeventa | anticipated | |
| triluce / triluca | italic Latin | |
| similitudo / dissimilitudo | likeness / dissimilitude | GLOSSARY "likeness"; stint C's TERMS has "similitude" ⚑ |
| monas / enas | *monas* / *enas* (words); monad / henad (predicated) | ⚑ |
| potentificus | power-making | ⚑ |
| potestativus | potestative | |
| virtutiformis | virtutiform | |
| pontificata | pontificated | |
| εὐλάβεια | Greek kept; "timidity or bashfulness with love" (his gloss) | |
| fusio | outpouring | |
| unificus | unific | |
| anagoge | anagoge | |

---

## Cruces: 9180, stint E, chunks 0019–0022 (cols 0198B–0219B)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint E, 2026-12-08.

These cruces are governed by:
- `translation-style.md` (Pattern 7, E1–E13);
- `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`;
- `data/briefs/E3-STINT-BRIEF.md`, including "Added after round 1";
- `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds the vocabulary.

The lemmata are rendered as Eriugena's Latin version prints them. They are never conformed to the Greek, and no `[gr:]` is used. Where Eriugena himself cites the Greek, the Greek script is carried.

**Plate.** Every column of the range was read at the archive plate, on leaves n135–n146:
- The corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout.
- Each leaf was read in column strips with zooms, and its foot was cropped full width.
- A tesseract-lat OCR of every column was diffed against the twin on every leaf.

The records are in four places:
- Reads: `data/briefs/9180-PLATE-READS-0019.json`.
- Floss rows: `data/briefs/9180-PLATE-NOTES-0019.tsv`, 315 rows (295 `vl`, 18 `vl-prose`, 2 `fn`).
- TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0019.md`, five sites.
- A dry run in a scratch copy of the tree injected 315/315, and `verify-english` then passed 0019–0022, note-marker parity included. The real tree was NOT injected.

**Second witness: Google Books Princeton `YkVOAAAAYAAJ`, PA197–PA219, read 2026-12-08** by the coordinator's second reader (`data/briefs/9180-GOOGLE-READS-0019.md`; this stint's own fetch at PA201 had been refused by its session's permission classifier). Princeton is the same setting: all five TEI patches and all four `[var:]` are CONFIRMED there.

No `[sic:]` is fired anywhere. Several Floss notes were clipped at the archive copy's right margin. Princeton settled them (the TSV rows now cite it; harmoniser, 2026-12-08):
- n146 ⁴, ⁶, ⁸, ¹¹: printed whole on Princeton and recovered (*supra*, *Pro*, *C, ab*, *Sic*); and n146 ¹³, not flagged, had lost a word there (A *sed haec*), now recovered.
- n137 ³⁴ (*primo.*) and n142 ²⁷: complete as transcribed.
- n137 ³¹: siglum consistent with B\* on both copies (now `B*`).
- n141 ⁴, ⁸, ¹⁸: faint at the line end on both copies, ending where the faint word ends; ⁴ and ⁸ narrowed to `ips[a?]s`, `propri[a?]s`, ¹⁸ unsettled.

**Seams.**
- n135 (197/198) is shared with stint D. Only 198B–D was read and taken (VL keys 25–34); keys 1–24 are D's.
- n146 (219/220) is shared with stint F. Only 219A–B was read and taken (VL keys 1–14); keys 15–41, keyed from 219C onward, are F's.

## Standing decisions for this range

- **`[nt:]` twins.** By the GLOSSARY ruling there are 18 `vl-prose` rows. The B\* corrector's marginal sentences and questions are among them, as is a recent hand's sentence in codex A (n137 ⁶). So are Floss's verb notes: *add. ex conj.* (n136 ¹³), *fortasse legebatur* (n139 ¹⁴) and *addidi ex conj.* (n145 ¹³). There are also 2 `fn` (NOTAE).
- Two stint calls are flagged for the coordinator:
  - n136 ³¹ (*s. negotio captivitatis et reductionis Israel ut dictum est in prophetia*) is a summary sentence, so it is `vl-prose`.
  - n138 ³⁰ (*De justificatione impii, quod exigitur gratia et usus liberi arbitrii, seu bona voluntas*) opens like a *De* heading but continues as a *quod*-clause that asserts something, so it is `vl-prose`. If the coordinator reads it as a heading, flip the row to `vl` and remove the `[nt:]` at 0204B.
- **Kept `vl` as headings or word glosses:**
  - *De* headings and tags: n137 ²⁶ *Item de visione prophetica*, n140 ¹² *De visione in patria*, n141 ¹² *De archangelis*, n142 ¹⁸ *De angelis*, n142 ⁵ *Quaestio*.
  - Word glosses in *i. e.* or *vel* form: n143 ², ¹², ¹⁷.
  - n146 ⁶ (*Voci ut B\* punct. subj., et ad marg. adscr. quod*): a punctuation formula.
- **NOTA (a) in the chapter IX title** (n140, 0208C). Following the precedent of n123 0174A, its `[nt:]` is written inside the `## CHAPTER IX` head line of 0020, after "hierarchy". Floss's note opens with no siglum on the plate, and the English follows it as printed.
- ***Principes* / *Principatus*.** The chapter title and the lemmata call the order *Principes*, rendered "Princes". *Principatus* is rendered "Principalities" as the order's name (GLOSSARY) and "principate" otherwise (*angelorum imperia et principatus*, *ejus principatus*, *omnem principatum*, *intelligibilis principatus*). ⚑ The GLOSSARY has no row for *Principes*. See TERMS.
- ***videlicet* / *scilicet* are rendered "that is,"** throughout (GLOSSARY row, E1). *plane* is "plainly" and *profecto* "indeed". One case keeps "namely": B\*'s margin at n137 ³⁸ (*scilicet, i. e.*), so that the two are told apart.
- ***conditus* / *universitas condita*** is rendered "founded", keeping "establish" for *substitutio*. *conditor* is "founder".
- **Scripture `[var:]`.** Four were fired, each on a plate-read column with a divergence of more than one word that changes the sense:
  - 0204B Phil 2:7–8;
  - 0207A–B Ez 10:1–2;
  - 0215B Dt 32:8, in Dionysius's lemma;
  - 0216B Os 4:6, in the lemma.

  Collated and left unmarked, because the difference is one word or a truncation with no change of sense:
  - Mt 5:12, Jo 14:21, Jo 21:17, Ps 118:113 and Mt 26:38 (all 0201A–B);
  - Rm 3:28 (0203B, truncated);
  - Ps 8:6, *Minorasti* for Vulg. *Minuisti* (0204B, one word);
  - Dn 9:21–23, *nunc ego egressus sum*, *Tu autem* (0206C);
  - the second quotation of Ez 10:2 (0207B, truncated);
  - Dn 8:15–16, *inter Ulai* omitted (0207C);
  - Ps 135:5, *fecisti* for *fecit* (0216A);
  - Rm 1:28 (0216B);
  - Jo 1:9 (0217A);
  - Rm 1:21, *obcaecatum* for *obscuratum* (0217C);
  - Rm 2:11 (0218A);
  - Apc 19:10 (0214D).

## 0019 (cols 0198B–0208B)

- **0198B lemma *symbolum*, gloss *signum*.** The lemma's *symbolum* is "symbol" (GLOSSARY). The gloss's *signum* is "sign", and *argumentum* is "argument". The gloss changes the word; the English keeps the change.
- 0200A *et a participatione … efficiuntur*: Floss's *a* rendered ("are made … by participation"); B\*'s *in* (VL ¹⁹) is not adopted (E9). (R2 F52.)
- **0200B *principalium videlicet Virtutum*.** Migne capitalises *Virtutum* here for the first ranks around God, not for the fifth order. By the GLOSSARY, "Virtues" is reserved for the order's name, so it is rendered "the principal powers". ⚑ Flagged in case the coordinator wants the capital kept.
- **0201A εὐπάθεια.** *quod Cicero voluit transferre constantiam* is Eriugena's own report: Cicero's *constantia*, Tusc. IV, for the Stoic εὐπάθειαι. It is translated as it stands, and the Greek is carried as printed: εὐπάθειαν, εὐεργεσίαν, Εὐπάθειαι, εὐπαθείας, κακοπάθειαι. All are clean on the plate.
- 0201B *Obnoxii erant, sed signorum noxii sunt facti*: *obnoxii* "guilty" (as *obnoxios* throughout the passage), *noxii* "culpable", so the play on the two words is not collapsed into a tautology. ⚑ human check still welcome. (R2 F55.)
- **0201C Zech 2:4.** Eriugena himself sets the Seventy's *fructuose* against Jerome's *sine muro* and says the sense is one. No `[var:]` is fired, because the text already does that work.
- **0202B lemma *secures*.** Plate n137 shows *secure.* with a speck where the *s* stands; the twin has *secures*, "axes". The twin construes and a speck on one copy is not a reading, so under E11 the English follows the twin. No patch is filed. Princeton (PA201) shows the same *secure·* with a faint broken mark: two copies agree, which points to a weak sort in the setting, but it is a single letter, so the crux is not closed.
- 0202C B\*'s marginal `[nt:]` *ierarchicum scilicet, i. e., figuram ierarchicam*: *scilicet* rendered "namely", not "that is,", because *i. e.* follows at once and both cannot be "that is,". (Ruling 1 exception.)
- 0202D–0203A Ez 9:4–6: `[var: Vulg. Ez 9:4–6 …]` **fired** after the lemma (plate-read full, n137/n138; Clementine *signa thau … non parcat oculus vester … ne occidatis*). The lemma is Dionysius's paraphrase in Eriugena's version. *dare regnum* (lemma) against the gloss's *dare signum* (0203B s56) stays a separate ⚑ crux. (R2 F58.)
- **0203A lemma *dare regnum in frontes*.** Plate and twin both print *regnum* (CONFIRMED on Princeton PA203: six letters, clear *g*), but the gloss explains a *signum* (*et dare signum, crucis Christi videlicet*), and so does Ezekiel. Following Pattern 7, the English renders the lemma literally ("to give a kingdom upon the foreheads") and the gloss as printed ("to give the sign"). ⚑ **Needs a human:** it may be Floss's or his MS's slip, or Eriugena's version.
- **0203B *Velut simpliciter potest intelligi … sed per se ipsum Cherubim dixit*.** The syntax is loose. It is rendered word for word ("As though it can simply be understood: …; but the Cherubim through himself said …"), with no repair.
- 0203C–0204A *hoc quippe divinae gratiae per poenitentiam libero arbitrio committitur, divinae quidem gratiae per poenitentiam, libero arbitrio per providentiam*: the first member has no *per providentiam*; the English no longer supplies one. (R2 F56.)
- **0204A *filietatem*.** This is Floss's spelling of *filiationem*, a real medieval form, so no marker is used. It is rendered "filiation".
- 0204A Phil 2:7–8: the quotation's "obedient **to the Father**" (*Patri*) has no counterpart in the Vulgate (*factus obediens usque ad mortem*); moved here from the `[var:]` marker. (R2 F75.)
- **0204B *Obnoxii erant, sed signorum noxii sunt facti*.** Plate n138 prints exactly this. The argument wants something like *signo innoxii* ("made innocent by the sign"), but no witness prints that, so the English carries the words as they stand: "they were made guilty of the signs". There is no marker (it is not a single letter, and it is not ours). ⚑ **Needs a human.**
- **0204B Phil 2:7–8 `[var:]`.** Eriugena prints *in similitudinem hominum factus, obediens Patri usque ad mortem*. The Clementine reads *… factus, et habitu inventus ut homo. Humiliavit semetipsum factus obediens usque ad mortem*, without *Patri*. Fired.
- **0204D–0205A *quod nulla natura in ullo punietur* and Floss's NOTA (a).** The NOTA is translated whole (E10/E21), including Prudentius's two quotations as Floss gives them, with his ellipses. *in libro de praedest. cap. XVI* is rendered "in the book *On Predestination*, chapter XVI".
- **UPDATES the ⚑ 0206B *deformi* line.** 0206B lemma *de caelestium ierarchiarum deformi ornatu*: rendered "deformed" (was "deform", which read as a typo). Eriugena repeats his own lemma at 0207D–0208A as *deiformi ornatu*. *deformis* is a real word and construes (cf. *deformitas* of the scriptural figures, 0172C), so under ruling 4 it is rendered as printed; it is not a transposition (E13) and not a negation, so no `[cj:]`. The faithful English calls the heavenly adornment deformed. (R2 F60.)
- **0207A ἐζῆλθεν ὁ λόγος.** This is Eriugena's Greek as printed; the plate and the twin agree (for ἐξῆλθεν). It is carried as printed, with no marker.
- **0207A–B Ez 10:1–2 `[var:]`.**
  - Eriugena prints *quasi species similitudinis, soli apparuit super ea*, where the Vulgate has *similitudinis solii*, "of a throne". By Migne's comma, *soli* attaches to *apparuit*, so it is rendered "it appeared alone".
  - He also condenses verse 2 to *Ingredere in medio rotarum, quae sunt inter Cherubim, et effunde super civitatem*.
  - Both differences go in one `[var:]`. Eriugena himself quotes the fuller verse at 0207B (*subtus Cherubim, et imple manum tuam prunis*) and comments on the difference.
- 0207A Ez 10:1 *quasi species similitudinis, soli apparuit super ea*: "alone" kept, after Migne's comma. *soli* is not a nominative singular: it may be dative of *sol* or *solus*, or a nominative plural; the `[var:]` already gives the Vulgate's *solii* ("of a throne"). Every English is a guess; inside quoted scripture Pattern 14, not `[cj:]`, governs. (R2 F61.)
- 0207C Dn 8:16 *Gabriel, fac intelligere istam visionem*: rendered "make [him] understand this vision" (*istam* agrees with *visionem*). No `[var:]`: the Clementine Vulgate also reads *istam*; Douay's "make this man to understand" follows the *istum* of other Vulgate editions. Column 0207 is plate-read (n140, checked zero). The lemma's *Fac illum intelligere visionem* (0206B) is a different sentence and keeps "Make that man". (R2 F62.)
- **0208A *donec veniamus in unum*.** This is Eph 4:13 woven into the gloss without quotation marks, so it is not collated.

## 0020 (cols 0208C–0210A)

- **Head NOTA (a).** See the standing decisions above. *synage* (B's rubric *repetitio synage angelicae*) is kept as printed. Probably σύναξις.
- **0209A lemma *quantum possible*.** The plate prints *possibile*, and a TEI patch is filed. The English is unaffected.
- ***eductivum*, *principativus*, *princificum*, *superprincipale*.** Rendered as calques: "eductive", "principative", "princific", "superprincipal". The lemma's understood noun is supplied in brackets: "that deiformly principal eductive [character]".
- **0210A *taxis*, *taxiarches*, ἀρχός, ἀρχή.** Carried as printed.
- Collation of 208C–210A is clean apart from 0209A.

## 0021 (cols 0210B–0215C)

- **0210B ὁμοταγής / 0211C *omotages*.** Both are carried as printed, the Greek in Greek and *omotages* in Latin letters as Eriugena wrote it.
- **0211A lemma *hypophetico*.** Rendered "hypophetic", which is Eriugena's own gloss (*id est, propheticus*). Floss's VL n142 ³ says AB write *ypofetico* everywhere.
- 0212A *Cur autem non aequaliter omnes … capaces sunt*: *non* attaches to *aequaliter*; "why all minds … are not equally capable". (R2 F66.)
- **0213A *significantius … non sunt comparativa adverbia, sed neutralium nominum comparativa*.** This is Eriugena's grammatical note. "More significantly" is kept in the lemma so that his note has something to correct.
- **0213B lemma *sanctificare secundum*.** The lemma prints *secundum*; the gloss's *Ordo verborum* has *secundam* (Floss VL n143 ⁶: A *secundum*). The English has "the second" for both.
- **0213C *santificatur*.** The plate prints *sanctificatur*, and a TEI patch is filed. The English is unaffected.
- **0214A *Prima quidem ierarchia aestimanda est principari tertiae manifestius*.** The italic run here is Eriugena weaving lemma words into the gloss. Floss's VL n143 ¹³ conjectures *tertia* against ABC *tertiae*. The sentence is hard: the first hierarchy is said to rule over the third "more manifestly than the first rules over the middle". It is rendered literally. ⚑ A human may want to look at it.
- 0214A s65 *Prima quidem ierarchia aestimanda est principari tertiae manifestius quidem, quam prima ierarchia principatur mediae*: as printed the gloss makes *Prima … ierarchia* the subject, which contradicts s66 (*media ierarchia manifestior est quam prima, occultior vero quam tertia*). English literal (Pattern 7). The lemma's *Prima quidem* probably calques Dionysius's genitive of comparison (τῆς πρώτης μέν, "than the first"); unverified, no PG 3 Greek in the repo. (R2 F68.)
- **0214C δι' ἀλλήλων.** Carried as printed. Eriugena's version has *per consequentia*.
- **0215A *Ut enim in cum omnia convertuntur*.** The twin has *cum*. On plate n144 the first letter is broken, and Princeton (PA215) shows the same broken sort, so it could be *eum* or *cum* on both copies. Only *eum* construes, and the next clause (*ab eo omnia procreantur*) is its pair. By E12 the English gives the sense, "into him", with no marker and no patch.
- **0215B Dt 32:8 `[var:]`.** Dionysius's lemma reads *Statuit enim excelsus terminos gentium secundum numerum Angelorum Dei*, the Greek Bible's text. The Clementine reads *constituit terminos populorum juxta numerum filiorum Israel*. Fired once, at the lemma; the gloss's repetition at 0215C is not marked again.

## 0022 (cols 0215C–0219B)

- **0215C lemma *illum nationes*.** The plate prints *illuminationes*, and Floss's VL n144 ¹³ quotes the words. A TEI patch is filed, and the English renders the plate.
- **0216A *corrationabiliter*.** Rendered "co-reasonably", in both the lemma and the gloss. The gloss explains it as *convenienter … divino consilio*.
- **0216B Os 4:6 `[var:]`.** The lemma reads *Cognitionem enim Dei, ait, repulisti, et post cor tuum existi*; the Clementine reads *quia tu scientiam repulisti*, with no "gone out after thy heart". Fired.
- 0216B Os 4:6: the lemma's *et post cor tuum existi* ("and hast gone out after thy heart") has no counterpart in the Vulgate; moved here from the `[var:]` marker. (R2 F75.)
- 0216D–0217A *ut occulta et intelligibili admonitione intellectualis rationalem … reduceret*: read as printed, *intellectualis* is the nominative subject and *reduceret* active; the Latin needs no repair. the existing statement that the English "keeps the printed cases". (R2 F73.)
- **0217A *ita ut nulla propria potestate … obcaecari … valeant prohiberi*.** The construction is overloaded, with two infinitives hanging on *valeant*. It is rendered literally and left unrepaired.
- **0217B ὄψις.** Carried as printed, as Eriugena's own note. B reads *oys* (VL n145 ⁶, `vl`).
- **0217D *diffunditur*.** Floss added this by conjecture (VL n145 ¹³, `vl-prose`). The English renders Floss's printed text and gives his note in an `[nt:]`.
- **0218A lemma *altenigenae*.** The plate prints *alienigenae*, as does the gloss on the same page. A TEI patch is filed, and the English is "foreign".
- **0218C lemma *ad veram et solam divinitatem*.** Both copies appear to print the italic as *verum* (archive n145; Princeton PA217). It is still one letter, so no patch (E11). *veram* agrees with *divinitatem*, and the gloss (0219A) prints *veram*. Under E11 the English follows the twin. No patch is filed.
- **0218C *eis … convertit* and *eduxit*.** The objects are not expressed in the Latin, so "[men]" is supplied in brackets once.
- **0219A *contemplation*.** The plate prints *contemplatione*, and a TEI patch is filed. The English is "contemplation". The note at Floss VL n146 ¹ concerns *actu et*.

## Chunks found clean at the plate

- 0019 at word level: the collation was clean on all eleven columns, 198B–208B (n135–n140). The one letter in doubt is 0202B *secures*, where the twin is followed (E11).
- 0020, apart from 0209A *possibile*, a lost letter in our twin, patched.
- 0021, apart from 0213C *sanctificatur*, a lost letter, patched.
- 0022 carries three twin defects (0215C, 0218A, 0219A). All three are ours and patched; none is a claim against Floss or Migne.

## TERMS (stint E; GLOSSARY binds; ⚑ = new, or a choice that may clash)

| Latin | English | note |
|---|---|---|
| ierarchia, ierarchicus, ierarchice | hierarchy, hierarchic, hierarchically | |
| theologus, theologia | theologian, theology | |
| theosophi · divini sapientes | theosophers · the divine wise men | |
| Seraphim, Cherubim, Throni | Seraphim, Cherubim, Thrones | |
| Dominationes, Virtutes, Potestates | Dominations, Virtues, Powers | |
| Principatus, Archangeli, Angeli | Principalities, Archangels, Angels | |
| ⚑ Principes (the order, in the title and lemmata of ch. IX) | Princes | not in the GLOSSARY. Kept apart from *Principatus* because the text uses both, even side by side (B\*'s rubric *de principibus et principatibus*) |
| principatus (not the order) | principate | GLOSSARY |
| virtus | power / virtue / Virtues (the order only) | 0200B *Virtutum* (capital) → "powers", see the 0019 cruces |
| potestas | authority (*per provisorum propriam potestatem*) | |
| intellectus | intellect(s) (beings, faculty) · understanding(s) (*divinorum intellectuum* = of the sacraments, 0204A) | |
| species | species (*quasi species similitudinis*, *quasi species viri*) | |
| similitudo | likeness | |
| contemplatio · speculatio · speculamen · contuitus | contemplation · speculation · ⚑ speculation (*secunda speculamina*) · gaze | |
| ⚑ intuitus | regard | keeps "gaze" for *contuitus* |
| dispositio · ordinatio · ornatus | disposition · ordering · ⚑ adornment | |
| taxiarchia, taxiarches, taxis | taxiarchy, taxiarches, taxis | |
| teletarchis, teletarchia, teletarchicus · theletarchicus (lemma) | teletarchis, teletarchia, teletarchic · theletarchic | Floss's two spellings kept apart |
| ⚑ manifestativus | manifestative | |
| ⚑ eductivus · principativus · princificus · superprincipalis | eductive · principative · princific · superprincipal | calques |
| ⚑ hypophetic(us) · omotages · ὁμοταγής | hypophetic · *omotages* (kept) · Greek kept | |
| ⚑ communicativus, -e | communicative, -ly | |
| unificare | unify | |
| adunatio | unification | |
| manuductio | manuduction | |
| reductio · reditus · reversio · conversio | reduction · return · return · conversion | |
| ⚑ metalepsis | metalepsis (roman, glossed by Eriugena) | |
| hostia · immolatio | sacrifice · immolation | |
| ⚑ podere · perizomata · femoralia · succinctoria | podere · perizomata · breeches · girdles | |
| ⚑ secures · dolatilia arma | axes · hewing weapons | |
| ⚑ humanitas (divina et paterna = φιλανθρωπία) | humanity | literal, as Eriugena glosses it with *clementia* |
| ⚑ exercitativus | exercising | |
| ⚑ εὐπάθεια · κακοπάθεια · εὐεργεσία | Greek kept; Eriugena's *benefacientia* "beneficence", *malae passiones* "evil passions" | |
| ⚑ corrationabiliter | co-reasonably | |
| ⚑ superexpansus / superextentus · fontalis | superexpanded / superextended · fontal | |
| cognitio · scientia | cognition · knowledge (*rectas scientias* "right knowledges") | |
| ⚑ conditus (universitas condita) · conditor | founded · founder | keeps "establish" for *substitutio* |
| ⚑ filietas | filiation | |
| *hoc est* · *id est* · *videlicet* · *scilicet* | that is, | |
| *Ac si diceret* · *Ac si aperte diceret* | As if he said: · As if he openly said: | |
| *Ordo verborum* · *Sequitur* · *Notandum, quod* | The order of the words: · There follows: · It is to be noted that | |
| *subaudiatur* / *subauditur* · *ut subaudias* | it is to be understood: · so that thou understandest: | |

---

## Cruces: 9180, stint F, chunks 0023–0028 (cols 0219C–0242C)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint F, 2026-12-08.

These cruces are governed by:
- `translation-style.md` (Pattern 7, E1–E13);
- `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`;
- `data/briefs/E3-STINT-BRIEF.md`, including "Added after round 1";
- `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds the vocabulary.

The lemmata are rendered as Eriugena's Latin version prints them. They are never conformed to the Greek, and no `[gr:]` is used. Where Eriugena himself cites the Greek, the Greek script is carried as printed.

**Plate.** Every column of the range was read at the archive plate, on leaves n146–n157:
- The corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout.
- Each leaf was read in column strips with zooms, and its foot was cropped full width in four tiles.
- A tesseract-lat OCR of every column was diffed against the twin on every leaf.
- The second witness, Google Books Princeton `YkVOAAAAYAAJ`, **worked** this session. It is the same printing as the archive copy, with identical type damage. It was used at the patch sites and for clipped right margins on n146–n148, n150–n153 and n157.

The records are in four places:
- Reads: `data/briefs/9180-PLATE-READS-0023.json`.
- Floss rows: `data/briefs/9180-PLATE-NOTES-0023.tsv`, 381 rows (371 `vl`, 6 `vl-prose`, 4 `fn`).
- TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0023.md`, eight sites, two of them the coordinator's call.
- A dry run in a scratch copy merged all six round TSVs and injected 1736/1736. `verify-english` then passed 0023–0028, note-marker parity included. The real tree was NOT injected.

No `[sic:]` or `[var:]` is fired anywhere in the range.

**Seams.**
- n146 (219/220) is shared with stint E. Keys 1–14 (219A–B) are E's; keys 15–41 are taken here.
- n157 (241/242) is shared with stint G. 242D, the § 4 incipit, carries no key on this leaf, so **no note is left to G** from it. Keys 1–28 all stand in 241A–242C.

## Standing decisions for this range

- **`[nt:]` twins.** There are 6 `vl-prose` rows and 4 `fn` rows. Each has a translated `[nt:]` in the English at the keyed word:

  | key | col | note | chunk |
  |---|---|---|---|
  | n147 ¹⁶ | 0222A | B\*'s marginal gloss on *viritim* | 0023 |
  | n148 (a) | 0223A | ch. X title | 0024, head |
  | n150 (a) | 0228A | ch. XI title | 0025, head |
  | n152 ² | 0231A | *titulus om. A, add. ex conj.* | 0026, head |
  | n152 (a) | 0231A | ch. XII title | 0026, head |
  | n153 (a) | 0234A | ch. XIII title | 0027, head |
  | n154 ⁹ | 0235B | *simpliciter om., add. ex vers. et text. graec.* | 0027 |
  | n154 ¹⁵ | 0235C | *Exspectes: Sed ille alius seu alter* | 0028 |
  | n154 ³⁰ | 0236A | *proportionaliter om. AB, add. ex vers. et text. graec.* | 0028 |
  | n157 ¹⁰ | 0241B | *igneam om., addidi ex conj.* | 0028 |

  The head NOTAs follow E's precedent (0020): the `[nt:]` sits inside the `## CHAPTER` line before the closing ` .`.
- **Two stint calls are flagged for the coordinator:**
  - **n147 ¹⁶** (*i. e. singillatim vel ut expressius dicatur unam uni vel unamquamque unicuique vel singula singulis*). It opens like a word gloss (*i. e.*), but it runs on into a clause about how to say the thing more expressly, so it is classed `vl-prose`. If the coordinator reads it as a word gloss, flip the row to `vl` and remove the `[nt:]` at 0222A in 0023.
  - **n154 ¹⁵** (*Sic AC, B alium. Exspectes: Sed ille alius seu alter*). Floss proposes a reading in words, like *fortasse legendum*, so it is classed `vl-prose`. Its `[nt:]` keeps the proposed Latin in italics, because the point is a matter of Latin case.
- **Kept `vl`:**
  - The bare *Ex vers. et text. graec.*, *Conj.* and *Emend.* notes (e.g. n155 ⁵; n156 ¹⁵, ¹⁶, ¹⁹–²¹, ²⁵, ³³; n157 ¹², ¹⁴, ¹⁷, ¹⁸, ²⁷). Each names the source of the printed reading against the codices and adds no clause of its own. Only notes with a verb of adding (*add.*, *addidi*) are `vl-prose`, as with E's n136 ¹³ and n145 ¹³.
  - Word glosses: n154 ⁴⁰ (*quam scilicet distributionem*).
- **Floss's sigla.** A, B, C and B\* are kept as printed. *a. m.* (n157 ², ³) is *alia manu*; it appears in `vl` rows only. In the NOTAs, *litteris miniatis* is "in red letters", *atramento* "in ink", *punct. adj./subj.* "set points under", and *obliteravit* "blotted out". The codex spelling *Ysaias* is kept inside the NOTAs, and the title itself has "Isaiah".
- ***Seraphim* / *Cherubim* in the singular.** Eriugena uses both as singulars (*Praecedit itaque Seraphim alium Seraphim*; *ipse Seraphim*). The English keeps the Latin form in the singular ("one Seraphim precedes another Seraphim", "a Seraphim") rather than coining *Seraph*/*Cherub*. ⚑ See TERMS.
- ***virtus*.** "Power" throughout, as the general noun and as the lemmata's *virtutes caelestes*. It is "Virtues" only for the order (0229A *post Virtutes*, 0229C *ab ipso ordine virtutum*, *sanctarum virtutum*). Chapter XI turns on exactly this distinction: why all the orders are called *virtutes* though *Virtutes* is the name of one. In that chapter the order is "Virtues" wherever Eriugena means the fifth order, and the shared name is "powers".
- **Scripture.** No `[var:]` is fired. The range quotes almost no Scripture:
  - **Ps 81:6** (0240A, *Ego dixi, dii estis, et filii excelsi omnes*) agrees with the Clementine. Collated, no marker.
  - **Dt 32:9**, in the 0221C lemma (*facta est portio Domini*), is Dionysius's Greek Bible (ἐγενήθη μερὶς Κυρίου), where the Clementine has *Pars autem Domini, populus ejus*. The sense is the same: Israel is the Lord's portion. It is cited obliquely (*ait*), so it is left unmarked.
  - The other passages are allusions, not quotations, and are not collated. Mal 2:7 is behind 0231B *angelus Domini omnipotentis*, and Is 6:5–7 behind 0235A *se peccasse in verbis suis … in medio peccanti(s) populi* and *mundare labia*.

## 0023 (cols 0219C–0223A)

- **0219C/D *o Timothee, tuam summam sacerdotalem intelligentiam*.** Both copies print *tuam*, which our twin has dropped. The English renders the plate ("thy supreme priestly intelligence"), and a TEI patch is filed.
- **Lemma *veri Dei ministri* against gloss *viri Dei ministri*.** Both are printed so. Floss's VL 19 says AB have *viri* in the lemma and B\* corrected it. The English renders each as printed: "ministers of the true God" in the lemma, "men of God, ministers" in the gloss.
- **0220B *et consequenter archangeli per angelos sanctis hominibus propheticae formationis revelatae sunt*.**
  - It does not construe. Nominative *archangeli* has no verb of its own, and genitive singular *formationis* stands beside the plural *revelatae sunt*.
  - The English carries the nominative: "the Archangels, through the Angels, to holy men the prophetic formations were revealed". No preposition is supplied.
  - *formationis* is rendered by the sense *formationes* (E12, one letter; the plural verb settles it).
  - The preceding *Prius ergo angeli … principantur archangelis* is rendered as printed: Angels rule Archangels, against the order of the hierarchy. It is not repaired.
- **0220C *velaeque honorabiliter*.** Both copies set it as one word. Floss's VL 40 itself reads *vel aeque*, so the English is "or equally honourably", with no marker and no patch.
- **0220A *Hyperbaton est …*.** Eriugena's *ordo* is rendered as it stands. The lemma's word order is kept close so that the *ordo* has something to reorder.
- **0221C *Factus est, ut subaudiatur Israel*.** Eriugena's own alternative construal is rendered "He became, so that 'Israel' is to be understood, the portion of the Lord".
- **0221C lemma *in vere Dei famulatum*.** *vere* is the adverb: "truly into the service of God".
- **0222C *Ordo dictionum*.** *sequentes* is a second accusative beside *quascunque virtutes*, as in the lemma and gloss: "extend those following, whatever powers, …".

## 0024 (cols 0223A–0228A)

- **Head NOTA (a).** See the standing decisions. B\*'s *synagoge* is rendered "synagoge", as E rendered *synage* in 0020.
- **0223A rubric *trium. caelestium*.** The plate has no point. A TEI patch is filed. The English is unaffected.
- **0223A lemma *sic ipsa quidem honorabilissima*.** Both copies print *ipso*. That is one letter. *ipsa* agrees with *dispositio*, and the gloss repeats *ipsa honorabilissima dispositio*. Under E11/E12 the English follows the twin. No patch is filed.
- **0223A lemma *teletharchica*, gloss *teletarchica* / *teletarchis*.** Both spellings are printed so. E's rule keeps Floss's spellings apart, so the lemma has "teletharchic" and the gloss "teletarchic" and "teletarchis". ⚑ See TERMS.
- **0223A lemma *occultior et manifestior Divinitatis illuminatione purgatur*.**
  - The comparatives are nominative with *dispositio*: "more hidden and more manifest, it is purged … by the illumination of the Divinity". This follows Eriugena's gloss and the next lemma.
  - At 0223B, *ceteris sequentibus se ierarchiis* is an ablative of comparison: "than the other hierarchies".
- **0224B lemma *laxiarchiae*.** The plate prints *taxiarchiae* on both copies, and the gloss has *taxiarchiae*. A TEI patch is filed. The English is "taxiarchy".
- **0224B *Ab ipsa autem … ierarchice reducitur*.** The long lemma ends on *reducitur*, after the column anchor 0224C. The English keeps the verb after the anchor ("hierarchically [0224C] *is led back*").
- **0224C *in se ipsum reducitur, hoc est, sursum dicitur*.** The page prints *dicitur*, a real word, so it takes a `[cj:]` to *ducitur* (Pattern 18; FIX-RULINGS 4). The internal control is 0242A, where Floss conjectures *sursum ducuntur* for AB *dicuntur* (VL 17).
- **0225B lemma *ordinata ductione*.** "ordered leading" (gloss *ordinata reductione*).
- **0226A *vel certe non solum singulae ierarchiae, et ipsa generalis … dividuntur*.** The syntax is loose: there is no *sed* before *et ipsa*. It is rendered literally ("not only the single hierarchies, the general one itself too is divided").
- **0226A *Sed non temere dicendum*.** *non* goes with *temere* (litotes): "it must be said, not rashly, that …". s17 asserts the point. Scope only.
- **0226C *in ordinibus episcopus episcopum …*.** Rendered "in the orders, a bishop a bishop", that is, the ecclesiastical orders.
- **0227A *Possem, nquit*.** The plate prints *inquit*. A TEI patch is filed. The English is "I could, he says".
- **0227D *impendent*.** The archive copy prints *impendunt*. A PROPOSED patch is filed, the coordinator's call (both forms construe). The English ("spend their operations") is the same either way. **Coordinator, 2026-12-08: patch DECLINED** (one legible copy at letter level); the twin's *impendent* stands and this is a crux.
- **0227D *theologicae, physicae, morales*.** Rendered "theological, physical, moral".

## 0025 (cols 0228B–0231A)

- **Ch. XI head NOTA (0228A) and ch. XII title (0231A), *Quare secundum homines ierarchiae angeli voc(…)tur / vocantur*.**
  - Both are rendered as printed, with *ierarchiae* as nominative plural: "hierarchies".
  - The sense wants *ierarchae* "hierarchs", which B\*'s margin prints (*hominum ierarche vocantur angeli*). One letter, recorded, not adopted.
  - The NOTA's damaged verb is now "call(…)", as Floss prints, because no brackets may nest (E10).
- **0228B *sanctarum virtutum*.** "the holy Virtues" (the order, parallel to *angelicus ordo*).
- **0228C lemma *sancta et decora illuminatione*; gloss *sanctos decente illuminatione*.** Construed as Eriugena's own gloss (s9) takes them: "in the holy and comely illumination of the newest", and "in the illumination befitting the holy ones". s8's bare *sancta et decora* is kept bare.
- **0228D *Seraphim autem et Throni et Dominationes nullo modo,\* omnes divini intellectus vocantur*.** The italic boundary falls mid-sentence in the print. The English follows the italics as printed.
- **0228D lemma *caelestes quidem virtutes omnes divini intellectus nominantur*.**
  - *omnes divini intellectus* is the subject and *caelestes virtutes* the predicate. The chapter title, s13 and s15 (*cur nomine virtutum omnes divini intellectus vocitantur*) settle it.
  - The unitalicised *omnes divini intellectus vocantur* is rendered "all the divine intellects are called".
- **0229A *cum virtutes inter excelsas substantias computatae sint*.** Here *virtutes* is the fifth order (*Est enim mediae ierarchiae primus ordo*), so it is rendered "the Virtues".
- **0229B *proprietatatem*.**
  - Col. 229 was read clean at word level (n151), so the plate prints the doubled *ta*. The English is "property".
  - It is a two-letter dittography, so E12 does not cover it. **Coordinator: `[d:]` (Pattern 11) or crux only.** It is left crux only here.
- **0229D–0230A περιφραστικῶς.** Carried in Greek three times, as printed. Eriugena glosses it *per circumlocutionem*, "by circumlocution".
- **0230B *in libris περὶ φύσεων*.** Eriugena's reference to his own *Periphyseon*. The Greek is carried: "in the books περὶ φύσεων".
- **0230D ⚑ NEEDS A HUMAN: *superordinati divini animi abundanter sanctas proprietates non habent*.** Plate n151 prints exactly this, the same as the twin. The gloss contradicts the lemma it explains (*superfirmatae dispositiones abundanter habent et minorum sacras proprietates; ultimae vero … non habent*). Something like *…habent, ultimi vero majorum…* has probably dropped out, by homoeoteleuton on *habent*.
  - Pattern 7a (negation fidelity) binds, so the English keeps the negation as printed: "the superordinated divine souls do not have the holy properties abundantly".
  - There is no marker, because the defect may be Eriugena's, the codices', or Floss's, and the plate is clean.
- **0230B *ut primas in essentia, medias in virtute, ultimas in operatione*.** "Power" for *virtus* here, the middle of the triad essence, power, operation.
- **0230D (NEEDS A HUMAN).** The English now reads "the superordinated divine minds do not have …" (GLOSSARY *animus*). The negation is kept as printed.
- **0231A *Copiose habent primo ordines …***
  - It is rendered literally. *primo* is the adverb, *divinas … illuminationes* is still the object of *habent*, and *eaedem illuminationes* is the subject of *distribuuntur*.
  - *primi* ("the first orders") would give the old English. It is recorded, not adopted.
- **0231A ch. XII NOTA *(B\* atramento corr. duodecim)*.** "corrected to *twelve*", as Floss prints *duodecim*, not *duodecimum*.

## 0026 (cols 0231B–0234A)

- **Head VL ² (vl-prose) and NOTA (a).** VL ² sits on *titulus*. Its `[nt:]` comes after "title" in the head line, and the NOTA's comes after the title. Floss's VL 2 prints at the foot with its number lost: a blank before *titulus* on both copies. It was placed by the sequence 1, [2], 3.
- **0231B *summus sacerdos angelus Domini omnipotentis*.** "High priest" for *summus sacerdos*. Mal 2:7 is in view but is not quoted, so it is not collated.
- **0231D μετέχω, μετέχω σου, *participo tui et te*.** Eriugena's grammatical note. The Greek and the Latin examples are carried in their own languages (*participo tui* and *te*), because the point is about case.
- **0232A *perspicacius et potius*.** "more potently". *potius* is the comparative of manner beside *perspicacius*, and "rather" does not construe as one.
- **0232B *non fortassis quis errans definiet* / *non definiet quis errans idipsum*.** The negation is on the verb, as printed: "one will not, perhaps, define erring …". *idipsum* "this very thing" is the object. Scope only.
- **0232D–0233A *manifestativam* (lemma) / *manifestivam* (gloss).** Both are printed so. Rendered "manifestative" and "manifestive", kept apart.
- **0233A *Ut enim homini prophetae sunt summorum angeli sacerdotum*.** Rendered "as the angels are prophets of the high priests to man". The dative *homini* is kept.

## 0027 (cols 0234B–0235B)

- **Head NOTA (a).** See the standing decisions.
- **0234A *§ .*** The plate prints the section mark with no numeral, on both copies. Our twin's *§ 1.* is the right number, so it is kept, with no action.
- **0234B ἀπορήσειε, προφήτης.** Carried in Greek as printed. Eriugena glosses them himself.
- **0234B *in numeris*, *essentialibus numeris*.** "in numbers", "essential numbers" (Pattern 7; cf. 0234A *ex numero* "of the number").
- **Ch. XIII heads 0027–0029.** "Isaiah … by a Seraphim" in all three. The body's *Isaias* is "Isaiah" (0243C, 0248C, 0253A). The NOTAs keep *Ysaias*.
- **0234D lemma *dictorum oblationem peccatorum*.** "the said sins": *dictorum* agrees with *peccatorum*.
- **0235A *in medio peccanti populi*.** The plate prints *peccantis*. A TEI patch is filed, and the English renders the plate ("a sinning people").
- **0235A « incendens », « calefaciens ».** Migne's guillemets are kept: « burning », « warming ».

## 0028 (cols 0235C–0242C)

- **0235C *Sed illud alium seu alterum qui sit*.** It is printed so, and Floss's VL 15 proposes *ille alius seu alter* (`vl-prose`, `[nt:]`). The English gives the sense, "who that other or second one is", which both readings share.
- **0235C *Dicit, inquit*.** Rendered "He says, he says", literally. The first verb is Dionysius reporting the other's apology, and the second is Eriugena's *inquit*.
- **0236B *vel, ut proprie transfertur, pervenire faciens*.** "Or, as it is properly translated, making them reach".
- **0236B lemma *in submunitas se bene ornate distribuit*.**
  - No Floss note. The Greek ὑφειμένας suggests *submissas*. That is more than one letter, so E12 does not apply.
  - *submunitas* may be a real participle (*submunire*; cf. 0244A *summe munitis*). It is carried in italics: "into the *submunitas*". *submissas* is recorded, not adopted.
  - *bene ornate* has no *et*: "well, adornedly". The gloss has *bene et ornate*.
- **0236C *tranferri*.** The plate prints *tranferri*, the same as the twin. Under E12 it is rendered "translated", with no marker and no patch.
- **0236C ἐπιφαίνεται, ἐγχειρίζουσα.** Carried in Greek as printed. Eriugena's alternative English renderings are given in quotation marks.
- **0236D lemma *omnium lucidiorem*.** The comparative is kept: "the more lucid [matter] of all" (gloss *lucidiorem ceteris mundi partibus materiam*).
- **0237B *neque hoc ex tarditate materiarum*.** Rendered literally, keeping the negation (Pattern 7a): "and this not from the slowness of the matters". The next sentence (*Non enim capaces sunt*) supplies the real cause, which is incapacity, not slowness. So the negation construes, although the lemma's *ex … importunitate* reads at first as if it asserted the slowness.
- **0237C–0238A *reformationibus*, *reformat*, *reformatur*.** "re-formation(s)", "re-forms", "re-formed" (GLOSSARY *reformare*).
- **0237D lemma and 0238A *absconso primitivae operationis*.** A substantive ablative: "from the hidden of the primitive operation". This follows Eriugena's paraphrase *ex occultato* and his praise of the word.
- **0238A–B *salamandra*.** "The salamander sleeping in the fire, often even extinguishing it by the coldness of its body". *it* = the fire, supplied from *in igne*.
- **0239B *quae post sunt essentiae*.** The plate prints *es-|sentiae*, hyphenated across a line. Our twin has *essentia*. A TEI patch is filed, and the English renders the plate ("the essences that are after").
- **0239C *Hunc locum … ita transtulimus*.** Eriugena on his own translation. Rendered "This place we translated thus", with the second, "more express" rendering given word for word: "water not indeed then also reaching into all proportionally?".
- **0239D lemma *causales*.**
  - The plate prints a plural (B *casualis*, B\* *causalis*), and Eriugena quotes *causalis* at 0240A.
  - The English is "cause", by E12 (one letter).
- **0240A φωτοζομένοις.** Carried as printed, for φωτιζομένοις. It is Eriugena's own Greek, and the plate and the twin agree.
- **0240A « ut » *in hoc loco apponitur pro causali conjunctione*.** Rendered « as » …, so that the English word the note is about is the one in the lemma ("as the essence of light").
- **0240B *Infinitiva loco nominum posuit*.** "He put the infinitives in place of nouns" (*esse*, *videre*).
- **0240C Ἐποχετεύεσθαι, ἡγοῦνται.** Carried in Greek as printed.
- **0240C lemma *Superposita ei post se unaquaeque*.** "each one, superposed to the one after it" (gloss *subsequenti se essentiae*).
- **0241A *Ergo mirantur simul essentiae omnium reliquarum caelestium essentiarum dispositiones*.** The doubled *essentiae … essentiarum* is printed so. Rendered "the essences, the dispositions of all the remaining heavenly essences", with no repair.
- **0241A *Propter, quod*.** The plate has no comma. A PROPOSED patch is filed, the coordinator's call. The English is unaffected. **Coordinator, 2026-12-08: DECLINED** (the comma's absence is recorded on the archive copy only).
- **0241B *in se ipsas referunt. Sed primo in Deum*.**
  - Printed so. The English is literal: "into themselves. But first into God".
  - It pulls against the lemma, 0241A (*in Deum … referunt*), and 0242C (*non in seipsum, sed in ipsas ierarchias*). *Sed* reads as if a *non* had stood before *in se ipsas*.
  - No negation is supplied (Pattern 7a).
- **0242A *Re enim saepissime pro rursum ponitur*.** Eriugena's note on *reductae*. The Latin forms are kept in italics: "For *re* is very often put for *rursum*".
- **0242B *quarum participatio … subsistentes fiunt*.** The lemma and Eriugena's two construals are rendered literally, because his closing note on ὧν μετουσία (nominative, or dative for ablative) depends on the case being visible.

## Chunks found clean at the plate

- **Clean at word level:** n147, n149, n151, n152, n153 and n155, that is, cols 221–222, 225–226, 229–234 and 237–238. Nothing diverges there except 0234A's missing § numeral, where the twin is right.
- **0023** carries one twin defect (0219C/D *tuam*).
- **0024** carries three (0223A point, 0224B *laxiarchiae*, 0227A *nquit*) and one proposed vowel (0227D).
- **0025** and **0026** are clean.
- **0027** carries one (0235A *peccanti*).
- **0028** carries one (0239B *essentia*) and one proposed comma (0241A).
- All are ours, and none is a claim against Floss or Migne.

## TERMS (stint F; GLOSSARY binds; ⚑ = new, or a choice that may clash)

| Latin | English | note |
|---|---|---|
| ierarchia, ierarchice | hierarchy, hierarchically | |
| taxiarchia | taxiarchy | |
| teletarchis, teletarchicus · ⚑ teletharchicus (0223A lemma) | teletarchis, teletarchic · teletharchic | Floss's spellings kept apart, as E did with *theletarchicus* |
| Seraphim, Cherubim, Throni | Seraphim, Cherubim, Thrones | ⚑ singular use kept as "a Seraphim", "one Cherubim": no *Seraph*/*Cherub* |
| Virtutes, Potestates, Dominationes, Principatus | Virtues, Powers, Dominations, Principalities | |
| virtus | power · Virtues (the order only) | ch. XI turns on the two |
| intellectus | intellect(s) | |
| eloquium | oracle | |
| theologus · theologia · theosophi | theologian · theology · theosophers | |
| dispositio · ordinatio · ornatus | disposition · ordering · adornment | |
| similitudo | likeness | |
| adunatio | unification | |
| manuductio | manuduction | |
| anagoge (pl. anagogas) | anagoge(s) | |
| reductio · reducere · reditus | reduction · lead back · return | |
| ⚑ pontificata | pontificated | Eriugena's "more unusual" rendering of *sanctificata* |
| ⚑ sublimare | sublimate | |
| ⚑ anteperfectus · superincognitissimus | anteperfect · most super-unknown | |
| ⚑ superconsummativus | superconsummative | |
| superprincipalis | superprincipal | E's term |
| ⚑ superponere · superordinatus · superfirmatus | superpose · superordinated · superfirmed | *superfirmed* is D's |
| supercollocare | superplace | D's term |
| corrationabiliter | co-reasonably | E's term |
| ⚑ superapparitio | super-appearing | superseded by GLOSSARY ("super-appearance"; R3) |
| ⚑ distributivus | distributive | |
| ⚑ praeoperatrix, praeoperative, praeoperari | pre-operating, pre-operatively | |
| ⚑ manifestativus · manifestivus | manifestative · manifestive | both printed, kept apart |
| manifestator | manifester | |
| ⚑ sessivus · susceptorius (Dei) | sessive · God-receptive | |
| ⚑ univocatio | univocation | gloss *divino nomine* |
| ⚑ cognominatio · nominatio | cognomination · nomination | |
| ⚑ aequivocus, aequivocatione | equivocal, by equivocation | |
| ⚑ restitutorius | restoring | |
| ⚑ viritim | man by man | B\*'s margin glosses it *singillatim* |
| ⚑ potestativus · providus | potestative · provident | *potestativus* as D |
| conditus · natura condita | founded · founded nature | E's rule |
| substitutus / substituere | established / establish | |
| summus sacerdos | high priest | |
| *expressius transfertur* · *proprie transfertur* | as it is translated more expressly · as it is properly translated | GLOSSARY / parallel |
| *Ordo dictionum* · *Ordo simul et sensus* · *Ordo et sensus* | The order of the words · The order and the sense together · The order and the sense | |
| *hoc est* · *id est* · *videlicet* · *scilicet* | that is, | GLOSSARY |
| *Ac si diceret* · *Ac si aperte diceret* · *Tanquam (si) diceret* | As if he said: · As if he openly said: · As though he said: | |
| *Sequitur* · *subauditur* / *subaudiatur* · *A superioribus subauditur* | There follows: · it is to be understood: · From the preceding it is to be understood: | |
| *subaudis* | so that thou understandest | superseded by GLOSSARY (*subaudis* "thou understandest:"; R3) |
| Floss: *om.* · *add. ex conj.* · *addidi ex conj.* · *add. ex vers. et text. graec.* · *Exspectes* | is omitted · added by conjecture · I have added it by conjecture · added from the version and the Greek text · One would expect | |

---

## Cruces: 9180, stint G, chunks 0029–0034 (cols 0242D–0266B)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint G, 2026-12-08. **This range is the end of the work.**

These cruces are governed by:
- `translation-style.md` (Pattern 7, Pattern 14, E1–E13);
- `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`;
- `data/briefs/E3-STINT-BRIEF.md`, including "Added after round 1";
- `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds the vocabulary.

The lemmata are rendered as Eriugena's Latin version prints them. They are never conformed to the Greek, and no `[gr:]` is used. Where Eriugena himself cites the Greek, the Greek script is carried as printed.

**Plate.** Every column of the range was read at the archive plate, on leaves n157–n169:
- The corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout (n157 = 241/242 … n169 = 265/266).
- Each leaf was read in column strips with zooms, and its foot was cropped full width.
- A tesseract-lat OCR of every column was diffed against the twin on every leaf.
- **Second witness:** Google Books Princeton `YkVOAAAAYAAJ`, consulted at PA243, 245, 247, 249, 251 and 263, at word level. The fetch was not refused this session. PA253–261 and PA265 were not consulted; those leaves collated clean on the archive copy, and nothing rests on them.

The records are in four places:
- Reads: `data/briefs/9180-PLATE-READS-0029.json`.
- Floss rows: `data/briefs/9180-PLATE-NOTES-0029.tsv`, 345 rows (332 `vl`, 11 `vl-prose`, 2 `fn`).
- TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0029.md`, six sites (one of them flagged, not clean).
- A dry run in a scratch copy of the tree injected 345/345 with 0 skipped. `verify-english` then passed 0029–0034, note-marker parity included. The real tree was NOT injected.

**Seams.**
- **n157 (241/242) is shared with stint F.** All of its VL keys 1–28 sit above § 4 (key 28 is at *pro ablativo ponitur*), so all are F's. G took none, and read 242D from § 4 only.
- **n169 (265/266) is shared with 9181.** G took only 9180's VL 1–15, above the double rule. 9181's title block and its notes below the rule were not taken.
- **9180's end banner:** the plate prints ***Explicit* ¹⁵** at the end of 266B, closing the line *et non nisi in animo.* Floss VL 15 reads *Explicit om. A.*, so codex A has no explicit. There is no fuller rubric (no *Explicit liber …*) and no NOTA on the banner. The English renders it "*Here it ends*."

## Standing decisions for this range

- **Floss's layer.** `vl` rows are Latin-only. The `[nt:]` twin is written for every `vl-prose` row: Floss's *addidi* / *supplevi* sentences, his *forte leg.* conjectures, *se supervacaneum esse videtur*, and his *quae vox forte … respicit*. It is also written for both NOTAE (`fn`).
- ⚑ **Stint call, n161 VL 11 (0249C), *Sic AB, forte* ut.** It is classed `vl-prose`, by analogy with *forte leg.* (stint D's n129 17), and given an English twin: "So AB; perhaps *ut*." If the coordinator reads it as a bare reading, flip the row to `vl` and delete the `[nt:]` after "and" at 0249C.
- **The NOTAE sit in the chapter heads.**
  - The ch. XIV NOTA (a) is written inside the `## CHAPTER XIV.` head line of 0030, as at n140 / 0020.
  - The ch. XV NOTA (a) is written in the head of 0031 only.
  - The `(cont.)` heads of 0032–0034 carry no `[nt:]`, because the Latin key is anchored to 0031 alone (`hoc est et reliqua (a)* . § 1. *Fer`).
- **B\* marginal glosses of one or two words** stay `vl`. Examples are n169 VL 6 and VL 12, *ab angustia*: these are readings, not sentences.
- **`[var:]` fired, four times (all on plate-read columns):**
  - **0243C, Is 6:4–7.** Eriugena quotes Jerome ("in hebraica veritate"). The Vulgate has *domus repleta est fumo* (no *thymiamatis*), *Et dixi*, and *Ecce tetigit hoc labia tua*. The plate prints *impleta est fumo thymiamatis*, *Et dixit* and *Ecce tetigi*. The speaker changes, so it is sense-bearing.
  - **0244B, "I am a consuming fire."** The same `[var:]` as at 0166C in chunk 0011 (Dt 4:24; Hbr 12:29), reused verbatim.
  - **0245B, Rom 11:33.** The plate has *inscrutabilia … in omni tempore*; the Vulgate has *quam incomprehensibilia … investigabiles viae ejus* and no "in all time".
  - **0266A, Ps 44:7.** The plate has *virga correctionis*; the Vulgate has *virga directionis*. This is a single word, but it carries Eriugena's argument (the rod as *corrigentem disciplinam*), so it is sense-bearing under Pattern 14.
- **Collated and NOT fired:**
  - **0250C, Dn 7:9–10.** The only difference is word order (*quasi nix candidum* against *candidum quasi nix*), and Eriugena names the version as Jerome's.
  - **0251B, Ps 135:5.** The plate's *Qui fecisti caelos in intellectu* against the Vulgate's *Qui fecit* is a change of person only.
  - **0266A, Mt 3:10 / Lc 3:9.** The plate's *radicem arboris* against *arborum*, and *omnis arbor* against *Omnis ergo arbor*, do not change the sense.

## 0029 (cols 0242D–0250A)

- **0242D–0243A *reposuisse, hoc est retulisse*.** "laid it back, that is, referred it". *reponere* is "lay back" at 0247C, 0247D and 0248A as well, so the gloss shows which word glosses which.
- **0243A *nou habemus*.** The archive copy prints *nou*, as the twin does. Google PA243 prints *non*. This is E12 (one letter), so the English renders the sense: "we do not have the Seventy at hand". The patch is FLAGGED, not clean; the coordinator decides. ⚑ Floss VL 4 anchors on `nou habemus`. **Coordinator, 2026-12-08: patch DECLINED** (the copies differ: a damaged sort or press variant, no one to accuse). The English keeps "not"; crux.
- **0243A *uiuminativam*.** The plate on both copies prints *illuminativam*. The English follows the plate, and a patch is proposed.
- **0243B–C, Is 6.**
  - The `[var:]` on 6:4–7 now says the page prints *impleta* (Vulg. *repleta*).
  - Not fired, because the sense is the same: 6:1 *implebant* (Vulg. *replebant*) at 0243B, and the Vulgate's further *et peccatum tuum mundabitur*.
- **0246B *nominationis*.** "nomination".
- **0247B lemma *ex luceducente eum angelo*.** "from the angel light-leading him".
- **0248A *aut sacerdos purgans*.** Both copies print *sacerdotes*. The English, "through his ministers or priests", follows the plate, and a patch is proposed.
- **0246D *manifestiorem [se] facit*.** Floss's brackets are printed on the plate. The English keeps "[himself]" with the `[nt:]` for VL 32.
- **0248B lemma *inconversabiles*.**
  - A real Late Latin word ("unapproachable"), so it takes a `[cj:]` to *inconversibiles* "inconvertible" (cf. 0230C *inconversibilem*; FIX-RULINGS 4).
  - If the coordinator holds that it is Eriugena's own form, the marker becomes a crux.
- **0249B–C.** Floss's two conjectures, *in ipsum* (VL 9) and *ut* (VL 11), are carried as `[nt:]`. The text itself is rendered as printed.
- **0247A *Deinde ex secundis … conducit*.** Eriugena glosses *conducit* as *congregat*. "Conducts", then "gathers", is kept literal.
- **0246A *ipsum conficiunt*.** "They bring about that very thing" is rendered literally: the two theologies together effect the same truth.
- **0249C *dicere, Deo videlicet dante*.** "namely" is kept, the one exception to FIX-RULINGS 1. *videlicet* stands inside the ablative absolute.

## 0030 (cols 0250A–0251B)

- **0251B *sapientes lacit*.** The archive copy prints *lacit*, as the twin does. Google PA251 cannot settle the letter. Under E12 the sense is rendered ("which makes them wise") and no `[sic:]` is fired.
- **0251B *Sanitate divina*.** Rendered "By divine soundness", then Eriugena's own gloss *ab integritate divina* as "by divine integrity". It is not conformed to the Greek.
- **0250D *commensuritionem*.** This is a non-word, and the archive plate prints it too (n161, right column, band D, re-checked). The English renders the sense ("commensuration"). It is not filed: a single-letter class, and the plate does not contradict the twin.
- **0251B Ps 135:5 *in intellectu*.** "in intellect", so that the gloss *fecisti eos intellectus* "thou madest them intellects" visibly turns on the word.

## 0031 (cols 0251C–0256A)

- **0252A *vel requiescere volentes*.** "wishing even to rest": intensive *vel* (B\* *veluti*).
- **0252C *indicationes*.** The archive copy reads like *iudicationes*. That is n/u on a 1-bit scan; the twin construes, and the English has "indications".
- **0254A *nunquam autem earundem*.** Eriugena says *nondum* would be the proper rendering. The English keeps "never, or … not yet".
- **0254A–B *se posse … circumdare eas*.**
  - In the gloss *se* is the subject and the forms the object: "that he can … surround the sacredly made forms … with first and last and middle powers". The *Ordo* at 0254C says so outright (*qui se dicit posse circumdare easdem formas*).
  - The lemma (0254A), which has no *se*, keeps the forms as subject.
- **0254C lemma *providas eas in participatione virtutis esse*.** These are two items, as the gloss has them (0255A *providas esse erga venientia*; *Eas esse in participatione … coadunabit*). Rendered with one "[and]".
- **0254C *Siquidem a Deo conversio illarum est pulchra et vera formatio*.**
  - Literal: "conversion from God".
  - The paragraph is about conversion toward God (*Ad Deum … convertuntur*). *ad Deum* may be meant. Recorded, not adopted.
- **0254C lemma *aliis quidem superpositi et universaliter*.**
  - *superpositi* is a real form, though the adverb *superposite* is expected beside *universaliter*.
  - The English is now literal: "superposed" (was "superposedly").
- **0254C–0255A *coadunabit* ×7.** "co-unify to". See the GLOSSARY proposal.
- **0255A *particuliariter*.** A one-letter non-word, so E12 applies: "particularly".
- **0255C–0256A.** Floss's three supplements (*essentias*, *significare*) and B\*'s *caelestium* note (VL 13, 15, 17) are carried as `[nt:]`.

## 0032 (cols 0256A–0261A)

- **0256B *siquidem sine aliqua materia est*.**
  - Read *si quidem*: "if indeed it is without any matter". The clause conditions *Incognitus*, as the gloss's *dum non habet materiem* and the lemma's *non accumbente materia* do.
  - Causal "since" asserted what the sentence denies.
- **0257A lemma *Non receptus contumelia minorationis*.** The passive is kept: "Not received by the insult of diminution". Eriugena's active *non recipiens* follows.
- **0257C *solverentur*.** "dissolved", as at 0238B.
- **0259A *inter data naturae, non inter dona gratiae*.** "among the things given of nature, not among the gifts of grace" (GLOSSARY *datum · donum*).
- **0259B lemma *Est … invenire*; *conspectivas … respectum*.**
  - "And it is also, as I judge, to find …" (GLOSSARY *Est* + inf.).
  - The regard signifies the "conspective" powers, as the gloss decides.
- **0260A *promotuum* / *promotus*.** Rendered "advances", with Eriugena's gloss *nutrientia incrementa* as "nourishing increments".
- **0260A lemma *Factivas*.** A real word, so it takes a `[cj:]` to *Tactivas* "the tactile". The gloss *in sensu tangendi* and the order of the senses settle it.

## 0033 (cols 0261A–0265A)

- **0262D *ceterarumque partium significativarum intellectus*.** "of the other parts significative of understanding". *intellectus* is governed by *significativarum*.
- **0264B *actuo sum*.** This is a line-break hyphen; the plate prints *actuo-|sum*. The English "active" follows the plate, and a patch is proposed.
- **0264B ῤάβδους.** The breathing is unsettled on both copies, so it is carried as the twin has it.
- **0264C *signatos T*.** Rendered "signed with the T" (the Tau of Ez 9:4). No note is added.
- **0265A *In amore et contemplativae veritatis*.** This does not construe cleanly: perhaps *in amore et [contemplatione] contemplativae veritatis*. It is rendered literally, "In love and of contemplative truth", and the plate agrees with the twin. **This crux needs a human.**
- **Floss VL 15 and 24 on n168.** VL 15 is *B aestim…* and VL 24 is *Corr., AB Τα[?]*. Both are partly illegible on both copies. They are transcribed as far as legible and flagged in the TSV; neither is guessed.

## 0034 (cols 0265B–0266B)

- **0266B εὐπαθείας … Ἐὐπαθείαν … ἐὐπαθείαι.** The Greek is carried as the twin prints it, including the doubled breathing on the capital.
- **0265A lemma *quae acta sunt, hoc est gesta sunt*.**
  - *acta* is "borne" (*agere* "drive, bear along"), so that Eriugena's *gesta* "carried" reads as a gloss.
  - *sunt* is printed, so "are" is unbracketed.

## Chunks found clean at the plate

0030, 0032 and 0034 have no TEI divergence filed. In 0034 that is subject to the seam at n169, where 9180's part collated clean. In 0029, 0031 and 0033 the only divergences are the patches listed above.

## TERMS (stint G; GLOSSARY and the stint E table bind; ⚑ = new, or a choice that may clash)

| Latin | English | note |
|---|---|---|
| theosophi | theosophers | as stint E |
| virtus | power(s) · virtue(s) (moral: *spirituales virtutes*, *constantia virtutum custos*) | GLOSSARY |
| substantificus | substance-making | as 0003 |
| superessentialis, -itas | superessential, -ity | |
| cognominatio | cognomination | |
| anagoge | anagoge | |
| gnosticus | gnostic | GLOSSARY |
| ⚑ diagnosticus | diagnostic | |
| ⚑ analytice · ἀναλυτικὴ · analytica | analytically · Greek kept · analytic | |
| ⚑ resolutio · reseratio | resolution · unlocking | |
| ⚑ custoditivus | guarding / guardian (of) | |
| ⚑ sociabilis processio | sociable procession | |
| ⚑ conversibiliter | convertibly | |
| ⚑ subjecte / subdite · superposite | subjectly · superposedly | calques |
| ⚑ humaniformis · igniformis | human-formed · fire-formed | superseded by GLOSSARY ("humaniform · igniform"; R3) |
| ⚑ conformare · conformatio | conform · conformation | |
| ⚑ tectonicus | tectonic (glossed *fabricativus* "building") | |
| ⚑ organa · vasa · amictus | instruments · vessels · garments | |
| zona · virga · secures · tela | girdle · rod · axes · spears | *secures* as stint E |
| ⚑ amphibolia | amphibology | |
| ordo verborum · ordo et intellectus verborum | The order of the words: · The order and understanding of the words: | |
| subaudi · subaudis · subauditur | understand: · thou understandest: · it is to be understood: | as stints C–E |
| ⚑ Explicit | *Here it ends* | the banner |
