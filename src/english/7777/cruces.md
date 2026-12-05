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

## Stint 2 (chunks 0002–0004)

**Stint 2 (C9b, Opus, 2026-12-04).** This stint translated chunks **0002–0004** (cols 77B–86A, 3,851 Latin words). It read §0–§4 and
the stint-1 cruces first and keeps them. Corners were read first on every page: p42 = 77/78, p43 = 79/80, p44 = 81/82, p45 = 83/84,
p46 = 85/86 (all (col + 7)/2). Columns 77B–86A were collated word by word at the plate, at 300 dpi, and at 600 dpi at 81D, 82C and
86A. Second printing corners: w2 p43 = 77/78, p45 = 81/82, p46 = 83/84, p47 = 85/86 (all (col + 9)/2). The second printing was read
at every site below. There are no notes on pp. 42–46. On p46, col. 85 ends *in-* above the rule of the *LIBER SECUNDUS* head;
86A resumes *telliguntur*. Chunk 0004 ends at 86A *auctor est.*

**Apparatus fired in chunks 0002–0004: 4 `[cj:]` (0004 s9, s35, s49, s50) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 2** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 81D *sine genera*, 83A *aut,*).

### Conventions added

- **Book titles named by Boethius are italic in the English:** the *Predicaments* (0002 s28, s32 *in praedicamentis*), *On the Ten
  Predicaments* (s28), the later *Resolutories* (s76 *postremi resolutorii*, = the *Posterior Analytics*; C6's *Resolutories*).
  ⚠ Stint 1's 0000 s66 gives "On the Ten Predicaments" in roman. The orchestrator should make one of them match the other. *ad
  praedicamenta* "for the predicaments" (0004 s51) is the subject matter, not the title, so it stays roman.
- **The lemma quoted in the exposition** (0002 s15, s23, s24 *Cum sit necessarium, Chrysaori …*; s6 Boethius's paraphrase; s35 *et ad
  assignationem diffinitionum*) is roman, without quotation marks, after a colon where the plate has one (§1).
- **Cited words** are italic in the English, as in stint 1's *is*: *necessary* (s11, s13–s15, s24, s26), *useful* (s24), *dog*
  (s45), *necesse* (s24, kept in Latin because the sentence contrasts it with *necessarium*).
- ***secundum se*** = "in itself / in themselves" (7784). ***per se*** = "per se" (7784, 7773). ***per accidens*** = "by accident".
  ***cogitatio*** = "thought" (C6). ***similitudo*** = "likeness". ***abstractio*** = "abstraction". ***subsistere*** = "to subsist".

### Cruces

1. **0002 s74 (81D) *speciem sine genera et differentia*.** The TEI's *genera* is a digitization fault. The plate (p44, 600 dpi)
   and w2 p45 both print *sine genere*. The English "without genus and difference" is the same either way. Pending TEI patch, no marker.
2. **0004 s10 (83A) *divelli nequeant aut, separari*.** Neither printing sets the TEI's comma after *aut* (p45; w2 p46). The English
   has none. Pending TEI patch (punctuation only), no marker.
3. **0004 s3 (82C) *et secretae; et tentatae*.** The plate (p44, 600 dpi) sets a semicolon. w2 p45 and the TEI set a comma. This is a
   printing difference and both construe, so nothing is patched (E11). The English follows the plate: "very useful and secret; and
   attempted".
4. **0004 s9 (82D) *in sua corporalitate perdurent* → `[cj:]`.** Both printings print it (p44; w2 p45). The sentence names "two forms of
   **incorporeal** things", and this first form is those that can be apart from bodies, "as God, mind, soul". The faithful "endure in
   their own corporeality" says the opposite of the sentence it stands in. This is the *in in-* haplography of crux 5. Marker:
   `[cj: *corporalitate*; read *incorporalitate*, "incorporeality"]`.
5. **0004 s35 (84D) *vel in corporeis rebus, vel in his quae sunt corporea* → `[cj:]`.** Both printings print it (p45; w2 p46). As
   printed, both members say "corporeal". The next words settle it: *et si ea in rebus incorporeis invenit … Si vero corporalium
   rerum* (s35–s36) take the two cases in turn, incorporeal first. Marker on the printed words *in corporeis*, read *in
   incorporeis*.
6. **0004 s49 (86A) *sensibilibus juncta subsistunt insensibilibus* → `[cj:]`.** The plate sets *insensibilibus* as one word, with
   normal spacing either side (p46, 600 dpi). w2 p47 does the same. The real word gives "subsist in insensibles", which contradicts
   the passage's own conclusion: *Subsistunt ergo circa sensibilia* (s46), *res in corporalibus atque in sensibilibus rebus* (s41), and
   Aristotle *subsistere in sensibilibus* (s50). Read *in sensibilibus*. This is a word-division case (7a⁗-b), and it is fused on both
   printings, so it is not our fusion.
7. **0004 s50 (86A) *esse atque propter corpora subsistere* → `[cj:]`.** Both printings print *propter* (p46, 600 dpi; w2 p47).
   "Plato thinks they subsist on account of bodies" inverts the contrast Boethius draws. The sentence before says *Intelliguntur
   vero praeter corpora, ut per semetipsa subsistentia*, and Aristotle has them subsisting *in sensibilibus*. Read *praeter* "apart
   from".
8. **0004 s46 (85C) *neque enim interclusum est ut duae res eodem in subjecto non sint ratione diversae*.** *ut … non* after a negated
   verb of hindering stands for *quin*. The English carries both negatives as English does with *quin*: "it is not shut off but that
   two things in the same subject are diverse in account". This is not a doubled negative that flips the sense (ruling 2), so there
   is no marker. A word-for-word "not shut off that … are not diverse" would invert the example that follows (curved and concave:
   diverse in account, one subject).
9. **0004 s32 (84C–D) *coepit* (twice)** = *cepit* "took". This is the medieval *oe/e* spelling (Pattern 9), and the plate prints
   *cœpit* both times. Rendered "took", "has taken": "began" would make nonsense of *quis … sensu ullo … lineam coepit?*. No marker.
10. **0004 s25 (84B) *id est enim falsum quod aliter atque res est intelligitur*.** This is the *hoc esse A quod B* idiom, given
    subject-first under the ruling: "for what is understood otherwise than the thing is, is false". **0004 s23 *vanus est qui de
    nullo subjecto capitur*** is the same shape: "the understanding which is grasped of no subject is vain".
11. **0004 s2 (82B) *ne de his minime obscure penitusque tractando lectori quidquam obscuritatis effunderet*.** The scope of *minime*
    is uncertain: it may cover only *obscure* or both *obscure penitusque*. The English keeps the Latin order, "lest, by treating of
    these things in no way obscurely and deeply, he should pour any obscurity upon the reader". Porphyry only names the questions, so
    the sense is "not treating them obscurely or at depth".
12. **0004 s40 (85B) *verum etiam solus intellectus id … invenire potest*.** The subject changes to the nominative *solus intellectus*:
    "but also understanding alone can find that which is true in the property". *assumptibus* is given as "assumptions" (the taking-up
    of a feature from its subject).
13. **0004 s44 (85B–C) *Cogitantur vero universalia*.** *universalia* is the predicate: "But they are thought as universals". The
    subject is *haec* of s43.
14. **0002 s12 (77D) *necessarium suum esse aliquem atque nostrum*.** Here *necessarius* is the noun "an intimate, a kinsman". The
    English keeps the word ("his necessary one, and ours"), because Boethius's point is that it is one of the word's several senses.
15. **0002 s14 (78A) *solem necessarium esse moveri, id est necesse esse*.** Kept literal: "that the sun is necessary to be moved, that
    is, that it must be". The second sense is necessity, as against s13's utility.
16. **0002 s5 (77B–C) *illam … utilitatem … ad quod ejus refertur intentio*.** The neuter *quod* after the feminine *utilitatem* has
    no English exponent (Pattern 9). *ipso libro quem sumpsimus exponente* is an ablative absolute: "as the very book which we have
    taken up sets forth".
17. **0002 s33 (79A) *Diversorum generum et non subalternatim positorum …*** is Aristotle, *Categories* 3, in Boethius's Latin. It is
    roman on the plate and in the English, with no quotation marks (§1). *secundum se* = "in themselves".
18. **0002 s76–s77 (81D) *demonstrantibus*.** In s76 *in syllogismis posita demonstrantibus* is "placed in syllogisms by those
    demonstrating". In s77 *et demonstrantibus comprobare* is "to prove it by things that demonstrate": the participle is
    substantival and its noun is not supplied. s76 *Idcirco enim species sunt quia genera earum et differentiae sunt* keeps the
    existential *sunt*: "For species are for this reason, because their genera and differences are".
19. **0002 s78 (82A) *neque ultra quam institutionis modus est formam tractatus egredi*.** "and not to go beyond the form of a treatise
    further than the mode of instruction is". *meminit* governs both infinitives.
20. **0003 s1 (82A–B) lemma *et utrum separata a sensibilibus an in sensibilibus posita: et circa haec consistentia dicere recusabo*.**
    The plate's colon is kept, as Pattern 8 requires: "or placed in sensibles: and consisting about these, I shall refuse to say". The
    italic runs through both sentences and across the anchor, as in the Latin.
21. **Column anchors that cannot sit at their Latin word in English order:** 0002 s34 [0079C] (*novem praedicamenta [C] circumdat*)
    stands after "nine predicaments,"; s41 [0080A] (*editione [A] dictum est*) after "in the first edition"; s45 [0080B] after "by that
    utterance". 0004 s3 [0082C] (*rerum [C] natura*) is placed "in the nature of [0082C] things"; s20 [0083D] "either by parts [0083D]
    is common"; s28 [0084C] "which through conjunction [0084C] come about"; s35 [0085A] before "the mind" (*invenit [A] animus*). At
    86A the plate breaks *in-|telliguntur* across the columns, and the TEI puts the anchor after the word. The English follows the TEI
    ("understood [0086A] in another way").
22. **Second-printing differences noticed in passing (w2; the plate is our base, the TEI agrees with the plate, nothing patched):** 81C
    *qualumlibet* and *incida* for *quantumlibet*, *lucida* (w2 p45, broken sorts); 82B *occultum idipsum* with no comma; 84D
    *incorporeum* for *incorporeorum* (w2 p46); 86A *probaremus;* for *probaremus,* (w2 p47).

### Polarity read (chunks 0002–0004)

| Site | Latin | English |
|---|---|---|
| 0002 s1 | *non tamen minor* | yet no less |
| 0002 s5 | *non dubium est quin; licet non minores* | there is no doubt that; although … no lesser |
| 0002 s7 | *Neque … esset …, nisi* | it would not be … unless |
| 0002 s17 | *nisi sint …, … non possunt* | unless these are …, … cannot |
| 0002 s18 | *neque praeter cognitionem* | neither … apart from the cognition |
| 0002 s19 | *Nec diffinitio … relinquit* | Nor does definition leave behind |
| 0002 s20 | *non tamen …, ac non potius* | yet … not …, and not rather |
| 0002 s21 | *Nec … quisquam* | no one |
| 0002 s24 | *non convenit* | does not agree |
| 0002 s25 | *immorandum non est* | one must not linger |
| 0002 s26 | *non posse …; non tamen …, sed potius* | cannot …; yet … not …, but rather |
| 0002 s30 | *neque … ullo modo …, nec … nisi* | by no means …, nor … unless |
| 0002 s33 | *non potest ignorari; nisi …, nullus … intellectus; non subalternatim; ignorat* | cannot be unknown; unless …, no understanding; not placed subalternately; is ignorant |
| 0002 s35 | *ac non modo …, verum etiam* | and not only …, but also |
| 0002 s38 | *propria non colligit* | does not gather proper things |
| 0002 s41 | *nec … haerentibus* | and not sticking |
| 0002 s51 | *neque … ullo modo …, neque vero* | by no means …, nor indeed |
| 0002 s53 | *nec ipsa quidem … discreta est* | is not itself indeed severed … either |
| 0002 s55 | *non possunt (twice); nemo dubitat; nec communis* | cannot (twice); no one doubts; and not common |
| 0002 s57 | *ac non potius …, nisi* | and not rather …, unless |
| 0002 s58 | *Cur … non quisquam dicat* | why should someone not say |
| 0002 s59 | *convenire non posse* | cannot agree |
| 0002 s61 | *Neque … neque … aut* | neither … nor … or |
| 0002 s63 | *nullus ignorat, quin* | no one is unaware that |
| 0002 s64 | *ne … haereat* | lest he should stick |
| 0002 s70 | *minime proxima* | least near |
| 0002 s74 | *nullus dubitat; esse non posse* | no one doubts; cannot be |
| 0002 s76 | *non rei solum, verum etiam* | not only of the thing but also |
| 0002 s77 | *neque … neque; nullum … aditum* | neither … nor; no access |
| 0002 s78 | *neque ultra … egredi* | and not to go beyond |
| 0004 s1 | *ne … perturbem* | lest … I disturb |
| 0004 s2 | *ne … faceret; nihil; ne … minime …* | so as not to make; nothing; lest … in no way … |
| 0004 s3 | *nec a pluribus dissolutae; id quod non est* | and not dissolved by most; that which is not |
| 0004 s4 | *ea quae non sunt* | things which are not |
| 0004 s7 | *neque … nisi* | not … unless |
| 0004 s8 | *neque … omne excluditur* | not even … is every ambiguity excluded |
| 0004 s10 | *esse non possunt; minime distendantur; nequeant; nullo modo* | cannot be; are in no way extended; cannot; in no way |
| 0004 s11 | *renuente; nec …, nec* | refusing; neither …, nor |
| 0004 s13 | *esse non possunt* | cannot be |
| 0004 s15, s16 | *non poterit; non quod …, sed; non possit; neque … potest* | cannot; not that …, but; cannot; neither can |
| 0004 s17 | *non poterit; nihil* | will not be able; nothing |
| 0004 s19 | *non sunt; non erit; non est; nullus … terminus* | are not; will not be; is not; no term |
| 0004 s20 | *non poterit; non jam; non tamen* | will not be able; and then not; yet not |
| 0004 s21 | *secundum nullum* | according to none |
| 0004 s22 | *neque …, neque; omnino non esse* | neither …, nor; not to be at all |
| 0004 s23 | *non habet; de nullo; ex nullo … non potest* | does not hold; of no subject; cannot … from no subject |
| 0004 s24 | *non tantum …, sed … etiam* | not only …, but also |
| 0004 s25 | *neque ita; non tamen* | yet not as; yet not as |
| 0004 s26 | *nec …, nec; non est ambiguum quin; neque …, neque* | neither …, nor; there is no ambiguity but that; neither …, nor |
| 0004 s27 | *Non … necesse esse dicimus; non tamen* | we say that it is not necessary; yet not |
| 0004 s28 | *ac non potius* | and not rather |
| 0004 s29 | *non patiatur; nullus ignorat* | does not suffer; no one is unaware |
| 0004 s30 | *non ita* | does not … hold itself as |
| 0004 s31 | *minime falsus; non possunt; nulla ratione* | in no way false; cannot; by no reason |
| 0004 s32 | *non subsistit* | does not subsist |
| 0004 s34 | *etiamsi* | even if |
| 0004 s38 | *Nemo; esse non possit* | no one; cannot be |
| 0004 s39 | *Non … omnis … falsus* | not every … false |
| 0004 s40 | *non modo falsus non est, verum etiam* | not only is not false, but also |
| 0004 s44 | *nihilque aliud … nisi* | nothing other than |
| 0004 s46 | *neque … interclusum est ut … non sint* | it is not shut off but that … are (crux 8) |
| 0004 s50 | *ac non …; non modo …, verum etiam; non duxi* | and not …; not only …, but also; I have not thought |
| 0004 s51 | *non quod …, sed quod* | not because …, but because |

No negation was dropped, added or moved. The four `[cj:]` are additive: each carries the printed word in its English sense, with the
conjecture beside it. Two sentences have the *hoc esse A quod B* shape (crux 10), and both are given subject-first.

## Stint 3 (chunks 0005–0008)

**Stint 3 (C9c, Opus, 2026-12-04).** This stint translated chunks **0005–0008** (cols 86B–95B, 3,917 Latin words by the chunk counts:
0005 475, 0006 1,545, 0007 717, 0008 1,180). It read §0–§4 and the stint 1–2 cruces first and keeps them. Corners were read first on every page: p46 = 85/86,
p47 = 87/88, p48 = 89/90, p49 = 91/92, p50 = 93/94, p51 = 95/96 (all (col + 7)/2). Second printing corners: w2 p47 = 85/86,
p48 = 87/88, p49 = 89/90, p50 = 91/92, p51 = 93/94, p52 = 95/96 (all (col + 9)/2). Columns 86A (below *auctor est.*, which stint 2 did
not collate) to 95B were collated word by word at 300 dpi, and at 600 dpi at 88D. The TEI agrees with the first printing at every word.
There are no notes on pp. 46–51. Chunk 0008 ends at 95B *est autem genus hominis animal.* Book Two begins at the foot of p46, under
the head set across the page (§ Scan notes), and the English carries the bare anchors [0085], [0085D] and the second [0086D] where the
Latin has them.

**Apparatus fired in chunks 0005–0008: 1 `[cj:]` (0005 s5 of p4) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 2** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 91C *illice*, 91D *evemplo*, both E11).

### Conventions added

- ***in eo quod quid sit*** = "in respect of what it is"; ***in eo quod quale sit / est*** = "in respect of of-what-quality it is"; *qualis
  est …?* = "of what quality is …?" (C6 7789, stint 3 crux 6, adopted). *quantus sit homo* = "how great man is".
- ***supponere*** = "to place under" (*cui supponitur species* "to which species is placed under", keeping Porphyry's dative frame);
  *subjectum / subjectus* = "subject"; *collocare* = "to set".
- ***singularitas / pluralitas*** = "singularity / plurality"; *individuus* (adj.) = "individual"; *particularitas* = "particularity";
  *accidentia communiter* = "accidents commonly" (§0); *proprie alicui* = "properly to something".
- ***habitudo*** = "habitude" (ORCHESTRATOR 2026-12-04: was "relation"; reconciled to C6 7789, the glossary of record; 17 instances swept in 0006 and 0012, one per Latin *habitud-*; *relatio* stays "relation"); *cognatio* = "kinship"; *societas* = "fellowship"; *collectio* = "collection"; *procreans* = "the
  procreator", *generans* = "the begetter"; *patria* = "fatherland"; *principium* = "beginning" (the four *principia*/causes at 88D as
  well: "beginnings"); *causa effectiva* = "effective cause".
- ***descriptio*** = "description", *describentes / diffinientes* = "describing / defining" (cited words, italic at 0007 s4);
  *informatio* = "informing"; *depictio* = "depicting"; *character* = "character".
- **Names** as printed: *Orestes, Tantalus, Pelops, Atreus, Agamemnon, Hylus* (acc. *Hylum*), *Hercules, Pindarus* Pindar, *Plato,
  Romulus, Cecrops, Cecropidae, Scipio, Scipiadae*. Greek forms of name are not normalized.
- **Cited words** (*probably*, *rationally*, 0005 s3, s5, s8) are italic, as stint 2. Words answered to a question inside a lemma (0008
  p2 s8–s10 *rational*, *black*, *animal*) stay roman, because the lemma is italic and italic cannot be nested.

### Cruces

1. **0005 p4 s5 (87A) *Praeterea illa semper propria putanda sunt, quae si auferat quis caetera perimuntur, illa posteriora …* →
   `[cj:]`.** Both printings print *propria* (p47; w2 p48). The sentence sets *illa … illa posteriora* against each other, and the
   paragraph ends by drawing the conclusion in those very terms: *prior est igitur natura generis, posterior caeterorum* (s9). The
   faithful "those things are always to be thought proper" is a real word in the wrong pair and misleads (it reads as the predicable
   *property*). Marker: `[cj: *propria*; read *priora*, "prior"]`. The printed word keeps its English ("proper").
2. **0005 p2 s3–s4 (86C) *apud Boetium et apud Alexan.*** Both printings (p46; w2 p47). The name is printed *Boetium*, which a reader
   takes for Boethius himself citing himself. It is very probably Boethus (of Sidon), the Peripatetic commentator, beside Alexander.
   The English keeps the printed name, "Boetius", and expands the printed abbreviation *Alexan.* to "Alexander" (§0 Persons). No marker:
   the grounds are not internal to the Latin.
3. **0005 p2 s2 (86B) *Cum mediocritatem … promittit …, animum lectoris invitat ut vero acquiescat ac sileat ad id quod picturus est,
   Peripateticorum auctoritate confirmat.*** As printed on both printings (p46; w2 p47): two main verbs in asyndeton after the *cum*
   clause. Rendered as it stands, with the plate's commas. *vero* is read as the dative "to what is true". *picturus* "is going to
   depict" is kept; *dicturus* "is going to say" would be easier, but *depictio* is Boethius's own figure for a description at 91C
   (0007 s6). No marker.
4. **0005 p2 s5 (86C) *quod nos scilicet in translatione, quod ait λογικώτερον ita interpretari, ut rationabiliter diceremus,
   omisimus*.** Construed: "which we omitted to interpret so that we should say *rationally*", the inner *quod ait λογικώτερον* being
   "where he says λογικώτερον". The Greek words at 86C are as stint 1 recorded (§ Scan notes).
5. **0006 p6 s3 (88D) *Quoniam enim omne quod nascitur et sit in loco ac tempore est*.** Our scan (p47, read at 600 dpi: a round *s*)
   prints *sit*; the second printing (w2 p48) prints *fit*, which matches *natum factumve* in the next clause. *sit* construes ("which
   is born and is"), so under E11 nothing is patched and the English follows the plate: "everything which is born and is, is in place
   and time". The same sentence ends *habere principium* with **no point** on our scan (600 dpi) before 89A *Horum omnium* (w2 sets
   *principium.*). The English supplies no point: "as its beginning [0089A] Of all these" (Pattern 8).
6. **0006 p6 s17 (89D) *ut in Romanorum genere Scipiadarum genus, natura cum sunt Romani Scipiadae sunt*.** Both printings. Read as
   "since by nature the Scipiadae are Romans"; *nam cum* ("for since …") may have been meant. The English is not misled either way, so
   no marker.
