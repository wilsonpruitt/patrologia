# Cruces — 9179, stint C: chunks 0010–0014 (cols 0377A–0390C)

*De divina praedestinatione* (work 4155), Eriugena queue E7, stint C (Opus), 2026-12-09. End of Cap. V (§§ IV–IX),
Cap. VI, VII, VIII (the free-choice chapters), Cap. IX § I. Governed by `translation-style.md` (Patterns 7/7a, 8, 17;
E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` and `data/briefs/E7-STINT-BRIEF.md`. Brennan's translation was
not consulted. Augustine's long quotations (*De vera religione* 14; *De libero arbitrio* I, II) are rendered as
Eriugena quotes them, from the printed Latin.

**Plate.** Every column of the range was read at the archive plate, leaves n225–n231, plus the three lines of n224 that
open chunk 0010 (corners read on every leaf; `leaf = (odd column + 73)/2` held throughout), with Google Princeton
`YkVOAAAAYAAJ` PA375–PA389 as second witness on every leaf (fetched this session: the signed-src recipe worked) for
every line end the archive clips and for every foot. Column OCR (tesseract `lat`) diffed against the twin on both
columns of every leaf. Reads: `data/briefs/9179-PLATE-READS-C.json`. Floss rows: `data/briefs/9179-PLATE-NOTES-C.tsv`
(66: 52 `vl`, 1 `vl-prose`, 13 `fn`); a scratch-tree dry run of the injector placed 66/66. TEI divergences:
`data/briefs/9179-PENDING-TEI-PATCHES-C.md` (3).

**Expected verifier mismatch until the merge** ("note markers — Latin 0, English k"): 0010 k=3, 0011 k=3, 0012 k=4,
0013 k=2 (1 `fn` + the `vl-prose` 7), 0014 k=2. Against the scratch-injected Latin `verify-english` reports nothing for
0010–0014. Ratio (words, all markers stripped): 0010 1.44, 0011 1.47, 0012 1.41, 0013 1.43, 0014 1.39.

**No `[var:]`, no `[sic:]`, no `[cj:]`, no `[d:]` fired.** The one Scripture quotation in the running text, *gratia Dei
per Jesum Christum* (0377A, Rom 7:25), is the Clementine's opening words exactly (cut short, not divergent).

## Standing decisions for this range

- ***liberum arbitrium*** "free choice"; ***libera voluntas*** "free will"; ***voluntas*** "will". The two phrases are kept
  apart everywhere, because Eriugena's argument turns on them: at 0389B he says Augustine wrote *liberam voluntatem*
  (the substance) where he meant *liberae voluntatis motum, sive arbitrium* (the motion). *liberum voluntatis arbitrium*
  "free choice of the will". Augustine's title *De libero arbitrio* → *On Free Choice* (in text and in Floss's locators).
- **Floss's printed brackets** *[non]* 0381C, *[sedibus]* 0384A, *[cum]* 0387B are on the plate (each has its VL entry:
  *Non om. cod.*; *sedibus om. cod., add. M.*; *cum om. cod., add. ex conj.*). Carried as "[not]", "[seats]", "[since]",
  as E5 carries "[not]" (9182 0294C).
- **Floss's conjecture in the text** *querentes* (0377D; VL 1 *Conj., cod. querentur*): the English renders Floss's text,
  "complaining" (E9).
- **Pattern 17.** Augustine addresses Evodius in the singular: *cernis, vides, aspiceres, probas, times, tibi* → thou.
  Eriugena's opponents (*vos, vultis, dixeritis, sciretis*) → you.
- **Pattern 8.** Questions the plate closes with a full stop keep it (0379A *Et quis mandata Dei custodit … facere.*;
  0385A *Quid ergo securius … quod non vis.*; 0387C *Quid enim aliud sentimus … exprimunt.*; 0388A *quid nos prohibet …
  locum.*). Indirect questions closed by "?" take the 8b colon (0378A *dicite, utrum beate, an misere?* → "say: blessedly,
  or wretchedly?"; 0387B *considerandum, quid est liberum arbitrium?*; 0387C *quaeritur, unde movetur?*).
- **Floss's locator NOTAE** take an English `[nt:]` in English book names: "Augustine, *On True Religion*, chapter 14";
  *l. l.* "the book cited"; *ibid.* "the same". His prose NOTAE are translated whole; *Prud.* / *Cf. Prud.* / *Cf. Prudent.*
  → "Prudentius" / "Cf. Prudentius" (Floss citing Prudentius of Troyes' reply).
- **Sigla inside `vl`** stay Latin (ruling 6). Met in this range: *cod.*, *M.*, *al.* (alia lectio, "another reading";
  *ad marg. adscr. al.* = M. "has written in the margin another reading"), *Corr.* (n227 5 *Corr. cod. frequentantur*:
  "corrected; the codex has"), *Corr. M. cod. qui* (n228 5, "corrected; M. and the codex read *qui*"), *Conj.* (n225 1),
  *ex conj.* (n230 1). Glossed here only.

## 0010 (cols 0377A–0379B)

- **0376D–0377A** *sicut Deus nec praescientia, nec praedestinatione sua neminem compellit peccare*: three negatives
  (*nec … nec … neminem*), Latin negative concord. Rendered "as God compels no one to sin, neither by his foreknowledge
  nor by his predestination": every negative carried, none added.
- **0377A** *ne aut recte vivere velit, aut si velit, non possit*: *ne* and *non* both carried, "lest it either will to live
  rightly, or, if it should will, be not able".
- **0377A Floss NOTA b** prints *ad ma'a vero nullis* on both copies (a broken *l*). TSV text flags it `ma[l?]a`; the `[nt:]`
  renders the only possible sense, "to evil things" (E12 logic applied inside Floss's note, no marker).
- **0377B** *ut sensus dormiendi*: "as sense is of sleeping", literal; the example is odd but printed.
- **0378A** *peccatorum vestrorum auctoritatem Creatori … referre*: *auctoritas* rendered "authorship" here (the sense is
  responsibility for the sins), against "authority" for *divina et humana auctoritas* (0379D). ⚑ TERMS.
- **0378B** *Si Deus liberum arbitrium homini non dedisset, quo beatitudinem desideraret, purgaretque se bonis operibus,
  quibus eam merito retribueret?* The subject of *retribueret* is unexpressed (God, rewarding the works); the protasis
  has no apodosis before the "?". Rendered as printed: "for which he might deservedly repay it?"
- **0378D** *Audite* (TEI, Princeton) against *Audito* (archive): the letter-sweep D row. The English follows the reading that
  construes, "Hear" (E11); no patch.
- **0378D** *sinite contra eam latrare*: imperative with no object printed; "allow barking against it" (no "them" supplied).
- **0379B** a long chain of eight *non*; all carried (counted). *quod esse lege naturae non sinente non posset* "which could
  not be, the law of nature not permitting" (the relative *quod* kept, not turned into "because").
- Negations: Latin 78 tokens (48 *non*, 7 *nec*, 6 *nisi*, 4 *ne*, *nullus* forms 7, *nemo/neminem* 3, *nihil* 1, *nolentes* 1,
  *nullomodo* 1); English carries each (checked sentence by sentence).

## 0011 (cols 0379C–0382A)

- **0379C** *alterum jussit, quod fieri et natura, et gratia non negavit*: "which both nature and grace did not deny could
  come about", literal; the *non* stays.
- **0379C** *electionem sive boni, sive mali*: "the election either of good or of evil" (*electio* is not "choice", which
  belongs to *arbitrium*).
- **0380B** CAPITULUM VI head *De eo quod non aliunde sit omne peccatum, nisi …*: "that every sin is not from elsewhere, except
  from …", the *non … nisi* kept, not smoothed to "from nowhere but". ⟶ **Blind fix B F5 (2026-12-09):** "every sin is
  not from elsewhere" read as partial negation; now "every sin is from nowhere else, except from …" (one negation, as before).
- **0380C** *rationali incommutabili* (VL 8: *Cod. incommotabili*): *incommutabilis* "incommutable", kept apart from
  *immutabilis* "immutable" (0387C) and *mutabilis* "mutable".
- **0381C** *adjicere ambitio*: "ambition add to it" (VL 4: M. *adurere*, margin *al. addicere*); the verb is odd in the list
  and the codex reading is translated, not M.'s.
- **0381C–D** *Quid autem quisque sectandum … male utentem esse arguendum.* The plate closes Augustine's guillemets before
  this sentence (*perpeti? »*) and prints the sentence outside them; the English follows the plate (no quotation mark moved).
  Whether it is still Augustine is not argued here.
- **0381D–0382A** *Nam hoc uno genere omnia malefacta, id est, peccata mihi videntur hoc uno genere contineri*: the phrase
  *hoc uno genere* is printed twice (both copies), not adjacent; rendered twice ("in this one kind … in this one kind"), no
  `[d:]` (not a mechanical doubling). For a human: the repetition reads like a compositor's or a scribe's doubling.
- **0382A** the plate's full point after *praelatus est* is carried (patch filed). **0381D** *quamdam* (plate) / *quandam*
  (TEI): spelling only (patch filed, optional).
- Negations: Latin 45 (incl. *nihilominus* "nonetheless" and *numquam* "never"); all carried.

## 0012 (cols 0382B–0385A)

- **0382B** *Respondetur, quia non est magnum bonum, quo nemo male uti potest*: literal, "because it is not a great good,
  which no one can use ill" (the definition of a great good inside the answer). *non* and *nemo* both carried.
  ⟶ **Blind fix B F6 (2026-12-09):** "such as no one can use ill", so the relative cannot attach to free choice.
- **0382B** full point after *male utitur* carried (patch filed).
- **0383D** *Voluntas … imperat prima et magna hominis bona*: "commands the first and great goods of man". The sense is
  strained (a sense like "obtains" would fit); the printed word is real and read at the plate (n228 left col.), so it is
  rendered as printed, no marker. For a human only if a `[cj:]` is wanted.
- **0384C** *nonnullum jam bonum est*: *nonnullus* is one lexeme ("some"), rendered "a good of some sort"; counted as a
  lexeme, not as a carried negative.
- **0385A** *Sed quoniam, non sicut sponte homo cecidit, ita etiam sponte surgere potest*: the *non* sits before *sicut*;
  rendered with its order, "since, not as man fell of his own accord, so can he also rise of his own accord".
- Negations: Latin 61 (incl. *nolis* ×2 → "not will"); all carried.

## 0013 (cols 0385B–0387C)

- **0385B** *quod procul dubio donum Creatoris esse manifestum*: no *est* (VL 1 *Sic cod.*), rendered "which beyond doubt is
  manifestly the gift of the Creator".
- **0386A** *in voluntate rationabili*: *rationabilis* "reasonable" (with *rationabilitas* "reasonableness", *rationabiliter*
  "reasonably", *irrationabilis* "unreasonable" 0377B), kept apart from *rationalis* "rational", because Floss's VL 5 records
  M.'s *rationali* against it. ⚑ TERMS.
- **0386A–B** *substituit*, *substitutio*: "established", "establishment" (VL 7, `vl-prose`, defends *substitutione* against
  M.'s marginal *institutione*; the `[nt:]` keeps both Latin words).
- **0386B** ⚑ **For a human (7a).** *Et erit talis differentia inter naturam et liberum arbitrium, ac si humana voluntas non
  solum sua substitutione accepit, ut sit, sed etiam ut libera sit.* Literally: the will received from its establishment not
  only that it is, but also that it is free. The sentence before has just concluded that freedom came *dono sui Creatoris*,
  not from the establishment; read as printed the sentence states the hypothesis being argued against (and § IV opens
  *Adhuc non est quaestio proposita reserata*). Rendered as printed; no repair.
- **0386C** *cum non sit mirum, ea fieri rationem*: *ea* may be ablative (by/in the will) or a neuter plural subject; rendered
  "since it is not a wonder that reason comes about by it".
- **0386C** *An forte non est homini substantialiter ratio?* rendered "Or perhaps reason is not substantially in man?"; the
  exclamation mark after *sapientiae capax!* is the plate's and stays.
- Negations: Latin 34 (*nollet* → "did not will"; *nisi* → "but" in *quid aliud … nisi*); all carried.

## 0014 (cols 0387D–0390C)

- **0388A** ⚑ **For a human.** *quarum una superior …, altera vera inferior*: both copies print *vera* (a real word; the
  sense wants *vero*, "but"). Rendered "the other true, inferior". Not E12 (not a non-word); a `[cj: *vera*; read *vero* …]`
  under Pattern 18 was considered and not fired, because the faithful English adds an epithet but does not mislead about
  what the two causes are. A human may prefer the `[cj:]`.
- **0388C** *Si enim praecipimur eam laudare pulchritudine naturarum*: *eam* (feminine) has no clear antecedent (*bonitas*?
  *largitas*?); rendered "to praise it". VL 11 (M. *laudare de pulchritudine*) is Latin-only.
- **0389A** *Debuit et in supplicio et in praemio esse justitia*: *supplicium* "torment" per the PROPOSED glossary row (kept
  apart from *poena* "punishment"); here, in Augustine, the word means simply punishment, so "torment" over-colours it. ⚑ TERMS.
- **0389B** *Hinc est verae rationis circuitus, pro verae ratiocinationis circuitu — … — manus pro opere, pes pro ambulatu*:
  the plate prints em-dashes (the twin `--`); carried as "—". `verify-english`'s em-dash count notes them as "supplied";
  they are the plate's. No quotation marks supplied around the examples.
- **0389D** *haec tria in unum collecta, id est, liber motus intelligentiae liberum arbitrium inter se componunt*: a plural verb
  on what reads as one noun phrase; Mauguin (VL 2) punctuates three nouns, printed *liber, notus, intelligentia* on both copies
  (*notus* presumably for *motus*; transcribed as printed in the TSV). Rendered literally, "free motion of intelligence, compose
  … among themselves"; the triad *liber, motus, intelligens* (0390A) follows as printed.
- **0389C** Floss NOTA b (prose) on *in ejus sit libertate constitutum*: translated whole, "Such a difference seems to be less
  true …".
- **0390A** *textus principalis quaestionis* "the text of the principal question" (the sequence of the argument).
- **0390B** *abusive* "abusively" (improperly, as *abusivae locutionis* 0376D).
- Negations: Latin 35 (*ne* ×4 → "so as not to" / "lest"); all carried.

## Floss apparatus oddities (transcribed as printed, nothing emended)

- n226 VL 4 *Cod. blasphemando.* and n228 VL 8 *Cod. fortasse.* give the same form as the text (both copies); n229 VL 1 and 4 are
  a bare *Sic cod.*; n229 VL 2 *multociens, sic ubique* has no *Cod.*
- n226 VL 7 *Sic cod., M. a rei con paratione.* (both copies print *con paratione*, a broken *comparatione*).
- n231 VL 2 *notus* (above). n225 NOTA b *ma'a* (above).
- **Inventory doubts settled:** n228 has 12 keys and 12 entries (key 8 = *fortasse*, *Cod. fortasse*); n230 key 9 is printed
  (PA387: "⁹ Cod. *voluntariae*."; the archive clips it). Every leaf's VL/NOTAE count matches FOOT-INVENTORY.tsv.

## Seams

- **n224 (stint B's leaf):** only the three lines of col 376D that open chunk 0010 are mine; they carry no key. All of n224's
  VL 1–6 and NOTA a are B's, left to B.
- **n231 (shared with stint D):** taken VL 1, 2, 3 and NOTAE a, b (keys in chunk 0014's text). Left to D (keys in chunk 0015's
  text, from *II. Proinde* in 390C onward): VL 4 (*accidentia*), 5 (*revelatum est*), NOTAE c (*Isai. LIII, 1*), d (*Job X, 8*),
  e (*Psalm. XXXIII, 16*).

## Chunks found clean at the plate

0013 and 0014: text = twin word for word on both copies. 0010: clean but for the known letter-sweep D row (*Audite*). 0011 and
0012: three differences between them, all filed (two missing full points, one spelling).

## TERMS (stint C choices; ⚑ = may clash with a peer stint or needs the harmoniser)

| Latin | English (as used) | note |
|---|---|---|
| *praedestinatio*, *praedestinare* | predestination, to predestine | 0376D, 0389C, 0390A |
| *praescientia*, *praescire* | foreknowledge, to foreknow | |
| *gratia* | grace | *gratia Dei* "the grace of God" |
| *liberum arbitrium* | free choice | *liberum voluntatis arbitrium* "free choice of the will" |
| *libera voluntas* | free will | kept apart from *liberum arbitrium* (0389B depends on it) |
| *voluntas* · *voluntarius* · *voluntarie* | will · voluntary · voluntarily | |
| *libertas* · *liber* | freedom · free | ⚑ "freedom", never "liberty" |
| *natura* · *naturalis* · *naturaliter* | nature · natural · naturally | |
| *peccatum* · *peccare* | sin · to sin | |
| *malefactum* · *recte factum* | evil deed · right deed | *malefacti occasio* "occasion of evil-doing" |
| *poena* | punishment | *poenas pendere* "pays the punishments" |
| *supplicium* | torment | ⚑ one site (0389A, Augustine), where it means punishment |
| *damnatio* · *damnare* | damnation · to damn / condemn | *damnandos* (Augustine) "to be condemned" |
| *justitia* · *justus* | justice · just | |
| *ratio* | reason | E3 ruling; *haec ratio roboretur* "this reason" |
| *ratiocinatio* | reasoning | |
| *rationalis* · *rationabilis* · *rationabilitas* | rational · reasonable · reasonableness | ⚑ kept apart (VL 5 n229) |
| *irrationalis* · *irrationabilis* | irrational · unreasonable | |
| *auctoritas* | authority; **authorship** at 0378A | ⚑ one-off sense |
| *auctor peccati* | the author of sin | |
| *causa* · *compulsativa* · *coactiva* · *necessaria* · *voluntaria* | cause · compelling · coercive · necessary · voluntary | 0377B–C |
| *necessitas* | necessity | |
| *substantia* · *substantialis* · *substantialiter* | substance · substantial · substantially | |
| *essentia* | essence | the triad *essentia, voluntas, scientia* "essence, will, knowledge" |
| *scientia* | knowledge | |
| *intelligentia* | intelligence | |
| *motus* | motion | *defectivus motus* "defective motion" |
| *defectus* · *corruptio* | defect · corruption | |
| *aversio* · *conversio* | turning away · turning | |
| *mutabilis* · *incommutabilis* · *immutabilis* | mutable · incommutable · immutable | three words for three |
| *conditor* · *condere* · *conditus* | founder · to found · founded | E3 |
| *Creator* · *creatrix* | Creator · creatrix | *creatrix* 0386B–C, of the divine will |
| *opifex* · *artifex* | craftsman · artificer | |
| *bonitas* · *largitas* · *donum* · *munus* | goodness · largesse · gift · gift | ⚑ *donum* and *munus* both "gift" |
| *substituere* · *substitutio* | to establish · establishment | ⚑ VL 7 n229 keeps *substitutione* / *institutione* in Latin |
| *electio* | election | not "choice" |
| *animus* · *anima* · *mens* | mind · soul · mind | ⚑ *animus* and *mens* both "mind" |
| *species* (corporum) | forms | |
| *beatitudo* · *beatus* · *beate* | beatitude · blessed · blessedly | |
| *miseria* · *misere* | misery · wretchedly | |
| *nihil* (privation) | nothing | *Sciri enim non potest, quod nihil est* "what is nothing cannot be known"; *ex nihilo* "from nothing" |
| *malum* | evil | |
| *proprie* · *abusive* | properly · abusively | Cap. IX |
| *signa* · *voces* | signs · utterances | 0390B–C |
| *aeternus* | eternal | |
| *sanctus Augustinus* | saint Augustine | lower-case, E4 |
| *Prud.* / *Cf. Prud.* (Floss) | Prudentius / Cf. Prudentius | |
| *de libero arbitrio* (title) | *On Free Choice* | ⚑ follows the *liberum arbitrium* row |
| *de vera religione* (title) | *On True Religion* | |

## Harmonisation R1 (Opus harmoniser, 2026-12-09; rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R1, every site in `HARMONISE-R1.md`)
Targeted replacements only; negations per chunk unchanged (0010 73, 0011 40, 0012 58, 0013 33, 0014 30, by script).
- TERMS ⚑ ruled:
  - ***auctoritas* "authorship" at 0378A: kept**, the one exception to "authority". *auctoritatem peccatorum … Creatori referre* is responsibility for the sins (the *auctor peccati* question), and "authority of your sins" would say nothing.
  - *supplicium* "torment" at 0389A: kept (coordinator's ruling). The over-colouring noted in this file stands as a crux, not a change.
  - *rationalis* "rational", *rationabilis* "reasonable": ruled (E22 over E3 row 109; A's two "rationally" changed).
  - *libera voluntas* "free will", *liberum arbitrium* "free choice": ruled. *libertas voluntatis* is made "freedom of the will" (0378C, 0388C), and *liberum voluntatis arbitrium* "free choice of the will" (0380A).
  - *donum* "gift", *munus* → "boon" (0388C ×2, 0389D).
  - *animus* (0381B, 0382A, 0382C, 0383A ×3, 0383C, 0388A): changed to "spirit" and then reverted to "mind" (coordinator: E3 row 55 "mind · mind", a logged E22 exception, because "spirit" would meet *spiritus* at 0388B). *mens* "mind".
  - *substitutio* "establishment": E3, confirmed.
- Also changed:
  - *confectum est* → "it has been made out" (0379B–C § IX, 0389B).
  - *cruciatu* "anguish" → "torture" and *diligebatur* → "cherished" (0381B).
  - *malefacti* "evil-doing" → "an evil deed" (0381A).
  - *species* (of bodies) "forms" → "species" (0382D, 0383C). E3 row 66 binds, and C's "forms" collided with *formasque … corporum* at 0383B.
  - *diligere* → "cherish" (0384A, 0387A *diligentibus se*, 0388A).
  - *damnandos*, *damnandis* → "damned", "damning" (0383B, 0389A). *damnari* "damned" (0380A) and *damnatio* "damnation" were already conformed.
- *duplex* "twofold" (0388A) and *creatrix* "creatrix" were already C's, and are ruled so.

## Harmonisation R2

Round-2 harmoniser, 2026-12-09. Rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R2; full method and counts in `HARMONISE-R2.md`. Targeted replacements only; Latin untouched; negations unchanged except where noted.

| chunk | site | ruling | was | now |
|---|---|---|---|---|
| 0011 | 0381C | eligere | what each one chooses to pursue | what each one elects to pursue |
| 0011 | 0381C | torquere | envy twist it | envy rack it |
| 0012 | 0383A | turpis | cruel or shameful things | cruel or foul things |
| 0012 | 0383A | dehonestare | for disgracing himself | for dishonouring himself |
| 0012 | 0383B | turpiter | very many things shamefully | very many things foully |
| 0013 | 0387B | honestus/turpis | things honourable or shameful | things comely or foul |
| 0013 | 0387B | honeste/turpiter | freedom honourably, if it did not sin, or shamefully, | freedom comelily, if it did not sin, or foully, |
| 0014 | 0389C | contumelia | into the disgrace of just misery | into the contumely of just misery |

## Blind fixes (E7 blind fixer, 2026-12-09; record `translate/eriugena-e7-praedestinatione/BLIND-FIXES.md`)
Reader B, and the coordinator's ruling 3 for the whole work. Negation counts unchanged in every chunk.
- **0380B (0011) B F5** Cap. VI head: "every sin is not from elsewhere, except" → "every sin is from nowhere else, except" (see the 0380B line above).
- **0380B (0011) ruling 3** *primum mandatum in medio constitutum est*: "was set in the middle" → "was constituted in the middle".
- **0382B (0012) B F6** *quo nemo male uti potest*: "which no one can use ill" → "such as no one can use ill".
- **0388A (0014) B F4** *altera vera inferior*: no change, no `[cj:]` (Pattern 18 not met: the English adds an epithet, asserts nothing false). The ⚑ for a human stands.
- **0389C, 0389C–D (0014) ruling 3** *constitutas esse*; *in ejus sit libertate constitutum*: "have been set in the free choice" → "have been constituted in …"; "nature is set in the rational will" → "nature is constituted in …".
- **0389C (0014) ruling 3** *impudentissime adstruunt*: "most impudently assert" → "most impudently maintain" (*adstruere* "maintain"; "assert" is *asserere*, 0364A *asseris*).
- **0390B–C (0014) B F7** *si omnia vocum signa secundum naturam non sunt, sed ex complacito hominum inventa*: "if all the signs of utterances are not according to nature, but found" → "are, not according to nature, but found" ("all … are not" read as "not all").
