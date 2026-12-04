# *Dialogi in Porphyrium* (In Isagogen editio prima; text 7789, work 2796; PL 64.9A–70D), cruces

Boethius's first commentary on Porphyry's *Isagoge*, in Victorinus's Latin, written as two dialogues between Boethius and Fabius.
Migne prints it first in PL 64. The title block on p9 reads *AN. MANL. SEV. BOETII / IN PORPHYRIUM DIALOGI / A VICTORINO TRANSLATI. /
DIALOGUS PRIMUS.* The running heads alternate *AN. MANL. SEV. BOETII* (rectos) with *IN PORPHYRIUM DIALOGUS I.* / *II.* (versos);
p38 misprints the second as *DIOLOGUS*. Nothing of Migne's precedes 9A except the title page (p6), a shelf-mark leaf (p7) and the
*Elenchus operum* (p8). There is no preface.

**Stint 1 (C6a, Opus, 2026-12-03).** The stint read the plate of the whole work: every page from p9 to p38, corners first, for
paragraphs, notes of every layer, Greek and figures. It then wrote 5 TEI patches and 2 figure rows with traces, chunked (20 chunks,
25,853 words), and stamped sentences once (1,451 sentences). It translated chunks **0000–0001** (cols 9A–15B, 2,471 Latin words). Those
columns were collated word by word at the plate. Later stints append below under their own headings and KEEP §0–§3.

**Apparatus fired in chunks 0000–0001: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## Scan notes (read before any plate visit)

- **The page map drifts.** In `raw/scans/pl064/pl064.pdf`, p9–p18 follow (col + 9)/2. **The leaf for cols 29/30 is missing.** From p19
  (cols 31/32) to p38 (69/70) the map is (col + 7)/2.
- Cols 29/30 were read on the second printing (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p19) and on the third copy
  (`raw/scans/pl064-w3/pl64-w3.pdf` p21, first printing).
- The second printing follows (col + 9)/2 across the whole range. It is a different setting, with different line breaks.
- The work ends at 70D on p38, above a closing rule.
- **Notes: a checked zero.** No foot note of any layer (numbered, asterisk or letter) appears on any page. There is therefore no
  `data/plate-notes/7789.tsv`, and the coverage entry is the orchestrator's to write.