7. **0006 p6 s11 (89B) *dicens, hanc esse promptissimam generis significationem, quae a procreante deducta sit*** is the *hoc esse A
   quod B* idiom: "saying that what is derived from the procreator is the readiest signification of genus" (ruling). **0007 s1 *hoc
   enim solum est quod substantiam monstrat*** likewise: "for what shows substance is this alone".
8. **0007 s3 (91B) *idcirco rejectis caeteris de hoc genere quo maxime apud philosophos sermo est, quod etiam describentes
   assignaverunt ea descriptione quam subter annexuit.*** Both printings (p49; w2 p50). The main clause has no verb (*tractat* or the
   like is understood). The English supplies none: "therefore, the rest being rejected, about this genus, about which there is most
   talk among the philosophers, which also, describing it, they assigned by that description which he has attached below." The
   parenthesis *tunc enim … agnoscimus* is set between commas on the plate and in the English.
9. **0007 s5 (91C) *illice*.** Our scan (p49) prints the non-word *illice*, as the TEI; w2 p50 prints *illico*. E11: the English renders
   "at once"; pending TEI patch toward *illico*; no marker.
10. **0007 s9 (91D) *evemplo*.** Our scan (p49) prints the non-word *evemplo*, as the TEI; w2 p50 prints *exemplo*. E11: the English
    renders "by an example"; pending TEI patch; no marker. **0007 s10 *Sit enim nobis*** (plate, TEI) against w2 p50 *Si enim nobis*:
    the plate construes and is kept.
11. **0007 s13 (92B) *Et quoniam generis haec diffinitio est*.** Boethius has just insisted (s4–s6) that Porphyry gives a description,
    not a definition, and here calls it *diffinitio*. Both printings. Rendered "definition", as printed; no marker (loose usage, as at
    s14 *haec … diffinitio* of animal's own definition).
12. **0008 s5 (93A) *plurimos habet individuos equos de quibus praedicantur*.** Plural verb where the subject (*equus*) is singular;
    both printings (p50; w2 p51). Rendered "of which they are predicated"; *praedicatur* may have been meant. The sense is not changed.
13. **0008 s7 (93B) *homo enim sedit, simia sedet*.** Perfect *sedit* beside present *sedet*, on both printings. Rendered "a man has
    sat, an ape sits".
14. **0008 s16 (94B) *praedicantur. alia quidem*.** The plate sets a full stop and then lower-case *alia* (w2 p51 a comma). Kept:
    "it is. some indeed …" (Pattern 8). The clause before it (*eorum vero quae … praedicantur*) is the genitive frame of what follows.
15. **0008 p2 s5 (95A, lemma) *A differentia vero ab iis quae communiter sunt accidentia differt genus*** and **s6 *differentias autem et
    communiter et accidentia non respondebimus*.** Both printings (p51; w2 p52). The first lacks a connective between the two *ab*
    phrases ("from difference, from those which are commonly accidents"); the second has one *et* too many against the lemma's own
    *differentiae, et communiter accidentia* (s5). Both are rendered as printed: "but differences and commonly and accidents we shall
    not answer". Neither changes a polarity, so no marker.
16. **0006 p3 and p4 s3, s6–s7 (87C–88C), the first signification.** Porphyry's *Genus enim dicitur et aliquorum … ad unum aliquod et
    ad se invicem collectio* is "genus is called both the collection of certain things … to some one thing and to one another", so
    that Boethius's grammatical analysis (the first *et* = "both"; *collectio* understood again with *ad se invicem*: hyperbaton and
    zeugma) still has its object in the English. *dicitur* in this definitional sense is "is called"; *Romanorum dicitur genus* "the
    genus of the Romans is spoken of".
17. **0006 p6 s3 (88D) *quarta quamobrem geritur*** = "the fourth, that for the sake of which a thing is carried on" (the final cause);
    *effectiva* = "effective" (the efficient cause), as Boethius names them.
18. **0007 p2 (92C, lemma) *ut Socrates, et hic et hoc*** = "as Socrates, and this one and this": the Latin pronouns are masculine and
    neuter, which English cannot show.
19. **Column anchors that cannot sit at their Latin word in English order:** 0005 p1 [0086B] (*propositis [B] probabiliter*) stands
    before "probably"; p4 s2 [0086D] (*jure [D] factum*) after "to have been done"; p4 s4 [0087A] (*et [A] species*) after "has
    both"; 0006 p7 [0090A] (*uniuscujusque [A] generationis*) "each one's [0090A] generation"; 0008 p1 s1 [0092D] before "he does it".
20. **Second-printing differences noticed in passing (w2; the plate is our base, the TEI agrees with the plate, nothing patched):** 86C
    *de his, est de generibus* (no *id*) and *ad de propositis* for *ac de* (w2 p47); 88D *fit*, *principium.* (w2 p48, crux 5); 90A
    *devidentes* (w2 p49, broken); 91C *illico*, 91D *exemplo* (cruces 9–10), *Si enim* (w2 p50); 94B *praedicantur,alia* (w2 p51); 95B
    *et qualis et corvus* for *qualis est corvus* (w2 p52). Broken sorts on our scan with a clean TEI: 86C *Lenge* (*Longe*), 86D *se l*
    (*sed*), 94C *in ec* (*in eo*).

### Polarity read (chunks 0005–0008)

| Site | Latin | English |
|---|---|---|
| 0005 p2 s1 | *ne … daretur* | lest … should be imputed |
| 0005 p2 s6, s7 | *non praeter opinionem; ut praeter opinionem … non sit* | not outside the opinion; that it is not outside the opinion |
| 0005 p4 s2 | *ipsum vero non clauditur* | but is itself not enclosed |
| 0005 p4 s3 | *nequeat* | cannot |
| 0005 p4 s6 | *non manebit* | will not remain |
| 0005 p4 s8 | *non recedit* | does not recede |
| 0006 p2 s1 | *non est simplex* | is not simple |
| 0006 p2 s2 | *neque …, neque …, neque …, nec …, nec; non simpliciter* | neither …, nor …; not simply |
| 0006 p2 s3 | *ne solum* | lest … alone |
| 0006 p4 s4 | *Hoc vero minime est* | But this is in no way so |
| 0006 p4 s5 | *non est putandus …, sed* | he is not to be thought …, but |
| 0006 p6 s10 | *ne videretur* | lest … should seem |
| 0006 p6 s15 | *non in multa diffundi; nonnisi* | not be spread into many; not otherwise than |
| 0006 p6 s16 | *non quaerit, sed; nullam vim nisi* | does not seek, but; no force except |
| 0006 p8 s2 | *non de se …, sed* | not of himself, but |
| 0007 s1 | *non demonstrat, sed tantum* | does not show, but only |
| 0007 s2 | *non … monstrat, sed tantum* | does not show …, but only |
| 0007 s4 | *non diffinientes; non poterit; non quasi genus, sed* | not *defining*; will not be able; not as a genus, but |
| 0007 s5 | *non in eo quod genus est …, sed; habere non posse* | cannot … in that it is a genus, but; cannot have |
| 0007 s6 | *nullo modo potuisset; non haberet; non diffinitionem* | could in no way; would not have; not a definition |
| 0007 s7 | *nisi* | unless |
| 0007 s10 | *nec qualibet mediocri re, sed; non enim quidquid …, mox; non enim si …; non ad substantiam* | and not by some middling thing, but; it is not whatever you ask that … at once; for if … will not be answered; not to substance |
| 0007 s11 | *ne huic quidem; nisi* | not even to this; unless |
| 0007 s14 | *non tanquam; non … de re ipsa …, sed* | not as though; we do not … of the thing itself, but |
| 0008 s2 | *non omne scamnum; nec album; non potest* | not every bench; nor the white; cannot |
| 0008 s3, s7 | *non proprie* | not properly |
| 0008 s7 | *non est communiter* | is not commonly |
| 0008 s13 | *alia minime; de nullis* | others in no way; of none |
| 0008 s16, s18 | *alia minime; minime specie differentibus* | others in no way; in no way differing in species |
| 0008 s20, s21 | *non in substantia* | not in substance |
| 0008 s24 | *Non … festinabat, sed tantum* | he was not … hastening, but only |
| 0008 p2 s2 | *non tamen …, sed numero; non specie …, sed numero* | yet not …, but in number; not in species, but in number |
| 0008 p2 s3, s4 | *non numero solum; non de una solum …, sed* | not in number only; not of one only, but |
| 0008 p2 s5–s7 | *non tamen …, sed potius; non respondebimus; Non …, sed magis* | yet not …, but rather; we shall not answer; not …, but rather |

No negation was dropped, added or moved. The one `[cj:]` (crux 1) is additive: the printed word keeps its English sense, with the
conjecture beside it. Two sentences have the *hoc esse A quod B* shape (crux 7), and both are given subject-first. No doubled negative
occurs in 86B–95B.

## Stint 4 (chunks 0009–0011)

**Stint 4 (C9d, Opus, 2026-12-04).** This stint translated chunks **0009–0011** (cols 95B–102B, 3,063 Latin words by the chunk counts:
0009 1,486, 0010 267, 0011 1,310). It read §0–§4 and the stint 1–3 cruces first and keeps them. Corners were read first on every page:
p51 = 95/96, p52 = 97/98, p53 = 99/100, p54 = 101/102 (all (col + 7)/2). Second printing corners: w2 p52 = 95/96, p53 = 97/98, p54 =
99/100, p55 = 101/102 (all (col + 9)/2). Columns 95B (below *genus hominis animal.*) to 102B (*non etiam genus.*) were collated word by
word at 300 dpi, and at 600 dpi at 101B and 102A. The TEI agrees with the first printing at every word but two (cruces 2–3). There are no
notes on pp. 51–54. Book Three begins at the foot of p52 under the head set across the page (§ Scan notes): the English carries the bare
anchor [0097] and then [0097D], [0098D], [0099A], [0099B] where the Latin has them. Chunk 0011 ends at 102B with the lemma's *non etiam
genus.*; the rest of col. 102 is stint 5's.

**Apparatus fired in chunks 0009–0011: 0 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 2** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 99A *ordinem, collocavit*, 100A *obsecuritatem*).

### Conventions added

- ***ad aliquid praedicari*** (0010 p2 s1, s4; 0011 p6 s1) = "to be predicated to something". This is relative predication in general,
  glossed by Boethius himself (*ad aliquid … id est ad speciem*), not the category's name, so it is not C6's "relation" (cf. C6 crux 14 on
  *ad aliquid esse*). *relatio* (0010 s5) = "relation".
- ***gladius / ensis*** = "sword / brand" (0009 s14): two words for one thing, which is the example's point, so they are kept apart.
- ***imperium*** = "rule" (0011 p1 lemma *digna est imperio*, p2 s5 *imperio esse aptum*).
- ***notio*** = "notion"; ***notior*** = "more known"; ***abuti*** = "to use" (0011 p4 s4 *abusus est vocabulo* "he used the word"; no
  pejorative sense is in play).
- **Cited words** stay italic, as stints 2–3: *rather* (0009 s26, Boethius's discussion of Porphyry's *magis*), *of each one* (0011 p2 s3,
  *uniuscujusque*).
- **Names** as printed: *Cicero, Demosthenes* (0011 p8 s10). The printed *Cicerone* is kept as "Cicero": §0's "Marcus Tullius" rule governs
  where Boethius writes *Marcus Tullius*, and it does not rename a printed *Cicero*.

### Cruces

1. **0009 p1 s18 (96D) *et de Socrate, et de Platone, et caeteris de sub hominis nomine continentur*.** Both printings print *de sub*
   (p51; w2 p52, which also has *continetur*). The clause has no relative, so it does not construe as it stands: *qui sub* or *quae sub*
   may have been meant, or *de sub* "from under" (a late compound) with the relative lost. Every printed word is real and the English does
   not invert anything, so there is no marker. It is rendered as printed: "and of the others from under the name of man are contained".
2. **0010 p2 s3 (99A) *in quo eum ordinem, collocavit quem*.** Neither printing sets the TEI's comma (p53; w2 p54). The English has none.
   Pending TEI patch (punctuation only), no marker.
3. **0011 p2 s7 (100A) *propter obsecuritatem ejus*.** The TEI's non-word is a digitization fault: the plate (p53) and w2 p54 both print
   *obscuritatem*. The English renders "obscurity". Pending TEI patch, no marker.
4. **0011 p9 s5 (102A, lemma) *ad aliud sumpta. Sit autem*.** Our scan (p54, 600 dpi) prints *sumpta Sit* with **no point**, while the TEI and
   the second printing (w2 p55) print *sumpta. Sit*. Without the point, two sentences of the lemma run together and the capital *Sit*
   is left stranded, so under E11 the English follows the printing that construes (the TEI's), and nothing is patched. Contrast stint 3
   crux 5 (88D *principium* with no point), where the TEI agreed with our scan and the plate was kept.
5. **0011 p2 s1 (99B) *longae autem plures esse manifestum est*.** Both printings (p53; w2 p54). *longae* is the medieval *ae* spelling of
   *longe* (Pattern 9): "it is manifest that there are far more". No marker.
6. **0011 p1 (99B, lemma) *primum quidem species digna est imperio*.** The line quoted (Euripides, though Porphyry does not name him) uses
   *species* for beauty of form, and Boethius's whole point is that this is a different signification of the same word (p2 s1–s5: the
   *species accidentis* by which a man is called *imperio aptum*). So the English keeps the word, "first indeed species is worthy of rule",
   as stint 2 kept *necessarius* through its senses (stint 2 crux 14). *forma* in the same lemma stays "form" (§0).
7. ***hoc esse A quod B* sentences, given subject-first under the ruling.** 0011 p4 s1 *dicens id esse genus quod de pluribus … praedicaretur*
   "saying that what is predicated of many … is genus"; p8 s3 and s4 *id esse speciem quod sub genere ponitur* "that what is placed under
   genus is species" (twice) and *id esse speciem de qua genus … praedicetur* "that that of which genus is predicated … is species" (twice).
   The *dicitur A quod B* sentences have the same shape and are given the same way: 0009 p3 s2 *dicitur individuum quod omnino secari non
   potest* "what cannot be cut at all is called individual" (three members), 0011 p2 s3 *haec enim secundum accidens dicitur, quae cuique
   individuo forma est* "for what is the form of each individual is said according to accident", and the lemma 0011 p1 *dicitur autem
   species, et ea quae est sub assignato genere* "but what is under the assigned genus is also called species".
8. **Definitions with a noun subject are NOT that idiom, and keep the noun first:** 0009 p1 s5, s16, s17 *genus est quod …*, *species est
   quod …*; 0011 p4 s1 *speciem esse quae sub genere ponatur* "that species is what is placed under genus"; p7, p8 s10 *Species est quod /
   quae …*; p8 s7 *haec autem species est ea quae …* "this species is that which …". ⚠ **0009 p5 s3 shows why the distinction matters:**
   *dictum est enim genus esse quod de pluribus … praedicatur* "it was said that genus is what is predicated …", then converted, *quod de
   pluribus … praedicetur, id genus esse* "what is predicated … that is genus". Boethius is demonstrating conversion. Rendering the first
   member subject-first as well would make the two identical and lose the demonstration.
9. **0011 p2 s4–s5 (99D) *si perspexeris. Species est ea quae substantialem determinat qualitatem*.** The plate (p53) sets a full stop after
   *perspexeris*, so the *ut … si perspexeris* clause closes s4, and s5 begins *Species est ea quae*. Its implied subject is humanity
   ("[humanity] is the species which determines …"). The English keeps the plate's stop and supplies no subject: "Species is that which
   determines substantial quality:".
10. **0009 p1 s24 and s26 (97A–B) *hoc magis quaestioni occurrit hujusmodi … Quod ergo dictum est magis*.** The second *magis* of s24 may be
    the adverb ("this rather meets a question") or the cited word ("this *rather* meets a question"), and s26 shows Boethius is
    discussing the word. The English keeps s24 as ambiguous as the Latin, "this rather meets a question of this kind", and italicizes
    *rather* only in s26, where *dictum est magis* makes it a cited word.
11. **0009 p2 (97B–C, lemma) *Quare genus de pluribus praedicari dividit ipsum … de differentibus vero specie, separat eumdem … in eo autem quod
    quid sit praedicari, dividit*.** The infinitive clauses are the subjects; the second leaves *praedicari* understood. English cannot
    carry the ellipsis, so it repeats the gerund: "genus's being predicated of many divides it …; but its being predicated of things
    differing in species separates the same …; but its being predicated in respect of what it is divides it …".
12. **0009 p1 s19 (96D–97A) *et de iis quae sub illa sunt individuis, differentiae atque accidentis discrepantia a genere una separatione
    concluditur*.** The plate (p51–p52) runs a new statement on after a comma. Kept (Pattern 8): "…, the discrepancy of difference and of
    accident [0097A] from genus is concluded in one separation". w2 p52 prints *differentia* (nominative), which does not construe with
    *discrepantia*; our scan's genitive *differentiae* does, and the TEI has it.
13. **0009 p1 s8 (95D) *non differat? sed ita intelligendum est*.** The plate's `?` before lower-case *sed* is kept: "a unity does not differ
    in number from a unity? but what has been said …" (Pattern 8; stint 1 §1).
14. **0009 p4 (98B, lemma) *Nihil igitur neque superfluum, neque minus continet*.** *nihil … neque … neque* is emphatic, not cancelling.
    Kept literal under ruling 2, "contains nothing, neither superfluous nor less"; the English does not flip, so there is no `[cj:]`.
15. **0010 p2 s2 (97D) *diversa est in suis naturis eorum consideratio atque discretio, diversa in permistis*** is elliptical: "diverse in
    their own natures, diverse in things mixed". Kept. *quod differentia speciem contineret* "since difference contained species" keeps the
    imperfect subjunctive of a reported reason.
16. **0011 p3 (100A–B, lemma) *Quod si etiam genus assignantes speciei meminimus, dicentes quod … in eo quod quid praedicatur, et speciem
    dicimus …*.** The *et* is "also": "But if, assigning genus too, we made mention of species, saying what is predicated …, we also say …".
    The lemma's *in eo quod quid* has no *sit*, and the English has "in respect of what" without one (as at 0009 p2).
17. **0011 p7 s2 (101A, lemma) *haec quidem assignatio specialissima est*** is literal: "this assignment indeed is most special" (it is the
    assignment of the most special species).
18. **0011 p8 s10 (101C) *quae magis species ac specialissima dicitur*.** The relative is feminine and could take *descriptio* or the
    species it describes. Kept literal: "which is called more species and most special".
19. **Column anchors that cannot sit at their Latin word in English order:** 0009 p1 s8 [0096A] (*dum numerantur [A] differentibus*) stands
    after "differing while they are numbered"; s10 [0096B] (*vel alicui [B] idem esse*) after "to be the same as something"; 0010 p2 s3
    [0099A] (*etiam [A] consentiret*) "he would also [0099A] agree".
20. **Second-printing differences noticed in passing (w2; the plate is our base, the TEI agrees with the plate, nothing patched):** 96D
    *continetur* for *continentur*, *dicpitur* (broken), *differentia* for *differentiae* (crux 12) (w2 p52); 99B lemma *Specie autem
    dicitur* for *Species*, *confuderet* (w2 p54); 100A *praetermissa que* (split), *adjecirous* (broken) (w2 p54); 102A *sumpta.* (crux 4,
    w2 p55). Broken or inked sorts on our scan with a clean TEI: 96C *diversi* (blotted *d*), 97A *sit ,minime* (speck), 101B *ponitur,*
    (a comma with a stray speck above it; w2 p55 a clean comma). Our italic *t* is *l*-shaped (*esl* for *est*): 102A *animali*,
    *animalum* are *animati*, *animatum*, as the TEI.

### Polarity read (chunks 0009–0011)

| Site | Latin | English |
|---|---|---|
| 0009 p1 s3 | *non tamen de differentibus specie, sed numero* | yet not of things differing in species, but in number |
| 0009 p1 s4 | *habere non poterit; genus non species* | will not be able to have; a genus, not a species |
| 0009 p1 s6 | *a se non specie disjuncta* | not disjoined from one another in species |
| 0009 p1 s7 | *non differt, neque …, nec nisi numero* | it does not differ, nor …, nor … except in number |
| 0009 p1 s8 | *specie non differunt; non differat; non eadem unitas; non fit; nisi … nisi …, non facies* | do not differ in species; does not differ; not the same unity; does not happen; unless … unless …, you will not make |
| 0009 p1 s9 | *non de specie; non numero solo* | not in species; not in number alone |
| 0009 p1 s11, s12 | *non necesse est* | it is not necessary |
| 0009 p1 s14 | *nihil … aliud; sed nec specie …; nec genere* | nothing at all other; but neither … in species; nor in genus |
| 0009 p1 s16 | *non solo numero* | not in number alone |
| 0009 p1 s18 | *neque eam relinquit, nec transit; non de una tantum specie* | does not leave it, nor pass over; not of one species only |
| 0009 p1 s20 | *minime praedicantur; sed non in eo quod quid sit* | are in no way predicated; but not in respect of what it is |
| 0009 p1 s24 | *non in eo quod quid sit …, sed magis* | not in respect of what it is, but rather |
| 0009 p1 s25 | *non quale sit, sed quid sit; non videtur* | not of what quality it is, but what it is; is not seen |
| 0009 p2 | *non in eo quod quid …, sed* | not in respect of what, but |
| 0009 p3 s2 | *secari non potest; dividi nequit; non convenit (twice)* | cannot be cut; cannot be divided; does not agree (twice) |
| 0009 p3 s4 | *de nulla alia specie; non de specie differentibus* | of no other species; not of things differing in species |
| 0009 p3 s5 | *proprium vero et species minime* | but property and species in no way |
| 0009 p4 | *Nihil … neque …, neque* | nothing, neither … nor (crux 14) |
| 0009 p5 s1 | *non sit aequalis; non necesse est; non pervenit* | is not equal; it is not necessary; does not reach |
| 0009 p5 s2 | *minime; nemo … potest* | in no way; no one can |
| 0009 p5 s3 | *neque … neque; nec plus nec minus* | neither … nor; neither more nor less |
| 0010 p2 s1 | *non potest; si … nesciatur* | cannot; if it is not known |
| 0010 p2 s2 | *non aequum erat* | it was not fair |
| 0010 p2 s4 | *non potest … nisi; nec … nisi; nisi generis non est; non potest nisi; nec vero* | cannot … unless; nor … unless; is not, unless of a genus; cannot … unless; nor indeed |
| 0011 p2 s1 | *non esse … simplicem; ne … confunderet* | is not simple; lest he should confuse |
| 0011 p2 s3 | *non ex …, sed* | not from …, but |
| 0011 p2 s4 | *non est quasi …, sed* | is not as though …, but |
| 0011 p4 s4 | *fieri nequit; non debuit* | cannot come about; he ought not |
| 0011 p4 s5 | *non fuit apponendum* | was not to be applied |
| 0011 p6 s3 | *non fuit relinquendum; neque … transeunt* | was not to be left out; and do not pass over |
| 0011 p7 s2 | *non etiam genus; non specialissimarum* | not also genus; of those not most special |
| 0011 p8 s2 | *non ita; neque … transit* | not so; and does not pass over |
| 0011 p8 s7 | *nunquam genus est; minime praedicatur* | is never genus; is in no way predicated |
| 0011 p8 s8 | *sed non de specie differentibus; non erit genus* | but not of things differing in species; will not be the genus |
| 0011 p8 s9 | *non praedicetur; nec … tenere* | is not predicated; and not to hold |
| 0011 p8 s10 | *non specie, sed numero* | not in species, but in number |
| 0011 p8 s11 | *non specialissimas* | not most special |
| 0011 p9 s3, s4 | *non est aliud aliquod; non est alia aliqua* | there is not some other (twice) |
| 0011 p9 s8 | *non autem etiam genus …, sed solum species* | but not also the genus …, but only species |
| 0011 p9 s9 | *non etiam genus* | not also genus |

