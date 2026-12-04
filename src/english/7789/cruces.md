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
