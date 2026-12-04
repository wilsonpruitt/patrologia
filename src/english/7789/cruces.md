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