No negation was dropped, added or moved. No marker was fired. The one doubled negative (0009 p4 *Nihil … neque … neque*) is emphatic and
the English does not flip (crux 14), so ruling 2 gives no `[cj:]`. The *hoc esse A quod B* sentences are given subject-first (crux 7); the
definitions with a noun subject keep it first (crux 8). **Cruces this stint: 20.**

## Stint 5 (chunks 0012–0014)

**Stint 5 (C9e, Opus, 2026-12-04).** This stint translated chunks **0012–0014** (cols 102B–111C, 3,736 Latin words by the chunk counts:
0012 1,581, 0013 848, 0014 1,307). It read §0–§4 and the stint 1–4 cruces first and keeps them. Corners were read first on every page:
p54 = 101/102, p55 = 103/104, p56 = 105/106, p57 = 107/108, p58 = 109/110, p59 = 111/112 (all (col + 7)/2). Second printing corners: w2
p55 = 101/102, p56 = 103/104, p57 = 105/106, p58 = 107/108, p59 = 109/110, p60 = 111/112 (all (col + 9)/2). Columns 102B (below the lemma's
*non etiam genus.*) to 111C (the lemma ending *quod commune est.*) were collated word by word at 300 dpi, and at 600 dpi at 102D, 105B
and 110C. There are no notes on pp. 54–59. Chunk 0014 ends at 111C; *Dividere enim est* below it is stint 6's.

**Apparatus fired in chunks 0012–0014: 1 `[cj:]` (0012 p1 s12) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 3** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 102D *species;*, 105B *contincatur*, 110C *usque ac*).

### Conventions added

- **Figure f01** (0012 ⟦p2⟧) is rendered exactly as §1 lists it, item for item, in the TSV order:
  `[fig: f01 | Substance (Substātia) · Corporeal · Incorporeal (Incorpo-rea) · Body · Animate (Animatū) · Inanimate (Inanima-tum) ·
  Animate body (Corpus animatū) · Sensible · Insensible (Insensi-bile) · Animal · Rational (Ratiōale) · Irrational (Irratio-nale) ·
  Rational animal · Mortal · Immortal (Immor-tale) · Plato · Man · Virgil (Virgilius) · Socrates. · Cicero. · Cato.]`. The plate's
  labels were read in the woodcut (p55) and agree with the TSV; the three names under the root keep their printed points.
- ***praeponere / supponere / superponere / praeesse*** = "to place before / to place under / to place over / to be over";
  *praepositio / suppositio* = "placing before / placing under" (0013 s3). *superveniens / supraveniens* = "coming over" (both spellings
  are printed; one English). *subjicere* = "to subject"; *subditur* "is subjected".
