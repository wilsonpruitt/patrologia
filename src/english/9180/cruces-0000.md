# Cruces — 9180, stint A: chunks 0000–0004 (cols 0125C–0142A)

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
- 0129A Mt 11:25 *Confiteor tibi, Domine Pater caeli et terrae*: the Clementine order is *Pater, Domine*.
  Word order only, so logged, no `[var:]`.
- 0129A Rom 1:20 *Invisibilia ejus … per ea, quae facta sunt, intellecta conspiciuntur*: the Clementine has
  *enim ipsius*. Logged, no `[var:]`.
- 0129A *ipse Pater esse necesse est, scilicet Patrem*: the accusative *Patrem* after *Pater esse* does not
  construe cleanly. It is printed so (plate n101, zero divergence). Rendered "namely, the Father", with
  nothing supplied. A human may want *luminum* understood ("the Father of lights"); I did not add it.
- 0129A *lucubrationes* "lamps" (night-lamps). Floss key 2 gives AB *[l?]uqubrationes*.
- Throughout, *datio / donatio / datum / donum* are kept apart: datio "giving", donatio and donum "gift",
  datum "thing given / giving". *substitutio* is "establishment" and *substituta* "established" (Eriugena's
  word for the founding of a thing in being), not "substitution".

## 0002 (cols 0130A–0132C)

- 0130A lemma: plate *luminum*, twin *uminum* (patch). Rendered "lights".
- 0130A *volens scribere praefata theologica, theoriam orsus est*: the reading taken is "began from the
  aforesaid theological sentence his *theoria*". *praefata theologica* are James's words just expounded.
  "wishing to write" governs *de caelesti ierarchia*. A human may prefer "began the *theoria* of the
  aforesaid theological matters".
- 0130C–D Eriugena's etymologies (πατήρ = πάντα τηρῶν; Θεός from θέω) are carried in Greek, with his Latin
  glosses translated.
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
- 0133C plate *refertur*, twin *retertur* (patch). Rendered "referred".
- 0133C *ad purum transferri* "translated cleanly".
- 0134A *θεαρχικῷ Patre*: Greek adjective and Latin noun mixed, as printed. Carried as is.
- 0134A *intellecta reponimus* "we lay up the things understood".
- 0135A *sui simul uniformis fixus* "at once uniform with itself and fixed".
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
- 0139B *dividicationis*: printed so, and Floss says *Sic ABC*. Rendered "distinguishing".
- 0139C *διεξοδικάς* "passable", and *decursativas* "running-down". Eriugena's image is of waters running
  down into one river-bed, so the literal sense is kept.
- 0140A Ps 1:3: matches the Clementine.
- 0140A *diciplinarum*: printed so. Rendered "disciplines".
- 0140B–C the Eucharist passage is rendered literally, including *typicam esse similitudinem* "is a
  typical likeness" and *solo intellectu gustamus* "we taste by intellect alone". Floss's NOTA *a* (keyed
  after *natura* at 0141A) defends the passage's orthodoxy. It is translated whole as `[nt:]`, keeping its
  *non etiam recedere* as "does not in fact seem even to depart" (Pattern 7a: the negation is kept; the
  *etiam* is odd but printed so on both copies) and its elision dots *nostram..... ineffabilem*.
- 0141A *absolutos* "loosed" (E4: never "absolved").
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