- **Figures: two**, both in `data/plate-figures/7789.tsv`, traced to `data/plate-figures/7789/f01.svg` and `f02.svg`:
  - **f01**, Porphyry's tree (p24, above 41A/42A). The woodcut stands in the middle of the paragraph 39D–43D. The injector places
    it after that paragraph (chunk 0009, ⟦p2⟧).
  - **f02**, the arcs of the ten differences (p35, col. 64 between C and D). It falls mid-sentence ("genus differre a differentia,
    specie, | figure | proprio et accidenti"). The injector places it after the paragraph 63B–65B (chunk 0017, ⟦p6⟧).
  - Each row's `note` gives the full reading of its figure on both printings.
  - **For the stints that translate chunks 0009 and 0017:** the English carries `[fig: f01 | …]` / `[fig: f02 | …]` at the same
    point, with letters and numerals unchanged and Latin words translated. For f01, keep the abbreviations visible in the
    rendering, e.g. "Animate (Animatū)".

## §0 GLOSSARY (whole work; one rendering each, inherited from C1 *De divisione* 7784 and the tier unless stated)

**The five predicables.** *genus · species · differentia · proprium · accidens* = **genus · species · difference · property ·
accident**. The plurals are *genera*, *species*, *differences*, *properties*, *accidents*.

**Kinds of genus, species and difference** (the tree, 37B–44D):

| Latin | English |
|---|---|
| *generalissimum* | most general |
| *specialissima* | most special |
| *subalternus, -a* | subaltern |
| *magis genus / magis species* | more a genus / more a species |
| *differentia constitutiva / divisiva* | constitutive / divisive difference |
| *separabilis / inseparabilis* | separable / inseparable |
| *differentia communiter / proprie / magis proprie* | difference commonly / properly / more properly |

**Things, kinds and properties.**

| Latin | English |
|---|---|
| *individuum*, *individua* | individual, individuals |
| *substantia* | substance |
| *subsistentia* (participle) | subsisting |
| *natura* | nature |
| *proprietas* | property (abstract) |
| *communio*, *communitas* | communion, community |
| *participatio* / *participare* | participation / to participate |

The subheads at 56D–70B use *proprietas* against *communio*: *DE PROPRIIS* = "On the properties", *DE COMMUNIBUS* = "On the
common features".

**Predication, terms and speech.**

| Latin | English |
|---|---|
| *praedicare*, *praedicari*, *praedicatio* | to predicate, to be predicated, predication |
| *univoce* / *aequivoce* | univocally / equivocally |
| *univocus* / *aequivocus* | univocal / equivocal |
| *vox* | utterance (7784) |
| *sermo* | utterance in the logical sense (s106, s108), speech elsewhere |
| *vocabulum* | word |
| *nomen* | name |
| *oratio* | speech |
| *verbum* | word / verb, by sense |
| *significare*, *significatio* | to signify, signification |
| *definitio* / *diffinitio* | definition (both spellings are printed and stand in the Latin) |
| *definire* | to define |
| *descriptio* | description |
| *divisio* | division |
| *partitio* | partition |
| *distributio* | distribution |
| *secare* | to cut |

**Mind and knowledge.**

| Latin | English |
|---|---|
| *intellectus* | understanding |
| *intelligere* | to understand |
| *intelligentia* | intelligence |
| *intellectibilis* | **intellectible**, Boethius's own coinage at 11B (s51), kept as a coinage |
| *intelligibilis* | intelligible |
| *ratio* | account (where it is the defining speech); reason elsewhere |
| *rationalis* | rational |
| *scientia* | knowledge |
| *cognitio* | cognition |
| *notitia* | acquaintance |
| *disciplina* | discipline (and "teaching" where it is what a master hands on: s2, s5) |
| *speculatio* | speculation |
| *consideratio* | consideration |
| *cogitatio* | thought |

**Logic and its works.**

| Latin | English |
|---|---|
| *demonstratio* | demonstration |
| *apodicticus* | apodictic |
| *dialecticus* | dialectical |
| *syllogismus* | syllogism |
| *propositio* | proposition |
| *probatio* | proof |
| *approbatio* | proof (in the lemma, s1 of 0001) |
| *argumentum* | argument |
| *logica*, *λογική* | logic, λογική |
| *rationalis ars* | rational art |
| *resolutorii* | **the *Resolutories*** (= ἀναλυτικοί, s100–104), kept Latin-shaped as Boethius glosses it |
| *Topica* | the *Topics* |
| *Περὶ ἑρμηνείας* | Greek as printed; Boethius's gloss *de Propositionibus* = *On Propositions* |

**Categories, predicaments and the *Isagoge*.**

- **⚠ *praedicamentum* = predicament** (s107 "de decem praedicamentis … quae apud Graecos κατηγορίαι dicuntur").
  - This work sets *praedicamenta* and *categoriae* side by side, so the English keeps them apart: *categoria* = category, and
    *Categoriae* as the book = the *Categories*.
  - 7784 also renders *Praedicamenta* as "the *Predicaments*". 7772/7773 render *praedicamentum* "category".
  - **The orchestrator should reconcile this.** In this work a single rendering would erase the Latin/Greek pair the sentence turns on.
- *introductio*, *isagoge* (*isagogis*), εἰσαγωγή = introduction, isagoge, εἰσαγωγή.
- *introductorius* = introductory.

**Philosophy and its parts.**

| Latin | English |
|---|---|
| *speculativa* / *activa* (θεωρητική / πρακτική) | speculative / active |
| *practica* | practical |
| *contemplativa* | contemplative |
| *physiologia* | physiology |
| *θεολογία* | θεολογία |

**Being and the categories of accident.**

| Latin | English |
|---|---|
| *esse* | to be |
| *actus* / *potestas* | act / potency |
| *ἐνέργεια* | ἐνέργεια |
| *qualitas* | quality |
| *quantitas* | quantity |
| *ad aliquid* | relation |
| *ubi* | where |
| *quando* | when |
| *jacere* | lying |
| *habere* | having |
| *facere* | doing |
| *pati* | being affected |
| *habitus* | habit |

**Rhetoric.** *constitutio* (rhetoric) = issue (s75). *genus causae* = genus of cause (judicial, deliberative, demonstrative).
*σχήματα* = σχήματα, glossed *figuras* = figures.

## §1 CONVENTIONS

- **The dialogue.** Speaker turns are **run in**, not set on separate labelled lines, in both printings and in the TEI. Each turn is
  introduced by a narrative formula followed by a colon (with French spacing on the plate). The English keeps every formula as
  printed and supplies no verb the Latin lacks:

  | Latin | English |
  |---|---|
  | *tunc Fabius: Quoniam, inquit,* | then Fabius: Since, he said, |
  | *Tunc ego: … inquam* | Then I: … I said |
  | *Et ego inquam:* | And I said: |
  | *Hic Fabius:* | Here Fabius: |
  | *Tum Fabius:* | Then Fabius: |
  | *Et Fabius:* | And Fabius: |
  | *Et ego:* | And I: |
  | *Tunc interpellavit Fabius* | Then Fabius interrupted |

  *inquit* / *inquam* = he said / I said, kept where printed.
- **Lemmas.** Porphyry's text in Victorinus's version is set as its own italic paragraph, and the TEI carries it as `<hi>`. The English
  italicizes the whole lemma. The commentary paragraph after it is roman and often opens *Tunc ego:*.
- **Heads.** The TEI's heads are *DIALOGUS PRIMUS.* (THE FIRST DIALOGUE.), *DE GENERE.* (ON GENUS.), *DE SPECIE.* (ON SPECIES.),
  *DIALOGUS SECUNDUS.* (THE SECOND DIALOGUE.), *DE DIFFERENTIA.*, *DE PROPRIO.* and *DE ACCIDENTI.*
- **The 21 small-caps subheads** (56D–70B: *DE COMMUNIBUS …*, *DE PROPRIIS …*, *QUID INTER GENUS ET ACCIDENS.*):
  - The plate centres them in small caps. The TEI encodes them as `<p><emph>…</emph></p>`, so the chunks show them as their own
    italic paragraphs (`*DE COMMUNIBUS GENERIS ET PROPRII.*`).
  - **Decision: not converted to `<head>`.** Conversion would cut chunks 0015–0019 into some 40 pieces of 100–300 words. Three of
    the subheads also have a column `pb` inside the emph (60A, 60C, 67B), which a head patch would have to move.
  - The English translates each one as its own italic paragraph, capitals kept: *ON THE COMMON FEATURES OF GENUS AND PROPERTY.*
- **Greek.** Every Greek word was read at the plate (crops on both printings where the 1-bit scan was doubtful). All agree with the
  TEI, so no Greek was patched. The English keeps the Greek as the Latin uses it, giving Greek nouns in the nominative where the
  English syntax makes them the name of a term (σκόπος, χρήσιμον, τάξις, γνήσιον, ἐπιγραφή, θεολογία, ἀναλυτικοί). Phrases quoted
  whole are kept verbatim (εἰς ποῖον μέρος φιλοσοφίας ἀνάγεται; Περὶ ἑρμηνείας).
- **Names.** Victorinus (*Victorinus orator*), Porphyry, Aristotle, Fabius, Marcus Tullius (as printed, not "Cicero"), Menantius
  (vocative *Menanti* in the lemma, *ad Menantium* in the commentary), Hermagoras, Macrobius, Petronius, Socrates, Plato, Cicero,
  Hortensius, Vergil and Aeneas/Anchises (later chunks) are each given as printed.
- **Italic titles in the English:** the *Categories*, the *Topics*, the *Resolutories*, the *Rhetorics* (*in Rhetoricorum primo*,
  s89), *On Propositions*. These are titles in the English only, where Boethius names a book. The Latin carries no italics there.

## §2 TEI patches (data/tei-patches/7789.json, applied by chunk-work)

1. **9C *Quarum* → *Quartum*** (E11). The first printing (p9) prints *Quarum*; the second printing (w2 p9) prints *Quartum*.
2. **11D *interito* → *merito*** (E11/digitization). The first printing (p10) sets *me-|rito* with a broken m; the second printing
   (w2 p10) sets it clean.
3. **12D *dixeri* → *dixeris*** (E11). The first printing (p10) has a dropped sort (*dixeri ,*); the second printing (w2 p10) prints
   *dixeris*.
4. **13C *syllogisimi* → *syllogismi*** (TEI typo). The plate prints *syllogismi*.
5. **49C paragraph break** after the lemma *… alias inseparabiles,* (p28). This is the only place where the TEI's paragraphing
   departs from the plate in the whole work.

**Printed paragraph over 1,600 words:** 15B–22B *Tunc ego: Praediximus …* (≈2,954 words) is one paragraph on the plate and stays
whole (chunk 0002).

**Printing differences that change nothing.** In each of these the TEI follows the first printing and construes:

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 9D | *subderentur* | *subderetur* |
| 11D | *admittens* | *admitens* |
| 12C | *valeamus* | *valemus* |
| 12C | *Definitionum* | *Definitionem* |

## §3 Cruces, chunks 0000–0001 (cols 9A–15B)

1. **0000 s1 *ad illuminandas quodammodo acies intellectus densitate caligantissimas*.** The adverb *quodammodo* is placed by sense
   with *caligantissimas*: "most darkened in a manner by thickness". The plate (p9) = TEI.
2. **0000 s4 *a Porphyrio per εἰσαγωγήν, id est per introductionem … transtulisse*.** Rendered "translated from Porphyry by way of
   an εἰσαγωγή, that is, by way of an introduction into the *Categories*". The *per* names the form of the work, not an agent. The
   Greek accusative stands, and the English gives it uninflected after "an".
3. **0000 s9 / s10 *Quartum*** (patched; §2.1).
   - TEI *Quarum* would leave the fourth item of the list without its ordinal.
   - The English "Fourth" rests on the second printing.
   - No marker. Under E11 the crux records that the first printing reads *Quarum*.
4. **0000 s16 *Aristoteles, qui factus est introductionis pons*.** Rendered literally, "who has been made the bridge of the
   introduction".
   - Sense, if any: Aristotle's *Categories* are what the introduction is a bridge to. One would expect *cui*.
   - The first printing (p9) reads *qui* = TEI; the second printing was not checked at this site. No marker: the Latin construes, if strangely.
5. **0000 s17 and s24 are participial fragments.** Each is *Videns … Porphyrius quod …*, and neither has a finite main verb; the
   period follows in each printing. They are kept as fragments, one stamp each. The thought resumes at s30 (*Speculatus igitur
   Porphyrius … statuit*).
6. **0000 s20 *una species non multiplices viderentur*.** Rendered "they would be seen as one species, not as many". *non* negates
   *multiplices* only.
7. **0000 s51 *intellectibilia, egomet mea verbi compositione vocavi*.** Boethius claims the coinage. The English keeps the coinage
   "intellectible" against "intelligible" throughout s49–s57 and does not normalise it.
8. **0000 s55 *ea … quae sunt omnium coelestium supernae divinitati operum causae*.** The dative *supernae divinitati* is ambiguous:
   "the causes of all the heavenly works **for** the divinity on high", or a dative of possession. The literal dative is kept.
9. **0000 s57 *merito*** (patched; §2.2).
10. **0000 s59 *nihil invita admittens, quo non gaudeat*.** Rendered "admitting nothing unwillingly in which it does not rejoice". The
    double negation is kept, with no reformulation to a positive.
11. **0000 s61 *mediocri componens dispositione distribuitur*.** The sentence is rendered literally ("is distributed"), and its sense
    is thin in the Latin too. The plate = TEI.
12. **0000 s63 *nullo erroris flexu diverticulove fallatur*.** Rendered "it is deceived by no bend or by-way of error". The polarity
    is kept on the noun.
13. **0000 s75 *in subjectis constitutionibus*.** *constitutio* is the rhetorical issue (status), rendered "issues" (glossary).
14. **0000 s78 *dixeris*** (patched; §2.3).
15. **0000 s84 *Homo est animal, id est genus, homo vero species*.** This is a definition with its analysis run in. It is kept as
    printed, without quotation marks.
16. **0000 s87 *quae … recta distributio divisione erit*.** Read as "what right distribution … will there be by division". The plate
    (p11) = TEI; the line was rechecked.
17. **0000 s89 *Marcus Tullius in Rhetoricorum primo*.** This is *De inventione* I. The English gives the book as Boethius names it,
    "the first of the *Rhetorics*", and adds no identification.
18. **0000 s99 *syllogismi*** (patched; §2.4).
19. **0000 s100–104 *resolutorii*.** Boethius's Latin name for the *Analytics* (ἀναλυτικοί), rendered "*Resolutories*" so that s104
    *resolutoria disputatione* ("resolutory disputation") keeps its echo.
20. **0000 s107 *praedicamentis* / κατηγορίαι.** See the glossary ⚠. "Predicaments" is used here so that the Greek gloss still
    glosses something. Flagged for the orchestrator's tier reconciliation.
21. **0000 s110 is an anacoluthon.**
    - It runs *Speculatus autem Porphyrius si …, videns etiam quod … (…), et accidens in novem membra dispersit, dicens, … aut pati.*
    - The subject of *dispersit* shifts to Aristotle, and *Porphyrius* has no main verb before the period.
    - It is kept as one stamped sentence, literally. The next sentence (s111 *Praelibat igitur nos Porphyrius*) supplies the verb.
22. **0000 s112 *ante categorias in isagogis plurimum laborent*.** The verbs (*desudent*, *laborent*) have no expressed subject. The
    English supplies "they".
23. **0000 s119 *de Categoricis syllogismis*.** It is not italicised in the TEI and is rendered as a description ("a certain other book
    on categorical syllogisms"), not as a title.
24. **0000 s126 and s129.** The question is the word order of Porphyry's opening, *Cum sit necessarium*. The Latin words are kept in
    quotation marks ("cum necessarium sit" / "cum sit necessarium"), and s129 renders *prius esse posuit, post etiam necessarium* as
    "he put 'is' first, and 'necessary' after". Translating the quoted Latin would destroy the point.
25. **0001 (the lemma, 15B).**
    - *Menanti* is a vocative, "Menantius" (Victorinus's Porphyry, in Boethius's text; in s2 of chunk 0002 the commentary says
      *ad Menantium*).
    - *ego simplici sermone cum quadam conjectura in res consideratione alia* barely construes. It is rendered word for word ("with a
      certain conjecture into the matters by another consideration"). The plate (p12) = TEI.

**Cruces: 25.**

## §4 Polarity read (chunks 0000–0001)

Every negation in the Latin of s1–s130 and of the lemma was checked against the English. These are kept as printed:

| Site | Latin | Kept as |
|---|---|---|
| s16 | *non aliter … nisi* | "cannot … otherwise than if" |
| s18 | *nunquam … nisi*, *nunquam … uni …, sed pluribus* | never … unless; never of one, but of several |
| s19 | *non posse … nisi* | could not … unless |
| s20 | *nihil … dissimiles*, *non multiplices* | in no way unlike; not as many |
| s22 | *non possunt nisi* | cannot … than if |
| s24 | *neque … neque* | neither … nor |
| s25 | *nullo modo* | in no way |
| s28 | *neque … neque* | neither … nor |
| s31 | *non recte* | not rightly |
| s40 | *non hujus …, sed illius*, *nullius indigens* | not this …, but that; needing nothing |
| s52 | *nullis unquam sensibus, sed* | never by any senses, but |
| s55 | *non magis … quam* | not more … than |
| s59 | *nihil invita …, quo non gaudeat*, *nihil … poenitendum* | nothing unwillingly … in which it does not rejoice; nothing to be repented of |
| s63 | *nullo … flexu* | by no bend |
| s64 | *non partem, sed* | not a part, but |
| s73 | *non minor* | no less |
| s76 | *nisi … nullus unquam* | unless … no … ever |
| s80 | *non sufficit* | does not suffice |
| s83 | *sola* | alone |
| s84 | *nullus usus* | no use |
| s85 | *nec … nec* | neither … nor |
| s86 | *nisi … nulla res* | except … no thing |
| s87 | *nulla … cognitione* | by no … cognition |
| s89 | *non posse* | cannot |
| s93 | *sine ullo labore* | without any labour |
| s105 | *necesse* | must |
| s120 | *nolle credere* | to be unwilling to believe |
| s127 | *nullum accidens …, quod non* | no accident which does not |
| s128 | *nisi … nulla unquam* | unless … no … ever |
| s129 | *non absurde* | not absurdly |

There are no reversals and no dropped or added negations. The English supplies no negation the Latin lacks.

## Stint 2 (chunks 0002–0003)

**Stint 2 (C6b, Opus, 2026-12-03/04).** Translated chunks **0002** (15C–22B, the one printed paragraph of 2,954 words) and **0003**
(22B–25C, 1,415 words) against the plate, collated word by word on `raw/scans/pl064/pl064.pdf` pp. 12–17 (corners 15/16, 17/18,
19/20, 21/22, 23/24, 25/26; the range ends at 25C with the lemma *… in eo quod quid sit, praedicetur.*, and chunk 0004 begins at
*Quod dicit toties*). The second printing (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, (col + 9)/2) was read at pp. 12, 14,
15 and 16 for every candidate site. No foot note of any layer on pp. 12–17 (stint 1's checked zero holds). Greek in range
(γενικώτατα 15C, Φαντασίας 19B, σχήματα and εἴδη 23C, σχήματα 24C) = TEI. Every glossary rendering and convention of §0–§1 is kept;
nothing of §2–§4 is changed.

**Apparatus fired in chunks 0002–0003: 1 `[sic:]` (0003 s29) · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 2** (`data/briefs/7789-PENDING-TEI-PATCHES.md`): 19D *esset constaret* → *esse constaret* (E11), 22C
*apellentur* → *appellentur* (TEI typo). The English renders the patched readings.

**Printing differences in this range that change nothing** (the first printing = TEI construes; the English follows it):

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 19B | *finguntur. Φαντασίας … dicunt, a nobis visa poterunt nominari. Ita ergo nunc de generibus* | *finguntur, Φαντασίας … dicunt, generibus*: the line *a nobis visa … nunc de* is omitted (eye-skip) |
| 19D | *inquisitio* | *inquisito* |
| 21B | *ut prima post terminos incorporalitas* | *incorporalia* |
| 21B | *ex quo incorporalitatis sint genere* | *incorporaliter* |
| 22B | *ut placet, inquit, simulque sic incipit* (no stop; TEI adds a period) | *Ut placet … incipit :* |
| 22D | *participatio generis*; *non aequivocum* | *participio generis*; *non aquivocum* |

### Cruces, chunks 0002–0003

1. **0002 s2 *quo elucubratior animus auditoris exercitatiorque*.** *elucubratior* (worked out by lamplight) is rendered "more worked
   up by study", beside "more exercised".
2. **0002 s3 *cum omnium sermonum significantium varietatem diversa rerum summa divideret*.** *diversa rerum summa* is read as ablative
   ("by the diverse sum of things"), with Aristotle as the unexpressed subject of *divideret, secaret, secuit, nominavit*. *sermo* is
   logical here: "utterances" (glossary).
3. **0002 s10 *Quod Aristotelica subtilitas … tractavit, definit vero*.** The sentence opens with *Quod* and has no governing clause
   (after *Amplius.*, s9). Rendered "That the Aristotelian subtlety …", kept unresolved. *veniretur* is impersonal: "before the order
   of the predicaments was come to".
4. **0002 s12.** The stamp holds two sentences, the second after the column mark: *[0016A] Animal enim et homo univocum est.* Kept
   inside s12 as stamped. *genus vero speciesque convertitur* (singular verb) is rendered "genus and species are converted".
5. **0002 s16 *Aequivoca vero qui fuerint, …*.** An anacoluthon: the subject is dropped for *in his eisdem aequivocis constat*. Kept.
6. **0002 s26 *ad aliquid relationis propria*.** Both the category name *ad aliquid* and the noun *relatio* are printed, so the English
   gives 'of the relation "to something"' and does not collapse them into the glossary's single "relation".
7. **0002 s27 *Videsne ut … interserat, et … colligetur?*** The future indicative after a subjunctive is printed in both printings
   (p12; w2 p12). Rendered "will be bound".
8. **0002 s28 *Non mendax igitur Porphyrius de hac cognitione, harum quinque rerum nobis in categorias, utilitate promisit*.**
   *utilitate* is ablative in both printings (p12; w2 p12), where *utilitatem* is expected as the object of *promisit*. Rendered as an
   ablative of manner, "with usefulness", and the sentence kept close to the Latin order. A real word, sound type: no marker.
9. **0002 s31 *Hoc ita posito ad generalissimorum generum definitionem nihil genera et species utilitatis habere*.** The opponent's
   inference in accusative and infinitive, with no verb of saying. Kept as a fragment ("This being so laid down, that …").
10. **0002 s34 *nullius unquam terminus definitionis aptabitur*.** Rendered "the boundary of definition of none will ever be fitted".
    The sense wanted is probably "of no [higher genus]", since the same sentence goes on to say that differences and properties form the
    boundary of the definition. The plate (p13) = TEI. *terminus definitionis* = "boundary of definition" (cf. 7764 *terminus*
    "boundary").
11. **0002 s48 *res quae sunt sub eisdem, differentiis segregabis*.** The plate (p13) sets a comma after *eisdem*. s54 shows that the
    sense is "the things which are under the same differences", and the English reads it so. The comma is noted here.
12. **0002 s49–s53 *hinnibile*.** Rendered "hinnible" (an English word: able to neigh), so that it pairs with "risible".
13. **0002 s52 *Nam cum sub eadem differentia sint irrationalia …, nec est ulla alia …*.** A fragment closed by its own period on the
    plate. s53 completes the thought. Kept as stamped. *irrationabilia* (s50) and *irrationalia* (s52) are both "irrational".
14. **0002 s57 *Hermagorae in prima Rhetoricorum disputatione*.** This is Cicero, *De inventione* I. As in §3.17, the English names only
    what Boethius names: "the first disputation of the *Rhetorics*".
15. **0002 s73–s128 *corporalis / corporeus*.** Both are "corporeal" (and *incorporalis / incorporeus* both "incorporeal"). Boethius
    alternates them without distinction (s93–s96). s78 *incorporabili intelligentia* (a late form of the same adjective) is
    "incorporeal intelligence". *incorporalitas* = "incorporeality".
16. **0002 s81–s82.** s81 is a fragment (*Has igitur mentis considerationes, quae … finguntur.*). The plate (p14) sets a period, and s82
    supplies the verb (*Φαντασίας Graeci dicunt*). *visa* = "appearances". The second printing's comma and its omitted line are in the
    table above.
17. **0002 s83, Horace.** The verse (*Humano capiti cervicem pictor equinam jungere si velit*) is roman in the plate and the TEI, and
    roman in the English. It is not identified beyond Boethius's "that verse of Horace".
18. **0002 s92 *nisi prius esse constaret*** (E11; pending patch 1). The TEI and the first printing (p14) read *esset constaret*, two
    finite verbs, which does not construe. The second printing (w2 p14) prints *esse constaret*. The English, "unless it first stood
    that they were", follows the second printing. No marker.
19. **0002 s97 *Animadvertere igitur vehementissime, quam nunquam quidquam a te animadversum fuit*.** Rendered "Take notice, then, most
    vehemently, as never anything was noticed by you". *quam* is read as "(more) than", with the comparison carried by the
    superlative. The plate (p14) = TEI.
20. **0002 s98.** A fragment of two *quoniam* clauses with no main verb. The question follows in s99 (*Quaeritur*). Kept.
21. **0002 s109 *si incorporalibus quidem accidit incorporale esse*.** Rendered literally: "if it befalls incorporeal things indeed that
    it is incorporeal". The sense is "what befalls incorporeal things is incorporeal" (cf. s110).
22. **0002 s112 *hoc ipsum integrum videri possit*.** *integrum* = "whole" (sound, complete), as printed.
23. **0002 s120 *quae manifeste incorporalia esse indubitatum est*.** Rendered "and that these are manifestly incorporeal is not to be
    doubted". *indubitatum* is kept as a negative.
24. **0002 s122 *quae omnino corpora non patiuntur, ut animal vel Deus*.** The first printing (p15, read zoomed) prints *animal*; the
    second printing (w2 p15) prints *anima*. Neither fits the argument well. *anima* is the example of the THIRD class in the same
    sentence (*ut anima*), and s128 gives *animus* for the class that is never joined to body. *animal* construes, so E11 does not
    apply: the English has "an animal", and there is no marker. Flagged for the blind read.
25. **0002 s122/s128/s132 *prima post terminos incorporalitas*.** Rendered "the first incorporeality after the boundaries". s134
    glosses *termini* as "the extremities of those figures which are in geometry" (*terminus* = "boundary", as in 7764).
26. **0002 s125 *circa corporalia versantur*.** Both printings (p15; w2 p15) read *corporalia*, where the argument (incorporeal things,
    divided through things that lack body) seems to want *incorporalia*. The English renders the print, "they are occupied about
    corporeal things". No marker: it is a real word and the type is sound. Flagged for the blind read (Pattern 18 may apply).
27. **0002 s129 *habita in res alia consideratione aut conjectura*.** Boethius re-quotes the lemma (0001 s2, §3.25). The English reuses
    the lemma's words: "another consideration or conjecture into the matters being held".
28. **0002 s134 *Macrobii Theodosii … librum quem de Somno Scipionis composuit*.** Name as printed. The title is italic in the English
    only (§1): *On the Dream of Scipio*.
29. **0002 s136 *Tunc Fabius, ut placet, inquit*.** The plate has a comma, not a colon, after *Fabius*. The English uses the §1 formula
    "Then Fabius:". The plate (p15) sets no stop after *incipit*; the TEI and the stamp end the sentence there.
30. **0003 p1, the lemma *DE GENERE*.**
    - *ad se invicem, et ad aliquem quodam modo se habentium* = "holding themselves in a certain way toward one another and toward
      someone". The phrase is kept the same at s25 and s27, where Boethius parses it.
    - *Dardanidum genus*: "the genus of the Dardanidae". In this chapter *genus* stays "genus" even where it means race or stock,
      because the argument is about the equivocity of the name.
    - The lemma breaks off at *genitus est* without a stop (plate p15 = TEI).
31. **0003 p2 s4 *ut si quis hanc, verbi gratia, statuam Veneris appellet*.** Rendered word for word: "as if anyone should call this,
    for example, the statue of Venus". s6 *vere Veneris* is an adverb on the first printing ("truly … of Venus").
32. **0003 s7 *appellentur*** (pending patch 2). The TEI reads *apellentur*; both printings (p15; w2 p15) print *appellentur*. *praevisa*
    is kept as a bare participle: "which Porphyry made, foreseen".
33. **0003 s12.** *aries* = "ram" (equivocal: the animal, the sign, the engine). The second half (*quidquid aequivocum est, ut aries,
    namque … non est in eis*) is an anacoluthon and is kept.
34. **0003 s14 *vocari semel genus*.** *semel* = "first" (once, in the first place), against *Secundo … loco* (s15) and *Tertium* (s16).
35. **0003 s29 *stricto et sentuoso brevitatis vinculo*: `[sic: *sentuoso*]`.** Read on BOTH printings (p16 col. 24A; w2 p16): each
    prints *sentuoso*. This is not a Latin word. The likely reading is *sentoso* ("thorny", from *sentis*); *sinuoso* ("winding") is
    possible. The English renders the sense, "tight and thorny", with Migne's type in the marker.
36. **0003 s31 *Sed rursus particula, si ad hoc connectatur …, ut sit ordo.*** "the particle 'again'" (= *rursus*). The plate sets a
    period after *ordo*, and the reordered text follows as s32. Kept as stamped.
37. **0003 s32 *collationem*.** Both printings (p16 24B; w2 p16) print *collationem* ("collation", a bringing together) where the lemma
    and s27 have *collectio*. It is a real word with sound type. Rendered "collation". No marker.
38. **0003 s35 *Proprie tamen et simplicissimae expositionis est*.** Rendered "Yet it belongs properly to the simplest exposition, too".
    The *et* is taken as "too".
39. **0003 s43 *Aliter dicitur genus …*.** Porphyry is quoted in roman (plate p16 = TEI) and is roman in the English.
40. **0003 s52 *Quisquis enim fuit Capis pater, qui Capuam condidit, si solum filium Capim progenuit*.** *Capis pater* is read as "the
    father Capys", who begot a son Capys. The second half (*quod quoniam est idoneum genus illud …*) has no main verb and is kept.
41. **0003 s56 / p3.** *His igitur expeditis sequitur* runs straight into the lemma with no stop (plate p17 = TEI). In the lemma,
    *Toties* = "so many times". *ad plurimas differentias specie distantes* is rendered as printed, "of very many differences differing
    in species". *in eo quod quid sit* = "in respect of what it is".

**Cruces (stint 2): 41.**

### Polarity read (chunks 0002–0003)

Every negation in the Latin of 0002 s1–s136 and 0003 p1–p3 was checked against the English. All are kept as printed. These are the
sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0002 s19 | *nisi … nullo nunquam tempore* | unless … at no time ever |
| 0002 s28 | *Non mendax* | Not lying |
| 0002 s30 | *nihil omnino prodesse, quod non sit …, … non possit, … non haberet, … non esset* | of no profit at all … is not to be … cannot … had no … would not be |
| 0002 s34 | *nullius unquam … aptabitur* | of none will ever be fitted |
| 0002 s35 | *non poteris … non labores* | will not be able … should not labour |
| 0002 s38 | *nihil prodesse non dubium est* | is of no profit … is not doubtful |
| 0002 s42 | *supersedere* | to forbear |
| 0002 s60 | *nullius unquam rei* | of no thing … ever |
| 0002 s64 | *nullas unquam res* | never … any things |
| 0002 s65 | *si non … perspicias* | if you do not look into |
| 0002 s68 | *Non … fungeretur, si* | would not discharge … if |
| 0002 s85 | *nec esset … si non sint* | nor would there be … if they were not |
| 0002 s87 | *non possint … non dubites* | cannot … should not doubt |
| 0002 s93 | *nullus dubitat … nullis sensibus* | no one doubts … by no senses |
| 0002 s97 | *quam nunquam quidquam* | as never anything |
| 0002 s99 | *neque … neque … non fuerant* | neither … nor … had not been |
| 0002 s101 | *non genus utrumque … nihil horum* | not both … none of these |
| 0002 s116 | *nulla … nisi* | no … unless |
| 0002 s120 | *indubitatum* | not to be doubted |
| 0002 s122 | *non patiuntur … non possunt* | do not allow … cannot |
| 0002 s127–128 | *nunquam … nunquam … nunquam* | never (three times) |
| 0002 s129 | *non quatenus* | not so far as |
| 0002 s131 | *non omnino* | not altogether |
| 0002 s133 | *nihil … profuturus* | will profit … nothing |
| 0003 s10 | *non discrepant* | do not disagree |
| 0003 s12 | *non sunt sub una …, non censetur, non est* | are not under one … is not reckoned … there is not |
| 0003 s19 | *non putant* | do not think |
| 0003 s31 | *non titubat* | does not stagger |
| 0003 s47 | *neutrum neutro* | neither … to the other |
| 0003 s52 | *numquam … nisi …, non potest, nisi* | never … but only … cannot … unless |
| 0003 s54 | *non aequali … non convenit* | not … equal … does not fit |
| 0003 s55 | *nisi … non merito, sed natura, … non possunt* | unless … not by merit but by nature … cannot |

There are no reversals and no dropped or added negations.

## Stint 3 (chunks 0004–0006)

**Stint 3 (C6c, Opus, 2026-12-04).** Translated chunks **0004** (25D–28B, 1,153 words), **0005** (28C–31C, 1,501) and **0006**
(31D–35A, 1,569), collated word by word at the plate, every column in full, in 300-dpi column crops:
- our scan `raw/scans/pl064/pl064.pdf` p17 (corners 25 / 26; 25C–26D), p18 (27 / 28: the right-hand corner is broken in the scan and
  reads as a smudged "_3"; 28 rests on the text sequence and on the second printing's p18, whose corners read 27 / 28), p19 (31 / 32),
  p20 (33 / 34) and p21 (35 / 36; only 35A, down to the lemma *… effecta est generis diffinitio.*; chunk 0007 begins *Perfectam
  plenamque*);
- **cols 29/30 (the leaf missing from our scan)** on BOTH the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p19
  (corners 29 / 30) and the third copy `raw/scans/pl064-w3/pl64-w3.pdf` p21 (first printing; corners worn, "2)" / "3U", = 29 / 30 by
  the text). The English renders the third copy, the first printing;
- the second printing at p18 (corners 27 / 28) for the candidate sites 28A and 28C.

No foot note of any layer on any page read (stint 1's checked zero holds). Greek in range: ὑπογραφοὺς λόγους (27B), ἄτομον (29C)
= TEI; no figure. Every glossary rendering and convention of §0–§1 is kept, and nothing above is changed.

**Apparatus fired in chunks 0004–0006: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 1** (`data/briefs/7789-PENDING-TEI-PATCHES.md`, stint 3): 28C *principaliter individuis* → *principaliter in
individuis* (the TEI drops *in*; both printings print it). The English renders the plate.

**Printing differences in this range that change nothing** (the first printing = TEI construes; the English follows it):

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 28A (lemma) | *alia ad proprietatem dicuntur* (our scan p18) | *alia ad unitatem dicuntur* (w2 p18): see crux 15 |
| 29A | *subjecta specie praedicatur* (w3 p21) | *subjecta species praedicatur* (w2 p19) |
| 29B | *aequalia fuerint* | *fuernt* |
| 29C | *distribuere*; *individuum* | *distribere*; *invididuum* |
| 30A | *nominari. Quod si* | *nominari quod si* |
| 30B | *proprium ad individua recte dicitur* | *ad individuo* |

### Cruces, chunks 0004–0006

1. **0004 s1 *Quod dicit toties, tertio demonstrare vult*.** *toties* keeps the lemma's "so many times" (0003 p3), and *tertio* is
   "three times".
2. **0004 s2 is an anacoluthon.** *cum toties … dicatur apud philosophos unde ipse tractaturus est de postrema generis significatione
   quam dixit, id est de illo genere quod sub se species habet disputatio consideratioque vertitur*. The *unde* clause sits inside the
   *cum* clause. The English keeps the Latin order and supplies only "the disputation and consideration turns on". Plate p17 = TEI.
3. **0004 s7 *ejus tractatus vacuus modo speculationis habebitur*.** *vacuus* is read with the ablative: "empty of the manner of
   speculation". "Empty, in the manner of (mere) speculation" is possible. Plate p17 = TEI.
4. **0004 s8 *distare* / *differre*.** Boethius pairs the two verbs (*qua distare et differre videntur*), so the English keeps them
   apart in these chunks: *distare* = "stand apart", *differre* = "differ", *distantia* = "distance". The one exception is
   Porphyry's formula *specie distantes*, which keeps stint 2's "differing in species" (0003 p3).
5. **⚠ *praedicari / dici / appellari / nominari* AD versus DE.** Throughout 0004–0006, *ad* is rendered "to" and *de* "of". The
   reason is 0006 p3 s7–s9, where Boethius says it makes no difference "whether one thing is predicated to another, or one thing of
   another". That sentence needs both prepositions in the English. Stint 2 rendered the lemma's *ad plurimas differentias* (0003 p3)
   "of very many differences". **For the orchestrator:** harmonize 0003 p3 to "to", or accept the difference. Later stints should keep
   "to" for *ad* and "of" for *de*.
6. ***in eo quod quid sit*** = "in respect of what it is" (as 0003). ***in eo quod quale (sit)*** = "in respect of of-what-quality it
   is". The question *qualis est …?* = "of what quality is …?", and *quale quid sit* = "of what quality something is".
7. **0004 s18 *species autem ut non aequali modo generibus suis species sint, nihil vetat*.** Rendered "but that species are not
   species of their genera in an equal manner, nothing forbids". The negation is kept on *aequali*.
8. **0004 s24 *ad plurimas genus differentias specie distantes*.** The first printing (p18, 27A) prints the stray *genus* as the TEI
   does, and the English renders it: "to very many genus differences". These are real words in sound type, so there is no marker. The
   second printing was not read at this site.
9. **0004 s29–s30.** *Sed quoniam sunt quaedam genera magis* = "since there are certain things more genera" (glossary *magis genus*).
   s29 has no main verb (*eorum igitur definitio quae haberi potest …*), and s30's *reddemus* takes it up. Kept as stamped. Plate p18 =
   TEI, including the semicolon after *constituit*.
10. **0004 s30–s42 *subscriptivae rationes* (ὑπογραφοὺς λόγους).** Rendered "subscriptive accounts", with *subscriptio* =
    "subscription", *insignitivus* = "insignitive", *designativus* = "designative" and *demonstrativus* = "demonstrative". The
    Latin-shaped rendering keeps Boethius's calque on ὑπογραφή visible, and it stays apart from the glossary's *descriptio* =
    "description", which is a different word. The Greek is kept verbatim in the accusative, as printed (plate p18 = TEI).
11. **0004 s31 *proprietatem quamdam et demonstrationem subscriptionemque ipsius rei dicit esse subjectum*.** Rendered "says that a
    certain property and demonstration and subscription of the thing itself is 'subject'", with the predicate in quotation marks. s32
    (*Substantia enim omnibus subjecta est*) glosses it.
12. **0004 s38 *ad alterius participationem*** = "with respect to the participation of another". **s41 *subteriores*** = "the lower" (also
    0005 s38, s40 *subteriora*).
13. **0004 s43–s44.** *mehercle* = "by Hercules". *Jam enim certant sidera quodammodo, et nox luce superatur* = "for already the stars
    are in a manner contending, and night is overcome by light". Dawn is coming on the night's dialogue. Plate p18 = TEI.
14. **0004 p2 and 0005 s76, *Haec enim communiter non unius propriae appellationis sunt*** = "For these in common are not of one proper
    appellation", the same both times.
15. **0004 p2 s1, the lemma *alia ad proprietatem dicuntur* (28A): a printing difference.**
    - The first printing (our scan p18) prints *ad proprietatem*, as the TEI does.
    - The second printing (w2 p18) prints *ad unitatem*. That is the reading of the lemma's own close (s5 *ab his … quae ad unitatem
      dicuntur*) and of both of Boethius's re-quotations (0005 s2, s74).
    - *ad proprietatem* construes ("with respect to property", i.e. individual property), so E11 does not apply: no patch and no
      marker. The English follows the first printing.
    - **Flagged for the blind read.** If the orchestrator prefers the second printing, the patch is the lemma's *ad proprietatem*
      → *ad unitatem*, and the English becomes "with respect to unity".
16. **0005 s4 is a fragment.** *Omne genus, quoniam sub se species habet, species vero differentiis disjunguntur, et proprietatibus
    explicantur.* It has no main verb for *genus*, and the plate (p18) sets a period. Kept.
17. **0005 s7 *principaliter in individuis*** (pending patch 1). The English, "principally in individuals", renders the plate (p18 and
    w2 p18 both print *in*). *tripedalis* = "three-feet-tall".
18. **0005 s10 *de speciei differentia nihilominus dicis genus*** = "you no less say the genus of the difference of the species".
19. **0005 s25–s27.** *superesse* = "be over and above". *abundare* = "abound" (*abundare … speciebus* = "abound over species").
    *plus habere … virtutis* = "have more of power".
20. **0005 s30 and 0006 p5 s5: two sentences in one stamp.** Each stamp holds two sentences, divided by a period before a column mark
    (*praedicatur. [0029B] Alia vero sunt …*; *adhibetur. [0033B] Distat igitur …*). Both are kept inside the one stamp, as stamped.
21. **0005 s40 *de superioribus et abundantibus ut sunt genera et species*.** Ambiguous: the higher things "as are genera" over the
    lower "species", or both together. Rendered literally ("as are genera and species"). s41 gives the sense: species is never
    predicated of genus. Plate w3 p21 = TEI.
22. **0005 s43 is an anacoluthon.** *Sed quoniam sub speciebus sigillatim individua sunt: …* never reaches a main clause, and s44
    (*Species ergo …*) resumes. Kept. ἄτομον on w3 p21 and w2 p19 = TEI.
23. **0005 s44 *ut superius ad id quod est subalterius*.** Both printings (w3 p21; w2 p19) print *subalterius*, an irregular
    comparative of *subalternus*. Rendered "more subaltern". It is a formation, not broken type, so there is no marker. The sense
    wanted is "lower".
24. **0005 s63 *quippe si equus et homo aethiops nigri sunt*** = "since the horse and the Ethiopian man are black". The first printing
    (w3 p21) sets *æthiops* in lower case, and the second printing (w2 p19) sets *Æthiops*.
25. **0005 s72 barely construes.** *ut genus, species, differentia, ad propria, vel accidentia, quamvis ad se invicem dici possunt, ad
    individua tamen aequaliter praedicantur*. It is rendered word for word, *ad propria* included. Both printings agree (w3 p21; w2
    p19).
26. **0005 s82 *quaedam coelestium potestatum animalia rationabilia*** = "certain animals of the heavenly powers are rational"
    (*rationabilis* = "rational", as stint 2's crux 13).
27. **0005 s84 *Accidens, album, nigrum et sedere*** = "Accident: white, black and to sit". **s89 *candidus*** = "fair" against *niger*
    "black". *alterutra* = "either of the two".
28. **0005 s92 *ab illis ipsis aliis differentiis genus dividit atque disjungit*.** *ab illis ipsis* is read as "from those very ones",
    and *aliis differentiis* as an ablative of means: "he divides and disjoins genus from those very ones by other differences".
29. **0006 s1 *generis specieique distantiam monstrat, quae prior est a genere*.** The relative takes *species*: "which is first from
    genus". s2–s4 then place difference between genus and the most special species. Rendered literally. Plate p19 = TEI.
30. **0006 s7 *integra species*** = "whole species". **s13** is a fragment (*Atque ideo, quoniam …*), and s14 (*Congruunt igitur*) draws
    the conclusion. Kept.
31. **0006 p2 s2 *quoniam species, et si de pluribus praedicentur*.** A singular subject takes a plural verb, as printed (p19 = TEI).
    Rendered "even if they are predicated".
32. **0006 p4 s1 *proprium juxta quamque speciem proprium appellatur*** = "property is called property beside each species".
    *juxta* = "beside" (in the sense "with reference to"). Plate p20 = TEI (*quamque*).
33. **0006 p5 s14–s18.** Boethius says that genus and property agree in that both are predicated *in eo quod quid sit* (*Item proprium
    in eo quod quid sit praedicatur … merito risibile praedicabis*). This sits uneasily with p6–p8, where only genus is predicated in
    respect of what it is. Plate p20 = TEI. Rendered as printed; flagged for the blind read.
34. **0006 p6 *cum interrogantibus nobis fit secundum ea responsio*** = "when the answer is made to us asking according to them". The
    plate (p20) sets a raised point after *responsio* where the TEI has a semicolon.
35. **0006 p7 s1 *unam differentiam erat distantiamque dicturus*** = "he was about to tell one difference and distance of them".
    **s8 *in accidentis partibus componatur*** = "is composed among the parts of accident".
36. **0006 p7 s17 *Nam si Cicero animal est, quod est genus, et rationale animal est, quod est differentia*.** Rendered "he is also a
    rational animal, which is difference". The plate (p20) prints *rationale animal est*, as the TEI does.
37. **0006 p9 s3–s5.**
    - s3 is a fragment (*Nam, quoniam species … proprium vero … praedicatur.*).
    - s4 *tamen aequa est illi cum specie a genere differentia de pluribus specie differentibus non praedicari* = "yet it has, with
      species, an equal difference from genus: not to be predicated of several things differing in species". *est illi* is rendered
      "it has".
    - s5 *de una tantum cujus est specie* = "of one only, the species whose it is". Plate p20 = TEI.
38. **0006 p10, the lemma *nullo minus aut plus effecta est generis diffinitio*** = "the definition of genus has been effected in
    nothing less or more". *diffinitio* is printed thus (p21 = TEI) and is "definition" (glossary).

**Cruces (stint 3): 38.**

### Polarity read (chunks 0004–0006)

Every negation in the Latin of 0004 s1–p2 s5, 0005 s1–p2 s2 and 0006 s1–p10 s1 was checked against the English. All are kept as
printed. These are the sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0004 s7 | *nisi … constiterit* | unless it has first stood |
| 0004 s9 | *unius speciei genus esse non potest* | there cannot be a genus of one species |
| 0004 s10–s11 | *aliter … non possunt*; *si nihil distent, non erunt* | otherwise … cannot; if they stand apart in nothing, there will not be |
| 0004 s18 | *ut non aequali modo …, nihil vetat* | that … not … in an equal manner, nothing forbids |
| 0004 s29 | *non possunt*; *inveniri non potest* | cannot; cannot be found |
| 0004 s31 | *genus ejus nullum reperiri possit*; *nullum genus poterat invenire* | no genus of it can be found; could find no genus |
| 0004 s33 | *praeter substantiam esse non potest*; *si genus non habeant* | cannot be apart from substance; if they do not have a genus |
| 0004 s34 | *non duxit a genere …, sed* | did not draw … from a genus, but |
| 0004 s36 | *si nullum erit supra genus, quod genus non habeat* | if there will be no genus above which has no genus |
| 0004 s38–s40 | *non animal animali, neque …*; *nulli … neque … ulli … neque … ulli*; *non ad seipsum …, sed*; *non ad equum …, sed* | not animal to animal, nor …; to nothing … nor to anything … nor to anything; not to itself, but; not to horse …, but |
| 0004 s41–s42 | *non ipsas substantias …, sed*; *inveniri … non poterat*; *non a genere …, sed* | not the substances …, but; could not be found; not from a genus, but |
| 0004 s43 | *quod nunquam fere antehac audivimus* | what we have almost never heard before |
| 0004 p2 s3 | *non unius propriae appellationis* | not of one proper appellation |
| 0005 s13 | *non absurdum* | not absurd |
| 0005 s20 | *Nihil … nisi animal* | nothing … except an animal |
| 0005 s24 | *non jam de genere, neque …, sed* | no longer of genus, nor …, but |
| 0005 s29 | *non solum … sed et* | not only … but also |
| 0005 s34 | *neque … neque …, sed* | neither … nor …, but |
| 0005 s40–s41 | *praedicari non possunt*; *Nunquam … recte* | cannot be predicated; never rightly |
| 0005 s43 | *in nullas …, neque …*; *in nullis partibus*; *in nullos alios* | into no …, nor …; into no parts; into no others |
| 0005 s45–s46 | *non solus*; *non praedicatur, neque* | not … alone; is not predicated, nor |
| 0005 s57 | *non est dubium quin* | there is no doubt that |
| 0005 s70, s73 | *sub se nihil habet*; *ad nihil aliud …, nisi* | has nothing under it; to nothing else … except |
| 0005 s77 | *non ad unitatem* | not to unity |
| 0005 s80–s82 | *nullum aliud … neque … neque*; *Nullum … nisi solus*; *non est, quoniam non rident* | no other … neither … nor; no animal … except man alone; is not, since they do not laugh |
| 0005 s84 | *in substantia hominum non sunt* | are not in the substance of men |
| 0005 s89–s90 | *neque omnis …, neque omnis*; *non peribit*; *non innata …, sed* | neither is every …, nor every one; will not perish; not inborn …, but |
| 0005 p2 s2 | *non tamen specie …, sed numero* | yet not … in species, but in number |
| 0006 s2 | *non super subalternam tamen, sed* | yet not above the subaltern, but |
| 0006 s5–s9 | *non jam …, sed*; *non possit / non possint*; *nunquam genus*; *species nullae*; *non habebit* | no longer …, but; cannot; never a genus; no species; will not have |
| 0006 s10–s12 | *non ejus species, sed*; *specie non differunt*; *non praedicatur … sed*; *tantum non specie* | not his species, but; do not differ in species; is not predicated … but; only … not in species |
| 0006 p2 | *non tamen specie …, sed numero*; *non specie, sed numero*; *non numero solo* | yet not … in species, but in number; not in species, but in number; not in number alone |
| 0006 p3 s6–s7 | *quod species non habent*; *Nihil … differre arbitror* | which species do not have; I think it makes no difference |
| 0006 p4 s3 | *non ad unam …, sed* | not to one …, but |
| 0006 p5 s2 | *si … non fuerit, sed …, … non proprium, sed* | if it does not belong …, but …, … not property, but |
| 0006 p5 s22–s23 | *non est … eadem differentia*; *de nulla omnino specie*; *licet non ad plures* | there is not … the same difference; of no species at all; though not to several |
| 0006 p6 | *non tamen in eo quod quid sit* | yet … not … in respect of what it is |
| 0006 p7 s2, s8 | *non substantiae*; *non in eo quod quid sit, sed*; *non dubium est* | not of substance; not in respect of what it is, but; there is no doubt |
| 0006 p9 s3–s5 | *non specie, sed numero*; *non praedicari*; *neque … poterit: neque proprium*; *non de pluribus …, sed* | not in species but in number; not to be predicated; neither will … be able: nor property; not of several …, but |
| 0006 p10 | *nullo minus aut plus* | in nothing less or more |

There are no reversals and no dropped or added negations.

## Stint 4 (chunks 0007–0009)

**Stint 4 (C6d, Opus, 2026-12-04).** Translated chunks **0007** (35A–37B, 937 words), **0008** (37B–39D, 1,148) and **0009** (39D–43D,
1,296, with figure f01), collated word by word at the plate, every column in full, in 300-dpi column crops, sites zoomed:
- our scan `raw/scans/pl064/pl064.pdf` p21 (corners 35 / 36; the range begins at 35A *Perfectam plenamque*, below stint 3's lemma),
  p22 (37 / 38), p23 (39 / 40), p24 (41 / 42; the right-hand corner is broken in the scan, a smudged "4?": 42 rests on the text
  sequence and on the second printing's p25, whose corners read 41 / 42; the tree fills the head of the page above 41A/42A) and p25
  (43 / 44; only col. 43 is in range, ending with the lemma *… infinita sunt semper.* at 43D; col. 44 is chunk 0010 and was not
  collated);
- the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p22 (35 / 36), p23 (37 / 38), p24 (39 / 40), p25 (41 / 42)
  and p26 (43 / 44), at every candidate site.

No foot note of any layer on pp. 21–25 (stint 1's checked zero holds). No Greek in range. One figure, f01 (below). Every glossary
rendering and convention of §0–§1 and every stint 1–3 crux is kept; nothing above is changed. *ad* = "to", *de* = "of" (stint 3,
crux 5); *distare* = "stand apart" (stint 3, crux 4); *subscriptio* = "subscription" (stint 3, crux 10); *magis genus / magis
species* = "more a genus / more a species" (§0), and the plurals "more genera / more species".

**Apparatus fired in chunks 0007–0009: 1 `[sic:]` (0009 s62) · 0 `[var:]` · 1 `[d:]` (0009 s13) · 1 `[cj:]` (0007 s29) · 0 `[ed:]` ·
0 `[nt:]`.**
**Pending TEI patches: 5** (`data/briefs/7789-PENDING-TEI-PATCHES.md`, stint 4): 35C *curam* → *curtam* (E11), 36A *quiquid* →
*quidquid* (E11), 38A *difinitio* → *diffinitio* (digitization), 42A *species. et* → *species, et* (digitization), 43D *ub* → *sub*
(E11). The English renders the patched readings.

**Printing differences in this range that change nothing** (the first printing = TEI construes; the English follows it):

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 36B | *substantia animata* (twice) | *subtantia* (twice) |
| 37B | *Et Fabius: Hic (ut opinor) ordo est.* | *Et sequitur: Hic (ut opinor) ordo est:* |
| 37B | *Tunc ego speciei quoque* (no colon) | *Tunc ego: Speciei quoque* |
| 40B | *alteri species appellentur* | *appellantur* |
| 43C | *non univoce* … *utrisque* | *utriusque* |

### Cruces, chunks 0007–0009

1. **0007 s1 *aequaliter ad genus pariliterque composita*** = "composed equally and evenly to the genus" (*ad* = "to").
2. ***perceptibilis* / *capax*.** Boethius alternates *risus et disciplinae perceptibile* and *risus et disciplinae capax* in the same
   definition (s7, s13, s25–s27, s35–s38, s47–s48). They are kept apart: *perceptibilis* = "perceptive of", *capax* = "capable of".
3. **0007 s5 *si quis ad quamlibet rem abundantem fecerit, majoremque definitionem*.** *abundantem* is read with *definitionem*: "makes
   for any thing whatever an abounding definition, and greater". *terminus* = "boundary" (stint 2, crux 10).
4. **0007 s12 *curtam*** (E11; pending patch 1). The first printing (p21, zoomed) prints *curam*, as the TEI does, which does not
   construe; the second printing (w2 p22) prints *curtam*. The English, "curtailed", follows the second printing. No marker.
5. **0007 s15 *Sola igitur relinquantur bene definiri, quaecunque …*** = "Only those things, then, are left to be defined well which …".
   *Praedicamenta* = "predicaments" (§0 ⚠).
6. **0007 s20 *quidquid*** (E11; pending patch 2). The first printing (p21, zoomed) prints *quiquid* (six letters, no *d*), as the TEI
   does; the second printing (w2 p22) prints *quidquid*. The two dicta (*quidquid est homo, risibile: quidquid est risibile, homo*)
   are kept without a verb, as printed.
7. **0007 s29 *utrum est*: `[cj: *utrum*; read *verum*, "it is true"]`.** BOTH printings print *utrum est* (p21 36B; w2 p22). The
   sentence is the first of three parallel verdicts (s32 *non omnino verum est*, s35 *vera est*), and s30 gives its reason (*Homo enim
   necessario est substantia animata sensibilis*). *utrum* is a real word in sound type, so not `[sic:]`; rendered literally ("whether
   it is"), which drops the verdict the argument turns on, so Pattern 18 glosses it.
8. **0007 s29, s32, s38: the quoted halves are kept in the order of saying** ("man is", "is man", "animal is"), since the whole
   passage is about which is said first, the thing or the definition.
9. **0007 s47 *Itaque si prius definitionem dixeris, postea rem subjeceris, vera erit, ut est: homo est animal …*.** The rule prints
   definition-first, but its own example puts the thing first, and s48 (*Sin vero converteris*, the converse) again prints
   definition-first. The sense wants *prius rem dixeris, postea definitionem* in s47. Both printings agree (p22 37A; w2 p23).
   Rendered as printed; **no marker**: the English asserts nothing false (for an equal definition both orders are true, which is the
   point of s45). Flagged for the blind read.
10. **0007 s49 *Quod Porphyrius scilicet non ignorans ait, se …*** = "Which Porphyry, plainly not ignorant of it, says: that he …".
11. **0007 s51 *Dic, inquam, quid sequitur?*** = "Tell me, I said, what follows?" s52: see the printing table.
12. **0008 p1 s3 *speciosos*** = "specious", in its old sense (good-looking), kept for the echo of *species*.
13. **0008 p2 s1 *Tunc ego speciei quoque nomen sicut generis aequivocum puta*.** *puta* is read as an imperative to Fabius:
    "consider". The first printing sets no colon after *ego* (the second printing does); the English uses the §1 formula "Then I:".
14. **0008 p2 s3 *inquit*** here introduces Porphyry, not a turn of the dialogue: "he says".
15. **0008 p2 s5 *nam si quispiam pulcher fuerit toto corpore, etiam vultu*.** The English supplies "he is" in the elliptical close: "he
    is also in the face". The Latin has no verb.
16. **0008 s10 *Quod enim ait; Et album*.** The first printing (p22 37D) sets a colon after *ait* where the TEI has a semicolon; the
    English quotes the lemma.
17. **0008 s11 is a fragment** (*Sed, quoniam … esse non possint: nihil enim …*), with no main clause for *quoniam*. Kept.
    *alterutrum* = "each of the two".
18. **0008 s12 barely construes.** *Nam si substantia generis speciei supposita, speciei vero substantia genere superposito, et ad ipsam
    praedicatio perficitur, …* is rendered word for word, including the elliptical *jure speciem* ("rightly species"). Plate p22 = TEI.
19. **0008 s14 *ad distantes species*** = "to species standing apart" (*distare*, stint 3 crux 4).
20. **0008 s16 *diffinitio*** (pending patch 3; both printings print *diffinitio*; "definition").
21. **0008 s21 *Genus ab eo aliquid in eo quod quid sit praedicatur*.** Rendered word for word: "Genus, something from it, is predicated
    in respect of what it is". Plate p22 = TEI.
22. **0008 s26 *ex superiore genere*** = "from the genus above", i.e. from the definition of genus already given.
23. **0008 s27 *Sed ego non quantum castigata permittit brevitas explicabo*** = "But I will unfold it not so far as a chastened brevity
    permits". The negation is kept on *quantum*.
24. **0008 s29 *descendentes iterum species ad aliquem quodammodo calcem offenso termino consistamus*.** *species* is the object of
    *descendentes* ("descending the species again"); *calx* is the chalk line at the end of a course: "at a certain finishing-line, as
    it were, the boundary being struck".
25. **0008 s31 is kept as printed**: *quoniam species aliquorum est continens (si … continens esset), non magis species, sed genus merito
    vocaretur*. The *quoniam* clause and the parenthesis do not quite agree; nothing is supplied.
26. **0008 s36 *superiores duae*** = "the two former".
27. **0008 s40, s45: *magis species* as a noun** = "what is more a species".
28. **0008 p3, the lemma.** *sunt quaedam magis generum et magis specierum* is genitive: "certain things of the more genera and of the
    more species". *Magis species rursus, sub qua* is singular: "More a species, again, under which".
29. **0009 s13 *corpus et in incorporeum*: `[d: in]`.** Both printings print *in incorporeum* (p23 40B, zoomed; w2 p24): the syllable
    *in* is set twice, once as a word. The English carries it ("body and [d: in] incorporeal") with the marker on the intrusive copy.
    A compositor's doubling, by the look of it.
30. **0009 s19 *et eos qui jam in partes sunt singuli*.** On our scan (p23 40C) the line ends *in partes* followed by broken type that
    cannot be read. The second printing (w2 p24) prints *in partes sunt singuli* clearly, as the TEI does, and the English renders it:
    "those who are now single ones into parts". The sense is obscure. *Virgilium* = Vergil (§1).
31. **0009 s29 *Quod autem magis species, non super differentes specie res poni*** has no governing verb (it leans on s29's *Oportet*).
    Rendered "not to be placed", kept.
32. **0009 s36 *generis quodammodo parentelam*** = "a certain parentage of genus, in a manner". **s39 *specialitatis*** =
    "specialness".
33. **0009 s41 *nunquam species, et quo superius nullum genus sit*** (pending patch 4). Both printings print a comma; the TEI's period
    falls inside the one stamp. The English follows the plate.
34. **0009 s45–s49.** *genus* stays "genus" where it means race or stock (stint 2, crux 30), since the passage contrasts it with logical
    genus. *gens* = "race", *cognatio* = "kinship", *nationes* = "nations". s48 *deduci* stands after the column mark [0043A]; the English
    word order puts the mark before "origin" ("their proper [0043A] origin"), inside the same phrase.
35. **0009 s51 *ortum quodammodo nationemque profuderunt*** = "poured forth rising and nativity, in a manner".
36. **0009 s57 *At dicat quis: Haec omnia decem genera … quodammodo substantia vel entia dici posse*.** The objector's words are an
    accusative and infinitive; the English gives them as direct speech, "can … be called". *subsistentia* = "subsisting" (§0).
37. **0009 s58 *in participii abusione*** = "into a misuse of the participle" (*ens*).
38. **0009 s62 *eademnam*: `[sic: *eademnam*]`.** Read on BOTH printings (p25 43C, zoomed at 300 dpi; w2 p26): each sets *eademnam* as
    one word with normal spacing on either side. Not a Latin word; *eadem nam* (with a postponed *nam*) or *eadem* is meant. The English
    renders the sense, "the same", with Migne's type in the marker.
39. **0009 s65 *Abundanter haec, inquit, omnia, et …*** has no verb in its first half. Kept elliptical.
40. **0009 p3 s3 *sub magis speciebus*** (E11; pending patch 5). The first printing (p25 43D, zoomed) prints *ub* at the head of the line,
    as the TEI does; the second printing (w2 p26) prints *sub*.
41. **0009 ⟦p2⟧, figure f01 (Porphyry's tree, p24; second printing w2 p25).** The English `[fig: f01 | …]` keeps the Latin caption's
    order, ids and letters a–e. Latin words are translated by the glossary: *Differentia* = Difference, *gen. subalternum* = "subaltern
    gen.", *species subalterna* = subaltern species, *generalissimum* = most general, *specialissima* = most special, *Diuisiua* =
    Divisive, *Co(n)stitutiua* = Constitutive, *Corporea / Incorporea* = Corporeal / Incorporeal, *Animatū / Inanimatum* = Animate /
    Inanimate, *Viuens* = Living, *Sensibile / Insensibile* = Sensible / Insensible, *Ratiōale / Irrationale* = Rational / Irrational,
    *Homo / Asinus / Leo* = Man / Ass / Lion. Every abbreviated, suspended or line-broken label keeps its printed Latin in parentheses
    (e.g. "Animate (Animatū)", "Constit. (Cōstitut.)", "Incorporeal (Incorpo-rea)"). **The three gothic root circles** are rendered as
    one item each, English first and the printed abbreviations in parentheses: "Individuals, some man, some ass (Indiuidua Aliqs hō
    aliqs asin)", "supposits, Socr., Plato, Brunellus (supp osita sor plato brunellus)" (*sor* = the usual short form of Socrates;
    Brunellus, the ass's proper name, kept), "singulars, this man, this ass (singularia iste homo iste asinus)". The commas there are
    the English's; the circles print none. The gothic labels were read on both printings and agree with the tsv reading (stint 1).

**Cruces (stint 4): 41.**

### Polarity read (chunks 0007–0009)

Every negation in the Latin of 0007 s1–s52, 0008 p1–p3 and 0009 p1–p3 was checked against the English. All are kept as printed.
These are the sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0007 s1 | *neque plus neque minus* | neither more nor less |
| 0007 s5 | *non erit integra*; *non solam … sed etiam* | will not be whole; not … alone, but also |
| 0007 s10–s11 | *non solum … sed etiam*; *non est plena*; *non sunt* | not only … but also; is not full; are not |
| 0007 s13–s14 | *non erit integra*; *neque … neque* | will not be whole; neither … nor |
| 0007 s15–s17 | *converti non potest*; *Semper … nunquam*; *non poterit*; *nihil aliud … nisi*; *non homo* | cannot be converted; always … never; will not be able; nothing else … than; not man |
| 0007 s21 | *non potes*; *inveniri non possunt* | cannot; cannot be found |
| 0007 s23–s27 | *non omnino verum* (twice); *homo non esse*; *non esse rationale* | not … altogether true; not be man; not be rational |
| 0007 s31–s33 | *esse non potest omnino*; *non omnino verum*; *non tamen homo* | cannot be true at all; not altogether true; yet not man |
| 0007 s37–s39 | *esse non potest*; *non omnino*; *non esse* | cannot be true at all; not altogether; not be |
| 0007 s44, s46 | *esse non potest*; *non est aliud* | cannot be true at all; there is no other thing |
| 0007 s48–s49 | *neque plus, neque minus* (twice); *non ignorans* | neither more nor less; not ignorant |
| 0008 p2 s4 | *nullus tractatus* | no treatment |
| 0008 p2 s5 | *quasi vero non perinde* | as if indeed … were not just as |
| 0008 s7–s8 | *nullo … nomine … nisi*; *non idcirco …, sed*; *neque … nisi* | by no name … unless; not for this reason …, but; neither … unless |
| 0008 s9 | *non in solis …, sed etiam*; *non solius …, sed etiam* | not in … alone, but also; not of … alone, but also |
| 0008 s11–s12 | *esse non possint*; *nihil … nisi*; *non est dubium* | cannot be; nothing … unless; there is no doubt |
| 0008 s20–s23 | *non talis*; *non dubium*; *nullus … error, quin*; *Nihil … differt*; *non … poneretur, nisi* | not such; no doubt; no error … but that; differs in nothing; would not be set … unless |
| 0008 s27–s28 | *non quantum*; *non est dubium*; *nihil sit*; *nulla ratione*; *non possumus* | not so far as; there is no doubt; there is nothing; by no reasoning; we cannot |
| 0008 s29–s32 | *non est dubium*; *species nullas*; *non magis …, sed*; *non specie differentes* | there is no doubt; no species; not more …, but; not differing in species |
| 0008 s36, s39 | *non tantum …, sed etiam*; *neque … aliquando …, nec* | not only …, but also; neither … ever …, nor |
| 0008 s42–s45 | *nunquam genus*; *nunquam conveniet*; *non tantum …, sed etiam*; *non evenit* | never genus; will never fit; not only …, but also; does not happen |
| 0008 s47, p3 | *non sunt magis species*; *nullum aliud genus*; *nulla species* | are not more species; no other genus; no species |
| 0009 s1–s6 | *inveniri non possunt*; *non potest*; *nullum*; *nihil* (twice); *non sunt*; *nunquam* (twice) | cannot be found; cannot; no; nothing; are not; never |
| 0009 s9–s10 | *non ut*; *non est dubium*; *poni non possit*; *nequaquam* | not so that; there is no doubt; cannot be set; in no way |
| 0009 s15 | *non etiam sentiendi* | not also of sensing |
| 0009 s21–s22 | *non etiam*; *nunquam*; *nullas*; *non specie, … sed numero* | not also; never; no; not in species, … but in number |
| 0009 s26–s29 | *nihil*; *inveniri non potest*; *nulla species*; *non super …, nunquam aliter* | nothing; cannot be found; no species; not … above …, never otherwise |
| 0009 s30–s34 | *nullum*; *non habet*; *non ejusdem*; *non sunt*; *nunquam* (three times) | no; has no; not of the same; are not; never |
| 0009 s39–s43 | *nunquam … immutat*; *nulla … proprietate*; *nulla unquam specie*; *nunquam* (four times); *nullum genus* | never changes; in no property; never … in any species; never; no genus |
| 0009 s49–s56 | *non fit*; *Nunquam*; *nullum aliud*; *reduci non poterunt* (twice); *nec*; *duci non possunt*; *non est dubium*; *non patiantur*; *poni non possunt*; *nec*; *Nunquam* | does not happen; never; no other; cannot be reduced; neither; cannot be led; there is no doubt; do not allow; cannot be set; neither; never |
| 0009 s60–s64 | *nunquam*; *non est dubium* (twice); *non univoce, sed aequivoce* (twice); *non poterit*; *poni non poterunt*; *Non est* | never; there is no doubt; not univocally, but equivocally; cannot; cannot be set; there is not |
| 0009 p3 | *non tamen in infinito* | yet not in an infinite one |

There are no reversals and no dropped or added negations.

## Stint 5 (chunks 0010–0012)

**Stint 5 (C6e, Opus, 2026-12-04).** Translated chunks **0010** (43D–44D, 416 words), **0011** (44D–48B, 1,275) and **0012**
(47B–51B, 1,469), collated word by word at the plate, every column in full, in 300-dpi column crops, sites zoomed:
- our scan `raw/scans/pl064/pl064.pdf` p25 (corners 43 / 44; the range begins at 43D *Hoc enim dicere vult*, below stint 4's lemma,
  and runs through col. 44), p26 (45 / 46), p27 (47 / 48), p28 (49 / 50) and p29 (corners broken in the scan, a smudged "ƒ1" / "ƀ2":
  51 / 52 rests on the text sequence and on the second printing's p30, whose corners read 51 / 52; only 51A–51B are in range, ending
  with the lemma *… constitutivasque differentias contemplabere.*; chunk 0013 begins *At vero de illis*). The map (col + 7)/2 holds.
- the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p26 (43 / 44), p27 (45 / 46), p28 (47 / 48), p29 (49 / 50)
  and p30 (51 / 52), (col + 9)/2, at every candidate site and for the layout of p27/p28.

No foot note of any layer on pp. 25–29 (stint 1's checked zero holds). No Greek in range. No figure. Every glossary rendering and
convention of §0–§1 and every stint 1–4 crux is kept; nothing above is changed. *ad* = "to", *de* = "of" (stint 3, crux 5);
*distare* = "stand apart" (stint 3, crux 4); *coercere* = "confine", *subteriores* = "the lower", *collectio/collectivus* =
"collection/collective", *habitudo* = "habitude" (stints 2–4); 7784's *disgregare* "set apart", *segregare* "segregate",
*disjungere* "disjoin", *per se / per accidens* "per se / by accident", *gemina duplexque* "twin and double".

**Apparatus fired in chunks 0010–0012: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 3** (`data/briefs/7789-PENDING-TEI-PATCHES.md`, stint 5): 45B *multitado* → *multitudo*, 45D *die* → *dic*,
49A *nationale* → *rationale* (all digitization; both printings print the patched reading). The English renders the plate.

**Printing differences in this range that change nothing** (the first printing = TEI construes; the English follows it). Rows marked
† were read at 300 dpi zoomed on both printings; the rest were read on the second printing at page scale:

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 44A | *concluduntur* | *concludentur* |
| 44A | first printing *gitur omnis* (initial dropped; TEI *Igitur*) | *Igitur omnis* |
| 44D | *ceperint* (lemma) | *cœperint* |
| 44D | *Et ego. Hoc, inquam* | *Et ego : Hoc,inquam* |
| 47C † | *quæ cum se sibi adjunxerit* | *quæ cum se ibi adjunxerit* |
| 47D † | *hesterna dissertio* | *hesterna dissertatio* |
| 48D † | *sunt quo cum ista nascuntur* | *sunt quocum ista nascuntur* |
| 49B | *alias alteratum* | *aliis alteratum* |
| 50A | *adduntur,* (first printing comma; TEI period) | *adduntur.* |
| 51A | *alio modo accepta fiunt* | *alio modo acceptæ fiunt* |

### Cruces, chunks 0010–0012

1. **⚠ THE COLUMN MARKS RUN BACKWARDS AT 0011/0012 (48A, 48B, then 47, 47B, 47C …): Migne's page is set in two tiers. Not a TEI
   fault; no patch.** Read on BOTH printings (p27 = 47/48; w2 p28 = 47/48, a different setting with the same layout):
   - The END of the first dialogue runs across the TOP of the page in two short columns: col. 47 (top) = 47A–47B (*subalternis, et
     de magis specie … Hæc autem quorum pro-*), then col. 48 (top) = 48A–48B (*-prietas in aliis non convenit … quod est reliquum
     transferamus.*).
   - A full-width rule follows, then the head *DIALOGUS SECUNDUS.* centred across both columns, then the second dialogue in the
     LOWER tier: col. 47 (bottom), under the subhead *DE DIFFERENTIA.*, = 47B–47D (*Multa tam nobis … alterius ex-*), then col. 48
     (bottom) = 48B–48D (*-positionis principium … Harum ergo com-*).
   - The band letters in the gutter serve both columns: A at the top line, B in the upper tier at *aliquando conveniet* / *species
     illa non est*, C and D in the lower tier. So the lower tier begins in band B of each column, and the TEI's marks are right:
     47A, 47B, 48A, 48B in the first dialogue; 47B, 47C, 47D, 48B, 48C, 48D in the second. There is no 48A in the second dialogue
     because its col. 48 begins below B.
   - The reading order is 47-top → 48-top → 47-bottom → 48-bottom, so citations 47B and 48B each name two passages, one per tier.
     For the orchestrator / builder: a column-anchor continuity check will see 48B → 47 → 47B → … → 47D → 48B; that is the plate.
   - The bare `[0047]` (0012 p1) and the `[0047B]` (0012 p2) are the TEI's marks at the head and subhead; each is its own stamp, and
     the English carries each as its own stamp under the translated heads (*THE SECOND DIALOGUE.*, *ON DIFFERENCE.*).
2. **0010 s9 *ut ponat sub substantia, corpus sub corpore, animatum corpus sub animato corpore, animal …*.** The plate (p25) and the
   TEI set the commas after each *sub X* phrase's noun, which would read "under substance, body under body". The sense is the chain
   "under substance, body; under body, animate body …", and the English punctuates for it. *informabitur* = "will be informed".
3. **0010 s12 *animal rhetoricorum*** = "animal of rhetoricians" (genitive plural of *rhetoricus*, as printed on both printings),
   the example of a non-specific difference. *rhetor* = "rhetor".
4. **0010 p2, the lemma *ceperint*** (= *coeperint*; second printing *cœperint*): "have begun". *rationem ad percipiendum* = "a reason
   for perceiving" (*ratio* = reason here, not the defining account).
5. **0011 s1 *Et ego.*** The first printing sets a period (= TEI), the second a colon. The English uses the §1 formula "And I:", as
   stint 4 did at 0008 p2 s1.
6. **0011 s2** is rendered as printed: *Hoc … est quod cum artes … in individua venerint, id est, … sese dispertiunt* ("This … is
   what happens when … have come …, that is, they part themselves out …"); "happens" is supplied once for *est quod*.
7. **0011 s10–s15 *adunativus / adunare / adunatio*** = "unitive / unite / union". *multiplicativus* = "multiplicative",
   *progenitivus* = "progenitive", *dispertire* = "part out".
8. **0011 s11 *Species vero divisae generis quodammodo et multiplicativae*.** Both printings print *divisæ* (p26 45B; w2 p27), where
   the parallel with *collectivum … adunativum* (s10) wants *divisivae* ("divisive"). *divisae* is a real word in sound type, so no
   marker; rendered as printed, "divided, in a manner, of the genus". Flagged for the blind read.
9. **0011 s14 *multitudo*** (pending patch 1). The English renders the plate: "the multitude is to be taken".
10. **0011 s24 *major ab homine*** = "greater than man" (*ab* with the comparative). *torquentur* = "are turned".
    *Praedicamenta* = "predicaments" (§0 ⚠), though here the word is near "predications".
11. **0011 s25 *quantum convenit animal partem esse super hominem*** = "so far as it fits that animal is a part above man".
    Rendered literally.
12. **0011 s26 *dic*** (pending patch 2). *dic hoc esse animal quod hominem* = "say that this is animal which is man".
13. **0011 s28 *Nam si dicas animal, hoc est, quod homo in illa parte in qua equus est non erit homo*.** The plate (p26 46A) and w2
    set the commas so. Read as "if you say 'animal, this is that which man is': in that part in which horse is, it will not be man";
    the English adds a colon for that reading and supplies "is" once. Nothing else is supplied.
14. **0011 s39 *substantia habet sibi vicinum ad subteriora genus, ad se vero speciem, quod est corpus*** = "substance has neighbouring
    it a genus to the lower things, but to itself a species, which is body": body is genus to the lower, species to substance.
15. **0011 s47** is one long period, kept in the Latin order ("the genus too of that genus which could be predicated to that to which
    the species was predicated, that too can also be predicated of that of which …").
16. **0011 s49 *species de individuo praedicatur ut magis*** = "species is predicated of the individual as 'more'" (sc. more a
    species); the first printing sets *mag s* with a dropped i, the second *magis*. Nothing is supplied.
17. **0011 s52 *quae sunt idem rationale, mortale, risibile*.** *idem* is taken adverbially, "likewise".
18. **0011 s59 *Namque genus et unum est, et plures species unius rei, id est, unius generis species pars est*.** Barely construes;
    rendered word for word. Plate p27 = TEI.
19. **0012 p3 s1 *rationem repertam proloquendi conferret*** = "conferred the speaking of it out, reason having been found" (the
    genitive gerund has no head noun). *aeterni generis* = "of an eternal genus" (*genus* stays "genus": stint 2, crux 30).
    *coelestium virtutum* (s4) = "the heavenly virtues".
20. **0012 p3 s6 *vel qua ipse est cupiditate discendi audiendique studio*** = "or by the desire of learning that is in him, by zeal for
    hearing"; *postquam consalutatus* (no *est*) = "after being greeted". *alterius noctis* = "of the second night".
21. **0012 p3 s7 *dissertio*** = "discourse" (second printing *dissertatio*; table). *de sequenti differentia* = "on the difference
    following", i.e. the next predicable.
22. **0012 p5 s5 *Etenim propria uniuscujusque singuli hominis sunt quo cum ista nascuntur*.** Read with the second printing's
    *quocum* (the same letters): "For these are proper to each single man, with whom they are born".
23. **0012 p5 s9–s15 *alterum facere / alteratum facere*** = "make other / make altered"; *alterum facientes* = "making other",
    *alterantes* = "altering", *alteritas* = "otherness", *integre* = "wholly", *discrepantia* = "discrepancy", *distantia* =
    "distance", *perfectrices* = "perfecters".
24. **0012 p5 s11 *veniens rationale*** (pending patch 3) = "rational, coming, set apart the species".
25. **0012 p5 s18 *sed constitutas jam et effectas magis propriis suis qualitatibus ipsae discriminant*.** No comma on either printing.
    *magis propriis* is read with *constitutas … effectas* ("constituted and effected by the more proper"), and *suis qualitatibus*
    as the means of *discriminant* ("by their own qualities"). "By their own more proper qualities" is the other construal; it would
    give the non-specific differences "more proper" qualities, which s9–s15 deny them.
26. **0012 p6, the lemma *Repetenti nunc a superioribus dicendum est*** = "To one repeating now from the above, it must be said".
27. **0012 p7 s3 *ut caecitas oculorum*.** Both printings print *cæcitas* (p28 49D; w2 p29), "blindness of the eyes", as an example of a
    PROPER, INSEPARABLE difference, beside *caesiis oculis* "grey eyes" at 48D (s4). The sense wants *caesitas* ("greyness of the
    eyes"). *caecitas* is a real word in sound type and recurs at 51C (TEI line 2674, chunk 0013), so no marker; rendered as
    printed. Flagged for the blind read and for the stint that translates 0013.
28. **0012 p7 s8 *nunquam tamen illam superiorem formam naturamque commutant*.** Said of proper AND more proper together, though s9
    gives the more proper "always other". Rendered as printed; the plate (p28 50A) = TEI.
29. **0012 p7 s11–s15 *intentio / remissio*** = "intension / remission"; *cumulis intentionis* = "by accumulations of intension".
    s12 *deductioribus … capillis* = "with more drawn-out hair"; *flavioribus* "with yellower" (s3 *flava caesaries* "yellow hair").
30. **0012 p7 s15 *Nam si genus plus minusve esse possit genus, possunt etiam differentiae …*** is rendered with the indicative kept
    ("differences too can"); the conditional is counterfactual in sense (s16).
31. **0012 p7 s21 *speculamur*** = "we speculate on" (glossary *speculatio*). **s25 *de superioribus*** = "of the above".
32. **0012 p7 s29–s30.** s29 *Si subalternorum generum sit, specierum constitutio* supplies "it is" twice. s30 is an anacoluthon: the
    *Si enim genus dividamus …* clause runs into the list of differences and never reaches a main verb; s31 resumes. *summa* = "the
    summit" (cf. 0009 s34).
33. **0012 p7 s31 *Hae igitur differentiae eaedem species sunt*** = "These differences, then, are the same species", as printed.
34. **0012 p7 s33–s34 *aspicere / respicere*** are kept apart: *aspicere* = "regard", *respicere* = "look at".
35. **0012 p7 s37 and p9 s2 *generis divisibiles*** = "divisible of genus", glossed by Boethius as *genera dividentes* "dividing
    genera". The sense is "divisive"; the print is kept.
36. **0012 p10, the lemma *ad subjectum hominem*** = "to the subject, man" (*subjectum* = "subject", stint 3, crux 11).

**Cruces (stint 5): 36.**

### Polarity read (chunks 0010–0012)

Every negation in the Latin of 0010 s1–p2, 0011 s1–s62 and 0012 p1–p10 was checked against the English. All are kept as printed.
These are the sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0010 s1 | *non solum … sed plures, non tamen infinitae* | not only … but more, yet not infinite |
| 0010 s2–s3 | *nulla unquam … scientia*; *nullo scientiae termino* | never … by any knowledge; by no boundary of knowledge |
| 0010 s13 | *non specifica*; *non perficit, sed* | not a specific; does not complete, but |
| 0010 s15–s16 | *nec … aliqua scientia*; *non solum …, sed etiam* | nor … any knowledge; not only …, but also |
| 0010 s19 | *nullus unquam … finis* | never any end |
| 0010 p2 | *omnino non possunt* | cannot at all |
| 0011 s2 | *non neglexit* | did not neglect |
| 0011 s8 | *non est dubium* | there is no doubt |
| 0011 s15 | *non discrepant* | do not disagree |
| 0011 s21 | *non est singulum …; non per se ipsum magis …, quam* | is not single …; does not through itself … more than |
| 0011 s23 | *non est dubium* | there is no doubt |
| 0011 s24 | *minus … de majore non dicitur* | the less is not said of the greater |
| 0011 s27–s28 | *non convenit*; *non erit homo*; *non convertuntur* | does not fit; will not be man; are not converted |
| 0011 s31–s32 | *non praedicantur*; *non est dubium*; *neque … neque*; *nulli alii*; *nulla alia* | are not predicated; there is no doubt; neither … nor; to no other; no other |
| 0011 s39 | *non est dubium* | there is no doubt |
| 0011 s44 | *non solum …, sed etiam* | not only …, but also |
| 0011 s47–s48 | *non est dubium*; *non erit absurdum*; *non erit inconveniens*; *non inconvenienter* | there is no doubt; will not be absurd; will not be unfitting; not unfittingly |
| 0011 s49–s50 | *de nullis aliis, nisi*; *de nullo alio … nisi*; *in nullis aliis*; *de nullis aliis* | of no others except; of no other except; into no others; of no others |
| 0011 s51 | *neque … neque … neque* | neither … nor … nor |
| 0011 s55 | *non convenit, nisi*; *praedicari non possunt* | does not fit, except; cannot be predicated |
| 0011 s56 | *nunquam est pars*; *nunquam est totum* | is never a part; never a whole |
| 0011 s58, s60 | *non est partis, sed*; *non est unius …, non est partis …, sed* | not of a part, but; not the whole of one …, not of a part …, but |
| 0012 p3 s1 | *non corporis sensibus …, sed*; *non discesserit* | not by the senses of the body, but; has not departed |
| 0012 p3 s3–s4 | *nihil … remanet*; *non ea re …, sed*; *nihil distare* | nothing … remains; not in that …, but; in nothing stand apart |
| 0012 p3 s7 | *non invitus*; *nec … quidquam melius* | not unwillingly; nothing better |
| 0012 p3 s10 | *Non … immerito* | Not undeservedly |
| 0012 p5 s9 | *non permutant, sed*; *non integrum*; *non integre*; *non vocantur …, sed*; *non integre* | do not change, but; not … wholly; not … wholly; are not called …, but; not wholly |
| 0012 p5 s14 | *non est dubium* | there is no doubt |
| 0012 p5 s15 | *nihil aliud …, nisi* | nothing else than |
| 0012 p5 s17–s18 | *nihil ad substantiam, sed*; *Nihil … praeter*; *non constituunt …, sed* | nothing toward substance, but; nothing … besides; do not constitute …, but |
| 0012 p7 s3 | *non possunt unquam* | can never |
| 0012 p7 s8 | *nunquam tamen … commutant* | yet they never change |
| 0012 p7 s11 | *nec … augent, nec … decrescunt* | neither increase … nor decrease |
| 0012 p7 s13 | *neque plus, neque minus* | neither more nor less |
| 0012 p7 s16–s18 | *non est plus …, neque … plus*; *non capiunt*; *non est dubium*; *nulli neque plus neque minus* | is not more …, nor more; do not take; there is no doubt; none either more or less |
| 0012 p7 s18 (50C), s20 | *nulli neque plus neque minus, sed*; *non capiunt* | to none either more or less, but; do not take |

There are no reversals and no dropped or added negations.

## Stint 6 (chunks 0013–0015)

**Stint 6 (C6f, Opus, 2026-12-04).** Translated chunks **0013** (51B–54D, 1,532 words), **0014** (55A–55C, 355) and **0015**
(55C–58D, 1,405), collated word by word at the plate, every column in full, in 300-dpi column crops, sites zoomed to 600 dpi:
- our scan `raw/scans/pl064/pl064.pdf` p29 (corners broken in the scan, a smudged "ƒ1" / "ß2": 51 / 52 by the text sequence and by
  the second printing's p30, whose corners read 51 / 52; the range begins at 51B *At vero de illis*, below stint 5's lemma), p30
  (53 / 54), p31 (55 / 56) and p32 (57 / 58; the range ends at 58D with the lemma *… non quibus species informantur.*; chunk 0016
  begins *Hoc autem est*). The map (col + 7)/2 holds.
- the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p30 (51 / 52), p31 (53 / 54), p32 (55 / 56) and p33
  (57 / 58), (col + 9)/2, corners read on each; read at every candidate site (51C, 51D, 52B, 53B–C, 58B–C).

No foot note of any layer on pp. 29–32 (stint 1's checked zero holds). Greek in range: ἐνέργειαν (52B), ἄλογον and ἀνάλογον (53B–C),
each = TEI on both printings. No figure. Every glossary rendering and convention of §0–§1 and every stint 1–5 crux is kept; nothing
above is changed. *ad* = "to", *de* = "of" in predication (stint 3, crux 5); *distare* = "stand apart"; *discrepare* = "disagree";
*abundare* = "abound over" (stint 3, crux 19); *actus / potestas* = "act / potency" (§0); *communio / communitas* = "communion /
community" (§0); *in eo quod quale (sit)* = "in respect of of-what-quality (it is)" (stint 3, crux 6); *specie distantes* =
"differing in species"; *candidus* = "fair"; *hinnibile* = "hinnible"; *abusus est* = "misused" (cf. 0009 s58 *abusio*).

**Apparatus fired in chunks 0013–0015: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` (0013 s58, one pair) · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 1** (`data/briefs/7789-PENDING-TEI-PATCHES.md`, stint 6): 58C *de aeque* → *de aequo* (E11). The English
renders the patched reading.

**Printing differences in this range that change nothing** (the first printing = TEI construes; the English follows it):

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 51C | *Hæc differentia animata atque sensibilis sociata substantiæ* | *socia a substantiæ* |
| 51C | *substantia, et sint ejus differentiæ divisibiles* | *substantia,ut sint* |
| 51C | *id est de communibus: Separabile* (first printing a colon or semicolon; TEI period) | *communibus.Separabile* |
| 51D | *non enim haberet differentias species* | *habere* |
| 53B | *comparatio materiæ et figuræ* | *materiæ est figuræ* |
| 53C | *tollendum est irrationalis* (after *forma irrationalis est*) | *tollendum est irrationale* |
| 53C | *Jam omne genus simile materiæ est* | *Jam omnes genus* |
| 58B | *demonstrationem igitur communionum* | *communionem* |
| 58B | *de natatili, id est de pisce* | *de natali* |

### Cruces, chunks 0013–0015

1. **0013 s1 *de illis aliis inseparabilibus … cadunt*.** *cadere de* = "fall from"; the *de* = "of" convention governs predication
   only.
2. **0013 s2 *caecitas oculorum* (51C), the site stint 5 flagged (stint 5, crux 27).** Both printings print *cæcitas* (p29 51C, the
   line *rabile namque est accidens, cæcitas oculorum, et*; w2 p30). Here it is an example of an inseparable ACCIDENT (falling from the
   proper differences), beside *nasi curvitas*. "Blindness of the eyes" fits less badly here than at 49D, but Porphyry's example is
   the grey-eyed (*caesitas*, cf. *caesiis oculis* 48D). Real word, sound type, both printings: rendered "blindness of the eyes", no
   marker, as stint 5. Flagged again for the blind read, which should rule on both sites together.
3. **0013 s5 and s6, Porphyry quoted in roman.** *Sic igitur composita sit super omnia substantia …* and *Haec differentia animata …*
   are roman on the plate (p29 51C) and in the TEI, so roman in the English (stint 2, crux 39). *contrarias differentias in species
   monstrat* is kept literally, "shows the contrary differences into species" (i.e. dividing genus into species).
4. **0013 s7 *varias virtutes formasque sortitae sunt*** = "they have been allotted various powers and forms" (*virtus* = "power"
   here, as *vires* "powers" at 0012 p3 s10; "virtues" at 0012 p3 s4 is the heavenly virtues).
5. **0013 s9 *Caeterae vero inseparabiles per accidens, inutiles*** has no verb in its first half; kept elliptical ("But the rest,
   inseparable by accident, useless;"). Plate p29 = TEI (the plate capitalises *Inutiles* after the comma).
6. **0013 s21 ἐνέργειαν.** Printed in the accusative after *vocant* (p29 52B; w2 p30, ἐνέργειαν clean). The English gives the
   nominative ἐνέργεια, the name of the term (§1 Greek rule; §0 glossary row).
7. **0013 s23 *castigatius*** = "in a more chastened way" (cf. stint 4, crux 23, *castigata brevitas*). **s24 *Tantum interest actus
   a potestate, quantum …*** = "There is as much between act and potency as between …"; *interest* is not *differre* or *distare*,
   so neither "differ" nor "stand apart" is used.
8. **0013 s44–s61 *materia, forma, figura, fictor, fictio, effingere, fingere*** = "matter, form, figure, fashioner, fashioning, to
   fashion, to fashion"; *aes* = "bronze"; *proportio / proportionaliter / proportionale* = "proportion / proportionally /
   proportional"; *sibi proportionaliter sunt* = "stand proportionally to one another" (s52, s56). s51 *cujuscunque illius species
   statuae fit* = "the species of a statue of whomever it may be comes about".
9. **0013 s58 ἄλογον / ἀνάλογον: two `[cj:]`, a transposition (E13).** The TEI, the first printing (p30 53B–C, read at 600 dpi:
   *Porphyrius ἄλογον dixit, id est proportio-|nale, ille sic accepit quasi ἀνάλογον diceret, id est irrationaliter*) and the second
   printing (w2 p31, same words) all set the two Greek words the wrong way round. The author's own text settles it: each word's gloss
   is the other's (*ἄλογον … id est proportionale*, *ἀνάλογον … id est irrationaliter*), and s59–s60 say that Victorinus's version has
   *irrationalis / irrationale*, which must be struck out and *proportionale* put, i.e. Victorinus read ἄλογον where Porphyry wrote
   ἀνάλογον. Both Greek words are real and the type is sound, so not `[sic:]`; rendered faithfully, the English would state that
   ἄλογον means "proportional". The printed Greek stays and each word carries its gloss: `ἄλογον [cj: *ἄλογον*; read *ἀνάλογον*,
   "proportional"]` and `ἀνάλογον [cj: *ἀνάλογον*; read *ἄλογον*, "irrational"]`. No TEI patch (it is Migne's text).
10. **0013 s59–s60, Victorinus quoted in roman.** The plate (p30 53C) sets the quoted Victorinus (*Omnes namque res ex forma et
    materia consistunt …*, *Jam omne genus simile materiae est, et consistit irrationale*) in roman, so roman in the English; the
    words struck and put (*irrationalis*, *irrationale*, *proportionale*) are given in quotation marks in the English only. s59 *tollendum
    est irrationalis* keeps the nominative of the quoted phrase (first printing = TEI; the second printing has *irrationale*: table).
11. **0013 s63 *dividunt atque discernunt*** (plural) has *rationale vel irrationale* as its subject; rendered "they divide and
    discern". The mark [0053D] follows "genus", as in the Latin (*sub eodem genere [0053D] sit*).
12. **0013 p2, the lemma *quia per seipsum genus est*** = "because through itself it is genus". It breaks off at *genus est* without a
    stop (plate p30 53D = TEI). In p3 s1 the two phrases Boethius exchanges are put in quotation marks in the English.
13. **0013 p3 s6 *quae ad substantiam prosint, et quae ad id quod est et quaecunque speciei possunt esse aliquae partes quae hujusmodi
    est*** is rendered as printed, "which are of profit to substance, and which to that which is, and whichever can be some parts of the
    species, which is of this kind:". The singular *quae … est* has no clear antecedent. Plate p30 54A–B = TEI.
14. **0013 p3 s8 and s17 *ad aliquid esse*** is NOT the category *ad aliquid* (§0 "relation"): it is *ad* + *aliquid esse*, "toward
    being something" (s17 "of profit toward being something"; s8 "of profit to that species …, toward its being something").
15. **0013 p3 s11 *specificae differentiae dici non habent*** = "cannot be called specific differences" (*habere* + infinitive).
    *quamvis sola hoc una species habeat* = "although one species alone has this".
16. **0013 p3 s12 *animal navigabile*** = "a navigable animal", kept beside "risible" and "hinnible", though here the *-bilis* is
    active (able to sail), as Boethius's gloss *nullum possit animal navigare* (s14) shows.
17. **0013 p3 s20 *Tunc Fabius, ut arbitror, consequens est.*** The plate (p30 54D) sets a comma after *Fabius*, as at 22B (stint 2,
    crux 29); the English uses the §1 formula "Then Fabius:". There is no *inquit*.
18. **0014 p2 s1 *Et ego:*** = "And I:" (§1). The plate (p30 54D) sets the colon. *geometer* = "geometer".
19. **0014 p2 s4 *quae est omnibus, etiamsi non soli*** = "which belongs to all, even if not to it alone" (*soli*: to that species
    alone).
20. **0014 p2 s7–s9 *pubescere / canescere*** = "to become pubescent / to grow grey". s9 *nisi forte aliquid accidat [0055B] novi*:
    the English puts the mark where the Latin does, between the verb and its genitive ("there befalls [0055B] something new").
21. **0014 p2 s12 *Nunquam enim tempus fuit, ut quicunque ridere non possit*** = "there never was a time such that anyone whatever
    could not laugh" (both negations kept).
22. **0014 p2 s16 *speciebus suis converti*** = "be converted with their species"; s24 *ad suam speciem converti* = "be converted to
    its species".
23. **0014 p2 s23 *magis proprium equi*** = "more a property of horse", on the pattern of *magis genus* "more a genus" (§0).
24. **0015 p1 and p2 s6, the definition *sine ejus in quo est interitu*** = "without the perishing of that in which it is";
    *interitus* = "perishing" so as to keep the family of *interire* "perish" (0015 p12 s22–s23). The definition re-quoted in p2 s6 is
    roman on the plate (p31 55D–56A) and in the English.
25. **0015 p2 s1 *constare*** = "stand" (as 0002 s92, "it stood"). **s3 *corvus*** = "raven", *cygnus* = "swan", *Aethiops* =
    "Ethiopian" (as 0005 s63).
26. **0015 p2 s12 *At vero hominis, id est Aethiopis, … erit ejus species candida*** keeps the hanging genitive: "But of the man, that
    is, of the Ethiopian, … his species will be fair".
27. **0015 p3, the lemma *subintelligi*** = "be understood beneath". *sine interitu suo in quo color fuit* = "without the perishing of
    itself, in which the colour was".
28. **0015 p5, the lemma *Accidens est quod contingit alicui, et inesse et non inesse*** = "Accident is what happens to something,
    both to be in and not to be in". **p6 s2 *Erga ea quae contingunt*** = "As regards those things which happen". **p7** is an
    accusative and infinitive (*Accidens esse illud, quod …*), rendered "That accident is that which …".
29. **0015 p8 s2 *nunc exsequitur illa quae inter haec omnia communia sunt, et quae differentia*.** *differentia* is read as the
    neuter plural of the participle *differens*, parallel to *communia*: "those things which are common among all these, and which are
    differing". *quae proposuit, id est genere, specie, … tractare* (ablatives with *tractare*) = "which he proposed, that is, to treat
    of genus, species, …".
30. **0015 p9, p11, p13, the subheads** (small caps on the plate, p31 56D, p32 57B and 58B): *DE COMMUNIBUS …* = "ON THE COMMON
    FEATURES OF …" and *DE PROPRIIS GENERIS ET DIFFERENTIAE* = "ON THE PROPERTIES OF GENUS AND DIFFERENCE" (§0, §1).
31. **0015 p10 s1 *Et primo omnium simul inter se communiones explicat, post etiam singulorum*** = "And first he unfolds the communions
    of all together among themselves, afterwards also of the single ones" (*omnium* read with *communiones*, against "first of all").
32. **0015 p10 s4 and s12 *de solis tantum individuis*** = "of individuals alone, only", both words kept. s6 *animalia praedicantur*
    (plural) = "is predicated animals", as printed.
33. **0015 p10 s15 *ut dicat, quoniam Cicero sedet*** = "so as to say that Cicero sits" (*quoniam* = "that", as elsewhere in this
    work after verbs of saying); s16 *Cicero autem homo est, homo sedet* completes the inference and is kept as printed.
34. **0015 p12 s7 *Genus enim, id est animal rationale atque irrationale, continet …*** is punctuated as printed (no comma after
    *animal*) and rendered "For genus, that is, animal, rational and irrational, contains …", the English comma marking the apposition.
35. **0015 p12 s10–s20.** *si quid … ita praedicatur, ut ejus genus sit* = "if anything is so predicated … as to be its genus"; s14
    *de illis quae sunt specie individuis* = "of those which are, in species, individuals"; s17 *ratione uti* = "to use reason";
    *cognata differentia* = "a kindred difference"; s17's mark [0058A] stands after "difference", the Latin's *differentia [0058A]
    praedicatur*, the English verb having moved forward. s20 *de genere speciei* = "of the genus of a species".
36. **0015 p12 s21–s23 *interimere / interire*** = "destroy / perish". s22 *homo atque equus continuo periturus est* (singular) is
    rendered "man and horse are at once to perish"; the mark [0058B] follows "has perished" (Latin *interierit [0058B] animal*).
37. **0015 p14 s1 *proprietas eorum differentiasque designat*.** Both printings print *proprietas* (p32 58B; w2 p33), a nominative in
    the object's place beside *differentiasque*. A real word in sound type, and the English ("their property and differences")
    asserts nothing false: no marker (cf. stint 2, crux 8, *utilitate*).
38. **0015 p14 s3–s5 *quadrupes, bipes, reptile, natatile*** = "quadruped, biped, creeping, swimming". s5 *unde genus aequaliter
    praedicatur, appellari non potest* = "of which genus is equally predicated, it cannot be called" (*unde* = "of which").
39. **0015 p14 s6 *de aequo*** (E11; pending patch 1). The TEI reads *de aeque*, which does not construe. The first printing (p32
    58C, 600 dpi) sets *æqu* with a filled last letter that reads as an e; the second printing (w2 p33) prints *de æquo* clean, the
    æ-spelling of *equo*. The English, "of horse", follows the second printing. No marker. **s6, s10 *Plus … a speciebus*, *Ab …
    accidentibus … magis*** = "more than species", "beyond accidents … more" (*a/ab* with the comparative, as 0011 s24).
40. **0015 p14 s11 *de solis tantum illis quibus inseparabiliter continetur, vel quibus separabiliter*** has no verb; kept elliptical,
    "But accident only of those alone by which it is contained inseparably, or by which separably".
41. **0015 p15, the lemma *Sed nunc illas differentias accipiamus …*** stands as printed (italic, p32 58D = TEI) and ends the range.

**Cruces (stint 6): 41.**

### Polarity read (chunks 0013–0015)

Every negation in the Latin of 0013 p1–p3, 0014 p1–p2 and 0015 p1–p15 was checked against the English. All are kept as printed.
These are the sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0013 s12–s13 | *an minime*; *an non habeat* | or not at all; or does not have them |
| 0013 s14–s16 | *neque … neque*; *non habebunt*; *non habebit*; *non enim haberet …, nisi* | neither … nor; will not have; will not have; would not have … unless |
| 0013 s17 | *neque … prius …, neque …, sed* | neither … prior nor …, but |
| 0013 s19 | *non est dubium*; *quod fieri nequit* | there is no doubt; which cannot be done |
| 0013 s21–s22 | *non habet*; *non vacat* | does not have; is not empty |
| 0013 s24–s25 | *non tamen rideat*; *non etiam agit* | yet does not laugh; does not also do it |
| 0013 s28–s29 | *nihil aliud*; *non ipsum agit, neque …, sed* | nothing else; does not itself do, nor …, but |
| 0013 s32 | *non solum …, sed etiam* | not only …, but also |
| 0013 s36, s38 | *non in eo quod quid sit, sed*; *non absurde* | not in respect of what it is, but; not absurdly |
| 0013 p3 s3 | *nullus … error* | no error |
| 0013 p3 s6 | *non simpliciter, sed* | not simply, but |
| 0013 p3 s7 | *neque … sine …, neque … sine* | neither … without …, nor … without |
| 0013 p3 s10 | *non est dubium quin* | there is no doubt that |
| 0013 p3 s11 | *non prosunt …, neque …; dici non habent* | are not of profit …, nor …; cannot be called |
| 0013 p3 s13–s14 | *non vertitur*; *Neque … subsistit*; *nullum aliud*; *nullum … animal* | does not turn; neither does … subsist; no other; no animal |
| 0013 p3 s16, s18 | *non prosunt, sed*; *non ponimus*; *non prosunt*; *non ponamus* | are not of profit, but; we do not set down; are not of profit; let us not set down |
| 0014 p1, p2 s1–s4 | *etiamsi non omnibus*; *non tamen omnibus*; *Neque … omnes*; *etiamsi non soli* | even if not all; yet not all; neither are all; even if not to it alone |
| 0014 p2 s6 | *non soli …, sed etiam* | not … alone, but … too |
| 0014 p2 s8–s9 | *nulli alii … nisi*; *Neque … nisi* | to no other … except; no one … unless |
| 0014 p2 s12–s14 | *Nunquam … non possit*; *non actu*; *etsi non rideat* | never … could not; not in act; even if … does not laugh |
| 0014 p2 s20–s22 | *converti non possunt*; *non semper*; *non econtra* | cannot be converted; not always; not conversely |
| 0015 p2 s1 | *non laesa est* | was not harmed |
| 0015 p2 s3, s5–s7 | *separari non possunt*; *convenire non posse*; *non est … vera*; *auferri non possunt* | cannot be separated; unable to fit; is not true; cannot be taken away |
| 0015 p2 s8–s10 | *non actu*; *non veritate*; *Non quia …, sed*; *nunquam deserit* | not in act; not in truth; not because …, but; never deserts |
| 0015 p2 s13 | *non ideo …, sed*; *non periret* | not because …, but; would not perish |
| 0015 p4 s1, p5 | *Nihil … impedit*; *et non inesse* | nothing hinders; and not to be in |
| 0015 p6 s1–s4 | *non vertitur*; *non in substantia …, sed*; *non accipiuntur*; *nunquam non essent*; *si non essent, nunquam*; *nunquam … poterit*; *non est* | does not turn; not implanted in substance, but; are not taken; would never not be; if they were not, … never; will never be able; is not |
| 0015 p7, p8 s1 | *neque … neque … neque … neque*; *aliquid non fuerit* | neither … nor … nor … nor; has not been some one |
| 0015 p12 s8 | *non continet, sed tantum* | does not contain, but only |
| 0015 p12 s23 | *nihil eorum erit* | there will be nothing of them |
| 0015 p14 s1 | *non solum …, sed etiam* | not only …, but also |
| 0015 p14 s5–s6 | *appellari non potest*; *non praedicatur* | cannot be called; is not predicated |
| 0015 p14 s10 | *non solum …, sed etiam*; *non albis* | not only …, but also; not-white |
| 0015 p15 | *non quibus* | not those by which |

There are no reversals and no dropped or added negations.

## Stint 7 (chunks 0016–0017)

**Stint 7 (C6g, Opus, 2026-12-04).** Translated chunks **0016** (58D–62B, 1,540 words) and **0017** (62C–66B, 1,557, with figure
f02), collated word by word at the plate, every column in full, in 300-dpi column crops, sites zoomed:
- our scan `raw/scans/pl064/pl064.pdf` p32 (corners 57 / 58; only the last two lines of 58D, *Hoc autem est : Quoniam duas diximus
  differen-|tiarum esse formas, ut aliæ sunt divisibiles, aliæ*, below stint 6's lemma), p33 (59 / 60), p34 (61 / 62), p35 (63 / 64;
  f02 in col. 64 between C and D) and p36 (65 / 66; col. 65 whole and col. 66 down to the subhead *DE COMMUNIBUS DIFFERENTIÆ ET
  PROPRII.* at 66B; chunk 0018 begins *Differentia et proprium*). The map (col + 7)/2 holds.
- the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p34 (59 / 60), p35 (61 / 62), p36 (63 / 64) and p37 (65 / 66),
  (col + 9)/2, corners read on each; zoomed at 60D, 61B, 61D, 63C (two sites).

No foot note of any layer on pp. 32–36 (stint 1's checked zero holds). No Greek in range. One figure, f02. Every glossary rendering
and convention of §0–§1 and every stint 1–6 crux is kept; nothing above is changed. *ad* = "to", *de* = "of" in predication (stint 3,
crux 5); *distare* = "stand apart", *distantia* = "distance", *discrepare* = "disagree"; *interimere / interire* = "destroy / perish";
*abundare* = "abound over", *superesse* = "be over and above"; *communio / communitas* = "communion / community"; *magis genus /
magis species* = "more a genus / more a species" (plural "more species"); *in eo quod quale sit* = "in respect of of-what-quality it
is"; *natatile* = "swimming"; *candidus* = "fair"; *hinnibile* = "hinnible"; *supersedere* = "forbear"; *subheads* as §1.

**Apparatus fired in chunks 0016–0017: 1 `[sic:]` (0016 p11) · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (0017 p5 s5) · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 2** (`data/briefs/7789-PENDING-TEI-PATCHES.md`, stint 7): 60D *nor* → *non* (E11), 63C *Hunc accedit* → *Huc
accedit* (digitization). The English renders the patched readings.

**Printing differences in this range that change nothing** (the TEI construes; the English follows it). Rows marked † were read
zoomed on both printings; the rest on the second printing at page scale:

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 61B † | first printing *Omne qnod* (a turned u; TEI *quod*) | *Omne quod* |
| 64B † | *differt a genere* followed by a raised broken mark, TEI no stop, *proprio* | *differt o genere, proprio* |
| 65B | *videamus* | *viedamus* |
| 65B | *species a proprio differret* | *differet* |
| 66B | *transactis ad differentiæ et propria* | *transactis ab differentiæ* |

### Cruces, chunks 0016–0017

1. **0016 s1–s3, *divisibiles / constitutivae*** = "divisible / constitutive" (stint 5, crux 35, keeps *divisibilis* "divisible").
   s1 is the subordinate *Quoniam* clause with no main verb (the definitions follow in s2–s3); kept as printed. s2 *sub eodem filo
   positae* = "set under the same thread". s3 *quae genus dividunt, non speciem informant* is rendered with the asyndeton kept.
2. **0016 s5 *in differentiarum integro loco*** = "in the whole place of differences" (*integer* = "whole", as 0006 s7).
3. **0016 s6–s7 *rationale mortalis genus est … mortale hominis genus est*.** As printed (p33 59A = TEI): along the constitutive
   chain each difference is called the "genus" of the next. Rendered literally.
4. **0016 s9.** The mark [0059B] stands after *immortalis* in the Latin; the English keeps it after "of immortal".
5. **0016 s10 *quantum ad genus est speciemque*** = "so far as regards genus and species".
6. **0016 s11 *Est etiam generis differentia*** = "There is also a difference of genus", i.e. a difference between genus and
   difference; nothing supplied.
7. **0016 s19 *priora sunt illis quae possunt interimere*.** *quae* is read as the object (subject *ipsa*): "prior to those which
   they can destroy". Read as subject ("those which can destroy") the sentence would make the posterior things the destroyers, against
   s12–s18. Plate p33 59C = TEI.
8. **0016 s24 *quibus scilicet omnibus aliis differt*** = "by all which, namely, he differs from the others"; s25 gives the
   three contrasts, each with *ab*, set off by semicolons in the English. *irrationabilibus* = "irrational" (stint 2, crux 13).
9. **0016 s28 *pecudis*** = "of beast" (also 0016 p7 s9 *pecudem*, 0017 s15 *pecudi*). *aeris materiem* = "the matter of bronze"
   (stint 6, crux 8).
10. **0016 p3 s7 and 0017 p1 s2 *primum (est) a*** = "first from", as stint 3, crux 29; *prius / prior … ab* = "prior to" (0016 s12,
    p7 s4–s5, p7 s12, 0017 p5 s2).
11. **0016 p3 s8–s10, p7 s9 and 0017 *auferre / tollere, sustollere*.** Kept apart: *auferre* (*abstulisti*) = "take away", *tollere /
    sustollere* (*sustuleris*) = "remove".
12. **0016 p6, the lemma *Differre inter se genus et species …*** is an accusative and infinitive, rendered "That genus and species
    differ …" (as stint 6, crux 28, p7).
13. **0016 p7 s4 *Insuper omnia genera praejacent*** is Porphyry quoted in roman (plate p33 60C–D = TEI), roman in the English.
    *praejacere* = "lie before"; s7 *praesunt* = "preside".
14. **0016 p7 s11 *non*** (E11; pending patch 1). The first printing (p33 60D, zoomed) prints *animal continuo nor* at the end of the
    line, as the TEI does; the second printing (w2 p34, zoomed) prints *non*. The English, "has not at once been destroyed", follows
    the second printing. No marker.
15. **0016 p7 s12 *et quod omnia genera univoce de speciebus praedicentur*** = "and that all genera are predicated univocally of
    species": the *quod* clause takes up the lemma's next point; nothing supplied.
16. **0016 p7 s13 *hesterna lucubratione*** = "in yesterday's lucubration" (cf. 0012 p3 s7 *hesterna dissertio*, "discourse").
17. **0016 p7 s19 *quod non absurdum est in homine dici*** = "which it is not absurd to say in man" (*in homine* kept; s20 has *de
    homine* "of man").
18. **0016 p8, the lemma *abundant complexione …; ipsae species abundant generum suorum propriis differentiis*.** *complexio* =
    "embrace". *generum suorum* is read as a genitive of comparison with *abundant* ("abound over their genera in proper differences"),
    as s4–s6 expound it (*Species … superant genera sua*); "abound in the proper differences of their genera" would say the opposite.
    Plate p34 61B = TEI; both printings.
19. **0016 p9 s1 *omne vero quod species sub se plures habet, differentias habet*** barely construes. Rendered "but everything which,
    being species, has several under it, has differences". Plate p34 61B = TEI.
20. **0016 p9 s5 *potestate … non etiam re*** = "in potency, not also in fact" (*potestas* = "potency", §0).
21. **0016 p9 s7 *rationis expers*** = "devoid of reason". **s8** is a fragment (*Illud etiam quod …, et ut sciremus …*), kept.
22. **0016 p11, the lemma *et eas amplectari*: `[sic: *amplectari*]`.** Read on BOTH printings: the first printing (p34 61D, zoomed)
    sets *…plectari* with the first letters blotted and *-ari* clean; the second printing (w2 p35, zoomed) prints *amplectari* clean.
    Not a Latin form (the deponent infinitive is *amplecti*). The English renders the sense, "to embrace", with Migne's type in the
    marker.
23. **0016 p12 s6 *quae sui participantia sunt … quae sui participari possunt*** = "which are participant of it … which can
    participate of them" (the passive *participari* rendered as the active deponent sense; real word, no marker).
24. **0016 p12 s7 *animantibus*** = "animate beings" (also 0017 s15).
25. **0016 p12 s12 *propria univoce praedicant*** (active) = "predicate univocally", kept active as printed (p34 62B = TEI).
26. **0017 s4 *propriis et differentiis primo erit genus, ubi illa conveniant*** = "genus will first be there for properties and
    differences, where they may come together"; "there" supplied once for *erit*.
27. **0017 s7 *ut semper propria de speciebus suis conversim praedicari possint, species autem de genere nunquam*** is rendered as
    printed. s10–s11 give the point (property and species convert; genus and species do not).
28. **0017 s8 *Neque enim quod animal est, homo est*** = "For neither is that which is animal man". *Neque* negates the universal
    ("not whatever is animal is man"); the English keeps the Latin shape. *sibiipsa* (s11, one word on both printings) = "with one
    another".
29. **0017 s17** is elliptical in its second half (*genera vero omnibus quidem individuis …, non tamen uni soli speciei*); no verb is
    supplied.
30. **0017 p3 s1 *praedicat*** = "declares" (as 0015 p10 s18). s3 *illud … illud* = "the one … the other".
31. **0017 p4, the subhead *QUID INTER GENUS ET ACCIDENS.*** = "WHAT IS BETWEEN GENUS AND ACCIDENT." ("is" supplied).
32. **0017 p5 s1 *Semper genera super species, et his praejacere et esse majora superius demonstratum est*** has no subject for
    *demonstratum est* but the infinitives; the English supplies "That … are".
33. **0017 p5 s5 *propter illud*: `[cj: *propter*; read *praeter*, "apart from"]`.** BOTH printings print *propter* (p35 63C;
    w2 p36, zoomed). The argument (s3–s7: accident is later than what it befalls, since it cannot exist without it) wants *praeter*;
    rendered faithfully, "every accident cannot be because of that which it befalls" says something else. A real word in sound type,
    so not `[sic:]`; Pattern 18.
34. **0017 p5 s8 *Huc accedit*** (pending patch 2; both printings print *Huc*; TEI *Hunc*) = "To this is added" (as s15). *suo generi
    participant* (dative) = "participate in their genus"; the mark [0063D] follows "genus" (Latin *generi [0063D] participant*).
35. **0017 p5 s12 *Est enim ut aliquis nigrioribus oculis sit, et alius quamvis nigris, tamen ita purpureis*** = "For it happens that
    someone is with blacker eyes, and another with eyes though black, yet so purple". Plate p35 63D (*pur-|pureis*) = TEI.
36. **0017 p5 s17–s18 *quomodo se habeat*** = "how it holds itself" (cf. stint 2, crux 30, *se habentium*); the answers *jacet / sedet*
    are put in quotation marks in the English only. *simus* = "snub-nosed".
37. **0017 p5 s20–s36, the count of the differences.** *supercrescunt* = "grow on over them", *crescentibus* = "growing over",
    *cumulus* = "heap". s21 *a genere proprio* (TEI no comma): the first printing sets a raised broken mark after *genere*, the second a
    comma; the English lists with commas. Migne's Arabic numerals (*4*, *7*, *7, 9*) are kept as numerals.
38. **0017 p5 s30 *et est superioris generis ad alia, 4 differentiae fuerint, nunc vero differentiae ad alia, tres distantiae
    videantur, 7 hae distantiae fiunt*** barely construes (both printings, p35 64D / p36 65A; w2 p36–37). Rendered word for word: "and
    it is: of the above genus to the others, 4 differences there were, but now of difference to the others, three distances may be
    seen, 7 these distances come to be". The sense is 4 + 3 = 7.
39. **0017 p5 s32 *Quid autem differentia discreparet*** = "But how it disagreed with difference": *differentia* is read as an
    ablative, with species (s31) as the subject; read as the nominative, "what difference disagreed" contradicts the second half
    (*in quo differentia a specie discerneretur*).
40. **0017 p5 s37 *quemadmodum differentia a specie, proprio accidentique discernitur*.** After s34 (*Restat … una proprii et
    accidentis differentia*) one expects property against accident, but the sentence announces difference, and the next subheads
    (*DE COMMUNIBUS DIFFERENTIÆ ET SPECIEI*, …) follow it. Rendered as printed (both printings).
41. **0017 ⟦p6⟧, figure f02 (the arcs of the ten differences, p35 col. 64 between C and D; w2 p36).** The caption is numerals only
    (*1 · 1 · 1 · 1 · 2 · 2 · 2 · 3 · 3 · 4*) and is carried unchanged in the English. Read on the plate: four arcs 1, three 2, two 3,
    one 4, as the tsv row; the stray mark to the right on our scan is excluded, as stint 1 ruled.
42. **0017 p8 s1 *species sub se individuis se permittit*** = "species gives itself over to the individuals under it";
    *rationabilitas* = "rationability" (against *rationalitas*, not printed here). *hominis participatione aeque participant* =
    "participate equally in the participation of man".
43. **0017 p10 s2 *Nam dicitur Socrates quale animal sit*** = "For it is said of what quality an animal Socrates is". s6 *hoc etiam in
    eorum est differentiis* = "this too is among their differences".
44. **0017 p10 s8, s13 *angeli*** = "of angel" (*rationalis hominis et angeli*; s13 *rationalis angeli differentia* = "the rational
    difference of angel").
45. **0017 p10 s15 *unius hominis speciem*** = "the species of one, man". **s21 *quod differentiae junctae … constitutivae sint*** =
    "as joined differences are constitutive"; *alterutram* = "either" (stint 3, crux 27).
46. **0017 p10 s22 *ad differentiae et propria communia*** = "to the common features of difference and properties" (*propria*, not
    *proprii*, as printed on both printings; the subhead that follows has *PROPRII*).

**Cruces (stint 7): 46.**

### Polarity read (chunks 0016–0017)

Every negation in the Latin of 0016 p1–p13 and 0017 p1–p11 was checked against the English. All are kept as printed. These are the
sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0016 s3–s4 | *non speciem informant*; *non quae speciem constituunt* | do not inform the species; not those which constitute the species |
| 0016 s8–s10 | *species non est, neque genus*; *neque genus neque species*; *neque genera neque species*; *nulla … communitas* | is not the species, nor the genus; either genus or species; neither genera nor species; no community |
| 0016 s14, s18–s19 | *non remanent*; *non interimunt*; *non simul … interimantur* | do not remain; do not destroy; are not … destroyed together |
| 0016 p3 s4–s5, s9 | *non magis species quam genera*; *absurdum … inconveniens*; *non peribunt* | not more species than genera; absurd … unfitting; will not perish |
| 0016 p6 | *nunquam rursus … continentur* | are never … contained |
| 0016 p7 s1, s3 | *non subalternas, sed*; *non est dubium quin … contineri non possint* | not the subaltern but; there is no doubt that … cannot be contained |
| 0016 p7 s6, s10–s12 | *Nisi … nunquam*; *non continuo … interibit*; *non … interemptum est*; *nunquam* | unless … never; will not at once perish; has not … been destroyed; never |
| 0016 p7 s19–s24 | *non absurdum* (twice); *non modo … non …, sed nec omnino*; *Nulla … res*; *neque … neque aliquo modo* | not absurd; not only not …, but … not at all; no … thing; neither … nor in any manner |
| 0016 p9 s3–s8 | *non solum …, sed etiam*; *non habent*; *non etiam re*; *neque … neque*; *rationis expers*; *nunquam* (twice); *non de …, sed* | not only …, but also; do not have; not also in fact; neither … nor; devoid of reason; never; not of …, but |
| 0016 p9 s10–s14 | *nunquam possunt, neque*; *nunquam genus*; *non erit, neque … erit*; *non etiam*; *nunquam … possunt* | can never …, nor; never genus; will not be, nor will … be; not also; can never |
| 0016 p12 s1, s11 | *nunquam recedit*; *non errabit* | never withdraws; will not err |
| 0017 s2 | *non est dubium quin* | there is no doubt that |
| 0017 s7–s8 | *nunquam*; *Neque … neque omne* | never; neither … nor … everything |
| 0017 s14–s15, s17 | *non tamen soli*; *non soli tamen*; *non tamen uni soli* | yet not in it alone; yet not in … alone; yet not to one single |
| 0017 s18, s22 | *non auferant*; *non auferentur* | do not take away; will not be taken away |
| 0017 p5 s2, s5 | *non interimunt*; *esse non potest* | do not destroy; cannot be |
| 0017 p5 s9–s10, s14 | *neque … plus, neque … plus*; *non aequaliter* (twice) | neither … more, nor … more; not equally |
| 0017 p5 s15 | *non modo …, sed …; non modo …, sed etiam* | not only …, but …; not only …, but also |
| 0017 p10 s4, s8–s9 | *non simpliciter*; *nunquam … nisi*; *Nunquam … nisi* | not simply; never … than; never … than |
| 0017 p10 s16–s18, s20–s21 | *nunquam*; *nulla*; *non ita est*; *nulla … unquam*; *Neque … si …, idcirco*; *non posse* | never; no; it is not so; no … ever; neither, if …, for this reason; cannot |

There are no reversals and no dropped or added negations.

## Stint 8 (chunks 0018–0019)

**Stint 8 (C6h, Opus, 2026-12-04), the last stint.** Translated chunks **0018** (66B–69C, 1,435 words) and **0019** (69C–70D, 488),
collated word by word at the plate, every column in full, in 300-dpi column crops:
- our scan `raw/scans/pl064/pl064.pdf` p36 (corners 65 / 66; only col. 66 from the subhead *DE COMMUNIBUS DIFFERENTIÆ ET PROPRII.* at
  66B, below stint 7's *… communia veniamus.*), p37 (67 / 68) and p38 (69 / 70; running head *IN PORPHYRIUM DIOLOGUS II.*, the misprint
  §0 records). The map (col + 7)/2 holds.
- the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p37 (65 / 66), p38 (67 / 68) and p39 (69 / 70), (col + 9)/2,
  corners read on each, every column of the range read at column scale.
- **Where the work ends.** On both printings the work ends at 70D with *… diligentiore postea consideratione tractabitur.*, the last
  line of col. 70, and a short closing rule under it; the foot of col. 69 below *… accidentis venire* is blank to the same rule. Nothing
  else is printed on p38 (w2 p39). The next page (our p39 = cols 71 / 72, read at its head only) opens a new work under its own title
  block: *AN. MANL. SEV. BOETII / COMMENTARIA / IN PORPHYRIUM A SE TRANSLATUM. / LIBER PRIMUS.*, beginning *Secundus hic arreptæ
  expositionis labor …*. That is the second commentary on the *Isagoge*, a different TEI text, and not ours.

No foot note of any layer on pp. 36–38 or w2 pp. 37–39 (stint 1's checked zero holds). No Greek and no figure in range. The band
letters A–D of cols. 66–70 stand on the plate exactly where the TEI puts each column mark (66C *ita etiam*, 66D *homine*, 67A
*tractatis*, 67B at the subhead, 67C *crispus*, 67D *Immistae*, 68A *priique*, 68B *quae magis*, 68C *ideo prius*, 68D *quae ejusdem*,
69A *disputationem*, 69B *Item*, 69C *et quoniam*, 69D *dentisque tractare*, 70A *videatur*, 70B *quemadmodum*, 70C *cere id*, 70D *dem
unquam*). Every glossary rendering and convention of §0–§1 and every stint 1–7 crux is kept; nothing above is changed. *ad* = "to",
*de* = "of" in predication; *distare* = "stand apart", *distantia* = "distance"; *communio / communitas* = "communion / community";
*participare* = "participate (in)"; *rationabilitas* = "rationability"; *candidus* = "fair"; *in eo quod quale sit* = "in respect of
of-what-quality it is"; *se habere* = "hold itself"; *interitus* = "perishing"; *intentio / remissio* family as stint 5 crux 29;
subheads as §1.

**Apparatus fired in chunks 0018–0019: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 0.** The TEI = the first printing word for word over 66B–70D; no digitization fault was found.

**Printing differences in this range that change nothing** (the first printing = TEI construes; the English follows it):

| Col. | First printing / TEI | Second printing |
|---|---|---|
| 66C | first printing *eornm* (a turned u; TEI *eorum*) | *eorum* |
| 66C | *discedunt* | *discedent* |
| 66C | *consideratur* | *consideretur* |
| 67C | *ad substantiam plus rationalis* | *ab substantiam* |
| 67D | *differentiæ ad speciem* | *differentæ* |
| 69B | *aquilinum caput* | *æquilinum* |
| 69B | *sed etiam separabile* | *sed etiam superabile* |
| 69C | *tamen non æqualiter participant* | *tamen æqualiter participant*: **the second printing drops *non***, reversing the sense; see crux 13 |
| 70C | *soli æqualis est.* | *soli æqualis. est* |
| 70C–D | *Fabi, omnia*; *polliceris;* | *Fabi omnia*; *polliceris:* |

### Cruces, chunks 0018–0019

1. **0018 p1 s1 *quod quibus differentia est et a quibus ipsa differentia participatur, aequaliter participatur*.** The impersonal
   passive is kept: "that by those to whom the difference belongs, and by whom the difference itself is participated, it is participated
   equally". *rationabili differentia* = "the rational difference" (*rationabilis* = "rational", stint 2, crux 13).
2. **0018 p1 s3 *non enim quod est dicitur, sed quod esse possit*** = "for it is not what is that is said, but what can be". *uno pede
   minuatur* = "is lessened by one foot". The second half (*quod ille duos pedes habere possit, bipes*) is elliptical; no verb supplied.
3. **0018 p1 s4 *in quibus sederint*** = "in which they have settled"; *discedere* = "depart" (kept apart from *recedere* "withdraw",
   0016 p12 s1).
4. **0018 p3 s4 and 0019 p3 s4 *continens est*** = "is containing of" (as 0003 p3 / stint 3). **p3 s8 *aequa vice atque appellatione
   convertitur*** = "is converted with equal turn and appellation". The question-and-answer *quid est homo? risibile* is kept as printed,
   lower case after the question mark (p36 66D = TEI).
5. **0018 p5 s5 *Namque inseparabiliter accidens quod est nigrum, corvo inseparabiliter accidit*.** The adverb is printed twice, the
   first where the adjective *inseparabile* is expected; both printings (p37 67A; w2 p38) = TEI. Rendered as printed, "For inseparably
   the accident which is black befalls the raven inseparably". A real word in sound type: no marker. The sense ("the inseparable accident
   black") is not in doubt.
6. **0018 p5 s7 *semper et omnibus hominibus est esse bipedibus*** = "it belongs always and to all men to be bipeds" (dative predicate
   kept as a plural noun).
7. **0018 p7 s9 *quamlibet plurima*** = "as very many as you like". **s10 *glaucus*** = "grey-eyed", *crispus* = "curly-haired",
   *procerus* = "tall"; *unus cui accesserunt* = "the one to whom they have come".
8. **0018 p7 s11 *accidentis illius complexiva est*** = "is complexive of that accident". *complexivus* is kept Latin-shaped, from the
   family of *complexio* "embrace" (stint 7, crux 18); "embracing" would lose the term. The sentence (species contains the individual,
   which contains the accidents, so the species "embraces" the accident) is rendered as printed; plate p37 67C = TEI.
9. **0018 p8–p9, the lemma *Dehinc differentia nunquam intenditur neque relaxatur*** = "Next, difference is never intensified nor
   relaxed"; p9 s3 *intenditur et remittitur* = "is both intensified and remitted" (stint 5, crux 29 *intentio / remissio* = "intension /
   remission"; stint 7, crux 35). p9 s1 *Quod dicit hoc est rationale …* = "What he says is this: rational is …"; *ad substantiam* = "as to
   substance" (the second printing's *ab substantiam* is in the table).
10. **0018 p10–p11 *immistae / immiscibiles*** = "unmixed / immiscible". p11 s1 gives *Immistae* in quotation marks in the English only.
    p11 s6 *cum de generis ad speciem, et differentiae ad speciem distantia diceremus* = "when we spoke of the distance of genus to species,
    and of difference to species".
11. **0018 p15 s4 *Namque mortale cum rationalis generis sit species, hominis genus est*** = "For mortal, though it is a species of the
    genus rational, is the genus of man", the constitutive chain of 0016 s6–s7 (stint 7, crux 3). **s6 *quae nulli alii nisi ad unam
    speciem semper aptantur*** mixes the dative and *ad*; rendered "which are fitted to no other except always to one species".
12. **0018 p15 s12–s17 *in opere / in actu / potestate*** = "in work / in act / in potency". s12 *species semper in opere intelligitur
    cujuscunque subjecti* = "species is always understood in the work of whatever subject". s20 *eadem substantia praedicantur* =
    "they are predicated as the same substance" (ablative read as manner). s24 *ad plurima numero differentia* = "to very many things
    differing in number" (*differentia* = neuter plural participle, as stint 6, crux 29).
13. **0018 p19 s17 *tamen non aequaliter participant*: a printing difference that reverses the sense.** The first printing (p38 69C,
    column crop) prints *tamen non æqualiter participant*, as the TEI does; the second printing (w2 p39) prints *tamen æqualiter
    participant*, without *non*. The first printing is right by the argument (s15 species is participated equally, accident not; s18
    some Ethiopians are blacker) and by Porphyry. The English follows the first printing = TEI: "yet do not participate equally". No patch,
    no marker; recorded for the blind read's polarity pass.
14. **0018 p19 s4: two sentences in one stamp** (*appellabitur. [0069B] Item in hoc differunt …*), kept inside the one stamp as stamped
    (cf. stint 3, crux 20). *quomodo se habens* = "how holding himself"; s1 *quodammodo se habens* = "holding itself in some manner".
15. **0018 p19 s6 *Substantia vero aeque unam solius equi speciem habet*.** Both printings print *æque* (p38 69B; w2 p39), the adverb
    "equally"; the parallel with s5 (*hominis substantia*) wants *equi substantia*, and the æ-spelling of *equus* is printed elsewhere in
    this work (58C *de æquo*, stint 6, crux 39). But *æque* construes as printed ("But substance equally has the one species of horse
    alone"), so no patch and no marker; rendered as printed.
16. **0018 p19 s9 *aquilinum caput*** = "an aquiline head" (second printing *æquilinum*). *proceritas* = "tallness", *altitudo* =
    "height". **s11 *sagittator*** = "archer". **s12 *praenoscuntur … praeintelliguntur*** = "are foreknown … pre-understood".
17. **0018 p19 s13 *Et prius erit aliqua res ubi accidat, quam illa quae accidit*** = "And some thing where it may befall will be prior to
    that which befalls"; *ideoque* after the *quoniam* clause is rendered "therefore" (the *-que* is not rendered twice).
18. **0018 p19 s14 *a qualibet illa substantia*** = "from any substance whatever"; *a foris venientia et extranea* = "coming from outside
    and extraneous".
19. **0019 s3 *quod sine his nunquam consistunt ea quae eorum participant, et in quibus ipsa considerantur*** = "that the things which
    participate in them, and in which they themselves are considered, never consist without them" (*consistere* = "consist", kept apart
    from *constare* "stand", s5, s8–s9).
20. **0019 s5 *ne forte contra superiorem definitionem accidentis venire videatur ista communio*** = "lest perhaps this communion should
    seem to come against the definition of accident above". s7 quotes the definition in roman (plate p38 70A = TEI) and the English
    reuses 0015 p1: "Accident is what is brought in and taken away without the perishing of that in which it is."
21. **0019 s8 *Quod nunc dici videtur sine his constare non posse, …*** has no main verb; it states the apparent contradiction ("That it
    is now seen to be said that they cannot stand without these, when above …"), and s9 answers it. Kept.
22. **0019 s10 *sicut et omni et semper inest proprium cui inest*** = "just as property is in all and always in that in which it is";
    *et omnis homo* = "every man".
23. **0019 p3 s2 *ebeno nigrum*** = "black is to ebony". **s6 *Non enim potest dicere … cum dicas*** shifts from the third person to the
    second, as printed on both printings (p38 70C; w2 p39); the first is rendered impersonally, "one cannot say", the second "when you may
    say". The point (black cannot be converted with ebony) is clear.
24. **0019 p3 s12 *Quod scilicet illud separabile est accidens, illud inseparabile*** = "That is to say, the one is a separable accident,
    the other inseparable" (*Quod scilicet* read as "that is to say").
25. **0019 p3 s15 *Fabi*** = "Fabius" (vocative, as *Menanti* = "Menantius", §3.25). *plenius uberiusque* = "rather fully and richly".
26. **0019 p3 s16 *libens animo hortatorque ad easdem cupiditates parebo*** = "I will be at your service, willing in mind, and an
    encourager toward the same desires" (*parere* = "be at hand / at service"). *studiis … quae nulla unquam honestate caruerunt* = "which
    have never lacked any honour".
27. **0019 p3 s17 *Hic Fabius: Tu, inquit, …*** = "Here Fabius: You, he said, …" (§1). *paterno … animo* = "with a fatherly mind";
    *logicae Aristotelis* = "of the logic of Aristotle" (glossary *logica*).
28. **0019 p3 s18 *Et ego faciam, inquam, libentissime*.** Here *ego* is the subject of *faciam*, not the §1 formula *Et ego:*; rendered "And
    I will do it, I said, most gladly".
29. **0019 p3 s19 *jam matutinus (ut ait Petronius) sol tectis arrisit*** = "already the morning sun (as Petronius says) has smiled on
    the roofs". Petronius as printed (§1); not identified further. *si quid est illud* = "if there is anything more". The dialogue closes as
    the night's discussion ends at dawn (cf. stint 3, crux 13).

**Cruces (stint 8): 29.**

### Polarity read (chunks 0018–0019)

Every negation in the Latin of 0018 p1–p20 and 0019 p1–p3 was checked against the English. All are kept as printed. These are the
sites where a reversal would be easiest:

| Site | Latin | Kept as |
|---|---|---|
| 0018 p1 s1 | *non est dubium quin* | there is no doubt that |
| 0018 p1 s3, s5–s7 | *etiamsi non rideat* (twice); *non enim quod est …, sed*; *non quod vere sit* | even if it does not laugh; it is not what is that is said, but; not what truly is |
| 0018 p1 s4 | *nunquam … discedunt* | never depart |
| 0018 p3 s5–s7 | *praedicari non potest: neque enim … potest*; *non contra*; *non homo, sed Deus* | cannot be predicated: for neither can it; not … contrariwise; not man, but God |
| 0018 p7 s1, s3–s4, s6 | *non contra*; *nunquam … continet*; *nunquam poterit*; *non continet* | not contrariwise; never contains; can never; does not contain |
| 0018 p8–p9 | *nunquam … neque*; *neque plus neque minus*; *Nullus … neque minus*; *non dubium est* | never … nor; neither more nor less; no man … nor less; there is no doubt |
| 0018 p11 s1–s4 | *misceri non possunt*; *Neque … neque*; *non modo …, sed* | cannot be mixed; neither … nor; not only …, but |
| 0018 p13 s3 | *neque … nisi …, neque … nisi* | neither … except …, nor … except |
| 0018 p15 s1–s2 | *esse non potest*; *non illam*; *nunquam potest* | cannot be; not that; can never |
| 0018 p15 s5–s6 | *de nulla unquam alia …, neque*; *nulli alii nisi* | never … of any other …, nor; to no other except |
| 0018 p15 s9–s10 | *non prius*; *non constat, nisi* | not … first; does not stand, unless |
| 0018 p15 s13–s16 | *non solum*; *nunquam … non homo*; *etiamsi actu non sit*; *non ridere* | not only; never … not man; even if it is not in act; not laugh |
| 0018 p17 s4 | *esse … non potest* | cannot be |
| 0018 p19 s10, s17–s18 | *non solum …, sed etiam*; *tamen non aequaliter* (second printing drops *non*: crux 13); *nec … aequaliter* | not only …, but also; yet do not … equally; nor do all … equally |
| 0019 s3–s5 | *nunquam consistunt*; *neque … nec*; *constare non possunt* | never consist; neither … nor; cannot stand |
| 0019 s8–s9 | *non posse*; *non quod …, sed*; *separari non potest*; *non possit* | cannot; not that …, but; cannot be separated; cannot |
| 0019 p3 s3, s5–s7 | *nulli, nisi*; *praedicari non potest*; *Non … potest*; *non esse* | to none, except; cannot be predicated; one cannot; not be |
| 0019 p3 s10 | *non semper* | not always |
| 0019 p3 s16–s17 | *nulla unquam … caruerunt*; *nunquam deficiam* | have never lacked any; I will never fall away |

There are no reversals and no dropped or added negations.

**The work is complete: chunks 0000–0019, cols. 9A–70D.**


## Orchestrator (2026-12-04)
- *ad* "to" / *de* "of" (stint 3 crux 5) applied back to stint 2's 0003 ⟦p3⟧ ⟦s1⟧ lemma: *ad plurimas differentias* → "predicated to very many differences".

## Orchestrator, after the blind read (2026-12-04)
- **OUR defects, fixed (3): the idiom *hoc/id esse A quod B* = "what is B is A"** (subject in the *quod* clause): 70B–C *id esse nigrum
  quod ebenum … hoc esse ebenum quod nigrum* now "that what is black is ebony … that what is ebony is black" (crux 23 had it inverted,
  against s7); 29D *id esse risibile, quod rationale* now "what is risible is rational" (against s49, s51 before); 45D *hoc esse animal
  quod hominem* now "what is animal is man" (the conversion). Later readers: this idiom recurs; render it subject-first.
- **New `[cj:]` (Migne's reversals the English had carried unmarked):** 21B *animal* → *animus* (s128 *animus, qui nunquam corpori
  copulatur*); 21C *corporalia* → *incorporalia*; 37A *definitionem … rem* → *rem … definitionem* (E13: the rule's own example puts the
  thing first, and s48's converse repeats the definition-first order); 45B *divisae* → *divisivae* (paired with *collectivum*).
  Supersede the "flagged for the blind read" entries.
- All earlier markers verified; none withdrawn. *caecitas* (49D, 51C) stays a crux (a misleading real word, not a reversal).