- ***ens / entia*** = "being / beings" (C6). Where Boethius names the WORD (*ab eo quod dicimus est*, *esse praedicatur*) the cited word
  is italic: *is*, *to be* (as stint 1's *is*). At 0014 s7 *Graeco quidem sermone ὄν Latine ens appellaverunt* the Greek is kept as
  printed and the Latin word is kept in Latin, *ens*, because the sentence is about the two words (stint 2 kept *necesse* the same way).
- ***ad aliquid*** in the list of the ten genera (0014 s8) is the category's name, "relation" (§1, 75B), not stint 4's "to something".
- ***atomus*** = "atom" (the indivisible individual, 0013 s7). *phoenix* "phoenix". *Coelus / Coelum* = "Coelus" (name as printed);
  *Ophion* "Ophion"; *Saturnus* "Saturn"; *Jupiter / Jovis* "Jupiter / Jove" as printed; *veteres theologi* "the old theologians".
- ***collectivus / divisivus / adunativus*** = "collective / divisive / unitive" (C6). *disciplina* "discipline" (§0).
- **A book title inside an italic lemma** (0013 p3 s2 *in praedicamentis*) is set roman, since italic cannot be nested (stint 3's rule for
  cited words in a lemma): "*as has been said in the* Predicaments, *ten first genera*". In the exposition (0014 s24) it is italic as
  usual.

### Cruces

1. **0012 p1 s12 (103A) *reliqua vero pars, id est, species, continet inanimatum et sensibile corpus* → `[cj:]`.** Both printings print
   *inanimatum* (p55; w2 p56). The same sentence has just placed animal *under animate body* (*sub animato corpore, animal ponitur*) and
   made it by adding *sensible* to *animate body*; the woodcut that the sentence introduces sets *Corpus animatū* over *Animal*; and 104A
   says *animatum vero sensibile animal est*. "Contains inanimate and sensible body" asserts the opposite of all of these. Marker:
   `[cj: *inanimatum*; read *animatum*, "animate"]`, after the printed word, which keeps its English. ⚠ The other repair the context
   allows, *animatum et insensibile* (the remaining part of animate body = insensible animate body), would change two words; the
   one-word reading fits *continet* ("the species contains animate and sensible body") and is the one the marker gives. Polarity: this
   is a reversal of *animatum*, not of a negation.
2. **0012 p1 s7 (102D) *quae sunt generalissima. et species*.** Our scan (p54, 600 dpi) shows a point before lower-case *et*; w2 p55 and
   the TEI print a comma. The point cuts a sentence in two before a lower-case word and is most probably a comma whose tail the 1-bit
   image lost. Under E11 the English follows the comma (the TEI's reading, which construes). Nothing is patched.
3. **0012 p1 s7 (102D) *collatae sunt species; inferioribus*.** Both printings print a comma (p54, 600 dpi; w2 p55); the TEI's semicolon
   is in neither. Pending TEI patch, punctuation only, no marker. The English has a comma.
4. **0012 p4 s3 (105B, lemma) *ut quae ab illis contincatur*.** Our scan (p56, 600 dpi) prints the non-word *contincatur*, as the TEI;
   w2 p57 prints *contineatur*. E11: the English renders "as what is contained by them"; pending TEI patch; no marker.
5. **0014 p2 s2 (110C, lemma) *quapropter usque ac specialissima a generalissimis descendentes*.** Our scan (p58, 600 dpi) prints *ac*, as
   the TEI; *usque ac* does not construe. w2 p59 prints *usque ad*. E11: the English renders "as far as the most special"; pending TEI
   patch; no marker. (w2 p59 in turn prints *usque enim eorum* where ours and the TEI have *neque enim eorum* in s3: there ours construes
   and is kept.)
6. **0013 p2 s10 (107C) *Si igitur una eorum perierit, et ad unitatem speciei redacta fuerit, ratio generis genus esse non poterit*.**
   Both printings (p57; w2 p58). The nominative *ratio* gives no clean sense ("the account of genus will not be able to be a genus");
   *ratione generis* ("by the account of genus, it will not be able to be a genus") is very probably meant. Every printed word is real
   and no negation is moved, so there is no marker. Rendered as printed.
7. **0014 p3 s5 (111A) *suprema quidem genera et subalterna et species easque specialissime nuncupantur*.** Both printings (p59; w2 p60).
   *easque* is accusative and *specialissime* an adverb, so the clause does not construe; *eaeque quae specialissimae* ("and those which
   are called most special") is probably meant. Rendered as printed, with the verb kept finite: "and the species, and these are named
   most specially:". No marker (no polarity in play).
8. **0014 p3 s6 (111A) *Plato magis a generibus quam a speciebus idem specialissimis praecipiebat facere sectionem*.** Both printings
   (p59; w2 p60). *idem* may be the nominative "the same (Plato)", or a slip for *id est* ("that is, the most special"). Rendered as
   printed, "rather from genera than from species, the same most special ones". No marker.
9. **⚠ Glossary flag for the orchestrator: *habitudo*.** Stint 3 adopted *habitudo* = "relation" (§ Stint 3 Conventions), and this stint
   keeps it through the lemma *duas habent habitudines* and Boethius's exposition (0012 p4–p5: *una habitudo*, *utraque habitudine*,
   *praepositi habitudinem*). But C6, the glossary of record, renders the same word in the same Porphyry context "habitude" (7789
   stint 5 conventions), and stint 4 gave *relatio* "relation" too (0010 s5). One sweep settles it either way; this stint did not depart
   from the 7777 convention in force.
10. **The *hoc esse A quod B* sentences, given subject-first under the ruling:** 0012 p3 s5 *esse eas species specialissimas quae supra sola
    individua collocantur* "that the species which are set above individuals alone are most special"; p5 s1 *quod autem est species non
    habere sub se, id est his praeesse, quae …* "but what is for a species not to have under itself is to be over those things which …";
    0014 p3 s8 *eas esse specificas differentias, quibus species informantur* "that those by which species are informed are specific
    differences"; p4 s3 *divisivum enim est semper quod singulare est, collectivum autem et adunativum quod commune est* "for what is
    singular is always divisive, but what is common is collective and unitive". **Definitions with a noun subject keep it first** (stint 4
    crux 8): 0013 p2 s1 *generalissimum genus esse quod …*, s7 *speciem esse quae …*, s17 *Subalternum genus est quod …*; 0012 p1 s9
    *Quod igitur solum genus est, id dicitur generalissimum genus* already runs subject-first ("What is genus alone is called …").
11. **0012 p1 s6 (102D) *illa solum simplexque species est*.** The *-que* joins *simplex* to *solum*. Rendered "that alone, and simple, is
    species", so that both words stand.
12. **0012 p1 s12 (103A–B) *Deumque, solem, caeteraque coelestia corpora*.** The plate's commas are kept: "and God, the sun, and the other
    heavenly bodies" (the ancients called these God too). *quorum numerum pluralitas infinita non recipit* "whose number an infinite
    plurality does not receive".
13. **0012 p4 s1 (104D, lemma) *individuum enim est Socrates et Plato, et hoc album*.** The verb is singular; the English keeps the
    predicate first, "for an individual is Socrates and Plato, and this white thing", rather than make it plural. Porphyry's *homo, cum
    sit species* takes "it".
14. **0012 p5 s7 (106A) *plures de quibus praedicatur species fiunt*.** Read with *species* as predicate: "the things of which it is
    predicated become many species", which is the contrast with *non substantiae diversitate, sed accidentium multitudine*.
15. **0013 p2 s7 (107B) *nunc illud attendendum est (sicut paulo supra dictum est) speciei unum individuum potest subjectum esse*.** The
    Latin sets the content in asyndeton after *illud*; the English gives it after a colon, supplying no "that". The plate's `?` at the end
    of s7 (*praedicetur ?*) is printed and kept.
16. **0013 p2 s18 (108B) *Item Agamemnon Pelopides et Tantalides, cum …*** has no verb for its first member, on both printings. The
    English supplies none: "Likewise Agamemnon Pelopides and Tantalides, since …".
17. **0014 p1 s1 (108C) *Quoniam cum … posuit exemplum …, quem … ultimum posuit.*** A *quoniam* clause standing as its own sentence on the
    plate; the main clause follows only in s3 (*idcirco determinat*). Kept as printed: "Since, when …, he set down the example …, whom indeed
    he set last …".
18. **0014 p1 s8 (109A) *facere, pati quod vero occurrebat, quoniam de his omnibus esse praedicaretur.*** No point after *pati* on either
    printing or in the TEI. Kept (Pattern 8): "doing, undergoing but what met him, since *to be* was predicated of all these". *occurrebat*
    "met him" (the objection that came in his way); its main verb is s9's *discussit ac repulit*.
19. **0014 p1 s15–s16 (109C) *igitur homini vivo atque picto quibus … non potest convenire. Non est animal commune genus, sed tamen commune
    vocabulum dicitur, quod hoc nomen animal in vivo homine atque picto non ut genus, sed ut vox plura significans*.** Both members are
    verbless as printed (p58), and the English supplies no verb in either: "therefore to a living man and a painted one, to whom the
    definition … cannot agree." and "because this name animal, in a living man and a painted one, not as a genus, but as an utterance
    signifying many things:".
20. **0014 p1 s22 (110A) *Si igitur praedicatur, ens de omnibus praedicamentis*.** The comma is printed on both printings. Kept: "If,
    therefore, it is predicated, being, of all the predicaments, one is predicated also."
21. **0014 p3 s1 (110C–D) *saying: Supremorum generum numerum notum, esse decem enim praedicamenta …*** as printed (p58; w2 p59): an
    accusative-and-infinitive report with *esse* understood in the first member. "saying: The number of the supreme genera known, for that
    ten predicaments were found by Aristotle, which are to be set before all things in the place of genus." *praeferenda* "to be set
    before".
22. **0014 p3 s9–s10 (111B) *Cum igitur dividimus animal rationale atque irrationale, … caeteraque genera talibus differentiis, quae
    subjectas species informent. Plato censuit esse dividenda …*** The plate's full stop falls between *caetera genera* and the verb that
    governs them (*esse dividenda*). Both sentences are rendered as printed, with no "into" supplied before *rationale*.
23. **0014 p4 s3 (111C, lemma) *participatione enim speciei, plures homines, sunt unus homo, in particularibus autem et singularibus, unus
    et communis, plures*.** The plate's commas are kept, and the second member stays verbless: "for by participation in the species, many
    men, are one man, but in particulars and singulars, the one and common, many".
24. **Column anchors that cannot sit at their Latin word in English order:** 0012 p1 s11 [0103A] (*quoque [A] praedicamentis*) "in the
    other [0103A] predicaments too"; p1 s12 [0103B] "this [0103B] world"; p3 s3 [0104B] (*nihil aliud sit [B] quam*) "nothing other [0104B]
    than"; p3 s5 [0104C] (*dicuntur [C] esse*) "are said [0104C] to be species"; 0013 p2 s1 [0107A] (*speciem non [A] esse*) "not [0107A]
    to be a species"; s6 [0107B] after "a genus of species,"; s8 [0107C] (*superius [C] pauca*) "above [0107C] a few things"; 0014 p1 s3
    [0108D] (*sui [D] nominis*) "of their [0108D] name"; s7 [0109A] (*Graeco [A] quidem*) "the Greek [0109A] tongue"; s20 [0110A] (*ens, [A]
    unum*) "being, [0110A] one"; p3 s4 [0111A] after "the species of ten genera".
25. **Second-printing differences noticed in passing (w2; our scan and the TEI agree and construe; nothing patched):** 107C *defferentibus*
    (broken, w2 p58); 110A *genus autem est species* for *et species*, *ens est;* and *unum est.* (w2 p59); 110C *usque enim eorum* for
    *neque enim eorum* (w2 p59). Broken or inked sorts on our scan with a clean TEI: 102D *collocetur* (speck), 105B *est; ad* (speck),
    108B *ha'et* (*habet*, broken b, lemma); 109A ὄν heavily inked (stint 1).

### Polarity read (chunks 0012–0014)

| Site | Latin | English |
|---|---|---|
| 0012 p1 s1 | *si non potuerit* | if … cannot be |
| 0012 p1 s4 | *neque ullis aliis supponuntur; nullum aliud* | are placed under no others; no other |
| 0012 p1 s5 | *de nullis speciebus; ut nullis aliis speciebus praeponatur* | of no species; that it is placed before no other species |
| 0012 p1 s6 | *non est simplex species, sed; minime … praeponatur* | is not a simple species, but; is in no way placed before |
| 0012 p1 s10 | *genus esse non possit* | cannot be a genus |
| 0012 p1 s12 | *non recipit* | does not receive |
| 0012 p3 s1 | *nulli vero ipsa supponitur; non differunt specie, sed numero* | is itself placed under none; do not differ in species, but in number |
| 0012 p3 s3 | *nihil aliud … quam; non erit …, sed solum; nec solum …, verum etiam* | nothing other than; will not be …, but only; nor … alone, but also |
| 0012 p3 s5 | *sed non avis; habere non possint* | but not bird; cannot have |
| 0012 p4 s1 | *nihil supra eam; non est alia species, neque aliud* | nothing above it; no other species, nor any other |
| 0012 p4 s2 | *non habet; non est aliud; non diversam habet sed eamdem* | does not have; there is no other; does not have as a diverse one but as the same |
| 0012 p5 s1 | *non habet genus; non habet sub se speciem; non habere; neque … neque* | does not have a genus; does not have a species under it; not to have; neither … nor |
| 0012 p5 s3 | *non habent* | do not have |
| 0012 p5 s4 | *nulli supponitur* | is placed under none |
| 0012 p5 s6 | *non habet; nullis … praeponitur* | does not have; is placed before no species |
| 0012 p5 s7 | *non habent; non habentia …, sed; nulli omnino; nulli praeposita; non substantiae diversitate, sed; nisi pluralitati non convenit* | do not have; having not …, but; none at all; placed before none; not by diversity of substance, but; does not agree except with plurality |
| 0012 p5 s8 | *nullam multitudinem; non pereat* | no multitude; does not perish |
| 0012 p5 s10 | *Nec ita est* | Nor is … in the way |
| 0012 p5 s11 | *nulla … additur* | no … is added |
| 0013 p1 s1 | *non est species; non est aliud; non est genus; non amplius* | is not a species; there is no other; is not a genus; no longer |
| 0013 p2 s1 | *non habet; speciem non esse; non erit* | does not have; not to be a species; there will be no other |
| 0013 p2 s2 | *minime … vocaretur* | would in no way be called |
| 0013 p2 s3 | *non est genus* | is not a genus |
| 0013 p2 s4 | *minime supponatur; praeponi non possit* | is in no way placed under; cannot be placed before |
| 0013 p2 s5, s6 | *nunquam dividitur; genus esse non potest (twice); non dividitur* | is never divided; cannot be a genus (twice); is not divided |
| 0013 p2 s8 | *minime dicuntur* | are in no way said |
| 0013 p2 s9 | *neque … consumitur; non habebunt; non convenit* | nor is … consumed; will not have; does not agree |
| 0013 p2 s10 | *non poterit; non ita* | will not be able; not so |
| 0013 p2 s13 | *non semper; minime rideat* | not always; in no way laughs |
| 0013 p2 s14, s15 | *nihil … minus; nihilominus* | not a whit less; no less |
| 0013 p3 s1 | *non sic se habet* | does not hold itself so |
| 0013 p3 s2 | *Neque … nec* | neither … nor |
| 0013 p3 s3 | *non univoce; non etiam* | not univocally; not also |
| 0014 p1 s2 | *nullum principium* | no beginning |
| 0014 p1 s3 | *esse non posse; neque … potest* | cannot be; neither can |
| 0014 p1 s5 | *nec …, nisi* | nor …, unless |
| 0014 p1 s8 | *nec … putat; ad nullum* | does not think; to no |
| 0014 p1 s9 | *non omne; nec … debere* | not every; nor ought one |
| 0014 p1 s10 | *non convenit; nulla vero substantia* | does not agree; but no substance |
| 0014 p1 s11 | *nec ulla falsitate* | nor … by any falsity |
| 0014 p1 s15 | *minime; neque … est; non potest* | in no way; for he is not; cannot |
| 0014 p1 s16 | *Non est; non ut genus, sed* | is not; not as a genus, but |
| 0014 p1 s17 | *nulla … potest; non dicitur* | no … can; is not said |
| 0014 p1 s18 | *esse non posse; non possunt, nisi* | cannot be; cannot be, unless |
| 0014 p1 s19 | *nunquam; non possunt* | never; cannot |
| 0014 p1 s20 | *neutrum; neque … possumus, nec* | neither; we cannot, nor |
| 0014 p1 s21 | *minime convertuntur* | are in no way converted |
| 0014 p1 s24 | *minime … praeponitur; nequit; non ita …; nec …; nulla … ratio; nulli alii; non univoce; neque … poterit; non univoce* | are in no way …; cannot; not so …; nor …; no account; to no other; not univocally; for neither can; not univocally |
| 0014 p1 s25 | *quod quia non fit; non ratione substantiae* | because this does not come about; not by the account of substance |
| 0014 p2 s1 | *non tamen infinito* | yet not an infinite one |
| 0014 p2 s3 | *neque … posse* | neither can |
| 0014 p3 s1 | *non potest; nullus … intellectus* | cannot; no understanding |
| 0014 p3 s2 | *non una sed multae* | not one but many |
| 0014 p3 s5 | *non possit; nullo modo* | cannot; in no way |
| 0014 p3 s6 | *ne … non ferret* | lest …, what nature would not bear |
| 0014 p3 s10 | *nec infinita sequi; nunquam … nec … nec* | and not follow the infinite; never either … or |

No negation was dropped, added or moved. The one `[cj:]` (crux 1) is a reversal of a non-negated word (*inanimatum*), additive, with the
printed word kept in its English. No doubled negative occurs in 102B–111C (*nisi pluralitati non convenit* and *nihil minus* are not
cancelling). The *hoc esse A quod B* sentences are given subject-first (crux 10). **Cruces this stint: 25.**


## Orchestrator, 2026-12-04: *habitudo* reconciled
*habitudo* = "habitude" throughout (C6 glossary of record). Swept 0006 (p3 s1, p4 s6, p4 s7 ×2, p6 s18) and 0012 (p4 s1, p4 s2 ×3, p5 s3 ×2, p5 s5, p5 s6 ×2, p5 s7, p5 s9, p5 s12): English "relation" count matched Latin *habitud-* count in every sentence. Answers crux 9 of stint 5.

## Stint 6 (chunks 0015–0017)

**Stint 6 (C9f, Opus, 2026-12-04).** This stint translated chunks **0015–0017** (cols 111C–119D, 3,381 Latin words by the chunk counts:
0015 1,397, 0016 415, 0017 1,569). It read §0–§4, the stint 1–5 cruces and the orchestrator's *habitudo* note first and keeps them.
Corners were read first on every page: p59 = 111/112, p60 = 113/114, p61 = 115/116, p62 = 117/118, p63 = 119/120 (all (col + 7)/2).
Second printing corners: w2 p60 = 111/112, p61 = 113/114, p62 = 115/116, p63 = 117/118, p64 = 119/120 (all (col + 9)/2). Columns 111C
(below the lemma's *quod commune est.*) to 119D (*disjunctae sunt.*) were collated word by word at 300 dpi, and at 600 dpi at 112C–D.
There are no notes on pp. 59–63. Chunk 0017 ends at 119D; the lemma *A superioribus rursus inchoanti* below it is stint 7's.

**Apparatus fired in chunks 0015–0017: 1 `[cj:]` (0017 p2 s4) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 2** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 112D *Sophronisci, filius*, 116D *internarium*).

### Conventions added

- **Book Four's head** (p61) is set across the page at MID-height, under the last lines of Book Three (115A–B, 116A–B); the book's
  opening paragraph runs in two columns below it (115B–D, 116B–D), not in full width as at the other book heads. The English carries
  the bare anchor [0115] and then [0115B] where the Latin has them (as 0010 did for [0097]).
- **The difference vocabulary (C6 7789, stint 5 crux 23, adopted):** *alteratum facere* = "to make altered", *aliud facere* = "to make
  other" (§0); *alteritas* = "otherness"; *alteratio* = "alteration"; *alterum* (0017 p4 s8 *ut non alterum solum sit*) = "another", kept
  apart from *aliud* "other"; *distare* = "to stand apart"; *distantia* = "distance"; *discrepare / discrepantia* = "to be discrepant /
  discrepancy"; *segregare* = "to segregate"; *disgregare* = "to set apart", *disgregativus* = "disgregative"; *dissociare* = "to
  dissociate"; *adunatio / adunare / adunativus* = "union / to unite / unitive" (C6 stint 5 crux 17).
- *caesius / caesitas* = "grey / greyness (of the eyes)" (C6); *nasi curvitas* = "the curvature of the nose"; *incurvus* = "curved";
  *cicatrix … occalluerit* = "a scar … has grown callous"; *simus* = "snub-nosed" (C6); *virgulta* = "shrubs"; *rationabilitas* =
  "rationability", *rationalitas* = "rationality", *rationabilis* = "rational" (C6).
- *figura* = "figure" (C6); *ex generis suppositione* = "from the placing under genus" (stint 5 *suppositio*); *notitia* = "acquaintance"
  (§0); *dictio* = "saying"; *praeesse / superesse* = "to be set over / to be over"; *coercere* = "to confine" (C6).
- **Porphyry's *dicis*** in the lemma (0015 p2 s2) is "thou dost say / thou sayest" (Pattern 17, §1).

### Cruces

1. **0017 p2 s4 (116C) *Addita enim sensibilis qualitas animato, animal facit: eidem detracta facit inanimatum atque insensibile, quae
   virgulta sunt* → `[cj:]`.** Both printings print *inanimatum* (p61; w2 p62). *eidem* is the animate to which sensible was just
   added; taking sensible away from the animate leaves the animate and insensible, which are the shrubs (living things). Boethius's own
   tree sets *Insensibile* under *Corpus animatum* beside *Animal* (f01, 0012), and stint 5 met the same reversal at 103A (*continet
   inanimatum et sensibile corpus*, stint 5 crux 1). "It makes the inanimate and insensible, which are shrubs" asserts that taking
   sensibility from a living body makes it lifeless. Marker: `[cj: *inanimatum*; read *animatum*, "animate"]`, after the printed word,
   which keeps its English. Polarity: a reversal of *animatum*, not of a negation.
2. **0017 p2 s9 (116D) *internarium numerum … colligit*.** Our scan (p61) fuses *internarium* mid-line with normal spacing, as the TEI;
   it is not a word. The second printing (w2 p62) prints *in* at a line end and *ternarium* at the head of the next. E11: the English
   renders "gathers … into a threefold number"; pending TEI patch toward *in ternarium*; no marker. 120A (stint 7's) prints *in
   ternarium* on both printings.
3. **0015 p2 s4 (112D, lemma) *et hic veniens Sophronisci, filius*.** Neither printing sets the TEI's comma after *Sophronisci* (p59,
   600 dpi; w2 p60). The English, "and this one coming, the son of Sophroniscus", has none. Pending TEI patch (punctuation only), no
   marker.
4. **0015 p1 s5 (111D) *Specierum vero genus similitudo autem nihil est aliud nisi quaedam unitas qualitatis*.** Our scan (p59) sets
   no point after *genus*, as the TEI; w2 p60 prints *genus. Similitudo autem*. The plate's run-on construes as two clauses joined by
   *autem* (the verb of the first, *colligit*, understood), so the plate is kept, as at 88D (stint 3 crux 5), and nothing is patched:
   "But genus that of species likeness, moreover, is nothing other than a certain unity of quality, therefore …". The commas around
   "moreover" are English punctuation for the adverb; no stop is supplied.
5. **0015 p2 s2 (112C, lemma) *quemadmodum dicis hominem animal ; de quibus*.** Our scan (p59, 600 dpi) sets a semicolon; the TEI and
   w2 p60 set a comma. Both construe; printing difference, nothing patched. The English follows the plate: "as thou sayest man is
   animal; but of what things species is predicated …" (cf. stint 2 crux 3).
6. **0016 p3 s3 (115C) *quid est quod possit quisque mirari, si eamdem differentiam ante proprium atque accidens collocaverit.*** Our scan
   (p61) ends the sentence with a full stop; w2 p62 prints *collocaverit?*. The TEI has the stop. The English keeps the plate's stop
   and the question's words: "what is there that anyone could wonder at, if he has set the same difference before property and
   accident." (stint 1 crux 12; no question mark the Latin of our base does not print). The sense, "nothing", is the same either way.
7. **0015 p5 s1 (114B) *quorumque naturam ac similationem continet*.** Both printings print *similationem* (p60; w2 p61). *similatio* is
   a rare real form beside *similitudo*, which Boethius uses everywhere else in this range; rendered "likening", no marker (no sense is
   reversed).
8. **0017 p2 s25 (117C) *atque haec sunt separabiles accidentis extrinsecus venientis exempla*.** Both printings print *separabiles*
   (p62; w2 p63), which agrees with nothing in the clause; *separabilis* (genitive, with *accidentis*, as in s23 and s26) is very
   probably meant. Rendered as printed, the adjective standing with the examples: "and these are separable examples of accident coming
   from outside". The examples are of separable accident either way, so the English does not mislead; no marker.
9. **0016 p1 s2 (115A) *Genus enim in eo quod totum est, continet totum, et si species esse potest*.** Both printings. *et si* may be
   *etsi* ("even if"), and *continet totum* is odd beside s3 *totum est speciebus*. Rendered as printed: "contains the whole, and if
   species can be:". No marker.
10. **0015 p1 s12 (112A) *genus quidem species distribuunt*.** The plural verb makes *species* the subject and *genus* the object: "species
    indeed distribute genus" (parallel to s7, where differences distribute the union of genus into species). The opening *Specierum vero
    genera, ut ita dicendum sit,* is a verbless member (s11's *collectiva* understood): "But genera of species, so to speak,".
11. **0015 p1 s15–s17 (112B).** *unus, id est millia hominum in eo quod sunt homines, unus homo est* "one, that is, thousands of men, in
    that they are men, are one man" (the singular *est* agrees with *unus homo*; English needs "are"). s16 is kept as one sentence with
    the plate's commas. s17 *Et specialis, unus est in pluribus infinitus* is rendered "And the special, is one infinite in many", keeping
    the plate's one comma.
12. **0015 p3 s17 (113D) *nam neque individua de speciebus, et de generibus praedicantur, nec species de generibus*.** Both printings.
    The second member is joined by *et*, not *neque*, but stands inside the *neque … nec* frame. Rendered "for neither are individuals
    predicated of species, and of genera, nor species of genera"; the English keeps the negation over both, as the Latin does. No marker.
13. **0017 p4 s12–s13 (118D–119A) *dupliciter quidem alteratum, semel vero aliud. Alteratum est, quod omnino specie diversum est, et est
    aliud.*** s13 is not a definition: *quod* is "in that", giving the first of the two ways the horse is altered (s14 gives the second,
    *vel quod accidentibus distat*). Rendered "It is altered, in that it is wholly diverse in species, and is other." s15 *Semel vero est
    aliud, quod …* likewise: "But it is once other, in that …".
14. ***hoc esse A quod B* and definitions.** 0015 p3 s4 *Quod enim de pluribus … praedicaretur, esse diffinivit genus* is the idiom,
    given subject-first: "For what was predicated of many things differing in species in respect of what it is, he defined to be genus."
    0015 p3 s8 *Quae superiora sunt, substantialia ea genera esse praediximus* keeps the Latin order with its resumptive *ea*: "What things
    are higher, we said before that these are substantial genera". **Definitions with the defined term first keep it first** (stint 4 crux
    8): 0017 p2 s19 *propria vero est quae inseparabilia significat accidentia* "but the proper is that which signifies inseparable
    accidents"; p4 s10 *aliud est quod tota speciei ratione diversum est* "other is what is diverse by the whole account of species"; p4
    s16 *Est igitur alteratum, quod …* "Altered, then, is what is diverse …"; p6 s8 *Specificae vero differentiae illae sunt quae …* "But
    specific differences are those which …"; 0015 p3 s19 *Ultimum vero genus id autem est quod …* "But the last genus, and this is what is
    set before …".
15. **0015 p2 s1 (112B, lemma) *Assignato autem genere, specie quid sit utrumque*.** Both printings set no *et* between *genere* and
    *specie*. Rendered in asyndeton: "But genus being assigned, species, what each is".
16. **0017 p1 s4 (115D, lemma) *Inseparabile vero accidens est, ut nasi curvitas*** = "And an inseparable accident is, as the curvature
    of the nose, …": the plate's *est, ut* is kept rather than smoothed to "is such as".
17. **0017 p2 s20 (117B) *ille caesius, ille semper erit incurvus*** = "the one grey, the other will always be curved": *semper* stands
    in the second member and governs both; the English keeps it where the Latin sets it.
18. **0017 p6 s7 (119C) *accidens diversi generis ferunt*** = "they bear an accident of a diverse genus": *genus* keeps its glossary
    English even in this looser sense ("kind").
19. **Column anchors that cannot sit at their Latin word in English order:** 0015 p3 s12 [0113C] (*generis [C] vocabulo*) stands "to
    the [0113C] word of genus"; p3 s15 [0113D] (*inferius est [D] homo*) "lower than animal is [0113D] man"; p3 s19 [0114A] "of single
    [0114A] things"; 0017 p1 s1 [0115D] (*magis proprie [D] dicitur*) at the end of the lemma's first sentence, inside the italic, as the
    Latin's italic runs across it; p6 s1 [0119B] (*specieique [B] differentiae*) "genus, species, [0119B] difference".
20. **Second-printing differences noticed in passing (w2; our scan is the base, the TEI agrees with it, nothing patched unless named
    above):** 111D *componitur, Ut* (comma before a capital), *genus. Similitudo* (crux 4), *ad seipsas* for *ad seipsa* (w2 p60); 112C
    comma for our semicolon (crux 5); 115C *collocaverit?* (crux 6, w2 p62); 116C *distet.* for *distet,*, *quisdam* (broken), 116D *in |
    ternarium* (crux 2), *statutæ* (broken), *sæpe aliquis* for our *sane aliquis* (w2 p62; both construe, the plate kept: "indeed").
    Broken sorts on our scan with a clean TEI: 113B *i'a* (*ita*), 116D *d'fferat* (*differat*); stray points 113A *docuerimusque ,*
    and 115D *ab alio :.*, read as nothing and as the colon.

### Polarity read (chunks 0015–0017)

| Site | Latin | English |
|---|---|---|
| 0015 p1 s5 | *nihil est aliud nisi* | is nothing other than |
| 0015 p2 s1 | *neque de proximo …, neque de superioribus, neque enim convertitur* | neither of the genus next …, nor of the higher ones, for neither is it converted |
| 0015 p2 s2 | *minime; nec enim … dicis* | in no way; for thou dost not say |
| 0015 p3 s1, s6 | *minime; nullo modo* | in no way (twice) |
| 0015 p3 s5 | *Nihil … nisi* | nothing except |
| 0015 p3 s9 | *Neque … divideretur …, nisi* | would not be divided … unless |
| 0015 p3 s10 | *non … solum …, verumetiam* | not only …, but also |
| 0015 p3 s12 | *nullus dixerit; non … pervenit; nullo modo* | no one would say; does not reach; in no way |
| 0015 p3 s13 | *non convertuntur* | are not converted |
| 0015 p3 s14 | *neque … nisi …, neque … nisi* | neither … unless …, nor … unless |
| 0015 p3 s15 | *non modo …, verumetiam* | not only …, but also |
| 0015 p3 s17 | *converti non potest; neque …, et …, nec* | cannot be converted; neither …, and …, nor (crux 12) |
| 0015 p3 s18 | *de ipso vero nihil* | but nothing of it |
| 0015 p3 s19 | *non dicat …, ne sit …; tacito nomine; non transeat* | let him not say …, lest there be …; the name being silent; does not pass |
| 0015 p4 s1, s2 | *nunquam* (twice) | never (twice) |
| 0015 p5 s3, s6 | *nulli communis* | common to none |
| 0015 p5 s4 | *non conveniebat; in nullum alium* | did not agree; with no one else |
| 0015 p5 s5 | *in nullum alium; nulli* | with no one else; to none |
| 0015 p5 s6 | *nihil est quod* | there is nothing which |
| 0015 p5 s7 | *nullus participet; non participat; non potest; non conveniunt* | no one participates; do not participate; cannot; do not agree |
| 0015 p5 s8 | *nulla ratione* | by no account |
| 0015 p6 s2 | *non alterius sed* | not of another but |
| 0016 p1 s2 | *non ut genus …, sed* | not as genus is, but |
| 0016 p1 s4 | *nunquam* | never |
| 0016 p1 s7 | *non est uni …, sed* | is not … to one …, but |
| 0016 p1 s8 | *esse non poterit* | will not be able to be |
| 0016 p1 s9 | *nullum aliud; nulla; nequeunt* | no other; no; cannot |
| 0016 p3 s1 | *non aeque* | not equally |
| 0016 p3 s2 | *cur non ante* | why … not before |
| 0016 p3 s4 | *nec omnino* | and is not … at all |
| 0017 p1 s3, s4 | *inseparabili; inseparabile* | inseparable |
| 0017 p2 s4 | *poni non possunt* | cannot be placed |
| 0017 p2 s8 | *hic minime* | this one in no way |
| 0017 p2 s11 | *nullius … esse possunt* | can be … of nothing |
| 0017 p2 s12 | *ac non facere* | and not to do it |
| 0017 p2 s18 | *nec … potest agnoscere* | not even … can recognize |
| 0017 p2 s21 | *ille vero minime* | but that one in no way |
| 0017 p2 s24 | *non natura, sed* | not nature but |
| 0017 p2 s25 | *non etiam facere* | not also to do |
| 0017 p2 s27 | *non accidens, sed* | not an accident but |
| 0017 p2 s29 | *separari non possunt (twice); non modo …, verum etiam* | cannot be separated (twice); not only …, but also |
| 0017 p4 s3 | *non alteratum solum, verum etiam* | not only to be altered, but also |
| 0017 p4 s4 | *sed non omne* | but not everything |
| 0017 p4 s6 | *non fit, nisi* | does not come about unless |
| 0017 p4 s7 | *aliud vero minime; non modo …, sed etiam* | but other in no way; not only …, but also |
| 0017 p4 s8 | *ut non alterum solum …, verum etiam* | that it is not only another, but also |
| 0017 p4 s11 | *non efficietur …, sed* | is not made …, but |
| 0017 p4 s12 | *nihil … permutatum est* | nothing … has been changed |
| 0017 p6 s1 | *quae vero minime* | but which in no way |
| 0017 p6 s2 | *non probat; non possunt* | he does not approve; cannot |
| 0017 p6 s7 | *nihil … conformant* | conform nothing |
| 0017 p6 s11 | *neque …, sed …, neque omnino* | neither …, but …, nor … at all |

No negation was dropped, added or moved. The one `[cj:]` (crux 1) is a reversal of a non-negated word (*inanimatum*), additive, with the
printed word kept in its English. No doubled negative occurs in 111C–119D (0015 p3 s17's *neque … et … nec* keeps one negation over all
its members, crux 12). The *hoc esse A quod B* sentence is given subject-first; definitions keep the defined term first (crux 14).
**Cruces this stint: 20.**

## Stint 7 (chunks 0018–0020)

**Stint 7 (C9g, Opus, 2026-12-04).** This stint translated chunks **0018–0020** (cols 119D–128D, 3,730 Latin words by the chunk counts:
0018 990, 0019 1,343, 0020 1,397). It read §0–§4, the stint 1–6 cruces and the orchestrator's *habitudo* note first and keeps them.
Corners were read first on every page: p63 = 119/120, p64 = 121/122, p65 = 123/124, p66 = 125/126, p67 = 127/128 (a broken *1* in
*128*) (all (col + 7)/2). Second printing corners: w2 p64 = 119/120, p65 = 121/122, p66 = 123/124, p67 = 125/126, p68 = 127/128 (all
(col + 9)/2). Columns 119D (the lemma *A superioribus rursus inchoanti*) to 128D (*disjunxit nos ab illis.*) were collated word by word
at 300 dpi, and at 600 dpi at 121D, 125D, 126C and 127C. There are no notes on pp. 63–67. Chunk 0020 ends at 128D; *Vitiosa ratione*
below it is stint 8's.

**Apparatus fired in chunks 0018–0020: 2 `[cj:]` (0018 p2 s10, 0019 p3 s2) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 3** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 126A *non habere;*, 126C *sedere potest;*, 127C *aerae*).

### Conventions added

- ***aquilus / aquilinus*** = "aquiline" (both; C6 *aquilinum caput* "an aquiline head"). The nose, not the colour. *simus* "snub-nosed"
  (C6, stint 6).
- ***intendi / remitti*** = "to be intended / remitted" (§0 *intensio / remissio*); *magis et minus* = "more and less"; *suscipere* =
  "to undergo", *recipere / accipere* = "to receive"; *crementum / decrementum* = "increment / decrement"; *augmentum / detrimentum* =
  "augment / detriment"; *imminutio* = "diminution".
- ***actu / potestate*** = "in act / in potency" (C6 §0 *actus / potestas*), also where *potestas* stands with *mentis ratiocinatio*
  (0019 p5 s13 "in potency and by the reasoning of the mind").
- ***abundare a*** = "to abound over" (C6); *plus habet ab animali* = "has more than animal"; *determinare* = "to define" (the lemma's
  *determinantes*), beside *diffinire* "to define" and *describere* "to describe", *assignare* "to assign".
- ***completivus*** = "completive"; *specificari* = "to be specified"; *aptum natum* = "naturally apt"; *distributim* = "distributively";
  *vivificatio* = "vivification"; *pecus* = "beast" (C6); *aes* = "bronze" (C6); *figura* "figure" (C6); *paries* = "house wall"
  beside *murus* "wall".
- ***divisibilis*** = "divisible" (C6 7789 stint 5 crux 35, kept), even where Boethius uses it for the dividing differences (0019 p5 s3
  *divisibiles generum*, s10 *quae divisibiles sunt, substantiam generis dividunt*): the active sense is plain from the sentence, and C6
  keeps the word.
- ***superponere*** = "to place over" (stint 5); 0020 p5 s7 *superpositas … naturas* "natures placed over", *super quas differentiae
  venientes* "upon which differences coming": kept, since Boethius sets genus *over* species in the same terms (0018 p4 s8 *genus …
  superponitur*).

### Cruces

