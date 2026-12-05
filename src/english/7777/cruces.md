# *Commentaria in Porphyrium* (In Isagogen editio secunda; text 7777, work 2784; PL 64.71A–158D), cruces

Boethius's second commentary on Porphyry's *Isagoge*, in five books. This time the commentary is on his own Latin translation, which he
sets out lemma by lemma (Porphyry's words in italic, then the exposition). Migne prints it second in PL 64, directly after the
*Dialogi* (7789, C6). It opens at 71A with *LIBER PRIMUS.* and the preface *Secundus hic arreptae expositionis labor…*. It ends at 158D.
*In Categorias* begins at 159 on p83.

**Stint 1 (C9a, Opus, 2026-12-04).** The stint read the plate of the whole work: every page from p39 to p82, corners first, for
paragraphs, notes of every layer, Greek and figures. It wrote 0 TEI patches and 2 figure rows with traces. It chunked once (33 chunks,
36,715 words) and stamped sentences once (140 paragraphs, 1,324 sentences). It translated chunks **0000–0001** (cols 71A–77B, 2,442
Latin words), whose columns were collated word by word at the plate (pp. 39–42). Later stints append below under their own headings
and KEEP §0–§3.

**Apparatus fired in chunks 0000–0001: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## Scan notes (read before any plate visit)

- **Page map.** In `raw/scans/pl064/pl064.pdf` the map is **PDF page = (col + 7)/2** throughout. Corners were read on every page:
  p39 = 71/72 … p82 = 157/158. p83 = 159/160 is *In Categorias*.
- **Second printing.** `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` follows **(col + 9)/2**. It was calibrated at p40 = 71/72,
  p56 = 103/104, p59 = 109/110, p78 = 147/148 and p84 = 159/160. It is a different setting, with different type and some different
  words (see §3). Our TEI follows the FIRST printing wherever the two were compared.
- The first printing is 1-bit. Its broken or thin sorts show as letter swaps (e.g. 73D *Ili* for *Hi*, gothic e as o/a in f01). Check
  any one-letter oddity on the second printing before calling it.
- **Notes: a checked zero, whole work.** No foot note of any layer (numbered, asterisk or letter) appears on any of the 44 pages. There
  is therefore no `data/plate-notes/7777.tsv`. The coverage entry is the orchestrator's to write. Pencil marks on p42 ("6") and p46
  ("11", "12") are a reader's, not Migne's.
- **Book prologues.** Each new book's head (*LIBER SECUNDUS* 85/86, *TERTIUS* 97/98, *QUARTUS* 115/116, *QUINTUS* 133/134) is set
  across the page, with that book's opening paragraph running in full width below it, at the page foot. That is why the TEI has the
  bare anchors 0085, 0097, 0115 and 0133 there (chunks 0005, 0010, 0016, 0024). The anchors are kept as they are. The English
  carries them where the Latin has them.
- **Figures: two**, both in `data/plate-figures/7777.tsv`, traced to `data/plate-figures/7777/f01.svg` and `f02.svg`:
  - **f01**, Porphyry's tree (p55, col. 103, between the paragraph ending *sub oculis ponat exemplum.* and *Superius posita*). The
    injector places it as its own paragraph in chunk 0012 (⟦p2⟧). The second printing (w2 p56) has the same woodcut. It is NOT C6's
    woodcut: there are no gothic root circles, and the individuals are Plato, Virgilius, Socrates, Cicero and Cato.
  - **f02**, five fans of letters (p77, across both columns at 148B). It falls mid-paragraph; the text resumes unindented. The
    injector places it after the paragraph *Quoniam differentias…* (chunk 0029, ⟦p2⟧). The second printing (w2 p78) **lacks the top
    row of letters a–e**.
- **Greek: six words, all agreeing with the TEI.** 77D ἀναγκαῖον (both printings), 86C λογικῶς vel ἐνδόξως, λογικῶς, λογικώτερον
  (read at 600 dpi; ἐν-|δόξως is broken across a line; the first printing's *vei* for *vel* is a broken sort), 109A ὄν (heavily inked
  on the first printing; clean on w2 p59). The TEI's `<foreign>` tag is stripped at chunking. The Greek is kept as printed.

## §0 GLOSSARY (whole work; one rendering each. C6 *Dialogi in Porphyrium* 7789 §0 is the glossary of record and is adopted entire)

This is the same text as C6 (the *Isagoge*), commented on a second time. Every term C6 fixed keeps C6's English. The list below gives
the terms this work uses most, so that later stints do not need C6 open for them.

**The five predicables.** *genus · species · differentia · proprium · accidens* = **genus · species · difference · property ·
accident**. Plurals: genera, species, differences, properties, accidents. Used without an article where Boethius names the predicable
itself ("what genus is"), with one where he means an instance ("an accident is put in the place of a difference").

**The tree and the kinds of difference.**

| Latin | English |
|---|---|
| *generalissimum, -a* | most general |
| *specialissimum, -a* | most special |
| *subalternus, -a* | subaltern |
| *differentia constitutiva / divisiva* | constitutive / divisive difference |
| *differentia specifica* | specific difference |
| *separabilis / inseparabilis* | separable / inseparable |
| *differentia communiter / proprie / magis proprie* | difference commonly / properly / more properly |
| *alteratum / aliud* | altered (other-in-quality) / other. *alteratum facere* "to make altered", *aliud facere* "to make other" |
| *intensio / remissio* | intension / remission |
| *individuum, -a* | individual, individuals |
| *risibile* | risible |

**Things, kinds and properties.** *substantia* substance; *substantialis* substantial; *natura* nature; *forma* form; *materia*
matter; *proprietas* property (abstract); *communio, communitas* communion, community (*communitates* "communities", the features in
common); *participatio / participare* participation / to participate; *subsistere* to subsist; *corporeus / incorporeus* (and
*corporalis / incorporalis*) corporeal / incorporeal; *animatus / inanimatus* animate / inanimate; *sensibilis* sensible.

**Predication, terms and speech.** *praedicare / praedicari / praedicatio* to predicate / to be predicated / predication; *praedicamentum*
**predicament** (C6's choice, kept; 7772/7773 say "category", and this work does not set *categoria* beside it); *univoce / aequivoce*
univocally / equivocally; *vox* utterance; *vocabulum* word; *nomen* name; *verbum* word / verb, by sense (*Est verbum* 75C "the word
*is*"); *oratio* speech; *sermo* speech / talk (75C *sermone vulgamus* "we publish by talk"); *significatio* signification;
*diffinitio* definition; *descriptio* description; *divisio* division; *assignatio* assignment; *positio vocabulorum* the positing of
words.

**Mind and knowledge.** *intellectus* understanding; *intelligere* to understand; *intelligentia* intelligence; *imaginatio*
imagination; *ratio* account (a defining speech, or a method: 71A *ut … procedat ratio* "so that the account may proceed", 73B *ratio
diligens disserendi* "diligent account of discoursing") / reason elsewhere; *ratiocinatio* reasoning; *scientia* knowledge; *cognitio*
cognition; *notitia* acquaintance; *disciplina* discipline; *speculatio* speculation; *consideratio* consideration; *inscientia*
ignorance; *vestigare / investigatio* to track down / investigation; *inquisitio* inquiry; *deprehendere* to detect / apprehend.

**Logic and philosophy.** *logica* logic; *logica disciplina* the discipline of logic; *philosophia speculativa / activa / rationalis*
speculative / active / rational philosophy (the parts are "the speculative", "the active", "the rational"); *pars / instrumentum /
supellex* part / instrument / equipment; *disputatio / disputare* disputation / to dispute; *disserere* to discourse; *argumentum /
argumentatio* argument / argumentation; *syllogismus* syllogism; *propositio* proposition; *demonstratio* demonstration; *inventio /
judicium* discovery / judgement (7781); *dialectice / topice* italic as the Greek names (*dialectice*, *topice*); *Topica* the *Topics*;
*verisimilis* verisimilar; *probabilis* probable.

**Persons.** Names as printed: *Marcus Tullius* (never "Cicero" in the prose), *Aristoteles* Aristotle, *Porphyrius* Porphyry,
*Chrysaorius* (vocative *Chrysaori*) Chrysaorius, *Epicurus* Epicurus, *Stoici* the Stoics, *Alexander* Alexander (of Aphrodisias,
not glossed), *Victorinus* Victorinus.

## §1 CONVENTIONS

- **Heads.** *LIBER PRIMUS.* = BOOK ONE., *SECUNDUS* TWO., *TERTIUS* THREE., *QUARTUS* FOUR., *QUINTUS* FIVE.; *DE GENERE.* = ON GENUS.,
  *DE SPECIE.* ON SPECIES., *DE DIFFERENTIA.* ON DIFFERENCE., *DE PROPRIO.* ON PROPERTY., *DE ACCIDENTI.* ON ACCIDENT. A "(cont.)"
  head is carried as "(cont.)".
- **Lemmas.** Porphyry's words (italic in the TEI and on the plate) are italicized WHOLE in the English, closing the italic before
  any column anchor only if the Latin does. Each lemma is its own chunk or paragraph (0001 is one lemma, 74 words). Porphyry
  addresses Chrysaorius as "thou" (Pattern 17).
- **Boethius quoting the lemma inside the exposition** (e.g. 78A *Cum sit necessarium, Chrysaori*) is roman in the TEI and roman
  in the English; it is not re-italicized. (78A is stint 2's column: confirm at the plate.)
- **Quotations from other authors** (73B Marcus Tullius, *Topica* 6) are set without quotation marks, as Migne sets them, after
  "saying:".
- **Punctuation follows the plate** (Pattern 8). A `?` inside a running sentence followed by a lower-case word (73A, 76C) is kept as
  `?` followed by the lower-case word. An indirect question printed with `?` becomes a colon and a direct question (8b).
- **Figures.** For the stints that translate chunks 0012 and 0029: the English carries `[fig: f01 | …]` / `[fig: f02 | …]` at the same
  point, with the item order and the letters unchanged and Latin words translated by §0. Every abbreviated, suspended or line-broken
  label keeps its printed Latin in parentheses, as C6 did.
  - f01: Substance (Substātia) · Corporeal · Incorporeal (Incorpo-rea) · Body · Animate (Animatū) · Inanimate (Inanima-tum) · Animate
    body (Corpus animatū) · Sensible · Insensible (Insensi-bile) · Animal · Rational (Ratiōale) · Irrational (Irratio-nale) · Rational
    animal · Mortal · Immortal (Immor-tale) · Plato · Man · Virgil (Virgilius) · Socrates. · Cicero. · Cato.
  - f02: letters only. Copy the caption exactly as the Latin has it, including its stray points (`e· ·`, `d e.`, `d e,`).
- **Greek** is kept as printed, in the position the Latin gives it, with no transliteration.
- **Name forms of the categories** (75B): quality, quantity, relation, where, when, position, having, doing and undergoing.

## §2 TEI patches (data/tei-patches/7777.json)

**None.** Columns 71A–77B agree with the first printing word for word. The paragraphing agrees with the plate across the whole work
(137 TEI `<p>`, every indent checked; no indent at 94A *Fieri autem* / *Eorum quae dicuntur*, 131D *Quatuor igitur*, 147C *Quae cum
ita sint*, 158D *Fortasse autem*). The two places where the second printing differs from our TEI in 71A–77B are both places where the
first printing (the plate) is our TEI's reading. Both construe, so under E11 nothing is patched (§3, items 1–2).

## §3 Cruces, chunks 0000–0001 (cols 71A–77B)

1. **0000 s43 (73D) *dicentes philosophiam indubitanter habere partes*.** First printing (p40) as the TEI. The second printing (w2 p41)
   reads ***duas** habere partes* "has two parts". Both construe: the *tertia* of s44 is clearer with *duas*, but the first printing
   makes sense without it. The English follows the plate: "has parts, the speculative and the active". This is a printing difference,
   so there is no marker.
2. **0000 s93 (76D) *perscripsit*.** First printing (p41) as the TEI. The second printing (w2 p42) reads *prescripsit*. The English
   follows the plate, "wrote out".
3. **0000 s43 (73D) *Hi enim*.** The first printing's 1-bit image shows *Ili*. The second printing (w2 p41) has a clean *Hi*. This is a
   broken H. No patch, no marker.
4. **0001 s1 (77A) *ad eam quae est, apud Aristotelem praedicamentorum doctrinam*.** The TEI's comma after *est* is in neither printing.
   The first printing (p42, zoomed at 600 dpi) sets a stray point *quæ est .* and the second (w2 p43) sets nothing. The English reads
   the clause unbroken, "for the teaching of the predicaments which is in Aristotle". The comma is punctuation only and changes
   nothing in the English, so there is no patch.
5. **0000 s95 (77A) *dicens.*** The first printing sets a full stop (w2 *dicens :*). The English keeps the plate's "saying." before
   the lemma.
6. **0000 s4 (71A) *ut viae ex filo quodam procedat ratio*.** "So that the account may proceed as from a certain thread of the way":
   the order of exposition, which begins from the soul's powers. *ratio* = account (§0).
7. **0000 s14 (71B–C) *quidquid vero sentire potest, ei prima quoque vis animae … probatur esse subjecta*.** *ei* is a dative: the
   vegetative power is "subject to" whatever can sense (it serves it), not the reverse. "But to whatever can sense, the first power …
   is proved to be subject."
8. **0000 s22 (72A) *huic divinae naturae non ea tantum in cognitione sufficiunt quae …, verum etiam … nomina indere potest*.** The
   *non … tantum … verum etiam* is kept as a contrast: "it is not those things alone … that suffice …, but it can also set names". The
   *verum etiam* clause changes subject (the nature itself), as the Latin does.
9. **0000 s34 (73A) *quae verisimilem? et nisi*.** Plate and TEI have `?` before a lower-case *et*. Under Pattern 8b the indirect
   question is given as a colon and a direct question, and the `?` with the lower-case "and" is kept: "unless one first comes to
   knowledge: which reasoning holds the true path of disputing, which the verisimilar one? and unless …".
10. **0000 s47 (74A) *activam et speculativam … quod illa de rerum naturis, haec de moribus quaerit*.** As printed, *illa* (the
    former) should be the active and *haec* (the latter) the speculative, which reverses the sense. The first printing (p40) is as the TEI. The English
    keeps the reversal ambiguous with "the one … the other", as 7781 did (7781 §3 s16). No marker: Boethius uses *ille/hic* loosely.
11. **0000 s58 (74D) *quod eadem pars eadem quoddam ponitur instrumentum*.** "That the same part is put as the same, a certain
    instrument": the doubled *eadem* is on the first printing (p40) as in the TEI, and reads as Boethius's emphasis (the same thing is both). It is kept
    and not marked. *non esse mirum videbitur* "will seem not to be a wonder" keeps the negation where the Latin has it.
12. **0000 s87 (76B) *quae propria esse quis deprehenderit antequam quid omnino sit proprium discat.*** The plate ends this with a full
    stop, not a `?`. The clause is a rhetorical question in form (*quis* "who"). The English keeps the plate's full stop and the
    question's words, "and who could detect these to be properties before he learns what property is at all." This is the plate's
    punctuation (Pattern 8), not a polarity change: the sense, "no one could", is the same either way.
13. **0000 s91 (76C) *ignoremus? cum praesertim*.** The plate has `?` then lower-case *cum*. Kept: "what accident is? especially since…".
14. **0000 s71 (75C) *Est verbum communiter praedicatur*.** *Est* is the word being named. "The word *is* is predicated in common", with
    *is* italic as a cited word.
15. **0000 s37 (73B) *Cum omnis ratio diligens disserendi …*** is Cicero, *Topica* 6. The English names only what Boethius names, "that
    book whose title is *Topics*", and gives the quotation without quotation marks (§1).
16. **0000 s38 (73C) *dialecticen … topice*.** Greek-form accusatives in the Latin. Given in italic as the Greek names, *dialectice*
    and *topice* (7781 §0).
17. **0001 s1 (77A–B) *utili istarum rerum speculatione*.** An ablative absolute, "the speculation of these things being useful". It is
    kept as a participial phrase, not made causal. *compendiosam tibi traditionem* "a compendious tradition for thee": *traditio* in its
    root sense, a handing on, as Boethius's gloss at 77C–D (*compendiosa … totum opus brevitate constringeret*) shows.
18. **0000 s94 (76D–77A), column anchor.** The Latin anchor [0077A] falls inside *praedicamentorum [0077A] se conscripsisse*. English word
    order cannot keep it at that word. It stands after "for an introduction to the predicaments,", the nearest point in the English.

## §4 Polarity read (chunks 0000–0001)

Every negation in the Latin of 71A–77B was read against the English.

| Site | Latin | English |
|---|---|---|
| 0000 s1 | *vereor ne subierim* | I fear that I have incurred |
| 0000 s2 | *non luculentae orationis lepos, sed* | not the charm of luminous speech but |
| 0000 s3 | *nihil … amplius desideretur* | nothing more is desired |
| 0000 s9 | *nullum vero rationis praestet sensusve judicium* | it furnishes no judgement of reason or of sense |
| 0000 s14 | *non etiam sentit* | does not also sense |
| 0000 s15 | *non tantum … sed … quoque* | not only … but also |
| 0000 s16 | *ut nihil … efficere possint* | that they can effect nothing |
| 0000 s17 | *nec aeque omnia* | but not all things equally |
| 0000 s18 | *recolligere ac revocare non possunt* | they cannot gather again and call back |
| 0000 s19 | *nulla cognitio est* | they have no cognition |
| 0000 s21 | *non solum … perfectas et non inconditas …, sed etiam* | not only … perfect and not disordered …, but also |
| 0000 s22 | *non ea tantum … sufficiunt …, verum etiam* | it is not those things alone … that suffice …, but … also |
| 0000 s23 | *non solum … an sit, sed … etiam* | not only whether … is, but also |
| 0000 s25 | *motibus non caret* | does not lack the motions |
| 0000 s29 | *non minimum* | not least |
| 0000 s31 | *neque enim sese res ut in numeris, ita etiam in ratiocinationibus habet* | for things do not hold themselves in reasonings as they do in numbers |
| 0000 s32 | *hoc vero non aeque … servat; neque enim quidquid* | this does not hold equally …; for not whatever |
| 0000 s34 | *Nisi … et nisi … non potest inveniri* | unless … and unless … cannot be found |
| 0000 s44 | *non potest dubitari* | cannot be doubted |
| 0000 s47 | *dubium non est quin* | there is no doubt that |
| 0000 s48 | *neque ea quae non de oratione, sed de rebus …, neque activa pars* | neither that part which speculates not about speech but about things, nor the active part |
| 0000 s49 | *non dubium est quin* | there is no doubt that |
| 0000 s50 | *non partem, sed … instrumentum* | not a part but an instrument |
| 0000 s51 | *Non esse … similem; neque altera refertur ad alteram; esse non potest absolutus, sed* | is not like; neither is referred to the other; cannot be absolute, but |
| 0000 s54 | *non eam esse philosophiae partem, sed potius instrumentum* | it is not a part of philosophy, but rather an instrument |
| 0000 s57 | *Nihil … dicimus impedire* | we say that nothing prevents |
| 0000 s58 | *non negamus; non esse mirum videbitur* | we do not deny; will seem not to be a wonder |
| 0000 s60 | *nullus abnuerit* | no one would deny |
| 0000 s66 | *non possent; non poterat* | could not; could not |
| 0000 s67 | *nullum aliud superponi genus posset* | over which no other genus could be placed |
| 0000 s69 | *Nec quidquam … nisi tantum nomen* | nor … anything in common except only the name |
| 0000 s71 | *sed non est … sed tantum nomen* | but there is not … but only the name |
| 0000 s73 | *Non est autem idem proprium quod accidens* | but property is not the same as accident |
| 0000 s74 | *esse non possint* | they cannot be |
| 0000 s78 | *ignoramus, nihil impedit; quod ne accidat* | we do not know, nothing prevents; so that this does not happen |
| 0000 s79 | *Nec … tantum …, ne … permutemus, verumetiam; ut ne … dicamus* | nor … only …, that we not interchange …, but also; so that we do not say |
| 0000 s81 | *nisi … noverimus* | unless we know |
| 0000 s82, s86 | *nesciamus* | we do not know |
| 0000 s83 | *Nec hunc solum …, verum etiam* | nor … this alone …, but also |
| 0000 s91 | *ignoremus; nec … nec … nisi; non videntur admittere* | we do not know; neither … nor … unless; are not seen to admit |
| 0000 s92 | *nunquam diversae forent nisi* | would never be diverse unless |
| 0000 s93 | *Ne … ignorarent* | lest … should not know |
| 0000 s95 | *non tamen simplex …, sed multiplex* | yet … not simple but manifold |
| 0001 s1 | *ab altioribus … abstinens* | abstaining from the loftier questions |

No negation was dropped, added or moved. There are no *hoc esse A quod B* sentences in 71A–77B. s73 *idem … quod* "the same as" is a
comparison, not that idiom.