1. **0018 p2 s10 (120C) *caeteras vero inter separabilis differentiae vocabulum claudit* → `[cj:]`.** Both printings print *inter
   separabilis*, two words with normal spacing (p63; w2 p64). The third division joins ONE of the alteratum-making differences (the
   common) to the separable, and the rest go under the other member; the same sentence says at once that the proper and the more
   proper *inseparabiles differentiae esse dicuntur*, and the lemma it expounds sets *separabiles … inseparabiles* (p1 s1). "Encloses
   the rest within the word of separable difference" asserts the opposite. Marker: `[cj: *separabilis*; read *inseparabilis*,
   "inseparable"]`, after the printed word, which keeps its English. The *in in-* haplography of stint 2 cruces 4–5. Polarity: a
   reversal of *inseparabilis*, which is a negated word.
2. **0019 p3 s2 (124A) *Itaque quae divisae sunt generum, fiunt constitutivae specierum* → `[cj:]`.** Both printings print *divisae*
   (p65; w2 p66). The lemma being expounded reads *quae divisivae sunt differentiae generum, completivae fiunt et constitutivae
   specierum* (p2 s1), and the paragraph closes on the same words, *quae divisivae sunt differentiae generum, easdem constitutivas esse
   specierum* (s10). "Those which are divided of genera become constitutive of species" makes the things divided (the species) the
   constituents, the reverse of the argument. Marker: `[cj: *divisae*; read *divisivae*, "divisive"]`.
3. **0018 p4 s12 (121D) *natura videtur admittere,*.** Our scan (p64, 600 dpi) ends the paragraph with a comma; the TEI and w2 p65 print
   a full stop. Under E11 the English follows the stop (the reading that construes, at a paragraph end), as stint 5 crux 2. Nothing
   patched.
4. **0020 p4 (127C, lemma) *quemadmodum statua ex materia quidem est aerae, forma autem figura*.** Our scan (p67, 600 dpi) prints
   *æræ*, as the TEI; that is the genitive of *aera* "counter", which does not construe. w2 p68 prints *ærea* "of bronze", and the
   exposition says *aes* throughout (p5 s6, s8, s10–s11). E11: the English renders "as a statue from matter indeed is bronze, but from
   form, figure"; pending TEI patch toward *aerea*; no marker. In the same lemma our scan and the TEI print *proportionabiliter*, w2
   *proportionaliter*: both construe, ours kept ("proportionably").
5. **0020 p1 s8 (126A) *non habere; et unde* and s13 (126C) *sedere potest; ita*.** Both printings set a colon at each (p66, 126C at
   600 dpi; w2 p67); the TEI's semicolons are in neither. The English has the colons. Pending TEI patches, punctuation only, no marker.
6. **0018 p2 s2 (120A) *dicens alias esse separabiles, posse autem de unoquoque …*.** Both printings (p63; w2 p64) give only the first
   member; *alias inseparabiles* is understood from the lemma. Rendered as printed: "saying that some are separable, but that of each one
   whose differences are many, very many divisions can come about". No marker.
7. **0019 p5 s5 (124D) *hae differentiae quae genus dividunt, rectissime divisivae nominantur*.** Both printings (p65; w2 p66). The
   syllogism that follows (*quae enim constituunt speciem specificae nuncupantur, sed constituunt speciem hae …*) concludes that the
   divisive differences are *specificae*, which s6 then says; *specificae* may have been meant here too. As printed the sentence is
   true (what divides genus is divisive), so the English does not mislead: rendered "are most rightly named divisive", no marker.
8. **0020 p1 s9 (126B) *Neque enim in corpore solet esse alia pars alba, alia nigra, ita fieri in genere potest*.** Both printings.
   The *neque* governs the main clause (*ita fieri … potest*), and the *in corpore* clause is a comparison with its *ut/sicut* left
   unexpressed (*ita* answers it). A word-for-word "for neither is one part wont to be white, another black in a body" would deny what
   the sentence takes as given. Rendered with the negation first, as the Latin has it, and the comparison marked by "as … so": "For
   neither, as in a body one part is wont to be white, another black, can it so come about in genus". One negation in the Latin, one in
   the English; no marker (ruling 2 does not apply: there is no doubled negative).
9. **0019 p1 s3 (122B) *quod in prima differentiarum divisione, partim eas communes dicit esse, partim proprias, partim magis proprias
   dixit*.** Two verbs of saying for one report, *dicit* and *dixit*, on both printings. Both are rendered: "that in the first division of
   differences he says they are partly common, partly proper, partly more proper, he said". *quas rursus tres differentias, alias
   separabiles esse monstravit, alias inseparabiles* keeps its object-first order.
10. **0019 p1 s25 (123C) *Quia non ejusdem sunt generis, quae alicujus possunt constituere et conformare substantiam*.** The *quae*
    clause is the grammatical subject: "Because those which can constitute and conform the substance of something are not of the same
    genus". The sense may be "because [the common differences] are not of the same genus as those which can constitute …"; the English
    keeps the grammar and supplies no "as". No polarity is in play; no marker.
11. **0019 p2 s2 (124A, lemma) *Sic et suprema substantia, cum divisiva sit animati et inanimati differentia, sensibili et
    insensibili*.** The ablatives *sensibili et insensibili* show *differentia* to be ablative too, so *divisiva* goes with *suprema
    substantia*: "So also the supreme substance, since it is divisive by the difference of animate and inanimate, by sensible and
    insensible". The highest substance is what the differences divide; "divisive" is kept as printed (§0 *divisivus*), the loose
    sense being Porphyry's Latin, not ours.
12. **0018 p4 s3 (121B) *ab his quae accidens*.** Elliptical on both printings (*secundum* or *sunt* understood). Rendered "from those
    which are accident", supplying only the copula English needs.
13. **0020 p1 s11 (126B–C) *Potest quidlibet id quod est non esse, sed alio modo esse, alio vero non esse*.** "Anything whatever can
    not be that which it is, but be in one way, and in another not be": the infinitive *non esse* is kept together, as the next
    sentences (Socrates standing *sedet et non sedet*) require.
14. **The *hoc esse A quod B* sentences, given subject-first under the ruling:** 0018 p2 s10 *per se autem aliquid inesse dicitur, quod
    alicujus substantiam informat* "but what informs the substance of something is said to be in it per se"; 0020 p3 s5 *illud proprium
    dici potest, quod de una specie praedicatur* "that what is predicated of one species can be called property"; p3 s9 *Quod igitur de
    pluribus … praedicatur …, ea est differentia* "What, then, is predicated of many species … that is difference"; p1 s4 *Quo igitur
    abundat species a genere, … hoc est specifica differentia?* "That, then, by which species abounds over genus, … this is the
    specific difference?"; p5 s10–s11 *Quod est igitur in statua aes, hoc est in specie genus* and *Quod in statua est ipsa statua, …
    id in specie est ipsa species* (already subject-first). **Definitions with a noun subject keep it first** (stint 4 crux 8): 0020 p1
    s2 *Differentia specifica est qua …*; s7 *differentiam esse id qua …*; p2, p6, p8 lemmas *Differentia est quae / quod / qua …*; p5 s1
    *differentias esse quae in qualitate speciei praedicarentur* "that differences are those which are predicated in the quality of the
    species". ⚠ **0019 p1 s29 *Est igitur immortale quod speciem format*** is given "Immortal, then, is what forms a species": it is the
    conclusion about *immortale*, exactly parallel to s27 *Est igitur constitutiva irrationalis differentia* "The irrational difference,
    then, is constitutive". Reversed ("what forms a species is immortal") it would claim something Boethius does not argue.
15. **0018 p2 s11 (120C–D) *ut hominem rationalitas*** has no verb (*informat* is understood from the clause before). The English supplies
    none: "as rationality, man". *idcirco homo est, quia rationabilitas adest* keeps the existential *est*: "for this reason man is,
    because rationability is present" (stint 2 crux 18).
16. **0020 p1 s2 (125C) *fit enim genus animal, species homo*** = "for the genus becomes animal, the species man": *fit* is kept
    indicative, not turned into "let … be".
17. **0019 p3 s7 (124B) *quas dividere genus habita partitio paulo monstravit*** = "which the partition held a little before showed to
    divide the genus" (*paulo* = *paulo ante*). s8 *quae cum … Plato esse confirmat, tum … probantur assumpta, de primo quoque genere …
    demonstrantur venire differentiae*: the plate's comma runs a new statement on after *assumpta*; kept (Pattern 8), with *cum … tum*
    as "while … also".
18. **0020 p5 s4 (127D) *Si enim lapides non fuissent tanti*** = "For if the stones had not been so great" (both printings); *tanti* is
    kept, not "so many".
19. **Questions as printed:** 0019 p1 s23 (123A) *constituitur? minime.* "is his substance therefore constituted by these? in no way."; p6
    lemma s2 (125C) *differentias? nec enim* "differences? nor indeed"; 0020 p1 s4 (125D) *specifica differentia?* (printed, kept); s8
    (126A) *Quid igitur? dicendumne est … non habet? nisi enim* "What then? must it be said … does not have? for unless". Every `?` in
    the English is on the plate (p65, p66; w2 p67 the same at 126A).
20. **Column anchors.** All stand at or beside their Latin word: 0018 p2 s11 [0120D] "are inseparable, [0120D] no one is unaware" (*esse
    [D] nullus ignorat*); p4 s2 [0121B] "and [0121B] perfect them"; 0019 p1 s10 [0123A] opens the verbless sentence *Substantia quidem
    est genus* inside s10, as in the Latin; s15 [0123B] "by a fitting coupling [0123B] constitute their substance" (*copulatione [B]
    constituunt*); p3 s8 [0124C] "into the word of gods [0124C] by the veneration of antiquity"; p5 s1 [0124D] and 0020 p7 s1 [0128C]
    stand at the sentence head with no space, as the Latin's do; 0020 p5 s9 [0128B] "a certain matter of species is [0128B] genus".
21. **Second-printing differences noticed in passing (w2; our scan is the base, the TEI agrees with it, nothing patched unless named
    above):** 120B *communes; proprias* (w2 p64); 120C *alias inparabiles* and *diffe-|tiarum* (broken), *quo alicujus* for *quod
    alicujus*; 120D *adest. quae*, *nuncupatur* for *nuncupantur*, lemma *non sunt suscipiunt* (an intruded *sunt*) and *quae accidens,
    per etsi* for *quae per accidens, etsi* (w2 p64); 121B *propriis erservavit* (broken), 121C *potest;* for *potest :* (w2 p65); 121D
    *admittere.* (crux 3); 124B *differentiis. quae dudum* (w2 p66); 127C *ærea*, *proportionaliter* (crux 4, w2 p68). Broken sorts on
    our scan with a clean TEI: 121C *intensioncm* (*intensionem*) and *i..formant* (*informant*), the corner *128* with a broken *1* (p67).

### Polarity read (chunks 0018–0020)

| Site | Latin | English |
|---|---|---|
| 0018 p1 s1, s3, s4 | *inseparabiles; inseparabilia; inseparabilium* | inseparable |
| 0018 p1 s5 | *et non per se* | and not per se |
| 0018 p2 s6 | *alia minime* | others in no way |
| 0018 p2 s8 | *nihil mirum* | nothing … a wonder |
| 0018 p2 s10 | *inseparabiles; inter separabilis* (cj); *inseparabiles; inseparabilium* | inseparable; within … separable [cj: read inseparable]; inseparable (twice) |
| 0018 p2 s11 | *neque per accidens; non manebit; inseparabiles; nullus ignorat* | and not by accident; will not remain; inseparable; no one is unaware |
| 0018 p2 s12 | *non poterunt, nisi* | will not be able …, unless |
| 0018 p2 s13 | *inseparabiles; nihil … accommodantes* | inseparable; accommodating nothing |
| 0018 p3 s1 | *nec …, nec …, sed* | neither …, nor …, but |
| 0018 p3 s2 | *non suscipiunt; etsi inseparabiles; neque …, neque; nec … nec* | do not undergo; even if … inseparable; neither …, nor; neither … nor |
| 0018 p4 s2 | *aliud vero minime; inseparabiles (twice); neque …, neque …, sed tantum* | but other in no way; inseparable; neither …, nor …, but only |
| 0018 p4 s3 | *non possunt; neque … neque; nec …, nec* | cannot; neither … nor; neither … nor |
| 0018 p4 s4 | *neque …, nec* | neither …, nor |
| 0018 p4 s6 | *nec …, nec; nulla; non est dubium quin; nec …, nec* | neither …, nor; no; there is no doubt that; neither …, nor |
| 0018 p4 s7 | *neque …, neque; non suscipit* | neither …, nor; does not undergo |
| 0018 p4 s8 | *non potest* | cannot |
| 0018 p4 s9 | *nec …, nec* | neither …, nor |
| 0018 p4 s10 | *inseparabiles* | inseparable |
| 0018 p4 s12 | *quod non omnes …, nec …, nec … videtur admittere* | that not all …, neither … nor … is seen to admit |
| 0018 p5 | *inseparabiles; inseparabilium* | inseparable |
| 0019 p1 s1, s3–s5 | *inseparabiles; inseparabilium* | inseparable |
| 0019 p1 s16 | *nullam speciem* | no species |
| 0019 p1 s17 | *animata non esse* | are not animate |
| 0019 p1 s18 | *non sit; non posse; non sit; nec … concedi* | is not; cannot; is not; is not granted … either |
| 0019 p1 s20 | *nullum … subjectum* | no subject |
| 0019 p1 s21 | *non poterit* | will not be able |
| 0019 p1 s22 | *nulla ratione* | by no account |
| 0019 p1 s23 | *minime* | in no way |
| 0019 p1 s25 | *non ejusdem; non possunt* | not of the same; cannot |
| 0019 p1 s30 | *nequeunt; non idcirco* | cannot; not for that reason |
| 0019 p3 s1 | *neque … solum …, verumetiam* | do not … this alone, but also |
| 0019 p4 | *sed non his; nec magis his* | but not of those; nor more of those |
| 0019 p5 s1 | *nullus ignorat* | no one is unaware |
| 0019 p5 s10 | *inseparabilia; nihil; nullius* | inseparable; nothing; of no |
| 0019 p5 s12 | *inseparabilia; non relinquunt, sicut nec* | inseparable; do not leave, as neither do |
| 0019 p5 s13 | *nec hoc quidem; non tantum …, sed … etiam* | not even this; not only …, but also |
| 0019 p6 s2 | *nihil horum; nec … omnes; nullam* | none of these; nor … all; none |
| 0019 p6 s3 | *nec …, nec; quae non sunt* | neither …, nor; which are not |
| 0020 p1 s2 | *nec … potest* | and cannot |
| 0020 p1 s5 | *non possunt; ex nihilo nihil* | cannot; from nothing nothing |
| 0020 p1 s6 | *neque …, nec* | neither …, nor |
| 0020 p1 s8 | *non habere; non habet; nisi …, … non possunt; non habet; non posse; non potest* | does not have; does not have; unless …, … cannot; does not have; cannot; cannot |
| 0020 p1 s9 | *Neque … ita; partes non habet, nisi; non partibus, sed* | neither, as …, can it so; has no parts, unless; not by parts, but (crux 8) |
| 0020 p1 s10 | *Nec … dubium est quin* | nor is there any doubt … that |
| 0020 p1 s11 | *non de speciebus …, sed; non esse; non esse; non sedet (twice)* | not about species, but; not be; not be; does not sit |
| 0020 p1 s12 | *non agere* | is not doing |
| 0020 p1 s13 | *non quia …, sed; non sedet* | not because …, but; does not sit |
| 0020 p1 s14 | *non est (twice); nec … processit* | is not; and has not proceeded |
| 0020 p1 s15, s16 | *non habet (three times)* | does not have |
| 0020 p1 s17 | *nihil … contrarium* | nothing contrary |
| 0020 p1 s18 | *nec …, nec; non habeat; non posse; non possunt* | neither …, nor; does not have; cannot; cannot |
| 0020 p1 s19 | *et non actu; nihil impedit* | and not in act; nothing prevents |
| 0020 p2 | *sed non in eo quod quid* | but not in respect of what |
| 0020 p3 s5 | *quae non substantiam* | which does not signify substance |
| 0020 p3 s8 | *nunquam … tantum …, sed* | never … only, but |
| 0020 p5 s3 | *Nisi …, nihil* | unless …, nothing |
| 0020 p5 s4 | *non fuissent; non essent* | had not been; would not be |
| 0020 p5 s5 | *non fuisset; nec … quidem* | had been no; not even |
| 0020 p7 s2, s3 | *nullo modo* (twice) | in no way |
| 0020 p8 s1 | *non differunt* | do not differ |

No negation was dropped, added or moved. The two `[cj:]` are additive, each after the printed word, which keeps its English: crux 1 restores
a negated word (*inseparabilis*) that the printing lost, crux 2 a reversal of *divisivae* (not a negation). The one doubled negative (0018
p4 s12 *quod non omnes … nec … nec … videtur admittere*) is not cancelling: the English says the natures do not admit that not all men are
equally rational, which is Boethius's point, so ruling 2 gives no `[cj:]`. The *hoc esse A quod B* sentences are given subject-first;
definitions keep the defined term first, and 0019 p1 s29 keeps *immortale* first for the reason given (crux 14). **Cruces this stint: 21.**

## Stint 8 (chunks 0021–0024)

**Stint 8 (C9h, Opus, 2026-12-04).** This stint translated chunks **0021–0024** (cols 128D–136D, 3,504 Latin words by the chunk counts:
0021 743, 0022 948, 0023 569, 0024 1,244). It read §0–§4, the stint 1–7 cruces and the orchestrator's *habitudo* note first and keeps
them. Corners were read first on every page: p67 = 127/128 (the broken *1* stint 7 saw), p68 = 129/130, p69 = 131/132, p70 = 133/134,
p71 = 135/136 (all (col + 7)/2). Second printing corners: w2 p68 = 127/128, p69 = 129/130, p70 = 131/132, p71 = 133/134 (a broken *4*),
p72 = 135/136 (all (col + 9)/2). Columns 128D (*Vitiosa ratione*, below *disjunxit nos ab illis.*) to 136D (the lemma's *utatur
ratione.*) were collated word by word at 300 dpi, and at 600 dpi at 130D. There are no notes on pp. 67–71. Chunk 0024 ends at 136D;
*Post eam quae cunctis* below it is stint 9's. **Book Five's head** (p70) is set across the page at mid-height, under the last lines of
Book Four's *DE ACCIDENTI* (133A–B, 134A–B); the book's opening paragraph runs in two columns below it (133C–D, 134C–D), as at Book
Four (stint 6). The English carries the bare anchor [0133] and then [0133C] where the Latin has them, and the anchor order [0133A],
[0133B], [0134A], [0134B] (0023) then [0133C], [0133D], [0134C], [0134D] (0024) is the plate's.

**Apparatus fired in chunks 0021–0024: 1 `[cj:]` (0024 p4 s9) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 1** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 130D *et differentia | Genus*, E11).

### Conventions added

- ***proprium*** = "property" (§0) throughout *DE PROPRIO*; *proprietas* "property" (abstract, 0022 s6 *nuncupatio proprietatis*).
  ***quadrifariam*** = "in four ways"; *quadrifaria appellatio* = "fourfold appellation"; *nuncupatio* = "naming"; *nuncupare* = "to
  name"; *significatio* = "signification" (§0).
- **The four properties** (C6 7789 0014, adopted): *soli* = "to it alone / of it alone", *omni* = "to all (of it) / of all", *semper* =
  "always", *aliquando* = "at some time". Boethius's quoted formulas (*omni*, *non soli*, *omni et soli*, *aliquando*) are italic as
  cited words (0022 s12–s13, s16–s17, s19), as stint 2's cited words. *medicus* = "physician"; *geometra* = "geometer"; *bipes* =
  "biped"; *canescere* = "to grow grey"; *pubescere* = "to become pubescent"; *risibile / hinnibile* = "risible / hinnible" (C6).
  *coaequari* = "to be made equal"; *converti* = "to be converted"; *reciprocari* = "to be reciprocated".
- ***esse rei*** = "the being of the thing"; *quod est esse* = "that which is being"; *ad esse conducere* = "to conduce to being";
  *ad esse proficere* = "to profit towards being"; *quid esse sit* = "what it is to be"; *in eo quod quid est esse rei* = "in respect of
  what it is to be the thing" (the lemma). *completivus* "completive" (stint 7); *aptum natum* "naturally apt" (stint 7); *navigare*
  "to sail"; *aptitudo* "aptitude".
- ***accidens*** (DE ACCIDENTI): *adesse / abesse* = "to be present / to be absent"; *praeter subjecti corruptionem* = "apart from the
  corruption of the subject"; *perimere / interimere* = "to destroy"; *privatio* = "privation"; *descriptio terminans et circumclusa* =
  "a terminating and enclosed description"; *nigredo* "blackness"; *calvitium* "baldness"; *ebenus* "ebony"; *Aethiops* "the
  Ethiopian".
- **Book Five:** *relatio* = "relation" (0024 p2 s1, ruling); *habitudo* = "habitude" (0024 p4 s1, ruling); *communio / communitas* =
  "communion / community" (§0); *continentia* = "containing"; *rectus / obliquus ordo* = "direct / oblique order"; *conversa locutio* =
  "a converted locution"; *prolatio* = "utterance"; *subterior* = "lower"; *ingredientes* = "beginners"; *inhaerescere* = "to inhere".
- **Heads:** *DE PROPRIO.* ON PROPERTY., *DE ACCIDENTI.* ON ACCIDENT., *LIBER QUINTUS.* BOOK FIVE. (§1).

### Cruces

1. **0024 p4 s9 (135B) *neque enim esset proprium alicujus si de aliquo praedicaretur* → `[cj:]`.** Both printings print *si* (p71; w2 p72,
   which sets a comma after *praedicaretur* where ours sets a semicolon). The sentence is proving that property is predicated of the
   species whose property it is, and the next clause gives the ground in the same terms: *de quo enim quaeque res … dicitur, ejusdem
   proprium esse monstratur*. "For it would not be the property of something if it were predicated of something" says the opposite of
   the claim it supports. Marker: `[cj: *si*; read *nisi*, "unless"]`, after the printed word, which keeps its English. The loss of
   *ni-* before *si* is the same mechanical shape as the *in in-* haplographies of stints 2 and 7. ⚠ The other repair the context
   allows, *si de alio* ("if it were predicated of another", i.e. not of it alone), also restores a true sentence; it fits *soli* in the
   next clause but not the sentence's own point (*de specie praedicatur*), and it changes a different word. The marker gives *nisi*;
   the alternative is recorded here. Polarity: a lost negation.
2. **0022 s3 (130D) *nisi genus, species, et differentia Genus quidem et differentia, speciei*.** Our scan (p68, read at 600 dpi) sets
   **no point** after *differentia*, as the TEI; the second printing (w2 p69) prints *differentia. Genus*. Without the point the
   capital *Genus* is stranded and the two sentences run together, so under E11 (as stint 4 crux 4, 102A *sumpta. Sit*) the English
   follows the printing that construes and has the stop ("… and difference. Genus indeed …", the second English sentence repeating
   ⟦s3⟧). Pending TEI patch toward w2's point; no marker.
3. **0021 p3 s12 (130C) *nam si unicuique id est esse, quodcunque substantialiter fuere*.** Both printings print *fuere* (p68; w2 p69). The
   plural perfect has no plural subject in its clause; *fuerit* ("whatever it substantially was") is probably meant. Rendered as printed,
   with the plural kept: "for if for each thing whatever they were substantially is being". The clause is the *hoc esse A quod B* shape
   and is given subject-first. No marker: no polarity is in play and the English does not assert a reversal.
4. **0022 s7 (131A) *idcirco quod nulli animalium inesse potest*.** Both printings (p69; w2 p70). As printed, "because it can be in none
   of the animals", while the subject is man, who is an animal; *nulli alii animalium* ("in no other of the animals") is meant, as
   s8 says at once (*de nullo alio nisi de homine*). Rendered as printed. No marker: the reading would ADD a word, not gloss a printed
   one, and Pattern 18 glosses only a printed word; the next sentence corrects the reader.
5. **0024 p3 s1 (133D, lemma) *Cum igitur omnibus est de pluribus praedicari.*** Both printings print *Cum* (p70; w2 p71). Porphyry's
   sentence is the first community (*commune*, as Boethius's exposition says at once: *haec autem est una communio … est eorum una
   atque indiscreta communio de pluribus praedicari*, and the next lemma opens *Commune est autem generi et differentiae*). As printed it
   is a *cum* clause standing alone. Rendered as printed: "Since, then, it belongs to all to be predicated of many." No marker: the
   English asserts what Porphyry asserts (it belongs to all), and only the syntax dangles.
6. **0021 p1 s3 (128D) *quomodo possumus agnoscere? ita nihil*** and **s7 (129B) *distiterit? nullo autem*.** Both printed `?` before a
   lower-case word (p67, p68; w2 p68 the same at s3). Kept (§1, Pattern 8). **0023 p2 s15 (133B) *Num idcirco species consumptae sunt?***
   is printed and kept.
7. **0021 p3 s5 (129D) *Quid est autem esse rei nihil aliud nisi diffinitio.*** The plate (p68) ends with a full stop, not `?`. *Quid est*
   is read as an indirect question standing as subject: "But what the being of a thing is, is nothing other than definition." No question
   mark is supplied.
8. **0021 p3 s9 (130A) *aptum esse ad navigandum homo autem aptus est ad navigandum*.** No point on either printing (p68; w2 p69) or in the
   TEI. Kept (Pattern 8): "to be apt for sailing man moreover is apt for sailing". *et cum sit equus atque homo sub eodem genere …,
   addita differentia …, equum distinxit ab homine* has no subject for *distinxit*; the English supplies none ("the difference being
   added, … has distinguished horse from man").
9. **0021 p2 s4 (129C, lemma) *Idcirco quia non est talis differentia … , erunt ergo specificae differentiae*.** The plate sets a full stop
   before *Idcirco* (p68), so the *quia* clause opens a new sentence whose main clause is *erunt ergo*. Rendered as printed: "For this
   reason, because it is not such a difference …, those then will be specific differences".
10. **0021 p1 s8 (129B) *Id erit differentia secundum superioris terminum diffinitionis*.** *Id* resumes the accidents of s7 (*nisi
    accidentibus*); kept as "That will be difference according to the term of the former definition", with no noun supplied.
11. **0022 s36 (132B) *(nisi forte non sit pubescere hominis proprium)*.** The parenthesis is on both printings. *nisi … non* is not a
    cancelling pair: "unless perhaps to become pubescent is not the property of man". Kept literal; ruling 2 gives no `[cj:]` (the
    English does not flip).
12. **0022 s11 (131B) *omni etiam non soli*.** Both printings print *etiam* where *etiamsi* (as everywhere else in this paragraph) is
    meant. Rendered "of all of it, even not of it alone"; no marker (the negation stands, the sense is not reversed).
13. **0022 s17 (131C) *Sed dempsimus aliquid secundum tempus, si ei adjiciatur aliquando*.** "But we have taken away something according
    to time, if *at some time* is added to it": the perfect *dempsimus* beside a present conditional is printed on both printings; kept.
14. **0023 p2 s13 (133B) *accidentes esse intelliguntur*.** The plural participle agrees with *qualitates*. Rendered "they are understood to
    be accidental", not "accidents" (*accidentia*, the noun, which Boethius uses elsewhere in the paragraph).
15. **0023 p2 s1 (132D) *Quoniam, ut superius dictum est, omnia … dicuntur.*** A *quoniam* clause standing as its own sentence on the plate
    (p69), its consequence following only in s2's *quae cum ita sint, necesse est*. Kept as printed (stint 5 crux 17).
16. **0024 p4 s4 (135A) *atque id jure: quoniam enim species differentiae informant. Cum igitur*.** The *quoniam* clause closes with a full
    stop on both printings (p71; w2 p72). Kept: "and that rightly: since differences inform species." *species* is the object, by the
    sense of the whole work (differences inform species; stint 7).
17. **0024 p4 s11 (135C) *Est enim Socrates, Plato, et Cicero risibilis*.** Singular verb and adjective on both printings. Kept: "For
    Socrates, Plato, and Cicero is risible".
18. **0024 p4 s23 (135D–136A).** The plate's semicolons fall after each example's predicate and before its label, so that each label
    (*genus de differentia*, …) stands at the head of the NEXT example: *ut cum dicimus quod rationale est, animal est; genus de
    differentia, quod homo est, animal est; genus de specie, …*. The English keeps the plate's punctuation and order; it does not move
    the labels.
19. **0024 p4 s29 (136A–B) *converti autem ad totum accidens potest, ut quoniam individuis singulorum esse praeponitur, idcirco de
    superioribus etiam praedicatur*.** Both printings. The subject is not expressed and *individuis singulorum esse praeponitur* is
    obscure; rendered literally: "but it can be converted to the whole accident, so that, since it is placed before the individuals of
    single things in being, for this reason it is predicated of the higher things also". s30 shows the sense: an accident of the
    individual (Socrates's baldness) is predicated of all four that are above him.
20. **0024 p4 s32 (136C).** The Latin sentence anchor covers two printed sentences (*sumpsit. [0136C] Quod si quis*). The English gives
    two sentences, repeating ⟦s32⟧ after the anchor. Likewise 0022 s3 (crux 2) and 0024 p3 s4 (*praedicatur. [0134C] Homo praeterea*).
21. **0024 p2 s1 (133C) *quae proposuit*.** Ours prints *proposuit*, w2 p71 *praeposuit*: both construe, ours kept ("which he proposed").
22. **The *hoc esse A quod B* sentences, given subject-first under the ruling:** 0021 p1 s2 *Id enim dicit esse differentiam, qua
    unaquaeque res ab alia distat* "For it says that that by which each thing stands apart from another is difference"; p3 s12
    *Concludit igitur eas esse specificas differentias quae …* "He concludes, then, that those which make species differ … are specific
    differences" (stint 5 crux 10, same shape); 0023 p2 s19 *ut id dicatur accidens quod neque genus sit …* "so that what is neither
    genus, nor species, … is called accident" (stint 4 crux 7, *dicitur A quod B*); s21 *cum longe sit ab definitionis integritate
    sejunctum, quod … demonstrat* "since what shows the form … is far severed from the integrity of definition". **Definitions with a noun
    subject keep it first** (stint 4 crux 8): 0021 p3 s1 *differentiam esse qua …*, s8 *Diffinitio est quidem quae …*; 0022 p1 s1 lemma
    and s19 *proprium est quod …*; 0022 s7 *Dicit ergo quod proprium primo est, accidens quod …* "that property in the first place is an
    accident which …"; 0023 p1 s1, s4 and p2 s4, s9, s11 *accidens est quod …*; 0024 p4 s1 *est eorum una atque indiscreta communio de
    pluribus praedicari* "their one and undivided communion is to be predicated of many".
23. **Column anchors that cannot sit at their Latin word in English order:** 0021 p1 s3 [0129A] (*ad [A] agnitionem*) "to [0129A] the
    recognition"; s7 [0129B] (*differentiam [B] diffinitio*) "this difference [0129B] also"; p3 s10 [0130B] (*hominis [B] formare
    substantiam*) "the substance [0130B] of man"; 0023 p1 s4 [0132D] (*eidem [D] inesse*) "to the same thing [0132D] to be in it"; 0024 p4
    s29 [0136B] (*Aethiopis [B] demonstratione*) "in the pointing out of an [0136B] Ethiopian". The rest stand at their Latin word.
24. **Second-printing differences noticed in passing (w2; our scan is the base, the TEI agrees with it, nothing patched unless named
    above):** 128D *agnosere* (broken, w2 p68); 130D *differentia.* (crux 2, w2 p69); 133C *praeposuit*, *dissimulitudine* (broken) (w2
    p71); 135B *praedicaretur,* for our *praedicaretur;* (w2 p72). Broken sorts on our scan with a clean TEI: 129A *e:it* (*erit*), 130A
    *D.ffinitio*; 135D *osten | dit* is split at the line end with no hyphen, as the TEI's *ostendit*.

### Polarity read (chunks 0021–0024)

| Site | Latin | English |
|---|---|---|
| 0021 p1 s1 | *et non sana* | and not a sound one |
| 0021 p1 s2 | *nihil interest* | it makes no difference |
| 0021 p1 s3 | *nescitur, nisi; nihil amplius* | is not known, unless; nothing more |
| 0021 p1 s4 | *nec includens* | and does not enclose |
| 0021 p1 s6 | *substantialis non est* | is not substantial |
| 0021 p1 s7 | *nullo … alio modo … nisi* | in no other way except |
| 0021 p2 s1 | *non quodlibet …, sed* | not whatever …, but |
| 0021 p2 s2 | *Neque … erit* | will not be |
| 0021 p2 s3 | *illa vero minime; non erit; nec ejus pars* | but those in no way; will not be; nor a part of it |
| 0021 p2 s4 | *non est talis* | it is not such |
| 0021 p3 s1 | *non fuisse arbitratos* | did not think |
| 0021 p3 s2 | *Neque … omnia* | not all |
| 0021 p3 s3 | *minime conforment; non videntur …, nisi* | in no way conform; are not seen …, except |
| 0021 p3 s4 | *nisi …; nullo modo poterit* | unless …; will in no way be able |
| 0021 p3 s5 | *nihil aliud nisi* | nothing other than |
| 0021 p3 s9 | *non ad substantiam …, sed; non dicuntur; equus vero minime* | do not conduce to substance, but; are not called; but horse in no way |
| 0021 p3 s10 | *non est hujusmodi; vel non faciendum; non dicitur* | is not of this kind; or not doing; is not called |
| 0021 p3 s11 | *non omnis* | not every |
| 0022 p1 s1, s2 | *et si non omni; et si non soli* | even if not all of it; even if not it alone |
| 0022 p1 s4 | *etsi non rideat; non quod …, sed* | even if he does not laugh; not because …, but |
| 0022 s3 | *Nihil … nisi* | nothing … except |
| 0022 s6 | *non tanquam* | not as though |
| 0022 s7 | *nullo modo; nulli animalium* | in no way; in none of the animals (crux 4) |
| 0022 s8 | *Nec …; de nullo alio nisi* | Nor …; of no other except |
| 0022 s9, s10 | *etiamsi non omni (twice); sed non omnibus* | even if not of / to all; but … not to all |
| 0022 s11, s13 | *etiam non soli; non soli* | even not of it alone; not of it alone |
| 0022 s12 | *nihil …, quod … non utatur* | nothing … which does not use |
| 0022 s15 | *etiamsi non solus* | even if not alone |
| 0022 s16 | *quod non omni; quod non soli* | that it is not of all; that it is not of it alone |
| 0022 s18 | *neque enim in omni tempore* | for not at every time |
| 0022 s21 | *Neque …; non rideat; non enim ridere; non in actu; etiamsi non rideat* | Nor …; does not … laugh; for to laugh is not; not in act; even if he does not laugh |
| 0022 s22 | *nulla ratione* | by no account |
| 0022 s24, s25 | *etiamsi non omni; soli quidem non adest* | even if not to all; is indeed not present to it alone |
| 0022 s28, s29 | *converti non possunt; Neque … coaequatur; sed non omni* | cannot be converted; is not made equal; but not to all |
| 0022 s30, s33, s34 | *minime; etiamsi non soli; minime; nullo modo* | in no way; even if not to it alone; in no way; in no way |
| 0022 s32 | *non dicitur* | is not … called |
| 0022 s35 | *nec simpliciter; non poterit* | and is not … simply; will not be able |
| 0022 s36 | *non tamen; minime; nec pubescere; nisi forte non sit* | yet … not; in no way; not … either; unless perhaps … is not (crux 11) |
| 0022 s37 | *nondum; non tale; non in omne tempus; non dicitur* | not yet; not such; not … into all time; is not said |
| 0022 s39 | *non sit semper; non ei adest; nulla … diffinitio* | is not always; it is not present to him; no definition |
| 0023 p1 s4 | *vel non inesse; neque …, neque …, neque …, neque* | or not to be in it; neither …, nor …, nor …, nor |
| 0023 p2 s2 | *minime informant* | in no way inform |
| 0023 p2 s3 | *non efficiunt; nec … nec* | do not effect; neither … nor |
| 0023 p2 s10, s11 | *abesse non poterit; non valeant* | will not be able to be absent; cannot |
| 0023 p2 s12, s13 | *non valeant; non ea perimunt* | cannot; do not destroy them |
| 0023 p2 s14, s16 | *auferri non potest; Minime* | cannot be taken away; In no way |
| 0023 p2 s17 | *nec interiit; non re; non possunt; non possumus; non fit* | nor has … perished; not in reality; can in no way; we cannot; does not come about |
| 0023 p2 s19, s20 | *neque … (four); neque …, neque …, neque …, nec* | neither … nor (four); neither …, nor …, nor …, nor |
| 0023 p2 s21, s22 | *non est terminans; non solum …, verum etiam* | is not a terminating; not only …, but also |
| 0024 p2 s1, s2 | *non … de natura, sed; non ut sunt …, sed* | no longer of the nature, but; not as they are …, but |
| 0024 p4 s5 | *ac non de una, sed* | and not of one, but |
| 0024 p4 s8 | *neque enim fieri potest* | for it cannot come about |
| 0024 p4 s9 | *neque enim esset …, si* (cj) | for it would not be …, if [cj: read *nisi*] (crux 1) |
| 0024 p4 s17 | *non dixerit; nec …, nec* | he did not say; nor …, nor |
| 0024 p4 s31 | *nec … satis est* | nor is there enough |
| 0024 p5 s1 | *etsi non tot; etsi non contineat* | even if not as many; even if it does not contain |
| 0024 p5 s4, s5 | *non solum …, sed etiam (twice)* | not only …, but also |
| 0024 p5 s6 | *si non sit; non est … neque; si non sit; nullum erit* | if there is not; there is not … nor; if there is not; there will be no |

No negation was dropped, added or moved. The one `[cj:]` (crux 1) restores a negation (*nisi*) that both printings lack, additive, after
the printed *si*, which keeps its English. No doubled negative in 128D–136D flips in the English (crux 11). The *hoc esse A quod B*
sentences are given subject-first; definitions keep the defined term first (crux 22). Every `?` in the English is on the plate.
**Cruces this stint: 24.**

## Stint 9 (chunks 0025–0027)

**Stint 9 (C9i, Opus, 2026-12-04).** This stint translated chunks **0025–0027** (cols 136D–145B, 3,696 Latin words by the chunk counts:
0025 759, 0026 1,351, 0027 1,586). It read §0–§4, the stint 1–8 cruces and the orchestrator's *habitudo* note first and keeps them.
Corners were read first on every page: p71 = 135/136, p72 = 137/138, p73 = 139/140 (a blotted *140*), p74 = 141/142 (both numerals
heavily inked; the left reads like *144* even at 600 dpi and is 141 by sequence, running head and w2 p75), p75 = 143/144, p76 = 145/146
(all (col + 7)/2). Second printing corners: w2 p72 = 135/136, p73 = 137/138, p74 = 139/140, p75 = 141/142, p76 = 143/144, p77 = 145/146
(all (col + 9)/2). Columns 136D (*Post eam quae cunctis*, below *utatur ratione.*) to 145B (*separabilis accidentis exempla.*) were
collated word by word at 300 dpi, and at 600 dpi at 138C. There are no notes on pp. 71–76. Chunk 0027 ends at 145B; the lemma *Differt
autem genus ab accidenti* below it is stint 10's.

**Apparatus fired in chunks 0025–0027: 0 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 1** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 138C *lice.*, E11).

### Conventions added

- ***per abusionem*** = "by misuse"; ***per usurpatam locutionem*** = "by a usurped locution"; *non absurda usurpatione* = "by a
  usurpation not absurd" (0026 s2–s3). *convenienti atque integro vocabulo* = "by a fitting and whole word".
- ***discretio*** = "discernment" (as 0010 s2 *consideratio atque discretio*); *ad discretionem pecudis* = "for discerning him from the
  beast"; *separatio* = "separation"; *disterminare* = "to bound off"; *deducere* = "to lead off"; *segregare* "to segregate" (stint 6).
- ***supervadere*** = "to go beyond"; *superare* = "to surpass"; *vincere* = "to overcome"; *excedere* (lemma) = "to exceed";
  *supergredi* = "to go beyond" (0026 s13, the same sense as *supervadere*).
- ***continentia*** = "containing" (stint 8): *sub animalis … continentia* "under the containing of animal"; *continentia specierum* "by the
  containing of species"; *continens* "the container"; *ambitus* = "compass"; *coercere* "to confine" (stint 6).
- ***secundum alicujus differentiam*** = "according to the difference of something"; ***ad alterius differentiam*** = "with respect to the
  difference of another"; *ad differentiam proprii* = "with respect to the difference of property"; *ad differentiae comparationem* /
  *ad alterius comparationem* = "by comparison with difference / with another". *secundum se proprium* = "a property in itself"
  (stint 2 *secundum se*).
- ***propriis speciebus / species proprias / propriis differentiis*** = "its own species / their own differences": the adjective is kept
  apart from the predicable *proprium* "property" wherever it means "own".
- *bellator* = "warrior"; *velox / velocitas* = "swift / swiftness"; *quadrupes / bipes* = "quadruped / biped"; *serpens* "serpent";
  *cygnus* "swan"; *marmor* "marble"; *ebenus* "ebony" (stint 8); *agitata* "things agitated"; *rationabilis / irrationabilis* =
  "rational / irrational" (C6, stint 6), *rationabilitas* "rationability".
- *univoce / univocus* = "univocally / univocal" (§0); *adunativus* "unitive" (stint 5); *conversim* "conversely", *e converso* /
  *econverso* "conversely"; *alterna praedicatione mutantur* "are changed by alternate predication"; *coaequari* "to be made equal"
  (stint 8), *aequari* "to be made equal".

### Cruces

1. **0026 s2 (138C) *lice. cum aliis*.** Our scan (p72, 600 dpi) prints *lice.* with a point where the *t* should stand, as the TEI; it is
   not a word. The second printing (w2 p73) prints *licet cum aliis*. E11: the English renders "although"; pending TEI patch toward
   *licet*; no marker.
2. **0027 s17 (142D–143A) *ut suprema omnium fiat | nunquam igitur nec species …*.** Our scan sets **no point** at the column foot after
   *fiat* (p74), and the next column opens with a lower-case *nunquam* (p75), as the TEI; the second printing (w2 p75) sets *fiat :*. The
   run-on construes (a new clause in asyndeton, joined by the postpositive *igitur*), and no capital is stranded, so the plate is kept and
   nothing is patched, as at 88D (stint 3 crux 5) and 111D (stint 6 crux 4): "so as to become the highest of all [0143A] never, then, will
   species become most general, nor genus most special." (contrast stint 4 crux 4 and stint 8 crux 2, where a capital was stranded).
3. **0025 s2 (136D–137A) *Et quoniam inter quinque proposita genus ac differentia universalioris sunt praedicationis.*** A *quoniam* clause
   standing as its own sentence on both printings (p71–72; w2 p72–73); its consequence comes in s4 (*Primum generis et differentiarum
   similitudines colligit*), with s3 (*Siquidem …*) between. Kept as printed (stint 5 crux 17, stint 8 crux 15): "And since among the five
   things proposed genus and difference are of more universal predication."
4. **0026 s5–s7 (139A) the ablatives of comparison.** s5 *ut differentia, specie, proprio atque accidente uberius … praedicetur* is
   comparison ("more abundantly than difference, species, …"). s6 then opens *de his differentiis …* and goes on *specie vero quae …*
   without *de*, and s7 (*Proprio autem illi speciei …, accidentibusque quae …*) has no verb. Read as continuing s6's *de* frame, which the
   sense requires (what is said is said of the members of the genus): "but of the species which …"; s7 "But of the property of that
   species …, and of the accidents which …", verbless as printed. *illi speciei* is the dative with *proprio* ("the property of that
   species").
5. **0026 s14 (139B–C) *ut bellator, non proprie nisi homo dicitur*.** "as a warrior is not properly spoken of unless it is a man": the
   *non … nisi* pair is carried as two words; it limits, it does not cancel. *et si pluribus inesse potest, tamen* = "even if" (the
   *tamen* answers it), as 0025 s5 *et si non tot* "even if not as many".
6. **0027 s6 (142B) *sed non e converso, diffinitionem; quippe speciei genus suscipere non videtur*.** Both printings set the semicolon
   after *diffinitionem* (p74; w2 p75), so *speciei* stands in the next clause without its noun. The plate's semicolon is kept and the
   English supplies only "that" for the genitive: "but not conversely, the definition; for genus is not seen to receive that of species".
7. **0027 p5 s10 (144C) *aeque praedicatur atque praeponitur*.** Both printings (p75; w2 p76). "Is equally predicated and placed before":
   the property, being equal, is both predicated of the species and set before it in the converted predication. *supponitur* would answer
   s7's *in nulla praedicatione supponitur*, but the printed word construes and no polarity is reversed; rendered as printed, no marker.
8. **0027 p5 s5 (144B) *quas propria ratione determinant*.** Read as an ablative, "which they [the differences] determine by their own
   account". *propria* could be the nominative plural ("which properties determine by account"), but the differences are the subject of
   the paragraph and properties do not determine species; kept as read, no marker.
9. **0027 p5 s11 (144D) *hoc enim erat tantum propriis esse, quod singulas species tantum continent, hoc enim generibus quod plures*.**
   *esse* with the dative is the being of the thing (stint 8 *quod est esse* "that which is being"). Rendered literally with the plate's
   commas: "for this was being to properties only, that they contain single species only, for this to genera, that they contain many."
10. **0027 s13 (142C–D) two printed sentences under one anchor.** *differentiarum. [0142D] Nam actu …* falls inside ⟦s13⟧. The English
    gives two sentences and repeats ⟦s13⟧ after the anchor (stint 8 crux 20). *easdem species suae substantiae inhaerentes atque insitas
    tenet*: *species* is the singular subject of *tenet*, "these same species holds as inhering in and implanted in its substance".
11. **0027 p7 s1 (145A–B) *nam cum genus … monstret, accidens vero … sit, et extrinsecus veniens, nihil vero notius commune potest habere cum
    genere*.** An anacoluthon on both printings: the main clause after the *cum* clause opens with a second *vero* and its subject
    (*accidens*) is the *cum* clause's. Kept as printed, "but it can have nothing more known in common with genus".
12. **0025 s14 (137C) *nam hominis, et animatum et substantia genus est, sicut ante fuerat animalis*.** Singular *est … fuerat* with two
    subjects, on both printings; kept, "for of man both animate and substance is genus, as it had been before of animal" (stint 8 crux 17).
    Likewise 0026 p3 s8 *Aeque enim genus et species adunativa est* "is unitive", and 0027 s9 *et nomen et diffinitio … praedicetur* "is
    predicated".
13. **0026 p4 s3 (141C, lemma) *genus vero si sit, non omnino erit species*.** "but if genus is, species will not altogether be": *non
    omnino* is kept as one negated adverb ("not altogether"), not strengthened to "not at all".
14. **0025 s24 (138A) *Commune enim est hoc, universalium in substantia pereuntium perire subjecta*.** The infinitive clause is the content
    of *hoc*: "For this is common: for the subjects of universals perishing in substance to perish." *absumptis / consumptis* (s23) =
    "used up / consumed"; *interimere* "to destroy" (stint 8), *intereo / pereo* "to perish".
15. **The *hoc esse A quod B* sentences, given subject-first under the ruling:** 0026 s3 *id proprium uniuscujusque dicitur quod habet
    suum* "what each one has as its own is called the property of each one" (stint 4 crux 7, *dicitur A quod B*); s30 *hoc ipsum enim, quod
    est eas potestate continere, id erat actu non continere* and s34 *quodcunque enim … id secundum se proprium nuncupatur: quidquid vero
    …, id non per se … proprium dicitur*, already subject-first; 0026 p3 s8 *quod vero multorum adunativum est, id … recte dicitur totum*;
    0027 s4 *Omne enim quod amplius praedicatur, illius est continens, quod minus dicitur*; s8 *neque enim id quod animal est, id dici
    poterit animal rationale mortale* and *cujus nomen et diffinitio de aliquo praedicatur, id univoce dicitur*. **Definitions with a noun
    subject keep it first** (stint 4 crux 8, stint 8 crux 22): 0026 s3 *Per se quippe proprium est homini quod ei omni, et soli, et semper
    adest* "For per se the property of man is what is present to all of him, and to him alone, and always", as stint 8 kept *proprium est
    quod …* (0022).
16. **0026 s25 (139D–140A) *quid si utrasque differentias simul abstulero, num poterit remanere genus?*** The `?` is printed (p73; w2 p74)
    and kept; the *quid si* has none of its own, and the English supplies none: "what if I take away both differences together, will
    genus be able to remain?" No other `?` stands in 136D–145B.
17. **Column anchors that cannot sit at their Latin word in English order:** 0025 s12 [0137C] (*de his [C] quae sub ipso sunt speciebus*)
    "of those [0137C] species which are under it"; 0026 s2 [0138D] (*cum aliis [D] sint*) "although with others [0138D] those very things
    are common"; s19 [0139D] (*ostendit [D] quo*) after "another property of genus,"; s39 [0141A] (*inquit, [A] ista*) "now, he says, let
    [0141A] these suffice"; 0027 s8 [0142C] (*nomen speciei [C] non suscipit*) "genus does not [0142C] receive the name of species"; p7 s1
    [0145B] (*a generis ratione [B] disjunctum*) "so disjoined from the account of genus [0145B] as accident is". The rest stand at their
    Latin word.
18. **Second-printing differences noticed in passing (w2; our scan is the base, the TEI agrees with it, nothing patched unless named
    above):** 138C *Proprium quidem quod sit* for our *quid sit* (both construe, ours kept: "What property is"), *licet* (crux 1) (w2
    p73); 139C *dum sint* for our *cum sint* (both construe, ours kept: "since they are") (w2 p74); 143A *fiat :* (crux 2, w2 p75). Broken
    sorts on our scan with a clean TEI: 138C *sens bilis* (*sensibilis*, w2 clean), 140D *c·tera* (TEI *cetera*); the p74 corner numerals
    are blotted (*141* reads like *144*).

### Polarity read (chunks 0025–0027)

| Site | Latin | English |
|---|---|---|
| 0025 p1 s3 | *neque ab his ullo modo continentur* | and are in no way contained by them |
| 0025 p1 s5 | *et si non tot* | even if not as many |
| 0025 p1 s6 | *et non unam tantum* | not one difference only |
| 0025 p1 s9 | *non tantum … quantum* | is not poured out as far as |
| 0025 p1 s10 | *non … solum …, sed; non pervenit* | not of God alone …, but; does not reach |
| 0025 p1 s18, s19 | *sed non utitur; sed minime utitur* | but does not use it; but in no way uses it |
| 0025 p2 s3 | *non eas quae* | not those which |
| 0025 p2 s4 | *non continent* | do not contain |
| 0025 p2 s5 | *non autem simul auferuntur; non auferunt; etiamsi* | but are not taken away together; do not take away; even if |
| 0026 p1 s3 | *non per se proprium; quod rationale non est; non absurda usurpatione* | not a per se property; which is not rational; by a usurpation not absurd |
| 0026 p1 s10 | *non dicitur …, sed tantum* | is not said …, but only |
| 0026 p1 s12 | *non modo …, verumetiam* | not only …, but also |
| 0026 p1 s14 | *et si; non proprie nisi* | even if; is not properly spoken of unless (crux 5) |
| 0026 p1 s16 | *non quibus; non divisivae, sed* | not those by which; not divisive, but |
| 0026 p1 s18 | *neque converti possunt* | and cannot be converted |
| 0026 p1 s20, s21 | *non potest; neque …, aut* | cannot; neither … nor |
| 0026 p1 s22 | *actu vero minime* | but in act in no way |
| 0026 p1 s27 | *non ex his …, sed* | not from those …, but |
| 0026 p1 s29 | *non potest; non ab his* | cannot; not from those |
| 0026 p1 s30 | *neutram; non continet; actu non continere* | neither; does not contain; not to contain them in act |
| 0026 p1 s31 | *actu non continet* | does not contain … in act |
| 0026 p1 s33 | *differentia vero minime* | but difference in no way |
| 0026 p1 s34 | *non per se (three times); ut nulli sit alii commune* | not per se; that it is common to no other |
| 0026 p1 s40 | *etiamsi … non omnia* | even if all … are not gathered |
| 0026 p2 s2 | *non autem ut genus* | but not as genus |
| 0026 p3 s2, s4 | *quae non etiam genus est; non solum …, sed etiam* | which is not also genus; not only …, but also |
| 0026 p3 s3 | *nihil interest* | it makes no difference |
| 0026 p4 s1 | *et non continent* | and do not contain |
| 0026 p4 s3 | *nec tamen; non omnino erit* | and yet are not; will not altogether be (crux 13) |
| 0026 p4 s4 | *minime* | in no way |
| 0026 p4 s5 | *nec … unquam, nec … unquam* | neither will … ever, nor will … ever |
| 0027 p1 s2 | *non continet; neque enim* | does not contain; for … not |
| 0027 p1 s3 | *nunquam* | never |
| 0027 p1 s5 | *nullo modo* | in no way |
| 0027 p1 s6 | *non contineat; non erit; non e converso; non videtur* | does not contain; will not be; not conversely; is not seen |
| 0027 p1 s8 | *nihil … falsi; non conveniunt; neque …; non suscipit; nec* | nothing false; do not agree; neither will …; does not receive; so neither |
| 0027 p1 s10 | *neque …, neque …; non convertitur* | neither …, nor …; is not converted |
| 0027 p1 s12 | *non … solum …, verumetiam* | not … alone, but also |
| 0027 p1 s13 | *non habet; nullas* | does not have; no |
| 0027 p1 s14, s15 | *minime; neque …, neque* | in no way; neither …, nor |
| 0027 p1 s17 | *nunquam (three times); nec …, nec* | never; never … nor (crux 2) |
| 0027 p1 s18 | *non solum …, verumetiam; neque … tantum …, verumetiam* | not only …, but also; one must not … only …, but also |
| 0027 p3 s1 | *neutrum; non recedit* | neither; does not recede |
| 0027 p3 s4, s5 | *neque enim plus; etiam si … non rideant; non quod* | for … not more; even if they do not … laugh; not because |
| 0027 p3 s8 | *non modo …, verumetiam* | not only …, but also |
| 0027 p3 s9 | *non relinquit; nec …, nec; dubitari non potest quin* | does not leave; neither …, nor; it cannot be doubted that |
| 0027 p4 s3 | *de nullo; nec si …; nec si* | of nothing; neither if …; nor if |
| 0027 p4 s4, s5 | *non tamen soli; non simul interimunt* | yet not to it alone; do not destroy … together |
| 0027 p5 s3 | *non est dubium quin* | there is no doubt that |
| 0027 p5 s5 | *non quale* | not such as |
| 0027 p5 s6 | *minime; neque …, nisi …, nec* | in no way; neither …, unless …, nor |
| 0027 p5 s7 | *in nulla praedicatione* | in no predication |
| 0027 p5 s9 | *non dicuntur; nullo modo* | are not said; in no way |
| 0027 p5 s11 | *non vero solis* | but not to them alone |
| 0027 p5 s12 | *non singulas; sed non soli (twice)* | not single ones; but not to it / him alone |
| 0027 p5 s13 | *si non sit; non erit; non interimitur; si non sit; non peribit* | if there is not; there will not be; is not destroyed; if there is not; will not perish |
| 0027 p5 s14 | *si non sit; non erit; si … non sit; non manebit* | if there is not; there will not be; if there is not; will not remain |
| 0027 p5 s15 | *non vero … invicem* | but are not in turn |
| 0027 p7 s1 | *Nihil est quod; nihil … notius* | There is nothing which; nothing more known |
| 0027 p7 s2 | *non modo …, verumetiam* | not only …, but also |

No negation was dropped, added or moved. No marker was fired: no printed word in 136D–145B reverses the sense of its sentence, and the
one non-word (crux 1) is a printing difference under E11. No doubled negative occurs (0026 s14 *non … nisi* limits, crux 5). The *hoc esse
A quod B* sentences are given subject-first; definitions keep the defined term first (crux 15). Every `?` in the English is on the plate
(crux 16). **Cruces this stint: 18.**

## Stint 10 (chunks 0028–0029)

**Stint 10 (C9j, Opus, 2026-12-04).** This stint translated chunks **0028–0029** (cols 145B–150D, 2,126 Latin words by the chunk counts:
0028 868, 0029 1,258). It read §0–§4, the stint 1–9 cruces and the orchestrator's *habitudo* note first and keeps them. Corners were
read first on every page: p76 = 145/146, p77 = 147/148 (a heavily inked *147*), p78 = 149/150 (a blotted *149*) (all (col + 7)/2).
Second printing corners: w2 p77 = 145/146, p78 = 147/148, p79 = 149/150 (all (col + 9)/2). Columns 145B (the lemma *Differt autem
genus ab accidenti*, below *separabilis accidentis exempla.*) to 150D (*nunquam perficeret mulum.*) were collated word by word at 300
dpi, and at 600 dpi at 146A, 147D, 148A and 148B. There are no notes on pp. 76–78. Chunk 0029 ends at 150D; *Expositis communitatibus*
below it is stint 11's.

**Apparatus fired in chunks 0028–0029: 0 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 4** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 146A *nigrum;*, 147D *differentia*, 148A *diflerat*, 149D
*multiplico* with no comma).

### Figure f02

- **0029 ⟦p2⟧** carries `[fig: f02 | a · b · c · d · e · b c d e· · a c d e. · a b d e, · a b c e · a b c d]`, the Latin caption
  copied exactly, with its stray points, as §1 requires (letters only; nothing to translate). The plate (p77) was read in the woodcut
  and agrees with the TSV: five fans of four lines, the letters a–e over the apexes, and under the fans *b c d e·  a c d e.  a b d e,
  a b c e  a b c d*. The figure stands at the plate's point in the Latin's own order: the plate sets it across both columns under 148B
  *et sit quidem hujusmodi descriptio.*, and the text resumes unindented at 147C *Quae cum ita sint*. The TEI's bare anchor [0147] and
  then [0147C] mark that resumption, and the English carries both where the Latin has them, inside ⟦s4⟧ (which then covers two printed
  sentences, so ⟦s4⟧ is repeated after the anchors, stint 8 crux 20). The injector placed the figure after the paragraph (⟦p2⟧), as
  §1 records; nothing is moved.
- **Second printing.** w2 p78 prints the same fans and the same bottom letters but **no top letters a–e** over the apexes (read on the
  page; stint 1's finding confirmed). The text says the five things are *veluti quinque litterae a, b, c, d, e* (148A), so the top
  row on our printing is the labels of the five things; the bottom groups are each one's four others.
- **The numerals at 148B.** Both printings set *xii*, *xvi*, *xx* in **small capitals** (p77 at 600 dpi; w2 p78): it is the same
  typographic form on both, not a printing difference. The TEI's capitals *XII*, *XVI*, *XX* are the same numerals. The English keeps
  them as roman numerals, "XII", "XVI", "XX", where the Latin uses numerals, beside the words *octo*, *duodecim* it spells out.
  Nothing is patched.

### Cruces

1. **0029 p1 s14 (147D) *quatuor differentia, quas supra jam diximus*.** The TEI's *differentia* is a digitization fault: both
   printings print *differentiis* (p77, 600 dpi; w2 p78). The English renders the plate, "by four differences, which we have already
   spoken of above". Pending TEI patch, no marker.
2. **0029 p1 s3 (148A) *diflerat igitur a quidem*.** Our scan (p77, 600 dpi) prints the non-word *diflerat* (a broken *ff*), as the
   TEI; w2 p78 prints *differat*. E11: the English renders "let *a* then differ"; pending TEI patch; no marker.
3. **0028 p2 s11 (146C) *non est dubium quin genus etiam pereuntibus speciebus possit in propria permanere substantia, ita de specie
   permanere substantiam idem de speciebus dictum sit*.** Both printings print the last clause (p76; w2 p77, which sets *permanere,
   substantia, ita de specie permanere substantiam idam*, *idam* a broken *idem*). The clause does not construe cleanly: *ita* answers
   nothing, and *de specie* and *de speciebus* stand in the same clause. The sense of s12–s13 is plain (species, like genus, keep their
   substance before individuals, being formed by the higher differences), and the clause seems to say "so let the same be said of
   species, that their substance remains". Rendered as printed, every word kept: "so of species, that the substance remains, let the
   same be said of species." No marker: no polarity is in play and the English asserts nothing the paragraph denies.
4. **0028 p2 s6 (146A) *et paulo amplius nigrum : et si*.** Our scan (p76, 600 dpi) sets a colon; w2 p77 sets nothing; the TEI's
   semicolon is in neither. The English has the plate's colon. Pending TEI patch (punctuation only), no marker.
5. **0029 p1 s29 (149D) *quater multiplico, fient duodecim*.** Both printings set a comma after *multiplico* (p78; w2 p79), which
   the TEI lacks; the English has it. Pending TEI patch (punctuation only), no marker. w2 prints *fiunt* for our *fient*: both
   construe, ours kept ("they will become twelve").
6. **0029 p1 s1 (148A) *Quoniam differentias atque communitates generis ad differentiam, speciem, proprium atque accidens, idem quoque
   de caeteris facere contendens praedicit*.** Both printings (p77; w2 p78). The *quoniam* clause has no verb of its own for its
   accusatives (*exposuit* or the like is understood: "since [he has set out] the differences …"), and the main verb *praedicit* follows
   without a break. The English supplies none: "Since the differences and communities of genus with respect to difference, species,
   property and accident, striving to do the same about the rest too, he says beforehand how many differences …". No marker.
7. **0029 p1 s28 (149D) *dimidium ejus quod ex multiplicatione factum est, coaequaliter ei pluralitati quam propositarum rerum
   differentiae continebant.*** The rule's main clause has no verb on either printing (p78; w2 p79); *erit* ("will be") is understood.
   The English supplies none: "half of that which has been made from the multiplication, co-equally to that plurality which the
   differences of the things proposed contained." (stint 5 crux 19, verbless members kept).
8. **0029 p5 s1 (150C, lemma) *sed secundum id quod generi advenientes differenti eum constituerunt*.** Both printings print *differenti*
   (p78; w2 p79). The participle *advenientes* and the verb *constituerunt* have no expressed subject; *differentiae* ("differences
   coming to genus constituted him") is very probably meant, and *differenti* reads as its corruption. Rendered as printed, with
   *differenti* as an ablative: "but according to that which, coming to genus, they have constituted him by the different." No marker:
   no polarity is in play, and the sense (man is a quality only by what the differences make him) still stands.
9. **0029 p4 s4 (150B) *quoniam ita differentiae sui participantia non relinquunt ut species*.** *ita … ut* is a comparison under one
   negation: the differences, like species, do not leave their participants (s5 says it outright: *ut … differentiae … non relinquunt,
   ita species … semper adjuncta est*). A word-for-word "differences do not so leave … as species" would suggest a contrast. Rendered
   with the one negation first and the comparison after: "since differences do not leave the things participating in them, in the
   same way as species". One negation in the Latin, one in the English; no marker.
10. **0028 p2 s4 (146A) *nec non inter se homo atque equus …*** *nec non* is the affirming idiom "and also", not a cancelling pair to be
    flipped: rendered "and also", as the sense (all animals are equally animals) requires. Ruling 2 gives no `[cj:]`: the English does
    not flip.
11. **0029 p1 s21 (148D–149A) *Rursus quid proprium a differentia discrepet … superius demonstratum est: nam quid proprium differat a
    specie, tunc expositum est*.** The *nam* introduces the third of property's comparisons, not a ground for the second; it is printed
    on both printings (p78; w2 p79) and kept as "for". No marker.
12. **0029 p1 s19 (148D) *proprii vero si ad numerum differentiae considerentur, quatuor erunt scilicet ad genus, … comparati*.**
    *differentiae* is the nominative subject (not a genitive with *numerum*), and *comparati* agrees with *proprii*: "but if the
    differences of property are considered with respect to number, there will be four, namely of it compared to genus, …".
13. **0028 p1 s5 (145C, lemma) *qualis est enim Aethiops interrogatus, dicis, niger*.** "For the Ethiopian, asked of what quality he is,
    thou sayest, black": *interrogatus* governs the question; Porphyry's *dicis* is "thou sayest" (§1, Pattern 17). The plate sets no
    `?` here, and the English has none.
14. **0028 p2 s15–s16 (146D) *ut si qualis est corvus? niger. Si quomodo se habet? aliud rursus accidens*.** The plate's `?` (both
    printings) stand after indirect questions; under Pattern 8b each becomes a colon and a direct question: "as if: of what quality is
    the crow? black. If: how does it hold itself? again another accident". Every `?` in the English is on the plate.
15. **0028 p2 s3 (145D) *Quod si genus quidem speciebus subjectum est*** = "But if genus indeed is subject to species": the dative is
    kept (stint 1 crux 7); the sense is that genus lies under species as their matter, as the sentence goes on to say (*nisi eis genus,
    velut materia supponatur*).
16. **0028 p2 s17 (146D) the nine predicaments** keep the plate's order, *qualitatem, quantitatem, ad aliquid, ubi, situm, habitum,
    quando, facere, pati*, in §1's forms: "quality, quantity, relation, where, position, having, when, doing, undergoing".
17. **0029 p4 s3 (150B) *si idem est esse homini quod est esse rationale*** is a comparison (*idem … quod* "the same as"), not the
    *hoc esse A quod B* idiom: "if being to man is the same as that which is being rational" (stint 9 crux 9, *esse* with the dative).
    *Omnes enim individui mortales sunt atque rationales sicut homines* keeps *sicut homines* unexpanded: "just as men".
18. **0029 p5 s4 (150C–D, lemma) *rationale enim et mortale compositum est in substantiam hominis*** keeps the singular *compositum est*
    with two subjects (stint 9 crux 12): "for rational and mortal is compounded into the substance of man". *ut gignant alteram speciem*
    keeps the plural: "so that they beget another species". *quadrupedes* (s2) is plural on both printings: "as quadrupeds".
19. **No *hoc esse A quod B* sentence** occurs in 145B–150D. 0028 p2 s10 *genus non ex his sumere substantiam de quibus praedicatur, sed
    de eo potius quo …* is a source, not that idiom: "genus takes its substance not from those of which it is predicated, but rather
    from that whereby …".
20. **Column anchors that cannot sit at their Latin word in English order:** 0028 p1 s1 [0145C] (*tamen [C] natura prius*) "yet [0145C]
    by nature"; p3 s1 [0147A] (*dictum [A] est*) "has been [0147A] said"; p3 s6 [0148A] after "and one of property to accident,"; 0029 p1
    s21 [0149A] (*propriique [A] superius*) "was shown [0149A] above"; s26 [0149C] (*una [C] tantum*) "by one [0149C] only"; s27 [0149D]
    (*dissimilitudinem [D] in qualibet*) "of differences [0149D] in any plurality". The rest stand at their Latin word.
21. **Second-printing differences noticed in passing (w2; our scan is the base, the TEI agrees with it, nothing patched unless named
    above):** 146A *nigrum et si* (crux 4), *aequaliter ejus, nomen* (a comma) (w2 p77); 146C *eumque* (*cumque*, broken),
    *constitutum* (*constituunt*, broken), *permanere,substantia,* and *idam* (crux 3) (w2 p77); 147C *sint;in* for our *sint, in*,
    147D *sumanus* (broken) (w2 p78); f02 without top letters (w2 p78); 149D *fiunt* (crux 5) (w2 p79). Broken sorts on our scan with a
    clean TEI: 145D *supe venire* (*supervenire*), 148D *jom* (*jam*), 148A *diflerat* (crux 2).

### Polarity read (chunks 0028–0029)

| Site | Latin | English |
|---|---|---|
| 0028 p1 s1 | *inseparabile* | inseparable |
| 0028 p1 s2 | *accidentia vero non aequaliter* | but accidents not equally |
| 0028 p1 s3 | *generum vero minime* | but that of genera in no way |
| 0028 p2 s2 | *si subjectum non sit; esse non poterit* | if there is not a subject; will not be able to be |
| 0028 p2 s3 | *non possunt … nisi; esse non possunt nisi* | cannot be unless; cannot be unless |
| 0028 p2 s4 | *neque … neque; nec non* | neither … nor; and also (crux 10) |
| 0028 p2 s6 | *omnes non aeque* | all not equally |
| 0028 p2 s7 | *nisi …; nullo modo* | unless …; in no way |
| 0028 p2 s8 | *non est dubium* | there is no doubt |
| 0028 p2 s9 | *nisi …, … non possunt; nisi …, … non poterit* | unless …, … cannot; unless …, … will not be able |
| 0028 p2 s10 | *non ex his …, sed* | not from those …, but |
| 0028 p2 s11 | *non perimitur, sed; non est dubium quin* | does not perish, but; there is no doubt but that |
| 0028 p2 s12 | *non posterioribus* | not by the posterior |
| 0028 p2 s13 | *nisi sint …, esse non possunt; nullis … prius* | unless there are …, cannot be; none sooner |
| 0028 p3 s2 | *non sic* | does not hold itself so |
| 0029 p1 s22 | *nisi … probarentur* | unless all were proved |
| 0029 p1 s23 | *nec sunt plus diversae* | nor are … more diverse |
| 0029 p1 s25 | *nullam … novam; nulla* | no new …; none |
| 0029 p1 s26 | *nullam … novam* | no new difference |
| 0029 p1 s27 | *non in quinario tantum …, verum* | not in the number five alone, but |
| 0029 p1 s31 | *sine demonstratione* | without demonstration |
| 0029 p4 s1 | *nec … nec* | neither … nor |
| 0029 p4 s4 | *ita … non relinquunt ut species* | do not leave …, in the same way as species (crux 9) |
| 0029 p4 s5 | *non relinquunt* | do not leave |
| 0029 p5 s1 | *non erit tamen simpliciter* | yet he will not be … simply |
| 0029 p5 s3 | *non aufert* | does not take away |
| 0029 p5 s4 | *non componitur; nunquam* | is not compounded; never |

No negation was dropped, added or moved. No marker was fired: no printed word in 145B–150D reverses the sense of its sentence; the one
non-word (crux 2) is a printing difference under E11 and the one wrong word (crux 1) a digitization fault, both pending patches. The one
doubled negative (*nec non*, crux 10) affirms and is rendered so; the English does not flip. No *hoc esse A quod B* sentence occurs (crux
19). Every `?` in the English is on the plate (crux 14). **Cruces this stint: 21.**

## Stint 11 (chunks 0030–0032)

**Stint 11 (C9k, Opus, 2026-12-04), the last.** This stint translated chunks **0030–0032** (cols 150D–158D, 3,379 Latin words by the
chunk counts: 0030 1,543, 0031 1,529, 0032 307), to the end of the work. It read §0–§4, the stint 1–10 cruces and the orchestrator's
*habitudo* note first and keeps them. Corners were read first on every page: p78 = 149/150 (the blotted *149* stint 10 saw), p79 =
151/152, p80 = 153/154, p81 = 155/156, p82 = 157/158 (all (col + 7)/2). Second printing corners: w2 p80 = 151/152, p81 = 153/154, p82 =
155/156 (a heavily inked *155*), p83 = 157/158 (both numerals blotted, read by sequence and running head) (all (col + 9)/2). Columns
150D (*Expositis communitatibus*, below the lemma's *nunquam perficeret mulum.*) to 158D (*ad praedicamenta servienti.*, the end of the
work) were collated word by word at 300 dpi, and at 600 dpi at 152D, 156A and 158C. There are no notes on pp. 78–82. 158D *Fortasse
autem* is set without an indent (stint 1's finding confirmed), and nothing is set below the work's last line on p82; *In Categorias*
begins on p83. `verify-english 7777` passes for the whole work (33 chunks).

**Apparatus fired in chunks 0030–0032: 0 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`.**
**Pending TEI patches: 3** (`data/briefs/7777-PENDING-TEI-PATCHES.md`: 155C *species; ut*, 156A *quod es*, 158C *intersionibus*, all E11).

### Conventions added

- ***posterioris generis*** (0031 p6 s3, p7 s7, s8, Porphyry's phrase and Boethius's repetition of it) = "of a posterior kind". This is
  the idiom "of a later sort", beside *adventitiae naturae* "of an adventitious nature", not the predicable, so it departs from §0's
  *genus* = "genus" here only. Where *genus* is the predicable it stays "genus" (0032 s1 *diversi generis substantias* "substances … of
  diverse genus", s2 *differunt generibus* "differ in genera").
- ***proprium*** where Boethius thematizes the word (0031 p6 s1 lemma *Propria vero utriusque sunt* "But the properties of each are";
  p7 s1 *proprium speciei et accidentis … tale proprium* "the property of species and accident … such a property") = "property", as §0.
  0030 p4 s1 *Proprium autem differentiae est, quod …* keeps stint 10's form for the same lemma head (0029 p5 s1): "But it is proper to
  difference that …".
- ***advenientis naturae*** (0031 p5 s4) = "of an arriving nature"; ***adventitiae naturae*** (p6 s3, p7 s7–s8) = "of an adventitious
  nature": two words, kept apart.
- *curtari* = "to be cut short" (0030 p2 s2, p3 s4, s6, s9); *glaucus* = "grey-eyed" (C6 7789 0018 s10); *propenso ventre* = "with a
  protruding belly"; *calvus* "bald"; *simus* "snub-nosed" (stint 6); *crispus* "curly-haired" (C6); *fuscis proxima* = "nearest to the
  dusky"; *nigerrima* = "blackest"; *teterrimus* = "the darkest"; *carbo* "coal"; *ebenus* "ebony" (stint 8).
- *inintensibilis / irremissibilis* = "unintensible / irremissible" (0030 p8 s2); *impermistus* = "unmingled"; *medietas* = "middle";
  *contrarietas* = "contrariety"; *susceptibilis* = "susceptible"; *propinquitas* = "nearness"; *adaequari* = "to be made equal";
  *supervadere* "to go beyond" (stint 9); *supergressa* "going beyond" (stint 9 *supergredi*); *praeesse* "to be over / be set over"
  (stint 6).
- *discretio* = "discernment" (stint 9); *traditio* = "tradition" (stint 1 crux 17); *communitas / communio* = "community / communion"
  (§0).
- **The close** (0032 s10): *a rhetore Victorino* = "by Victorinus the rhetor"; *gemina expositione* = "by a twin exposition" (the two
  editions of the commentary); *ad praedicamenta servienti* = "serving for the predicaments", roman, as the subject matter (stint 2
  rule).
- **Cited word:** 0030 p3 s8 *Ipsum … semper* = "the *always* itself", italic as stint 2's cited words.

### Cruces

1. **0031 p5 s6 (156A) *et ejus quod es accidens*.** Our scan (p81, 600 dpi) sets *es* at the end of the line (no *t*), as the TEI;
   w2 p82 prints *quod est accidens*. E11: the English renders *est*, "that which is accident"; pending TEI patch; no marker.
2. **0032 p1 s7 (158C) *remissionibus atque intersionibus*.** Our scan (p82, 600 dpi) sets *in-|ter sionibus*, a broken *n* that reads
   as *r* with a gap; the TEI has the non-word *intersionibus*; w2 p83 prints *intensionibus*. E11: the English renders "by remissions
   and intensions"; pending TEI patch; no marker.
3. **0031 p3 s9 (155C) *Natura itaque species; ut proprium semper subjectis adest, sed actu species, proprium vero non semper actu*.**
   Our scan (p81) sets the semicolon, as the TEI, which leaves *Natura itaque species* without a verb; w2 p82 sets no point (*species
   ut proprium semper subjectis adest*), which construes. E11 (punctuation): the English follows w2, "By nature, therefore, species,
   as property, is always present to subjects, but in act species, and property not always in act"; pending TEI patch; no marker.
4. **0030 p6 s1 (152D) *et nigrum similiter*.** The lemma ends with a comma on our scan (p79, 600 dpi); w2 p80 and the TEI have a full
   stop. Under E11 the TEI already has the construing printing's reading, so nothing is patched; the English ends with a full stop.
5. **0030 p9 s5 (153D) *quae cuncta accidentia sunt Aethiopis, species est, quae est homo, intra se plurima accidentia videtur
   includere*.** Both printings (p80; w2 p81) print *species est, quae est homo*. The first *est* has no clause to stand in (*species …
   videtur includere* is the main clause). Rendered as printed, every word kept: "species is, which is man, seems to include within
   itself very many accidents". No marker: no polarity is in play.
6. **0030 p9 s7 (153D) *quo fit ut differentia quidem non contineantur a specie*.** Both printings (p80; w2 p81) print *differentia*
   with the plural *contineantur*. *differentia* is taken as the plural it governs (the sentence is about the differences, and *plures
   differentiae* follows): "the differences indeed are not contained by species". The negation is carried. No marker: the number
   changes nothing in the sense.
7. **0030 p9 s11 (154A) *quod differentia contrariae permisceri, ut ex eis fiat aliquid, non queunt*.** Both printings (p80; w2 p81)
   print *differentia contrariae* with *queunt*. As crux 6, rendered as the plural the sentence requires: "that contrary differences
   cannot be mingled". The lemma it expounds has *contrariae differentiae* (0030 p8 s3). No marker.
8. **0030 p9 s11 (154A) *Illa quoque eorum est differentia*.** w2 p81 omits *est* (*eorum differentia, quod*). Both construe; our scan
   (the TEI's reading) is kept.
9. **0031 p3 s12 (155D) *proprium est quod uni et omni et semper speciei adest*.** w2 p82 omits *uni* (*quod et omni et semper*). Our
   scan (the TEI's reading) construes and is kept: "property is that which is present to one, and to all, and always, to the species".
10. **0030 p1 s2 (150D) *cur dicatur species … praedicari, cum … quaedam qualitas esse videatur.*** The plate sets a full stop, not a
    `?` (p78). The English keeps the question's words and the plate's full stop (stint 1 crux 12).
11. **0031 p1 s4 (154D) *An magis intelligendum est hoc modo dictum, tanquam si diceret, …*** The plate (p80; w2 p81) sets no `?` at the
    end of this long alternative. The English keeps the question's form, "Or is it rather to be understood …", and the plate's full
    stop, as crux 10.
12. **0030 p1 s1 (150D) *dicens: Differunt quidem species in eo quod quid sit praedicatur, differentia autem in eo quod quale sit*.**
    Boethius's paraphrase of the lemma (0029 p5 s1), roman after the colon as §1 requires: "saying: They differ indeed, species is
    predicated in respect of what it is, but difference in respect of of-what-quality it is."
13. **0030 p1 s3 (150D) *humanitas vero non solum est qualitas, sed tantum qualitate perficitur*.** "but humanity is not only quality,
    but is only perfected by quality": the *non solum … sed tantum* is kept as printed (both printings), though the sense is "not
    merely a quality, but a thing perfected by quality". One negation, carried.
14. **0030 p1 s4 (151A) *qualitas vero ipsa pura simplexque nullo modo est*.** The subject is *species* (from the clause before):
    "but it is in no way itself pure and simple quality, but a substance effected from qualities".
15. **0030 p9 s9 (154A) *una enim quaeque substantia neque contrahi neque remitti potest*.** Both printings print *contrahi* (not
    *intendi*): "for each one substance can be neither contracted nor remitted". Kept (cf. 0029 p4 s1 *nec … remissione contrahuntur*).
16. **0030 p9 s11 (154A) *accidentia vero contraria, et quaedam medietas ex alterutra contrarietate conjunguntur*.** Two subjects with
    one verb, kept: "but contrary accidents, and a certain middle out of either contrariety, are conjoined".
17. **0031 p5 s6 (156B) *et quod sicut species de his quae continet individua, aeque de pluribus, ut accidentia individuis
    praedicantur*.** The comparison is set twice (*sicut … ut*) and the first member has no verb of its own; rendered as printed:
    "and that, just as species is predicated of the individuals which it contains, equally of many, as accidents are predicated to
    individuals". s7 *quibus accidit* keeps the singular: "which it befalls".
18. **0031 p7 s1 (156C) *Quod nunc proprium speciei et accidentis se exsequi pollicetur, tale proprium intelligendum est, quod superius
    dictum est, ad comparationem dicatur differentium rerum*.** The relative *quod* answers *tale* and the clause *quod superius dictum
    est* stands inside it: "The property of species and accident which he now promises that he will follow out is to be understood as
    such a property as was said above, that it is said with respect to the comparison of differing things" (stint 9 *ad alterius
    comparationem*).
19. **0031 p9 s2 and 0032 p1 s9: one ⟦s⟧ over two printed sentences.** The stamp runs *participant. [0157D] Quod si proprium* and
    *assignavimus. [0158D] Fortasse autem* inside one sentence each. The English repeats the id after each anchor (⟦s2⟧ … ⟦s2⟧ [0157D],
    ⟦s9⟧ … ⟦s9⟧ [0158D]), as stint 10 did with ⟦s4⟧.
20. ***hoc esse A quod B*.** 0032 p1 s4 *Nam quod risibile est, homo est: et quod homo, risibile* is the idiom and is given
    subject-first: "For what is risible is man: and what is man, risible". 0031 p1 s2 *ut est homo risibilis, ita est risibile homo* is a
    comparison of two predications, "as man is risible, so the risible is man". No other instance in 150D–158D.
21. **0030 p3 s9 (152A–B) *Nunquam enim fieri potest, ut per naturae ipsius proprietatem non semper homo bipes sit*.** A doubled
    negative, kept literal (ruling 2): "For it can never come about that, by the property of nature itself, man is not always biped".
    The English does not flip (the sense is "man is by nature always biped"), so no `[cj:]`.
22. **Column anchors that cannot sit at their Latin word in English order:** 0030 p3 s3 [0152A] (*subjectis [A] adest*) "always present
    to subjects, [0152A] as property is"; p9 s12 [0154B] (*jungi [B] potest*) "can be joined into one: [0154B] but"; 0031 p3 s5 [0155C]
    (*vim [C] propriae praedicationis*) after "it holds the force"; p7 s5 [0157A] (*convenit [A] dicere*) "it is fitting to say [0157A]
    the same"; 0032 p1 s1 [0158B] (*specie [B] dicitur*) "said of one species [0158B] only". The rest stand at their Latin word.
23. **Second-printing differences noticed in passing (w2; our scan is the base, the TEI agrees with it, nothing patched unless named
    above):** 151B *rationabilitem*, 151B *species vera nullo* (broken), 154A *donontur* for *dicuntur* (broken), *eorum differentia*
    without *est* (crux 8), 154B *distantis* for *distantiis* (w2 p80–p81); 155C no point after *species* (crux 3), 155D *quod et omni*
    without *uni* (crux 9), 156A *quod est* (crux 1), *species et accidentis inseparabilis* for *speciei*, *singuli individuis* for
    *singulis* (w2 p82); 158C *intensionibus* (crux 2) (w2 p83). Broken sorts on our scan with a clean TEI: 151C *specici* (*speciei*,
    clean on w2 p80), 152B *quiaem* (*quidem*), 152D *differeiitiae*.

### Polarity read (chunks 0030–0032)

| Site | Latin | English |
|---|---|---|
| 0030 p1 s3 | *non solum est qualitas, sed tantum* | is not only quality, but is only |
| 0030 p1 s4 | *nullo modo est, sed* | is in no way …, but |
| 0030 p1 s5 | *non simplex, sed* | not simple, but |
| 0030 p1 s9 | *species vero nullo modo* | but species in no way |
| 0030 p1 s10 | *nulla speciei substantia* | no substance of a species |
| 0030 p1 s11 | *nulla unquam species* | no species is ever |
| 0030 p1 s12 | *non recte dixerit* | will not have spoken rightly |
| 0030 p1 s13 | *neque … neque* | neither … nor |
| 0030 p1 s14 | *nullo modo posse* | can in no way |
| 0030 p2 s2 | *sed non in eo quod semper rideat* | but not in that it always laughs |
| 0030 p3 s2 | *non relinquit* | does not leave |
| 0030 p3 s4 | *non semper esse bipedem* | man is not always biped |
| 0030 p3 s5 | *non in eo …, sed* | not in that …, but |
| 0030 p3 s6 | *nihil attinet; nihil … valet; non rideat* | touches nothing; avails nothing; does not laugh |
| 0030 p3 s7 | *non in eo …, sed* | not in that …, but |
| 0030 p3 s8 | *non actu …, sed natura* | not in act, but by nature |
| 0030 p3 s9 | *Nunquam … ut … non semper; non speciei …, sed* | it can never come about that … not always (crux 21); not the species …, but |
| 0030 p4 s2 | *sed non convertitur* | but is not converted |
| 0030 p5 s3 | *species vero differentiam minime* | but species upon difference in no way |
| 0030 p5 s5 | *non tenet; nulla ratione* | does not hold; by no account |
| 0030 p7 s5 | *nunquam videntur deserere; nunquam … derelinquit; ita nec; non relinquit; non potest; neque enim posset* | are seen never to desert; never abandons; so neither does; does not leave; cannot; for neither could it be |
| 0030 p8 s1 | *non continetur; non unius …, sed plurimorum* | is not contained; not of one …, but of very many |
| 0030 p8 s2 | *inintensibilis … irremissibilis* | unintensible … irremissible |
| 0030 p8 s3 | *impermistae* | unmingled |
| 0030 p9 s6 | *non solum …, verum etiam* | not only …, but also |
| 0030 p9 s7 | *non poterunt; non contineantur* | will not be able; are not contained |
| 0030 p9 s8 | *nulla praedicatione; nec proprie* | by no predication; neither … properly |
| 0030 p9 s9 | *neque contrahi neque remitti* | neither contracted nor remitted |
| 0030 p9 s10 | *nullam constitutionem* | no constitution |
| 0030 p9 s11 | *non queunt* | cannot |
| 0030 p9 s12 | *nihil* | nothing |
| 0031 p1 s2 | *non videtur* | does not seem |
| 0031 p1 s4 | *neque … neque* | neither … nor |
| 0031 p2 s1 | *impossibile est* | is impossible |
| 0031 p2 s3 | *non vero semper ridet* | but he does not always laugh |
| 0031 p3 s1 | *non de his … loquitur; nullo modo* | he is not speaking of; in no way |
| 0031 p3 s2 | *nequeunt, nec … permittuntur* | cannot, neither … permitted |
| 0031 p3 s3 | *nisi …, … non poterit* | unless …, there will not be able to be |
| 0031 p3 s6 | *non est dubium quin* | there is no doubt but that |
| 0031 p3 s7 | *non semper, sed* | not always, but |
| 0031 p3 s8 | *non vero semper; tametsi non rideant* | do not always; although they do not laugh |
| 0031 p3 s9 | *non semper actu* | not always in act |
| 0031 p3 s11 | *non opus est* | there is no need |
| 0031 p3 s13 | *non est dubium* | there is no doubt |
| 0031 p6 s4 | *non aequaliter* | not equally |
| 0031 p7 s2 | *non … solum, verum etiam; nec solum …, verum etiam* | not … alone, but also; and not … alone, but also |
| 0031 p7 s5 | *non unum accidens* | not one accident |
| 0031 p7 s6 | *nisi …, … non poterit; nisi …, non erit* | unless …, will not be able; unless …, there will not be |
| 0031 p7 s8 | *non informant* | do not inform |
| 0031 p7 s9 | *non suscipit* | does not undergo |
| 0031 p8 s1 | *nunquam consistant; non subsistit; ita nec* | never stand; does not subsist; so neither does |
| 0031 p9 s1 | *nec … ullo modo relinquit; non potest; non possunt* | does not leave … in any way; cannot; cannot |
| 0031 p9 s2 | *nullo alio nisi; nullas* | nothing else except; no likenesses |
| 0031 p10 s1 | *non solum …, sed etiam* | not only …, but also |
| 0031 p10 s2 | *non praedicatur* | is not predicated |
| 0032 p1 s1 | *minime; de nullo alio nisi* | in no way; of nothing else except |
| 0032 p1 s2 | *non tantum; minime* | not only; in no way |
| 0032 p1 s4 | *non ita* | not so |
| 0032 p1 s5 | *non possunt; minime* | cannot; in no way |
| 0032 p1 s6 | *nullo modo* | in no way |
| 0032 p1 s7 | *non aequaliter* | not equally |

No negation was dropped, added or moved. No marker was fired: no printed word in 150D–158D reverses the sense of its sentence. The three
readings that do not construe on our scan (cruces 1–3) are printing differences under E11, rendered from the second printing and filed as
pending patches. The one doubled negative (0030 p3 s9, crux 21) does not flip in English and is kept literal. The two number slips
(cruces 6–7) and the doubled *est* (crux 5) touch no polarity. The *hoc esse A quod B* sentence is subject-first (crux 20). Every `?` in
the English is on the plate (there are none in this range). **Cruces this stint: 23.**

## Orchestrator, blind read 2026-12-04 (Opus, all 33 chunks, findings written before cruces opened)
2 sites, both already logged; 0 new; 0 of ours.
- 103A (0012 p1 s12): the blind reader argues the "remaining part" of animate body set against animal is the plants (f01 sets Insensibile beside Animal under Corpus animatum; 116C *animatum atque insensibile, quae virgulta sunt*; 124A *animata vero et insensibilis perfecerunt plantam*). RULING: the [cj:] now gives the two-word repair first and keeps stint 5's one-word repair as the alternative; the English still renders the printed words.
- 123C (0019 p1 s25): blind reader would supply "as" ("not of the same genus as those which…"). RULING: kept as stint 7 ruled (crux 10). The printed grammar construes and suits the conclusion (irrational and immortal, from different divisions, could jointly constitute a substance); no polarity.
