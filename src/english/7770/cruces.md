# *In librum De interpretatione, editio secunda* (text 7770, work 2777; PL 64.393–640A), cruces

Boethius's second (greater) commentary on *De interpretatione*, six books. C14. Stint 1 (2026-12-22): setup (page maps, bounds, anchor
check, figures, notes, Greek, paragraphs, pre-chunk patches, chunking) and chunks 0000–0002 (393A–398D, 2,298 Latin words).
Chunked 2026-12-22: **95 chunks, 107,493 words** (`chunk-work.mjs` after 82 pre-chunk patches; `mark-sentences.mjs` run once:
334 paragraphs, 4,543 sentences). `data/plate-notes/coverage.json` backed up before chunking and restored after (cmp-verified).

## Titles, bounds, layout (reported, NOT changed)

- **Page maps (corners read on every page, pp. 202–325, all three copies).** Ours `raw/scans/pl064/pl064.pdf` (first printing):
  **PDF page = (column + 11)/2**, p202 = 393/394 to p325 = 639/640, no break. w3 `raw/scans/pl064-w3/pl64-w3.pdf` (first printing):
  **(column + 13)/2**, p203 = 393/394 to p326 = 639/640, no break. w2 `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (second
  printing): **(column + 5)/2** p199–p246 (393/394–487/488); **489/490 ABSENT**; **(column + 3)/2** p247–p307 (491/492–611/612);
  **613/614 ABSENT**; p308 = 615/616; **617/618 ABSENT**; p309 = 619/620; **621/622 ABSENT**; **(column − 3)/2** p310–p316
  (623/624–635/636); **637/638 ABSENT**; p317 = 639/640. Use w3 for the absent leaves. Running heads IN LIBRUM DE INTERPRETATIONE
  EDITIO SECUNDA. / AN. MANL. SEV. BOETII; signatures PATROL. LXIV. 13 (p202) … 20 (p314).
- **Begins** p202 (393) under a full-width title block: *AN. MANL. SEV. BOETII / IN LIBRUM ARISTOTELIS DE INTERPRETATIONE / LIBRI SEX.
  / EDITIO SECUNDA, SEU MAJORA COMMENTARIA. / LIBER PRIMUS*; then 393A *Alexander in commentariis*. 7771 ends 392D on p201. The block
  takes the top of p202, so both columns carry bands A–C only (no D printed): the TEI's lack of 393D/394D is right.
  Chunk 0000 holds only the title and LIBER PRIMUS (20 words: the first div opens with both heads before the 2,256-word prooemium
  paragraph); kept as the chunker made it.
- **Ends** 639A/640A (p325): an italic editor's note, *Ne quid in his Anicii Manlii Severini Boetii operibus possit amplius requiri,
  priorum et posteriorum Analyticorum Aristotelis libros Latinitate ab hoc auctore donatos, adjunximus, ubique studentes ne nostro
  defuisse videamur* (no final stop), then a rule and 7774's title. ⚑ w2 p317 prints *ne nostro of-|ficio defuisse*; **the first
  printing (ours p325, read at 200 dpi) has no *officio*.** TEI = first printing. Base text binds (clear, and it construes as an
  ellipse): no patch; the last stint translates *nostro* elliptically and cruxes w2's *officio*. 639B–D / 640B–D are not 7770's.
- **Anchor check (TEI `pbMonotonic: false`, 1,012 marks).** Missing bands: 393D, 394D (title block, above), 508A, 553D, 554D, and
  639B–D/640B–D (end). Every descent is the plate's two-column reading order at a full-width element, confirmed on the page
  thumbnails and crops: 434B→433 (LIBER SECUNDUS mid-p222), 488B→487 (LIBER TERTIUS p249), 518D→517 (LIBER QUARTUS p264),
  526D→525 (full-width list p268), 532B→531B (full-width table p271), 542A→541B (full-width table p276), 548A→547 (table p279),
  555→553 (table foot of p282), 564B→563 twice (LIBER QUINTUS + small tables p287), 602A→601 (LIBER SEXTUS p306), 634B→633B and
  634C→633 (*Praecedentes/Sequentes* tables p322). No anchor patch. ⚑ 508A (p256) and 553D/554D (p282, a table occupies the foot)
  are to be confirmed by the stints that collate those pages.
- **Heads.** The TEI carried **82 synthetic heads** (`<head>…...</head>`, the first words of the following lemma: Corpus Corporum's
  2023 "isolated heads moved to corresponding divs"); the plate prints none (405A, p208, at 200 dpi: the lemma is an indented italic
  paragraph). Removed pre-chunk (P1–P82, markup only). The 19 real heads: the title block; LIBER PRIMUS; DE SIGNIS. (398D); DE
  NOMINE.; DE VERBO.; LIBER SECUNDUS.; DE ORATIONE.; DE SUBJECTIS ET PRAEDICATIS ENUNTIATIONUM.; DE REGULIS OPPOSITORUM.; DE
  AFFIRMATIONE ET NEGATIONE UNA.; LIBER TERTIUS.; DE FUTURIS CONTINGENTIBUS.; LIBER QUARTUS.; DE ENUNTIATIONIBUS INFINITIS.; LIBER
  QUINTUS.; DE CONJUNCTIS ET DIVISIS ENUNTIATIONIBUS.; DE ENUNTIATIONIBUS MODORUM POSSIBILIS, CONTINGENTIS, IMPOSSIBILIS, ET
  NECESSARII.; LIBER SEXTUS.; QUAE MAGIS APTAE ENUNTIATIONES CONTRARIAE DICANTUR. (centred small heads seen on pp. 204, 215, 218,
  222, 236, 243, 247, 253, 265, 289, 295, 316; book heads full-width).
- **Paragraphs.** Every page's line geometry measured (300 dpi, per column, left offset against the running margin): 239 indented
  lines (and 179 centred or after-a-short-line candidates), every one either a TEI paragraph start already or a lemma's continuation line, a table row or a head. **TEI paragraphing =
  the plate; no paragraph patch.** Boethius's commentary paragraphs are long, so chunks over 1,600 words are single printed
  paragraphs (or a paragraph plus its lemma), kept whole as the C1 procedure requires: 0001 (2,256), 0003 (2,683), 0005 (4,145),
  0007 (2,036), 0013, 0015, 0017, 0019, 0021, 0025, 0035 (3,220), 0040, 0050, 0052 (3,412), 0054, 0057, 0070, 0072.
- **Foot notes: CHECKED ZERO**, all 124 pages, every layer (numbered, asterisk, letter): foot strips viewed page by page; only the
  signatures. `data/plate-notes/7770.tsv` is header-only. The one TEI `<note>` (635C, *(hoc quasi interrogativo modo dictum est.)*)
  is an inline parenthesis in the running text; the stint reaching 635C confirms it at the plate.
- **Figures (A8): 2**, both traced (`data/plate-figures/7770.tsv`, `7770/f01.svg`, `f02.svg`, SVGs viewed): **f01** p239, 468C–D:
  the two crossing rules of a square of opposition; its four corner labels are set in type and the TEI carries them as four
  paragraphs, so the trace is the rules only, caption empty. **f02** p241, 471A–B: the woodcut square of opposition (four
  double-ringed circles; *Contrariae, Subcontrariae, Subalternae ×2, Cōtra dictoriae ×2*; four roman labels above/below), the
  same block as 7771 f02; NOT in the TEI. Other diagrams with lines (p286 562B *Consentientes/Contrariae*; p307 603C
  *Contradictoriae/Contrariae* with *Necesse esse*) are type set at angles, no rules: the TEI carries their words as text (10897–
  10902, 13631–13633); text, like 7771's tables.
- **Tables (TEI carries as text; 7771 convention: one English row per printed row, cells ` | `):** 521/522 (p266), 525 (p268,
  `<list>`), 531/532 (p271), 541 (p276, `<table>`, with *Indefinitae/Definitae*), 547/548 (p279), 549 (p280), 553–556 (p282–283),
  557/558 (p284), 563/564 (p287), 565/566 (p288), 583/584 (p296), 601/602 (p306), 603/604 (p307), 607/608 (p309), 609/610 (p310),
  619/620 (p315), 633/634 (p322). ⚠ **553–556 (p282–283) is garbled in the TEI:** the plate prints a 20-row two-column table
  (*Est homo. / Non est …*, *Est justus non homo.* …, *Est justus Socrates.*), 554 continuing at the top of p283 (*Est non justus non
  homo. / Non est non justus non homo.* ×3); the TEI `<list>` (10395) keeps only the right-hand *Non est …* column and a 4-row
  `<table>` (10418) holds 4 of the p283 rows. The stint reaching 553 must restore the table from the plate (a patch with the plate
  behind it). Also 549A TEI *jutus* (p280 table) to be read.
- **Greek (18 `<foreign>` sites, 11 columns): all read** on ours (300 dpi) and w3/w2: 393C λέξις, λέξιν, φάσιν, λέξιν; 395D λέξις;
  396C Περὶ ἀξιωμάτων; 406A Φύσει γὰρ διηνέ-|χθησαντάτε νοήματα καὶ τὰ αἰσθηματα (the plate itself sets *διηνέχθησαντάτε* run
  together and *αἰσθηματα* without accent, both copies); 406B φαντασίας and the long *De anima* quotation (Ἔστι … φαντασμάτων);
  429C τὰ δὲ τῶν πέριξ; 430A τὸ περιπατεῖν, τοῦ περιπατεῖν, τῷ περιπατεῖν; 445D Μετὰ τὰ φυσικὰ; 447B κατηγορικαί; 450C
  κατηγορικήν; 487D κατηγορία, κατηγορικαί; 517D Περὶ ἐρμηνείας; 539D ἀναλυτικὰ. **Letters = TEI everywhere.** Breathings and
  accents on 406B Ἦ and 517D ἐρμηνείας are below the resolution of all three scans (both look smooth/plain): TEI kept, no patch.
  The stints reaching 406 and 517 re-read them at 600 dpi.

## §0. GLOSSARY (whole work; binding on every stint)

**Inherited from 7771 (glossary of record), every row, verbatim**, with the one ruled departure marked. Read for inheritance: the §0 of
every Tier C glossary (7784, 7772, 7781, 7773, 7788, 7789, 7787, 7774, 7777, 7775, 7778, 7769) for the minimum list and this
chunk's words; no conflict with 7771 except *praedicamentum* (ruled). Binding rulings: *colligere* "to infer"; *subalternus*
"subaltern"; *consecutio* "sequel" / *consequentia* "consequence"; *intelligentia* "intelligence" / *intellectus* "understanding";
*potestas* "power" / *potentia* "potency"; *passio* "passion" / *affectio* "affection", *pati* "to suffer"; *hoc esse A quod B* "what
is B is A"; *tu* "thou". First column = 7771's unless marked 7770.

| Latin | English | first | note |
|---|---|---|---|
| *interpretatio* | interpretation | 294D | the title word: *Περὶ ἑρμενείας … de interpretatione* "*On Interpretation*" |
| *vox; vocalis* | utterance; vocal | 294D | as 7784/7787. *in voce* "in utterance"; *prolatio vocis* "proffering of utterance" |
| *prolatio; proferre* | proffering; to proffer | 299B | kept apart from *vox* |
| *nomen* | name | 295A | the noun as part of speech too; *nomen infinitum* "infinite name"; *pronomen* "pronoun" |
| *verbum* | verb | 295A | the technical word throughout (Boethius's *verba nominaque* are verbs and names); *verbum infinitum* "infinite verb" |
| *vocabulum* | word | 295D | |
| *dictio* | diction | 311D | as 7772 |
| *oratio* | speech | 293D | one word for every use, incl. *partes orationis* "parts of speech", *oratio enuntiativa* "enunciative speech" |
| *sermo* | discourse | 294D | |
| *significare; significatio; significativus* | to signify; signification; significative | 294D | |
| *consignificare* | to co-signify | 302D | as 7772 |
| *designare* | to designate | 295A | |
| *nota* | mark | 297A | **new**. *earum quae sunt in anima passionum notae* "marks of the passions which are in the soul" |
| *signum* | sign | 296B | *DE SIGNIS* "ON SIGNS" |
| *passio (animae)* | passion (of the soul) | 297A | **new**. *pati* "to suffer" (297B *similitudinem … patiatur* "suffer a likeness"), kept visibly akin |
| *similitudo* | likeness | 297A | |
| *intellectus* | understanding | 293D | as 7784; plural "understandings" |
| *intelligere; intelligentia* | to understand; intelligence | 294D | |
| *conceptio; concipere* | conception; to conceive | 297B | |
| *ratio* | reason / account | 297B | by sense: *animi ratione* "by the reason of the mind"; *tota ratio sensus* "the whole account of the sense" |
| *res* | thing | 297A | |
| *littera; scriptio* | letter; writing | 297A | |
| *natura; naturalis; naturaliter* | nature; natural; naturally | 296B | |
| *positio; ponere* | positing; to posit | 297C | *secundum hominum positionem* "according to the positing of men" |
| *placitum; secundum placitum* | pleasure; according to pleasure | 301C | tier ruling (Wilson 2026-12-22; 7784 conformed); follows 7787. Literal, so that *secundum ponentium placitum* "according to the pleasure of those who posit" keeps its agent |
| *propositio; proponere* | proposition; to put forward | 293D | *proponere* "to put forward / propose" by sense |
| *enuntiatio; enuntiativus; enuntiare* | enunciation; enunciative; to enunciate | 295B | |
| *affirmatio; affirmativus; affirmare* | affirmation; affirmative; to affirm | 296A | |
| *negatio; negativus; negare* | negation; negative; to deny | 296A | *adverbium negativum* "the negative adverb" |
| *contradictio; contradictorius* | contradiction; contradictory | 317C | |
| *contrarius; contrarietas* | contrary; contrariety | 319C | |
| *subcontrarius* | subcontrary | 320C | |
| *subalternus* | subaltern | 320B | **ruled** |
| *angularis* | angular | 321A | the diagonal pairs of the square |
| *contrajacens* | contrajacent | 351C | as 7787 |
| *consentaneus; consentiens* | consentaneous; consenting | 350D | table labels too |
| *oppositus; oppositio* | opposite; opposition | 319C | |
| *universalis; particularis; indefinitus; singularis* | universal; particular; indefinite; singular | 307C | *universaliter* "universally" |
| *determinatio; determinare* | determination; to determine | 312A | *omnis, nullus, quidam* as "determinations" |
| *finitus; infinitus* | finite; infinite | 304B | |
| *definitio (diffinitio); definire* | definition; to define | 296B | both spellings one English |
| *casus* | case | 305A | |
| *tempus; praesens; praeteritum; futurum* | time; present; past; future | 301A | *confinium temporum* "the border of times" |
| *verum / falsum; veritas / falsitas* | true / false; truth / falsity | 293D | |
| *mendacium; mentiri* | falsehood; to lie | 300A | as 7787 |
| *necesse; necessarius; necessitas* | necessary (*necesse est* "it is necessary"); necessary; necessity | 299B | |
| *possibilis; impossibilis; posse* | possible; impossible; can | 330B | |
| *contingens; contingere* | contingent; to be possible / to happen (by sense) | 329B | *futura contingentia* "future contingents". **Senses (fixer, after the blind read):** (a) "it is possible" where *contingit* renders the lemma's modal ἐνδέχεται and the commentary itself equates it with possibility (501C–D 0039 ⟦s7⟧ *non nobis contingit dicere, hoc est impossibile est dicere*; the *angulares contingit veras esse* lemmata 0053–0055; 0094); (b) "it happens" of an outcome (0023, 0038 ⟦p2⟧⟦s28⟧ ×3, 0043, 0045, 0078–0082); (c) *contingit dicere* of a consequence an argument is driven to, "it follows that one says": **departure**, 575A 0066 ⟦p3⟧⟦s1⟧ (lemma) and 575D 0067 ⟦s7⟧ only (blind read D, ruled); (d) in the modal chapters (0069–0082), where *contingens* is a mode beside *possibile*, "contingent" (*contingens esse* "contingent to be", *contingere esse* "to be contingent to be") |
| *utrumlibet; ad utrumlibet* | either-way; to either way | 314A | **new**. *ad utrumlibet* "to either way" |
| *potestas; potentia; actus* | power; potency; act | 306C | *actu* "in act". **ORCHESTRATOR RULING 2026-12-19:** *potestas* "power", *potentia* "potency" (as 7773), because 0030 (381A) sets them against each other (*non omnem potestatem … esse potentiam*); 7774's *potestas* "potency" left as shipped. 330D *potentia* corrected to "potency" |
| *modus* | mode / manner | 295A | "mode" for the modal propositions (*DE ENUNTIATIONIBUS MODORUM*), "manner / way" otherwise |
| *substantia; accidens* | substance; accident | 297D | *secundum accidens* "according to accident" |
| *genus; species; differentia; proprium* | genus; species; difference; property | 296B | |
| *praedicare; praedicatum; praedicativus* | to predicate; predicate; predicative | 295B | *praedicativae* (propositions) "predicative" |
| ***praedicamentum*** | **predicament** | 395B | **Departure from 7771 ("category"), by the C13 orchestrator ruling (2026-12-20; 7769/7789/7777):** this work sets them side by side, 487D *si κατηγορία praedicamentum est* and 447B *κατηγορικαί, id est praedicativae*; so *categoria*/κατηγορία stays "category"/Greek, *praedicamentum* "predicament"; *decem praedicamenta* "the ten predicaments" |
| *subjectum; subjicere* | subject; to subject | 302D | *in subjecto / de subjecto* "in a subject / of a subject" (f01) |
| *terminus* | term | 301C | |
| *compositio; componere; divisio; dividere* | composition; to compose; division; to divide | 299B | as 7772 |
| *simplex; compositus* | simple; composite | 293D | |
| *conjunctio; conjungere; copulare* | conjunction; to join; to couple | 295A | |
| *hypotheticus; conditionalis* | hypothetical; conditional | 295D | |
| *privatio; privatorius* | privation; privative | 329C | |
| *aequivocus; aequivocatio* | equivocal; equivocation | 302D | |
| *consequens; consequentia; sequi* | consequent; consequence; to follow | 304A | |
| *colligere; collectio* | to infer; inference | 318D | **ruled**. Literal gathering, if it occurs, gets a crux |
| *opinio; opinari; arbitrari* | opinion; to opine; to judge | 362B | |
| *interrogatio* | question | 296C | *interrogativa* (speech) "interrogative" |
| *dialecticus* | dialectical | 355C | |
| *adjacere; tertium adjacens* | to lie adjacent; third adjacent | 343A | |
| *transpositio; transponere* | transposition; to transpose | 353A | |
| *sigillatim* | one by one | 354C | (*singulatim*: see the consolidated rows below; two renderings, reported) |
| *hircocervus* | goat-stag | 300D | |
| *Peripateticus* | Peripatetic | 293D | |
| *Asystaton* (f01 caption) | Asystaton | 321B | Latin-letter transliteration printed in the woodcut; carried as printed |

**Additions and 7770 first columns (stint 1):**

| Latin | English | first (7770) | note |
|---|---|---|---|
| *locutio* | locution | 393C | as 7772; = λέξις (393C s17–18); its parts *litterae* "letters" |
| *dictio* | diction | 393C | as 7771; = φάσις (393C s18 *φάσιν dictionem interpretamur*) |
| *imaginatio (significandi)* | imagination (of signifying) | 393C | as 7777/7769 |
| *interpretatio* | interpretation | 394B | 394B s27 *Interpretatio … est vox articulata per seipsam significans*; the title *de Interpretatione* "*On Interpretation*" |
| *articulatus* | articulate | 393C | *articulata vox* "articulate utterance" |
| *percussio; percutere* | striking; to strike | 393B | of the tongue on the breath |
| *flatus* | breath | 393B | |
| *arteriae* | arteries | 393B | the windpipe, Boethius's word kept |
| *elementum* | element | 393B | as 7772 |
| *syllaba; conjunctio; articulus; casus* | syllable; conjunction; article; case | 394C / 395D | the *Poetics* list at 395D |
| *expositio; expositor; commentarius* | exposition; expositor; commentary | 393A / 395A | |
| *intentio (libri)* | intention (of the book) | 393B | |
| *titulus; inscriptio; inscribere* | title; inscription; to inscribe | 396D / 397B | |
| *perfectus / imperfectus (oratio)* | perfect / imperfect | 396A | as 7774; the five *partes* of perfect speech: *deprecativa, imperativa, interrogativa, vocativa, enuntiativa* deprecative, imperative, interrogative, vocative, enunciative (as 7771 0001) |
| *medietas* | mediation | 395B | *per intellectuum medietatem* "through the mediation of the understandings". **Departures by sense (ruled):** "middle" where it is the middle between contraries (stint 9; 0087 ⟦p2⟧⟦s12⟧–⟦s17⟧, 0091 ⟦p1⟧⟦s8⟧); "half" at the numerical site of stint 28 (0092 ⟦p2⟧⟦s9⟧, the proportion argument) |
| *conceptio (animi)* | conception (of the mind) | 395C | |
| *qualitas* | quality | 395C | *vocis quaedam qualitas* "a certain quality of utterance"; of propositions (*qualitas* = affirmative/negative) also "quality" |
| *quantitas* | quantity | 400C | of propositions (universal/particular) "quantity" (7784/7787/7789) |
| *simpliciter* | simply | 399B | as 7772 |
| *secundum aliquid* | in respect of something | — | not in this work's Latin (0 hits); listed by the brief |
| *determinatus / indeterminatus; determinatio* | determinate / indeterminate; determination | 394A / 466D | 394A *per linguam determinata* "determined through the tongue" (participle) |
| *consequentia* | consequence | 398C | *consecutio* does not occur (0 hits) |
| *colligere* | to infer | (ruled) | 398B *colligerentur* is the literal "be gathered together" (of men), and 398B *collecti* "gathered" (understandings): not the logical sense. **Literal (non-inferential) sites, stints 15–29, each a stated departure:** 0048 ⟦s8⟧ *Haec igitur colligens* "gathering"; 0050 ⟦s60⟧ *colligens* "gathering"; 0057 ⟦s46⟧ *colligitur … numerus* "is gathered" (a count); 0058 ⟦p26⟧⟦s1⟧ *calculis colligente* "gathering by reckonings"; 0064 ⟦p2⟧⟦s20⟧ *in unum collecta* "gathered into one"; 579A 0069 ⟦s1⟧ *una ratione colligit* "gathers together in one account" (summing up). Logical sense "infer": 0057 ⟦s11⟧, 589A 0072 ⟦s44⟧, 635C (0092). *congregare* "gather together" is not this term |
| *passibilis* | passible | 398B | kin to *passio* |
| *utilitas* | utility | 398B | |
| *considerator* | considerer | 398C | the agent noun kept |

**Consolidated from the stint sections, stints 15–29 (fixer, after the blind read, 2026-12-22).** Each row transcribed from the
"Terms" bullet of its stint (cited); one rendering per term; departures stated with their sites. No English in any chunk was changed
to make this table. Where the English carries two renderings of one term in one sense with no stated reason, the row says
**CONFLICT** and the case is reported (Fixer section, below) rather than changed. Terms already in the rows above are amended there
(*contingere*, *medietas*, *colligere*, *sigillatim*), not repeated. Stints 2–14 keep their rows in their own sections (outside this
consolidation's brief).

| Latin | English | first (7770) | stint / note |
|---|---|---|---|
| *breviarium* | breviary | 518D (0046) | 15; the promised abridgement |
| *commentatio* | commentation | 433C (0014) | 15, 20, 24; also 0035, 0046 ×2, 0062, 0077. Wilson 2026-12-22: "commentation" throughout (0072 ⟦p1⟧⟦s63⟧ changed). *commentum* "commentary", *commentari* "to comment" (601B, stint 24); *commentarius* "commentary" (row above) |
| *diffusio; diffundere; diffuse* | diffusion; to diffuse; diffusely | 518D | 15 |
| *stylus* | style | 518D | 15; manner of writing |
| *altitudo; subtilitas; prolixitas* | depth; subtlety; prolixity | 518D | 15, 17 |
| *ambulabilis* | walkable | 519C (0046) | 23, 26 (7771's English); *visibilis* "visible". **CONFLICT:** 0046 ⟦p4⟧⟦s12⟧, ⟦s29⟧ "able to walk" (stint 15) against "walkable" 0073 ⟦p3⟧⟦s2⟧, ⟦p4⟧⟦s7⟧, 0084 ⟦p1⟧⟦s4⟧, ⟦p2⟧⟦s50⟧–⟦s52⟧; no reason stated |
| *universalitas; particularitas* | universality; particularity | 0046 | 15, 18, 20, 29 |
| *proprietas* | property | 0046 | 15 |
| *subripere* | to steal away | 522D | 15 |
| *subaudire; subauditio; subintelligere* | to understand beneath; understanding beneath | 523A | 15, 20, 25, 27; two verbs, one English (no pair set against each other) |
| *perficere* | to effect | 522B | 15 |
| *privare ac destruere* | to deprive and destroy | 524B | 15; *destruere* "destroy" (stint 2 row); **departure** "pull down" at the 622D doublet *destruat ac perimat* only (stint 27, logged) |
| *perimere; interitus; auferre; subruere* | to destroy; destruction; to take away; to undermine | 0067–0070 | 22, 27, 28 |
| *tollere* | to do away with | 400B (ruled) | 22 (*tollit* ⟦s30⟧ 0070 "does away with"); "take (up)" where a word or syllable is moved (0015, 637A 0093 ⟦p6⟧⟦s1⟧ "takes up", stint 29; 0063 ⟦p1⟧⟦s7⟧ *sublatis omnis et non omnis* "taken away", 0068 ⟦p4⟧⟦s8⟧, ⟦s10⟧, the predicate removed). Wilson 2026-12-22: "do away with" where a thing is abolished (0019 ⟦s5⟧, 0040 ⟦s13⟧, 0041 ⟦p2⟧⟦s19⟧, 0060 ⟦p2⟧⟦s42⟧, 0085 ⟦p5⟧⟦s3⟧ changed); "take away" where something is taken FROM something (0048 ⟦s49⟧ ⟦s52⟧, 0060 ⟦p2⟧⟦s14⟧, 0040 ⟦s88⟧) |
| *contrajacens* | contrajacent | 0047 | 15, 20 |
| *extrinsecus* (of times) | outside | 0047 | 15 (7771) |
| *ratio* (lemma 520C) | account | 520C | 15 (7771); *ratio substantiae* "the account of substance" (stint 19) |
| *disputare; philosophari* | to dispute; to philosophize | 0046 | 15 |
| *Lycaeum; Stoici* | the Lyceum; the Stoics | 0046–0048 | 15 |
| *accidentia* | accidence | 0050 ⟦s28⟧ | 16; what befalls the four propositions; kept apart from *accidens* "accident" |
| *scriptura; scriptio* | writing | 0050 | 16; Alexander's emendation of Aristotle's text |
| *editio; edere* | edition; to put forth | 0050 ⟦s69⟧ | 16, 17, 24; *in prima editione* "in the first edition" (Boethius's own first commentary; 601C *editio prima / secunda*); *edere* of an expositor's exposition |
| *binarius; ternarius; quaternarius; quinarius; senarius; duodenarius* | binary; ternary; quaternary; quinary; senary; duodenary | 0050 / 0057 | 16, 19, 28 (*numerus* "number") |
| *rationabiliter; irrationabiliter* | reasonably; irrationally | 0050 / 0083 | 16, 26 |
| *solertissimus; acumen; facultas* | most skilful; acumen; faculty | 0050 | 16 |
| *concordare; concordans* | to accord; concordant | 0052 | 17 (*concordia* "concord") |
| *discrepare; discrepantia* | to disagree; disagreement | 424B | 17, 24, 29 |
| *dissidere; dissentire* | to dissent | 0052 / 0074 | 17, 24; two verbs one English, kept apart from *discrepare* |
| *discordare* | to be at discord | 0052 | 17 |
| *consentire; consentiens; consensus* | to consent (with); consenting; agreement | 0050 | 16–25 (§0 *consentiens*). Wilson 2026-12-22: of PROPOSITIONS "consent", noun "consent" (0071, 0073, 0075 ⟦s8⟧ ⟦s9⟧, 0085 changed). Of persons, or of a speaker conceding (0050 ⟦s85⟧; 0070 ⟦s22⟧, 0072 ⟦s50⟧), "agree" is a second sense and stands |
| *convenire; convenientia* | to agree; agreement | 514C | 18, 25 |
| *angulariter respicere; angulares* | to look at angularly; the angulars | 0052 | 17, 18 (*angularis* row above) |
| *secundum diametrum* | according to the diameter | 0055 | 18; the diagonal of the description |
| *dissimilitudo* | unlikeness | 0052 | 17 (against *similitudo* "likeness") |
| *conversio; convertere; econverso; conversim* | conversion; to convert (of propositions "to be converted with"); conversely; conversely | 0052 | 17, 23, 24, 25 |
| *praeloqui* | to say beforehand | 0052 | 17 |
| *latitudo* | breadth | 0052 | 17 |
| *caligo* | fog | 486D | 11, 17 (0026, 0034, 0052 ⟦s100⟧). Wilson 2026-12-22: "fog" throughout (0064 ⟦p2⟧⟦s1⟧ changed) |
| *animadvertere* | to take notice | 0052 ⟦s94⟧ | 17 |
| *definitus / diffinitus; indefinitus* | definite; indefinite | 0054 | 18, 20, 27, 29 (both spellings one English); *definito modo* "in a definite manner" |
| *participes* | partakers | 0054 | 18 |
| *rationalitas; rationabilitas* | rationality | 0054 / 0083 | 18, 26 |
| *rationabilis; irrationalis; irrationabilis; non rationalis* | rational; irrational; irrational; not-rational | 0054 / 0083 | 18, 26 |
| *naturalis / impossibilis / possibilis* (of terms) | natural / impossible / possible | 0054 | 18 |
| *distantia; distare* | distance; to stand apart | 0054 | 18, 29; kept apart from *differentia* "difference" |
| *speculari; speculatio* | to consider; consideration (7771) | 0054 / 0057 | 18, 19. **CONFLICT:** *speculari* "speculate" (0001 ⟦s67⟧, 0072 ⟦s41⟧, 0078 ⟦p2⟧⟦s4⟧, 0081 ⟦p1⟧⟦s4⟧), "contemplate" (0025 ⟦p1⟧⟦s8⟧, 0070 ⟦s50⟧), "regard" (0072 ⟦s36⟧), "consider" (0054 ⟦s7⟧); *speculatio* "speculation" (0016 ⟦p3⟧⟦s2⟧, 0094 ⟦p2⟧⟦s1⟧) against "consideration" (0057 ⟦s33⟧). Stints 23 and 29 list two of them without a reason |
| *perspicere; respicere; aspicere* | to examine; to look back; to look at | 0054 | 18 (7771) |
| *varietas; enumerare* | variety; to enumerate | 0054 | 18 |
| *agnoscere / cognoscere* | to recognize / to know | 0054 | 18, kept apart |
| *expositio; exponere; expositor* | exposition; to expound; expositor | 0055 | 16, 18, 21 |
| *ordinem turbare* | to disturb the order | 0055 | 18 |
| *nulla ratione; nulla rerum ratione* | by no reason; by no reason of things | 0043 | 18, 19 (house) |
| *nec non; sine nulla; potius quam nulla; nullus … nec … nec* | and also; without any; rather than … any; no one … either … or | 0003 / 0053 / 0046 / 0041 | 18; the Latin negative idioms rendered by their sense (fixer, idiom ruling): 0053 ⟦p2⟧⟦s1⟧, 0046 ⟦p4⟧⟦s17⟧, 0041 ⟦p2⟧⟦s6⟧ |
| *tertium adjacens* | third adjacent | 0057 | 19 |
| *solvere in participium atque verbum; participium* | to resolve into a participle and a verb; participle | 0057 | 19 |
| *notio veritatis* | the notion of truth | 0057 | 19 |
| *interrogare syllogismum* | to ask a syllogism | 0057 | 19 |
| *categoricus; praedicativus* | categorical; predicative | 0057 | 19 |
| *multiplicare; ducere per / in* | to multiply; to lead through / into | 0058 | 19 |
| *numerositas* | multitude | 0058 | 19, 27 |
| *perpendere; calculus; nominatim* | to weigh; reckoning; by name | 0058 | 19 |
| *dispositio; disponere* | disposition; to dispose (to set out) | 0058 | 19, 25, 29 |
| *subcontrarius* | subcontrary | 0058 | 19 |
| *aureum / ferreum saeculum* | the golden / iron age | 0058 | 19 |
| *particula negativa* | the negative particle | 0060 | 20 |
| *significantia* | significance | 0060 | 20 |
| *interrogatio; interrogare; responsio; respondere; petitio* | question; to ask; answer; to answer; asking | 0060 | 20, 21 (7771) |
| *conclusio* | conclusion | 0060 | 20 |
| *transponere; transferre* | to transpose; to transfer | 0062 | 20 |
| *permutare; permutatio* | to exchange; change | 0062 | 20 ("exchange" of a transposition); **by sense:** "to change" 0078–0081 (stint 25), *permutatio* "change" (stint 27) |
| *compositio orationis; mutatus ordo; ornamentum* | the composition of speech; the changed order; ornament | 0062 | 20 |
| *quadrupes; Romanus* | four-footed; Roman | 0062 | 20 |
| *extra* | apart | 0066 lemma | 21 (7771's row; 7771 prints *separatim* there) |
| *singulatim* | one by one | 0066 ⟦p2⟧⟦s1⟧ | 21. Wilson 2026-12-22: "one by one" (0076 ⟦p11⟧⟦s2⟧ changed) |
| *complexio; complecti* (of propositions) | complexion; to be complexed | 406C / 0066 | 21, 23 (7771's English "combinations / combined") |
| *citharoedus; simus; calvus / calvitium; latrabilis* | lyre-player; snub-nosed; bald / baldness; barking | 0066–0067 | 21 |
| *coelestis / marinus / terrenus; mansuetus* | heavenly / marine / terrestrial; tame | 0067 | 21 |
| *intercapedo; intervallum; requiescere* | interruption; interval; to rest | 0067 | 21 |
| *simplicitas; cautela; secta* | simplicity; caution; sect | 0067 | 21 |
| *dialectice; imperite / captiose* | dialectically; unskilfully / captiously | 0065 | 21 |
| *reprehendere; reprehensibilis* | to reprehend; reprehensible | 0065 | 21 |
| *optio; copia; annuere / abnuere* | option; opportunity; to assent / to refuse | 0065 | 21 |
| *hypotheticus modus … indemonstrabilis* | hypothetical mode … indemonstrable | 0067 | 21 |
| *substantialis; loquacitas* | substantial; loquacity | 0067 | 21 |
| *veraciter / vere* | truthfully / truly | 0067 ⟦s1⟧ | 22 (0067 ⟦s1⟧, 0068 ⟦s9⟧ "truthfully"; *vere* "truly" throughout) |
| *disjungere; dividere; subtrahere* | to disjoin; to divide; to subtract | 0068 | 22 |
| *modus* | mode | 0070 | 22; **by sense:** "manner" 0069 ⟦s18⟧ and in *quemadmodum* "how" |
| *circenses; incontingens; opinabilis / scibilis* | circus games; incontingent; opinable / knowable | 0069–0070 | 22 |
| *essentia* | essence | 585A (0071 ⟦s8⟧) | 23, 27 |
| *subsistentia; subsistendi qualitas / possibilitas* | subsistence; quality / possibility of subsisting | 587D | 23, 24 |
| *intercludere* | to shut off | 0071 ⟦p6⟧⟦s5⟧ | 23, 24 |
| *confinis* | borders on | 0072 | 23 |
| *possibilitas; impossibilitas; necessitas; contingentia; non impossibilitas* | possibility; impossibility; necessity; contingency; not-impossibility | 0071 | 23, 24, 25 |
| modal formulas | *possibile esse* "possible to be", *non possibile esse* "not possible to be", *possibile non esse* "possible not to be", *contingens esse* "contingent to be", *contingere esse* "to be contingent to be", *necesse esse* "necessary to be", *necesse esse non esse* "to be necessary not to be" beside *necesse (est) non esse* "(it is) necessary not to be" (each its printed form), *posse esse / non posse esse / posse non esse* "to be able to be / not to be able to be / to be able not to be", *potest non* "is able not to" (never "cannot"); *possibile est* "it is possible" as a mode, "the possible is" as subject | 0070 | 22, 23, 25 |
| *appositio* | apposition | 593C | 24 (7771) |
| *subscriptio; descriptio; ordo* (of a table) | subscription; description; order | 598C / 601A | 24 |
| *sempiternus; aeternus* | everlasting; eternal | 596D / 597A | 24, 27 |
| *susceptibilis* | receptive | 597C | 24 |
| *potestas / potentia* | power / potency | 597C | 24, 26 (ruled, kept apart) |
| *actus; actu; in actu* | act; in act | 597C | 24, 26 |
| *peripatetica disciplina; prooemium* | the Peripatetic discipline; prooemium | 601B / 601D | 24 |
| *contrarie; contradictorie* | contrarily; contradictorily | 0078 | 25, 27 |
| *idem valere* | to be worth the same | 0078 | 25 (7771) |
| *inconveniens* | inconvenient | 0078 | 25 (7771); *plurima inconvenientia* "very many inconveniences" (0066–0067) |
| *impedimentum; dubitatio* | impediment; doubt | 0079 | 25 |
| *aequivocus; aequivoce* | equivocal; equivocally | 0083 | 26 |
| *opposita valere / posse* | to be capable of opposites / can (do) opposites | 0083 | 26 (7771) |
| *calefactibilis; calefacere; frigefacere; frigescere; humectari* | capable of heating; to heat; to make cold; to grow cold; to be moistened | 0083 | 26 |
| *mobilis / immobilis* | movable / immovable | 0083 | 26 (7771) |
| *migrare; remigrare; transire; verti* | to migrate; to migrate back; to pass; to be turned | 0083 / 0089 | 26, 27 |
| *corporalis / incorporalis; corporeus; corruptibilis; divinus* | corporeal / incorporeal; bodily; corruptible; divine | 0083 | 26 |
| *motus* | motion | 0083 | 26 (*sex motus species* "six species of motion"; *motus animi* "motion of the mind", stint 27) |
| *incommodum; incongruus; ambiguitas; ambigere* | disadvantage; incongruous; ambiguity; to be in two minds | 0082–0084 | 26 |
| *adminiculari; disgregare; compensare; astruere; libare; memoriter* | to prop up; to disjoin; to make up; to establish; to sample; from memory | 0082–0084 | 26 |
| *integra consequentia* | a sound consequence | 0084 | 26 |
| *opinio / opinatio; opinari* | opinion / opining; to opine | 0086 | 27, 28 (7771, kept apart) |
| *arbitrari; putare; suspicari* | to judge; to think; to suspect | 0086 | 27, 28 |
| *oppugnare* | to assail | 0087 | 27 |
| *immediatus; immedietas* | immediate; immediacy | 0087 | 27 |
| *fallacia* | deceit | 0087 | 27 (7771) |
| *generatio; gigni; genitum / ingenitum* | generation; to be begotten; begotten / unbegotten | 0089 | 27 |
| *detrimentum* | loss | 0089 | 27 |
| *infinitas* | infinity | 0089 | 27 |
| *contrarietas* | contrariety | 0086 | 27, 29 |
| *affectio animi* | affection of the mind | 0089 | 27 (ruled *affectio* "affection") |
| *mendax; mendacior; mendacium* | lying; more lying; falsehood | 0089 | 27, 28 (7771) |
| *integerrima falsitas; bonitas* | the most entire falsity; goodness | 0089 | 27, 28 |
| *expetendus; vitabilis* | to be sought; to be avoided | 0089 | 27 |
| *usurpare* | to use | 0083 | 26, 27 |
| *nobilius; generosius* | nobler; more excellent | 0089 | 27 |
| *in Praedicamentis / in Categoriis* | in the *Predicaments* / in the *Categories* | 0083 / 0089 | 26–28 (predicament ruling; the title as printed, C13 *categoria* ruling) |
| *consequentia* (n. pl.) | consequents | 619C lemma | 27 (P193); "consequence" otherwise (§0) |
| *secundum se / per se; secundum accidens / per accidens; accidenter* | according to itself / through itself; according to accident / through accident; accidentally | 0090 | 28 (7771) |
| *secundum rem ipsam; secundo loco; principaliter* | according to the thing itself; in the second place; principally | 0090 | 28 |
| *implicitus; simplex* | involved; simple | 0090 | 28 (7771) |
| *proportio; praecedens / sequens* | proportion; preceding / following | 0092 | 28 |
| *verior / falsior; magis falsior* | truer / falser; more falser | 0091 | 28 |
| *parricidium* | parricide | 0091 | 28 |
| *expedire* | to dispatch | 0092 | 28, 29; **by sense:** "unfold" 637C *expediemus* (of a later treatment, as 7771) |
| *sententia; ordo sermonum* | sentence; the order of the speeches | 0089 / 0092 | 27, 28 |
| *argumentatio; argumentum (determinationis)* | argumentation; argument (of determination) | 0093 | 29 |
| *demonstratio; proponere; proferre* | demonstration; to put forward; to proffer | 0094 | 29 |
| *disjunctim; ingressus; enodare; notitia; Latinitas* | disjointly; entry; to unknot; knowledge; Latinity | 0093–0094 | 29 |
| *passiones animae / animi* | passions of the soul / of the mind | 637B | 29 (*anima* "soul", *animus* "mind", §0) |

**Running lists (binding to keep up, every stint):**

- ***placitum*** (7771 "pleasure; according to pleasure"; RULED by Wilson 2026-12-22: "pleasure" for the tier, 7784 conformed): 39 hits in our Latin, first in chunk 0008.
  Sites logged so far: none (chunks 0000–0002 have none).
  **Stint 4 (0008, 11 sites; all the *nomen* definition, sense "imposition by those who name", 7771's rendering kept):**
  1. 419C lemma ⟦p1⟧⟦s1⟧ *vox significativa, ad placitum, sine tempore* "an utterance significative, at pleasure, without time"
     (*ad placitum* "at pleasure", 7771 313C; 7771's lemma prints *secundum placitum* here: see lemma differences);
  2. 420D ⟦p2⟧⟦s15⟧ *non simpliciter, sed secundum placitum* "not simply, but according to pleasure";
  3. 420D ⟦s16⟧ *Secundum placitum vero est* "But that is according to pleasure";
  4. 420D ⟦s16⟧ *secundum quamdam positionem placitumque ponentis* "according to a certain positing and pleasure of the one who posits";
  5. 421B ⟦s24⟧ *ad ponentium placitum voluntatemque* "at the pleasure and will of those who posit";
  6. 421C ⟦s28⟧ *nomina esse secundum placitum* "names are according to pleasure";
  7. 421C ⟦s28⟧ *id est secundum ponentium placitum* "that is, according to the pleasure of those who posit";
  8. 421C ⟦s28⟧ *secundum placitum voluntatemque ponentis* "according to the pleasure and will of the one who posits";
  9. 421D ⟦s30⟧ *vox designativa et secundum placitum* "an utterance designative and according to pleasure";
  10. 422A ⟦s39⟧ *et significativae et secundum placitum* "both significative and according to pleasure";
  11. 422B ⟦s39⟧ *vox … significativa secundum placitum* "an utterance significative according to pleasure".
  (Sense at every site: what a name has by the positing will of those who impose it, against what signifies *naturaliter*;
  Boethius glosses it himself at ⟦s16⟧ and ⟦s28⟧ with *positio* and *voluntas*. A ruling of "convention" or "agreement" would
  replace "pleasure" at all eleven; "of the one who posits / those who posit" stands either way.)
  **Stint 5 (17 sites, 0009–0011; all the name/verb definitions, the same sense; 7771's rendering kept; running total 28 of 39):**
  12. 422D 0009 lemma ⟦p1⟧⟦s4⟧ *Secundum placitum vero* "But according to pleasure";
  13. 423A 0009 ⟦p2⟧⟦s4⟧ *cur sit additum quod dictum est secundum placitum* "why that was added which was said, according to pleasure";
  14. 423A ⟦s5⟧ *idcirco dictum est, secundum placitum* "for that reason it was said, according to pleasure" (⟦s6⟧ *Quod enim
      placuit ei qui primus nomina indidit* "what pleased him who first gave names": the verb, logged as kin, "pleased");
  15. 423B ⟦s11⟧ *positione et secundum ponentis quoddam placitum* "by positing and according to a certain pleasure of the one who posits";
  16. 423C ⟦s12⟧ *secundum ponentis placitum* "according to the pleasure of the one who posits";
  17. 423C ⟦s12⟧ *nomina secundum placitum significativa sunt* "names are significative according to pleasure";
  18. 423C ⟦s15⟧ *aliae secundum placitum designant* "some designate according to pleasure";
  19. 423C ⟦s16⟧ *Nomen ergo secundum placitum est* "A name, therefore, is according to pleasure";
  20. 423D ⟦s17⟧ *sed secundum placitum significatio* "but signification according to pleasure";
  21. 424A ⟦s22⟧ *Nomen autem secundum placitum est* "But a name is according to pleasure";
  22. 425A 0010 ⟦p2⟧⟦s17⟧ *et ad placitum* "and at pleasure";
  23. 425A ⟦s19⟧ *vocem designativam secundum placitum* "an utterance designative according to pleasure";
  24. 426C ⟦s49⟧ *et secundum placitum* "and according to pleasure";
  25. 426D ⟦s54⟧ *vox designativa, secundum placitum* "an utterance designative, according to pleasure";
  26. 427A 0011 ⟦p2⟧⟦s2⟧ *vox significativa secundum placitum* "an utterance significative according to pleasure" (the verb);
  27. 427A ⟦s3⟧ *et significativam, et secundum placitum* "and significative, and according to pleasure";
  28. 427B ⟦s11⟧ *voces significativae sint, et secundum placitum* "are significative utterances, and according to pleasure".
  (Again *ad placitum* "at pleasure", *secundum placitum* "according to pleasure", kept apart as 7771. 0012 has none.)
  **Stint 6 (0013–0015, 1 site; running total 29 of 39):**
  29. 436B 0015 ⟦s29⟧ *Oratio est vox significativa secundum placitum* "Speech is a significative utterance according to pleasure"
      (Boethius's own restatement of the speech definition; the same sense, imposition, as every earlier site). 0013, 0014 have none.
      (The next lemma, 440D *secundum placitum* (0016), and its comment are stint 7's.)
  **Stint 7 (0016, 10 sites; running total 39 of 39 counted by stint 1; a grep of the Latin now finds 40 *placit-* tokens, so one
  site remains for a later stint; 0017–0019 have none):** all the same sense (speech and its parts as imposed by positing, against
  *naturaliter* / *secundum naturam* / *instrumentum*); 7771's renderings kept.
  30. 440D 0016 lemma ⟦p1⟧⟦s1⟧ *sed (quemadmodum dictum est) secundum placitum* "but (as has been said) according to pleasure";
  31. 440D ⟦p2⟧⟦s1⟧ *Secundum placitum esse orationes* "That speeches are according to pleasure";
  32. 440D ⟦s1⟧ *quod earum partes sunt ad placitum* "that their parts are at pleasure";
  33. 440D ⟦s2⟧ *secundum placitum positionemque formatur* "is formed according to pleasure and positing";
  34. 440D ⟦s3⟧ *orationem secundum placitum esse* "that speech is according to pleasure";
  35. 441A ⟦s8⟧ *non eam naturaliter significare dicunt, sed ad placitum* "say that it does not signify naturally, but at pleasure";
  36. 441B ⟦s13⟧ *quoniam oratio ad placitum non naturaliter est* "since speech is at pleasure, not naturally";
  37. 441B ⟦s13⟧ *orationis ad placitum positas* "the parts of speech were posited at pleasure";
  38. 441C ⟦s13⟧ *secundum placitum omnis oratio esse monstratur* "every speech is shown to be according to pleasure";
  39. 441C ⟦s13⟧ *quod autem secundum placitum est, non est secundum naturam* "but what is according to pleasure is not according to
      nature" (the site that sets *placitum* directly against *natura*: a "convention" ruling reads cleanly here too).
  **Stint 8 (0020–0023): no *placit-* site** (grep of the four Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  462B.
  **Stint 9 (0024–0027): no *placit-* site** (grep of the four Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  472D.
  **Stint 10 (0028–0031): no *placit-* site** (grep of the four Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  481C.
  **Stint 11 (0032–0034): no *placit-* site** (grep of the three Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  488B.
  **Stint 12 (0035–0036): no *placit-* site** (grep of the two Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  498B.
  **Stint 13 (0037–0040): no *placit-* site** (grep of the four Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  507C.
  **Stint 14 (0041–0045): no *placit-* site** (grep of the five Latin chunks: zero). Running total 39 of 40; the fortieth lies beyond
  518A.
  **Stint 15 (0046–0049): no *placit-* site** (grep of the four Latin chunks: zero). ⚑ **The fortieth token is found, and it is not
  a site:** a grep of all 95 Latin chunks returns 40 *placit-* tokens, every one in 0008–0016 (0008 twelve, 0009 ten, 0010 four,
  0011 three, 0015 one, 0016 ten), and the twelfth in 0008 is the chunk's frontmatter `incipit:` line (*Nomen igitur est vox
  significativa, ad placitum, sine*), a copy of site 1 (419C lemma), not text. Stint 7's grep counted it. **The list is complete at
  39 sites; no *placitum* site remains for any later stint** (0050–0094 have none).
- ***animus*** (rendered "mind", as 7769; tier split pending "mind"/"spirit"): 74 hits. Logged: 395A s39 *in animi intellectibus*
  "in the understandings of the mind"; 395B s40 *intellectus animi* "the understandings of the mind"; 395C s41 *animi medius …
  intellectus* "the mediating understanding of the mind"; 395C s44 *conceptiones animi* "the conceptions … of the mind"; 396A s53
  *animus exspectat audire* "the mind still expects to hear"; 397C s81 *de intellectibus animi* "about the understandings of the
  mind"; 398B s93 *passiones animi* "passions of the mind" (beside *passiones animae* "passions of the soul", 397C, 398A: kept apart);
  398C s97 *animum … adverterit* "has turned his mind". Stint 2 (0003): 402C s81 *conceptiones animi* "the conceptions … of the
  mind"; 402D s90 *in animi conceptione* "in the conception of the mind"; 404D s123 *animi atque intellectus orationem* "the speech
  of the mind and of the understanding"; 404D s124 *animi conceptiones* "the conceptions of the mind". (0004 lemma *anima* "soul",
  kept apart.) *placitum*: none in 0003–0004.
  Stint 3 (0005, 14 hits in 12 sentences, all "mind"): 406D/407C s40 *in animo* "in the mind"; 407D s45 *conceptiones animi* "the
  conceptions … of the mind"; 408D s58 *animi conceptionem* "conception of the mind"; 409D s70 *in animo* "in the mind"; 409D s71
  *ad animum* "to the mind" (beside *in animam*, *in anima* "into / in the soul" in the same sentence, kept apart); 410A s72
  *passiones animorum* "these passions of minds" (plural; beside *animae passio* "passion of the soul" in the same sentence) and *in
  animi intelligentia* "in the intelligence of the mind"; 410A s73 *in animo* ×2 "in the mind"; 410C s79 *intellectus animi* "the
  understandings of the mind"; 411B s85 *animi intellectus* "the understandings of the mind"; 411C s91 *intellectus animi* "the
  understandings of the mind"; 412D s114 *accommodat animum* "fits his mind"; 413C s126 *passionem animi* "a passion of the mind"
  (beside *passiones animae* "passions of the soul" throughout: kept apart). *placitum*: none in 0005–0006.
  Stint 4 (4 hits, all "mind"): 414D ⟦s3⟧ (0007) *quae in animo et cogitatione versantur* "which dwell in the mind and in
  thinking"; 420C ⟦p2⟧⟦s14⟧ (0008) *doloris animi* "of grief of the mind" and *vel animi vel corporis passionem* "some passion either
  of the mind or of the body" (against *corporis*); 422C ⟦s42⟧ *unam tantum animi passionem intellectumque* "only one passion of
  the mind and understanding" (beside *animae passionum* "passions of the soul" in 0007 ⟦s1⟧, ⟦s35⟧, ⟦s37⟧: kept apart).
  Stint 5 (0009–0012): **no *animus* site** (and no *anima*); *animal / animalia* "animal(s)" only.
  Stint 6 (16 sites, all "mind"): 0013 (430B–431C, the hearer's mind coming to rest): ⟦s11⟧ *audientis quoque animus progreditur*
  "the mind of the hearer also progresses", *animus audientis … vadit* "the mind of the hearer goes"; ⟦s12⟧ *audientis animus
  conquiescit* "the mind of the hearer comes to rest"; ⟦s13⟧ *animus audientis* "the mind of the hearer", *ejus animus … constituitur*
  "his mind is established"; ⟦s14⟧ *audientis animum constituit* "establishes the mind of the hearer", *animus auditoris* "the mind of
  the hearer"; ⟦s16⟧ *animus audientis* "the mind of the hearer"; ⟦s23⟧ *audientis animus requirit* and *animus audientis requirit*
  "the mind of the hearer asks" (×2); ⟦s25⟧ *coeperit animo* "has taken in … in mind", *constituitque animo* "establishes in mind",
  *animus ejus … errat* "his mind … wanders". 0014 (the Book II prooemium, 433B–C): ⟦s1⟧ *ubi desidia demittit animos* "when sloth
  lets the minds down", *animi uber horrescit* "the fertility of the mind bristles"; ⟦s3⟧ *amitti animum* "the mind is lost". *mens*
  is also "mind" (0013 ⟦s25⟧ *mente comprehendit* "comprehends with the mind"; 0014 ⟦s1⟧ *exercendae mentis* "of exercising the
  mind", ⟦s3⟧ *vis mentis* "the force of the mind"; 0015 ⟦s69⟧ *Aristotelis mentem* "the mind … of Aristotle"): never set against
  *animus* in these chunks, so the one English serves (7769 §0 row *animus; anima; mens* "mind; soul; mind"). A "spirit" ruling
  would touch 0014 ⟦s1⟧ *animi uber* first. 0015 has no *animus*.
  Stint 7 (0016–0019, 1 site, "mind"): 446C 0017 ⟦s61⟧ *Convertamus nunc animum ad eas* "Let us now turn the mind to those" (the
  expositor's own turn of attention). No *anima*/*mens* site except 0019 ⟦s57⟧ *anima immortalis* "the soul is immortal" (the
  example proposition, *anima*, kept apart as "soul").
  Stint 8 (0020–0023): **no *animus* and no *anima* site** (grep: zero; 0021 *animal* "animal" only). One *mens*: 460A 0023 ⟦s17⟧
  *praedicet de Catone fortitudinem mentis* "predicate of Cato fortitude of mind" (set against *imbecillitatem corporis* "the
  weakness of the body").
  Stint 9 (0024–0027, 4 *animus* sites, all "mind"): 462C 0025 ⟦s3⟧ *ad qualitatem intellectus et conceptionis animi* "to the
  quality of the understanding and of the conception of the mind"; 462D ⟦s8⟧ *quoties enim aliquid tale animo speculamur* "whenever
  we contemplate some such thing in the mind" (beside *in mentis cogitatione* "in the thinking of the mind", same sentence: both
  "mind", never set against each other); 463A ⟦s12⟧ *audientis animus* "the mind of the hearer"; 471A 0027 ⟦s49⟧ *quod animo
  cogitationeque conceptum est* "what has been conceived by the mind and by thinking". One more *mens*: 470D 0027 ⟦s45⟧ *quoscunque
  sibi mens considerantis effinxerit* "whatever the mind of one considering has fashioned for itself". No *anima*.
  Stint 10 (0028–0031): **no *animus* and no *anima* site** (grep: zero; *animal* "animal" only). One *mens*: 474C 0028 ⟦s26⟧ *ad
  subcontrarias mens ducitur auditoris* "the mind of the hearer is led … to subcontraries". (The grep's 0031 hit *mentis* is *argumentis*,
  481A ⟦s32⟧, not a *mens* form.)
  Stint 11 (0032–0034): **no *animus*, *anima* or *mens* site** (grep: zero; *animal* "animal" only, 484A, 485A, 486B).
  Stint 12 (0035–0036, 2 *animus* sites, both "mind"; 1 *anima*): 490A 0035 ⟦s42⟧ *amicum, quem in animo habebam quaerere* "a friend whom
  I had it in mind to seek"; 492D 0035 ⟦s86⟧ *imaginationes quaedam concurrunt animo* "certain imaginations run together to the mind"
  (beside *ratio perpendit* "reason weighs": never set against *anima*). *anima*: 492B ⟦s79⟧ *naturaliter … animam habere quamdam
  voluntatem* "the soul naturally has a certain will" (the Stoic doctrine; kept "soul"). No *mens*. *animal(ia)* "animal(s)";
  *animantibus* (P146) "living things"; *inanimatus* "inanimate".
  Stint 13 (0037–0040, 4 *animus* sites, all "mind"; no *anima*, no *mens*): 502C 0039 ⟦p2⟧⟦s17⟧ *hanc ineptiam, nec animus sibi ipse
  fingere potest* "this ineptitude, not even the mind itself can feign to itself"; 506B 0040 ⟦s73⟧ *peccantium animus magis
  consideretur* "the mind of those who sin is considered more" and *puniatur animus non perfectio* "the mind is punished, not the
  accomplishment"; 506D 0040 ⟦s87⟧ *tam impia ratione animo torqueatur* "be tormented in mind by so impious a reasoning".
  Stint 14 (0041–0045, 5 *animus* sites, all "mind"; 1 *anima* "soul", 1 *mens* "mind"): 509A 0041 ⟦p2⟧⟦s17⟧ *ad continendos
  animos hominum* "for holding in the minds of men"; 509A ⟦s18⟧ *Quod si seipsi animi non regunt* "But if minds do not rule
  themselves"; 509B ⟦s22⟧ *animus noster ratione formatus* "our mind formed by reason"; 509C ⟦s25⟧ *rationi quoque mentis et animi
  cogitationi* "to the reason of the mind and to the thinking of the mind" (*mens* and *animus* side by side, both "mind": the
  doublet is visible only in the Latin, logged for the tier's "mind"/"spirit" ruling); 509D ⟦s32⟧ *et animi quoque ratione* "and also
  in the reason of the mind". *Anima* 509D ⟦s33⟧ *Anima vero velut alligata corporibus* "But the soul as though bound to bodies"
  (kept apart). None in 0042–0045.
  Stint 15 (0046–0049, 1 *animus* site, "mind"; no *anima*, no *mens*): 524C 0048 ⟦p1⟧⟦s54⟧ *quod si quis ad illa revertitur vel hic
  intendit animum* "but if anyone returns to those or directs his mind here". (*animal*, *animalia* 520A 0046 ⟦s27⟧, ⟦s29⟧: "animal",
  not this term.)
  Stint 16 (0050–0051, 1 *animus* site, "mind"; no *anima*, no *mens*): 530B 0050 ⟦s70⟧ *et quantum valet animum lector intendat*
  "and let the reader direct his mind as far as he is able" (the same phrase as 524C).
  Stint 17 (0052–0053, 1 *animus* site, "mind"; no *anima*, no *mens*): 540C 0053 ⟦p2⟧⟦s8⟧ *Alii vero qui Aristotelis animum
  penitus inspexerint* "But others, who have looked deeply into the mind of Aristotle" (the intention of the author, as 0015
  ⟦s69⟧ *Aristotelis mentem*: a "spirit" ruling would want care here). 539A 0052 ⟦s94⟧ *animadvertit* is the verb, not this term.
  Stint 18 (0054–0056): **no *animus*, *anima* or *mens* site** (grep: zero).
  Stint 20 (0059–0062, 1 *animus* site, "mind"; no *anima*, no *mens*): 564C 0062 ⟦p4⟧⟦s5⟧ *et sese vel nolentibus hominum auribus
  animisque patefacit* "lays itself open even to the unwilling ears and minds of men" (Book V prooemium's sequel, on Cicero's word
  order). *animosius* (563C 0062 ⟦p2⟧, the prooemium) is the adverb "more spiritedly", not this term.
  Stint 21 (0063–0066): **no *animus* and no *mens* site** (grep: zero). *anima* ×5, 571D–572A 0065 ⟦p2⟧⟦s19⟧–⟦s21⟧ (*putasne anima
  ignis est … ut sit anima … aquam esse animam vel terram … neque aquam animam esse … Quae res est ergo anima?*): "the soul" (the
  question about the soul's substance), kept apart. *animal*, *animata* ("animate") are not this term.
  Stint 22 (0067–0070): **no *animus* and no *anima* site** (grep: zero; *inanimatum* 579B "inanimate", *animal* "animal" only).
  One *mens*: 582D 0070 ⟦s38⟧ *et Analyticorum mentem nobis apertissima luce vulgabit* "and it will publish to us the mind of the
  *Analytics* in a most open light" (the intention of a book, as 540C *Aristotelis animum* and 0015 ⟦s69⟧ *Aristotelis mentem*).
  Stint 23 (0071–0073, 4 *animus* sites, all "mind"; no *anima*, no *mens*): 589B 0072 ⟦s49⟧ *In id enim intendendus est animus*
  "For the mind must be directed to this"; 589C ⟦s51⟧ *Quare ad modum intendendus est animus* "Wherefore the mind must be directed
  to the mode"; 589D ⟦s58⟧ *ut non intendere debeat animum auditor* "that the hearer ought not to direct his mind"; ⟦s59⟧ *illuc
  animi dirigenda intentio est* "the intention of the mind must be directed there" (the hearer's attention: a "spirit" ruling would
  not suit these four). *animal* 589A ⟦s45⟧ is not this term.
  Stint 24 (0074–0077, 1 *animus* site, "mind"; no *anima*; 2 *mens* sites, "mind"): 594B 0074 ⟦p2⟧⟦s9⟧ *sed potius admodum
  intenditur animus audientis* "but rather very much is the mind of the hearer directed" (the hearer's attention, as 589B–D; the
  `[cj:]` on *admodum* reads *ad modum*). *mens*: 601A 0076 ⟦p2⟧⟦s58⟧ *ut non solum mente et ratione capiantur* "so that they may not
  only be grasped by the mind and by reason" (beside *subjectis oculis*, the eyes); 601C 0077 ⟦p2⟧⟦s5⟧ *ut qui in majoribus mentem
  intendere nequit* "so that he who cannot direct his mind to greater things" (the Book VI prooemium). Never set against *animus*.
  Stint 25 (0078–0081): **no *animus*, *anima* or *mens* site.**
  Stint 26 (0082–0084, 1 *animus* site, "mind"; no *anima*, no *mens*): 614B 0083 ⟦p2⟧⟦s17⟧ *Quod enim quisquis animi ratione vel
  appetentia vult* "For what anyone wills by the reason or by the appetite of the mind" (reason and appetite as the mind's
  faculties, against the irrational *natura*; a "spirit" ruling would not suit it).
  Stint 27 (0085–0089, 4 *animus* sites, all "mind"; 1 *anima*, "soul"; 1 *mens*, "mind"): 623D–624A 0087 ⟦p2⟧⟦s19⟧ *potest
  aliquid medium audientis [0624A] animus suspicari* "the mind of the hearer can suspect [0624A] something middle"; 624A ⟦s24⟧
  *secundum [0624B] quem motum animi* "according to [0624B] which motion of the mind"; 624B ⟦s26⟧ *non secundum unum motum animi*
  "not according to one motion of the mind"; 624D 0088 ⟦p2⟧⟦s9⟧ *quae de eadem quodammodo affectione animi proficiscuntur* "which
  proceed in a manner from the same affection of the mind" (all four the hearer's or opiner's mental act: a "spirit" ruling would
  not suit them). *anima*: 622D 0087 ⟦p1⟧⟦s1⟧ (lemma) *ea quae sunt in anima* "the things which are in the soul" (7771's English,
  same lemma). *mens*: 621C–D 0086 ⟦p2⟧⟦s1⟧ *prima quoque fronte legentium [0621D] mentibus ingeratur* "is thrust even at first
  glance upon the [0621D] minds of the readers". Never set against each other.
- **Lemma differences from 7771's printing of the same lemma:** 398D *Primum oportet constituere quid sit nomen, et quid **sit**
  verbum, postea quid negatio* (7770) vs 7771 (296C) *… et quid verbum, postea quid **est** negatio*. Each translated as printed.
  405A (0004) *Sunt ergo ea quae sunt in voce earum quae sunt in anima passionum notae, et ea quae scribuntur eorum quae sunt in
  voce … Quorum autem hae primo notae **sunt**, eaedem omnibus passiones animae sunt, et quorum hae similitudines **sunt**, res
  eaedem. De his itaque … de anima, alterius enim est negotii* (7770, no commas inside the first sentence; read at the plate p208)
  vs 7771 (0001 ⟦p3⟧, before 297B) *… in voce, earum quae sunt in anima passionum, notae, et ea quae scribuntur, eorum … hae primo notae,
  eaedem … quorum hae similitudines, res **jam** eaedem*. 7770 adds *sunt* twice and lacks *jam*; English follows 7770 ("are the
  same things", no "now"). Boethius's own quotations of the 398D lemma inside 0003 (399C *quid sit nomen et quid verbum*, no
  second *sit*; 401C *… et quid verbum, postea quid negatio et affirmatio*) are rendered as each prints.
  **414C–D (0006)** *Est autem quemadmodum in anima aliquoties quidem intellectus sine vero vel falso. Aliquoties autem cui jam … sic
  etiam in voce. Circa compositionem enim et divisionem est **veritas et falsitas**. Nomina igitur ipsa et verba consimilia sunt sine
  compositione **et** divisione intellectui, ut homo vel album, quando non additur aliquid. Neque enim **adhuc** verum **vel** falsum
  est, signum autem hujus est. Hircocervus **enim** significat aliquid, sed nondum verum vel falsum, si non, esse, vel non esse,
  addatur, vel simpliciter, vel secundum tempus.* (7770, one italic indented paragraph, read at the plate p212) vs 7771 (0001 ⟦p5⟧,
  0002 ⟦p2⟧, ⟦p4⟧, three lemmata) *Est autem, quemadmodum in anima, aliquoties … sine vero vel falso, aliquoties autem* (one
  sentence) *… est **falsitas et veritas** … consimilia sunt, sine compositione **vel** divisione intellectui, ut homo, vel album,
  quando non additur aliquid, neque enim verum **aut** falsum est … Signum autem hujus est, **etenim** hircocervus significat
  **quidem** aliquid, sed **quod** nondum verum vel falsum, si non esse, vel non esse, addatur …*. 7770: two sentences for the first,
  *veritas et falsitas* order, *et* for *vel*, *adhuc* added, *vel* for *aut*, *Hircocervus enim* for *etenim hircocervus*, no
  *quidem*, no *quod*, a comma after *si non*. English follows 7770 (two sentences; "truth and falsity"; "composition and division";
  "not yet true or false"; "if there is not, to be, or not to be, added", the printed comma after *non* kept as a comma in English).
  Boethius's own quotations of the 405A lemma inside 0005 vary (408C/410C/411C *et quemadmodum nec litterae omnibus eaedem*, word
  order *omnibus eaedem* against the 405A lemma's *eaedem omnibus*; 411C Alexander's reading *et quorum eaedem similitudines, res etiam
  eaedem*; 412C Herminus's *hae omnibus passiones animae sunt*; 414B *nec littera omnibus*): each rendered as printed.
  **419C (0008, stint 4)** *Nomen igitur est vox significativa, **ad placitum,** sine tempore, cujus nulla pars est significativa,
  separata. In nomine enim quod est equiferus, ferus per se nihil significat, quemadmodum in oratione quae est**,** equus ferus.*
  (7770: ONE italic paragraph, hanging indent, under the head *DE NOMINE.*; read at the plate p215) vs 7771 (0003 ⟦p2⟧, ⟦p3⟧, two
  lemmata) *Nomen igitur est vox significativa **secundum placitum** sine tempore, cujus nulla pars est significativa, separata.* /
  *In nomine enim quod est equiferus, … in oratione quae est equus ferus.* 7770: *ad placitum* for *secundum placitum*, commas
  round it, the two sentences in one lemma, a comma after *quae est*. English follows 7770 ("at pleasure", commas kept, one
  paragraph, "which is, wild horse"). Boethius's own quotations of the 414C–D lemma inside 0007 differ from the 0006 lemma
  (415C/415D *veritas falsitasque*, *sine compositione **vel** divisione*; 419B *si non esse vel non esse, addatur* and *si non
  esse vel non esse addatur* without the lemma's comma after *non*; *sed nondum verum vel falsum **est***), and he quotes 398D as
  *quid sit nomen et quid verbum* (419C, no second *sit*, as 399C): each rendered as printed.
  **Stint 5 (0009–0012; every lemma read at the plate pp. 216–220; 7771 = its 0003–0006 Latin):**
  **422D (0009)** *At vero non quemadmodum … compositis. In illis enim nullo modo pars significativa est. In his autem vult quidem,
  … ut in eo quod est equiferus, ferus. Secundum placitum vero, quoniam naturaliter nomen nullum est, sed quando fit nota, nam
  designant et illitterati soni, ut ferarum, quorum nullus est nomen.* (ONE italic paragraph) vs 7771 (three lemmata) *… significativa
  est, in his autem* (one sentence) *… quod est**,** equiferus, ferus.* / *Secundum placitum vero**.** Quoniam … fit nota.* / *Nam
  designant …*. 7770: a stop after *significativa est*; no comma after *quod est*; *Secundum placitum vero, quoniam* run on; *nam*
  lower case in the same sentence.
  **424A–B (0010)** *Non homo vero non est nomen**,** at vero nec positum est nomen**,** quo illud … Ratio autem ejus **est** in aliis
  quidem eadem, sed differt. Quoniam cum est, vel fuit, vel erit* (plate; TEI *et erit*, P96) *, adjunctum, neque verum**,** neque
  falsum est**,** nomen vero semper … nondum enim aliquid **dicit verum** aut falsum* vs 7771 *… nomen**.** At vero … nomen quo …* /
  *Ratio autem ejus in aliis quidem eadem **est** …; neque verum neque falsum est**;** … aliquid **verum dicit** aut falsum*. 7770:
  one sentence for the first two, *est* placed after *ejus*, *dicit verum* order, commas for 7771's semicolon.
  **426D–427A (0011)** *Verbum autem est quod … nota. Dico **autem** quoniam consignificat tempus, ut cursus quidem nomen est**;** currit
  autem verbum … Et est semper eorum quae de altero dicuntur**,** nota, ut …* (one paragraph) vs 7771 (three lemmata) *Verbum autem
  est**,** quod …* / *Dico **vero** quoniam … nomen est**,** currit …* / *… dicuntur nota, ut …*.
  **428D–429A (0012)** *Non currit **autem**, et non laborat, verbum non dico**,** consignificat **enim** tempus … Differentiae autem huic
  **non est positum nomen**, sed fit infinitum verbum. Quoniam similiter … Similiter autem curret**,** et currebat **non est verbum**,
  sed casus verbi, **differunt autem a verbo. Quoniam** hoc quidem praesens tempus consignificat, illa vero quae circa sunt* (no stop:
  plate = TEI) vs 7771 *Non currit **vero** … non dico**.** Consignificat **etenim** … huic **nomen non est positum** …* / *Quoniam …* /
  *Similiter autem curret et currebat **verbum non est**, sed casus verbi. **Differt autem a verbo quod** hoc quidem consignificat
  praesens tempus, illa vero quae circa sunt.* 7770: plural *differunt* and a new sentence at *Quoniam*, word order of *consignificat*
  ("this co-signifies the present time"), no final stop. Both print *fit infinitum verbum* (7771's English has "let it be"; ours
  follows *fit*, "it becomes").
  **429C (0012 ⟦p3⟧)** *Ipsa itaque … aliquid. Constituit enim qui dicit**,** intellectum, et qui audit**,** quiescit, sed si est, vel non
  est, nondum significat, neque enim signum est rei esse vel non esse, nec si ipsum est purum dixeris. Ipsum enim nihil est,
  consignificat …* (one paragraph) vs 7771 (three lemmata) *… qui dicit intellectum, et qui audit quiescit.* / *Sed si est … signum est
  rei**,** esse vel non esse.* / *Nec si **hoc** ipsum**, est,** purum dixeris**,** ipsum enim nihil est …*. 7770: commas after *dicit*
  and *audit* (kept in English, "For he establishes, who speaks, an understanding, and he who hears, rests"), one sentence through
  *dixeris*, no *hoc* ("nor if thou say the very is pure").
  **Stint 6 (0013–0015; lemma read at the plate p222):** Boethius's own quotations of the 429C lemma inside 0013 differ from it, and
  agree with 7771's lemma where 7771 differs: 430A ⟦s10⟧, 430C ⟦s13⟧, 430D ⟦s18⟧ *Constituit enim qui dicit intellectum, et qui audit
  quiescit* (no commas after *dicit*/*audit*; rendered in plain order, "he who speaks establishes an understanding, and he who hears
  rests"); 431C ⟦s26⟧ *sed si est vel non est nondum **significant*** (plural; the lemma *significat*): "they do not yet signify";
  432C–D ⟦s40⟧, 433A ⟦s48⟧ *Nec si **hoc** ipsum est, purum dixeris* (with *hoc*, as 7771's lemma; the 429C lemma has none) and the
  variant Boethius offers, *Nec si hoc ipsum ens, purum dixeris*. Each rendered as printed.
  **434C (0014 ⟦p3⟧, under the centred head *DE ORATIONE.*, ONE italic indented paragraph)** *Oratio autem est vox significativa, cujus
  partium aliquid significativum est separatum, ut dictio, non ut affirmatio vel negatio. Dico autem, ut homo significat aliquid, sed
  non quoniam est aut non est, sed erit affirmatio vel negatio**,** si aliquid addatur, sed non una hominis syllaba, **nec enim in hoc
  quidem** quod est sorex, rex significat, sed vox **est nunc** sola. In duplicibus vero significat quidem aliquid, sed non secundum se,
  quemadmodum dictum est.* vs 7771 (0007 ⟦p1⟧, ⟦p3⟧, ⟦p5⟧, three lemmata) *… non ut affirmatio**,** vel negatio.* / *Dico autem, ut
  homo**, significat enim** aliquid, sed non quoniam est**,** aut non est, sed erit affirmatio vel negatio si aliquid addatur**. Sed**
  non una hominis syllaba.* / ***Neque enim in eo** quod est sorex, rex significat, sed vox **nunc est** sola. In duplicibus …*. 7770:
  *ut homo significat aliquid* (no comma, no *enim*: "as man signifies something", where 7771's English has "as man, for it signifies
  something"); *nec enim in hoc quidem* for *Neque enim in eo*; *vox est nunc sola* order; the whole in one paragraph and two
  sentences. English follows 7770; *sola* "alone" (7771's English "only"; changed here because 0015 ⟦s99⟧ prints *vox est nunc sola
  nihil significans*, where "only signifying nothing" would mislead, and the one English is kept for the lemma and its quotations).
  Boethius's quotations of it inside 0015: 439A–B ⟦s74⟧ *… sed non quoniam est**,** aut non est, … si **quid** addatur*; ⟦s76⟧ *nec in
  **eo** quod est sorex*; ⟦s77⟧ *In duplicibus vero significat quidem, sed **nihil** secundum se* (the lemma *sed non secundum se*:
  both negative; "but nothing according to itself"); ⟦s82⟧ *si quid addatur*; ⟦s91⟧ the definition with a semicolon and *dico autem ut
  homo significat aliquid, et est quaedam dictio simplex* (a paraphrase that runs on into comment); ⟦s99⟧ *nec in eo quod est sorex
  rex significat, sed vox est nunc sola nihil significans*. Each rendered as printed.
  **Stint 7 (0016–0019; every lemma read at the plate pp. 225–229; 7771 = its 0007–0008 Latin):**
  **440D (0016 ⟦p1⟧)** *Est autem oratio omnis quidem significativa non sicut instrumentum, sed **(quemadmodum dictum est)** secundum
  placitum.* vs 7771 (313B) *… significativa**,** non sicut instrumentum, sed**,** quemadmodum dictum est**,** secundum placitum.* 7770: no
  comma after *significativa*, the parenthesis for 7771's commas (kept in English). Boethius's quotation at 441A ⟦s7⟧ has the comma
  after *significativa*.
  **441D (0016 ⟦p3⟧)** *Enuntiativa vero non omnis, sed illa in qua verum vel falsum est, non autem **in omnibus** inest, ut **deprecativa**,
  oratio quidem est, sed neque vera neque falsa. Caeterae igitur relinquantur**,** rhetoricae enim vel poeticae convenientior est
  consideratio**,** enuntiativa vero praesentis est speculationis.* (ONE italic paragraph) vs 7771 (0007 ⟦p9⟧, ⟦p11⟧, two lemmata) *…
  non autem omnibus inest, ut **deprecatio**, oratio quidem est, sed neque vera**,** neque falsa.* / *Caeterae igitur relinquantur**.**
  Rhetoricae … consideratio**.** Enuntiativa vero**,** praesentis …*. 7770: *in omnibus*, *deprecativa* (the adjective: English "the
  deprecative", where 7771's English has "deprecation"), *est* after *oratio quidem*, commas for stops (English "Let the others
  therefore be left, for … , but the enunciative …").
  **442C (0016 ⟦p5⟧)** *Est autem una prima oratio enuntiativa, affirmatio, deinde negatio**,** aliae vero omnes conjunctione unae.
  Necesse est autem omnem orationem enuntiativam ex verbo esse, vel casu verbi**;** etenim hominis ratio, si non est, **aut fuit, aut
  erit**, aut aliquid hujusmodi addatur, nondum est oratio enuntiativa. Quare autem unum quiddam est**,** et non multa animal gressibile
  bipes**.** Neque enim eo quod propinque dicuntur unum erit. Est autem alterius hoc tractare negotii.* (ONE italic paragraph) vs 7771
  (0007 ⟦p13⟧, ⟦p15⟧, ⟦p17⟧, three lemmata) *… deinde negatio**;** aliae …* / *… vel casu verbi**.** Etenim … si non est, **aut erit, aut
  fuit** …* / *Quare autem unum quiddam est et non multa**,** animal gressibile bipes**, neque** enim eo quod propinque dicuntur**,** unum
  erit.* 7770: *fuit … erit* order (English "or was, or will be", 7771's English "or will be, or was"); the *Quare* clause a sentence
  of its own, with no main verb (English "But why animal walking two-footed is one something, and not many."), *Neque enim* a new
  sentence. Boethius's quotations inside 0017 vary: 443A ⟦s9⟧, 443B ⟦s11⟧, 443B ⟦s13⟧, 444A ⟦s24⟧ (*aliae vero conjunctione unae*,
  no *omnes*); 444D ⟦s35⟧ *si non aut est, aut erit, aut fuit* (with *aut* before *est*, 7771's order: English "if not either is, or
  will be, or was"); 445B ⟦s40⟧ *Quare autem unum quiddam est et non multa, animal gressibile bipes, neque enim **in eo** quod dicuntur
  propinque, unum erit* (7771's punctuation, with *in*); 447A ⟦s67⟧ *si non est, aut erit, aut fuit*. Each rendered as printed.
  **447C (0018)** *Est autem una oratio enuntiativa**,** vel quae unum significat, vel conjunctione una**, plures vero**, quae plura, et non
  unum, vel inconjunctae. Nomen ergo et verbum dictio sit sola, quoniam non est dicere, sic aliquid significantem voce**,** enuntiare,
  vel aliquo interrogante, vel non, sed ipso proferente.* (ONE italic paragraph) vs 7771 (0008 ⟦p1⟧, ⟦p3⟧, two lemmata) *Est autem una
  oratio enuntiativa vel quae … una**.** **Plures autem**, quae plura …* / *… significantem voce enuntiare …*. 7770: *plures vero* in the
  same sentence for *Plures autem*, a comma after *voce* (kept: "so by utterance, enunciates"). Boethius's quotations inside 0019:
  450A ⟦s44⟧–⟦s45⟧ *Est autem una oratio enuntiativa quae unum significat, vel conjunctione una. **Plures autem** quae plura et non
  unum, vel inconjunctae* (7771's *Plures autem*, two sentences); 450B ⟦s49⟧ *plures autem, quae plura, et non unum*; 450D ⟦s55⟧
  *Nomen ergo, et verbum dictio sit sola*; 451A ⟦s56⟧ *… significantem voce enuntiare* (no comma, as 7771). Each rendered as printed.
  **Stint 8 (0020–0023; every lemma read at the plate pp. 231, 232, 234, 235; 7771 = its 0008–0009 Latin):**
  **451D (0020 ⟦p1⟧)** *Harum autem, haec **simplex quidem** est enuntiatio, ut aliquid de aliquo …* vs 7771 *haec **quidem simplex**
  est*; otherwise the same (English "this one indeed is a simple enunciation"). Boethius's quotations inside 0020: 452A ⟦s3⟧ and 453A
  ⟦s20⟧ *haec quidem simplex est enuntiatio* (7771's order); 452D ⟦s14⟧ *Harum autem haec simplex quidem est* (the lemma's order, no
  comma after *autem*); 453B ⟦s24⟧ *harum autem haec quidem **est simplex** enuntiatio*, no comma after *de aliquo*, the second sentence
  run on; 453C ⟦s30⟧ the paraphrase *aliquid de quo* (see the `[cj:]` below). Each
  rendered as printed.
  **453C–D (0020 ⟦p3⟧, ONE italic indented paragraph, three sentences)** *Est autem simplex enuntiatio vox significativa …
  Affirmatio vero est enuntiatio alicujus de aliquo. Negatio vero **est** enuntiatio alicujus ab aliquo.* vs 7771 (0008 ⟦p7⟧, ⟦p9⟧, two
  lemmata) *Est autem simplex enuntiatio**,** vox …* / *… Negatio vero enuntiatio alicujus ab aliquo.* 7770: no comma after
  *enuntiatio*, *est* in the negation sentence (English "But a negation is an enunciation"), the three in one paragraph. Boethius's
  quotation at 457C (0021 ⟦s54⟧): ***Est autem** affirmatio enuntiatio alicujus de aliquo* (for *Affirmatio vero est*) and *Negatio
  vero alicujus enuntiatio ab aliquo* (no *est*, *alicujus* before *enuntiatio*); also *quod est aliquid vel non est* (no comma).
  Each rendered as printed.
  **457C–D (0022 ⟦p1⟧)** *Quoniam autem est enuntiare et quod est non esse, et quod non est esse, et quod est esse, et quod non est
  non esse, et circa ea … tempora similiter omne contingit quod quis affirmaverit negare, et quod negaverit affirmare; quare … omni
  affirmationi **negatio est** opposita, et omni negationi affirmatio, et sit hoc contradictio …* (ONE sentence) vs 7771 (0009,
  two lemma sentences) *… enuntiare, et quod est, non esse: et quod non est, esse: et quod est, esse: et quod non est, non esse; …
  tempora, similiter … affirmaverit, negare, et quod **quis** negaverit, affirmare; … **est negatio** opposita, et omni negationi
  affirmatio. Et sit hoc contradictio …* 7770: none of 7771's internal commas or colons, *quod negaverit* without *quis* (English
  "what he has denied"), *negatio est opposita* order, *et sit* in the same sentence. Boethius's quotation at 458D ⟦s14⟧ has *quod
  quis negaverit* (with *quis*: "what anyone has denied").
  **459A (0023 ⟦p1⟧)** *Dico autem opponi ejusdem de eodem, non autem aequivoce, et quaecunque …* (ONE sentence) vs 7771 *… de eodem.
  Non autem aequivoce …* (two). Boethius's quotations: 460C ⟦s21⟧ *Dico autem opponi ejusdem de eodem, non autem aequivoce* (as the
  lemma); 460C–D ⟦s24⟧ *Et quaecunque caetera talium **determinamus** contra sophisticas importunitates* (present, for the lemma's
  *determinavimus*: English "we determine" there, "we have determined" in the lemma). Each rendered as printed.
  **Stint 9 (0024–0027; both lemmata read at the plate pp. 236, 239; 7771 = its 0009 Latin ⟦p5⟧, ⟦p7⟧, ⟦p9⟧):**
  **462B (0024 ⟦p1⟧, ONE italic paragraph under the head)** *Quoniam autem sunt haec quidem rerum universalia, illa vero singularia.
  Dico autem universale quod de pluribus natum est praedicari, singulare vero, quod non, ut homo quidem universale. Plato vero eorum
  quae sunt singularia. Necesse est autem enuntiare quoniam inest aliquid aut non, aliquoties quidem alicui eorum quae sunt
  universalia, aliquoties autem eorum quae sunt singularia.* (as printed, after P114 and P115) vs 7771 *… universale**,** quod de
  pluribus …, singulare vero quod non, ut**,** homo**,** quidem universale**,** Plato vero …* / *Necesse est autem enuntiare quoniam
  inest aliquid aut non**.** Aliquoties quidem …* 7770: no comma after *universale*; a comma after *singulare vero*; a STOP before
  *Plato vero* (so *Plato vero eorum quae sunt singularia* stands as its own verbless sentence: English "But Plato of those which are
  singular."); the *Necesse* lemma in the same paragraph and *aut non, aliquoties* run on as one sentence; the last clause *aliquoties
  autem eorum quae sunt singularia* lacks *alicui* in both printings. Boethius's quotations inside 0025: 464D ⟦s38⟧ *quod in pluribus
  natum est praedicari* (*in* for the lemma's *de*: English "of a nature to be predicated in several"); 464D ⟦s39⟧ *Plato vero eorum
  quae sunt singularia* and the *Necesse* clause with *aliquoties autem eorum quae sunt singularia* (as the lemma). Each rendered as
  printed.
  **468B (0026 ⟦p1⟧)** *Si ergo universaliter enuntiet de universali, quoniam est aut non est, erunt contrariae enuntiationes, dico
  autem in universali enuntiationem universalem, ut omnis homo albus est, nullus homo albus est.* (ONE sentence) vs 7771 *… quoniam
  est, aut non, erunt contrariae enuntiationes. Dico autem **de** universali enuntiationem universalem …* 7770: *aut non est* (English
  "that it is or is not"), *in universali* for *de universali* ("in a universal"), one sentence. Boethius's quotation at 472C (0027
  ⟦s65⟧): *dico autem universalem enuntiationem in universali* (word order inverted; *in* as the lemma). Each rendered as printed.
  **Stint 10 (0028–0031; all five lemmata read at the plate pp. 241, 243, 244, 245; 7771 = its 0009 ⟦p9⟧⟦s3⟧, 0010 ⟦p2⟧–⟦p12⟧, 0011
  ⟦p1⟧–⟦p7⟧). In 7770 each lemma is ONE indented italic paragraph where 7771 splits it into two or three:**
  **472D (0028 ⟦p1⟧)** *Quando autem de universalibus non universaliter, … Dico autem non universaliter enuntiare de his quae sunt
  universalia, ut est albus homo, non est albus homo; cum enim … Omnis namque non universale significat, sed quoniam universaliter.* vs
  7771 *Quando autem de universalibus**,** non universaliter* (0009) and the *Dico autem* and *Cum enim* sentences as separate lemmata
  (0010 ⟦p2⟧, ⟦p4⟧). 7770: no comma after *universalibus*; all in one paragraph. The *est*-first examples *est albus homo, non est albus
  homo* are rendered in the house style "man is white, man is not white" (7771's English "a man is white"); the *est*-first order is
  not reproduced (Latin order carries no logical difference here). Boethius's quotations: 473A ⟦s5⟧ *in his quae sunt universalia*
  (*in* for the lemma's *de*: "in those which are universal"); 473A ⟦s2⟧, 473B ⟦s6⟧, 473D ⟦s15⟧, ⟦s16⟧, 475A ⟦s36⟧ *Quando autem in
  universalibus* (*in* for *de*: "in universals").
  **475D (0029 ⟦p1⟧)** *In eo vero quod universale praedicatur, id quod est universaliter praedicare, non est verum; nulla enim
  affirmatio erit vera in qua …, ut, omnis homo est omne animal.* vs 7771 two lemmata (0010 ⟦p6⟧, ⟦p8⟧), *Nulla enim affirmatio
  **vera erit** …, ut omnis homo …*. 7770: one sentence (semicolon); *erit vera*; *ut, omnis*. Quotation at 476C ⟦s12⟧ *In eo vero
  quod praedicatur universale* (word order).
  **476D (0030 ⟦p1⟧)** *Opponi itaque dico affirmationem negationi contradictorie quae universaliter significat ei quae non
  universaliter, ut omnis homo albus est, non omnis homo albus est; nullus homo albus est, quidam homo albus est: contrariae vero
  universalem affirmationem et universalem negationem, ut omnis homo justus est, nullus homo justus est. Quocirca has quidem impossibile
  est simul esse veras, his vero oppositas contingit aliquando in eodem, ut non omnis homo albus est, et quidam homo albus est.* vs 7771
  (0010 ⟦p10⟧, ⟦p12⟧) *… contradictorie, quae …, non omnis homo albus est**,** nullus …* / *Contrari**e** vero universalem affirmationem
  et universalem negationem, ut, omnis homo justus est. Quocirca has quidem impossibile est simul esse veras. His vero oppositas …*
  7770: a semicolon before *nullus*; a colon before *contrariae*; *contrariae* (adjective, "contrary") for 7771's adverb *Contrarie*
  ("contrarily"); adds *nullus homo justus est*; *Quocirca … veras, his vero* in one sentence. ⚑ The FIRST printing sets
  *contra-|dictoria* (ours p243 at 600 dpi and w3 p244, both a clear final *a*); w2 p240 and the TEI *contradictorie* (question to the
  orchestrator, Stint 10 below). Quotations: 477A ⟦p2⟧⟦s1⟧ *Opponi **autem** affirmationem negationi dico contradictorie, quae
  universaliter significat, **eidem** quae non universaliter* ("to the same one which"); 477C ⟦s6⟧ *contrariae vero universalem
  affirmationem, et universalem negationem*; 477D ⟦s12⟧ *Hisvero oppositas contingit in eodem* (no *aliquando*; fused *Hisvero*,
  `[sic:]`), with the examples *ut non omnis homo albus est, est quidam homo albus* (no *et*; *est*-first).
  **478D (0030 ⟦p3⟧)** *Quaecunque igitur contradictiones universalium sunt universaliter, necesse est alteram esse veram, vel falsam.
  Et quaecunque in singularibus sunt, ut est Socrates albus est, non est Socrates albus.* vs 7771 (0011 ⟦p1⟧) *… veram vel falsam* (no
  comma), *ut Socrates albus est, non est Socrates albus*. 7770: comma before *vel*; *ut est Socrates albus est* (an *est* before
  *Socrates*, all three copies: ours p245, w3 p246, w2 p241). Rendered "as is, Socrates is white", reading *ut est* as the formula
  "as is" (the same shape at 474B 0028 ⟦s22⟧ *ut est quidam homo rationalis est*); crux only. Quotation 479A ⟦p4⟧⟦s3⟧ *Quaecunque igitur
  contradictiones **sunt universalium** universaliter* (word order).
  **479B (0031 ⟦p1⟧)** *Quaecunque autem universalium non universaliter, non haec quidem semper vera est, illa vero falsa. Simul enim
  verum est dicere quoniam est homo albus, et non est homo albus, et est homo **probus**; et non est homo **probus**. Si enim **turpis
  est, non probus est**, et si fit aliquid, **etiamnum** non est. Videbitur autem subito inconveniens esse, idcirco quoniam videtur
  significare non est homo albus, simul etiam quoniam nemo homo **est albus**. Hoc autem neque idem significat, neque simul
  necessario.* vs 7771 (0011 ⟦p3⟧, ⟦p5⟧, ⟦p7⟧) *non semper haec quidem vera est*; *… et non est homo albus**;** et quoniam est homo
  **pulcher**, et non est homo **pulcher**. Si enim **foedus, et non pulcher**, et si fit aliquid, **nondum** est.* / *Videbitur autem
  subito inconveniens esse. Idcirco …, non est homo albus, simul etiam quoniam nemo homo **albus**.* 7770: *non haec quidem semper*;
  *probus/turpis* for *pulcher/foedus* (English "upright"/"base", where 7771's English has "beautiful"/"ugly"); *Si enim turpis est,
  non probus est*; *etiamnum non est* ("it is not yet"); *Videbitur … esse, idcirco* in one sentence; *nemo homo est albus*.
  Quotations: 475B 0028 ⟦s40⟧ *et est homo probus, et non est homo probus: si enim turpis est, **non est probus**; et si fit aliquid,
  **etiam** non est* ("he is not upright"; "it also is not": *etiam* for the lemma's *etiamnum*, printed so); 480B 0031 ⟦s18⟧ *videtur
  significare non est **albus homo**, simul etiam quoniam nemo homo **albus est***. Each rendered as printed.
  **Stint 11 (0032–0034; all six lemmata read at the plate pp. 246, 247, 248; 7771 = its 0011 ⟦p9⟧–⟦p17⟧, 0012 ⟦p1⟧–⟦p13⟧, 0013
  ⟦p1⟧). Again each 7770 lemma is ONE indented italic paragraph where 7771 splits it:**
  **481C (0032 ⟦p1⟧)** *Manifestum est autem quoniam **negatio una** unius affirmationis est, idem enim oportet negare negationem **quod
  affirmatio affirmavit**, et de eodem, vel de aliquo singularium vel de aliquo universalium, vel universaliter vel non universaliter.
  Dico autem … Si autem aliud aliquid de eodem**,** vel de alio idem, non opposita erit, sed ab ea diversa. Huic autem quae est omnis
  homo albus est contradicit illa quae est non omnis homo albus est**;** illi autem … nullus homo albus est**;** illi autem quae est homo
  albus est illa quae est **non est homo albus**.* vs 7771 (four lemmata) *… quoniam **una negatio** … negationem**,** quod **affirmavit
  affirmatio** …* / *Dico autem …* / *Si autem aliud aliquid de eodem vel de alio**,** idem …* / *Huic autem quae est**,** omnis homo
  albus est, contradicit illa quae est**,** non omnis … **.** Illi autem … **.** Illi autem quae est**,** homo albus est, illa quae est**,**
  **homo albus non est**.* 7770: *negatio una* order (English cannot show it: "one negation"); *quod affirmatio affirmavit*; the comma
  after *de eodem*, so *vel de alio idem* goes together (English "or of another the same", where 7771's English has "or of another,
  the same"); the last example *non est homo albus*, *est*-first ("man is not white", house style; 7771's English "a man is not
  white"); semicolons for 7771's stops. Boethius's quotation at 482B ⟦s11⟧: *Si autem aliud aliquid, vel de alio idem, non opposita,
  sed **erit** ab ea diversa* (no *de eodem*; *erit* moved after *sed*): "But if something other, or the same of another, not
  opposite, but it will be different from it".
  **483A (0032 ⟦p3⟧)** *Quod igitur una affirmatio uni negationi opponitur **contradictoriae**, et quae sunt hae, dictum est, **et quod
  sunt aliae contrariae. Et quae sint hae**, dictum est, … et quando vera vel falsa.* vs 7771 (0011 ⟦p17⟧) *… opponitur
  **contradictorie**, et quae sunt hae, dictum est. **Et quod sunt aliae contrariae, et quae sint hae**, dictum est, … et quando vera**,**
  vel falsa.* 7770 (both printings: ours p247, w3 p248, w2 p244, all *contradictoriæ*): the form agrees with *uni negationi*, so
  the English renders it as an adjective, "is opposed to one negation, a contradictory one" (7771's English "contradictorily"); the
  first sentence ends after *contrariae*, not after the first *dictum est*. Boethius's paraphrase at 483B ⟦p4⟧⟦s1⟧ keeps the same
  form, *et hoc non quolibet modo sed contradictoriae* ("but to a contradictory one").
  **484A (0033 ⟦p1⟧, under the head *DE AFFIRMATIONE ET NEGATIONE UNA.*)** *Una autem affirmatio et negatio est, quae unum de uno
  significat, vel cum sit universale universaliter, vel non similiter, ut omnis homo albus est, …, quidam homo albus est, si album
  unum significat.* (ONE sentence) vs 7771 (0012 ⟦p1⟧, ⟦p3⟧, ⟦p5⟧⟦s1⟧, three lemmata) *… vel non similiter.* / *Ut omnis homo …
  quidam homo albus est.* / *Si album unum significat.* Words the same; 7770 one sentence. Boethius's list at 484D ⟦s9⟧ ends *est
  quidam homo albus* (*est*-first) and has *homo albus est, homo albus non est* for the lemma's *est homo albus, non est homo albus*
  (English the same either way, house style).
  **485A (0033 ⟦p3⟧)** *Sin autem duobus unum nomen positum est, ex quibus non est unum, non est una affirmatio, neque una negatio.*
  = 7771 0012 ⟦p5⟧⟦s2⟧ word for word. Boethius's quotations: 485B ⟦p4⟧⟦s3⟧ *Sin vero duobus unum nomen **sit** positum, … non est una
  affirmatio **nec** una negatio* ("be posited"); 486C 0034 ⟦s11⟧ *Sin vero duobus **nomen unum est** positum, … nec una negatio*. Each
  rendered as printed.
  **485B (0033 ⟦p5⟧)** *Ut si quis ponat hoc nomen tunica homini et equo, … Nihil enim differt **quam hoc dicere**, est homo equus
  albus. …* vs 7771 (0012 ⟦p9⟧) *… hoc nomen tunica**,** homini et equo … Nihil enim differt **hoc quam dicere** …*. 7770: no comma after
  *tunica*; *quam hoc dicere* ("For it differs nothing from saying this", where 7771's English has "For this differs nothing from
  saying").
  **485D–486A (0034 ⟦p1⟧, ONE paragraph, three sentences)** *Si ergo hae multa significant, et sunt plures, manifestum est quoniam et
  prima multa vel nihil significat, neque enim **aliquis est** homo equus**, quare nec** in his necesse est … falsam. In his ergo **et quae
  sunt, et quae facta sunt**, necesse est affirmationem vel negationem **veram vel falsam esse** (TEI *verum*: P138). Ac in universalibus
  quidem universaliter semper hanc **quidem** veram, illam vero falsam esse, et in **iis** quae sunt singularia, quemadmodum dictum
  est**;** in his vero … dictum est autem et de his.* vs 7771 (0012 ⟦p11⟧, ⟦p13⟧, 0013 ⟦p1⟧) *… neque enim **est aliquis** homo equus.*
  / *Quare nec in his …* / *In his ergo **quae sunt, et facta sunt**, necesse est affirmationem vel negationem**, veram esse vel
  falsam**. Ac … semper hanc veram (no *quidem*) … et in **his** quae sunt singularia, quemadmodum dictum est**.** In his vero …* 7770:
  *aliquis est* order; the *Quare* clause in the same sentence; *et quae sunt, et quae facta sunt* ("both which are and which have
  come about"); *veram vel falsam esse*; *hanc quidem veram* ("this one indeed is true"); *iis*; a semicolon before *in his vero*.
  Boethius's quotations: 486B ⟦s6⟧ *neque enim est aliquis homo equus* (7771's order); 488A ⟦s24⟧ *In his ergo quae sunt et quae facta
  sunt, … veram vel falsam esse; in universalibus quidem universaliter semper hanc quidem veram, illam vero falsam; et in his quae
  sunt singularia, quemadmodum dictum est* (no *et* before *quae sunt*, no *Ac*, no *esse* after *falsam*, *his*). Each rendered as
  printed.
  **Stint 12 (0035–0036; the lemma read at the plate p253; 7771 = its 0013 ⟦p3⟧, ⟦p5⟧, ⟦p7⟧ and 0014 ⟦p2⟧, ⟦p4⟧):**
  **495A–C (0036 ⟦p1⟧, under the head *DE FUTURIS CONTINGENTIBUS.*, ONE italic indented paragraph)** *In singularibus vero et futuris
  non similiter. Nam si omnis affirmatio vel negatio, vera vel falsa est, et omne necesse est vel esse, vel non esse. Quare si … manifestum
  est, quoniam necesse est verum dicere alterum ipsorum si omnis affirmatio vel negatio vera, vel falsa est, utraeque enim non erunt
  simul in talibus. Nam si verum est dicere quoniam est album vel non album, necesse est album esse, vel non album. Et si est album vel
  non album, verum est **vel** affirmare vel negare, et si non est, mentitur: et si **non** mentitur, non est. Quare … veram esse vel falsam.
  Nihil **ergo** neque est, neque fit, **neque casu neque** utrumlibet, nec erit, nec non erit, sed ex necessitate omnia et non utrumlibet.
  Aut enim qui dicit verus est, aut qui negat: similiter enim vel fieret, vel non fieret.* vs 7771 (five lemmata) *In singularibus vero**,**
  et futuris non similiter.* / *Nam si … vel esse vel non esse. Quare … manifestum est quoniam … alterum ipsorum**,** si omnis … vera vel
  falsa est**. Utraeque** enim …* / *Nam si verum est dicere**,** quoniam est album vel non album, necesse est **esse album** vel non album.
  Et si … verum est affirmare vel negare, et si non est, mentitur, et si mentitur, non est.* / *Nihil **igitur** neque est, neque fit,
  **nec a casu, nec** utrumlibet …, aut enim qui dicit**;** verus est, aut qui negat.* / *Similiter enim**,** vel fieret, vel non fieret,
  **utrumlibet enim nihil magis …*** 7770: no comma after *vero*; the whole in one paragraph; *alterum ipsorum si* run on, *utraeque
  enim* in the same sentence; *album esse* order; *vel affirmare*; ***si non mentitur*** where 7771 prints *si mentitur* (the
  `[cj:]`, stint 12 below); *ergo* for *igitur*; *neque casu neque* for *nec a casu, nec*; *Aut enim qui dicit verus est* (no
  semicolon); the lemma ends at *non fieret* (7771's *utrumlibet enim nihil magis …* is the next 7770 lemma, 498B, stint 13's).
  Boethius's own quotations: 496D ⟦p2⟧⟦s30⟧ (the *Nam si … in talibus* sentences, with his *subaudiendum est definite* interposed,
  *esse vel non esse;* and *verum dicere, alterum ipsorum,*); 497A ⟦s36⟧ *utraeque enim non erunt simul in talibus*; 497B ⟦s37⟧ *Nam si
  verum est dicere quoniam album, vel non album est, necesse est **esse album**, vel non album; et si est album, vel non album, verum est
  affirmare vel negare, et si non est, mentitur, et si mentitur, non est*: 7771's order and **no *non*** before *mentitur*. Each
  rendered as printed.
  **494A (0035 ⟦s107⟧): Boethius's quotation of the 485D–486A lemma (0034 ⟦p1⟧), set roman in the running text (plate p252)**: *In his
  ergo quae sunt, et facta sunt, necesse est … veram vel falsam esse, in universalibus quidem semper hanc quidem veram, illam vero
  falsam, et in his quae sunt singularia quemadmodum dictum est, in his vero … non est necesse.* vs the 7770 lemma: no *et … quae*
  (7771's lemma's form), no *Ac*, no *universaliter* after *in universalibus quidem*, no *esse* after *falsam*, *his* for *iis*, commas
  for the stops and semicolon. English follows the quotation ("in universals indeed always this one indeed true", no "universally").
  **Stint 13 (0037–0040; every lemma read at the plate, pp. 254–256; 7771 = its 0014 ⟦p4⟧, ⟦p6⟧, ⟦p8⟧, ⟦p10⟧ and 0015 ⟦p1⟧):**
  **498B (0037 ⟦p1⟧)** *Utrumlibet enim nihil magis sic vel non sic se habet, aut habebit.*: the same words as the tail of 7771's
  lemma (0014 ⟦p4⟧ *Similiter enim, vel fieret, vel non fieret, utrumlibet enim …*); 7770 ends the 495A lemma at *non fieret* and opens
  a new lemma here with a capital.
  **498D–499A (0038 ⟦p1⟧)** *Amplius si est album nunc, verum erat dicere prius**,** quoniam erit album, quare semper **fuit verum**
  dicere**,** quodlibet eorum quae facta sunt, quoniam est**,** vel erit. **Quod si semper fuit dicere**, quoniam est vel erit, non potest
  hoc non esse, vel non futurum esse. Quod autem non potest non fieri, impossibile est non fieri**. Et** quod impossibile … neque casu
  erit**,** nam si casu, non ex necessitate.* vs 7771 (two lemmata, 334A and 334C, with Boethius's commentary between): *verum fuit
  dicere quodlibet*; ***Quod si semper verum fuit dicere** quoniam*; *non fieri; et quod*; *casu erit; nam*. 7770 runs both as ONE
  lemma. ⚑ ***Quod si semper fuit dicere* has no *verum*** (the plate, ours p254–255; TEI = plate); Boethius's own
  restatement 499D ⟦p2⟧⟦s12⟧ has it (*Si semper, inquit, verum est dicere*). Not a polarity site and it construes after a fashion
  ("if it always was [so] to say"): rendered as printed, "But if it always was to say", crux only.
  **501C (0039 ⟦p1⟧)** *At vero nec quoniam verum est, neutrum contingit dicere, ut quoniam neque erit, neque non erit. Primum enim cum
  sit affirmatio falsa, erit negatio non vera, et cum haec **fit** falsa … Adhaec si verum est dicere, quoniam album est et magnum,
  oportet esse utrumque; si vero erit cras, oportet esse cras, si autem … ut navale bellum, **oportet** enim neque fieri navale bellum,
  neque non fieri.* vs 7771 (0014 ⟦p10⟧ + 0015 ⟦p1⟧ s1–s4): ***nec quoniam neutrum verum est, contingit dicere***; *cum haec **sit**
  falsa*; *Ad haec*; *utrumque. Si vero erit cras, oportet esse cras. Si autem*; ***Oportebit** enim*. 7770 joins the two 7771 lemmata.
  ⚑ The displaced *neutrum* (TEI = plate, ours p256) is answered by Boethius's own quotation 502A ⟦p2⟧⟦s7⟧ *at vero nec quoniam neutrum
  verum est, contingit dicere*: the printed order still construes as a hyperbaton (*neutrum* the subject of *verum est*) and says the
  same thing, so it is NOT the reversed-lemma class: rendered "But truly neither is it possible to say that it is true, neither, as
  that …" (the word kept where it stands), crux only. *fit* for *sit* (TEI = plate, ours p256): "when this becomes false", crux only.
  **502C–D (0039 ⟦p3⟧)** *Quae ergo contingunt inconvenientia, haec sunt et alia hujusmodi … necesse est**,** oppositarum … Quare non
  oportebit neque **consultare**, neque negotiari … Quare ex necessitate erit**,** quodlibet eorum, quod **tum** ab eo verum erat dicere.*
  vs 7771 (0015 ⟦p1⟧ s5–s9): *haec sunt, **et hujusmodi alia***; ***consulere***; *tunc*; no comma after *erit*. 7770 ends at *verum erat
  dicere*; 7771's lemma runs on with *At vero neque hoc differt …* (7770's next lemma, 507C, stint 14's).
  Boethius's quotations of these lemmata inside 0040 (roman in the running text, plate pp. 257–258): 504A ⟦s15⟧ and 504C ⟦s28⟧ *in
  his quae **in** universalibus dicuntur* (lemma *de*) and ⟦s15⟧ *hanc quidem **esse veram*** (⟦s28⟧ the lemma's *veram esse*); 504C
  ⟦s26⟧ *haec sunt et **hujusmodi alia*** (7771's order, not the 7770 lemma's); 504D ⟦s32⟧ *neque **consiliari** neque negotiari, quoniam
  si hoc facimus, erit hoc, si vero non, **hoc non erit hoc*** (the lemma *si vero non hoc, non erit hoc*: the *hoc* displaced; rendered
  as printed "but if not, this will not be this", crux only); 505A ⟦s38⟧ *si vero non hoc, non erit hoc* (= lemma); 505B ⟦s47⟧–⟦s49⟧
  *neque consiliari … hunc vero non dicere … quodlibet eorum verum erat dicere tunc* (lemma *illum*, *quod tum ab eo*). Each rendered as
  printed.
  **Stint 14 (0041–0045; every lemma read at the plate, pp. 259–264; 7771 = its 0015 ⟦p1⟧ s10–s14, ⟦p3⟧ and 0016 ⟦p1⟧, ⟦p3⟧,
  ⟦p5⟧):**
  **507C–D (0041 ⟦p1⟧)** *At vero neque hoc differt, si aliquis dixerit contradictionem, vel non dixerit**,** manifestum est enim … etiam
  si non hic … Non enim propter negare vel affirmare**,** erit vel non erit … non potest non fieri**,** et quod factum est … quoniam erit.
  Quod si haec non sunt possibilia, videmus enim … atque agimus aliquid.* vs 7771: *dixerit. Manifestum est enim* (two sentences),
  *etiamsi*, no comma after *affirmare*, *non fieri; et quod*. 7771 closes that lemma at *quoniam erit.* and opens its next (0015 ⟦p3⟧)
  with *Quod si haec non sunt possibilia*, running on through *quare fieri et non fieri*; 7770 keeps *Quod si … agimus aliquid* in the
  507C lemma and opens a new one at 510B. Boethius quotes this lemma inside 0041 as *quod consiliamur* (⟦s20⟧, ⟦s37⟧; the lemma
  *consultamus*) and *atque agimus ut aliquid* (⟦s37⟧): each rendered as printed ("take counsel" / "deliberate"; "and we do as
  something").
  **510B (0042 ⟦p1⟧)** *Et quoniam est omnino in his quae non semper actu sunt, possibile esse et non esse similiter, in quibus … et esse
  et non esse. Quare fieri et non fieri. Ac multa … ut **quod** hanc vestem … Non enim esset **possibile** eam prius exteri, nisi … Quare
  et in aliis fiendis **quae** secundum potentiam … sed **tamen** contingit fieri et alterum, alterum vero minime.* vs 7771 (0015 ⟦p3⟧):
  *in his, quae*, *non esse, similiter*, *et non esse, quare fieri* (one sentence), *ut **quoniam** hanc vestem*, *Non enim esset eam
  prius exteri* (no *possibile*), ***quaecunque** secundum potentiam*, *sed contingit fieri*. Translated as 7770 prints. Boethius
  quotes it at 512B (0043 ⟦s43⟧) as *Videmus, inquit, in his, quae non semper actu sunt* (crux below).
  **513D–514A (0044 ⟦p1⟧)** *Igitur esse quod est, quando est, et non esse quod non est, quando non est, necesse est … necessario esse
  quando est … Similiter autem et in eo quod non est.* vs 7771 (0016 ⟦p1⟧): *non esse, quod non est*, *necessario esse, quando est*; and
  7771 runs on in the same lemma with *Et in contradictione eadem ratio est, esse quidem …*, where 7770 closes the lemma and opens a
  new one (0045 ⟦p1⟧) with a stop after *ratio est.*
  **515B–C (0045 ⟦p1⟧)** *… Dico autem ut necesse est … vel non futurum esse, sed non necesse est futurum esse cras bellum navale, vel non
  futurum esse. Futurum autem vel esse vel non esse necesse est.* vs 7771: *vel non futurum esse. Sed non necesse* (two sentences),
  *vel esse, vel non esse*.
  **516C–D (0045 ⟦p3⟧)** *Quare quoniam orationes similiter verae sunt, quemadmodum et res, manifestum est quoniam quaecunque sic se
  habent, ut utrumlibet sint, et contraria ipsorum **contingere possint** … contradictionem. Quod contingit in his …* vs 7771 (0016
  ⟦p3⟧): *similiter orationes verae* (order), ***contingant***, *manifestum est, quoniam*, and one sentence through *non semper non sunt*.
  **517B (0045 ⟦p5⟧)** *Horum enim necesse est … **Nam** tamen hoc vel illud, sed utrumlibet … Quare manifestum est quoniam non est
  necesse …* vs 7771: ***Non** tamen hoc vel illud*; *Quare manifestum est, quoniam*; 7771 runs on with *Neque enim quemadmodum …*
  (7770's next lemma, 518B, stint 15's). ⚑ *Nam* is on all three copies (ours p264 at 600 dpi, w3, w2 p260): the polarity `[cj:]`
  below.
  **Stint 15 (0046–0049; every lemma read at the plate, pp. 264, 265, 267–268; 7771 = its 0016 ⟦p3⟧ s5 and 0017 ⟦p2⟧, ⟦p4⟧, ⟦p6⟧):**
  **518B (0046 ⟦p1⟧)** *… possibilibus tamen esse vel non esse, sed quemadmodum dictum est.* vs 7771 (0016 ⟦p3⟧⟦s5⟧, the end of its
  517B lemma): *esse, vel non esse*. English "yet possible to be or not to be" (7771's words, its comma dropped).
  **520B–C (0047 ⟦p1⟧)** 7770 sets in ONE italic paragraph (nine sentences) what 7771 sets as two lemmata (0017 ⟦p2⟧ and ⟦p4⟧) with a
  commentary paragraph between. Within it: *et innominatum. Unum autem* and *nomen infinitum. Unum enim* (stops; 7771 commas through
  one sentence); *non verbum dico, sed infinitum.* vs 7771 *sed infinitum **verbum***; ***Erit** omnis* (capital, new sentence) vs
  7771 *verbum; erit*; *negatio est, est enim* vs 7771 *negatio est. Est enim*; *vel **fit*** vs 7771 *vel **sit*** ("comes about" /
  7771 "be"); *ex his sunt quae sunt posita, consignificant* vs 7771 *posita. Consignificant*; *deinde, est non homo* (comma) vs 7771
  *deinde est non homo*; *non est omnis non homo, et in extrinsecus temporibus* (one sentence) vs 7771 *non homo. Et in extrinsecus*.
  Translated as 7770 prints, 7771's English otherwise kept ("in the times outside the account is the same").
  **524D–525A (0049 ⟦p1⟧)** *Quando autem est tertium adjacens praedicatur* vs 7771 (0017 ⟦p6⟧) *est tertium**,** adjacens*; *Dico autem,
  ut est justus homo. Est tertium dico adjacere* vs 7771 *ut est justus homo **est**, tertium dico adjacere* (7770 has no second
  *est* and a stop before *Est tertium*; the plate p267 confirms both); *quatuor erunt istae, quarum duae … **sese** habebunt* vs 7771
  *istae quarum … **se** habebunt*; *aut justo adjacebit, aut non justo. Quare etiam negatio.* vs 7771 one sentence; *ex **iis** quae
  subscripta sunt, est justus homo. Hujus negatio, non est* vs 7771 *ex **his** … sunt. Est justus homo. Hujus negatio: Non est*;
  *hoc loco et non est, justo* (comma) vs 7771 *et non est justo*. 7770 closes the lemma at *sic sunt disposita.*; 7771 runs on in
  the same lemma with *Similiter autem se habent …* (7770's next lemma, stint 16's). English per 7770, in the house example style
  ("man is just", "man is not not-just"; 7771 "a man is just").
  **Stint 16 (0050; no lemma in 0050–0051; Boethius's quotations of the 524D lemma, roman, read at the plate pp. 269–270):** 527C
  ⟦s18⟧ *Dico autem ut est justus homo, est tertium dico adjacere nomen vel verbum in affirmatione* (comma for the lemma's stop, no
  comma after *autem*); 528A ⟦s27⟧ *Quare quatuor istae erunt?* (*istae erunt* order, and a question mark: "Wherefore will these be
  four?"); 528A ⟦s32⟧ *Dico autem quoniam est aut justo adjacebit, aut non justo* (lemma's comma after *est* absent); 528B ⟦s35⟧
  *Dico autem quoniam est, aut justo aut non justo adjacebit* (verb moved to the end); 528C ⟦s43⟧ = lemma ⟦s1⟧ without *tunc*;
  528C ⟦s44⟧ the "other description of the place" *Dico autem quoniam est aut homini adjacebit, aut non homini, quare et negatio;
  quatuor ergo propositiones erunt* (*homini* for *justo*; *et* for *etiam*; *propositiones*); 528C ⟦s45⟧ *Intelligimus autem quod
  diximus ex his* (lemma *vero quod dicitur ex iis*), 528D ⟦s48⟧ *Intelligimus vero quod dicitur ex iis* (= lemma); 528D ⟦s47⟧ and
  529D ⟦s60⟧, ⟦s63⟧ *est enim hoc loco et non est, homini (et non homini) adjacet* (the reading Boethius discusses, *homini* for the
  lemma's *justo*); 528D ⟦s50⟧ *Est autem hoc loco homini adjacet, et non homini* (*autem*, no *et non est*); 530A ⟦s65⟧ Alexander's
  emendation *Est enim hoc loco et non est, justo et non justo adjacet* (= the 7770 lemma ⟦s12⟧ word for word); 530A ⟦s68⟧ *Quare
  idcirco quatuor istae erunt, quarum quidem duae ad affirmationem sese habent secundum consequentiam, ut privationes, duae vero
  minime* (adds *idcirco*; *istae erunt*; *quidem duae* order; no *et negationem*; present *habent* for *habebunt*). Each rendered as
  printed.
  **Stint 17 (0052–0053; the 540A lemma read at the plate p275 on ours, w3 p276, w2 p271; 7771 = its 0017 ⟦p1⟧⟦s13⟧–⟦s16⟧):**
  **540A (0053 ⟦p1⟧, ONE italic indented paragraph, three sentences)** *Similiter autem se habent* (TEI *nabent*: P171)*, et si
  universalis nominis sit affirmatio, ut omnis est homo justus. Negatio, non omnis est homo justus, omnis est homo non justus, non
  omnis est homo non justus. Sed non similiter angulares contingit veras esse, contingit autem aliquando.* vs 7771 *Similiter autem
  se habent**;** et si … ut omnis est homo justus**, negatio**, non omnis est homo justus**. Omnis** est homo non justus, non omnis est
  homo non justus. Sed non similiter angulares contingit veras esse**. Contingit** autem aliquando.* 7770: a comma after *habent*; a
  STOP after the first example, so *Negatio* opens a sentence that runs on through all three remaining examples; *contingit autem
  aliquando* in the same sentence. Words identical. (w2, the second printing, sets *Negatio non* without the comma: press variant;
  base = the first printing's comma.) English per 7770, 7771's words otherwise kept ("But they hold themselves similarly, and if
  …"). Boethius's quotations inside 0053: ⟦p2⟧⟦s2⟧ *Similiter autem se habent et si universalis nominis affirmatio sit* (no comma;
  *affirmatio sit* order): rendered "Similarly however they hold themselves and if the affirmation be of a universal name"; ⟦s9⟧ *sed
  non similiter angulares contingit esse veras, contingit autem aliquando* (*esse veras* order). Of the 524D–525A lemma (0049) inside
  0052: ⟦s62⟧ *Quatuor istae erunt* (lemma *quatuor erunt istae*); ⟦s90⟧ *Quarum duae quidem ad affirmationem et negationem sese
  habebunt secundum consequentiam, ut privationes, duae vero minime* = lemma ⟦s4⟧ word for word; ⟦s92⟧ *Quare quatuor istae erunt*;
  ⟦s93⟧ *ad affirmationem et negationem sic se habebunt secundum consequentiam* (*sic se* for *sese*, word order); ⟦s98⟧ *ita sese
  habent ad affirmationem et negationem, ut privationes, duae vero minime* (Alexander's reading, present *habent*); ⟦s99⟧ *Haec
  igitur, quemadmodum in resolutoriis dictum est, sic sunt disposita* = lemma ⟦s13⟧. Each rendered as printed.
  **Stint 18 (0054–0056; both lemmata read at the plate pp. 279, 280; 7771 = its 0019 ⟦p2⟧, ⟦p4⟧):**
  **548B (0055 ⟦p4⟧, ONE italic indented paragraph, three sentences)** *Hae igitur duae* (first printing *auae*: P173) *oppositae
  sunt, aliae autem ad id quod est**,** non homo, quasi subjectum aliquod additum**,** ut, est justus non homo, non est justus non homo**,**
  est non justus non homo, non est non justus non homo**.** Magis autem plures his non sunt oppositiones**. Hae** autem extra illas ipsae
  secundum se erunt, ut nomine utentes eo**,** quod est non homo.* vs 7771 *… ad id quod est non homo, … additum**:** ut, … non homo.
  **Est** non justus … oppositiones**, hae** autem … erunt ut nomine utentes eo quod est non homo.* Words identical; 7770: a comma after
  *quod est* and after *utentes eo* (English "to that which is, not-man"; "using the name, which is not-man"), all four examples in one
  sentence, *Hae autem* a new sentence. Boethius's quotations inside 0055: ⟦p5⟧⟦s5⟧ *aliae autem ad non homo, ut ad subjectum aliquod
  additum* (no *id quod est*; *ut ad* for *quasi*: "as to some subject added"); ⟦p8⟧⟦s3⟧ *Hae autem extra illas ipsae secundum se
  erunt* (= lemma); ⟦p8⟧⟦s5⟧ *Magis autem plures his non **erunt** oppositiones* (future for the lemma's *sunt*: "there will not be
  more"). Each rendered as printed.
  **549C–D (0056 ⟦p1⟧, ONE italic indented paragraph, four sentences)** *In his vero in quibus**, est,** non convenit, ut **in** eo quod
  est currere, … ac si est adderetur, ut currit omnis homo, non currit omnis homo**,** currit omnis non homo, … Non enim dicendum
  est**,** non omnis homo, sed non negationem ad id quod est homo**,** addendum est**, omnis** enim … universaliter. Manifestum est autem ex
  eo quod est**,** currit homo, non currit homo**,** currit non homo, non currit non homo**, haec** enim ab illis differunt eo quod …
  Quare omnis vel nullus nihil consignificat aliud, nisi quod universaliter de nomine vel affirmationem, vel negationem**, ergo** et
  caetera eadem oportet **apponi**.* vs 7771 (0019 ⟦p4⟧, nine sentences) *In his vero in quibus est non convenit, ut eo quod …, ut,
  Currit omnis homo, non currit omnis homo. Currit omnis non homo … Non enim dicendum est non omnis homo … addendum est. Omnis enim …
  quod est: Currit homo, non currit homo. Currit non homo … Haec enim … differunt**,** eo quod … Quare omnis vel nullus**,** nihil … nisi
  quod universaliter de nomine, vel affirmationem, vel negationem. Ergo et caetera eadem oportet **opponi**.* ⚑ **7770 *apponi*
  ("be added") where 7771 prints *opponi* ("be opposed")**: read at the plate (ours p280 clear *apponi*; w2 p276 the same). It
  construes ("the rest too must be added in the same way"), no reversal: crux only, for the print edition's Greek comparison. Also
  7770 *ut in eo* (with *in*), *est* set off by commas, four sentences for 7771's nine. English per 7770, 7771's words otherwise
  kept ("every man does not run", "every not-man runs"). (Boethius's quotations of this lemma fall in 0057, stint 19's.)
  **Stint 19: Boethius's quotations of the 549C–D lemma (0057, roman):** 551D ⟦s19⟧ *In his vero in quibus est non convenit, ut in eo
  quod est currere vel ambulare, idem **faciunt**, sic **posita** ac si est adderetur* (lemma *idem facit sic positum*: plural for
  singular) and *ut currit omnis homo*; 552A ⟦s24⟧ *non enim dicendum est, non omnis homo, sed non **negatio** ad id quod est homo
  **addenda** est* (lemma *negationem … addendum*); 552B ⟦s26⟧ *sed non negatio ad homo addenda est* (no *id quod est*). Each
  rendered as printed ("they do the same, so placed"; "the negation not is to be added"). ⚑ 0057 renders *currit omnis homo* /
  *non currit omnis (non) homo* in the LATIN word order ("runs every man", "does not run every not-man", "does not run not every
  man"), departing from 0056's lemma English ("every man runs"), because ⟦s22⟧ (*mediam ponens determinationem*) and ⟦s25⟧–⟦s28⟧
  (where the *non* stands) argue from that order; *omnis homo currit* stays "every man runs".
  **555A (0058 ⟦p27⟧, ONE italic indented paragraph, two sentences)** *Quoniam vero contraria est negatio ei quae est, omne **animal
  est** justum, illa quae significat quoniam nullum **animal est** justum, hae quidem manifestum est quod nunquam erunt neque
  **verae** simul neque in eodem ipso. His vero oppositae erunt aliquando, ut non omne animal justum est, et est aliquod animal
  justum.* (= plate p283, ours; no commas after *significat*, *est*, *erunt*) vs 7771 (0019 ⟦p6⟧) *… omne **est animal** justum, illa
  quae significat**,** quoniam nullum **est animal** justum, hae quidem manifestum est**,** quod nunquam erunt**,** neque **vere**
  simul**,** neque in eodem ipso.* ⚑ **7770 *verae* ("true") where 7771 prints *vere* ("truly")**; Boethius's own quotations
  (555B–D ⟦p28⟧⟦s2⟧, ⟦s7⟧ *neque verae simul*) agree with 7770's lemma, and the commentary's requotation ⟦s2⟧ has 7771's word order
  *omne est animal justum*, *nullum est animal justum*. Construes; crux only. English "neither true at once, nor in the same itself"
  (7771's English "neither truly together").
  **0054 (no lemma; Boethius's quotations of the 540A lemma, roman, plate pp. 278–279):** 546A ⟦s51⟧ *Quod autem addidit Contingit
  autem aliquando* (= lemma, rendered "But it is possible sometimes"); 546C ⟦s57⟧ *Similiter autem, inquit, se **habet*** (singular for
  the lemma's *habent*: "it holds itself"), *etiamsi universalis nominis sit affirmatio* (*etiamsi* for *et si*: "even if"); 546D
  ⟦s58⟧ *sed non, inquit, similiter angulares contingit veras esse* (= lemma; *inquit* interposed). Herminus's paraphrase 546D ⟦s63⟧
  *Similiter, inquit, duas facient oppositiones quatuor propositiones* is his exposition, not the lemma. Each rendered as printed.
  **Stint 20 (0059–0062):** **556B (0059 ⟦p1⟧)** *Sequitur vero hanc quidem quae est, nullus homo est justus, illa quae est, omnis
  homo est non justus. Illam vero …, opposita, non omnis est homo non justus**,** necesse est enim aliquem esse.* (= plate p283) vs
  7771 (0019 ⟦p8⟧) *Sequuntur vero hae, eam quidem quae est, nullus **est homo** justus, illa quae est, omnis **est homo** non justus.
  … non justus. Necesse est enim …* (plural verb with *hae … eam*; *est* before *homo*; *Necesse* a new sentence). English per
  7770 ("But that which is, every man is not-just, follows this one indeed …"). **558B (0060 ⟦p1⟧)** *Manifestum est **autem**,
  quoniam … negare quod et affirmare … dicitur**;** vera est autem negatio, ut, Putasne … Omnis igitur homo non sapiens est**;** hoc
  enim est falsum, sed**,** non igitur … vera est**;** haec enim opposita* vs 7771 (0020 ⟦p9⟧) no *autem*, *negare**,** quod*, *dicitur.
  Vera*, *est**,** hoc … falsum**;** sed non igitur*, *est. Haec*. Punctuation and *autem* only. **560D (0061 ⟦p1⟧)** = 7771 (0020
  ⟦p11⟧) except *sed non sunt**,*** (7771 colon). **561D (0061 ⟦p3⟧)** *est omnis non homo justus**,** nulli illarum*; *omnis non
  justus non homo**,*** *nullus justus non homo* vs 7771 (⟦p13⟧) no comma; *omnis non justus non homo **est***, *nullus **est**
  justus non homo*. ⚑ 7770 lacks both *est*, and Boethius's commentary (563B, 0061 ⟦p11⟧⟦s8⟧) says *in his autem subauditur
  particula est*, i.e. his text had none: construes, crux only; English "every not-just not-man", "no just not-man". **563C (0062
  ⟦p3⟧, one italic paragraph, three sentences)** vs 7771 (⟦p15⟧, seven): *ut, est albus homo* (7771 no comma after *ut*); one
  sentence for 7771's four (*nam si … negationes, sed ostensum … est; ejus enim …*); *erit negatio**,** vel ea*; *duae unius* (7771
  *duae**,** unius*); 7771 adds ⟦s7⟧ *Quoniam igitur transposito nomine et verbo eadem fit affirmatio et negatio, manifestum est*,
  which 7770 does not print here. Plate: ours p287 ends *unius,* (comma; w2 p283 a stop): the 181D rule, TEI stop kept, crux only.
  **Boethius's quotations (roman):** 561A (0061 ⟦p2⟧⟦s3⟧) *Illae vero quae sunt secundum infinita nomina vel verba **oppositae**, …
  sine nomine **vel** verbo esse **videntur*** (lemma *contrajacentes*, *et verbo*, *videbuntur*): "opposed", "or a verb", "seem";
  559C–D (0060 ⟦p2⟧⟦s23⟧–⟦s28⟧) *Manifestum est autem, inquit, quoniam in singularibus* (no *etiam*), *Socrates **ergo** non sapiens
  est* (⟦s25⟧, for *igitur*), *putasne **homo omnis** sapiens est* (⟦s26⟧, order reversed: "man every"), *non omnis igitur homo
  sapiens est* (⟦s28⟧, for the lemma's *non igitur omnis homo*); 565C (0062 ⟦p4⟧⟦s27⟧) *transposita vero **verba et nomina** idem
  significant, ut est albus homo* (lemma *nomina et verba*; no comma after *ut*). Each
  rendered as printed.
  **Stint 21 (0063–0066; every lemma read at the plate pp. 289–293; 7771 = its 0020 ⟦p15⟧⟦s7⟧, 0022 ⟦p1⟧, ⟦p3⟧, ⟦p5⟧, 0023 ⟦p2⟧
  (*Eorum igitur*), ⟦p4⟧ (*Amplius nec*)):**
  **567C (0063 ⟦p2⟧, own italic indented paragraph)** *Quoniam igitur transposito nomine et verbo**,** eadem **sit** affirmatio et
  negatio manifestum est.* vs 7771 (0020 ⟦p15⟧⟦s7⟧, the last sentence of its long lemma) *… nomine et verbo eadem **fit** affirmatio et negatio**,**
  manifestum est.* ⚑ **7770 *sit* where 7771 prints *fit*** (ours p289 at 600 dpi: the round italic *s* of *si*, not *f*; w2 p285 the
  same). Construes ("the affirmation and negation be the same"): crux only. Comma after *verbo*, none before *manifestum*.
  **567D–568A (0064 ⟦p1⟧, ONE italic paragraph, four sentences, under the head *DE CONJUNCTIS ET DIVISIS ENUNTIATIONIBUS.*)** *… non
  est **affirmatio una** neque negatio. Dico autem unum, non si unum nomen positum sit, non **sit** autem unum ex illis, ut homo est
  fortasse et animal **et mansuetum et bipes**, sed ex his etiam unum fit, ex albo autem … non fit unum. Quare nec si … sed vox quidem
  una. Affirmationes vero multae, nec si de uno ista, sed similiter plures.* vs 7771 (0022 ⟦p1⟧) *affirmatio una**,** neque*; *positum
  sit**:** non **fit** autem*; ***et animal, et bipes, et mansuetum**; sed ex his etiam unum fit.* / *Ex albo autem et homine, et
  ambulare …* / *… sed vox quidem una, affirmationes vero multae.* / *Nec si de uno ista …* ⚑ **7770 *non sit* for 7771 *non fit*** (both
  copies of the first printing and w2: round *s*; construes, "but it is not one from them"); **7770's order *mansuetum et bipes*** (7771
  *bipes, et mansuetum*); *sed ex his* in the same sentence; *Affirmationes vero multae* opens a sentence. Crux only (construe).
  Boethius's quotations inside 0064: ⟦s11⟧ *non est **una affirmatio** neque negatio* (order); ⟦s17⟧ *non si unum nomen **sit
  positum**, non sit autem unum ex illis* (*sit* again); ⟦s21⟧ *ut homo est fortasse et animal et **bipes mansuetum*** and ⟦s29⟧, ⟦s36⟧
  *et animal, et bipes, et mansuetum* (7771's order); ⟦s22⟧ *ex albo autem et homine et ambulare **non unum*** (no *fit*). Each rendered
  as printed.
  **570C–D (0065 ⟦p1⟧)** *… non erit una responsio ad haec. Neque enim est una interrogatio, nec si sit vera**;** dictum est autem de his
  in Topicis. Simul autem manifestum est quoniam nec hoc ipsum quid est, dialectica interrogatio est. Oportet enim **esse datum** ut …
  Sed oportet **interrogantem determinare**, …* vs 7771 (0022 ⟦p3⟧) *nec si sit vera**. Dictum** … in Topicis**, simul** … est**,** quoniam nec
  hoc ipsum**,** quid est**,** …* / *Oportet enim **datum esse*** / *oportet interrogantem**,** determinare*. Punctuation and *esse datum*
  order only.
  **572D–573A (0066 ⟦p1⟧, ONE italic paragraph, ten sentences)** *… ut unum sit omne praedicamentum eorum quae **extra** praedicantur,
  alia vero non, quae differentia est**, de** homine enim verum est dicere, et **extra** animal, et **extra** bipes … Et hominem, et album, et
  haec ut unum. Sed non si **citharoedus est, et bonus est et** citharoedus bonus. … De homine enim … album dicere, quare et omne.
  Rursus si album, et omne. **Quare erit homo albus**, et hoc in infinitum. … **Amplius si Socrates, Socrates est et homo**, et Socrates
  Socrates homo. …* vs 7771 (0022 ⟦p5⟧ s1–s10) *separatim* ×3 (7770 *extra*: English "apart" either way, 7771's English
  "separately"); *differentia est. De homine*; *verum est dicere et separatim*; *unum; et hominem*; *si citharaedus est et bonus,
  est et citharaedus bonus*; *dicere. Quare et omne.*; ***quare erit homo albus albus***; ***Amplius Socrates. Socrates est, et homo***.
  ⚑ **7770's lemma lacks the second *albus*** (ours p292 and w2 p288 alike; TEI = plate): the absurd iteration the lemma is
  about (Boethius's own exposition 574B–C ⟦p2⟧⟦s22⟧ *homo albus albus albus est, atque hoc in infinitum*) is lost from the lemma,
  but nothing is reversed and the sentence construes: crux only, rendered as printed ("Wherefore there will be man white").
  *citharoedus est, et bonus est et citharoedus bonus*: the comma after *citharoedus est* (none after *bonus est*; ours p292, w2
  p288 the same) makes *et bonus est* a second condition; rendered "But not, if he is a lyre-player, and is good, is he also a
  good lyre-player" (the sense 7771's punctuation gives). *Amplius si Socrates, Socrates est et homo*: "Further, if Socrates,
  Socrates is both man". Boethius's restatement 573D ⟦p2⟧⟦s13⟧ *ut ex his unum praedicamentum fiat, eorum quae extra vere
  praedicata sunt, alia vero cum extra sigillatim vere praedicarentur, juncta veram non faciunt praedicationem* is a paraphrase (his
  own *inquit*), rendered as printed.
  **575A–B (0066 ⟦p3⟧, ONE italic paragraph, six sentences)** *… complexiones fieri, plurima inconvenientia contingit dicere,
  manifestum est. Quemadmodum autem ponendum sit nunc **dicimus**. Eorum igitur … secundum accidens dicuntur, vel de eodem …, ut homo
  albus est et musicus, sed non est idem **musicum et album**; accidentia enim **sunt** utraque eidem, nec si album musicum verum est dicere,
  tamen erit album musicum unum aliquid, secundum accidens enim album musicum dicitur. Quare … unum aliquid, quocirca nec citharoedus
  bonus simpliciter, sed animal bipes, non enim sunt secundum accidens. Amplius nec quaecunque insunt in **alio**. Quare neque album
  frequenter, neque homo, homo animal est vel bipes; sunt enim in homine **animal et bipes**.* vs 7771 (0022 ⟦p5⟧ s11–s12, 0023 ⟦p2⟧
  s1–s7, ⟦p4⟧): *complexiones fieri plurima inconvenientia, contingit dicere* (comma moved); *nunc **dicamus*** (7770 indicative "we
  now say"); *non est idem **album et musicum***; *Accidentia enim utraque eidem* (no *sunt*); *in **altero***; *vel bipes, sunt enim
  in homine **bipes et animal***; 7771 sets 0023 as two lemmata with a commentary between, and its sentence breaks fall
  elsewhere. Crux only (all construe). (Boethius's quotations of this lemma fall in 0067, stint 22's.)
  **Stint 22 (0067–0070; every lemma read at the plate pp. 293–295; 7771 = its 0024 ⟦p2⟧, ⟦p4⟧, ⟦p6⟧ and 0025 ⟦p1⟧):**
  **Boethius's quotations of the 575A–B lemma inside 0067 (roman):** ⟦s7⟧ *Quoniam **igitur** si quis, inquit, dicat **omnino
  quomodolibet** complexiones fieri, … plurima inconvenientia **dicere contingit*** (lemma *Quoniam ergo si quis simpliciter dicat …
  contingit dicere*): "altogether in any way whatever" for the lemma's "simply", rendered as printed; ⟦s9⟧ *Quemadmodum ponendum
  **est** nunc dicimus* (lemma *Quemadmodum **autem** ponendum **sit***); ⟦s27⟧ *Amplius nec quaecunque insunt in alio* = lemma.
  ⟦s10⟧–⟦s11⟧ are paraphrase (*Eorum igitur quaecunque secundum accidens dicuntur … ut homo et albus est, et musicus*).
  **576D–577A (0068 ⟦p1⟧, ONE italic indented paragraph, two sentences)** *Verum **autem est** dicere de aliquo et simpliciter, ut
  quemdam hominem hominem, aut quemdam album hominem, hominem album. Non autem semper, sed quando in adjecto aliquid quidem oppositorum
  inest**,** Quod* (first printing; TEI stop, P178) *consequitur contradictio, non verum, sed falsum est, ut hominem mortuum, hominem
  dicere, quando autem non **inest**, verum est.* vs 7771 (0024 ⟦p2⟧ and ⟦p4⟧⟦s1⟧–⟦s2⟧, two lemmata with commentary between) *Verum
  **est autem** dicere …, aut quemdam album hominem hominem album.* / *Non autem semper, sed quando … oppositorum inest quod consequitur
  contradictio, non verum, sed falsum est, ut hominem mortuum, hominem dicere. **Quando autem non est**, verum est.* 7770: *autem est*
  order; a comma after *album hominem*; the two in one paragraph; *quando autem non inest* (*inest* for *est*) run on in the same
  sentence (English "but when it is not in, it is true"). Boethius's restatements inside 0068: ⟦s7⟧ *Verum est autem dicere de aliquo
  compositum conjunctum quod aliquid, ut de aliquo homine hominem, aut de aliquo albo album* and ⟦s23⟧ *Verum est autem aliquid dicere
  de aliquo composite et connexe, et rursus simpliciter, ut quemdam hominem aut quemdam album hominem, an certe non semper, sed tunc
  quando in adjecto … inest aliquid oppositorum talium quaecunque consequitur contradictio* (7771's order *est autem*; the relative
  run on, which is the witness for P178). Each rendered as printed.
  **578B (0068 ⟦p3⟧, ONE italic indented paragraph, two sentences)** *Vel etiam**,** quando inest, semper non verum est**,** quando vero
  non inest, non semper verum est, ut Homerus est aliquid, ut poeta, ergo etiam est, an non**. Secundum** accidens enim praedicatur esse
  de Homero, quoniam est poeta, sed non secundum se praedicatur de Homero, quoniam est.* vs 7771 (0024 ⟦p4⟧⟦s3⟧) *Vel etiam quando
  inest, … non verum est**;** quando vero … an non**; secundum** … de Homero quoniam est poeta, … de Homero quoniam est.* Punctuation
  only; English 7771's words ("it is always not true").
  **579A (0069 ⟦p1⟧, ONE italic indented paragraph, two sentences)** *Quare in quibuscunque praedicatis contrarietas non inest, si
  **diffinitiones** pro nominibus dicantur, et secundum se **praedicatur**, et non secundum accidens**, in his aliquid et** simpliciter
  verum erit dicere. Quod autem non est, quoniam opinabile est, non est verum dicere esse aliquid**; opinatio** enim ejus est, non
  quoniam est, sed quoniam non est.* vs 7771 (0024 ⟦p6⟧, three sentences) *si **definitiones** …, et secundum se **praedicantur**, et
  non secundum accidens **in his aliquid, et** simpliciter verum erit dicere.* / *… esse aliquid.* / *Opinatio enim …* 7770: the
  singular *praedicatur* ("it is predicated"); the comma before *in his aliquid*, so that *in his aliquid* goes with the main clause
  (English "in these it will be true to say something also simply", where 7771's English has "and not something in these according
  to accident, it will also be true to say simply"); *opinatio enim* in the same sentence. Boethius's paraphrase 579A–C ⟦p2⟧⟦s1⟧,
  ⟦s5⟧–⟦s6⟧, ⟦s8⟧ is his own (*inquit* at ⟦s8⟧ only: *si verum est praedicare, inquit, de eo quod non est, quoniam opinabile est*).
  **580A (0069 ⟦p3⟧, under the head *DE ENUNTIATIONIBUS MODORUM POSSIBILIS, CONTINGENTIS, IMPOSSIBILIS, ET NECESSARII.*, ONE italic
  indented paragraph, one sentence)** *… de impossibili et necessario**, habent** enim aliquas dubitationes.* vs 7771 (0025 ⟦p1⟧) *…
  necessario**. Habent** enim …* (two sentences). Words identical. The HEAD: 7770 prints *MODORUM POSSIBILIS* with no comma (ours
  p295, = TEI); 7771's head has *MODORUM, POSSIBILIS*. English "ON ENUNCIATIONS OF THE MODES OF THE POSSIBLE, OF THE CONTINGENT, OF
  THE IMPOSSIBLE, AND OF THE NECESSARY." (the genitives depending on *modorum*; 7771's English "OF MODES, OF THE POSSIBLE, …").
  (0070 has no lemma; its only quotation is 582D ⟦s39⟧ the title *de Interpretatione*.)
  **Stint 23 (0071–0073; every lemma read at the plate pp. 298, 301; 7771 = its 0025 ⟦p3⟧, ⟦p5⟧ and 0026's *Est igitur negatio*
  lemma):**
  **586B–C (0071 ⟦p7⟧, ONE italic indented paragraph, four sentences)** *ut ejus quae est, esse hominem negatio est, non esse
  hominem**,** non esse non hominem.* (first printing ours p298 at 600 dpi, w3 p299; w2 p294 also without the comma after the first
  *hominem*) vs 7771 (0025 ⟦p3⟧⟦s1⟧–⟦s5⟧) *esse hominem**,** negatio est, non esse hominem, **non, esse** non hominem*: 7770 has NO
  comma after the second *non*. As printed the Latin still construes in the contrastive sense (*A, non B*: "not to be a man, not to be
  a not-man"), which is what the argument and the next sentence's *sed non, esse non album hominem* require, so no marker; the
  English sets "the negation is not to be a man, not, to be a not-man" (the comma is our English punctuation for the construal, as
  7771's English has it), and a reader of the Latin should know the plate lacks it. *sed non, esse* (comma, = 7771; TEI semicolon:
  P180); *lignum erit verum dicere**,** esse non album hominem* (7771 no comma); *nihil enim differt …* run on in ⟦s4⟧ (7771 a
  separate ⟦s5⟧). 7771 continues the same lemma with *Quare si hoc modo …* (its ⟦s6⟧); 7770 sets that as its own lemma at 591C.
  **Boethius's quotations of this lemma inside 0072 (roman):** ⟦s69⟧ *quaecunque secundum esse **vel** non esse disponuntur* (lemma
  *et*); ⟦s72⟧ *verum dicere esse non album hominem* (no comma, = 7771); ⟦s87⟧ *Quod si hoc modo et in **quantiscunque** esse non
  additur, idem faciet quod pro esse dicitur* (lemma *quibuscunque … id quod*), rendered "in however many things"; ⟦s87⟧–⟦s88⟧ the
  negation clause in the order *non ea … negatio est. Sed ea …*. And of the 580A lemma: ⟦s64⟧ *His vero determinatis perspiciendum
  est, quemadmodum se habent **negationes et affirmationes** ad invicem, … possibili esse et non possibili esse, **contingere et non
  contingere**, de impossibili et necessario* (lemma *affirmationes et negationes*; *de contingenti et non contingenti*), ⟦s66⟧ a
  paraphrase with *inquit*.
  **591C–D (0073 ⟦p1⟧, ONE italic indented paragraph, three sentences)** *… non possibile est esse. Videtur autem idem posse **et**
  esse et non esse. Omne enim quod est possibile dividi, vel ambulare, et non ambulare, et non dividi, possibile est.* vs 7771 (0025
  ⟦p3⟧⟦s6⟧, the tail of one long sentence) *… non possibile est esse; videtur autem idem posse esse et non esse, omne enim … dividi
  vel ambulare, et non ambulare et non dividi possibile est.* 7770 adds *et* before *esse* ("seems to be able both to be and not to
  be").
  **592A–B (0073 ⟦p3⟧, ONE italic indented paragraph, nine sentences)** *Ratio autem est**,** quoniam …; Quare inerit ipsi etiam
  negatio**,** potest igitur …, quod est ambulabile, et non videri …; … negatio est**,** possibile est non esse; … **Si ergo illud
  impossibile est**, hoc erit magis eligendum. Est igitur negatio … Eadem quoque ratio … Et in aliis quoque simili modo, ut in
  necessario et impossibili.* vs 7771 (0025 ⟦p5⟧ and 0026's lemma *Est igitur negatio …*, two lemmata with commentary between):
  *Ratio autem est quoniam*; semicolon after *negatio*; ***impossibilius***; and 7771's second lemma ends at *non contingens esse*,
  WITHOUT *Et in aliis quoque simili modo, ut in necessario et impossibili*. ⚑ *impossibile* is clear on the first printing (ours p301
  at 600 dpi) and on w2 p297; Boethius's own commentary quotes and discusses the comparative (0073 ⟦p4⟧⟦s12⟧ *Si ergo, inquit,
  illud impossibilius est*; ⟦s18⟧; ⟦s19⟧ *Non autem dixit ita impossibilius est*). Translated as printed ("If therefore that is
  impossible"), crux only; see the stint 23 section (question for the orchestrator). Boethius's quotation at 593B ⟦s20⟧ *Est ergo
  negatio ejus quae est possibile esse, ea quae est, non possibile esse* (lemma *igitur*).
  **Stint 24 (0074–0077; every lemma read at the plate pp. 302, 303, 304; 7771 = its 0026 ⟦p4⟧⟦s2⟧, ⟦p6⟧, ⟦p8⟧, ⟦p10⟧ and 0027
  ⟦p14⟧):**
  **593C–594A (0074 ⟦p1⟧, ONE italic indented paragraph, twelve sentences)** *Fiunt enim quemadmodum in illis esse et non esse
  appositiones, subjecta vero res, … illud vero homo. Sic hoc loco, esse quidem et non esse **subjectum fit**, **contingere vero et
  posse**, appositiones, determinantes**,** quemadmodum in illis esse et non esse, veritatem et falsitatem, sic hic in eo quod est
  esse possibile, et esse non possibile. Ejus vero quae est, possibile est non esse, negatio est non ea quae est, **non possibile
  esse**, sed ea quae est, **non possibile non esse**. Et ejus quae est possibile est esse, … non possibile est esse. Quare … videbuntur
  hae, possibile est esse, possibile est non esse. Idem enim … Non enim contradictiones sunt sibi invicem hujusmodi, possibile esse,
  et possibile non esse, sed possibile est esse, … in eodem verae sunt**. Opponuntur enim. At vero nec** possibile est non esse, …
  nunquam simul verae sunt. Similiter autem et ejus quae est necessarium esse, **negatio non est ea quae est, necessarium non esse**,
  sed … non necessarium esse. Ejus vero quae est necessarium est non esse, ea quae est, **non necessarium non esse**. Et ejus quae
  est impossibile esse, … ea quae est non impossibile est non esse.* vs 7771 (0026 ⟦p4⟧⟦s2⟧, ⟦p6⟧, ⟦p8⟧: three lemmata with
  commentary between) *… esse quidem et non esse **subjecta fiunt**, **posse vero et contingere** appositiones determinantes …*;
  *negatio est, non ea quae est, **non possibile est esse**, sed ea quae est, **non possibile est non esse***; *… possibile esse et
  possibile non esse.* / *Sed possibile est esse, et non possibile est esse, nunquam simul in eodem verae sunt**, opponuntur enim**.
  At vero**,** nec …*; *Similiter autem et ejus quae est, necessarium esse, **non ea quae est, necessarium non esse, negatio est***;
  *ea quae est, **non necessarium est non esse***. 7770: singular *subjectum fit* ("becomes the subject"); *contingere … posse*
  order ("to be contingent and to be able"); *non possibile esse* and *non possibile non esse* without *est* (English "not possible
  to be", "not possible not to be", where 7771's English has "it is not possible …"); the *sed possibile est esse* clause run on
  after *possibile non esse,* (a comma, not 7771's stop); *Opponuntur enim.* its own sentence; *negatio non est ea quae est* order
  ("the negation is not that which is"); *non necessarium non esse* without *est*. Both print *At vero nec … nunquam* (the doubled
  negative: see the stint 24 section). Boethius's own quotations in 0074: 594C ⟦s12⟧ *Ejus vero quae est possibile non esse negatio
  est, non possibile non esse* (no *est* after the first *possibile*); 595A ⟦s24⟧ *Quare et sese sequi invicem videbuntur* (*sese
  sequi* order, no *hae*); ⟦s26⟧ *Non enim contradictiones sibi invicem sunt* (order); ⟦s28⟧ *Sed possibile est esse et non possibile
  esse nunquam simul sunt* (no *est* in the second member, no *in eodem*, no *verae*: "are never at once"); ⟦s29⟧ *opponuntur enim*;
  595B ⟦s32⟧ ***At vero possibile non esse et non possibile non esse nunquam simul sunt*** (NO *nec*, no *est*, no *verae*); 595D
  ⟦s37⟧ *Similiter autem, inquit, et ejus propositionis quae est necessarium esse, non est ea negatio quae dicit, necessarium non
  esse*; ⟦s38⟧ *ejus vero quae est, necessarium non esse* (the lemma *necessarium est non esse*) … *non necessarium non esse*;
  ⟦s40⟧–⟦s41⟧ the *impossibile* sentence paraphrased. Each rendered as printed.
  **596A (0075 ⟦p1⟧)** *Universaliter vero (quemadmodum dictum est) esse quidem et non esse oportet ponere**,** tanquam subjecta,
  **negationem vero et affirmationem** haec facientem …* vs 7771 (0026 ⟦p10⟧) *… oportet ponere tanquam subjecta, **affirmationem
  vero et negationem** haec facientem …*. 7770: a comma after *ponere*; *negationem … affirmationem* order (English "making these
  the negation and affirmation"). Otherwise word for word. Boethius's restatement 596B ⟦s2⟧ lists the pairs without *verum, non
  verum*, which ⟦s3⟧ then takes up.
  **598C (0076 ⟦p1⟧, ONE italic indented paragraph, six sentences)** *… Illi vero quae est, non possibile non esse, et non contingens
  non esse, illa quae est, necesse est esse**. Et** impossibile non esse, **consideretur autem ex subscriptione quod dicimus**.* vs 7771
  (0027 ⟦p14⟧) *… non possibile non esse et non contingens non esse, illa quae est, necesse est esse, et impossibile non esse.* (no
  comma after the first *non esse*; the lemma ends there; 7771's *consideretur … ex subscriptione* is Boethius's own sentence, 0027
  ⟦p16⟧⟦s1⟧, not lemma). 7770: a comma after *non possibile non esse*; a STOP before *Et impossibile non esse* (English "… it is
  necessary to be. And impossible not to be, but let what we say be considered from the subscription."); *consideretur … dicimus*
  inside the lemma, italic on the plate (p304). Otherwise word for word. Boethius's quotations in 0076: 599A ⟦s5⟧ *Illi enim quae est
  possibile esse, illa quae est **contingere esse**, … et ea quae est, non impossibile esse et non necessarium esse* (*contingere* for
  the lemma's *contingens*; no *sequitur*; English "by that which is to be contingent to be"); 599D ⟦s28⟧ *Illi vero quae est
  possibile non esse et **contingere** non esse, illa quae est non necessarium non esse et non impossibile non esse* (*contingere*;
  *illa* for the lemma's *ea*). Each rendered as printed.

## §1. CONVENTIONS

1. 7771's conventions hold: examples in roman, capitalised as printed, unquoted when a whole proposition; a cited single word in
   quotation marks (393D *hic sermo, "man"*, *"blictiri"*); titles italic (*On Interpretation*, *On the Art of Poetry*, *On the Soul*,
   *On Affirmation and Negation*); the *Analytics* and *the ten predicaments* as Boethius names them; Greek carried verbatim.
2. Lemmata (Boethius's Latin Aristotle) are italic paragraphs, translated as Latin (no English Aristotle), as Migne sets them.
3. Verse quotations (396B) run in, as printed; *tu*-forms "thou".
4. Tables the TEI carries as text are text (one English row per printed row, cells ` | `); only f01/f02 are `[fig:]`.
5. Names in established English form (Porphyry, Themistius, Theophrastus, Andronicus, Aspasius, Alexander; 393A printed *Vegetius*
   → "Vettius", ruled 2026-12-22).
6. Pending patches (P83ff.) are folded after the stints (standing rule); the English follows the construing reading with no marker.

## §2. TEI PATCHES (`data/tei-patches/7770.json`)

**Applied pre-chunk: P1–P82**, the 82 synthetic heads (first {pc[0]['col']}, last {pc[-1]['col']}), each `find` matching once,
`replace` empty, div structure untouched, no English effect.

**Pending (plate-proved, to fold after the stints):**
- **P83** 396D–397A *Cui enim putaret* → *Cur*: first printing worn (ours p203: *Cu* + a blot; w3 p204: reads *Cui*); w2 p200 clearly
  *Cur*. *Cui* is a word but does not construe here (*Cui enim putaret imperfectum esse titulum … ?*); *Cur* does, and the parallel
  question at 397A (*cur … culpetur?*) has the same shape. E11 (the first printing is not CLEAR, so the base-text rule does not bind).
  English "For why should he think…". **Ruling asked** (below).
- **P84** 395B *a praed camentorum* → *a praedicamentorum*: first printing *præd camen-|torum* (ours p203, w3 p204: a dropped sort);
  w2 p200 *præ-|dicamentorum*. Non-word; E11.
- **P85** 396A *verbis tque nominibus* → *verbis atque nominibus*: first printing *verbis | tque* at a line start (ours p203, w3 p204);
  w2 p200 *atque*. Non-word; E11.
- **P86** (stint 2) 400C *Omnis vero oratio quantitas; est sed cum dico* → *quantitas est; sed cum dico*: the first printing sets the
  semicolon before *est* (ours p205, 300 and 600 dpi; w3 p206 the same); w2 p202 prints *quantitas est; sed cum dico*. As the
  first printing points it, *est* opens a clause that already has its verb (*minor oratio est*) and the first clause has none: it
  does not construe. E11 toward w2 (as C12 1157B, a point that does not construe). TEI = first printing; the English (0003 ⟦s49⟧)
  follows the construing reading, no marker.
- **P87** (stint 3) 410D–411A *Et ea qua [0411A] scribuntur* → *Et ea quae*: the plate prints *quæ* (ours p210, heavily inked, the
  ligature's width read at 600 dpi; w3 p211 *quæ*; w2 p208 *quæ scribuntur* at the head of col. 411). The TEI has dropped the *e*.
  The phrase is Boethius's quotation of the lemma *et ea quae scribuntur* (quoted so a dozen times in 0005); *qua* does not construe
  with *scribuntur*. A digitization fault, plate behind it. English (0005 ⟦s82⟧) "And those things which are written".
- **P88** (stint 3) 408A *subintelligendum est. licet* → *subintelligendum est, licet*: the first printing prints a point with lower
  case *licet* after (ours p209, 300 dpi); w2 p206 prints a comma. Under the worn-mark rule as extended (C13 ruling, P22 precedent:
  a first-printing point with lower case after, where w2 prints a comma, is a worn comma) the patch moves the TEI to the comma. The
  TEI holds both clauses in one sentence (⟦s49⟧) already; English "which must be understood beneath in common, although …".
- **P89** (stint 4) 415D *in hac veritate vol falsitate* → *vel falsitate*: the first printing prints *vol* (ours p213 at 600 dpi;
  w3 p214 the same), a non-word; w2 p210 *vel*. TEI = first printing. E11 toward w2 (as P84, P85). English (0007 ⟦s13⟧) "in this
  truth or falsity".
- **P90** (stint 4) 416D–417A *tanquam ei [0417A] dicat, ego lego* → *tanquam si*: the first printing is a blot at 600 dpi (ours
  p213, the last line of col. 416: one round inked sort, no counter readable); w3 p214 ambiguous; w2 p210 clearly *si*. *ei* is a
  word but does not construe (*tanquam ei dicat* "as if he says to him" has no "him"); *tanquam si dicat* is Boethius's formula
  (⟦s40⟧, ⟦s51⟧, ⟦s54⟧ *tanquam si dicam / diceret / dicamus*). The first printing is not CLEAR, so the base-text rule does not
  bind (P83 precedent). English (0007 ⟦s31⟧) "as if he should say".
- **P91** (stint 4) 417B *ut posterius ipse in divisionedeclarat, dicens* → *in divisione declarat*: the first printing sets the
  two words fused with normal spacing either side (ours p214 at 300 dpi); w2 p211 at 600 dpi sets a space (*divisione declarat*).
  The fused token is a non-word; E11 toward w2. English (0007 ⟦s38⟧) "as he himself declares later in the division".
- **P92** (stint 4) 420C *ut ea quae a nobis in a i quibusaffectibus proferuntur* → *in aliquibus affectibus*: the first printing
  prints *in a i quibusaffecti-|bus* (ours p215 at 600 dpi, w3 p216: a dropped *l* left as a gap, no space before *affecti-*); w2
  p212 *in aliquibus affecti-|bus*. Non-word run; E11. English (0008 ⟦p2⟧⟦s13⟧) "in certain affections".
- **P93** (stint 4) 420D *quod et ratione et oratione vigeret. nomina posuit* → *vigeret, nomina*: the first printing prints a point
  with lower case after (ours p215); w2 p212 a comma; the TEI keeps the point. Worn-mark rule as extended (P22, P88): a worn comma;
  the patch moves the TEI to the comma. English (0008 ⟦p2⟧⟦s17⟧) runs on with commas ("which flourished … , posited names").
- **P94** (stint 4) 422B *Oratio enim quoniam verbisque nomini usque conjungitur* → *verbisque nominibusque*: the first printing
  prints *nomi-|ni usque* with a gap where the *b* stood (ours p216 at 600 dpi; w3 p217 the same); w2 p213 *nomi-|nibusque*. As
  printed *nomini usque* ("to the name all the way") does not construe with *verbisque … conjungitur*; the dropped sort is the
  printer's, w2 is the construing printing. E11. English (0008 ⟦s40⟧) "joined both of verbs and of names".
- **P95** (stint 4) 422B *partes quoque orationis significare* → *partes, quoque*: the first printing prints a low point after a
  space, lower case after (*partes .quoque*, ours p216 at 600 dpi; w3 p217 the same); w2 p213 *partes, quoque*; the TEI has no
  mark. Worn-mark rule as extended: a worn comma, and the w2 comma is the printed mark. English (0008 ⟦s40⟧) "the parts, too, of
  speech". (Sense unchanged either way; filed so the Latin carries the mark the English follows.)
- **P96** (stint 5) 424B lemma (0010 ⟦p1⟧⟦s5⟧) *Quoniam cum est, vel fuit, et erit, adjunctum* → *vel fuit, vel erit*: the first
  printing prints *vel erit* with a worn initial *v* (ours p217 at 600 dpi: *·el erit*, the *e l* clear, no *t*; w3 p218 the same);
  w2 p214 clearly *vel erit*. The TEI's *et* is a digitization fault, not a printing: the plate is behind it. Boethius quotes the
  phrase himself at 426C ⟦s50⟧ *cum est, vel fuit, vel erit, adjunctum* (plate and TEI). English (0010 ⟦p1⟧⟦s5⟧) "when is, or was,
  or will be, is adjoined".
- **P97** (stint 7) 445A (0017 ⟦s37⟧) *nulla me veritis mendaciumve consequitur* → *veritas*: the plate prints *veritas* clearly (ours
  p228 at 300 dpi, zoomed). *veritis* is a non-word the TEI has made (the *a* read as *i*); a digitization fault, plate behind it.
  English "no truth or falsehood follows me".
- **P98** (stint 7) 449B (0019 ⟦s30⟧) *aliud esse philisophum* → *philosophum*: the plate prints *philosophum* clearly (ours p230 at 300
  dpi, zoomed). Digitization fault, plate behind it. English "another to be a philosopher".
- **P99** (stint 8) 452D (0020 ⟦s17⟧) *vel conjunctio ne una* → *vel conjunctione una*: the first printing hyphenates *conjun-|ctio ne
  una* with a narrow gap inside the continued word (ours p231 at 600 dpi; w3 p232 the same); w2 p228 *conjun-|ctione una*. The phrase is
  Boethius's quotation of the lemma (*vel conjunctione una*, ⟦s13⟧ four lines above, same column); *conjunctio ne una* does not construe.
  A gap inside a hyphenated word is a line-break word division, not a word space (CLAUDE.md hyphen class); E11 toward w2. English "or
  is one by conjunction".
- **P100** (stint 8) 455D (0021 ⟦s32⟧) *aliquid vel non est; de tota utrorumque vi* → *non est, de tota*: the plate prints a comma
  (ours p233 at 300 dpi, zoomed: *non est, de tota*; the semicolon is after *videretur* one line up, as TEI). A digitization fault,
  plate behind it. English runs on with a comma.
- **P101** (stint 8) 456C (0021 ⟦s40⟧) *et praeteritum porat* → *ponat*: the first printing prints *po-|r at* (ours p233 at 300 dpi
  zoomed, w3 p234 the same: a broken *n*, its right stem gone, leaving *r* + gap); w2 p230 *po-|nat*. TEI *porat*, a non-word. The
  first printing is not clear and does not construe; the sentence's own *ponat … et auferat* ×3 fixes the reading. E11 toward w2.
  English "and posit and take away the past".
- **P102** (stint 8) 457B (0021 ⟦s52⟧) *in prolationem tamen prior est* → *in prolatione*: the plate prints *in prolatione tamen*
  (ours p234, zoomed). Digitization fault, plate behind it. English "is yet prior in proffering".
- **P103** (stint 8) 457B (0021 ⟦s51⟧) *affirmationis tamen et negatinis esset genus* → *negationis*: the plate prints *negationis*
  (ours p234, zoomed). Digitization fault. English "of affirmation and negation".
- **P104** (stint 8) 458A (0022 ⟦s2⟧) *esse enuntiatone constituat* → *enuntiatione*: the plate prints *enuntiatione* (ours p234).
  Digitization fault. English "establishes by enunciation".
- **P105** (stint 8) 458D (0022 ⟦s11⟧) *sol aestate Cancro futurus est* → *sol aestate in Cancro futurus est*: the plate prints *in*
  (ours p234 at 300 dpi, zoomed: *sol æstate in Cancro futurus est*). The TEI has dropped a word; plate behind it. English "the sun
  in summer will be in Cancer".
- **P106** (stint 8) 458C (0022 ⟦s10⟧) *post diligentissima ratione monstawbo* → *monstrabo*: the plate prints *monstrabo* (ours p234).
  Digitization fault (a non-word the TEI has made). English "I shall show afterwards".
- **P107** (stint 8) 458D (0022 ⟦s14⟧) *hujusmodi posse afirmationes negationesque* → *affirmationes*: the plate prints the *ffi*
  ligature (ours p234, zoomed). Digitization fault. English "affirmations and negations".
- **P108** (stint 8) 459C (0023 ⟦s3⟧) *in affirmat one enim album praedicatur* → *in affirmatione*: the first printing prints *affirmat
  one* with a gap where the *i* stood (ours p235, w3 p236: a dropped sort); w2 p232 *affirmatione*. TEI = first printing, a non-word
  run. E11 toward w2 (as P84, P85, P92). English "in the affirmation "white" is predicated".
- **P109** (stint 8) 459C (0023 ⟦s4⟧) *utraeque simule sse falsae* → *simul esse*: the plate prints *simul es se* (ours p235: the space
  after *simul*, the second *s* of *esse* worn; w3 p236 the same; w2 p232 *simul esse*). The TEI's *simule sse* has moved the space;
  digitization fault, plate behind it. English "both be false at once".
- **P110** (stint 8) 459C (0023 ⟦s5⟧) *si subjecta aut praedicta sint* → *praedicata*: the plate prints *præ-|dicata* (ours p235, w3
  p236, w2 p232). Digitization fault (*praedicta* is a word, "foretold", and does not construe against *subjecta*). English "if they
  are subjects or predicates".
- **P111** (stint 8) 459D (0023 ⟦s9⟧) *de Catone Censurio* → *Censorio*: the first printing prints *Cens·rio* with a worn sort that
  reads as neither *o* nor *u* (ours p235 at 600 dpi, w3 p236 the same); w2 p232 clearly *Censorio*; the next sentence prints *Cato
  Censorius* (all copies). The TEI's *u* has no plate behind it; the first printing is not clear, so the base-text rule does not bind
  (P83 precedent); E11 toward w2. English "Cato the Censor".
- **P112** (stint 8) 460B (0023 ⟦s18⟧) *praedicavit et junxti* → *junxit*: the plate prints *junxit* (ours p235, heavily inked; w2 p232
  *junxit*). Digitization fault (a non-word the TEI has made). English "predicated and joined".
- **P113** (stint 8) 460D (0023 ⟦s27⟧) *penitus non habebit [0461A] est enim* → *non habebit : [0461A] est enim*: the first printing
  sets a worn mark after *habebit* at the column foot (ours p235: one dot at x-height, the lower dot gone); w2 p232 *habebit :*; the
  TEI has no mark. Worn-mark class (P95 precedent: filed so the Latin carries the mark the English follows). English "will not have
  contradiction at all: for that is an opposition …".
- **P114** (stint 9) 462B (0024 ⟦s1⟧, the lemma) *haec quidem rerum un versalia* → *universalia*: the first printing sets *un versalia*
  with a gap where the *i* should stand (ours p236, w3 p237: a dropped sort, nothing inked); w2 p233 *universalia*. A non-word in the
  base text; E11 toward the construing printing. English "universal". (The chunk's frontmatter incipit carries *un versalia* too and
  will follow the re-chunk.)
- **P115** (stint 9) 462B (0024 ⟦s2⟧, the lemma) *Dico autem universale de pluribus natum est praedicari* → *universale quod de
  pluribus*: the plate prints *quod* in all three copies (ours p236, w3 p237, w2 p233); 7771's lemma and Boethius's own quotation at
  464D (0025 ⟦s38⟧ *quod in pluribus natum est*) have it. Digitization fault (a dropped word). English "that which is of a nature to
  be predicated of several".
- **P116** (stint 9) 462D (0025 ⟦s6⟧) *alias esse in rebus hujusmodi qualitate, quae* → *qualitates,*: the plate prints *qualitates,*
  (ours p236 with the final *s* worn but its trace visible; w3 p237 a raised *s*; w2 p233 *qualitates,* clean). *qualitate* does not
  construe with *alias esse … quae … non possunt*. Digitization fault. English "some qualities of this sort".
- **P117** (stint 9) 463B (0025 ⟦s12⟧) *aequalitater cuncti homines retinent humanitatem* → *aequaliter*: the first printing sets
  *aequalitater* (ours p237, w3 p238: the same non-word, clean type); w2 p234 *aequaliter*. A non-word in the base text; E11 toward w2.
  English "all men equally retain humanity".
- **P118** (stint 9) 468C (0026 ⟦p2⟧⟦s11⟧) *Hoc autem demonstrat descriptio subjecta »* → *subjecta :*: the first printing sets an
  ink-filled blot after *subjecta* (ours p239, w3 p240: one dark mass at the colon's height, no guillemet shape); w2 p236 a clear colon.
  The TEI's *»* is a digitization of the blot (no quotation opens or closes here). English "demonstrates this:".
- **P119** (stint 9) 471A (0027 ⟦s47⟧) *et particularis affirmati, quae ipsae quoque sunt angulares* → *affirmatio,*: the first
  printing sets *affirmati* followed by a broken sort and the comma (ours p241, w3 p242: *affirmati ·,*, the *o* not inked); w2 p238
  *affirmatio,*. A non-word in the base text; E11 toward w2. English "and the particular affirmation, which themselves too are
  angular".
- **P120** (stint 9) **figure caption, `data/plate-figures/7770.tsv` row f02 AND the Latin `[fig: f02 | …]` line in 0027 ⟦p2⟧,
  together** (C13 P6 precedent): the first side-bar label *Subal-ternae* → *Subal.-ternae*. Read at 600 dpi: the LEFT bar prints
  *Subal.* with a point after the *l* (ours p241, w2 p238, both clear); the RIGHT bar prints *Subal* with NO point (ours p241 and w2
  p238, both clean at 600 dpi). The tsv caption has both without the point, and its note says *Subal.|ternae (both)*; both are
  wrong on one bar. Fix the caption's first *Subal-ternae* (the left bar, the order the caption follows) and the note's "(both)" →
  "(the left with a point, the right without)". 7771 f02 (the same woodcut) caption has *Subal.-ternae* for both; not checked here
  (7771 is another work). No English effect ("Subalterns").
- **P121** (stint 10) 473A (0028 ⟦p2⟧⟦s5⟧) *non est albus homo, Quod si particularem* → *non est albus homo. Quod si*: the plate prints a
  STOP (ours p242 at 300 dpi; w2 p239 a stop); the capital after it agrees. Digitization fault. The TEI keeps one ⟦s5⟧; the English
  keeps the printed stop inside it ("…man is not white. But if he had wished…").
- **P122** (stint 10) 473B (0028 ⟦s6⟧) *ut et particularitatem et universalitatem ex lota auferat dictione* → *ex tota*: the plate
  prints *tota* (ours at 300 and 600 dpi, w3 p243 at 600 dpi, w2 p239 at 600 dpi: the first sort has the shape of the word's own
  second *t*). *lota* does not construe. Digitization fault. English "from the whole diction".
- **P123** (stint 10) 473B (0028 ⟦s8⟧) *ad universalem terminu universalem determinationem* → *terminum*: the plate prints *terminum*
  (ours at 600 dpi, clear). Digitization fault. English "at the universal term".
- **P124** (stint 10) 475A (0028 ⟦s35⟧) *sed hanc Porphyrii esse meliorum* → *meliorem*: the plate prints *meliorem* (ours at 600 dpi;
  w3 p244 and w2 p240 the same). Digitization fault. English "that this of Porphyry is better".
- **P125** (stint 10) 475A (0028 ⟦s36⟧) *quando autem in universalibus, non univeraliter* → *universaliter*: the plate prints
  *universaliter* (ours, clear). Digitization fault. English "not universally".
- **P126** (stint 10) 476A (0029 ⟦p2⟧⟦s5⟧) *atque augustius subjecto* → *angustius*: the plate prints *angustius* (ours at 600 dpi,
  clear). Digitization fault (*augustius* "more august" does not construe against *minus praedicatum*). English "less and narrower
  than the subject".
- **P127** (stint 10) 477A (0030 ⟦p2⟧⟦s1⟧) *ut si sit universatis affirmatio* → *universalis*: the plate prints *universalis* (ours at
  600 dpi, clear). Digitization fault. English "if the affirmation be universal".
- **P128** (stint 10) 477B (0030 ⟦s2⟧) *ut in his quis supra diximus* → *quas*: the first printing sets *qu·s* with a worn sort where
  the *a* stands (ours p244, w3 p245: a thin trace, no *i* dot or stem); w2 p241 clearly *quas*. *quis* (archaic *quibus*) gives no
  construction with *diximus* (the relative is its object); the TEI has read the worn sort as *i*. The first printing is not CLEAR
  (P83, P90 precedent); E11 toward w2. English "as in those which we said above".
- **P129** (stint 10) 477D (0030 ⟦s9⟧) *et universale negationi particularis affirmatio opposita est* → *universali*: the plate prints
  *universali* (ours p244 at 300 dpi; w2 p241 *universali*). Digitization fault (*universale* does not agree with *negationi*).
  English "to the universal negation".
- **P130** (stint 10) 479D (0031 ⟦p2⟧⟦s7⟧) *quoniam est homo tupris verum est* → *turpis*: the plate prints *turpis* (ours p245; w2 p242
  *turpis*). Digitization fault (a non-word the TEI has made). English "that man is base".
- **P131** (stint 11) 482D (0032 ⟦p2⟧⟦s14⟧) *ut in universali universaliter affimativa* → *affirmativa*: the plate prints *affirmativa*
  (ours p246 at 300 dpi, clear). Digitization fault (a non-word the TEI has made). English "the universally affirmative".
- **P132** (stint 11) 483B (0032 ⟦p4⟧⟦s3⟧) *quoniam aliae sunt contrariae aliae contradictoriae* → *contrariae, aliae*: the first printing
  sets a point with lower case after (*contrariæ. aliæ*, ours p247 at 600 dpi; w3 p248 the same); w2 p244 a comma; the TEI has no mark.
  Worn-mark rule as extended (P88, P93, P95): a worn comma, the w2 comma the printed mark. English "that some are contraries, others
  contradictories".
- **P133** (stint 11) 483C (0032 ⟦p4⟧⟦s7⟧) *De bis autem quae propriae contradictoriae sunt* → *De his*: the plate prints *De his*
  (ours p247 at 600 dpi, w3 p248, w2 p244, all clear). Digitization fault (*bis* "twice" does not construe with *quae … sunt*).
  English "But about those which are properly contradictories".
- **P134** (stint 11) 483C (0032 ⟦s10⟧) *aut utraeque verae inveniti non possunt* → *inveniri*: the first printing sets *inveni·i* with a
  worn sort where the *r* stands (ours p247 at 600 dpi, w3 p248: a short stem, no cross-bar, no ascender); w2 p244 clearly *inveniri*.
  *inveniti* is a non-word; the TEI has read the worn sort as *t*. The first printing is not CLEAR (P83, P90, P128 precedent); E11
  toward w2. English "they cannot be found either both false or both true".
- **P135** (stint 11) 483D (0032 ⟦s13⟧) *si ea quae non sunt naturaliter praedicentur. utraeque sunt falsae* → *praedicentur, utraeque*:
  the first printing sets a point with lower case after (ours p247, w3 p248); w2 p244 a comma; the TEI keeps the point. Worn-mark rule
  (P88, P93). The TEI holds both clauses in one ⟦s13⟧ already; English runs on with commas ("if those things are predicated which are
  not naturally, both are false"). ⚑ The first printing here also sets *pædicentur* (the *r* dropped, ours and w3); the TEI's
  *praedicentur* = w2, the construing printing (476D class): no patch for that, crux only.
- **P136** (stint 11) 484C (0033 ⟦p2⟧⟦s6⟧) *idcirco quod ipsa universali as de pluribus (ut dictum est) individuis praedicatur* →
  *universalitas*: the first printing sets *universali·as* with a letter-width gap holding a thin vertical trace (ours p247 at 300 and
  600 dpi; w3 p248 the same: a worn *t*); the TEI's space has no plate behind it. The word is the subject of *praedicatur*, and
  Boethius has just said *cum universalitas ipsa non de uno, sed de pluribus praedicetur* (484C ⟦s4⟧, same column). ⚑ w2 p244 resets
  the damaged word as ***universalis*** (*ipsa universalis de pluribus*), a press variant that also construes ("the universal [one]
  itself"): logged, not followed, because the first printing's own reading is legible as *universalitas* (base-text rule) and the
  variant changes the word rather than restoring a letter. **Question for the orchestrator** (stint 11 below). English "universality
  itself".
- **P137** (stint 11) 484D (0033 ⟦s9⟧) *quae sunt, omnis homo albos est* → *albus*: the plate prints *albus* (ours p247, w3 p248, w2 p244,
  clear). Digitization fault. English "every man is white".
- **P138** (stint 11) 486A (0034 ⟦p1⟧⟦s2⟧, the lemma) *necesse est affirmationem vel negationem verum vel falsam esse* → *veram*: the
  plate prints *veram* (ours p248, heavily inked; w3 p249 clear *veram*); 7771's lemma and Boethius's own quotation at 488A (0034
  ⟦s24⟧ *veram vel falsam esse*) have it. Digitization fault (*verum* does not agree with *affirmationem vel negationem*). English
  "be true or false".
- **P139** (stint 12) 490C (0035 ⟦s50⟧) *in utraque parte contingunt, Quod autem dico* → *contingunt. Quod autem dico*: the first printing
  prints a STOP, capital after (ours p250 at 600 dpi; w3 p251 the same; w2 lacks 489/490). Digitization fault. The TEI keeps one
  ⟦s50⟧; the English keeps the printed stop inside it ("…happen in either part. But what I say is such").
- **P140** (stint 12) 490C (0035 ⟦s50⟧) *non invenire necesse est, In omnibus* → *necesse est. In omnibus*: a STOP, capital after (ours
  p250, w3 p251). Digitization fault. English "…to find or not to find a friend. For in all things…", inside ⟦s50⟧.
- **P141** (stint 12) 490C (0035 ⟦s52⟧) *quasi certus sit, heri non potest* → *fieri non potest*: the plate prints *fieri* (ours p250, w3
  p251, clear). *heri* "yesterday" does not construe. Digitization fault. English "cannot come about".
- **P142** (stint 12) 491A (0035 ⟦s61⟧) *Aritotelica subtilitas* → *Aristotelica*: the plate prints *Aristotelica* (ours p251, w2 p247).
  Digitization fault. English "the Aristotelian subtlety".
- **P143** (stint 12) 492B (0035 ⟦s75⟧) *quod cum necessitate sit [0492B] tamen* → *sit, [0492B] tamen*: ours p251 and w2 p247 print a
  comma after *sit*; the TEI has none. Digitization fault (punctuation). English "which, though it be with necessity, [0492B] yet".
- **P144** (stint 12) 493A (0035 ⟦s86⟧) *atque ideo quaedam dulciret speciem* → *quaedam dulcia et speciem*: the first printing sets
  *dul-|ci·a et* with the *a* worn but its bowl visible (ours p252 at 600 dpi; w3 p253 the same); w2 p248 clearly *dul-|cia et*. The
  TEI's *dulciret* (a non-word) has no plate behind it. English "certain sweet things showing an appearance of utility".
- **P145** (stint 12) 493A (0035 ⟦s87⟧) *nos ipsi pricipia non sequaces* → *principia*: the plate prints *principia* (ours p252, w3 p253,
  w2 p248). Digitization fault. English "the principles, not the followers".
- **P146** (stint 12) 493A (0035 ⟦s89⟧) *cum caeteris animanlibus* → *animantibus*: the first printing sets *animan·ibus* with a thin worn
  stem where the *t* stands (ours p252 at 600 dpi; w3 p253 at 600 dpi the same); w2 p248 clearly *animantibus*. The TEI has read the
  worn *t* as *l*; non-word; the first printing is not CLEAR (P128, P134 precedent): E11 toward w2. English "the other living things"
  (*animans* "living thing", stint 4 row).
- **P147** (stint 12) 493C (0035 ⟦s101⟧) *Ilis igitur expeditis* → *His igitur*: the first printing's capital *H* has a worn cross-bar
  (ours p252 reads *IIis*/*Ilis*; w3 p253 blurred the same); w2 p248 clearly *His*. Non-word; worn sort; E11. English "These things,
  then, having been made clear".
- **P148** (stint 12) 493D (0035 ⟦s103⟧) *fortasse non per inentibus* → *pertinentibus*: the first printing sets *per·inentibus* with
  the *t* worn to a trace (ours p252, w3 p253); w2 p248 clearly *pertinentibus*. The TEI's space has no plate behind it. E11. English
  "perhaps not pertaining to the logical art".
- **P149** (stint 12) 496A (0036 ⟦p2⟧⟦s17⟧) *neque in rebus ullas casus erit* → *ullus casus*: the first printing's vowel is worn and
  indistinct (*ull·s*: ours p253 at 600 dpi, w3 p254); w2 p249 clearly *ullus*. *ullas* (acc. pl. fem.) cannot agree with *casus …
  erit*; the first printing is not CLEAR: E11. English "nor will there be any chance in things".
- **P150** (stint 12) 496B (0036 ⟦p2⟧⟦s19⟧) *id est negati nes atque affirmationes* → *negationes*: the first printing sets *negati·nes*
  with the *o* worn (ours p253, w3 p254); w2 p249 clearly *negationes*. Non-word run; E11. English "that is, negations and
  affirmations".
- **P151** (stint 13) 498B (0037 ⟦p2⟧⟦s2⟧) *neque veras enim neque falsas esse arbitrari sunt* → *arbitrati sunt*: the plate is clear
  *arbitrati* (ours p254 at 600 dpi); a digitization fault (the form recurs correctly at 502A ⟦s8⟧ *arbitrati sunt*). English
  "for they judged them to be neither true nor false".
- **P152** (stint 13) 499B (0038 ⟦p2⟧⟦s3⟧) *necessitatis nexu evemus rerum omnium contineri* → *eventus*: the first printing sets
  *even·us* with the *t* worn to a stub (ours p255, w3 p256 alike); w2 p251 clearly *eventus*. Non-word in the base text; E11. English
  "the outcome of all things is held by the bond of necessity".
- **P153** (stint 13) 500A (0038 ⟦p2⟧⟦s19⟧) *et contrari se eodem modo habebunt* → *contraria se*: the plate is clear *contraria* (ours
  p255 at 600 dpi). Digitization fault. English "contraries too will hold themselves in the same way".
- **P154** (stint 13) 500C (0038 ⟦p2⟧⟦s30⟧) *ille tamen mentius est* → *mentitus est*: the plate is clear *mentitus* (ours p255).
  Digitization fault. English "he has nevertheless lied".
- **P155** (stint 13) 501B (0038 ⟦p2⟧⟦s49⟧) *nequo utraeque falsae* → *neque*: the first printing sets *nequ* and a broken sort (ours
  p256, w3 p257); w2 p252 clearly *neque*. Not clear in the base text; E11. English "nor both false".
- **P156** (stint 13) 503D (0040 ⟦s11⟧) *Haec enim id rebus ita constituta putat* → *in rebus*: the first printing sets *i·n* with the
  *n* worn and no *d* ascender (ours p257, w3 p258); w2 p253 clearly *in rebus*. E11 (the P128 class). English "so established in
  things".
- **P157** (stint 13) 507A (0040 ⟦s93⟧) *sed aliqua contingentur* → *contingenter*: the plate is clear *contingenter* (ours p259 at
  600 dpi; w3 p260 the same). Digitization fault. English "but some contingently".
- **P158** (stint 14) 508C (0041 ⟦p2⟧⟦s6⟧) *an non prediceretur* → *praediceretur*: the plate prints *prædiceretur* (ours p259, w3 p260,
  w2 p255 alike). Digitization fault; no English effect ("or not foretold").
- **P159** (stint 14) 508D (0041 ⟦p2⟧⟦s8⟧) *ex ipsa propositionem veritate* → *propositionum*: the first printing is worn
  (*proposition··m*, ours p259 and w3 p260); w2 p255 clearly *propositionum*. The TEI form does not construe after *ex ipsa … veritate*;
  E11. English "from the very truth of propositions".
- **P160** (stint 14) 508D (0041 ⟦p2⟧⟦s8⟧) *quod praedictum est vero evenire* → *vere evenire*: the first printing sets a broken *e*
  (open, not *o*: "verc", ours p259 and w3 p260); w2 p255 clearly *vere*. Digitization fault. English "turn out truly".
- **P161** (stint 14) 508D (0041 ⟦p2⟧⟦s8⟧) *sic se habet, ut ex necessitate est* → *ut ex necessitate fiat*: the first printing sets a
  worn *·at* (the *fi* ligature worn, the same sort as *cur fiat* on the next line; ours p259, w3 p260); w2 p255 clearly *fiat*. The
  TEI *est* is not on any copy. Digitization fault. English "that it comes about from necessity".
- **P162** (stint 14) 509D (0041 ⟦p2⟧⟦s32⟧) *liberi arbitrii falcultate* → *facultate*: the first printing sets a short raised sort after
  *fa* (ours p260, w3 p261), which reads as the non-word; w2 p256 clearly *facultate*. E11 (the C13 P37/P38 class). English "in the
  faculty of free choice".
- **P163** (stint 14) 512B (0043 ⟦p1⟧⟦s45⟧) *id est; et esse et non esse* → *id est, et esse*: the plate prints a comma (ours p261,
  clear). Digitization punctuation; the English carries the comma ("that is, both to be and not to be").
- **P164** (stint 14) 515D–516A (0045 ⟦p2⟧⟦s5⟧) *totius quidem contradictionis una vere est* → *una vera est*: the plate is clear *vera*
  (ours p263). Digitization fault. English "one is true".
- **P165** (stint 14) 516B (0045 ⟦p2⟧⟦s13⟧) *dicens, eras fiet* → *cras fiet*: the plate is clear *cras* (ours p263). Digitization
  fault. English "it will come about tomorrow".
- **P166** (stint 15) 522A (0047 ⟦p8⟧⟦s1⟧) table row *Omnis homo ambulat Nullus homo ambulat.* → no stop after *ambulat*; and 525
  (0049 ⟦p4⟧⟦s3⟧) list row *Homo justus non est.* → no stop. Both plate rows end bare (ours p266 at 600 dpi and w3 p267 for the
  first; ours p268 for the second; w2 p262 also bare at 522A), as do their neighbouring rows, which the TEI also leaves bare.
  Digitization punctuation. The English carries the plate (no stop in either row); ⟦s⟧ numbering unaffected.
- **P167** (stint 16) 530D (0050 ⟦p1⟧⟦s84⟧) *nihil planum fecii* → *fecit*: ours p270 a worn final sort that reads *fecit* at 300 dpi,
  w3 p271 worn (*fecii*/*fecil*), w2 p266 clear *fecit*. A non-word in the TEI; E11 toward the construing printing (P152 class).
  English "he made".
- **P168** (stint 16) 531B (0051 ⟦p1⟧⟦s1⟧) table row *Affirmatio: Est justus homo.* → *Affirmatio. Est justus homo.*: the plate sets
  a stop after *Affirmatio*, as after every other label of the table (ours p271 at 600 dpi; w2 p267 the same). Digitization
  punctuation; the colon also merged the first two cells into one TEI sentence (⟦s1⟧), which stands (⟦s⟧ numbering unaffected).
  English "Affirmation. | Man is just."
- **P169** (stint 17) 536B (0052 ⟦p1⟧⟦s63⟧) *sic se habebunt ad affirmationem et negationum secundum consequentiam* → *negationem*:
  the plate is clear *negationem* (ours p273 at 300 dpi; the same phrase *ad affirmationem et negationem* throughout the page).
  Digitization fault. English "to the affirmation and negation".
- **P170** (stint 17) 538D (0052 ⟦p1⟧⟦s92⟧) *id est duarum simplicium et duarum infinitorum* → *infinitarum*: the plate sets
  *infini-|tarum* across the line break (ours p274 at 600 dpi, w3 p275 at 600 dpi: the *a* is clear on both, the *t* inked).
  Digitization fault. English "the two infinite".
- **P171** (stint 17) 540A (0053 ⟦p1⟧⟦s1⟧, lemma) *Similiter autem se nabent* → *habent*: the first printing sets a broken sort (ours
  p275 *naoent*, w3 p276 *naeent*), a non-word in both copies; w2 p271 clearly *habent*. E11 toward the construing printing (P152
  class). English "they hold themselves".
- **P172** (stint 18) 547C (0055 ⟦p3⟧⟦s7⟧) *simul veras esse continge at et omnes omnibus* → *contingebat*: the first printing sets
  *continge·at* with a broken *b* (a short stem left, no bowl: ours p279 at 300 dpi, w3 p280 the same); w2 p275 clearly
  *contingebat*. The TEI's space has no plate behind it and *continge at* is a non-word run. E11 toward w2 (P148 class). English "it
  was possible".
- **P173** (stint 18) 548B (0055 ⟦p4⟧⟦s1⟧, the lemma) *Hae igitur auae oppositae sunt* → *duae*: the first printing sets *auæ*, the
  italic *d* without its ascender (ours p279 at 600 dpi; w3 p280 the same), a non-word in both first-printing copies; w2 p275
  clearly *duæ*; 7771's lemma (0019 ⟦p2⟧) *Hae igitur duae*. E11 toward the construing printing (P171 class). English "These two".
- **P174** (stint 18) 549A (0055 ⟦p6⟧⟦s1⟧, table row 1 cell 1) *Est non homo jutus* → *justus*: the plate is clear *justus* at
  600 dpi (ours p280; w3 p281 and w2 p276 the same). Digitization fault (the 549A *jutus* stint 1 flagged). English "Not-man is
  just".
- **P175** (stint 19) 553–555 (0058 ⟦p1⟧–⟦p25⟧, Syrianus's table): **restore the table from the plate, stamp-preserving.** The
  plate (ours p282–p283 at 600 dpi; w3 p283–p284 and w2 p278–p279 identical cell for cell) prints a two-column table of 24 rows,
  6 blocks of 4, no heads: rows 1–20 full width below 553C/554C, rows 21–24 at the head of 555/556 above 555A. The TEI keeps only
  the right (*Non est …*) column for rows 1–20, drops *non* in row 14 (*Non est justus omnis homo.* for the plate's *Non est non
  justus omnis homo.*), gives rows 21–24 the wrong left cells (*Est homo. / Est omnis homo. / Est quidam homo. / Est Socrates.* for
  *Est non justus non homo. / Est non justus omnis non homo. / Est non justus quidam non homo. / Est non justus non Socrates.*), and
  sets the anchor [0553] at row 21 (⟦p22⟧) after [0555] (⟦p21⟧), where the plate's rows 21–24 stand on col. 555. One printed row =
  one existing ⟦pN⟧ (rows 1–20 → ⟦p1⟧–⟦p20⟧, anchor-only ⟦p21⟧ [0555] kept, rows 21–24 → ⟦p22⟧–⟦p25⟧): left cells added with
  ` | `, row 14 and rows 21–24 corrected, **[0553] moved from ⟦p22⟧ to ⟦p1⟧** (the 548A→[0547] table precedent: the descent
  554C→[0553] is the table's plate order). No re-stamp. Full transcription, the ready-to-apply block and the alternative (if the
  anchor is not to move) in `data/briefs/7770-TABLE-553-556.md`. The English 0058 is written to the restored block.
- **P176** (stint 19) 550D (0057 ⟦s10⟧) *sed sine dub o negationem facit* → *dubio*: the first printing has a worn/dropped *i* (ours
  p280 *dub o*, w3 p281 *dub'o*, a mark where the *i* should be), a non-word in both first-printing copies; w2 p276 *dubio* clean.
  E11 toward the construing printing (P171/P173 class). English "without doubt".
- **P177** (stint 20) 564B (0061 ⟦p16⟧⟦s1⟧) *convenientissimam consequentiam [0564B] consensumque mostrabunt* → *monstrabunt*: the
  plate prints *monstrabunt* (ours p287 at 600 dpi, the *n* clear; w2 p283 *monstrabunt*). A digitization fault, the P106
  *monstawbo* class. English "will show".
- **P178** (stint 22) 576D–577A (0068 ⟦p1⟧⟦s2⟧, the lemma) *oppositorum inest. [0577A] Quod consequitur contradictio* →
  *inest, [0577A] Quod*: the first printing sets a CLEAR comma after *inest* at the foot of col. 576 (ours p293 at 600 dpi; w3 p294
  the same), and p294 (ours) / p295 (w3) open col. 577 with capital *Quod*; w2 p289 is clipped at the mark (its p290 opens *Quod*,
  capital, indented). The TEI's stop has no first-printing plate behind it. The comma CONSTRUES, and better than the stop: *quod* is the
  relative of *aliquid oppositorum* ("something of the opposites which a contradiction follows"), as 7771's lemma prints it (0024
  ⟦p4⟧ *inest quod consequitur*) and as Boethius restates it (0068 ⟦s23⟧ *inest aliquid oppositorum talium quaecunque consequitur
  contradictio*). Base text = the first printing where legible and construing (C12/C13 ruling), so the patch moves the TEI to the
  comma, keeping the printed capital. Both sit inside ⟦s2⟧ already (mark-sentences did not split there): no re-stamp. English per
  the comma ("is in, [0577A] which a contradiction follows, it is not true", 7771's English). ⚑ **Question for the orchestrator**:
  this differs from 569D/570A (clear comma + capital, TEI stop kept, ruled) because there the stop was the construing reading and
  here the comma is; if the 569D ruling is meant to cover every comma + capital, P178 is withdrawn and the English gets a stop ("is in.
  What a contradiction follows is not true …").
- **P179** (stint 23) 586B (0071 ⟦p6⟧⟦s32⟧) *Sunt enim, ut ipse Aristoteles ait, in bis multae dubitationes* → *in his*: the plate
  prints *his* clearly (ours p298; w3 p299 and w2 p294 the same). Digitization fault. English "in these".
- **P180** (stint 23) 586C (0071 ⟦p7⟧⟦s2⟧, the lemma) *non esse album hominem, sed non; esse non album hominem* → *sed non, esse*:
  the plate sets a clear comma (ours p298 at 600 dpi; w3 p299 and w2 p294 the same; 7771's lemma *sed non, esse*). Digitization fault.
  English "but not, to be a not-white man".
- **P181** (stint 23) 590B (0072 ⟦s68⟧) *Habent enim, in quit, aliquas dubitationes* → *inquit*: the plate divides *in-|quit* at a
  line end (ours p300; w3 p301 and w2 p296 the same). The TEI kept the line-break division as two words. English "he says".
- **P182** (stint 23) 591D (0073 ⟦p2⟧⟦s1⟧) *in iis quae aliquid possibile esse pronuntiat* → *pronuntiant*: the plate prints
  *pronuntiant* (ours p301; w2 p297 the same). Digitization fault. English "in those which pronounce".
- **P183** (stint 23) 592D (0073 ⟦p4⟧⟦s13⟧) *ut et dictio et negatio idem essent simul de eodem praedicatae* → *idem essent, simul*:
  the first printing (ours p301 at 600 dpi) sets a low point after *essent* with lower case *simul* after it, and w2 p297 prints a comma;
  under the extended worn-mark rule (C13) the point is a worn comma. The TEI has no mark. English as with the comma ("would be the
  same and agree with each other", *simul de eodem praedicatae* set off as "predicated at once of the same").
- **P184** (stint 24) 597C (0075 ⟦p2⟧⟦s26⟧) *Hujus autem non necessariae duae rursus partes sunt; una quae a potestate* →
  *partes sunt: una quae*: the plate sets a clear colon (ours p304 at 300 dpi, enlarged; w3 p305 and w2 p300 *sunt :una* the same),
  as at the parallel 597C ⟦s25⟧ *esse docuimus : unam* (TEI colon). Digitization fault. English "two parts: one which".
- **P185** (stint 25) 607C (0080 ⟦p2⟧⟦s19⟧) *Si igitur impossibilitas non sequitur necessitarem* → *necessitatem*: the plate prints
  *necessitatem* clearly (ours p309 at 300 dpi, enlarged). A non-word in the TEI only: digitization fault. English "necessity".
- **P186** (stint 25) 610D (0081 ⟦s26⟧) *haec quoque cosentit necessario* → *consentit*: the plate prints *consentit* clearly
  (ours p310, enlarged). Digitization fault. English "consents".
- **P187** (stint 26) 612B (0082 ⟦p2⟧⟦s11⟧) *negatio possibilitatis quam ipsi volant* → *volunt*: the plate prints *volunt* clearly
  (ours p311). A non-word in the TEI only: digitization fault. English "want".
- **P188** (stint 26) 613B (0082 ⟦p2⟧⟦s29⟧) *distinctionem ac separationem disreget* → *disgreget*: the plate prints *disgreget* (ours
  p312; w3 p313 the same; w2 lacks 613/614). Digitization fault. English "disjoins".
- **P189** (stint 26) 614B (0083 ⟦p2⟧⟦s15⟧) *Medicinam namque mibi exercere* → *mihi*: the plate prints *mihi* (ours p312; w3 p313).
  Digitization fault. English "for me".
- **P190** (stint 26) 616A (0083 ⟦p2⟧⟦s42⟧) *tamen ne in nis quidem* → *in his*: the first printing sets *nis* (ours p313 and w3 p314
  alike, a non-word); w2 p308 prints *his*, which construes (*ne in his quidem*, "not even in these"). E11 toward the construing
  printing (P171/P176 class). English "not even in these".
- **P191** (stint 26) 616A (0083 ⟦p2⟧⟦s42⟧) *ne in nis quidem invenire potest* → *inveniri potest*: all three copies print *inveniri*
  (ours p313, w3 p314, w2 p308). Digitization fault. English "can it be found".
- **P192** (stint 26) 618C (0084 ⟦p2⟧⟦s45⟧–⟦s46⟧) *quoniam ambulabit. [⟦s46⟧] Non ergo* → *ambulabit: Non ergo*: the first printing
  sets a CLEAR colon (ours p314 and w3 p315, enlarged; w2 lacks 617/618) before the capital *Non*; the TEI has a stop. The colon
  construes (the example is followed by its gloss, "since he will walk: Not therefore what already acts …"), so under the P178
  ruling (a clear first-printing mark that construes is the base text) the patch moves the TEI to the colon, keeping the capital.
  The mark sits at the ⟦s45⟧/⟦s46⟧ boundary: the fold changes only the character before the ⟦s46⟧ stamp, no re-stamp. English per the
  colon. ⚑ If the orchestrator prefers not to put a colon at a stamped sentence boundary, withdraw P192 and change the English colon
  back to a stop; nothing else moves.
- **P193** (stint 27) 620A (0085 ⟦p2⟧⟦s7⟧) *sintque consquentiae hoc modo* → *consequentia*: the first printing sets the non-word
  *consquentiæ* (ours p315 at 600 dpi, a stray mark over the *n*; w3 p316 the same); w2 p309 resets the line and prints
  *consequentia* (600 dpi). E11 (first printing a non-word, w2 the word that construes: neuter plural "consequents", as the lemma's
  *horum consequentia* and 7771's "the consequents of these"). English "let the consequents be in this manner".
- **P194** (stint 27) 621C (0086 ⟦p1⟧⟦s1⟧, the lemma) *nullus homo justus est, en omnis homo justus est* → *an omnis*: the plate
  prints *an* clearly (ours p316; w3 p317; w2 lacks 621/622); 7771's lemma *an*. Digitization fault. English "or".
- **P195** (stint 27) 624B (0087 ⟦p2⟧⟦s26⟧) *qui contrarium vel privationem nonunt* → *ponunt*: the first printing's *no-|nunt*
  (or worn *po-*) at a line end is faint on ours (600 dpi) and on w3 p318; w2 p310 prints *po-|nunt* clearly. Not a clear reading in
  either first-printing copy (P111/P128 class); the TEI non-word yields to w2 (E11). English "those who posit".
- **P196** (stint 27) 626A (0089 ⟦p2⟧⟦s13⟧) *Ut autem hoc per vagatum luceat* → *pervagatum*: the first printing sets *per vagatum*
  as two words, clearly (ours p318, w3 p319); w2 p311 prints *pervagatum* as one word in a reset line (it also drops the comma after
  *luceat*). As divided the phrase does not construe (*per* with a substantival supine/participle "the wandered"); joined it does
  ("so that this may shine forth widespread"). A clear first-printing form that does not construe yields to the construing printing
  (181D / 569D class): E11, toward w2. English "widespread", no marker. ⚑ If the orchestrator prefers the 529B route (a `[cj:]` on the
  division) because w2's join may be mere tight setting, the form would be `[cj: *per vagatum*; read *pervagatum*, "widespread"]` in
  0089 ⟦p2⟧⟦s13⟧ and P196 is withdrawn.
- **P197** (stint 28) 629C (0090 ⟦p2⟧⟦s27⟧) *et apta éi propositioni* → *ei*: the plate prints plain *ei*, no accent, on all three
  copies (ours p320 at 600-dpi zoom; w3 p321; w2 p313). The acute is the digitization's. English "to that proposition".
- **P198** (stint 28) 632B (0091 ⟦p3⟧⟦s13⟧) *ut breviter explicem, talc est* → *tale*: the first printing sets *talc* in both copies
  (ours p321, w3 p322: a worn or wrong *e* that reads *c*), a non-word; w2 p314 prints *tale*. E11 toward w2 (C13 P37/P38: a clean
  first-printing non-word yields too). English "is such".
- **P199** (stint 28) 634D (0092 ⟦p12⟧⟦s14⟧) *lapidem nequidquam jacentem quod pe se bonum non est* → *per se*: the plate prints *per
  se* clearly on all three copies (ours p322; w3 p323; w2 p315). Digitization fault. English "through itself".
- **P200** (stint 29) 636B (0093 ⟦p2⟧⟦s4⟧) *vel universalitatis vel part cularitatis* → *particularitatis*: the first printing sets
  *part cularitatis* with an empty sort-width where the *i* should be, in both copies (ours p323 at 600 dpi, only a speck; w3 p324 the
  same); w2 p316 prints *particularitatis* whole. A non-word; E11 toward w2 (C13 P37/P38). English "of particularity".
- **P201** (stint 29) 640A (0094 ⟦p3⟧⟦s1⟧, the editor's note) *ne nostro defuisse videamur.* → no final stop: the first printing ends
  the note *videamur* with NO stop in both copies (ours p325, w3 p326, at 600 dpi), the rule following; w2 p317 (which also adds
  *officio*) prints *videamur.*. The TEI stop is the second printing's. The first printing is clear and construes (the note simply
  ends): base text binds (P178 logic). English ends without a stop.

## Stint 1 (chunks 0000–0002; 393A–398D; 2,298 Latin words)

Pages collated word by word at the plate: **p202 (393/394), p203 (395/396), p204 (397/398)**, every column, 300 dpi, with w3/w2 at
the three faults. Text = TEI except P83–P85. Chunk boundary: 0000–0002 = 2,298 words; the next boundary (0003, 2,683 words, one
printed paragraph) would make 4,981, so the stint stops at 398D. p205 (399/400) onward is owed to stint 2.

- **0001 ⟦s2⟧ 393A *Vegetius praetextatus*.** The plate prints *Vegetius prætextatus* (lower-case p). The translator of the
  *Analytics* via Themistius is Vettius Agorius Praetextatus. **Rendered "Vettius Praetextatus"** (C14 orchestrator ruling
  2026-12-22: names in established English form, as C13's *Herminius* → Herminus; applied by stint 2). The printed form is
  *Vegetius*: recorded here, no marker, no patch.
- **0001 ⟦s4⟧ 393A** *nos praetermissa dicemus*: "we shall say what was passed over" (no object to supply).
- **0001 ⟦s16⟧ 393C** *Quare quoniam flatus … ut … vox sit.* An anacoluthon as printed (a *quoniam* clause with no main clause);
  carried so ("Wherefore since our breath so holds itself, that … it is an utterance.").
- **0001 ⟦s18⟧ 393C** *neque enim hunc sermonem, id est λέξιν, dictionem dicemus … quod φάσιν dictionem interpretamur, λέξιν,
  locutionem*: Greek accusatives kept, "diction"/"locution" as the glossary.
- **0001 ⟦s19⟧** *Cujus locutionis partes*: "Whose parts of locution", the relative connection kept.
- **0001 ⟦s60⟧ 396B** *Principio arboribus varia est natura creandis*: "In the beginning, nature is various for trees to be produced"
  (the gerundive dative kept).
- **0001 ⟦s72⟧ 396D** *neque enim designare*: infinitive in the indirect speech after *addidit* (also plate); "for it does not
  designate".
- **0001 ⟦s75⟧ 396D–397A** *Cui/Cur*: P83 above; the English follows *Cur*.
- **0001 ⟦s81⟧–⟦s82⟧ 397C** *… sed pro intellectibus posuisse His Alexander multa alia addit*: **no stop printed** (ours p204, the
  line runs on; TEI the same). Punctuation as printed: the English runs on "…but for understandings To these Alexander adds…" with
  the capital as printed. (The 181D class is the reverse case; no worn mark is visible here.)
- **0001 ⟦s97⟧ 398C** *quae variae et mutabiliter*: *variae* as printed (not *varie*): "which, varied and mutably, share out".
  *considerator* (plate *considerat r*, worn): "the considerer".
- **0002 398D lemma** *et enun-|tiatio. et oratio.*: the first printing prints a point before lower-case *et*; the TEI prints a comma
  (w2's). Worn-mark rule (C13): a worn comma; TEI comma kept, crux only.
- **Negations:** every printed negative in 0001 carried (s2 *non facile*, *non vertendo*; s3 *non valui*; s10–12; s15 *nullius*;
  s20 *nihil* ×2; s28–29; s33–34; s36 *non caret*; s37; s43 *nunquam*; s47; s49 ×2; s54 *Nullo*; s67 *non simplici*; s68 *nihil
  nisi*; s70 *ac non*; s72 *neque*; s75–77; s79; s80 *non putat*; s81 *Non esse*; s82 ×4; s83; s84; s86 *nunquam … nisi*; s88; s89;
  s91 ×2; s95 *non ignorabit*; s97 *non sint*). None added.
- New markers: **no `[cj:]`, `[sic:]` or `[d:]`** in 0000–0002.

## Stint 2 (chunks 0003–0004; 398D–405A; 2,750 Latin words)

Pages collated word by word at the plate (300 dpi, 600 dpi at the sites named), every foot strip read: **p204 (the 398D text below
the lemma, to the column foot), p205 (399/400), p206 (401/402), p207 (403/404), p208 (405A: the line above the lemma and the
lemma)**. Corners read on each (399/400, 401/402, 403/404, 405/406). **Foot notes: none, any layer, pp. 205–208** (checked zero, as
stint 1). Text = TEI except P86 and the crux sites below. Lemma at 405A is an indented italic paragraph (as 398D). **Owed to stint 3:
p208 from 405A *Cum igitur prius praeposuisset* (0005) to the foot, col. 406 whole** (foot strip of p208 already viewed: no notes).

- **0003 ⟦s124⟧ 404D *apud omnes eaedem atque mutabiles sint*.** `[cj: *mutabiles*; read *immutabiles*, "immutable"]`
  (POLARITY, the in- prefix class of C13 243B / 247C). Printed in the first printing (ours p207, w3 p208) and w2 p204 alike.
  Boethius is giving the reason why things and conceptions are *naturaliter*, against names and letters, which *naturaliter fixas
  esse non dicit* in the next clause; "the same and mutable among all" contradicts both that clause and 403D ⟦s107⟧ (*quoniam apud
  omnes iidem sunt, esse naturaliter constitutos*). English "the same and mutable" + the bracket.
- **0003 ⟦s49⟧ 400C *quantitas; est sed*:** P86 (above). English "But every speech is a quantity; but when I say…".
- **0003 ⟦s48⟧ 400C *plus*:** the first printing reads *plns* (ours p205 at 600 dpi; w3 p206 the same: a turned or worn *u*); w2 p202
  is clipped after *pl*. TEI *plus*; E11, crux only, no patch (as C13 286D *itaqua*).
- **0003 ⟦s90⟧ 402D *Namque apud quod eaedem sunt litterae, et qui eisdem elementis utuntur, eisdem quoque nominibus eos … uti
  necesse est*.** *quod* in all three copies (ours p206, w3 p207; w2 p203 *quo* + a damaged *d*). The sense, and the run of *apud
  quos* in ⟦s91⟧–⟦s109⟧, wants *apud quos* "among those among whom". *quod* is a real word and the clause half-construes (a
  neuter relative "with that with which"), so no marker fired: rendered literally "For with that with which the letters are the
  same", crux only. **Question for the orchestrator:** does this take `[cj: *quod*; read *quos*]`? It is not the paraphrase-against-
  its-lemma class, and the reading is odd rather than reversed; left for the ruling or the blind read.
- **0003 ⟦s95⟧ 403B *neque enim si litterae sunt, mox aliquas ex his significatio vocis existit*:** *aliquas* in both printings (w2
  p204 the same). The accusative has no governor; taken as the partitive it plainly is (fem. pl. after *litterae*): "nor, if there
  are letters, does a signification of utterance straightway exist out of some of these". No marker; for the blind read.
- **0003 ⟦s102⟧ 403C *pertinet. Neque*:** the first printing shows no point after *pertinet* (ours p207 at 600 dpi: a wide space, the
  sort worn away), capital *Neque* after; w2 p204 *pertinet. Neque*. Worn-mark class: TEI stop kept, crux only. The sentence itself
  (*Et si intellectus et vox est, quod si vox fuerit ejus quoque sunt litterae, quae si ignorantur, nihil … pertinet*) is loosely
  built; rendered "And if there is understanding, there is also utterance; and if there should be an utterance, there are also its
  letters, which, if they are not known, it pertains nothing to the very nature of utterance" (*et … et* taken as "and … also").
- **0003 ⟦s107⟧ 403D *voces vero neque ad litteras, quoniam … permutantur, non esse naturaliter, sed positione*.** Both negatives
  printed (ours p207; w2 p204 the same); *neque ad litteras* has nothing to pair with (an *atque*/*et* is likely meant). Carried
  literally: "but that utterances, nor with respect to letters, since they are changed …, are not naturally, but by positing". The
  English does not flip the main claim (utterances are not natural); polarity-adjacent, for the blind read. No marker.
- **0003 ⟦s107⟧ / ⟦s109⟧ *apud quos iidem intellectus sunt, voces eaedem non sunt*:** printed twice, both printings: the strong form
  ("are not the same"), where the argument elsewhere says only "not necessarily" (⟦s92⟧, ⟦s94⟧ *non statim*). Carried as printed; no
  marker (consistent at both sites, so not a slip; Boethius's compression).
- **0003 ⟦s65⟧ 401B–C *non modis omnibus ea quae priora sunt, sub communi genere poni non posse*:** both negatives kept, scope
  "it is not in all ways that the things which are prior cannot be placed under a common genus".
- **0003 ⟦s67⟧ 401C *Et primo quidem nihil proprium dixit*:** subject Syrianus (the answer that follows is shared with Alexander,
  ⟦s73⟧ *ab Alexandri quoque sententia non discedit*): "he said nothing of his own" (*proprium* = own), not "nothing proper".
- **0003 ⟦s74⟧ 402A *tamen ad ipsam enuntiationem, id est veri falsique aequaliter sub enuntiatione, Aristoteles constituit*:** the
  clause has no expressed object for *constituit* (both printings). Carried as printed, the gap left: "…yet with respect to
  enunciation itself, that is, of the true and the false, equally under enunciation, Aristotle established."
- **0003 ⟦s19⟧ 399B *nec non adverbia*:** the affirming idiom, "and also" (7778 crux 10 / C13 precedent), not a cancelling pair.
- **0003 ⟦s85⟧ 402C–D *sed voces elementa, id est litterae*:** verbless (gapping of *sequitur*); English supplies the gapped verb
  "follow" as the Latin's ellipsis requires (no new sense).
- **0003 ⟦s3⟧, ⟦s45⟧, ⟦s106⟧:** cited single words in quotation marks ("to establish", "to define", "not", "man"); whole example
  propositions unquoted (Socrates walks, etc.), as §1.1.
- **Worn sorts, TEI right, no crux beyond this line:** 403C *Neque* (ours *Nequ·*), 404C *principaliter* (ours *pr ncipa iter*),
  405A lemma *eaedem* (ours *eæd.m*), 401D *orationem* (ours *oratio-|ñem*, a stray mark over *n*), 399B a mid-dot after *instituit*
  (speck). 401B *collocantur. Ita* = stop printed (TEI s59 holds both sentences under one marker; English mirrors).
- **0004 lemma (405A):** italic indented paragraph; differs from 7771's printing (logged in §0 running lists). "first marks", "of
  another business" kept from 7771's English.
- **Glossary rows added (7770 first columns):** *participium* "participle" (399B); *interjectio* "interjection" (399B); *praepositio*
  "preposition" (399B); *adverbium* "adverb" (399B); *pronomen* "pronoun" (399B, as §0); *gerundivus modus* "gerundive mood"
  (399B); *monoptota* "monoptotes" (399C); *flectere casibus* "to inflect by cases" (399B); *calumniari* "to cavil at" (399C);
  *tollere* "to do away with" (400B, C12 ruling), *destruere* "to destroy", *subruere* "to undermine" (400B); *habitus / privatio*
  "habit / privation" (400D); *collocutio* "conversation" (402C, new; *oratio collocutioque* "speech and conversation");
  *exsecutio* "execution" (401D, *propositionis et exsecutionis distributio* "arrangement of proposal and execution"); *distributio*
  "arrangement" (401D); *conversus; conversim; convertere* "converse; conversely; to convert" (401D, 402D, 403A); *consequentia*
  "consequence" (402C, of the ordered sequence res → intellectus → vox → litterae, glossary word kept); *formula* "little form"
  (404A, of the written letter); *graphium* "stylus" (404A); *atramentum* "ink"; *sensus* "sense" (404C, the senses as middle);
  *tacita cogitatio* "silent thinking" (404D); *orandi ordo* "order of speaking" (402B).
- **Negations:** every printed negative in 0003–0004 carried (s9, s14 *si non ambulante*, s16 ×2, s17 *nihil omnino nisi*, s19 *nec
  non* "and also" + *nulla*, s20 *non possunt* + *nihil*, s22 ×3 (*non proxime*, *non esse aequum*, *non de omni*), s23, s25 *non
  statim*, s26 ×2, s27, s28 *non solae*, s33 ×3 (*nulla ratione*, *non ut genus*, *non videtur inutile*), s34, s36, s37, s40, s45 ×3,
  s49, s53 *Nullas*, s55 ×2, s56, s58 ×3, s59 ×2, s63, s65 ×2, s67 *nihil*, s68, s70 ×3, s73, s74, s76 ×2 (*nihil vitii*, *nihil
  contrarii*), s88 *nihil*, s91 *nulla ratione*, s92, s94, s95 ×2, s96 ×3, s97 ×2, s98 *sine*, s99 *nulla*, s101 ×2, s102 *nihil*,
  s103 *Neque*, s104, s107 ×4, s109 ×2, s124 ×3; 0004 s2 *nec … nec*). None added. New markers: **1 `[cj:]`** (404D *mutabiles*);
  no `[sic:]`, no `[d:]`.


## Stint 3 (chunks 0005–0006; 405A–414D; 4,231 Latin words)

Pages collated word by word at the plate (300 dpi; 600 dpi at the Greek and the crux sites; w3/w2 at every difference), every foot
strip read: **p208 (405A from *Cum igitur prius praeposuisset*, below the lemma, to the foot; col. 406 whole), p209 (407/408), p210
(409/410), p211 (411/412), p212 (col. 413 whole; col. 414 to the end of the 414C–D lemma)**. Corners read on each (405/406, 407/408,
409/410, 411/412, 413/414). **Foot notes: none, any layer, pp. 208–212** (checked zero). Text = TEI except P87, P88 and the crux
sites below. 0005 is one printed paragraph (4,145 words), kept whole; the 414C–D lemma (0006) is an indented italic paragraph, as
398D and 405A. **Owed to stint 4: p212 col. 414D below the lemma, from *Quoniam nomen et verbum atque omnis oratio* (0007) to the
foot** (foot strip of p212 already viewed: no notes).

- **Greek re-reads owed by stint 1 (both done).** 406B **Ἦ**, at 600 dpi on ours p208, w3 p209, w2 p205: one combined sort, a
  circumflex with a breathing under it whose descender tapers downward and leftward from the bar (the smooth breathing's tail; a
  rough breathing would show its bulb at the foot); w3's foot is ink-filled, w2's H has lost its crossbar (ΙΙ). Read as Ἦ = TEI, no
  patch. 406A at 600 dpi on ours: *διηνέ-|χθησαντάτε* run together and *αἰσθηματα* with no accent on the η (the ι carries its
  breathing): stint 1's reading confirmed. Both carried verbatim (C1 Greek rule; no correcting toward Aristotle).
- **0005 ⟦s132⟧ 413D *hae minime partes orationis sunt*.** `[cj: *minime*; read *minimae*, "these are the least parts of speech"]`
  (POLARITY). Printed *minime* in the first printing (ours p212 at 600 dpi: a clear *e*, no ligature) and in w2 p209. As printed the
  name and the verb "are by no means parts of speech", which contradicts the same sentence (*partibus enim ad orationem usque
  pervenit*: Boethius is retracing Aristotle's order from the parts up to speech; affirmation and negation are next called *partes
  … enuntiationis*, enunciation a *pars* of speech), 0003 ⟦s16⟧ (*hae duae proprie partes orationis dicendae sint, nomen scilicet
  atque verbum*) and 0005 ⟦s42⟧ (*verbum et nomen principaliter orationis partes sunt*). *minimae* (the smallest parts, from which he rises
  to speech) is one ligature away. A printed negative that reverses its own clause: the tier polarity class (C13 rulings: the
  construe test does not govern it). English carries the printed negative ("these are by no means parts of speech") + the bracket.
  **Asked for an orchestrator ruling** (below), since the reversal is by *e*/*æ* rather than a dropped or doubled particle.
- **0005 ⟦s136⟧ 414B *et quemadmodum nec littera omnibus eaedem*.** *littera* in all three copies (ours p212 at 600 dpi and w3 p213,
  each with a wide gap after the word as if a sort had dropped; w2 p209 *littera* closed up). The singular does not agree with
  *eaedem*; Boethius is quoting the lemma (*litterae*). A real word, odd rather than reversed: crux only, no marker (C13 limit).
  English "neither is the letter the same for all".
- **0005 ⟦s82⟧ 410D *Et ea qua*:** P87 (above). English "And those things which are written".
- **0005 ⟦s49⟧ 408A *est. licet*:** P88 (above). English runs on with a comma.
- **Worn points, TEI = w2 comma kept, crux only (worn-mark rule):** 408C ⟦s56⟧ *intra vocem. recte* and *in voce. velut* (ours p209;
  w2 p206 commas); 412C ⟦s110⟧ *significativae sint. vel* (ours p211; w2 p208 comma); 414A ⟦s136⟧ *intellectus. demonstravit* (ours p212
  at 600 dpi; w2 p209 comma). 414A *in voce, et demonstrat* is a comma on ours at 600 dpi.
- **Press variants (w2 only; first printing = TEI, nothing to accuse):** 412C w2 p208 *quorum voces significativae. Quid enim* (no
  *sunt*; first printing and TEI *significativae sunt*); 414B w2 p209 *varias, ut et, est quemadmodum* (first printing *ut est, et
  quemadmodum*); 414A w2 p209 *significatica* (w2's typo; ours *significativa*).
- **0005 ⟦s58⟧ 408C–D:** the TEI marks one sentence over two printed ones (*… significationem. [0408D] Vox enim quae nihil designat …*);
  the English mirrors (one marker, the stop kept), as stint 2 at 401B. *gargulus* (the grammarians' non-significant "name") is a cited
  word: in quotation marks, carried as printed; its sense is the point (it signifies nothing).
- **0005 ⟦s65⟧–⟦s67⟧ 409B** *cur non ita dixerit. Sunt ergo ea quae sunt in voce intellectuum notae. Sed ita, earum quae sunt in anima
  passionum notae.* Three printed sentences for what is one thought ("why he did not say thus: … but thus: …"): points as printed,
  English "… why he did not say thus. Those things, then, which are in utterance are marks of understandings. But thus, of the
  passions which are in the soul marks."
- **0005 ⟦s13⟧ 405D** *putabant … arbitrantur*: the tense shift as printed ("thought … judge").
- **0005 ⟦s14⟧ 405D** *Platonis … species incorporeas aemulati dicentis, hoc ipsum homo et hoc ipsum equus*: Plato's "man itself /
  horse itself" rendered "this very man and this very horse" (the phrase as Boethius writes it; no Platonic English imported).
- **0005 ⟦s18⟧ 406A** *in opere de justitia*: "in the work on justice" (Aristotle's dialogue; Boethius describes it rather than titles
  it, so roman). The Latin rendering of the Greek is set in italic on the plate: kept italic.
- **0005 ⟦s29⟧ 406C–D** *ait enim an certe neque haec sunt imaginationes, sed non sine imaginationibus sunt*: Boethius's re-quotation of
  his own Latin (⟦s26⟧ *Certe neque … sed sine imaginationibus non sunt*), here with *an* and *non sine*: "or certainly these too are
  not imaginations, but they are not without imaginations". Both negatives carried each time.
- **0005 ⟦s39⟧ 407B** Porphyry's question quotes three phrases inside one sentence, no colons beyond the plate's: "why he said thus:
  Those things, then, which are in utterance, and not thus, utterances, then, are; and again why thus, and those things which are
  written, and did not say, and the letters".
- **0005 ⟦s54⟧ 408A–C**, one printed sentence of ~150 words (two *quoniam* clauses, the main verb *non dixit* at the end, then *namque*
  and *quod si*): kept as one sentence. *ut lacrymae, gemitus atque moeror* "as tears, groaning and grief" (the natural utterances);
  *ex canum latrantibus iracundia … blandimenta* "from dogs barking anger is shown, and … fawnings".
- **0005 ⟦s60⟧ 409A** *horum vero … aliquo modo sese habente*: a singular ablative absolute with no subject expressed (the *vox* of
  ⟦s56⟧ *vox certo modo se habens*): "holding itself in some manner", the gap left.
- **0005 ⟦s69⟧ 409C–D**, the account of how a passion becomes speech: *explicat … et effudit* (present beside perfect, both printings)
  "unfolds and has poured out"; *nitens ea quae primitus in mente fundata est passione* "resting on that passion which was first
  founded in the mind" (ablative with *niti*); the closing ablative absolutes (*progressa oratio, progrediente … significatione … se
  … adaequante*) carried as printed, *oratio* nominative after *sive* as the plate has it.
- **0005 ⟦s83⟧ 411A** *tam brevis ordo, tanquam necessaria orationis non est intercidenda partitio*: as printed, "so short an order, as
  if a necessary partition of speech, is not to be cut through".
- **0005 ⟦s86⟧ 411B** *quidquid … videtur adjungere, aequaliter non dubitatur errare*: the personal passive *dubitatur* with *errare*
  rendered impersonally ("it is not doubted that he errs equally"); the negative kept.
- **0005 ⟦s109⟧ 412C** *dicetur? ubi*: question mark then lower case, as printed.
- **0005 ⟦s119⟧ 413B** *id est animalis, rationalis, mortalis* "that is, of an animal, rational, mortal" (the commas kept).
- **0005 ⟦s120⟧** *magis … potius quam* (pleonasm): "rather … rather than", both kept.
- **0005 ⟦s124⟧ 413B** *At enim qui fieri potest*: Aspasius's objection; *qui* "how".
- **0005 ⟦s129⟧ 413C** *civile jus, aut civilis injuria* "civil right or civil wrong" (*jus* "right", C12 split; the pair *jus / injuria*
  wants it); *et si* "and if".
- **0005 ⟦s137⟧, ⟦s136⟧** *ut est,* "as it is," (introducing the quotation), comma kept.
- **0006 ⟦s5⟧–⟦s6⟧ (lemma)** *signum autem hujus est. Hircocervus enim …*: the stop after *est* kept ("but of this there is a sign. For
  goat-stag …"); *si non, esse, vel non esse, addatur* "if there is not, to be, or not to be, added" (every comma kept; the negative
  carried).
- **Cited words / lemma phrases:** single cited words in quotation marks ("utterances" ⟦s55⟧, "letters" ⟦s62⟧, "gargulus" ⟦s58⟧);
  Boethius's quotations of lemma phrases roman and unquoted, capitalised as printed (§1.1; the plate sets them roman).
- **Worn sorts, TEI right, no crux beyond this line:** 405C *Nihil* (ours *N hil*), 405D *omnem* (ours *Cnmem*), 405B *bujusmodi*
  (*hujusmodi*), 408D *non° vox* (a raised speck; no foot note on p209), 409B *ad ea* (*ad eá*), 412A *sententia* (*sente:tia*).
- **Glossary rows added (7770 first columns):** *interpositio; interponere* "interposition; to interpose" (405A); *momentum* "weight"
  (405C); *continentia* "contiguity" (405C, as 7769); *species (Platonis)* "species" (405D); *imaginatio* "imagination" (406A, = §0
  393C), Greek φαντασία carried; *complexio* "complexion" (406C, as 7769); *cogitatio* "thinking" (406D, as 404D *tacita cogitatio*);
  *perceptio* "perception" (406D); *lineatim* "in lines"; *substernere* "to lay beneath" (406D); *curtus* "curtailed" (407A);
  *denuntiare* "to announce" (407C); *praeesse* "to preside over" (407D); *subaudire* / *subintelligere* "to understand beneath";
  *subnectere* "to subjoin" (407D–408A); *nummus; aes; pretium* "coin; bronze; price" (408C); *cera; membrana; calamus; stylus*
  "wax; parchment; reed; stylus" (409A–B; *stylus* and 404A *graphium* both "stylus", never contrasted); *effingere* "to fashion";
  *impressio* "impression" (409D); *imago* "image" beside *similitudo* "likeness" (410A); *lectio* "reading" (411C, *duplex lectio*
  "a double reading"); *intercidere* "to cut through" (411A); *dissimulare* "to dissemble" (412D); *significantia* "significance"
  (413B, as 7771); *permolestus* "very troublesome"; *perfalsus* "utterly false" (413B–C); *civile jus; civilis injuria* "civil
  right; civil wrong" (413C); *cultura* (of God) "worship" (413D); *reputatio* "reckoning" (414C); *complecti* (by understanding)
  "to embrace" (409C, C13 ruling: "embraces" where it is grasping, not the joining of terms).
- **Negations:** every printed negative in 0005–0006 carried (s5 *nullus*, *non nescire*, *neque … nisi*; s10 *Nihil*; s11 *non tamen*;
  s17 *non putat, nec vero*; s18 *non esse*; s19 *non de sensibus*; s22 *non sensus*; s25 *ut non sint*; s26 *neque … non sunt*; s28
  *nihil neque … neque*; s29 *neque … non sine*; s30 *non est*, *non potest*; s36 *non curta*, *neque … neque*; s38 *nihil* ×2; s39
  *non sic*, *non dixerit*; s41 *nulla dubitatio*; s48 *nihil … omnino*; s49 *non est disjuncta*; s54 *non omnis* ×2, *nunquam*, *nec
  solum* ×2, *non natura*, *non dixit*, *neque omnis*, *non positione*, *nihil*; s55 *non voluit*; s57 *Non*; s58 *non solum* ×2,
  *nihil* ×2, *non putavit*, *nisi*, *nullius* ×2, *nec … quidem*; s59 *non* ×2; s60 *nihil aliud … nisi*, *non solum*; s62 *non
  dixit*; s64 *non potius*; s65 *non*; s68 *non sine*; s71 *non eodem*; s75 *nullatenus … nisi*; s76 *nihil differt*; s78, s80, s90,
  s96, s100, s136 *nec … nec* / *nec … sic nec*; s81 *non eaedem*; s82 *nec … nec*; s83 *nihil*, *non est*, *non fit*; s85 *non* ×2;
  s86 *non dubitatur*; s92 *nec … neque*, *non esse*; s96 *non* ×3; s98 *Neque*; s100 *non mutari*, *nec ulla*, *non possunt*; s101
  *nec ulla*; s102 *Nec*; s103 *non* ×2; s108 *non esse*; s113 *non debere*; s116 *Neque*, *non diceret*, *non eo*; s120 *non*; s121
  *non idcirco*; s125 *non*; s126 *Neque … unquam*, *non eodem*, *non dicitur*; s128 *Neque*; s129 *Neque*, *non eaedem*, *non natura*;
  s132 *minime*; s136 *non esse*, *non easdem*, *nec … nec*; s139 *nihil … nisi*; 0006 s4 *non additur*, s5 *Neque … adhuc*, s6
  *nondum*, *si non*, *non esse*). None added. New markers: **1 `[cj:]`** (413D *minime*); no `[sic:]`, no `[d:]`.
- **Question for the orchestrator:** does 413D *minime* → *minimae* stand as a polarity `[cj:]`? The printed adverb is a negative
  that reverses its own sentence and two earlier statements of the work, and the reading is one letter (e/æ) away; but the tier
  class was written for dropped/doubled/reversed particles and in-/im- prefixes. If it is ruled crux-only, the bracket comes out of
  0005 ⟦s132⟧ and the English stays "by no means".

## Stint 4 (chunks 0007–0008; 414D–422D; 3,369 Latin words)

Pages collated word by word at the plate (300 dpi; 600 dpi at the crux sites; w3/w2 at every difference), every foot strip read:
**p212 (414D below the 414C–D lemma, from *Quoniam nomen et verbum*, to the foot), p213 (415/416), p214 (417/418), p215 (419/420),
p216 (col. 421 whole; col. 422 to *hoc est ergo quod ait :*, 422D)**. Corners read on each (413/414, 415/416, 417/418, 419/420,
421/422). **Foot notes: none, any layer, pp. 212–216** (checked zero). Text = TEI except P89–P95 and the crux sites below. 0007 is
one printed paragraph (2,036 words), roman, kept whole; the 419C lemma (0008 ⟦p1⟧) is an italic paragraph with a hanging indent under
the centred head *DE NOMINE.* ("ON THE NAME.", 7771's English). **Owed to stint 5: p216 col. 422D from the lemma *At vero non
quemadmodum in simplicibus nominibus* (0009) to the foot** (foot strip of p216 already viewed: no notes).

- **0007 ⟦s42⟧ 417D *esse a Socrates ejunxi*.** `[sic: *Socrates ejunxi*]`. Printed thus in the first printing (ours p214 at 600
  dpi; w3 p215) AND the second (w2 p211 at 600 dpi): *ejunxi* is a non-word and *a Socrates* takes a nominative after *a*; the space
  has slipped one letter (*a Socrate sejunxi* "I have severed from Socrates", parallel to *Socratem … separavi* in the same
  sentence). Both printings carry it, so it is Migne's type, not ours; no printing construes, so no E11 patch. The whole broken run is
  carried (Pattern 10); the English renders the sense with Migne's type in the marker (Pattern 7 as amended 2026-09-05): "I have
  severed "to be" from Socrates [sic: *Socrates ejunxi*]".
- **0007 ⟦s13⟧ 415D *vol falsitate*:** P89 (above). **⟦s31⟧ 417A *tanquam ei*:** P90. **⟦s38⟧ 417B *divisionedeclarat*:** P91.
- **0007 ⟦s17⟧ 416A *in his*:** the first printing reads *in hie* (ours p213 at 600 dpi; w3 p214 *hie* or *hic*), which does not
  construe after *in*; w2 p210 and the TEI *his*. E11, TEI right, crux only, no patch (as C13 286D *itaqua*).
- **0007 ⟦s31⟧ *lego* … *ego lego*:** the point is Latin morphology (the one word *lego* carries its own subject, so it is already a
  composition, "I read" = *ego lego*); an English "I read" cannot show it, so the two cited Latin forms are kept in italics
  untranslated (as Greek is), no gloss added.
- **0007 ⟦s41⟧ 417C *quae secundum esse verbum vel substantiam constituat, vel res conjungat*:** the *vel … vel* pair is *vel
  substantiam constituat, vel res conjungat*, so *secundum esse verbum* is one phrase: "according to the verb "to be"" (the verb
  *est* of ⟦s39⟧–⟦s40⟧). Not a slip for *verum*; no marker. The blind read may check the construal.
- **0007 ⟦s41⟧** *et ad id quod esse Socrates dictus est, non, negatio apponitur* "and to that which Socrates was said to be, "not",
  the negation, is set beside" (the cited *non* in quotation marks; every printed comma kept). The long sentence runs on through
  three semicolons and ends *divisio vocatur* with the subject unexpressed: carried so ("it is called division").
- **0007 ⟦s51⟧ 418B *ut non videretur veritatis falsitatisque causa esse, eo quoniam nihil significaret*:** rendered literally, "so
  that it should not seem to be the cause of truth and falsity by this, that it signified nothing". The sense wanted is "so that the
  lack of truth and falsity should not seem to be caused by its signifying nothing" (the point of choosing a significant name); the
  Latin is compressed, not reversed (the *non* governs *videretur* and is carried). No marker; for the blind read.
- **0007 ⟦s54⟧ 418D *simpliciter est addimus*:** "we add "is" simply" (Boethius: when *esse* designates substance we add, as the
  lemma's qualifier, *simpliciter*; the cited *est* may be the object of *addimus* or the copula of an elided clause). Literal order
  kept; no marker.
- **0007 ⟦s57⟧ 418D *sed confinium tempus, temporum*:** printed thus in all three copies (ours p214, w3 p215, w2 p211). The stray
  *tempus* (perhaps carried from *tempus non est* just before) is a real word and the clause half-construes: rendered literally "but
  a border time, of times" (glossary *confinium temporum* "the border of times"). Odd, not reversed: crux only, no marker.
- **0007 ⟦s57⟧** *Esse aliquid duobus modis dicitur* "To be something is said in two ways" (*modus* non-modal: "way").
- **0007 ⟦s63⟧ / ⟦s64⟧** Boethius's two quotations of the lemma's *si non, esse, vel non esse, addatur*: ⟦s63⟧ *si non esse vel non
  esse, addatur* (one comma), ⟦s64⟧ *si non esse vel non esse addatur* (none). Rendered on the lemma's pattern (0006 ⟦s6⟧), every
  printed comma kept: "if there is not to be or not to be, added" / "if there is not to be or not to be added". Both negatives
  carried each time.
- **0007 ⟦s65⟧** *ad id quod primum proposuit … ad haec inquam quae promiserat diffinire revertitur*: the resumptive *ad haec inquam*
  kept ("to that which he first put forward, … to these, I say, which he had promised to define, he returns").
- **0007 ⟦s11⟧ 415C–D:** the TEI marks one sentence over two printed ones (*… quaedam vero minime. [0415D] Illud quoque an …*); the
  English mirrors (one marker, the stop kept), as stints 2 and 3.
- **0007 ⟦s17⟧ 416A–B** *ubi est igitur compositio … junguntur.* a question closed with a point on the plate (ours p213, TEI): no
  question mark supplied (Pattern 8).
- **0007 ⟦s26⟧** *et Socrates et Plato … nec Socrates nec Plato*: example conjunctions of names, unquoted; both *nec* carried.
- **0008 ⟦p2⟧⟦s2⟧ 419C–D *si ad propositum genus differentias colligamus … collectio illa*:** literal gathering of differences to a
  genus, not inference: "if we gather differences", "that gathering" (the §0 *colligere* row's literal-gathering clause; cf. 398B).
  So too 422A ⟦s39⟧ *nominibus colligatae* "bound together from names".
- **0008 ⟦s4⟧ 420A** *quae arteriae vocantur quia aliqua linguae impressione formatur*: *quia* as printed, "because it is formed"
  (a *quae*/*qua* is likely meant; it construes as printed): crux only.
- **0008 ⟦s8⟧ 420A–B** *quod nomen sicut vox a sonis aliis segregavit, ita quoque hae differentiae … dividant*: *vox* is the subject
  of *segregavit* (the genus "utterance" set the name apart from sounds): "so that, just as utterance segregated the name from other
  sounds, so also these differences might divide". *disgregavit* "severed" (kin to *segregare* "to segregate", kept distinct).
- **0008 ⟦s17⟧ 420D** *vigeret. nomina*: P93. ⟦s13⟧ *in a i quibusaffectibus*: P92. ⟦s40⟧ *nomini usque*, *partes .quoque*: P94, P95.
- **0008 ⟦s25⟧ 421B *Quem enim nunc vocamus Platonem, Aristoteles antea vocabatur*:** *Aristoteles* in all three copies (ours p216,
  w3 p217, w2 p213). The tradition gives Plato's first name as Aristocles; whether the slip is Boethius's, his manuscripts' or the
  printer's is not ours to say from one site. A real name, so Pattern 7: "was formerly called Aristotle" (names ruling). Crux only;
  it is not the polarity or paraphrase-against-lemma class. **Question for the orchestrator** (below) only if a `[cj:]` is wanted.
- **0008 ⟦s25⟧ 421B *Tirtamus*:** printed *Tirtamus* (all copies); Theophrastus's birth-name in established English form
  "Tyrtamus" (names ruling, as *Vegetius* → Vettius). *ante Aristotelem* "before Aristotle" kept ambiguous as printed.
- **0008 ⟦s23⟧ 421A–B** *si naturalia esse videntur, eaedem essent*: indicative *videntur* with the unreal *essent*, and feminine
  *eaedem* with neuter *nomina* (both as printed, all copies): "if they seem to be natural, would be the same".
- **0008 ⟦s26⟧ 421C** *Quid enim attinet … concurrerent.* a question closed with a point (plate, TEI): carried.
- **0008 ⟦s27⟧** *gladius, ensis, mucro*: three Latin words for "sword"; English cannot show three, so the cited words stay Latin in
  quotation marks (§1.1). Likewise *scindapsus*, *blitiri* (as printed here; 0001 prints *blictiri*), *suburbanum / urbanum*,
  *equiferus / ferus / equi / equiferum*, *hodie / cras* rendered "today" / "tomorrow" (their sense is the point).
- **0008 ⟦s19⟧** *non aliis nisi solis oculis* "with no others except the eyes alone" (both negatives carried).
- **0008 ⟦s45⟧** *equus ferus oratio* "the speech wild horse" (the lemma's example, unquoted as there).
- **Worn points, TEI comma kept, crux only (worn-mark rule):** 414D ⟦s3⟧ *Quoniam. inquit,* (ours p212); 419A ⟦s61⟧ *est
  hircocervus. fuit* (ours p215; w2 p212 comma); 419C lemma *significativa. separata* (ours p215; w2 comma); 421B ⟦s23⟧ *gentes. nec*
  (ours p216; w2 p213 comma); 421D ⟦s30⟧ *cum nomine. quod* (ours p216; w2 sets no mark; TEI comma); 422A ⟦s34⟧ *hodie. vel cras*
  (ours p216; w2 comma).
- **Press variants (w2 only; first printing = TEI):** 417D w2 *separavit* (first printing *separavi*, the construing first person,
  parallel to *ejunxi*); 420C w2 *non suct* (w2's typo).
- **Worn sorts, TEI right, no crux beyond this line:** 415A *nascitur* (ours *na·citur*), 416B *tantum* (*tantu n*), 417A
  *perfalsum* (*perfal·um*), 421B *placitum* (*pl·citum*), 420A *tantum* (*an tum*), 421C *naturalibus* (*na uralibus*), 422A
  *consignificatur* (*con ignificatur*), *modum* (*n odum*), 422B *orationis* (*o·atio·is*).
- **Glossary rows added (7770 first columns):** *habitudo* "habitude" (415D, as tier); *inspectio* "inspection" (415A); *cogitabilis*
  "thinkable" (415A); *versari* "to dwell" (414D, 415D, 416D); *sejungere* "to sever" (415B; also the conjectured *sejunxi* 417D);
  *collatio* "bringing together" (416B); *progressio* "progression" (416B); *enucleatius* "more distinctly" (416C); *particula*
  "particle" (417A, 422C); *praesentia* "presence" (418C); *immutabilitas* "immutability" (418C); *confinium* "border" (418D, §0);
  *indefinite* "indefinitely" (419A); *sonus* "sound" (419D); *percussio aeris* "striking of the air" (419D, §0 *percussio*);
  *guttur* "throat" (420A); *conflictatio* "collision" (420A); *animans* "living thing"; *inanimatus* "inanimate" (420A); *distribuere*
  "to distribute" (420A, as *distributio* "arrangement" 401D, the verb kept literal); *segregare* "to segregate" (420A, tier);
  *disgregare* "to sever" (420B); *discernere* "to discern" (420B); *gemitus; clamor* "groan; cry" (420C); *latratus* "barking" (420C);
  *blandimentum* "fawning" (420C, as stint 3 408D); *voluntas* "will" (421B); *nuncupare* "to name" (420D, tier); *appositus*
  (*nomina*) "applied" (421B); *consignificare* "to co-signify" (421D, §0); *designativus* "designative" (421D, tier); *vacare
  (tempore)* "to be void of (time)" (422B).
- **Negations:** every printed negative in 0007–0008 carried. 0007: s1 *sine dubio*; s3 *nulla*, *non esse* ×3, *non est* ×2
  (examples), *vel non est*; s8 *non subsistentis*; s9 *Nec*; s11 *minime*, *non generaliter*; s12 *non ex subjecto*, *non habet*,
  *nihil … nisi*; s13 *nullus*; s14 *nullus ne … quidem*; s16 *non … accidentaliter* ×2; s17 *nullus*, *nihil*, *nec ulla*; s18 *non
  omnis … neque*; s19 *nulla*; s20 *nulla*; s26 *nec … nec*; s27 *neque … neque*; s28 *non tamen*; s34 *Non*; s41 *non ea*, *non
  Socrates est*, *non est*, the cited *non*, *non esse*; s42 *non est* ×2; s43 *nullam*; s46 *neque … neque*, *nulla tamen*; s47
  *nulla*, *non designat*; s48 *Nisi*, *non esse*, *non sit*, *nihil*; s50 *non sit*, *non est*, *non … ulla … unquam*; s51 *Nec*,
  *non ponere*, *nihil* ×2, *non posset*, *non videretur*, *non solum* ×2, *si non habeant*, *non esse* ×2, *non posse*, *nisi*; s52
  *non substantiam*; s53 *non … dicimus*; s54 *nullam … nisi*; s57 *non est*; s58 *non simpliciter*; s63 *si non … non esse*; s64
  *nihil*, *nondum*, *si non … non esse*, *non esse*. 0008: lemma *nulla*, *nihil*; s3 *non voces*; s5 *nisi … non est*; s6 *non
  sunt*; s7 *nihil ulla*, *non potest*; s8 *nihil omnino*; s9 *nihil*; s10 *nullam*; s11 *non aliter … nisi*, *non significantibus*;
  s12 *nihil*; s13 *nondum*, *neque solum*, *non sunt*; s14 *nullus*; s15 *non tenerentur*, *non simpliciter*; s16 *nullum*, *neque
  unquam*; s19 *non aliis nisi*, *non mutantur*; s21 *Neque*, *nec*, *nisi*, *nihil*; s23 *nec ullam*; s24 *non naturaliter*; s25 *non
  naturalibus*; s28 *non naturaliter*; s29 *nondum*; s30 *neque … ullum*; s31 *nullius*, *non carent*; s33 *nemo*, *nullum*; s34
  *non*; s37 *non profertur*, *non dicimus*, *non significet*, *non sequatur*; s39 *non est*, *nulla*; s40 *non est*; s41 *nihil*;
  s42 *non simplex*, *non unam*; s43 *nihil* ×2; s45 *nihil*; s46 *nihil*. None added. New markers: **1 `[sic:]`** (417D *Socrates
  ejunxi*); no `[cj:]`, no `[d:]`.
- **Question for the orchestrator:** none binding. 421B *Aristoteles* (for Plato's Aristocles) is logged crux-only as a merely odd
  reading under the C13 limit; say if it should take `[cj:]`.

## Stint 5 (chunks 0009–0012; 422D–429C; 3,168 Latin words)

Pages collated word by word at the plate (300 dpi; 600 dpi at the crux sites; w3/w2 at every difference), every foot strip read:
**p216 (422D from the lemma *At vero non quemadmodum* to the foot), p217 (423/424), p218 (425/426), p219 (427/428), p220 (col. 429 to
the end of the 429C lemma *… quam sine compositis non est intelligere.*)**. Corners read on each (421/422, 423/424, 425/426, 427/428,
429/430). **Foot notes: none, any layer, pp. 216–220** (checked zero; p218 carries the signature *PATROL. LXIV. 14*). Text = TEI except
P96 and the crux sites below. Every lemma is an indented italic paragraph (422D, 424A, 426D under the centred head *DE VERBO.* "ON THE
VERB." (7771's English), 428D, 429C). **Owed to stint 6: p220 from 429C *Hoc in loco Porphyrius de Stoicorum dialectica* (0013) to the
foot, col. 430 whole** (foot strip of p220 already viewed: no notes).

- **0010 ⟦p1⟧⟦s5⟧ 424B lemma *vel fuit, et erit*:** P96 (above). English "or was, or will be".
- **0012 ⟦p1⟧⟦s5⟧ 429A lemma ends *illa vero quae circa sunt* with no stop** (plate p220 = TEI; 7771 prints a stop). Carried without a
  stop ("but those the things which are around"), Pattern 8.
- **0012 ⟦p2⟧⟦s6⟧ 429B–C *Et quod complectitur de futuro ac praeterito dixit … quod ait complectitur*:** Boethius comments on the word
  *complectitur* as his own rendering of τὰ δὲ τῶν πέριξ, but the lemma as printed here (and in 7771) reads *quae circa sunt*, not
  *complectitur*. Translated as printed, each in its place; the cited word as "embraces" in quotation marks (§1.1); the disagreement
  between lemma and comment is the printed text, not ours (all of p220 col. 429 runs continuous). Crux only, data for the print
  edition's Greek comparison.
- **0012 ⟦p2⟧⟦s4⟧–⟦s5⟧ 429B:** the objection *Sed forte aliquis hoc quoque in verbis esse finitis contendat … hippocentaurus currit* is
  raised and not answered before ⟦s6⟧ turns to *complectitur* (plate continuous, no gap or mark). As printed.
- **0012 ⟦p2⟧⟦s1⟧ *quoniam non solum de eo quod est, verum est, sed etiam de eo quod non est praedicari potest*:** *verum est* taken
  as "is it true" (the comma after it printed), not as the *non solum … verum* "but" (which the following *sed etiam* excludes):
  "since not only of that which is, is it true, but it can also be predicated of that which is not".
- **0012 ⟦p2⟧⟦s7⟧ *Ita enim se habet τὰ δὲ τῶν πέριξ.*:** no colon printed; "For thus it holds τὰ δὲ τῶν πέριξ." Greek at 300 dpi =
  TEI (stint 1's read).
- **0012 ⟦p3⟧⟦s2⟧ lemma *Constituit enim qui dicit, intellectum, et qui audit, quiescit*:** every printed comma kept in the Latin
  order: "For he establishes, who speaks, an understanding, and he who hears, rests".
- **0010 ⟦s23⟧ 425C *quoniam plura et in ea infinite significat*:** *in ea* (neuter plural) as printed: "since it signifies many
  things and, in them, infinitely". No marker.
- **0010 ⟦s24⟧, ⟦s31⟧ *Catonem*:** kept in Latin (7771 0004 convention): English cannot show the accusative; *Catonis, Catoni* "of Cato,
  to Cato". *rectum nomen / rectus (casus)* "upright" (7771 §-terms row *casus rectus* "the upright").
- **0010 ⟦s35⟧ 426A *Socratem poenitet*:** "It repents Socrates": the impersonal kept so that the oblique case (the point of the
  example) stays visible.
- **0010 ⟦s48⟧ 426C *ratio vero ejus est in aliis quidem eadem, hoc inquit.*:** stop printed after *inquit* (plate p218); the
  paraphrase follows as its own sentence ("he says this. The account …").
- **0010 ⟦s51⟧–⟦s52⟧ 426C *quod designavit per hoc quod ait. Nomen vero semper subaudiendum est, scilicet, facit verum falsumve*:**
  the lemma's words *nomen vero semper* followed by the supplement to be understood: "But the name always, it is to be understood
  beneath, namely, makes true or false". As printed; no colon supplied.
- **0010 ⟦s54⟧ the whole definition:** *nullius indigentis orationis perficiens intellectum* "completing the understanding of a speech
  wanting nothing" (the negative *nullius* carried in "nothing").
- **0010 ⟦s34⟧ 426A** *non dicimus quoniam cum nullo verbo obliqui casus junguntur ita, ut nihil indigentem perficiant orationem*: all
  four negatives kept, scope as printed ("we do not say it because the oblique cases are joined with no verb in such a way that they
  complete a speech wanting nothing").
- **0010 ⟦s7⟧ *nullum omnino quisquam tempus inveniat*:** "anyone would find no time at all" (the negative kept on *tempus*).
- **0010 ⟦s18⟧ *utrum nomen hoc non dicerent*:** "whether they should not call this a name" (the *non* kept on the verb).
- **0010, 0012 *Sylla*:** "Sulla" (names ruling, as 7771 0018). *hippocentaurus* "hippocentaur", *centaurus* "centaur".
- **0010 *non homo*:** "not-man", hyphenated as the infinite name (7771 convention); *non equus* "not-horse". *non currit, non laborat*
  (0012) "not runs, not labours" unhyphenated (7771 0005); the finite *homo non currit* "a man does not run" (a negation, not the cited
  infinite verb). The cited *non* (0010 ⟦s4⟧) and *est / non est* in the commentary in quotation marks ("is", "is not"); in the lemmata
  unquoted (7771's lemma English).
- **0011 ⟦s8⟧–⟦s9⟧ 427B *principaliter monstrat. Hoc verbum, sed cum ea ipsa*:** the stop is printed after *monstrat* (plate p219);
  ⟦s9⟧ opens on *Hoc verbum, sed …* as printed ("This verb, but with that very signification …").
- **0011 ⟦s19⟧ *nunc memoriter quemadmodum praedicatur ostendit*:** *memoriter* "from memory".
- **0011 ⟦s21⟧ *de subjecta sibi substantia praedicatur*:** *sibi* with *subjecta*: "is predicated of the substance subject to it".
- **0011 ⟦s22⟧–⟦s23⟧ 428B *Nam cum dico currit, id de homine; si ita contingit, praedico scilicet de subjecto … Unde verbum currit
  inflexum est, ergo …*:** punctuation and the clause *Unde verbum currit inflexum est* as printed (plate p219, w2 p216 the same):
  "For when I say runs, this of a man; if it so happens, I predicate, namely, of a subject … Whence the verb runs is inflected,
  therefore …". Loose, not reversed; no marker; for the blind read.
- **0011 ⟦s24⟧ *hoc dico esse de subjecto, quod est esse in subjecto*:** *hoc esse A quod B* ruling: "what is to be in a subject,
  this I say is to be of a subject".
- **0011 ⟦s25⟧ *quod in subjecto, ad solam particularitatem*:** gapped verb supplied as the ellipsis requires ("what he says, in a
  subject, to particularity alone"), as stint 2 at 402C–D.
- **0011 ⟦s32⟧ 428D *Hoc dicit accidentium quidem vim verba significant*:** no mark printed after *dicit* (plate p219); the English
  "He says this, that verbs signify …" adds the comma and "that" which English needs to hold a direct statement after "says this" (no
  sense supplied). Logged so the blind read can judge it.
- **0011 ⟦s2⟧ lemma** *ut cursus quidem nomen est; currit autem verbum*: the semicolon kept; *cursus* "running" (noun), *currit*
  "runs", *moveor / movetur* "I am moved / is moved", *curro* "I run".
- **0009 ⟦s7⟧ 423A *Age enim quis … confirmet, … tam diversa varietas.*:** a question closed with a point (plate, TEI): carried.
- **0009 ⟦s9⟧ 423A–B *Alioqui habent hoc … ut hinnitus equi consueti equi inquisitionem, latratus canum latrantium iracundiam
  monstrat*:** *Alioqui* "Otherwise"; *monstrat* serves both members: "as the neighing of a horse shows the seeking of an accustomed
  horse, the barking of dogs the anger of barking dogs".
- **0009 ⟦s11⟧ *scindapsus*, *hereceddyn*:** cited nonsense names in quotation marks, then unquoted in the example *vel homo
  scindapsus, vel lapis hereceddyn* "so that either a man be called scindapsus, or a stone hereceddyn" (as printed in all copies).
- **0009 ⟦s14⟧ *earum quae inscribuntur vel minime*:** "of those which are inscribed or not at all" (*minime* carried).
- **0009 ⟦s19⟧ *branciis*:** printed thus (all copies), the late spelling of *branchiis*: "gills". A real form; no marker.
- **0009 ⟦s1⟧ *nec imaginationem aliquam*:** "has not even any imagination" (*nec* = *ne … quidem*).
- **Worn mark, TEI comma kept, crux only (worn-mark rule as extended):** 427C ⟦s11⟧ *designare. propter* (ours p219 at 600 dpi, lower
  case after; w2 p216 comma).
- **Worn sorts, TEI right, no crux beyond this line:** 422D lemma *nomen nullum* (ours *n·m·n nu l m*), 424B lemma *vel erit* (the
  *v*, P96), 429C lemma *verba* (ours *verbu*), 423C *ponentis* (*p·nentis*), 424B *separavit* (*separa·it*).
- **Glossary rows added (7770 first columns):** *illitteratus (sonus)* "unlettered (sound)" (422D, as 7771); *fieri nota* "to become a
  mark" (422D); *hinnitus; latratus; fremitus; mugitus* "neighing; barking; roaring; lowing" (423A–424A); *sonitus* "sounding";
  *concrepare* "to clatter" (423D); *branchiae* (*branciae*) "gills" (423D); *nomen infinitum; verbum infinitum* "infinite name;
  infinite verb" (424A, 429A, §0); *casus nominis; casus verbi* "case of the name; case of the verb" (424A, 429A); *obliquus casus*
  "oblique case" (425C); *rectus (casus); rectum nomen* "upright; upright name" (425C, 7771); *nominativus; genitivus; dativus*
  "nominative; genitive; dative" (426B); *inflexio* "inflection" (426B, 7771); *appellativum (nomen); proprium (nomen)* "appellative;
  proper" (424C); *definite; infinite* "definitely; infinitely" (424C, 425C); *circumscriptus; circumscriptio* "circumscribed;
  circumscription" (425A–C); *discrepantia; discrepare* "disagreement; to disagree" (424B, 425C); *adjectio* "addition" (424B, 423A);
  *consignificatio* "co-signification" (427A, 7771); *cursus; currere* "running; to run"; *motus; moveri* "motion; to be moved" (428C);
  *universalitas; particularitas* "universality; particularity" (428C); *reticere* "to keep silent about" (427A); *Latinitas* "Latinity"
  (429C); *luculentius* "more brightly" (429C); *memoriter* "from memory" (428A).
- **Negations:** every printed negative in 0009–0012 carried. 0009: lemma *non quemadmodum*, *nullo modo*, *nihil*, *nomen nullum*,
  *nullus*; s1 *nec*; s3 *nihil*; s4 *nulla*; s5 *nulla*; s8 *Nec*, *nulla*, *non naturaliter*; s10 *nullis*; s11 *nihil* ×3; s12
  *nihil*, *nunquam*, *non fieret*, *non dicuntur*; s13 *non possunt*; s14 *minime*, *nihil*; s17 *Nihil*, *non*; s18 *omnino non
  habent*; s19 *non voce*, *nihil*; s20 *non quod*, *nullum*, *non velut*; s21 *non hoc*, *nihil* ×2. 0010: lemma *Non homo*, *non
  est*, *nec*, *neque … neque*, *quod non est*, *non sunt*, *neque … neque*, *non est*, *nondum*; s2 *non homo, non equus*, *non est*;
  s4 *non homo*, *non*, *neque … neque*; s5 *neque … aut*; s6 *nullum*, *non homo*, *non est*; s7 *nec*, *nullum omnino*; s8 *nec*; s9
  *non homo*, *non sit*, *nec*; s10 *non homo*, *neque … neque*, *non est*, *non dicitur*; s13 *non homo*, *non est*; s14 *non fuerit*,
  *non est*; s15 *non est*, *non homo*, *non permanet*; s16 *non homo*; s17 *non homo*, *non similiter*, *non est*, *nihil*; s18 *non
  dicerent*; s19 *nihil*, *non homo*, *non designaret*; s20 *non eodem*, *non simpliciter*; s21 *non dicitur*; s22 *nihil*, *non
  diceretur*; s23 *nec*, *non homo*, *non novit*, *nullus*, *non homo*, *non simpliciter*, *nulla*; s24 *non solum*, *non possint*,
  *non possunt*; s25 *non est*; s27 *non est*; s28 *non est*; s29 *non est*, *nulla ratione*; s31 *nondum*, *non dicitur*; s32 *non
  est*, *non perficiunt*; s34 *non facere*, *non dicimus*, *nullo*, *nihil*; s35 *non cum omni*, *non est*, *nulla ratione*; s36 *non
  sunt*; s37 *non vocantur*; s39 *non aliquid*; s43 *nisi*, *non potest*; s47 *non est*; s50 *neque … neque*; s51 *sine ulla*; s53
  *non est*, *neque … neque*; s54 *nihil*, *nullius*. 0011: lemma *nihil*; s2 *nulla*; s6 *non*; s9 *non ait*; s10 *Neque*; s11
  *nihil omnino*, *nihil*; s12 *nullo modo*, *nihil* ×2; s13 *nihil aliud nisi*; s14 *non ita*, *non inesse*; s15 *non potest*,
  *neque*; s17 *non*; s24 *ne*; s29 *non habet*; s33 *non dicitur*. 0012: lemma *Non currit*, *non laborat*, *non dico*, *non est
  positum*, *quod non est*, *non est verbum*; ⟦p2⟧ s1 *non homo*, *non est*, *non essent*, *nihil*, *non homo*, *non sunt*, *non currit*,
  *non laborat*, *non solum*, *non est*; s2 *non currit* ×2, *non laborat*; s3 *non currit* ×2, *non est*, *nihil*; s5 *non est*;
  ⟦p3⟧ s2 *nondum*, *neque*, *non esse*, *non est*, *nec*; s3 *nihil*, *non est*. None added. New markers: **none** (no `[cj:]`,
  `[sic:]` or `[d:]`).
- **Question for the orchestrator:** none binding. (Information only: 7771's English renders its lemma's printed *fit infinitum
  verbum* as "let it be an infinite verb"; ours follows *fit*, "it becomes".)

## Stint 6 (chunks 0013–0015; 429C–440D; 4,847 Latin words)

Pages collated word by word at the plate (300 dpi; 600 dpi at 430D; w3/w2 at every difference), every foot strip read: **p220 (429C
from *Hoc in loco Porphyrius* to the foot; col. 430 whole), p221 (431/432), p222 (433/434), p223 (435/436), p224 (437/438), p225 (col.
439 whole; col. 440 to *nihil extra significat.*, 440D)**. Corners read on each (429/430 … 439/440). **Foot notes: none, any layer,
pp. 220–225** (checked zero). Text = TEI everywhere (no pending patch from this stint; P-numbers stay at P96). **Owed to stint 7: p225
col. 440D from the lemma *Est autem oratio omnis quidem significativa* (0016) to the foot** (foot strip of p225 already viewed: no
notes).

- **The Book I / Book II transition (p222, cols. 433/434), as the plate sets it.** Book I ends at the top of BOTH columns: col. 433
  (433A–B, *… significare potest,*) runs on to the top of col. 434 (434A–B, *sine compositis vero … Secundo vero volumine de oratione
  est considerandum.*), the last line short. Then a full-width rule and the full-width head **LIBER SECUNDUS.** Below it the left column
  resumes as col. 433 (gutter C, D), the prooemium *In quantum labor humanum genus excolit* opening with an indented first line, and
  the right column resumes as col. 434 (434B–C). **No separate prooemium head, no dedication**: the prooemium is one printed paragraph
  that runs straight on, without a break, from Boethius's programme (*Ego omne Aristotelis opus … in Latinam redigam formam. His
  peractis … quos nulla coquit invidia.*) into *Sed nunc ad proposita revertamur. Aristoteles namque inchoans librum …* and ends *ait
  enim :* (colon) in 434C; then the centred head **DE ORATIONE.** and the lemma (one italic indented paragraph). The TEI = the plate:
  0013 ends 434B (*Secundo vero volumine …*), 0014 holds the head, the bare anchor paragraph ⟦p1⟧ `[0433]` (the TEI's column restart
  below the head), the prooemium paragraph ⟦p2⟧ from `[0433B]` (no space before *In*, kept), the head and the lemma. English
  mirrors it exactly: `## BOOK TWO.` (7771 0017 / 7769 0013 "BOOK TWO."), the bare ⟦p1⟧ ⟦s1⟧ `[0433]`, ⟦p2⟧ `[0433B]To the degree that
  …`, `## ON SPEECH.` (7771 0007's English), the italic lemma. The descent 434B → 433 is the plate's two-column reading order at the
  full-width head (stint 1's verdict confirmed on the page). Translated as printed, no commentary of ours.
- **0014 ⟦s4⟧–⟦s6⟧ the programme, construal notes.** ⟦s4⟧ *haec fixa sententia est, ut quanquam fuerint praeclara ingenia …, non tamen
  … disciplinarum gradus ediderunt* is printed as one sentence and the *ut* clause reports the predecessors' failure (it is not the
  resolve itself; the resolve is ⟦s5⟧ *Ego … perscribam*): rendered so, "this sentence is fixed, that although there have been
  illustrious talents …, yet they did not put forth a certain order …"; *sententia* "sentence" as everywhere in this work.
  ⟦s5⟧ *in Romanum stylum vertens* "turning … into the Roman style" (*stylus* by sense: stint 3's row "stylus" is the writing instrument;
  here the manner of writing); *eorum omnium commenta* "the commentaries on them all"; *ordinatum* "set in order"; *commentationis*
  "of commentation". ⟦s6⟧ *non equidem contempserim Aristotelis Platonisque sententias, in unam quodammodo revocare concordiam* (the
  comma printed after *sententias*) "I would not indeed disdain the sentences of Aristotle and Plato, to call them back, in a certain
  manner, into one concord"; *et in his eos non ut plerique dissentire in omnibus … demonstrem* "and would show that in these they, not
  as most suppose, disagree in all things": the verb of *ut plerique* is gapped and "suppose" is supplied as the ellipsis requires (as
  stint 2 at 402C–D); the *non* is carried on the disagreeing ("not … disagree in all things, but … agree"). *nec non etiam laude*
  "and also with praise" (the affirming idiom). *quos nulla coquit invidia* "whom no envy consumes" (*coquere* in its figurative
  sense, "to vex, consume"). ⟦s1⟧ *animi uber* "the fertility of the mind" (*uber*, the noun, "teat, fertility"); *feralibus
  seminariis* "with deadly seed-beds", the printed comma before *animi* kept.
- **0013 ⟦s18⟧ 430D *et qui audit quiescit Vel certe*.** No stop in the first printing (ours p220 at 600 dpi: a clean line end; w3
  p221 the same); w2 p217 *quiescit.*; the TEI has the stop. The first printing runs two sentences together with a capital and does not
  construe as one: the 181D/239D class (C13 ruling), TEI stop kept, crux only, no patch. English "and he who hears rests."
- **0013 ⟦s22⟧–⟦s23⟧ 431A–B *constituit enim quod dicit intellectum, et quod audit quiescit … neque quod audit quiescit*.** *quod*
  (neuter) for the lemma's *qui*, three times, printed so in both printings (ours p221, w2 p218), between *Nam neque qui dicit*. A real
  word that construes ("that which speaks … that which hears"), odd rather than reversed: crux only (C13 limit). English "that which
  speaks … that which hears".
- **0013 ⟦s13⟧, ⟦s25⟧ *coeperit* (×3, 430B, 431B, 431C).** The plate prints *cœperit* each time; *coepi* "begin" takes no such object
  (*cum significationem coeperit*, *cum significativam vocem coeperit animo*, *hujuscemodi vocem coeperit*), and the sense is *ceperit*
  (*capere*, "take in"). Read as the late spelling (*oe* for *e*), as stint 5's *branciis* for *branchiis*: "has taken in". No marker;
  for the blind read.
- **0013 ⟦s14⟧ *(Non est enim quo progrediatur intelligentia) ipsoque*:** the parenthesis and the lower case after it as printed; "(For
  there is not anywhere for intelligence to progress) and with the name itself terminated". *sed hoc verbo nominique commune est, sed si
  verbum solum dicatur* "but this is common to verb and name, but if the verb is said alone" (two *sed* as printed).
- **0013 ⟦s11⟧ *Omne nomen auditum, quoniam … , in ipsa progressione … audientis quoque animus progreditur*:** the opening nominative
  hangs (anacoluthon, as printed); carried. *imperterritus* (cited) in quotation marks, its syllables *im*, *per*, *ter* in italics as
  the plate sets them.
- **0013 ⟦s19⟧ *nec rursus cum dico sapit, illum ipsum quod sapit in altero esse*:** an accusative and infinitive with no governing verb
  (the *significat* of the preceding clause is understood); carried without supply: "nor again, when I say "is wise", that that very one
  which is wise is in another". *sapit* "is wise" (cited, in quotation marks).
- **0013 ⟦s20⟧–⟦s21⟧, ⟦s25⟧, ⟦s32⟧ *niti* "to lean on"**, kept apart from *quiescere* "to rest", *conquiescere* "to come to rest",
  *consistere* "to come to a stand" (this passage sets all four side by side; stint 3's 409C "resting on" for *nitens* is a different
  context). ⟦s25⟧ *ejus intelligentia nititur* has no object: "his intelligence leans upon it".
- **0013 ⟦s23⟧ *quid Socrates, facitne aliquid an patitur? et nondum*:** punctuation as printed (no colon supplied; lower case after the
  question mark): "asks what Socrates, does he do something or does he suffer? and the understanding …".
- **0013 ⟦s25⟧ *animal rationale mortale*:** "animal rational mortal" in the printed order (the definition heard, not an English phrase).
  ⟦s25⟧ marks two printed sentences (*… mortale. [0431C] Si quis vero …*); the English mirrors (one marker, the stop kept), as earlier
  stints.
- **0013 ⟦s35⟧ *tale quiddam est esse, quod verbum est, vel non esse, quod infinitum verbum est, indicat, non est signum rei*:** the
  intrusive *indicat* is printed (all copies); carried, no colon supplied: "is some such thing, to be, which is a verb, or not to be,
  which is an infinite verb, he indicates, is not a sign of a thing". No marker.
- **0013 ⟦s39⟧** the long reconstrual of *rei esse vel non esse*: Boethius takes it first as "of the thing, its to be or not to be",
  then as *rem ipsam significare esse vel non esse*, then glosses *esse vel non esse* by the genitives *subsistendi … vel non
  subsistendi*. Rendered in the printed order with the infinitives as nouns ("of to be or not to be subsisting, namely, or not
  subsisting"), *illud … illud* "the one … the other".
- **0013 ⟦s40⟧** a verbless sentence as printed (*Sed quod addidit, Nec si … dixeris, vel si ita dicamus, Nec si … dixeris.*): carried.
  *ens* "being" (Boethius's alternative Latin for the lemma's *est*, and Alexander's *est vel ens aequivocum*, ⟦s41⟧).
- **0013 ⟦s44⟧ *dicere videtur ipsum ens vel est … per se nihil designat*:** indicative after *dicere videtur*, no "that" and no colon
  supplied: "he seems to say being itself or is, whence to be is derived, designates nothing through itself".
- **0013 ⟦s48⟧ *quod si propositionem aliquam copulationemque promittit*:** *quod si* "but if", as everywhere; *et quod secutus est
  planum fecit* "and what he followed with, he made plain" (Aristotle the subject of both verbs).
- **0013 ⟦s49⟧ *sed eam ipsam compositionem, quam designat cum fuerit conjunctum, ea quae componuntur, significare potest*:** the
  printed commas set *ea quae componuntur* in apposition; rendered with them ("that very composition, which it designates when it has been
  joined, the things which are composed, it can signify"). Loose, not reversed.
- **0013 ⟦s50⟧ *ipsum quidem nihil est non, quoniam nihil significet, sed quoniam*:** the plate prints the comma AFTER *non* (p222, all
  copies). The sense is "it is nothing, not because it signifies nothing, but because …"; the English keeps the printed mark: "it itself
  indeed is nothing not, since it signifies nothing, but since it demonstrates nothing true or false" (Pattern 8: unreadable-looking,
  rendered as printed, logged here). Every *non*/*nihil* carried.
- **0013 ⟦s52⟧ *aliquid ex eo verum vel falsum poterit invenire*:** no subject printed; "will one be able to find".
- **0015 ⟦s13⟧ 435C *dictionem simplicis nominis aut verbi nucupationem ponens*.** `[sic: *nucupationem*]`. Printed thus in the first
  printing (ours p223, w3 p224) AND the second (w2 p220): a non-word (*nuncupationem*, the *n* dropped), Migne's type in both
  printings, so no E11 patch. English renders the sense, Migne's type in the marker (Pattern 7 as amended): "positing diction as the
  naming [sic: *nucupationem*] of a simple name or verb". The marker swallows no verb, negation or conjunction (7a⁗).
- **Worn points, TEI comma kept, crux only (worn-mark rule as extended):** 433C 0014 ⟦s5⟧ *stylum vertens. eorum* (ours p222, lower case
  after; w2 p219 comma); 434D 0015 ⟦s1⟧ *constent. non tantum* (ours p222; w2 p219 comma).
- **0015 ⟦s1⟧ *non tantum quae integrum colligant intellectum*:** *colligere* here is not inference (nothing is concluded): the gathering
  of a whole understanding, "which gather an entire understanding" (the §0 row's literal-gathering clause; cf. stint 4, 419C–D).
- **0015 ⟦s3⟧, ⟦s4⟧ *equus ferus*:** "wild horse" (stint 4's rendering of the speech; *equiferus*, *ferus* stay Latin in quotation marks).
  *Docet autem illa quoque res …, quod ait* "And that thing too teaches …, that which he says".
- **0015 ⟦s10⟧ *Aio te Aeacida Romanos vincere posse*** (Ennius, the ambiguous oracle): both accusatives kept so the ambiguity the example
  turns on survives: "I say thee, Aeacides, the Romans to be able to conquer". Boethius's point (*ex orationibus non ex affirmationibus
  componitur*) is about its composition, not its sense.
- **0015 ⟦s16⟧ *Omnem … diffinitionem vel contractiorem esse … vel excedere non oportet*:** scope kept: "Every definition … ought not
  either to be more contracted than the species defined, or to exceed it".
- **0015 ⟦s22⟧–⟦s24⟧ the Virgil line** *Desine meque tuis incendere teque querelis*: rendered whole in ⟦s22⟧ ("Cease to inflame both me
  and thyself with thy complaints"); ⟦s24⟧ prints it again divided by a comma into the two parts Alexander names (*Desine meque tuis
  incendere, teque querelis, alia*), and the English divides it the same way, which exposes the hyperbaton: "Cease to inflame me with
  thy, and thyself with complaints, the other". ⟦s23⟧ *Est ergo hujus orationis pars una.* stands as its own printed sentence. ⟦s22⟧
  *nec si quaedam orationes in partibus continent* has no object (sc. *orationes*): the gap left, "contain in their parts".
- **0015 ⟦s28⟧ *Hujusmodi enim orationes cum sint ejus partes ex orationibus junctae, non tamen …*:** the plural subject and singular
  *ejus* as printed: "For speeches of this sort, although its parts are joined from speeches, yet the whole body of the speech itself is
  not effected from affirmations."
- **0015 ⟦s30⟧ *ut nomen aut verbum cum inveniri possit, ut ita extra significent …*:** *cum* "since"; as printed.
- **0015 ⟦s32⟧ *illas orationes in diffinitione reliquisset*:** the sense wanted is exclusion (⟦s31⟧ *non circumscripsisset*);
  *relinquere in* is rendered literally "would have left behind in the definition", which carries it. Not a printed negative; no marker.
- **0015 ⟦s33⟧ *non omnino ut affirmationes*:** *non omnino* by sense (C13 ruling): "not altogether as affirmations", i.e. not universally
  (⟦s29⟧ *non tamen semper, ut affirmatio*; ⟦s57⟧ *non tamen semper ut affirmationes*). Logged for the blind read's *non omnino* sweep.
- **0015 ⟦s45⟧ *quas enuntiationis nuncupari posterius est dicendum*:** the bare genitive (sc. *nomine*, from *dictionis nomine nuncupantur*
  in the same sentence): "which it must be said later are named by the name of enunciation" ("by the name" supplied from the parallel).
  *et cum dico Socrates et Plato*, *ut est equiferus et homo*: the printed examples, "and when I say Socrates and Plato", "as is equiferus
  and man".
- **0015 ⟦s54⟧ *in lycaeo*** (lower case on the plate): "in the Lyceum" (names ruling). *Socrates in lycaeo* is called *composita ex
  verbis nominibusque* though it has no verb: as printed.
- **0015 ⟦s60⟧ *cur hanc quaestionem in Aristotelem jaciat, ratione relinquitur*:** "why he should cast this question at Aristotle is
  forsaken by reason" (ablative without *a*; i.e. there is no reason for it).
- **0015 ⟦s62⟧ *Nam cum dicit Plato in Academia disputans, haec quoniam perfecta non est, partes, inquit, non habet*:** *Plato in
  Academia disputans* is the example (an imperfect speech), not the subject of *dicit*: "For when he says, Plato disputing in the
  Academy, this, since it is not perfect, does not, he says, have parts". *ipsius enim partes esse verba et nomina* continues the
  indirect speech: "for that its parts are verbs and names".
- **0015 ⟦s66⟧ *prioris effecti compositique partes sunt, nulla ratio est imperfectae rei partes dici non posse*:** both negatives kept,
  *partes* as predicate: "there is no reason that they cannot be called parts of an imperfect thing". *prioris effecti* "of the prior
  thing effected" as printed.
- **0015 ⟦s67⟧ *Neque enim dicitur totius compositi partes esse, quae sint imperfecti*:** literal, "For neither is it said that those which
  are of the imperfect are parts of the whole composite": it agrees with the example that follows (the syllables of *mezen* are parts of
  *mezen*, not of *Mezentius*). Polarity-adjacent; no marker; for the blind read. *vel si unam rursus duasque ponam, ut sunt mezen* "or if
  again I put one and two, as are mezen": *ponam* as printed (the sense is removal, *demam*/*deponam*); crux only.
- **0015 ⟦s71⟧–⟦s72⟧ 439A *ut cum est oratio. Plato disputat, dictiones quidem sunt*:** the stop between *oratio* and its example is
  printed in both printings (ours p225; w2 p222 *oratio.Plato*); carried: "as when the speech is. ⟦s72⟧ Plato disputes, they are indeed
  dictions". ⟦s73⟧ *Si Plato disputat verum dicit* (no comma) as printed.
- **0015 ⟦s80⟧, ⟦s83⟧ *tollere* "to take / take up"** where a syllable is physically lifted from one word and set beside another (*ex eo
  quod est homo tollat unam syllabam, eamque … aptet*; *si quis velut partem tollat, id quod est rex, apponatque ei quod est sorex*):
  the glossary's "do away with" (C12 ruling) would assert destruction where Boethius describes transfer, so the literal sense is
  rendered here; "do away with" stands at every other site (⟦s21⟧ *interempta … interimitur* "done away with", tier row for
  *interimere*). ⟦s80⟧ *dicatque homo*: the printed example is the bare *homo* (the syllable added is not shown); carried: "and say homo".
  "homo" stays Latin in ⟦s80⟧ and ⟦s96⟧, where its syllables are the point; elsewhere "man".
- **0015 ⟦s81⟧ *Quod si hoc est, nec affirmationem nec negationem, quaedam sunt orationes.*:** elliptical as printed (sc. *faciet*, and
  *hae enim* before *quaedam sunt orationes*, as ⟦s80⟧); carried with the gaps: "But if this is so, neither an affirmation nor a negation,
  they are certain speeches." Both negatives kept.
- **0015 ⟦s82⟧ *nec cuilibet alterius dictionis*:** the dative as printed ("nor to any whatever of another diction"); a genitive
  *cujuslibet* would be expected. *ut in eo quod est sorex rex non significat* (no comma) as printed.
- **0015 ⟦s87⟧ *Dictiones namque constituit vocem per se significantem*:** plural *Dictiones* as printed: "For he constituted dictions as
  utterance signifying through itself".
- **0015 ⟦s94⟧ *Sed quod ad dictionem esse id quod dicimus homo.*:** a fragment as printed (accusative and infinitive with no governing
  verb); carried: "But as to diction, that that which we say, man, is." ⟦s95⟧ follows as printed (*Idcirco dictio est …*).
  ⟦s97⟧ *Hoc est enim, sed non una hominis syllaba, vel si videatur …* (the lemma phrase then a subjunctive gloss) carried in order.
  ⟦s104⟧ *Idcirco quoniam …* ends the chunk as a dependent clause, as printed.
- **0015 ⟦s102⟧ *nec imaginatio ulla significandi est*** "neither is there any imagination of signifying"; *praeter cujuslibet
  imaginationis similitudinem* "apart from the likeness … of any imagination whatever".
- **Cited words:** single cited words in quotation marks ("walks", "is wise", "reads", "Socrates", "man", "is", "being", "day", "light",
  "equiferus", "ferus", "rex", "sorex", "homo", "Cicero", "imperterritus"); whole examples unquoted (Socrates walks; if it is day, there
  is light; sorex rex; equiferus runs); Boethius's quotations of lemma phrases unquoted, as §1.1 and stint 3.
- **Glossary rows added (7770 first columns):** *articularia praepositiva* "prepositive articulars" (430A, new; the Greek article, the
  adjective-noun kept); *ens* "being" (432D); *niti* "to lean on" (430D; above); *consistere* "to come to a stand"; *conquiescere* "to
  come to rest"; *quiescere* "to rest" (430B, the lemma's word); *progredi; progressio* "to progress; progression" (430B, §0 stint 4);
  *decerpere* "to pluck off" (430B); *expletio / explere (nomen)* "to fill out" (430B); *explicatio* "unfolding" (430C); *expeditus*
  "made clear" (430C); *participatio* "participation" (433A, 7769); *copulatio* "coupling" (433A); *purus* "pure" (lemma, 429C);
  *aequivocus* (§0) of *est*/*ens* (432D); *traducere* "to derive" (432D); *designativus* (tier) "designative" (432D); *ingenium*
  "talent" (433B); *desidia* "sloth" (433B); *seminarium* "seed-bed" (433C); *uber* "fertility" (433C); *peritia* "skill"; *subtilitas*
  "subtlety"; *gravitas* "gravity"; *acumen* "acumen" (433C–D); *commentum* "commentary" (433C; = *commentarius*); *commentatio*
  "commentation" (433D); *commentari* "to comment" (433D); *stylus* "style" (433C, by sense; above); *concordia* "concord" (433D);
  *disciplina* "discipline" (433C); *nuncupatio* "naming" (435C, tier; printed *nucupationem*); *contractior* "more contracted"
  (435D); *secludere* "to shut out" (435D); *interimere* "to do away with" (436A, tier); *circumscribere* "to circumscribe" (436C);
  *versus* "verse" (436C); *parvissimus* "smallest" (436D); *interstrepere* "to make a din" (438A); *imago significandi* "image of
  signifying" (440C; *imaginatio significandi* "imagination of signifying", §0 393C); *particula* (§0) "particle" (440C); *procreare*
  "to procreate" (439C); *labare* "to totter" (438D); *ridiculus* "ridiculous" (438C).
- **Negations:** every printed negative in 0013–0015 carried. 0013: s3 *non secundum*, *neque addito*; s5 *Nulla*; s7 *non possunt,
  nisi*; s8 *neque cum aliis*; s14 *Non est … quo*, *non procedit*; s15 *nondum*; s17 *non per se*, *non in solo*; s19 *neque … nihil
  omnino*, *nec si … non possit*, *non idcirco nihil*, *non possit*, *nec rursus*; s20 *non audiat*, *non est*, *nihil*; s21 *non per
  se*; s22 *non enim*; s23 *neque … neque*, *nondum*; s24 *Nondum … nec*; s25 *nihil omnino*, *nulla … neque*, *nec ullis*; s26
  *non est*, *nondum*, *nulla*; s27 *nihil … non esse*, *neque … neque*, *neque … neque … ullam*; s28 *non in rebus*; s30 *non
  videtur*, *nulla*; s31 *nondum*, *non esse*; s32 *nihil*, *non est*, *nihil*; s33 *non tamen*, *non esse*; s34 *Nisi*, *non fit*,
  *nisi*, *non est*; s35 *neque … non esse*, *non esse*, *non est*, *nihil*; s36 *nisi … non*; s37 *non est*, *nondum*; s38 *Non …
  non esse*; s39 *Neque … non esse*, *non esse non est*, *Neque … non esse*, *non esse* ×2, *non sit*, *non esse*, *non subsistendi*,
  *neque … non subsistendi*; s40 *Nec* ×2; s42 *nulli*; s44 *nihil*; s45 *nihil*, *nisi*, *nullorum*; s47 *nullam*; s48 *non rei*,
  *nihil omnino*, *nec si*, *non modo neque … neque*, *omnino nihil*, *non est*; s49 *nihil*, *non est*; s50 *nihil … non*, *nihil*,
  *nihil*; s51 *nulla*, *nondum*; s52 *nondum*, *nec si*; s53 *nondum*. 0014: s1 *non tam*; s2 *Nec*, *unquam*; s4 *non tamen*; s6 *non
  equidem*, *non ut*, *nec non* ("and also"), *nulla*; lemma *non ut*, *non quoniam … non est*, *non una*, *nec enim*, *non secundum*.
  0015: s1 *non tantum*, *non sint*; s2 *non consignificarent*; s3 *non habet*; s4 *cur non*; s5, s6 *non consignificant*; s7 *dubium non
  est*; s8 *non ut*; s10 *non ex*; s13 *non ut*; s16 *ac non ut*, *non oportet*; s17 *non ut*; s19 *nec ulla*; s20 *Neque*, *nulla*,
  *nulla*, *nec ulla*; s21 *nulla omnino*, *non recta*; s22 *nec si*; s25 *Neutra*; s26 *nec*; s28 *non tamen*; s29 *non autem*, *non
  tamen semper*; s30 *Neque*, *non ita*, *non sint*; s31 *non circumscripsisset*, *non affirmationes*; s33 *non omnino*; s38 *non ut*;
  s41 *ne forte*, *non ut*; s42 *non ut*; s45 *nec non* ("and also"); s47 *non ambulat*; s49 *non dicitur*; s53 *non tamen*; s54 *non
  ut*, *non tamen*, *neque ut*, *neque … neque*; s55 *non est* ×4; s56 *nec*; s57 *non omnis* ×2, *non tamen semper*; s58 *non in
  omnes*; s59 *Neque … non*; s60 *non etiam*; s61 *non putat*, *nec*; s62 *non est*, *non habet*, *nullis*; s64 *Neque … nisi*; s65
  *minime*; s66 *nulla … non posse*; s67 *Neque*; s68 *minime*; s69 *non faciat*; s71 *non omnem*, *non ut*; s72 *non ut*; s73 *non
  sunt*; s74 *Neque*, *non quoniam … non est*; s75 *non facit, nisi*, *non est*; s76 *non una*, *nec*; s77 *nihil*; s79 *Non si*, *nec
  vero*, *neque … non per se*, *neque … non est … ulla*; s80 *non sit, nec*, *non faciet*; s81 *nec … nec*; s82 *non quoniam … non est*,
  *non ut*, *nec cuilibet*, *non per se*, *non significat*; s83 *nulla*, *neque … neque*; s85 *nihil*; s86 *non aptemus*, *non ut*; s87
  *non una*; s88 *non partes*; s89 *non est*; s90 *nihil* ×2, *nec*; s91 *non ut*; s92 *neque*, *nec … neque*, *non significat … non
  esse*; s96 *nihil*, *non est*; s97 *non una*, *nihil*; s98 *Neque*; s99 *nec*, *nihil*, *non esse*; s100 *non est*; s101 *nihil*;
  s102 *nec … ulla*; s103 *nullius*; s104 *nihil*. None added. New markers: **1 `[sic:]`** (435C *nucupationem*); no `[cj:]`, no `[d:]`.
- **Question for the orchestrator:** none binding. Two renderings to confirm or overrule: (1) *tollere* "take / take up" at 0015 ⟦s80⟧,
  ⟦s83⟧ against the C12 "do away with" (above); (2) *coeperit* read as *ceperit* "has taken in" (0013 ⟦s13⟧, ⟦s25⟧ ×2), no marker.

## Stint 7 (chunks 0016–0019; 440D–451D; 4,847 Latin words)

Pages collated word by word at the plate (300 dpi; zooms at 444D, 445A, 449B; w2 p224 at 443C and 444D), every foot strip read:
**p225 (440D from the lemma *Est autem oratio omnis* to the foot), p226 (441/442), p227 (443/444), p228 (445/446), p229 (447/448),
p230 (449/450), p231 (col. 451 to *quae verum falsumve designat.*, 451D)**. Corners read on each (439/440 … 451/452). **Foot notes:
none, any layer, pp. 225–231** (checked zero). Text = TEI except P97, P98 (digitization faults, plate behind them) and the sites below.
Every lemma is an indented italic paragraph (440D, 441D, 442C, 447C), each printed as ONE paragraph where 7771 splits it (see the
lemma-difference list). **Owed to stint 8: p231 from the 451D lemma *Harum autem, haec simplex quidem est enuntiatio* (0020) to the
foot, col. 452 whole** (foot strip of p231 already viewed: no notes).

- **0017 ⟦s17⟧ 443C *Sed hoc supra jam dictum est, nam oportere omnia quaecunque quolibet modo priora vel posteriora sunt a genere
  communi secernere.*** `[cj: *oportere*; read *non oportere*, "that it is not necessary"]` (POLARITY, a dropped negative). Printed
  without a negative in the first printing (ours p227) and in w2 p224 alike. What "was said above" is 401B–C (0003 ⟦s65⟧ *non modis
  omnibus ea quae priora sunt, sub communi genere poni non posse*), the denial of Alexander's principle; and the printed clause is at
  once contradicted by its own sequel: ⟦s18⟧ *Alioqui* "Otherwise", first and second substances would not fall under one genus, and
  ⟦s20⟧ *Sed illa sola putanda sunt … poni non posse, quae ad substantiam priora vel posteriora* "those ALONE". As printed, Boethius
  asserts the very rule he is refuting. English carries the printed affirmative ("that it is necessary") + the bracket. **Asked for an
  orchestrator ruling** (below): the reading of the clause as Alexander's view reported (*nam* "for [he holds]") would make it
  construe, but then *Alioqui* has nothing to be "otherwise" than; under the C13 ruling the construe test does not govern a dropped
  negative.
- **0017 ⟦s37⟧ 445A *veritis*:** P97 (above). **0019 ⟦s30⟧ 449B *philisophum*:** P98 (above).
- **0017 ⟦s52⟧ 446A *ut si dicat animal, gressibile bipes, unam rem mihi tota monstrat oratio, et continue dicta est*:** offered as the
  example of a divided speech (*multiplex fit oratio, ut si …*), it describes a continuous one that shows one thing; the divided case
  follows in ⟦s53⟧. Plate = TEI (one comma after *animal*). Odd, not reversed: crux only, carried as printed.
- **0017 ⟦s65⟧ 446D *nisi unum quodque subjectum sit*:** "unless each one be a subject" as printed (plate = TEI). The sense wanted is
  "unless there be also one subject" (*unum quoque*?), as ⟦s50⟧, ⟦s58⟧, ⟦s64⟧. A real phrase that half-construes: crux only.
- **0017 ⟦s27⟧ 444A *hujusmodi est volens Aristoteles distribuere …*:** no mark printed after *est* (plate = TEI); carried without a colon
  ("is of this sort Aristotle, wishing to distribute …"), Pattern 8.
- **0017 ⟦s36⟧ 444D *Hoc enim dicere videtur ; Diffinitio*:** ours a heavy-inked mark read as a semicolon at 300 dpi; w2 p224 a colon;
  TEI colon. Worn-mark class: TEI kept, crux only.
- **0017 ⟦s75⟧ 447B–C *negatio ad subjectum posita, non facit contrariam propositionem, ad praedicatum vero reddit contrariam*:**
  *contrariam* where the opposition meant is the contradictory (*sol non oritur*); Boethius's word, carried ("a contrary"). Crux only.
  *non sol oritur* "not the sun rises" (the negative at the subject, the point of the example).
- **0017 ⟦s31⟧ *Socrates non ambulat; non ambulat enim infinitum verbum est*:** "Socrates not walks; for "not walks" is an infinite verb"
  (the infinite verb unhyphenated, 7771 0005 convention, stint 5's *non currit* "not runs"); ⟦s32⟧ *non homo* "not-man" (infinite name,
  hyphenated).
- **0017 ⟦s13⟧, ⟦s14⟧, ⟦s24⟧ *deinde*:** the cited word ("he subjoined "then"", "to which he set "then" immediately beside", "to which he
  added "then""), as §1.1.
- **0017 ⟦s22⟧ *affirmationi et negationi hoc est esse, quod in his veritas et falsitas reperitur*:** *hoc esse A quod B* ruling,
  subject-first: "for affirmation and negation, that truth and falsity is found in them, this is to be". The sentence is a *quoniam*
  clause with no main clause (stop printed; ⟦s23⟧ *Nullus dubitat* opens anew): carried.
- **0017 ⟦s68⟧ 447A *In his autem quae conjunctione unae sunt … non omnino est*:** *non omnino* by sense (C13 ruling): "it is not at
  all" (⟦s70⟧ the whole force is in the conjunction, none in the verb). Logged for the blind read's *non omnino* sweep.
- **0017 ⟦s5⟧, 0016 ⟦s19⟧:** the comparisons *quemadmodum lignum … ex his autem facta navis vel domus quae …* and *sicut naturaliter est
  moveri … et quemadmodum aes …* stand without their main clauses, each closed by a stop (the *Ita quoque* follows as a new sentence):
  carried.
- **0017 ⟦s10⟧ *retulerint*:** the plural as printed, "whether they have referred".
- **0017 ⟦s49⟧ *Theophrastus … de affirmatione et negatione*:** the title, *On Affirmation and Negation* (§1.1).
- **0017 ⟦s48⟧ Μετὰ τὰ φυσικὰ, ⟦s73⟧ κατηγορικαί, 0019 ⟦s53⟧ κατηγορικήν:** = TEI (stint 1's reads), carried verbatim.
- **0016 ⟦p4⟧⟦s6⟧ the five examples** (Virgil): *Adsit laetitiae Bacchus dator* "May Bacchus, the giver of gladness, be present"; *Accipe
  daque fidem* "Take and give faith"; *Quo te, Moeri, pedes? an quo via ducit in urbem?* "Whither thee, Moeris, thy feet? or whither the
  way leads, into the city?" (7771 0001's English for the first question; the lower case after the question mark kept); **_O qui rex
  hominumque deumque aeternis regis imperiis_**: the plate prints *rex* (p226, clear), where the poem has *res* "the affairs (of men and
  gods)". *rex* construes ("O thou who, king both of men and of gods, rulest with eternal commands"), so it is rendered as printed (the
  quotation as Migne prints it, not the poem): crux only, no marker.
- **0016 ⟦s7⟧, ⟦s9⟧** cited words "instrument", "nature" in quotation marks; *tanquam si diceret naturaliter significare* "as if he should
  say, to signify naturally" (a phrase, unquoted). *Cratylus* italic (title). ⟦s4⟧ *eamque dicit supellectilem* "and he says that it is
  a certain equipment" (*supellex* "equipment", 7771 313B; *instrumentum* "instrument").
- **0016 ⟦s16⟧ *Quare de enuntiativa oratione considerandi, hinc … sumamus initium*:** the hanging genitive gerund as printed, "of
  considering about enunciative speech, let us take hence … the most fitting beginning".
- **0019 ⟦s1⟧–⟦s3⟧:** ⟦s1⟧ a fragment closed by a stop (*Hic monstratur quoniam tunc cum dixit: …*), ⟦s3⟧ opens on the hypothetical
  lemma *Est autem oratio una prima enuntiativa quae unum significat*: carried as printed; "first" in quotation marks as the cited word.
- **0019 ⟦s8⟧ *Catonem Uticensem … Catonem Censorium oratorem*:** "Cato of Utica", "Cato the Censor, the orator" (names ruling; no case
  point turns on the accusative, so not kept in Latin as 0010's *Catonem*).
- **0019 ⟦s21⟧ *sed quoniam fieri potest …, unam tamen sententiam monstret.*:** a *quoniam* clause with no main clause, stop printed
  (plate p229); ⟦s22⟧ restarts. Carried.
- **0019 ⟦s27⟧, ⟦s28⟧ *mentis et disciplinae perceptibile*:** "perceptive of mind and discipline" (active sense, as ⟦s22⟧ *capax*
  "capable" and ⟦s28⟧ *susceptibilis* "receptive"; "perceptible" would reverse who perceives). Crux only, no marker (a real word whose
  late active use is attested).
- **0019 ⟦s32⟧ *Jupiter optimus maximus est*:** "Jupiter is best greatest" (no "and" supplied).
- **0019 ⟦s43⟧ *una oratio dicitur cum sine conjunctione non est*:** both negatives carried, "when it is not without conjunction" (=
  ⟦s45⟧ *cum conjunctione est*): consistent, not a doubled negative.
- **0019 ⟦s49⟧ *in sermonibus*:** "in discourses" (§0 *sermo*).
- **0019 ⟦s55⟧ 450D–451A *quod jam supra dictum est [0451A] Cur autem*:** no stop printed at the column foot (p230) or before *Cur* (p231);
  plate = TEI; carried without a stop (Pattern 8). *quod ideo ait, dictio sit sola* "which he says, be diction alone, for this reason".
- **0019 ⟦s61⟧ *utrumlibet retineat*:** "it retains whichever of the two" (true or false); not the modal *ad utrumlibet* of §0.
- **0019 ⟦s62⟧ *Socratesne disputat? alius respondeat*:** lower case after the question mark, no "and" supplied; *Disputat* "Disputes"
  (7771's "Walks" pattern).
- **0019 ⟦s64⟧ *Socrates vel ambulat*:** "Socrates or walks" as printed (the two single dictions).
- **0019 ⟦s67⟧ 451C *Erunt enim aliae quaedam dictiones quae … retinerent*:** *Erunt* (plate p231, clear) with the imperfect subjunctive,
  beside ⟦s66⟧ *Erant*; rendered "there will be … which would retain". Odd tense, not reversed: crux only.
- **Worn sorts / specks, TEI right, no crux beyond this line:** 444B *designationem* (ours *designatio:.em*), 448A *multiplex .oratio* (a
  speck, lower case after, no mark in TEI or sense), 450B *dixit.de* (speck), 442C lemma *est'* (worn *t*), 449B *nulla* (*ı ulla*).
- **Glossary rows added (7770 first columns):** *supellex* "equipment" (440D, 7771 313B); *instrumentum* "instrument" (440D);
  *possibilitas* "possibility" (441D); *artificium* "artifice" (441D); *saltare* "to dance"; *statua* "statue" (441D; *aes* "bronze",
  stint 3); *susceptibilis* "receptive" (441C, 449A); *doctrina* "teaching" (441C); *deprecativus* "deprecative" (lemma 441D, §0 stint 1
  row); *speculatio* "speculation"; *consideratio* "consideration" (441D, 7771); *membrum* "member" (441D); *expedire (sententiam)* "to
  make clear (the sentence)" (442A, as stint 6 *expeditus*); *astringere* "to bind" (442C); *gressibilis; bipes* "walking; two-footed"
  (442C, 7771's *animal gressibile bipes* "animal walking two-footed"); *propinque; propinquitas* "near together; nearness" (442C,
  445D); *continue; continuatio; continuatim; continua prolatio* "continuously; continuation; in continuation; continuous proffering"
  (445C–446D; *continuatim* kept apart from *continue*); *intermissio* "intermission" (446A); *divise* "dividedly" (446A); *multiplex*
  "manifold" (445A; kept apart from *plures* "several" and *multae* "many", which the 447C lemma and 448A set side by side);
  *inconjunctus; incompositus* "unconjoined; uncomposite" (447C, 449D); *simus; calvus; senex* "snub-nosed; bald; old" (445C);
  *idem valere* "to avail the same" (444B); *enumeratio* "enumeration" (447D); *capax* "capable"; *perceptibilis* "perceptive" (448D,
  449A); *existentia* "existence" (449C); *vates* "prophet" (449C); *usus; tractatus* "use; handling" (451A); *spontanea prolatio*
  "spontaneous proffering" (451B); *sponte* "of his own accord" (7771 0008).
- **Negations:** every printed negative in 0016–0019 carried. 0016: lemma *non sicut*; ⟦p2⟧ s6 *non esse*; s7 *non sicut*, *non
  tamen*; s8 *non eam*; s10 *non esse*; s13 *non naturaliter*, *non est* ×2; s14 *non est*; s15 *non est* ×2; s16 *non esse*; s17 *non
  tamen*; s18 *non naturaliter* ×2; s19 *Neque*; s21 *non naturae*; lemma ⟦p3⟧ *non omnis*, *non autem*, *neque … neque*; ⟦p4⟧ s2 *non
  ejus*; s5 *non expedit*; s6 *dies non est*; s7 *neque … neque*, *nihil ad nos*; s9 *Non omnis*; s10 *non sunt*; lemma ⟦p5⟧ *si non
  est*, *nondum*, *non multa*, *Neque*. 0017: s4 *non dissolvuntur*; s5 *non natura*; s8 *non fuerat*, *non ita*; s16 *non potest*; s18
  *non ponentur*; s19 *non continebuntur*; s20 *non posse*; s21 *nihil prohibet*; s22 *neque … neque*; s23 *Nullus*; s25 *non
  secundum*; s26 *nihil prohibet*; s29 *non semper*; s31 *non ambulat* ×2, *non est*; s32 *non semper* ×2, *non homo*; s33 *nisi*, *non
  fit*; s35 *non posse*, *si non*, *nondum*; s36 *nisi*, *non fit*, *neque … neque*; s37 *nulla*; s38 *non est*; s39 *non esse*, *nisi*,
  *non multiplicem*; s40 *neque*, *non multa*, *neque*; s42 *non posse*, *nisi*, *non fieri*, *non multiplex*; s43 *non de
  propositionibus*; s44 *non idcirco*; s45 *non una*, *non esse*; s46 *non una*; s47 *non idcirco*; s51 *non divise*; s54 *non jure*,
  *non faceret*; s55 *non potest*, *non debet*; s57 *non … dicimus*; s58 *non videntur*, *non est*, *nec si*, *non tendunt*; s59 *neque
  … neque*, *non ad unam*, *non unum*, *nec* ×2; s61 *non necesse*; s63 *non unum*; s64 *non accidentia*; s65 *non sufficit*, *nisi*,
  *non idcirco*, *neque*, *nihil*; s67 *si non*, *nondum*; s68 *non omnino*; s74 *non fit*, *non ad subjectum*; s75 *non est*, *non sol*,
  *non oritur*, *non facit*; s76 *nihil*; s77 *Non*. 0018: *non unum*, *non est dicere*, *vel non*. 0019: s2 *non de ea*; s3 *non ita*,
  *non ad orationem*; s5 *nullus*; s6 *Non est idem*; s7 *non unum*; s8 *non est una*, *non enim*, *non una*; s12 *non ad*; s14 *nullus*
  ×2, *non vivit*; s15 *nullus*; s17 *non ex*; s18 *non omnis* ×2; s29 *nulla*, *non unam*; s30 *non faciunt*; s31 *nulla*; s36 *non
  significat*, *neque*; s37 *non existentiam*, *non enim*; s38 *non plures*; s43 *non est*; s44 *non copulatur*; s45 *non unum*; s49 *non
  unum*; s51 *nullam*; s53 *non autem*; s54 *non autem*; s56 *non est*, *vel non*; s61 *non continetur*; s63 *sine*; s64 *nullo*, *nec …
  nec*; s66 *nondum*, *neque … neque*; s69 *non possumus*; s70 *Non … possumus*, *vel non*, *non possumus*. None added. New markers:
  **1 `[cj:]`** (443C *oportere*, polarity); no `[sic:]`, no `[d:]`.
- **Question for the orchestrator:** does 443C `[cj: *oportere*; read *non oportere*]` stand as a polarity `[cj:]` (a dropped negative
  that makes Boethius assert the rule his own next sentences and 401B–C refute)? If ruled crux-only, the bracket comes out of 0017
  ⟦s17⟧ and the English stays "that it is necessary".

- **Orchestrator ruling 2026-12-22, 443C (0017 ⟦s17⟧):** the polarity `[cj:]` STANDS, re-formed as `[cj: *nam oportere*; read *non oportere*]`. The fault is most likely the one-letter *nam*/*non*: *nam* has no construction with the accusative-and-infinitive after *dictum est*, while *dictum est non oportere* construes and gives exactly the sense *Alioqui* (⟦s18⟧) and ⟦s20⟧ require. The English keeps the printed *nam* ("for").

## Stint 8 (chunks 0020–0023; 451D–462B; 4,564 Latin words)

Pages collated word by word at the plate (300 dpi column crops; zooms at 300–600 dpi at 452D, 455D, 456C, 458D, 459C–D, 460D),
first-printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2) and second printing w2 (p228–p233) at every difference, every foot strip
read full width: **p231 (the 451D lemma *Harum autem, haec simplex* to the foot, col. 452 whole), p232 (453/454), p233 (455/456), p234
(457/458), p235 (459/460), p236 (col. 461 whole, col. 462 to *… an in utroque propositionum contradictio sit.*, 462B)**. Corners read
on each (451/452 … 461/462). **Foot notes: none, any layer, pp. 231–236** (checked zero; p234 carries only the signature *PATROL. LXIV.
15*). Text = TEI except P99–P113 (§2) and the sites below. Every lemma is an indented italic paragraph (451D, 453C, 457C, 459A), each
ONE paragraph where 7771 splits it (lemma-difference list, §0). **Owed to stint 9: p236 from the centred head *DE SUBJECTIS ET
PRAEDICATIS ENUNTIATIONUM.* (462B, below the end of 0023) to the foot of col. 462** (foot strip of p236 already viewed: no notes).

- **0020 ⟦s30⟧ 453C *ergo hoc quod ait, aliquid de quo, simplicem affirmationem significavit*:** `[cj: *aliquid de quo*; read *aliquid de
  aliquo*, "something of something"]`. Printed so in the first printing (ours p232) and in w2 p229. The clause quotes its own lemma
  (*ut aliquid de aliquo, vel aliquid ab aliquo*, quoted correctly five times in 0020 and again in this same sentence's second half,
  *quod ait aliquid ab aliquo*), and *aliquid de quo* "something of which" misnames it: a quotation that misnames its lemma (the 268C
  class under the C13/C14 rulings). The English keeps the printed words ("something of which"). **Question below.**
- **0020 ⟦s24⟧ 453B *hoc sequatur. harum autem*:** the first printing sets a point with lower case after (ours p232); w2 p229 and TEI a
  comma. Worn-mark rule: TEI kept, English a comma. Same sentence, *affirmationum autem et nega-|tio;*: a speck that may be the upper
  dot of a semicolon after *negationum* is a fault of ink, w2 and TEI a comma. Crux only.
- **0020 ⟦s12⟧ *ea paululum differentes … neque enim simile videtur quod ait*:** *differre* "to defer" (he puts the mingled matters off a
  little); *neque enim simile* "for neither does what he says seem alike" (the three lemmata do not look alike until the hyperbaton is
  cut back). Literal.
- **0020 ⟦s25⟧ *Multiplex autem vel cujus partes conjunctione copulantur, quae multa significat, vel quae conjunctione non jungitur*:**
  odd as a division (a speech whose parts a conjunction couples is elsewhere *una conjunctione*, 447C), but it construes and is
  printed so (ours p232, w2 p229). Rendered literally; crux only.
- **0021 ⟦s6⟧ 454A *omnis enim diffinitio aut generis*:** *aut* printed in both printings (ours p232, w2 p229); *autem* ("every
  definition of a genus") is what the argument wants, and *aut* has no answering disjunct. Not a polarity case, merely odd: crux only,
  English "every definition, or of a genus".
- **0021 ⟦s24⟧ *in resolutoriis*:** "in the *Resolutories*" (stint 1/3 practice, 7771 cruces); the definition quoted is *Prior
  Analytics* 24a16.
- **0021 ⟦s38⟧ *in tribus divisa sunt tempora*:** "divided into three" (the ablative after *in* with a verb of division).
- **0021 ⟦s45⟧ *Rursus in compositis … cum verba et nomina … essent, oratio vero … prior*:** the *cum* clause never reaches a main verb
  (the sentence closes on *ut ipse testatus est*); carried as printed, an anacoluthon in English too.
- **0021 ⟦s23⟧ *vel si quis hominem definire volens dicat: Homo est, aut animal rationale mortale, aut hujusmodi coloribus, vel metallo facta simulatio*:** *simulatio* "semblance" (a painted
  or cast man, the equivocal sense of *homo*).
- **0022 ⟦s11⟧ 458D *sol aestate in Cancro futurus est*:** English "the sun in summer will be in Cancer" (P105, *in* on the plate).
- **0023 ⟦s7⟧–⟦s15⟧ the two Catos:** *Orator* "the Orator", *qui exercitum duxit in Africam* "this one who led an army into Africa",
  *Catone Marciae* "Marcia's Cato", *Cato Censorius* "Cato the Censor" (P111). Boethius identifies the Utica Cato as Marcia's and the
  other as the Orator / Censor; the historical tangle (the Censor was not the general who died at Utica, and Uticensis did lead an army
  in Africa) is a fact outside the text: crux only, nothing marked.
- **0023 ⟦s11⟧ 459D *Et non omnino perimit negatio quod affirmatio constituit*:** *non omnino* by sense (C13 ruling): "does not at all do
  away with" (the two propositions are about different Catos, so the negation destroys nothing of the affirmation; ⟦s14⟧–⟦s15⟧ both
  are true). Logged for the blind read's *non omnino* sweep.
- **0023 ⟦s30⟧ 461A–B *nec si ad aliud atque aliud referens dicat, nulla inde contradictio procreatur*:** both negatives carried: "nor if
  he should speak referring to one thing and another, no contradiction is thence procreated". Printed so in the first printing (ours
  p236, w3 p237) and w2 p233. Here the *nec si … nulla* series reads emphatically and gives the sense the passage requires (after
  ⟦s29⟧ *nec si … fit … ulla … divisio*, the third case of no contradiction; ⟦s31⟧ continues *nec si … tempus sumatur*). Unlike 290C,
  the emphatic reading agrees with the argument, so no polarity `[cj:]`; crux only. **Question below.**
- **0023 ⟦s27⟧ *sed etiam si univocatio in negatione ponitur, illa oppositio contradictionem penitus non habebit*:** *univocatio*
  "univocation" (⟦s28⟧ the special and the particular man taken univocally). Literal; P113 supplies the colon the English carries.
- **0023 ⟦s34⟧ *catulus*:** "puppy" (a whelp sees in power before its eyes open).
- **0023 ⟦s51⟧ 462B *Estque haec oppositio aut in qualitate oppositionum, aut in quantitate*:** *oppositionum* printed (ours p236, w3
  p237); the same sentence continues *et de qualitate propositionum*, and ⟦s47⟧ has *quantitas propositionum*, so *propositionum* is
  likely meant. A misnamed word that does not contradict its lemma: crux only, English "of oppositions".
- **0023 ⟦s50⟧ *Quare quoniam contradictio in oppositione est, qualis autem oppositio hanc contradictionem faciat adhuc ignota est*:**
  the *quoniam* clause has no apodosis; carried as printed.
- **459C press variant:** w2 p232 *falsum altera reperiri*, first printing (ours and w3) *falsam alteram* = TEI. Crux only, no patch.
- **461D worn mark:** *aut est. aut non est* (ours p236, a point with lower case after); w2 and TEI a comma. Worn-mark rule, TEI kept.
- **Worn sorts, TEI right, nothing filed:** 451D *si·plex* (the lemma); 457A *negatio* speck; 459B a raised speck after *oppositio* (w2 no
  mark); 460B *aequivocatio, ratio* (ours blotted, w3 a comma = TEI); 460D *determinamus* (ours worn, TEI right); 461A *In alia enim
  parte albus est, in alia albus non est :* and 462A *dictionem faciat adhuc ignota est. Estque haec op-* (faint on ours, read on w3
  p237 = TEI).
- **Glossary rows (propose for §0):** *ternarius numerus* "the number three" (455A); *simulatio* "semblance" (455B); *annuere / abnuere*
  "to assent / to refuse" (455C, as 7771); *disjungere* "to disjoin" (455C, 460B, as 7771); *auferre* "to take away" (455C–456C, as
  7771); *vis* "force" (455C–456A, *tota vis*); *univocatio* "univocation" (460D); *univoce* "univocally" (454A, 461C); *catulus* "puppy"
  (461B); *potestate / actu* "in power / in act" (461B); *importunitas* "importunity" (459A, as 7771); *litigium* "strife" (461C);
  *consuetudo colloquendi* "custom of conversing" (461D); *Cancer* "Cancer" (458D); *quinarius / senarius* "five / six" (461B, *ad
  quinarium … ad senarium*); *duplus* "double" (461B); *fortitudo / imbecillitas* "fortitude / weakness" (460A); *ambiguitas*
  "ambiguity" (460B); *praeteritum / futurum / praesens tempus* "past / future / present time" (456B–C); *mistum* "mixed" (456B);
  *aequaevus* "of equal age" (457B); *hyperbaton* "hyperbaton" (452C); *series* "series" (452C); *proferre / prolatio* as §0.
- **Negations:** every printed negative in 0020–0023 carried. 0020: s8 *non simplex*; s12 *neque enim*; s14 *non unum*; s18 *non
  unum*; s19 *nulla*; s24 *non unum*; s25 *non jungitur*; s28 *non disputat*; ⟦p3⟧ lemma *vel non est*. 0021: s1 *nec non*, *non
  esse*; s3 *non esset*; s4 *non omnia*, *non esse*; s5 *non esse* ×2, *non videntes*, *non esse*; s6 *non est*, *non esse*; s7 *Neque
  enim*, *non esse* ×3, *non de*; s9 *non potest*, *non sunt*; s10 *non esse* ×2; s11 *nihil*, *nisi*; s12–s20 *non est* / *non esse*
  (each); s21 *non desistit*, *nec alio*; s22 *non esse*; s23 *non est*, *nec videns*, *neque … neque ullus*; s28, s29 *non inesse*;
  s30 *non est*; s32 *non est* ×2; s33 *non est*, *non esse* ×2; s37 *non est*, *non solum* (its scope kept on *praesentis*: "not only
  of the present time"), *non est*; s39 *non esse*; s40 *non solum*, *non esse* ×2, *non est*, *non fuit*, *non erit*; s41 *non esse*,
  *non est* ×2; s45 *neque … neque … neque … neque*; s54 *non est*. 0022: lemma *non esse*, *non est* ×2, *non esse*; s1 *non esse* ×2;
  s2 *non esse*, *non vivit*, *non est*, *non vivente*; s3 *non est*, *non vivente*, *non vivit*; s5 *non esse*, *non est*; s6 *non est*,
  *non esse*; s7 *non esse* ×2, *non est* ×2; s8 *nec*, *non contradicat*, *nec*, *nulla*. 0023: lemma *non autem*; s1 *neque … neque*,
  *non erit*, *nec aliqua*, *non est*, *non sunt*; s3 *non est*, *nec haec*; s4 *nulla*, *non est*, *neque … neque*, *nulla*, *nec non*
  ("and also"); s5 *non perimunt*, *nihil*, *non dicimus*, *nec illa*; s6 *non faciet*; s9 *non occidit*; s11 *non omnino*; s13 *non
  se*; s14 *non constituunt*; s15 *non occidit*, *nullo modo*; s16 *non fit*; s17 *non est*, *nulla*, *non oppositae*, *nec*; s20
  *nulla*; s21 *non ita*, *non autem*; s22 *non sint*, *neque … neque*; s23 *non autem*, *nec*, *non sit*; s26 *non gravamur*; s27 *Non
  enim*, *nulla*, *non habebit*; s28 *non ambulat*; s29 *non fit*, *nec si*, *non est*; s30 *non est*, *nec si*, *nulla*, *non sunt*; s31
  *nec si*, *non sedet*; s32 *non sedere*; s34 *non videt* ×2; s35 *non aequivoce*; s38 *non esse* ×2, *non est*; s39 *non est*; s40
  *neque … neque*; s41 *non dividat*, *non ad*; s45 *non est*, *non esse*, *nihil*, *non possunt*. None added. New markers: **1 `[cj:]`**
  (453C *aliquid de quo*, a quotation misnaming its lemma); no `[sic:]`, no `[d:]`.
- **Questions for the orchestrator:** (1) 453C `[cj: *aliquid de quo*; read *aliquid de aliquo*]`: does a misquotation of the lemma's
  own example phrase take the `[cj:]` (268C class), or is it crux only? If crux only, the bracket comes out of 0020 ⟦s30⟧ and the
  English stays "something of which". (2) 461A–B *nec si … nulla … procreatur*: crux only as filed (the emphatic double negative
  agrees with the argument), or a `[cj:]` on *nulla*? (3) P111 *Censurio* → *Censorio* toward w2: the first printing's vowel is
  worn in both copies, so the base-text rule was not applied; confirm.

## Stint 9 (chunks 0024–0027; 462B–472D; 4,315 Latin words)

Pages collated word by word at the plate (300 dpi column crops; zooms at 300–600 dpi at 462B, 462D, 463B, 467D, 468C, 471A and the two
figures), first-printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p237–p242) and second printing w2 (p233–p238) at every
difference, every foot strip read full width: **p236 (col. 462 from the centred head *DE SUBJECTIS ET PRAEDICATIS ENUNTIATIONUM.*,
462B, to the foot: the debt from stint 8), p237 (463/464), p238 (465/466), p239 (467/468, with f01), p240 (469/470), p241 (col. 471
whole, with f02; col. 472 to *… et nos superiori expositione digessimus.*, 472D)**. Corners read on each (461/462 … 471/472). **Foot
notes: none, any layer, pp. 236–241** (checked zero). Text = TEI except P114–P120 (§2) and the sites below. Both lemmata (462B, 468B)
are indented italic paragraphs, each ONE paragraph where 7771 splits it (lemma-difference list, §0). **Owed to stint 10: p241 from the
lemma *Quando autem de universalibus non universaliter* (472D, the start of 0028) to the foot of col. 472** (foot strip of p241
already viewed full width: no notes).

**Figures, checked label by label at 600 dpi against the plate and `data/plate-figures/7770.tsv`:**
- **f01** (p239, 468C, 0026 ⟦p5⟧): the X of crossing rules between the four labelled corners. Corners as printed: upper left
  *Universalis affirmatio. / Omnis homo justus est.*, upper right *Universalis negatio. / Nullus homo justus est.*, lower left *Quidam
  homo justus est, / Particularis affirmatio.*, lower right *Quidam homo justus non est, / Particularis negatio.* All four are TEI
  paragraphs (0026 ⟦p3⟧, ⟦p4⟧, ⟦p6⟧, ⟦p7⟧) and = TEI; the rules carry no words, so the empty caption is right and the English is
  `[fig: f01 | ]`. Placement after ⟦p4⟧ (the upper pair) and before ⟦p6⟧ (the lower pair) matches the plate. The corner paragraphs are
  translated as text ("Universal affirmation. Every man is just." …), the lower pair with the printed comma ("Some man is just,
  Particular affirmation.").
- **f02** (p241, 471A, 0027 ⟦p2⟧): all fifteen labels = the tsv caption except the left side bar's point (P120). English caption
  "Universal affirmation. · Universal negation. · every man is just · Contraries · no man is just · Subalterns · Contradictories ·
  Contradictories · Subalterns · some man is just · Subcontraries · some man is not just · Particular affirmation. · Particular
  negation." (lower case and stops as printed; *quidā* "some"; *Cōtra dictoriae* "Contradictories"; hyphenation not carried). The
  marker sits in its own paragraph after ⟦p1⟧ (the injector's placement); the plate sets the woodcut mid-paragraph, after 471A *…
  memoriae tenacius infigatur.* and before *His ergo ita sese habentibus* (noted in the tsv row; nothing to change).

- **0024 ⟦s2⟧–⟦s3⟧ the lemma's stop before *Plato vero*:** printed (ours p236, w3 p237, w2 p233), so ⟦s3⟧ is a verbless fragment;
  English "But Plato of those which are singular." (as 7771's English, which reads the same words in one sentence).
- **0025 ⟦s6⟧ *qualitas singularis … alia est quae communicata cum pluribus totam se singulis et omnibus praebet*:** with P116
  "some qualities of this sort … which cannot come together into another, except into some one particular and singular substance".
- **0025 ⟦s11⟧ *Platonitas*:** "Platonity" (Boethius's coinage, *fingere nomen*; 11577's English has the same word). *nuncupare*
  "to name" (§0).
- **0025 ⟦s27⟧ 464A–B:** the first printing sets a STOP after *nuncuparetur* and a capital *Hoc vero* inside what the TEI keeps as one
  sentence (the TEI has the stop too; ⟦s27⟧ simply runs on past it). English keeps the stop: "…by the same word. [0464B] But this is
  so…". Nothing filed.
- **0025 ⟦s33⟧ Theophrastus *particulares indefinitas*:** "particular indefinites", as printed.
- **0025 ⟦s36⟧ *de Trojano et de Philippi Macedone*:** "of the Trojan and of the Macedonian son of Philip" (*Alexander* = Paris and
  Alexander the Great; *Philippi* gen. "of Philip", the son understood). 7771's English for the same pair is "the Trojan".
- **0025 ⟦s63⟧ 466C *non repugnat ne vera sit propositio quae dicit, omnis homo justus est*:** *ne* carried as a negative after a
  verb of hindering-denied: "it is not repugnant that the proposition which says, every man is just, be not true". The sense the
  argument needs (if some man is just and some unjust, the universal is not true) is exactly that; literal, crux only.
- **0025 ⟦s76⟧–⟦s88⟧ *nullus* as *nec ullus*:** the Latin determinations are cited as words in quotation marks ("nullus", "nec
  unus", "ullus", "unus", "nec") where the argument is about the Latin word itself (its declension, its diminutive); where the word
  is used as a determination of a proposition ("every", "some", "no") it is translated. ⟦s83⟧ *Diminutio namque unius ullus est
  tanquam, si dicerem nullus* is odd (the comma after *tanquam*, and *nullus* where *ullus* is the diminutive): literal, "For the
  diminution of 'unus' is 'ullus', just as, if I should say 'nullus'". Printed so in all three copies; crux only.
- **0025 ⟦s78⟧ *videtur quodammodo non potius esse negatio quam affirmatio*:** literal ("it seems in a certain manner not to be a
  negation rather than an affirmation"): the *non* is carried; the sense (it looks no more like a negation than an affirmation) is
  what Boethius goes on to resolve.
- **0026 ⟦p2⟧⟦s3⟧ *Aut enim affirmatio est, et negatio universalis*:** printed comma after *est*; English keeps it ("either there is an
  affirmation, and a negation universal").
- **468C *nullus homo justus est, Sub his autem*:** ours p239 prints a comma with a capital after; w2 a stop; TEI a stop (⟦s9⟧/⟦s10⟧).
  Worn-mark class in reverse (a comma where the other printing has a point and a capital follows); TEI kept, crux only.
- **467D *nec ullus: Tenet*:** ours p239 a worn mark at the colon's height; w2 p236 a point; TEI a point. TEI kept, crux only.
- **0027 ⟦s11⟧, ⟦s19⟧–⟦s26⟧ *medietas*:** "middle" (a middle term between contraries, *medius color* "a middle colour"), NOT §0's
  "mediation" (395B *per intellectuum medietatem*, an instrument between voice and thing). A second sense of the word; see the
  glossary row proposed below. *nihil est medium* (⟦s12⟧) "nothing is the middle"; *nihil interest* (⟦s26⟧) "there is nothing between".
- **0027 ⟦s20⟧ *ut nec nullus homo justus sit, cum sit quidam; nec omnis homo justus sit, cum non sit quidam*:** both negatives in
  each limb carried ("so that neither is no man just, since some one is; nor is every man just, since some one is not"); correct
  logic, crux only.
- **0027 ⟦s24⟧ *ut utraque contraria possint non inesse subjecto*:** "that both contraries can not be in the subject" (*non* with
  *inesse*, not with *possint*: the hyphen-free "can not" is kept as two words on purpose).
- **0027 ⟦s43⟧ *Nec unquam fieri potest ut … particularis negatio non falsa sit, vel hac vera non illam continuo falsitas
  subsequatur*:** every negative carried ("Nor can it ever come about that … the particular negation be not false, or that, this being
  true, falsity not follow that one forthwith"); correct logic.
- **0027 ⟦s49⟧ 471B–C *His ergo ita sese habentibus*:** the TEI runs this on in the same sentence as *infigatur* (the figure stands
  between them on the plate, with a stop after *infigatur*). English keeps one ⟦s49⟧ with the stop where the plate sets it. Nothing
  filed.
- **0027 ⟦s60⟧ *in sophisticis elenchis*:** "in the *Sophistical Refutations*" (as the other stints).
- **0027 ⟦s62⟧ *Superioris descriptionis intelligentiam plenius notat*:** "He marks more fully the intelligence of the description
  above" (*descriptio* "description", the figure, as 7771 §0).
- **Worn sorts, TEI right, nothing filed:** 462B lemma *quoni·n* (ours p236); 465–466 scattered specks (p238); 471C *falsitatemque*
  (ours *fakitatemque*, a broken *l*/*s*: w2 clean = TEI); 471C *est, homo justus* (ours a blot after *est*: w2 a comma = TEI); 471C
  *veritatis* (ours *verita is*: TEI right); 472A *jdstus* (= *justus*, a turned sort, TEI right); 472B *dıae* (= *duae*); 472C
  *universali. ut omnis* (ours a point, lower case after; w2 a comma; TEI a comma: worn-mark rule).
- **New markers: none.** No `[cj:]`, `[sic:]` or `[d:]` in 0024–0027. Every non-word in the base text has a construing printing
  behind it (P114, P117, P119: E11), and no paraphrase misnames its lemma.
- **Glossary rows (propose for §0):** *medietas* (second sense) "middle" (469A, of contraries; 395B "mediation" kept for the
  instrumental sense); *medius* "middle" (469B *medius color*); *Platonitas* "Platonity" (463A); *humanitas* "humanity" (462D);
  *specialis homo* "the special man" (463B, as stint 8); *singularitas / particularitas / universalitas* "singularity / particularity /
  universality" (464B–466D); *incommunicabilis / communicabilis* "incommunicable / communicable" (462D, 464B); *subsistentia*
  "subsistence" (463A); *fingere nomen* "to fashion a name" (463A); *diminutio / diminutivum* "diminution / diminutive" (467D);
  *gemma / gemmula* "gem / little gem" (467D); *declinatio* "declension" (467C); *adverbium / conjunctio* "adverb / conjunction"
  (467C); *distribuere* "to distribute" (472A); *subalternus* "subaltern" (469A, §0); *subcontrarius* "subcontrary" (470C, §0);
  *angularis / angulariter* "angular / angularly" (470D, 472B, §0); *descriptio* "description" (468C, 471B, 472C, as 7771);
  *exemplar* "exemplar" (471B); *indefinitus / infinitus* "indefinite / infinite" (471C, both as printed: *de infinitis* "about the
  infinite", the next word *Indefinitae*); *praedicativus* "predicative" (468B, for *categoricus*).
- **Negations:** every printed negative in 0024–0027 carried. 0024: s2 *quod non*; s4 *aut non*. 0025: s6 *non possunt, nisi*; s8
  *non in*; s11 *non cujuslibet*; s13 *non esset, nunquam*; s22 *non eodem*; s23 *non potest*; s24 *nunquam*; s25 *non tamen*; s27
  *nulli*; s28 *Nec*, *non potest*; s29 *non dicitur*; s30 *non in*; s32 *non subdidit*; s35 *non determinat nec*; s36 *non quod*; s39
  *aut non*, *non inesse*; s40 *non inesse*, *non est*, *non inesse*; s41 *non inesse*; s42 *nulla*; s43, s44, s45 *non est*; s48
  *neque … neque*, *ulla*, *non est* ×2, *nec … nec*; s52 *non universaliter*; s55 *nullus*, *non est*; s56 *nullus* ×2, *non eam*; s57
  *non omnis*; s58 *non ita*; s59 *non est*; s61 *non est* ×2, *nullus*, *non esse*, *non justi*; s62 *nihil*; s63 *non repugnat*, *ne*,
  *non enim*; s64 *nullus*, *non omnis*, *non illa*, *non est*, *ne*; s65 *non est*; s66 *non jam*, *nullus*, *non quidam*; s67 *Neque*,
  *non est*; s68 *nullus*, *non est*; s69 *non homo*, *non est*; s70 *non dico*, *non Socrates*, *non est*, *nisi*; s71 *nullus*, *quidam
  non*, *non omnis* ×2; s74 *non est*, *non omnis*, *non esset*; s75 *non omnis* ×2, *quidam non*; s76 *nullus*, *non omnis*, *non*
  (the adverb cited); s77 *quidam non*, *non* (cited); s78 *Nullus*, *non monstrat*, *non potius*, *neque … nec*; s79 *Nullus*, *nulla*;
  s81 *nullus*, *nec unus* ×2; s83 *nullus*, *non modo non habet*, *nec*; s84 *nec* ×2, *non modo … non est*, *nec ullus*; s85 *nullus*,
  *nec ullus*; s86 *nullus*; s87 *nec*; s89 *nullus*; s90 *non ullus*, *non unus*. 0026: lemma *non est*, *nullus*; s1 *ne*; s3
  *nullus*; s4, s5, s6 *non est*; s7 *non se*; s9 *nullus*; s10 *non est*; ⟦p4⟧ *Nullus*; ⟦p7⟧ *non est*. 0027: s5 *nullus*, *non est*;
  s8 *non est*, *nullus*; s11 *non semper*, *non possumus*, *nec … nec*; s12 *non habent*, *nihil*; s13 *non potest*; s14 *Neque*; s17
  *nullus*, *nihil*; s19 *non est*, *nullus*; s20 *nec nullus*, *nec*, *non sit*; s22 *Neque*, *nullum*; s23 *non dividant*; s24 *non
  inesse*; s26 *nullus*, *non esse*, *nihil*; s29 *non potest*, *non posse*; s31 *non est*; s32 *non poterant*; s33 *non potest*, *non
  est*, *non potest*; s34 *non est*; s37 *non possunt*, *nullus*; s38 *non est*, *nullus*; s39 *non est*; s41 *nunquam* ×2; s43 *Nec
  unquam*, *non falsa*, *non illam*; s45 *non est*; s46 *nullus*; s50 *non dividunt*, *non est*; s51 *nunquam*; s53 *non est* ×2; s54
  *nunquam*; s55 *non est* ×3, *non possunt*; s56 *non est*; s57 *nullus*; s58 *non universaliter*, *neque … neque*, *non semper*; s59
  *non est*; s68 *nullus* ×2; f02 *nullus*, *non est*. None added.
- **Running lists:** *placitum* none (39 of 40; the fortieth lies beyond 472D); *animus* 4 sites (§0 list); *non omnino* none (grep of
  0024–0027: zero).
- **Questions for the orchestrator:** (1) *medietas*: a second §0 sense, "middle" for the middle between contraries (469A–D), beside
  "mediation" (395B)? If one English is wanted throughout, "mediation" would read "if they have some mediation between them". (2) P120:
  the tsv note says *Subal.|ternae (both)* but the right bar prints no point on either printing at 600 dpi; patch the first label only,
  as filed? (3) P119 and P117 follow E11 against a clean (not worn) first-printing non-word: confirm that E11 governs a clean non-word
  as well as a worn one (P99, P101 precedent).

## Stint 10 (chunks 0028–0031; 472D–481C; 3,862 Latin words)

Pages collated word by word at the plate (300 dpi column crops; zooms at 600 dpi at 473A–B, 475A, 476A, 476D, 477A, 477D), first-printing
second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p243–p247) and second printing w2 (p239–p243) at every difference, every foot strip
read full width: **p241 (col. 472D from the lemma *Quando autem de universalibus non universaliter* to the foot: the debt from stint
9), p242 (473/474), p243 (475/476), p244 (477/478), p245 (479/480), p246 (col. 481 to 481C *… ad sequentia convertamus.*)**. Corners
read on each (471/472 … 481/482). **Foot notes: none, any layer, pp. 241–246** (checked zero). Text = TEI except P121–P130 (§2) and
the two `[sic:]` below. All five lemmata are indented italic paragraphs, each ONE paragraph where 7771 splits it (lemma-difference
list, §0). The head *DE REGULIS OPPOSITORUM.* (476D) is centred small caps, = TEI; English `## ON THE RULES OF OPPOSITES.` (as 7771).
**Owed to stint 11: p246 from the lemma *Manifestum est autem quoniam negatio una* (481C, the start of 0032) to the foot of col. 482**
(foot strip already viewed full width: no notes). ⚑ For stint 11: the plate sets NO head between 481C *convertamus.* and the lemma
*Manifestum est autem* (ours p246, left column), but 0032's frontmatter carries `heads: ["DE AFFIRMATIONE ET NEGATIONE UNA."]`. Check
whether it is one of the synthetic heads (P1–P82 class) before translating it as Migne's.

- **0030 ⟦p2⟧⟦s12⟧ 477D *Hisvero oppositas contingit in eodem*: `[sic: *Hisvero*]`.** Fused in all three copies with normal spacing
  either side (ours p244 at 300 and 600 dpi; w3 p245; w2 p241 *Hisvero*), so no printing construes and the plate has been read (P91
  differs: there w2 separated the words). Boethius's quotation of the lemma's *his vero*. English "But for those opposed to these
  [sic: *Hisvero*] it is possible in the same".
- **0031 ⟦p2⟧⟦s14⟧ 480A *Sed quod fit, inondum est adhuc cum fit*: `[sic: *inondum*]`.** Printed so in all three copies (ours p245;
  w3 p246; w2 p242), a non-word; the sense wants *nondum* (the same sentence: *quare nondum est probus qui fit probus*) or *id nondum*.
  English "But what comes to be, is not yet [sic: *inondum*] while it is still coming to be". The negative is carried (the *n* of
  *nondum* is inside the printed word; no polarity question).
- **0029 ⟦s7⟧ 476B *Nam si dicamus, homo est animal, animal quod majus est homine per hanc determinationem … contrahimus*:** no *omne*
  in any copy (ours at 600 dpi, w3 p244, w2 p240), though the argument (a universal determination at the predicate) wants *homo est
  omne animal*, and *per hanc determinationem* points at a determination not printed. An odd reading, not polarity (no negative
  involved, nothing reversed); crux only, English literal "For if we say, man is an animal, by this determination we contract
  animal…".
- **0029 ⟦s4⟧ 476A *neque enim verum est dicere omne animal omnis homo est*:** the determined predicate is set first. Rendered in the
  printed order "every animal every man is" (English cannot keep the Latin's ambiguity of subject; the order is kept rather than
  resolved). Crux only.
- **0029 ⟦s14⟧ 476C *Eisque rei notionem exemplo aperit*:** printed *Eisque* in ours and w2 p240. It construes (*eis* dative, "to
  them", the readers), so no marker; English "And to them he lays open the notion of the thing by an example". *Ejusque* ("and of
  that thing") would be the smoother text; not conjectured.
- **0030 lemma 476D *contradictorie* / first printing *contradictoria*:** see question (1). English follows the TEI ("contradictorily",
  as 7771 and Boethius's own quotation at 477A).
- **0028 ⟦s22⟧ 474B *ut est quidam homo rationalis est* and 0030 ⟦p3⟧ 479A *ut est Socrates albus est*:** a doubled *est* printed in
  all copies; *ut est* rendered as Boethius's formula "as is," ("as is, some man is rational"; "as is, Socrates is white"). Crux only.
- **0028 ⟦s28⟧ *et meliorem sententiam sponte rejecit*:** the grammatical subject is *haec sententia* (Alexander's); the sense is
  Alexander (⟦s39⟧ *Eam tamen … sponte rejecit*). English keeps the Latin's subject ("and it rejected of its own accord").
- **0028 ⟦s30⟧ *sed nigrum esse et album non esse contrarium est*:** literal "but to be black and not to be white is contrary": the
  printed *non* is carried. It agrees with the argument (the negation *not white* holds within itself the contrary *black*); not a
  polarity reversal. Crux only.
- **0028 ⟦s40⟧ *utraeque recipiendae expositiones videntur*:** "both expositions seem fit to be received".
- **0028 ⟦s44⟧ *Contraria enim sunt, quae significant*:** "For contraries are what they signify" (of *Socrates sanus est, Socrates
  aeger est*: the propositions are contrary because their significates are).
- **0028 ⟦s43⟧, 0031 ⟦s23⟧:** the TEI holds two printed sentences in one ⟦s⟧ (stops at 475C *aeger est.* and 480D *proponit.*); the
  English keeps the stop inside the one marker. 0028 ⟦s5⟧ likewise after P121.
- **0030 ⟦s18⟧ *non est oppositio contradictoria, utraeque enim falsae sunt*:** "for both are false": as printed (the point is that
  they CAN both be false, ⟦s28⟧ *possunt utraeque esse falsae*). Merely compressed; crux only.
- **0030 ⟦s12⟧ *ut non omnis homo albus est, est quidam homo albus*:** the lemma's *et quidam homo albus est* quoted without *et* and
  *est*-first; English "as not every man is white, some man is white" (lemma list, §0).
- **0030 ⟦s13⟧ *ars danda est quatenus earum inveniantur opposita*:** "an art must be given whereby their opposites may be found".
- **0030 ⟦s19⟧ *pro exspectatione auditoris*:** "according to the expectation of the hearer".
- **0031 *probus / turpis*:** "upright / base" (Boethius's moral examples: the philosopher, Sulla; 7771's lemma has *pulcher/foedus*,
  "beautiful/ugly"). *fit homo probus* "man comes to be upright". *Gallus … candidus, Aethiops nigerrimus* "a Gaul … fair, an
  Ethiopian … most black". *Sylla* "Sulla" (names ruling).
- **0031 ⟦s16⟧ *licet non invalida exempla sint posita de contrariis*:** both negatives kept ("although the examples set down from
  contraries are not invalid").
- **0031 ⟦s30⟧, ⟦s31⟧ *secundum subsistendi consequentiam*, *ad consequentiam subsistendi*:** literal (§0), "according to the
  consequence of subsisting", "to the consequence of subsisting".
- **0031 ⟦s34⟧ *in his libris quos de Categoricis Syllogismis composuimus*:** "in those books which we composed *On Categorical
  Syllogisms*". ⟦s35⟧ *in Analyticis* "in the *Analytics*"; *collectio* "inference" (with *colligere* "to infer", §0). ⟦s31⟧
  *Praedicamentorum liber* "the book of the *Predicaments*".
- **0031 ⟦s36⟧ *negationis universalis et particularis affirmationis vim*:** chiastic against *affirmatio et negatio* (Syrianus's
  pairing: indefinite affirmation = particular, indefinite negation = universal); rendered in the printed order.
- ***non omnino* (four sites, all 0031, each by sense per the C13 ruling):** 480D ⟦s23⟧ *non omnino de tota universalitate negat* "does
  not altogether deny about the whole universality"; 480D ⟦s25⟧ *Dico autem quoniam nec omnino quotiescunque dictum fuerit … mox
  significat* "But I say that not at all, whenever it has been said …, does it forthwith signify"; 481A ⟦s28⟧ *non omnino significat*
  "it does not altogether signify"; 481A ⟦s30⟧ *non omnino est universalis negatio* "there is not altogether the universal negation".
  Logged for the blind read's *non omnino* sweep.
- **Running lists:** *placitum* none (39 of 40; the fortieth lies beyond 481C); *animus* none (§0); *mens* one (474C, §0).
- **New markers:** `[sic: *Hisvero*]` (0030 ⟦s12⟧), `[sic: *inondum*]` (0031 ⟦s14⟧). No `[cj:]`, no `[d:]`. Every other non-word in
  the TEI has the plate or a construing printing behind it (P121–P130), and no paraphrase misnames its lemma.
- **Glossary rows (propose for §0):** *probus / turpis* "upright / base" (475B, 479B–480A); *fieri* (of becoming upright) "to come to
  be" (480A); *angustus* "narrow" (476A, P126); *contrahere* "to contract" (476B); *risibilis / risibile* "risible" (476A, §0);
  *rationalitas* "rationality" (474A, §0); *ambulatio* "walking" (474D, §0); *imaginatio* "imagination" (480C); *incongruus*
  "incongruous" (480C); *collectio* "inference" (481C); *definitus* (of a negation) "definite" (481A); *nebula argumentorum* "clouds
  of arguments" (479B); *ars* "art" (478A); *exspectatio auditoris* "the expectation of the hearer" (478B); *Gallus / Aethiops* "a
  Gaul / an Ethiopian" (479C–D); *candidus* "fair" (479D, against *albus* "white").
- **Negations:** every printed negative in 0028–0031 carried. 0028: lemma *non universaliter*, *non sunt*, *non universaliter* ×2, *non
  est*, *non universale*; s1 *non modo*; s2 *non universaliter neque*, *non sunt*; s3 *non addidit neque*, *non de*, *neque … neque*,
  *non etiam*; s4 *Non enim*; s5 *non universaliter*, *non est* ×2; s6 *non universaliter*, *non eum*; s7 *neque … neque*, *non sunt*;
  s8 *non habent*; s9 *non particularitatem*, *non etiam*; s10 *neque … neque* ×3; s11 *neque … neque* ×2; s12 *non sunt*, *non
  habent*, *non sunt*, *non est*; s13 *non esse*, *non habent*, *non esse*; s14 *non adjecit*, *non habere*, *non etiam*; s15 *non
  universaliter nec*, *non sunt neque*; s16 *non … volebat*, *non esse* ×2, *non universaliter*, *non addidit*, *nihil*, *non habent*,
  *non sunt*; s17 *non sunt*; s19 *non habent*, *non est*; s21 *nihil*; s22 *non est*; s23 *non sunt*; s24 *nihil*, *non est*; s25 *non
  est*, *nullus*; s26 *non ambulat*, *non ad*; s27 *nihil*; s28 *non tamen*; s29 *non est* ×2; s30 *non est* ×2, *non esse*; s31 *non
  semper*, *non ambulat*, *nullum*; s32 *nihil*, *non esse*, *non universaliter*; s34 *non probant*; s35 *non … abhorrere*; s36 *non
  universaliter*, *non sunt*, *non est*; s40 *non est* ×3, *etiam non est*; s42 *nihil*; s43 *Non tamen*, *neque … neque*; s45 *non
  necesse*; s46 *non significarent*; s47 *non est*, *nulla … neque … neque*. 0029: lemma *non est*, *nulla*; s2 *non oportere*; s4
  *neutrum*, *nunquam*, *neque enim*; s5 *non potest*; s7 *non solum*; s10 *non potest*; s11 *Non … sed*; s12 *non est* ×2; s13 *non
  est*, *neque enim*. 0030: lemma *non universaliter*, *non omnis* ×2, *nullus* ×2; s1 *non esse universaliter*, *non universaliter*
  ×3, *non tamen*, *non est*, *non omnis*; s2 *non universaliter* ×2, *non omnis* ×2; s3 *nullus* ×2; s4 *non universaliter* ×2; s10
  *non est* ×2, *nullus*; s11 *non est*; s12 *non omnis*; s14 *non contrarie, neque*; s15 *nullus* ×2, *non est* ×2, *non omnis*; s17
  *neque … neque*; s18 *nullus*, *non est*; s19 *non est*, *nec*; s20 *nec*; s21 *non omnis*, *non est*; s23 *non est*, *non omnis*;
  s24 *non est* ×2, *non omnis* ×2; s26 *neque … neque*; s27 *nullus*; s28 *nullus*, *non opponuntur*; s30 *nullus*, *non est*; s31
  *nullus*; ⟦p3⟧ *non est*; ⟦p4⟧ s6 *nullae*, *non est*, *nulla*. 0031: lemma *non universaliter*, *non haec*, *non est* ×2, *non
  probus*, *non est* ×2, *nemo*, *neque … neque*; s1 *non universaliter*, *non semper*; s2 *non est*, *non posse*; s5 *non est* ×2; s7
  *non est*; s8 *non est*; s11 *non sint*; s12 *Nihil*, *neque enim*; s13 *nihil*, *non est*; s14 *inondum* (as printed), *nondum*;
  s15 *non est*; s16 *non est*, *non invalida*; s17 *Nihil*, *non semper*; s18 *non est*, *nemo*; s19 *non est*; s20 *non est* ×2,
  *nullus*; s21 *non est* ×2, *nullus* ×2; s22 *non est*, *nullus*, *neque … neque*; s23 *nullus* ×2, *non est*, *non omnino*; s24 *non
  est*, *non fuerit*, *non significat*; s25 *nec omnino*, *non est*, *nullus*; s26 *nullus*, *non est*; s28 *non est*, *non omnino*,
  *nullus*, *non … continet*; s30 *non omnino*, *non convertitur*, *non sunt*; s31 *non convertuntur*, *non sunt*, *neque … neque*,
  *non est*, *nullus*, *non convertuntur*; s32 *neque … tantum*, *non est*, *nullus*; s35 *non posse*; s36 *nunquam*, *non
  colligere*; s37 *nihil* ×2. None added.
- **Questions for the orchestrator:** (1) 476D lemma: the FIRST printing sets *contradictoria* (ours p243 at 600 dpi, w3 p244: a clear
  final *a*); w2, the TEI, 7771 and Boethius's own quotation at 477A have *contradictorie*. *contradictoria* gives no clean
  construction (no noun for it to agree with; an ablative "by contradictory [opposition]" is strained). Nothing filed: the TEI already
  holds the construing reading, and a patch toward the first printing would put a non-construing word into the base text. Confirm
  that E11 (follow the printing that construes) outranks the base-text rule here, i.e. TEI kept, crux only? (2) 0032's head *DE
  AFFIRMATIONE ET NEGATIONE UNA.* has no plate behind it at 481C (above): stint 11 to confirm and, if synthetic, patch as P1–P82.

## Stint 11 (chunks 0032–0034; 481C–488B; 2,751 Latin words)

Pages collated word by word at the plate (300 dpi column crops; zooms at 600 dpi at 481D, 483B, 483C, 484A, 484C, 485A), first-printing
second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p248–p250) and second printing w2 (p244–p245) at every difference, every foot strip
read full width: **p246 (col. 481C from the lemma *Manifestum est autem quoniam negatio una* + col. 482: the debt from stint 10), p247
(483/484), p248 (485/486), p249 (upper half: 487A–B, 488A–B, above the full-width rule and the head *LIBER TERTIUS.*)**. Corners read on
each (481/482 … 487/488). **Foot notes: none, any layer, pp. 246–249** (checked zero). Text = TEI except P131–P138 (§2). All six
lemmata are indented italic paragraphs, each ONE paragraph (lemma-difference list, §0).
**Owed to stint 12: p249 below the rule and the full-width head *LIBER TERTIUS.* (cols 487C–D under the head, then 488C–D: chunk
0035)**; foot strip of p249 already viewed full width: no notes.

- **THE 0032 HEAD (standing heads ruling).** *DE AFFIRMATIONE ET NEGATIONE UNA.* IS printed, as a centred small-caps head, at **484A**
  (ours p247 right column, w3 p248, w2 p244): after *… affirmatio enim haec falsa est, vera negatio.* and before the lemma *Una autem
  affirmatio et negatio est*. That is exactly where the TEI sets it (the `## ` line closes 0032, before 0033's lemma). Stint 10 was
  right that no head stands at 481C before *Manifestum est autem*; the frontmatter `heads:` entry belongs to 0032 because the head
  is the last thing in it. **Verdict: printed where the TEI puts it → translated** (`## ON ONE AFFIRMATION AND NEGATION.`, 7771's
  English for the same head); no patch. (0033's chunk heading will read as the head's continuation; not a defect.)
- **Book III head.** *LIBER TERTIUS.* is printed full-width on p249 below a rule that closes Book II at 488B (*… fastidiosam
  longitudinem terminemus.*, atop the right column), then the text resumes at the foot of col. 487: = TEI (the 488B→487 descent of
  stint 1's anchor check, confirmed at the plate). 0034 carries `## BOOK THREE.` and the anchor-only ⟦p3⟧ [0487] as printed (0014
  precedent for Book II); the Book III text itself is 0035's. The running head on p249 prints *BOETI* (single I; ours and w3).
- **0032 ⟦p2⟧⟦s5⟧ 482A *oppositas quoque contradictoriae negationes habere dissimiles*:** *contradictoriae* (all copies) cannot agree with
  *negationes* (acc.); read either as the æ-spelt adverb (7771's *contradictorie*) or an agreement slip. English "that they also have
  the contradictory negations opposed to them dissimilar": the adjective carries either sense. Crux only (Pattern 9, no English
  exponent). The same printed form at 482D ⟦s14⟧ (*particulares in oppositione contradictoriae constituuntur*, nominative plural with
  *particulares*: "particulars are set up in opposition to these as contradictories"), at the 483A lemma and at 483B ⟦p4⟧⟦s1⟧
  (dative with *uni negationi*: "to one negation, a contradictory one"; "but to a contradictory one"). Each construed as it agrees.
- **0032 ⟦p2⟧⟦s10⟧ *aut subjectum alterum mutatura est, aut praedicatum*:** "it will change either the subject to another, or the
  predicate" (*alterum* predicative with *subjectum*; *mutatura* agrees with the second *negatio*).
- **0032 ⟦p2⟧⟦s14⟧ *praeter unam negationem esse non posse*:** "that of one affirmation there cannot be anything besides one negation"
  (one *non*, carried; "anything" supplies the unexpressed subject of *esse*). The *ut in universali universaliter affirmativa … in
  universali particulariter negativa praedicetur* clause is loose as printed; rendered in its order, no repair.
- **0032 ⟦p4⟧⟦s5⟧ *nunc autem contradictionem non illam proprie, sed communiter de his dixit quae sunt oppositae*:** "but now he has
  spoken of contradiction not as that one properly, but commonly, of those which are opposite".
- **0032 ⟦p4⟧⟦s11⟧ *memorans quare oppositio et quando una semper sit vera*:** verbless after *oppositio* as printed; "recalling why the
  opposition and when one is always true".
- **0032 ⟦p4⟧⟦s13⟧ *si ea quae non sunt naturaliter praedicentur*:** "if those things are predicated which are not naturally" (sc. in
  the subject, as the next clause says of whiteness); literal. ⟦s15⟧ *ut est, quidam homo albus est*: "as is, some man is white" (stint
  10's formula for *ut est* + example; here the plate's comma after *est*). The first printing sets *subcontrariæ. ut est.* (ours, w3;
  worn points, lower case after), w2 *subcontrariæ ut est,*; TEI *subcontrariae, ut est,*: kept, crux only (no sense at stake).
  ⟦s18⟧ *ut quoniam impossibile est hominem lapidem esse.* ends with a stop, the *ut* clause without its example (which follows as
  ⟦s19⟧): rendered as two sentences, the first a fragment, as printed.
- **0033 ⟦p2⟧⟦s3⟧ *Una enim propositio sic fit: Nunc hoc dicit, una propositio est quae …*:** as printed ("For one proposition comes
  about thus: Now he says this, that proposition is one which …").
- **0033 ⟦p2⟧⟦s7⟧ *ad unam quodammodo collectionem totius propositionis ordo perducitur*:** *collectio* here is the literal gathering
  of the many into one (the unity of a universal), not the logical "inference" of §0: rendered "is led through to one gathering, in a
  way" (the §0 *colligere* row's provision for literal gathering).
- **0033 ⟦p4⟧⟦s2⟧ *Quare hoc nomen homo, licet plura sint quae significet, tamen quoniam conjuncta in unum quodammodo veniunt corpus.***
  A fragment (no main clause after *quoniam*), stop printed after *corpus* and capital *Et* after it in all three copies (ours p248,
  w3 p249, w2 p245): rendered as a fragment. ⟦s3⟧ runs on: "And joined they bring about one something out of themselves; when it has
  been said so, … it is manifest that that name signifies the one which all those, joined, bring about".
- **0033 ⟦p4⟧⟦s1⟧, 0034 ⟦p2⟧⟦s2⟧ *homo significat animal, … rationale, … mortale*; *animal rationale, mortale*:** the cited word "man" in
  quotation marks (convention 1); its significates and the compound left unquoted ("animal rational, mortal", Latin order kept, as
  the point is the joining of the three).
- **0033 ⟦p5⟧–0034 *tunica*:** "tunic" unquoted in the examples (*tunica est alba* "tunic is white", house style for example
  propositions); *homo equus* "man horse" (7771's English "a man horse"). 0034 ⟦s6⟧ *sub uno accentu legendum … non discrete
  pronuntiandum homo et rursus equus, sed homo equus*: "must be read under one accent, not pronounced separately, man and again horse,
  but man horse" (no hyphen added).
- **0034 ⟦s11⟧ Herminus:** *Quod ait Aristoteles: Sin vero … nec una negatio, ut in eo, inquit, quod est, homo gressibilis est* — no
  main verb for *Quod ait Aristoteles*; rendered as printed ("What Aristotle says: … as in that, he says, which is, man is walking").
  *gressibilis* "walking" (as 0016's *gressibile* "walking"); *bipes, quadrupes, multipes* "two-footed, four-footed, many-footed";
  *pedes habens* "having feet".
- **0034 ⟦s14⟧ *Sed sententia Aristotelis omnino non sequitur*:** *sententia* read as ablative ("by the view of Aristotle it does not
  follow at all": Herminus's "one out of all these" does not follow on Aristotle's account, as the *neque enim* clause explains); the
  nominative ("Aristotle's view does not follow") gives no sense. A case reading, not a conjecture; *omnino non* "not … at all" logged
  for the *non omnino* sweep (C13 ruling: it is the reversed order, "not at all" by sense).
- **0034 ⟦s17⟧ *Ajax se perimit, et Telamonis Ajacem filium, et Oileum, demonstrat*:** *Oileum* read as the adjective *Oileus* ("the
  Oilean" [Ajax]) rather than the father Oileus, since the sentence is about two Ajaxes; English "it points out both the son of
  Telamon, Ajax, and the Oilean". *perimere* "kill" here (of Ajax), against 0032 ⟦s13⟧ *se perimunt* "destroy each other" (of
  propositions): by sense, logged.
- **0034 ⟦s21⟧ *Brutus consulatum primus instituit sub rege Tarquinio*:** "Brutus first instituted the consulship under King Tarquin"
  (*Tarquinio* "Tarquin", names ruling). The historical oddity (the consulship followed Tarquin's expulsion) is a fact outside the
  text: crux only (421B ruling). The negation *Brutus consulatum non primus instituit* "Brutus did not first institute the consulship"
  (*non* on *primus instituit*, carried). *etiam affirmatio definite vera est* "also the affirmation is definitely true".
- **0034 ⟦s23⟧ *Franci Gothos superabunt*:** "the Franks will overcome the Goths" (accusative *Gothos* fixes the object; the negation
  *non superabunt* carried).
- **0034 ⟦s20⟧ *Nunc autem determinat haec quae … dixerat, non de omni tempore, sed de solis tantum praeterito et praesenti, quemadmodum
  se … habent disseruisse*:** the accusative + perfect infinitive depends on *determinat*: "he determines that these things …, how
  they stand in truth and falsity, he has discoursed not about every time, but only about the past and the present alone".
- **0034 ⟦s27⟧ *secundi voluminis seriem longius extraximus*:** "we have drawn out the series of the second volume rather long"
  (*volumen* "volume" = Book II); *fastidiosam longitudinem terminemus* "let us bring the tedious length to an end".
- **Worn or spattered marks, TEI kept, crux only:** 481D *contradicit illa* (worn *t*, no mark); 482B *aufe rt* (a slipped space in
  *aufert*, TEI right); 483B *quo:iam* (= *quoniam*, the *n* worn; w3 clear); 483B *Contiariæ* (= *Contrariae*, worn *r*); 484A
  spatter beside *natura,* and *falsa est,* reading as semicolons on ours (w3 p248: commas = TEI); 485A *mortale:* (ours spatter; w3
  p249 a point = TEI); 486B *junctum. quoniam* and 486C *positum. ex quibus* (first-printing points, lower case after; w3 a comma at
  the first; TEI commas already); 486A *significa s* (worn *n*); 488A *atque hoc cat* (= *est*, worn *s*, ours and w3 p250).
- **Lemma differences vs 7771:** six lemmata logged in §0 (481C, 483A, 484A, 485A, 485B, 485D–486A) with Boethius's quotations.
- ***non omnino* / *omnino*:** no *non omnino* site in 0032–0034. One *omnino non*: 486D 0034 ⟦s14⟧ "does not follow at all" (above).
  *nihil omnino* "nothing at all" ×4 (0034 ⟦s1⟧, ⟦s5⟧, ⟦s6⟧, ⟦s18⟧).
- **Running lists:** *placitum* none (39 of 40; the fortieth lies beyond 488B); *animus* / *anima* / *mens* none (§0).
- **New markers:** none. No `[cj:]`, `[sic:]` or `[d:]`: no printed negative reverses its clause, no paraphrase misnames its lemma,
  and every non-word in the TEI has the plate or a construing printing behind it (P131–P138).
- **Glossary rows (propose for §0):** *particularitas / universalitas* "particularity / universality" (484C); *humanitas* "humanity"
  (484D); *collectio* (literal) "gathering" (484C, above); *corpus* (of significates joined) "body" (485A); *species substantiae*
  "species of substance" (485B); *tunica* "tunic" (485B); *gressibilis* "walking" (486C); *pedes habens* "having feet" (486C);
  *accentus* "accent" (486B); *discrete pronuntiare* "pronounce separately" (486B); *caligo* "fog" (486D); *exitus* "outcome"
  (488A); *volumen* "volume" (488B); *definite* "definitely" (487A); *vernum tempus* "spring time", *autumnus* "autumn" (487A–B);
  *angulariter* "angularly" (483D, 484B, as *angularis* "angular").
- **Negations:** every printed negative in 0032–0034 carried. 0032: lemma *non universaliter*, *non est*, *non opposita*, *non omnis*,
  *nullus*, *non est*; s1 *non semper*; s2 *non idem*; s3 *non est*; s4 *nullus*; s6 *nullus*, *non est*; s9 *non est dubium quin*; s11
  *non sunt*, *non opposita*; s12 *non est* ×2; s13 *non erunt*, *neque enim*; s14 *non posse*, *non est*, *non omnis*, *nullus*, *non
  universaliter* ×2, *non est*; s15 *non omnis*, *nullus*; s16 *non universaliter*, *non est*; ⟦p3⟧ *non omnis*; ⟦p4⟧ s1 *non
  quolibet*; s3 *non enim*; s5 *non omnis*, *non illam*; s6 *non semper*; s10 *non possunt*; s13 *non sunt*, *non inest*; s14 *nullus*;
  s15 *non est*; s16 *nullus*; s19 *nullus*. 0033: lemma *non similiter*, *non omnis*, *non est*, *nullus*; s2 *non plurimas*, *nec …
  nec*; s3 *neque … neque*; s4 *non de uno*; s6 *nulla*; s7 *non ad*, *non tunc*; s9 *non omnis*, *non est*, *nullus*; s10 *non unum*,
  *non est*, *nec*; ⟦p3⟧ *non est* ×2, *neque*; ⟦p4⟧ s1 *non possit*; s4 *nequeat*, *nec possint*, *non est*; s5 *non faciat*, *non
  possit*; ⟦p5⟧ *non est*, *nec*, *Nihil*, *nihil*; ⟦p6⟧ s1 *non una*, *non est*; s2 *nihil*; s3 *non similes*; s5 *non unum*; s6 *non
  est*, *non erit*. 0034: lemma *nihil*, *neque enim*, *nec*, *non universaliter*, *non est necesse*; s1 *non eam*, *nihil omnino*; s3
  *non veniunt*; s4 *Neque … potest*; s5 *non eam*, *nihil est*, *nihil omnino*; s6 *neque enim*, *non discrete*, *nihil omnino*; s8
  *neque … neque*; s9 *non erit*; s11 *non est* ×2, *nec*; s13 *non multa*; s14 *omnino non*, *neque … nec*; s15 *non pedum*; s16 *ne
  diutius*; s17 *non potest*; s18 *nihil omnino*; s20 *non de omni*; s21 *non idem*, *non primus*; s22 *non est*; s23 *non eodem*,
  *non superabunt*; s24 *nullus*, *non modo*; s26 *non definita*. None added.
- **Question for the orchestrator:** P136 484C: the first printing's worn *universali·as* is filed toward its own legible reading
  *universalitas* (base-text rule; the parallel *universalitas ipsa* at 484C ⟦s4⟧), not toward w2's reset *universalis* (which also
  construes). Confirm, or rule that a worn first-printing sort yields to w2 even where w2 prints a different word (P128 differed: there
  w2 restored the same word).

## Stint 12 (chunks 0035–0036; 487B–498B; 4,662 Latin words)

Pages collated word by word at the plate (300 dpi column-quarter crops; zooms at 600 dpi at 489A, 490C, 490D, 491A, 493A, 493C, 493D,
495C, 496A, 496B), first-printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p250–p254) and second printing w2 (489/490 ABSENT;
(column + 3)/2 from 491: p247–p249) at every difference, every foot strip read full width: **p249 (lower half: 487B–D and 488B–D under
the head *LIBER TERTIUS.*, the debt from stint 11), p250 (489/490), p251 (491/492), p252 (493/494), p253 (495/496), p254 (col. 497
whole and 498A–B to *dicens:*)**. Corners read on each (487/488 … 497/498; p250 signature *PATROL. LXIV. 16*). **Foot notes: none, any
layer, pp. 249–254** (checked zero). Text = TEI except P139–P150 (§2). **Owed to stint 13: p254 from the 498B lemma *Utrumlibet enim
nihil magis sic vel non sic se habet, aut habebit.* to the foot of 498D (chunk 0037)**; foot strip of p254 already viewed: no notes.

- **How Book III opens.** Below the full-width rule and *LIBER TERTIUS.* (p249), the text begins at once with Boethius's own
  prooemium, in roman (no lemma, no further head): *Ea quae hujus libri series continebit exponere altioris pene tractatus est …*
  (the two editions, *gemino ordine commentationis*; then categorical/conditional, necessary/contingent propositions, chance, free
  choice and possibility among Peripatetics, Stoics and Epicureans). It runs as ONE printed paragraph to 495A *… studio
  praetermittemus.* (3,220 words, kept whole as the C1 procedure requires). Translated as printed, no commentary of ours. 0035
  carries the chunker's heading `## BOOK THREE. (cont.)` (0001/0003 precedent); 0034 holds `## BOOK THREE.` and the anchor-only [0487].
- **THE 0036 HEAD (standing heads ruling).** *DE FUTURIS CONTINGENTIBUS.* IS printed, centred small capitals, at 495A–B (ours p253 left
  column, w3 p254, w2 p249), after *… atque ideo illa studio praetermittemus.* and before the lemma *In singularibus vero*: exactly
  where the TEI sets it (head of 0036). **Verdict: printed where the TEI puts it → translated** (`## ON FUTURE CONTINGENTS.`, 7771's
  English for the same head); no patch.
- **`[cj:]` 490D 0035 ⟦s57⟧ (POLARITY: a dropped negative the argument requires).** The plate prints *Nobis quidem quid eveniat ignotum
  est, notum vero naturae non enim hoc naturaliter, sed casu evenit* (ours p250 at 300 and 600 dpi, w3 p251: no mark of any kind after
  *naturae*, a wider space; w2 lacks the leaf). As printed it says the outcome of my seeing a friend today is "known to nature". The
  passage says the opposite three times: ⟦s54⟧ present or past things seem uncertain *solum nobis ignorantibus, non naturae* (only to
  us); ⟦s55⟧ the stars' number is unknown to us *naturae vero notissimum*; ⟦s56⟧ *Sed non ita* — the future contingent is NOT so;
  ⟦s57⟧'s own *non enim hoc naturaliter, sed casu evenit* gives the reason it is not known to nature; and ⟦s58⟧ draws the conclusion
  that such propositions are referred *non modo ad nostram, sed ad naturae ipsius notitiam* to an uncertain outcome. 0036 ⟦p2⟧⟦s9⟧–⟦s11⟧
  then contrasts the dated *Socrates morietur cras*, uncertain to us but *Naturae autem incertum non est*, as NOT contingent. A second
  *non* has dropped (haplography of *naturae non, non enim* is the simplest account; no witness prints it). The printed words carry the
  fault: English "but known to nature [cj: *notum vero naturae*; read *notum vero naturae non*, "but not known to nature"] for this does
  not happen naturally", no point supplied (none printed). Class: polarity by effect (C13/C14 rulings), the argument requiring a
  negative the plate lacks.
- **`[cj:]` 495B 0036 ⟦p1⟧⟦s5⟧ lemma (POLARITY: a printed negative reversing its own clause).** The lemma prints *et si non est,
  mentitur: et si non mentitur, non est* (ours p253, w3 p254, w2 p249: all three, so Migne's in both printings). *si non mentitur, non
  est* "if he does not lie, it is not" reverses the conditional the sentence is building (if it is not white, the affirmer lies; if he
  lies, it is not): Boethius's own quotation of the lemma a column later, 497B ⟦s37⟧, prints *et si mentitur, non est*, and 7771's lemma
  (0013 ⟦p7⟧⟦s2⟧) prints *et si mentitur, non est*. English "and if he does not lie [cj: *si non mentitur*; read *si mentitur*, "if he
  lies"], it is not". A lemma difference too (logged in §0); the bracket is the polarity class, not a harmonization: the printed
  English stands.
- **0035 ⟦s14⟧ *Omnis enim multitudo, horum alterum retinet in natura*:** the comma between subject and verb is printed (ours p249);
  kept ("For every multitude, retains one of these in nature").
- **0035 ⟦s20⟧ *hodie me non esse lavandum, Nihil enim*:** comma + capital printed (ours p250 at 600 dpi, w3 p251; = TEI); kept, "…not to
  be washed today, For in no way will…" (stint 1's 397C precedent for a capital as printed). *Nihil* adverbial ("in no way … more").
- **0035 ⟦s22⟧ *ex rerum veritate et falsitate colligitur*:** *colligere* in the ruled sense, "is inferred" (the nature of the proposition
  is concluded from the things). Also 492D ⟦s82⟧ *judicio et examinatione collegerit* and 493A ⟦s86⟧ *judicatione collegerit* "has
  inferred": what judgement concludes, not a literal gathering.
- **0035 ⟦s23⟧ *tantum inesse significent*:** "signify only to be in" (the infinitive kept; *inesse* as §0).
- **0035 ⟦s29⟧ *quod factum est, non est non factum, et quod est non factum, nondum factum est*:** both negatives carried ("is not
  not-come-about"; "what is not-come-about has not yet come about"), hyphens to show *non factum* as one predicate.
- **0035 ⟦s32⟧ *definitam quoque … habere necesse [0489D] est*:** the anchor falls before the final *est*; English puts [0489D] at the
  end of ⟦s32⟧ (word order; the anchor stays in its sentence).
- **0035 ⟦s39⟧ *quae enim evenerunt, non evenisse non possunt*:** double negative carried ("cannot have not happened").
- **0035 ⟦s41⟧ *in physicis tractavimus* (lower case) "we have treated in physics"; ⟦s68⟧ *in Physicis probant* (capital) "they prove in
  the *Physics*"** (Aristotle's book, title convention). As printed.
- **0035 ⟦s49⟧–⟦s50⟧:** the accusative + infinitive of ⟦s49⟧ and *Ut autem … fieri non posse* of ⟦s50⟧ hang on ⟦s48⟧'s *Perspicuum ergo
  est*; rendered "But in futures, that …"; "But that …" without repeating the main verb. ⟦s50⟧ carries the plate's two stops (P139,
  P140) inside one ⟦s⟧.
- **0035 ⟦s50⟧ *rursus definite non invenire non est necesse*:** both negatives carried ("again definitely not to find, is not
  necessary"); *quod non est verum me non invenisse* "that it is not true that I did not find him".
- **0035 ⟦s62⟧ *et quomodo contingit ea fieri, vel non fieri*:** "and of whatever way it happens that they come about, or do not come
  about" (*quomodo* with *utriuslibet*); *monstrativum est naturae instabilis* "is indicative of a nature unstable" (*monstrativus*,
  new); *obluctatio* "resistance". The TEI keeps *Ingreditur autem …* inside ⟦s62⟧ after a printed stop; English keeps the stop.
- **0035 ⟦s65⟧** *idcirco illum aegrum esse moriturum, utrumlibet … esse judicandum est*: "must it for that reason be judged that that
  sick man's being about to die is either-way"; *Nec si* negates *judicandum est* (carried as "Nor, if …, must it … be judged").
- **0035 ⟦s67⟧ *liberi arbitrium judicii*:** "the choice of free judgement" (the printed inversion of *liberum judicii arbitrium*; not
  corrected).
- **0035 ⟦s80⟧–⟦s81⟧ *Et sicut … levia sursum meant. Et haec natura fieri nullus dubitat, ita quoque …*:** the *sicut* clause stops
  (all three copies) before its *ita*, which comes in the next sentence: rendered as printed, ⟦s80⟧ a fragment.
- **0035 ⟦s89⟧ *Esse enim commune nobis est cum caeteris animantibus sola ratione disjungimur.*:** two clauses with no mark between
  them in all three copies (ours p252, w3 p253, w2 p248): carried without a mark, "For to be is common to us with the other living things
  we are disjoined by reason alone."
- **0035 ⟦s90⟧ *cur dubitemus ratione uti, hoc esse quod uti judicatione?*:** the *hoc esse A quod B* ruling: "why should we doubt that
  what is to use judging is to use reason?"
- **0035 ⟦s92⟧ *Melius igitur peripatetici nostri et casum … dantes, … et liberum quoque arbitrium, neque in necessitate, … sed in
  electione judicationis et voluntatis examinatione posuere*:** *posuere* governs *liberum arbitrium*; English "did our Peripatetics,
  granting both chance … and free choice too, place it neither in necessity …" (a resumptive "it" for the long object). *electio*
  "choice" (7771's row) beside *liberum arbitrium* "free choice": kept, though the two English words meet ("free choice … in the
  choice of judging"); a departure ("election") is for the orchestrator if wanted.
- **0035 ⟦s94⟧ *Illi enim diffiniunt*:** *Illi* = the Stoics (the sentence refers the possible *ad nostram possibilitatem*, against
  ⟦s96⟧ *Peripatetici autem … in ipsa natura*). ⟦s97⟧ then names the Stoics as the authors of the fate doctrine contrary to the
  Peripatetic view: as printed.
- **0035 ⟦s99⟧ *Sed si ita est hoc, quod non fiat, non potest permutari*:** literal, "what may not come about cannot be changed" (the
  subjunctive kept; sense: what fate rules out is unalterable). Crux only.
- **0035 ⟦s101⟧ *et in utraque parte facere*:** *facere* with no object is odd (perhaps *jacere* "to lie"); a word that construes
  loosely ("and to act on either part"): crux only, no conjecture (C13 limit).
- **0035 ⟦s102⟧ *Atque ideo determinatam eventus constantiam non habere, quodni …*:** the infinitive continues ⟦s101⟧'s *id est
  aequaliter se habere*; a fragment as printed.
- **0035 ⟦s104⟧ *Neque enim esset firmam rectitudinem … constituere*:** *esset* + infinitive "it would be possible"; *significantia*
  "significance" (new, kept apart from *significatio* "signification").
- **0035 ⟦s108⟧** *integra ratiocinandi norma dijudicat* "the entire norm of reasoning discerns" (*dijudicare* "to discern", new).
- **0035 ⟦s110⟧ *propositam hypotheticarum enuntiationum vim naturamque*:** printed *propositam* (all copies; perhaps *propriam*, cf.
  ⟦s109⟧ *vim propriam*); construes ("the proposed force and nature"): crux only. Examples *si homo est, animal est … si lapis est,
  animal non est* "if man is, animal is … if stone is, animal is not" (house style).
- **0035 ⟦s113⟧ *aut singularis significatio affirmativa singularem negationem … perimebant*:** singular subject, plural verb, as printed
  (English "destroyed" cannot show the number). ⟦s114⟧ *Et in his una vera semper, altera falsa reperiebat*: active with no subject
  (perhaps *reperiebatur*); rendered "it found", crux only.
- **0035 ⟦s122⟧ *Igitur in contingentibus et futuris sicut ipsum esse et non esse instabile est.*:** the *sicut* clause stops; *Ita
  quoque* comes two sentences later (⟦s124⟧). Fragment as printed.
- **0035 ⟦s126⟧ *quae cum … nota non sit, nec hoc ipsum … agnoscitur, atque ideo illa studio praetermittemus*:** anacoluthon (the
  *cum* clause runs into *atque ideo*); as printed. *studio* "on purpose".
- **0036 ⟦p2⟧⟦s7⟧ 495C *pugnaturus non est, Non autem*:** ours shows a comma-like mark (a spattered point); w3 p254 and w2 p249 a clear
  point = TEI stop. Kept; crux only.
- **0036 ⟦p2⟧⟦s14⟧ *ut quod possum et velle et non velle*:** *quod* read as "since" ("as, since I can both will and not will").
  ⟦s15⟧ *Ex possibilitate, quod cum …* "From possibility, in that, since …".
- **0036 ⟦s18⟧ *verum dicere uterque non potest*:** "both cannot say the true" (as the lemma's *utraeque … non erunt simul* "both will
  not be at once"; the sense is "not both").
- **0036 ⟦s22⟧ *Quod si nihil datur in hujusmodi rebus, id est contingentibus instabile, … provenire*:** *instabile* agrees with
  *nihil*: "But if nothing unstable is granted in things of this sort, that is, contingents, to arise …".
- **0036 ⟦s26⟧:** the long accusative + infinitive (the content of the hypothetical) precedes *ordine monstrat*; rendered in the printed
  order ("… that all things come about from necessity, …, shows in order, and, this posited, …").
- **0036 ⟦s31⟧ *et omne necesse est, aut esse, aut non esse, quod vel affirmatio ponit, vel negatio perimit*:** commas as printed:
  "it is necessary also for everything, either to be, or not to be, what either the affirmation posits, or the negation destroys".
- **0036 ⟦s50⟧ *Quod si rursus res non sit, id quod potest dicere, falsa negatio sine ulla dubitatione, illa negatio falsa est …*:** the
  sentence does not run cleanly (all copies); rendered clause by clause as printed, no repair.
- **0036 ⟦s52⟧ *Quare rerum necessitati falsitas utraque convertitur*:** "each falsity" (of affirmation and of negation); the next
  clauses speak of truth too (perhaps *veritas falsitasque utraque*): crux only.
- **0036 ⟦s53⟧–⟦s54⟧:** the *Quod si … positum est autem …* protasis ends at a stop; *Nihil sit casu …* (subjunctive) follows as its own
  sentence: "Let nothing be by chance …".
- **0036 ⟦s56⟧ *Si enim facta sunt, non fieri potuerunt*:** "they could have not come about" (*non* with *fieri*, as the closing *potui
  non facere* "I could have not done it"): carried.
- **Worn marks, TEI kept, crux only:** 490A *non-fiant* (a spatter between the words); 491A *sed* at the head of p251 (worn ascender,
  ours and w3 read *seu*; w2 *sed*); 489B *sunt,' sin* (spatter); 493A *faci·t* (worn *i*); 493D *non* (worn *n*) before *pertinentibus*;
  494B *pe·imebant* (worn *r*).
- ***non omnino* / *omnino*:** one site. 495D 0036 ⟦p2⟧⟦s8⟧ *Illae enim superiores omnino contingentes non sunt* "For those above are not
  contingent at all" (*omnino … non*, the reversed order: "not at all" by sense, as 0034 ⟦s14⟧). No *non omnino* site.
- **Running lists:** *placitum* none (39 of 40); *animus* 2 "mind", *anima* 1 "soul" (§0).
- **Glossary rows (propose for §0):** *sensa* "thoughts" (487B, as 7771 313B); *commentatio* "commentation" (487C, §0 stint 6);
  *editio prior / secunda* "the prior / second edition" (487C); *categoricus; praedicativus* "categorical; predicative" (487C–D, with
  the Greek carried); *nodus atque ligamen* "knot and tie" (487D); *sempiternus* "everlasting" (487D, 7771); *immutabilis;
  immutabiliter* "unchangeable; unchangeably" (487D, 488D, 7771); *astra paria / imparia* "the stars are even / odd" (488C); *multitudo*
  "multitude" (488C); *canescere; senescere; insenescere* "to grow grey; to grow old; growing old" (489A, 491A, 7771 *canescere*);
  *lavare* "to wash" (489A); *casus* (non-grammatical) "chance" (490A, 7771; *ex casu / casu* "from / by chance"); *liberum arbitrium*
  "free choice" (490A, 7771); *liberum voluntatis arbitrium* "free choice of the will" (492B); *libera voluntas* "free will" (496C,
  7771); *propria voluntas* "one's own will" (490A); *arbitrium* "choice" (492D *cum arbitrio*); *electio* "choice" (493B, 7771);
  *judicium; judicatio* "judgement; judging" (492B, 492D–493A: kept apart); *perpendere; perpensio* "to weigh; weighing" (492B, 493A);
  *examinatio* "examination" (492D, 493B); *imaginatio* "imagination" (§0); *eventus* "outcome" (490A, 7771); *possibilitas*
  "possibility" (§0 stint 7); *instabilis; instabilitas; inconstantia; constantia* "unstable; instability; inconstancy; constancy"
  (491B–492A); *obluctatio* "resistance" (491B); *monstrativus* "indicative" (491B); *fatum* "fate"; *providentia* "providence";
  *fortuna* "fortune"; *fortuitus* "fortuitous" (492A–493C); *causae principales* "principal causes" (493C); *thesaurus* "treasure";
  *scrobs* "pit"; *fodere* "to dig" (491D); *signum lethale* "deadly sign"; *imperitia* "unskilfulness" (491B); *legatus* "envoy" (491B);
  *sponte* "of one's own accord" (490A, 492D); *sequax* "follower" (493A); *absolvere* "to dispatch" (493B); *calamus* "reed" (493C,
  stint 3); *significantia* "significance"; *rectitudo* "rightness" (493D); *norma ratiocinandi* "norm of reasoning"; *dijudicare* "to
  discern" (494A); *enodare* "to unknot" (494A); *repugnans; repugnantia* "repugnant; repugnance" (494A–B); *Aries* "Aries" (494C);
  *geminus* "twin" (487C, 495C); *navale bellum* "naval war"; *palaestra* "the palaestra" (495C, 7769); *consensus* "agreement" (496C);
  *pix; nix* "pitch; snow" (497C–D); *Epicurei, Stoici, Peripatetici* "Epicureans, Stoics, Peripatetics" (491C, printed lower case,
  capitalised in English as names).
- **Negations:** every printed negative in 0035–0036 carried. 0035: s1 *non est dubium quin*; s5 *non videantur*; s9 *cur non*; s10
  *nunquam*; s11 *nec*, *nil discrepat*; s13 *non sit*, *nihil … prohibet*, *non tamen*, *nec … nec*, *sine ulla*; s15 *non sunt* ×2; s16
  *non sempiterna*; s20 *non esse*, *Nihil*, *non sunt*; s21 *non canescere*, *non tamen*, *non canescat*; s29 *non est non factum*, *non
  factum*, *nondum*; s30 *non est*; s31 *non est* ×2; s33 *non fit*; s34 *non fit*, *non fieri*; s38 *non fiat*; s39 *non … non
  possunt*, *non fiant*, *non potest*; s40 *non fieri*; s42 *non tamen*, *non invenirem*; s43 *non invenissem*, *non poterat*; s44 *non
  proficiscerer*; s45 *non fieret*, *non factum*, *non valebat*; s46 *non scinderetur*, *non esset*, *nequibat*; s47 *non scinderetur*;
  s49 *non esse*; s50 *non posse*, *non invenire*, *non est* ×2, *non est verum*, *non invenisse*; s51 *Non eodem*; s52 *non potest*; s54
  *non naturae*; s56 *non ita*, *non visurum*; s57 *non enim* (and the `[cj:]`); s58 *non modo*; s59 *non esse*, *non canescere*; s61
  *nihil prohibet*; s62 *non unius*, *non fieri*, *sine ullius*; s63 *Non … oportet*; s64 *Neque*; s65 *Nec si*, *non possit nisi*, *non
  possunt*; s68 *non id*, *non sine*; s70 *non sine*; s71 *non illa*; s73 *non propter*; s74 *non hoc*, *non idcirco*, *nullam*; s75
  *non secundum*; s77 *nullo* ×2, *non faciendum*; s81 *nullus dubitat*; s82 *non id*; s85 *nolle*, *non solum*, *nesciat*; s86
  *nolentes*; s87 *non in voluntate*, *non in imaginatione*, *non sequaces*; s91 *nec*; s92 *neque … neque*, *non est*, *non tamen*; s94
  *non sit*; s96 *non in nobis*, *non fieri*, *non frangi*, *non ad*; s99 *non fiat*, *non potest*; s100 *non fieri*, *non ex … nec*;
  s102 *non habere*, *quodni*; s103 *Non … incommode neque incongrue*, *non pertinentibus*; s104 *Neque … nisi*; s105 *non in …
  neque*; s107 *non universaliter*, *non est necesse*; s109 *non ex*; s110 *non est*, *non significatio*; s114 *non necesse*; s115 *non
  solum*; s116 *non modo*; s117 *non solum*; s118 *non solet*; s119 *non ad esse*, *non esse*, *nondum*; s120 *non esse* ×3, *neque …
  neque*; s121 *non sit*; s123 *non esse*; s126 *non sit*, *nec*. 0036: lemma *non similiter*, *non esse*, *non dicat*, *non erunt*, *non
  album* ×4, *non est*, *non mentitur* (`[cj:]`), *non est*, *Nihil … neque … neque … neque … neque … nec … nec non erit*, *non
  utrumlibet*, *non fieret*; ⟦p2⟧ s4 *non omnes*; s6 *non est*; s7 *Non … oportet*, *non esse*, *non morietur* ×2; s8 *omnino … non*;
  s9 *nec*; s10 *non est*; s11 *nec*; s12 *neque … neque*; s13 *non ob*; s14 *non velle*; s15 *non fieri*; s17 *non esse* ×2, *nihil
  neque*, *neque … neque*; s18 *non potest*; s19 *non possunt*, *nec*; s20 *non poterant*; s22 *nihil*, *non esse*; s23 *non erunt*; s24
  *Nihil … nec … nec … nec*; s26 *nihil* ×3; s29 *nihil, neque … neque … nec*; s30 *non esse*, *non dicat*, *non erunt*; s31 *non
  esse*; s32 *non esse*; s33 *Neque*, *non enim*; s35 *minime, neque*; s36 *non erunt* ×2; s37 *non album* ×4, *non est* ×2; s45 *non
  esse*; s46 *non est* ×2; s47 *non esse* ×2; s48 *non esse*; s49 *non est*; s50 *non sit*, *sine ulla*, *non est* ×2, *non esse*; s51
  *non alba non est*; s52 *non est*, *non esse*; s53 *non esse* ×2; s54 *Nihil … neque … neque*; s55 *nondum*, *non fieri*; s56 *non
  fieri* ×2, *nondum*, *non facere*. None added (the two `[cj:]` brackets propose readings; the English renders the plate).
- **New markers:** `[cj:]` 490D (0035 ⟦s57⟧, polarity, dropped *non*); `[cj:]` 495B (0036 ⟦p1⟧⟦s5⟧ lemma, polarity, printed *non*).
  No `[sic:]`, no `[d:]`.
- **Pending patches:** P139–P150 (§2): 6 digitization faults (P139–P143, P145) and 6 E11 on worn first-printing sorts toward w2 (P144,
  P146–P150).

## Stint 13 (chunks 0037–0040; 498B–507C; 4,320 Latin words)

Stint 13 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column-sixth crops, 600 dpi zooms at every
difference), first-printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p255–p260) and second printing w2
(`patrologiaecurs12unkngoog.pdf`, (column + 3)/2 in this range: p250–p253) at every difference, every foot strip read full width:
**p254 (right column from the 498B lemma to the foot: the debt from stint 12), p255 (499/500), p256 (501/502), p257 (503/504), p258
(505/506), p259 (col. 507 whole: 507A–C to *dicit autem hoc modo:*, and the 507C–D lemma *At vero neque hoc differt …* seen)**. Corners
read on each (497/498 … 507/508). **Foot notes: none, any layer, pp. 254–259** (checked zero). Text = TEI except P151–P157 (§2).
**Owed to stint 14: p259 from the 507C lemma *At vero neque hoc differt, si aliquis dixerit contradictionem* to the foot of 507D, and
col. 508 whole (chunk 0041)**; foot strip of p259 already viewed full width: no notes.

- **Missing band 508A (stint 1's flag).** The plate DOES print it: on p259 (ours, and w3 p260) the marginal **A** stands in the gutter
  beside the first line of col. 508, *Eventum necessarium rerum Aristoteles non ex praedicentium veritate …*. The TEI (0041) runs
  `[0507D]` → `[0508B]` with no `[0508A]`. Not in my range (0041 is stint 14's): the anchor belongs immediately before *Eventum
  necessarium*. Recorded here for stint 14 and the orchestrator (an anchor patch, if the pipeline takes one; not numbered by me).
- **w2's band letters** sit at different lines from the first printing's at 501C and 503D (w2 resets the page); the TEI follows the
  first printing throughout. No action.
- **0037 ⟦p2⟧⟦s7⟧ 498D *Videmus aut quasdam esse casu*:** *aut* in all three copies (perhaps *autem*); a lone *aut* construes as "or":
  "Or we see that some are by chance …". The sentence then runs into *frustra putatur* with no connective (⟦s6⟧ *Quod si hoc
  impossibile est* is its protasis, closed by a printed stop). Crux only, punctuation as printed.
- **0037 ⟦p2⟧⟦s5⟧ 498D** *veram,"* in ours and w3 is a spatter; *enuntiationibns* (ours, a turned *u*) / w3 *enuntiationibus* = TEI.
  498D w2 *Quare his quidem* against the first printing's *hic* (= TEI): press variant, no action.
- **0038 ⟦p1⟧ 499A lemma *nam si casu, non*:** a low point in the first printing with lower case after; w2 comma. Worn comma (worn-mark
  rule): TEI comma kept.
- **0038 ⟦p1⟧⟦s2⟧ lemma *Quod si semper fuit dicere* (no *verum*):** see §0 lemma differences; "But if it always was to say", crux only.
- **0038 ⟦p2⟧⟦s3⟧ *argumenta·ionem*** worn in both first-printing copies; TEI right; no patch.
- **0038 ⟦p2⟧⟦s30⟧ 500B *Hoc autem ex necessitate sit fieri*:** *sit* as printed (perhaps *est*); rendered as a potential, "But this
  would be to come about from necessity". Crux only.
- **0038 ⟦p2⟧⟦s31⟧ *ut potuerit non evenire*:** "in such a way that it could have not turned out" (the possibility of not turning out;
  never "could not have turned out", which reverses it).
- **0038 ⟦p2⟧⟦s42⟧ 501A *praedixerit. ille*:** first printing a point (ours, w3), w2 comma: worn comma, TEI comma kept. ⟦s43⟧ *mentitus
  est;* in ours is a spatter (w3, w2 comma = TEI).
- **0038 ⟦p2⟧⟦s44⟧** *Cum ergo sint quatuor … praedicantur.* is a fragment closed by a printed stop; ⟦s45⟧ carries its main clause.
  Kept as printed.
- **0039 ⟦p1⟧ lemma** *nec quoniam verum est, neutrum contingit dicere* (displaced *neutrum*, construing as hyperbaton) and *cum haec
  fit falsa*: §0 lemma differences; crux only, neither is the reversed-lemma class.
- **0039 ⟦p2⟧⟦s7⟧ *quoniam neutrum verum est dicere*:** the gloss doubles *dicere*; "that it is true to say neither", as printed.
- **0039 ⟦p2⟧⟦s10⟧ 502B *sed quoniam neutra vera sit definite, aut quaelibet ipsarum definite sit falsa* (polarity-adjacent):** the
  second clause stands under *neutra*'s scope ("neither definitely true, or any one definitely false"); rendered "because neither is
  definitely true, or any one of them definitely false", so the English keeps the scope and adds no negative. Crux only (an emphatic
  scope that agrees with the argument).
- **0039 ⟦p3⟧ 502D lemma:** ours shows semicolon-like marks at *facimus; erit hoc;* (spatters); w3 commas = TEI. 0040 ⟦s1⟧
  *arbitrantes;* in ours likewise a spatter (TEI comma). 502D ours *libere* / w3 *libero* = TEI.
- **0040 ⟦s1⟧ *Omnia … arbitrantes, impossibilitas ista consequitur*:** a hanging nominative participle, as printed ("Judging that … ,
  this impossibility follows").
- **0040 ⟦s10⟧ 503D *ut opinionem qua quis arbitratur, enuntiationes in futuro omnes veras esse*:** "all true" where the argument
  wants "true or false definitely" (⟦s1⟧, ⟦s13⟧); every copy prints it and it is not a negative: an odd reading, crux only.
- **0040 ⟦s12⟧ *Et casum quidem quemadmodum definita … destruat, veritas supra monstravit*:** *veritas* is the subject of *destruat*
  (hyperbaton); English "how definite truth … destroys chance indeed, he showed above".
- **0040 ⟦s14⟧ *cum hujus disputationis expositionem cepimus*:** Pattern 9 spelling, "when we took up"; *praediximus* here "we said
  beforehand" (of the commentator's own earlier remark, not a prophecy).
- **0040 ⟦s17⟧ *unam semper non necesse est veram esse*:** "it is not necessary that the one always be true" (the negative on
  *necesse*, *semper* inside it).
- **0040 ⟦s32⟧ *si vero non, hoc non erit hoc*:** Boethius's quotation of the lemma with *hoc* displaced (§0); as printed, crux only.
- **0040 ⟦s54⟧ *nec negotiari oportebit, id est nullum incipere negotium*:** the gloss restates *nec negotiari* with its own negative;
  rendered "nor will it be needful to busy oneself, that is, to begin no business" (one negative per Latin negative).
- **0040 ⟦s62⟧ 505D *et hi qui impermista hac mundana mole, non permistas quoque actorum causas accipiunt, repudiandi*:** the ablative
  absolute and *non permistas quoque* construe ("this worldly mass being unmixed, take the causes of acts as not mixed also"); the
  sense is hard but no word is a non-word and no negative reverses the clause (the school rejected holds unmixed causes; Boethius
  holds mixed, ⟦s63⟧). Crux only.
- **0040 ⟦s82⟧ 506C *non eveniet Quasi interdici possit*:** no mark and a capital on the plate (TEI the same); kept ("it will not turn
  out As though it could be forbidden").
- **0040 ⟦s86⟧ *Nam scientiam Dei sequitur eventuum necessitas*:** the necessity follows the knowledge (consequent), so removing the
  necessity removes the knowledge: the modus tollens the sentence draws. Not reversed; rendered as printed.
- **0040 ⟦s95⟧ *persciscat*** (*perscisco*) "discerns thoroughly", as printed in both first-printing copies.
- **0040 ⟦s97⟧ *ista quoque vis impossibilitas eveniet*:** printed thus in ours and w3; *vis* does not sit easily (perhaps *ista quoque
  impossibilitas*, or *vi*); rendered "this impossibility of force too will turn out". Crux only.
- **Lemma style:** lemmata in italic, each as its own paragraph (0037 ⟦p1⟧, 0038 ⟦p1⟧, 0039 ⟦p1⟧ and ⟦p3⟧); 0040 is one roman
  paragraph (Boethius's quotations inside it roman, as printed). No heads in the range (all four chunks `heads: []`; none printed).
- **Anchors:** every column anchor reproduced in order; 0038 ⟦s16⟧ `[0500A]` after "necessity" (Latin *necessitati [0500A] valet*);
  ⟦s50⟧ `[0501C]` after "turn out" (Latin *evenire necesse [0501C] sit*); 0040 ⟦s7⟧ `[0503C]` after "by necessity" (Latin *necessitate
  [0503C] constringunt*); ⟦s89⟧ `[0507A]` after "know all things" (Latin *omnia [0507A] scire*); ⟦s95⟧ `[0507B]` inside "the very
  [0507B] men" (Latin *ipsorum [0507B] hominum*).
- **`non omnino` / *omnino* sites (C13 ruling, by sense):** 500A 0038 ⟦p2⟧⟦s23⟧ *neque omnino secundum liberum arbitrium* "nor at all
  according to free choice"; 502A 0039 ⟦p2⟧⟦s10⟧ *non dicitur, quoniam utraeque omnino falsae sint* "is not said because both are
  altogether false" (the *non* on *dicitur*, *omnino* on *falsae*: "altogether", not "at all"); 505C 0040 ⟦s54⟧ *consiliari omnino non
  oportet* "it is not at all needful to take counsel".
- **Glossary held:** *utrumlibet* "either-way" throughout; *liberum arbitrium* "free choice" (*liberum voluntatis arbitrium* "free choice
  of the will"), *libera voluntas* "free will" (503C ⟦s9⟧); *casus* "chance"; *colligere* "to infer" (499A ⟦s2⟧); *arbitrari* "to judge";
  *eventus* "outcome"; *evenire* "to turn out", *fieri* "to come about", *contingere* "to happen" / "to be possible" by sense,
  *provenire* "to come forth"; *praedicere* "to foretell"; *praedicare* "to predicate" (7771's older-sense note); *mendacium*
  "falsehood"; *animus* "mind"; *judicium* "judgement"; *fatum* "fate"; *providentia* "providence"; *navale bellum* "naval war";
  *scrobs* "pit"; *thesaurus* "treasure".

**Terms §0 lacks (used here; propose for the glossary):** *consiliari; consiliatio; consilium* "to take counsel; taking counsel; counsel"
(504B–505D, as 7771's proposed row); *consultare* "to deliberate" (502D lemma; 7771 *consulere* the same); *negotiari; negotium;
negotiatio* "to busy oneself; business; busying" (504D–505C; 505A ⟦s36⟧ *non lucrum* shows the commercial sense set aside);
*fatalis* "of fate" (*fatalis ratio* "the reason of fate", *fatalis necessitas* "the necessity of fate"); *divinatio; divinare*
"divination; to divine" (506C); *praedicatio* "prediction" (500B–501A); *perfectio* "accomplishment" (506B–C); *proventus* "result"
(505D); *benevolentia; benignitas; benefacere* "benevolence; kindness; doing good" (507B); *scientia; notitia; notio* "knowledge;
knowledge; notion" (506C–507A); *poples* "knee" (503C); *scalpere* "to scratch"; *infodere vitem* "to plant a vine"; *demittere
scrobem* "to sink a pit" (506A); *interstrepere* "to break in"; *ingenuus* "freeborn" (503B); *Scipio; Hannibal; Africa; Italia;
Persae; Romanus* (names, 505A, 506B); *Porphyrius; Alexander* (504A); *angulariter* "angularly" (504C, as before); *impermistus;
permistus; mistus* "unmixed; mixed; mixed" (505D–506A); *mundana moles* "worldly mass"; *impotentia* "impotence" (507A); *binarius
numerus* "the number two"; *subruere* "to undermine" (507B).

- **Negations:** every printed negative in 0037–0040 carried. 0037: lemma *nihil magis … non sic*; ⟦p2⟧ s1 *non esse*, *neque … neque
  … non esse*; s2 *nec … nec*, *nihil … non esse*, *nihil … interesset*, *neque … neque*, *non enim*, *nec … nec*; s3 *Non tamen*, *nec*,
  *non modo*, *non ad*; s4 *nihil*, *neque*, *nec … aut non esse*, *aut non esse*; s5 *non fieret*; s6 *non sunt*. 0038: lemma *non potest
  hoc non esse, vel non futurum*, *non potest non fieri*, *non fieri* ×2, *nihil … neque*, *non ex*; ⟦p2⟧ s1 *non esse*; s2 *nondum*; s6
  *nondum*; s12 *non potest non esse, nec non futurum*, *non potest non esse*, *non potest non futurum*; s13 *non potest non fieri*, *non
  fieri*; s14 *non potest non fieri*, *non fieri*; s15 *non fieri*; s17 *non esse*; s18 *possibile non est … non esse*, *possibile non
  est*, *non esse*; s20 *non esse*; s21 *non esse*; s23 *Nihil … neque … neque omnino*; s25 *nihil*; s26 *non ex*, *nihil*; s28 *non
  contingit*, *non potius*; s29 *non fieri*; s30 *non enim*; s31 *non evenire*; s34 *non jam*; s35 *Non ergo*; s36 *non in eo*, *non in
  eo*, *non ita*; s39 *non in*; s40 *non sit*; s45 *non erit* ×3, *nec … nec non erit*; s45 *non posse*; s46 *non erunt*; s47 *non esse*
  ×2; s48 *neque … neque non*, *nec*; s49 *neque … neque … neque*; s50 *non tamen*, *non proveniat*, *non possit*; s51 *non esse*. 0039:
  lemma *nec*, *neque … neque non*, *non vera*, *non veram*, *neque … neque non*, *non erit*, *neque … neque non*; ⟦p2⟧ s1 *Nec*; s2
  *nihil*; s3 *non possunt* ×2, *non reperiuntur*; s4 *neque … neque*; s5 *non veram*, *non vera*; s6 *nec*, *non verae*; s7 *nec*,
  *non nobis*; s8 *nunquam*; s9 *Neque*; s10 *non futurum*, *non dicitur*, *non tamen*; s13 *nec … nec non*, *nec … nec*; s14 *non erit*;
  s15 *non erit*; s16 *neque … nec non*; s17 *nec*; s18 *nec … nec non*; ⟦p3⟧ s2 *Nihil*; s3 *non … neque … neque*, *non hoc, non erit*;
  s4 *Nihil*, *non dicere*. 0040: s2 *Nihil … neque … neque … neque*, *non dubitaverunt*; s4 *neque*, *nolumus*; s6 *non faciendi*, *non
  erit*, *nec*; s7 *non flectere nisi*; s8 *non scalpere*, *nec … nec*; s9 *neque … neque … nec*; s10 *non exponat*, *nec*; s11 *non …
  ulla*; s17 *non sunt*, *non necesse*; s18 *neutram*; s20 *non frustra*; s23 *non est*; s25 *Non*; s32 *non … neque … neque*, *non, hoc
  non erit*; s34 *nihil*; s35 *non oportebit*, *non debet*; s36 *non lucrum*; s37 *Nihil … nisi*; s38 *non hoc, non erit*; s40 *non
  ducam, non eripietur*; s41 *non hoc*, *non erit*, *non eripietur*; s43 *non esse*; s44 *non*, *non erit*, *non faceret*; s45 *non
  fit*; s47 *non … neque*; s48 *non hoc, non erit*, *nihil*, *non dicere*; s50 *Neque*; s51 *non oportet*, *non facimus, non
  proveniet*; s52 *Nihil*, *non erit*; s54 *omnino non*, *nec*, *nullum*; s55 *non incipiat*, *sine ulla*; s56 *nihil*; s57 *nihil*; s58
  *nihil*; s60 *Non aliter … nisi*, *non in fato*; s61 *nulla*, *non sit*; s62 *neque*, *non permistas*; s63 *neque … neque … neque*;
  s65 *non eodem*; s67 *Nisi*, *non esset*; s73 *Nec*, *non perfectio*; s74 *nec … nec … nec ullae*; s75 *non omnia*; s79 *non novit*;
  s82 *non eveniet*; s83 *non evenit*; s85 *non contingunt*, *non posse*; s86 *non sit*; s88 *non potest*, *non noverit*; s89 *nescire*;
  s90 *non ille noverit*, *nescit*; s91 *non est*, *impotentiae*; s92 *non eveniunt*; s93 *non enim*; s95 *non ut*, *non ignoret*; s96
  *nihil*, *non ex*, *nulla*, *non omnia*; s100 *Non … immerito*, *nequit*; s102 *Nihil*, *non est*, *non facienda*, *non dicant*, *non
  dicentibus*. None added, none dropped.
- **New markers:** none. No `[cj:]`, no `[sic:]`, no `[d:]` (no printed negative in the range reverses its clause; no dropped negative
  the argument requires; the two lemma oddities construe and do not contradict Boethius's quotations).
- **Pending patches:** P151–P157 (§2): 4 digitization faults (P151, P153, P154, P157) and 3 E11 on worn first-printing sorts toward w2
  (P152, P155, P156).

## Stint 14 (chunks 0041–0045; 507C–518A; 4,642 Latin words)

Stint 14 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips, 600 dpi zooms at every
difference and at 508C–D, 509D, 517B–C), first-printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p260, p261, p264 opened)
and second printing w2 (`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p255, p256, p258, p260 opened) at every difference, every
foot strip read full width: **p259 (from the 507C lemma *At vero neque hoc differt* to the foot of col. 508: the debt from stint 13),
p260 (509/510), p261 (511/512), p262 (513/514), p263 (515/516), p264 (col. 517 whole and col. 518 to 518A *contendit.*)**. Corners
read on each (507/508 … 517/518). **Foot notes: none, any layer, pp. 259–264** (checked zero). Text = TEI except P158–P165 (§2).
Plate reads in `data/briefs/7770-PLATE-READS-N.json`. **Owed to stint 15: p264 from the 518B lemma *Neque enim quemadmodum* to the
foot, including the LIBER QUARTUS head, the Book IV prooemium and its 517D Greek, where the column numbers descend from
518D to 517 (chunk 0046)**. The foot strip of p264 was already viewed full width: no notes.

- **Band 508A (stint 1's and stint 13's flag).** The plate prints it: the marginal **A** stands in the gutter beside the first line of
  col. 508, *Eventum necessarium rerum Aristoteles …* (0041 ⟦p2⟧⟦s1⟧). The TEI and so the chunk run `[0507D]` → `[0508B]` with no
  `[0508A]`; the English mirrors the chunk. Crux only, no patch, per the RUN.md ruling on missing band anchors. The anchor belongs
  immediately before *Eventum necessarium*, if the pipeline ever takes anchor patches.
- **`[cj:]` 517B (0045 ⟦p5⟧⟦s2⟧, lemma, polarity, printed *Nam*):** *Nam tamen hoc vel illud, sed utrumlibet, et magis quidem alteram
  veram, non tamen jam veram vel falsam.* All three copies print *Nam* (ours p264 at 600 dpi, w3, w2 p260), so it is Migne's, not
  ours. *Nam tamen* does not construe, and the sentence needs a negative: the point of the lemma is that NOT this one or that one is
  true, but either-way. 7771's printing of the same lemma has ***Non** tamen hoc vel illud*, and Boethius's own paraphrase at 517B
  (⟦p6⟧⟦s1⟧) says *unam partem **non** esse definite veram*. This is the 443C *nam/non* class (one letter that reverses the clause), so it
  takes the polarity marker, additive, the English keeping "For": "For yet [cj: *Nam tamen*; read *Non tamen*, "yet not"] this or that,
  but either-way …". No patch (the plate prints *Nam*).
- **`[cj:]` 517C (0045 ⟦p6⟧⟦s6⟧, polarity, dropped *non*):** *Potest enim et canescere.* Ours (600 dpi) and w2 print no *non*. The
  argument requires one: whoever says a man greys in old age *from necessity* lies (⟦s5⟧) **because he can also NOT grey**. As printed
  it gives as the reason the very thing being asserted. Boethius set the same example out at 513D (0043 ⟦s80⟧): *sed contingit fieri et
  alterum, id est ut **non** canescat*. English: "For he can also grow grey [cj: *et canescere*; read *et non canescere*, "also not grow
  grey"]." No patch.
- **0041 ⟦p2⟧⟦s20⟧ and ⟦s37⟧, Boethius quoting the 507C lemma:** *quod consiliamur* both times (lemma *consultamus*, "deliberate"),
  rendered "take counsel" (*consiliari*); ⟦s37⟧ *atque agimus ut aliquid* (lemma *atque agimus aliquid*): rendered as printed, "and we do
  as something". Crux only.
- **0041 ⟦p2⟧⟦s8⟧ quotation:** after P161 it reads *ut ex necessitate fiat*, set against the lemma's *ut ex necessitate fieret*
  (⟦p1⟧⟦s3⟧): a tense shift inside a paraphrase, rendered as each prints.
- **0041 ⟦p2⟧⟦s8⟧ *Aristoteles praenuntiationem eventumque contingens*:** *contingens* is a nominative participle agreeing with
  *Aristoteles* ("touching on"), not the logical "contingent". Construes; rendered "Aristotle touching on the foretelling and the
  outcome".
- **507C lemma *quoniam erit, Quod si*:** ours p259 shows a mark like a comma before the capital; w3 p260 is a clean point (= TEI).
  A spatter in ours; TEI kept. 508A ours *sunt ;* and *futura ;* are spatters (w3 commas = TEI).
- **0043 ⟦s43⟧ 512B, Boethius quoting 0042's lemma** as *Videmus, inquit, in his, quae non semper actu sunt* (the lemma: *Et quoniam est
  omnino in his quae non semper actu sunt*). He has the opening of 7771's preceding lemma (*Videmus enim …*) in mind. Rendered as printed.
- **0043 ⟦s47⟧ 512C, the converse of the lemma:** *non enim esset eam possibile non secari, nisi prius possibile esset exteri* ("it would
  not be possible that it not be cut, unless it were first possible that it be worn out"), where the 510B lemma reads *Non enim esset
  possibile eam prius exteri, nisi possibile esset non incidi*. The paraphrase swaps the two clauses. A converse is not a
  contradiction, and both directions are true on Aristotle's argument (each possibility implies the other), so this is not the
  paraphrase-misnames-its-lemma class. Rendered as printed, crux only. **Flag for the blind read.**
- **0043 ⟦s80⟧–⟦s81⟧ 513D** *In pluribus quidem hoc contingit, sed contingit fieri et alterum, id est ut non canescat. Alterum vero
  minime, id est ut canescat.* Boethius glosses the lemma's *alterum vero minime* with the frequent outcome (*ut canescat*), and in
  Aristotle that is the clause "the other not at all". It construes as a gloss on the lemma's words. Rendered "But the other not at all,
  that is that he grow grey" (*minime* "not at all", as 7771 renders the lemma). Crux only: printed text and negation kept.
- **0043 ⟦s61⟧ 512D–513A** *nec potestate quidem ulla obscuritas, vel toto coelo nulla quies*: *vel … nulla* after *nec* is an
  emphatic negative that agrees with the argument (there is no rest in the heavens). Crux only, rendered "or in the whole heaven no rest".
- **0043 ⟦s10⟧ 511A** *de possibilitate Philo enim dicit*: no mark printed between the two clauses (= plate p261). Kept: "about
  possibility for Philo says".
- **0043 ⟦s33⟧ 511D** *nullam ad contrariam qualitatem, quam ipsa retinet, habent cognationem*: "contrary" means contrary to the
  quality the thing retains; *ipsa* (singular) after the plural *omnia*. Rendered "to the quality contrary to that, which it itself
  retains, have no kinship", commas as printed.
- **0044 ⟦p2⟧⟦s2⟧ 514A *Aliter vero qui cum conditione dicitur talis est*:** *Aliter* (= plate p262; perhaps *Alter*, answering *unus …
  alter* in ⟦s1⟧). It construes adverbially: "But in another way that which is said with a condition is such". Crux only.
- **0044 ⟦p2⟧⟦s20⟧ 514D *necesse est. si fortasse*:** the first printing has a point with lower case after it; w2 p258 prints a comma.
  Worn-mark rule: the TEI comma is kept. Crux.
- **0044 ⟦p2⟧⟦s22⟧ 515A** *ex necessitate sedet alioqui simpliciter et non ex necessitate sedet*: no mark before *alioqui* (= plate).
  Kept: "he sits from necessity otherwise simply and not from necessity he sits".
- **0044 ⟦p2⟧⟦s27⟧ 515A–B** *Neque enim idem est, inquit, Aristoteles,*: the printed comma between *inquit* and *Aristoteles* is
  kept: "he says, Aristotle,".
- **0045 ⟦p2⟧⟦s3⟧ 515D** *quod sunt ; ex*: a spatter in ours (w3 p264 comma = TEI). ⟦s6⟧ 516A ours *lecturum cum esse*: a worn *e*
  (w3 *eum* = TEI). No action.
- **0045 ⟦p2⟧⟦s4⟧ 515D** *sed incognitae et indefinitae, et non nobis.*: "unknown and indefinite, and not to us"; the next sentence
  opens *Verum quia natura …* ("But because the nature …"). It construes; punctuation as printed. Crux.
- **0045 ⟦p2⟧⟦s15⟧–⟦s16⟧ 516B–C:** *non est ex antiquioribus quibusdam causis pendens rerum eventus. Ut quaedam quodammodo
  necessitatis catena sit, sed potius …*. The *ut* clause depends on the negated sentence before the printed stop ("is not hanging from
  more ancient causes, so that there should be a chain of necessity"). Rendered as printed: "So that there is in a certain way a
  certain chain of necessity, but rather …". The reader must carry the preceding *non* across the stop. Crux; no marker (the printed
  stop is Pattern 8, the negative is printed).
- **0045 ⟦p4⟧⟦s1⟧ 516D** *quemadmodum et res manifestum est, quoniam*: the comma after *est*, not before *manifestum*, as printed.
  Kept.
- **`non omnino` / *omnino* sites (C13 ruling, by sense):** 508B 0041 ⟦p2⟧⟦s6⟧ *nihil omnino utrumlibet in rebus est* "nothing at all is
  either-way in things"; 508C same sentence *an nullus omnino aliquid … praedicat* "or no one at all foretells anything"; 510B 0042
  lemma *est omnino in his* "there is altogether in these things" (7771's rendering); 512D 0043 ⟦s61⟧ *nihil omnino est potestate*
  "nothing at all is in power"; **517D 0045 ⟦p6⟧⟦s7⟧ *non tamen omnino, quoniam ita contingit, idcirco, licet rarius, non contingit
  oppositum*: a *non omnino* site.** By sense "yet not at all, that since it happens so, therefore, though more rarely, the
  opposite does not happen". The *non omnino* is a denial ("by no means does it follow that …"), not "not altogether", and both
  printed negatives are carried.
- **Running lists:** *placitum* none (39 of 40; the fortieth lies beyond 518A; §0). *animus* 5 sites, all "mind"; *anima* 1 "soul";
  *mens* 1 "mind", side by side with *animus* at 509C (§0).
- **Anchors:** every column anchor reproduced in order, mid-sentence where the chunk sets it. 0041 ⟦s7⟧ `[0508D]` inside "because
  of necessity [0508D] is all shut out" (Latin *necessitatem [0508D] omnis excluditur*); ⟦s35⟧ `[0510A]` after "We" (Latin *Sumus
  [0510A] igitur*); 0043 ⟦s42⟧ `[0512B]` inside "not [0512B] be"; 0045 ⟦p6⟧⟦s7⟧ `[0517D]` and `[0518A]` inside one sentence.
  ⟦p⟧/⟦s⟧ markers identical to the Latin in all five chunks (checked by script); frontmatter copied verbatim.
- **Lemmata:** italic paragraphs 0041 ⟦p1⟧, 0042 ⟦p1⟧, 0044 ⟦p1⟧, 0045 ⟦p1⟧, ⟦p3⟧, ⟦p5⟧. Boethius's quotations inside commentary are
  roman, as printed. No heads in the range (all five chunks `heads: []`).
- **Punctuation:** carried mark for mark, sentence by sentence (commas, semicolons, colons, question marks, brackets checked by script
  against the Latin). The one difference is 0043 ⟦s45⟧, where the English carries the plate's comma for the TEI's semicolon (P163).
- **Glossary held:** *utrumlibet* "either-way"; *liberum arbitrium* "free choice" (*voluntatis liberum arbitrium* "the free choice of
  the will"); *libera voluntas* "free will" (509B, 516C); *casus* "chance"; *eventus* "outcome"; *proventus* "result"; *evenire* "to
  turn out"; *fieri* "to come about"; *contingere* "to happen" / "to be possible" by sense; *provenire* "to come forth"; *praedicere*
  "to foretell"; *praedicare* "to predicate"; *divinare* "to divine"; *consiliari* "to take counsel"; *consultare* "to deliberate";
  *negotiari* "to busy oneself"; *mendacium* "falsehood"; *mentiri* "to lie"; *potestas* "power"; *potentia* "potency"; *actu* "in
  act"; *possibilitas* "possibility"; *necessarius* "necessary"; *contrarius* "contrary"; *oppositus* "opposite"; *definite*
  "definitely"; *judicium* "judgement"; *arbitrari* "to judge"; *qualitas* "quality"; *substantia* "substance"; *providentia*
  "providence"; *navale bellum* "naval war"; *sententia* "sentence" (510D, 511B: the three "sentences" on possibility are Philo's,
  Diodorus's and the Stoics' positions); *cognatio* "kinship" (as 7771 0016 ⟦p4⟧).

**Terms §0 lacks (used here; propose for the glossary):** *cognatio; cognatus* "kinship; akin" (511C–517A, the key term of the
0043–0045 argument; 7771 "kinship"); *convenientia* "agreement" (514C); *factura* "making" (512C, Boethius's gloss *a faciendo
facturam*); *materia* "matter"; *susceptrix* "receptive (of)" (512C–D); *susceptivus; susceptibilis* "receptive; susceptible"
(511A); *conditio; conditionalis* "condition; conditional" (514A–515B; *in conditione* "in condition", *cum conditione* "with a
condition"); *simplicitas* "simplicity" (515B); *praenuntiatio; praenuntiare* "foretelling; to announce beforehand" (508D–509A);
*praedictio* "prediction" (508A); *pronuntiare; pronuntiatio* "to pronounce; pronouncement" (508A); *divinatio* "divination" (508B);
*exteri* "to be worn out"; *incidi; secari* "to be cut" (both "cut", as 7771); *impermutabilis* "unchangeable" (516C); *dubitabilis*
"doubtful"; *variabilis* "variable"; *indiscretus* "undiscerned"; *indefinitus; indefinite* "indefinite; indefinitely"; *permistus*
"mixed" (513C); *contingenter* "contingently" (515A, 516B); *instabilis* "unstable" (516D); *cupiditas* "desire"; *imaginatio*
"imagination"; *iracundia* "anger" (509D); *pecus* "cattle" (509C); *habitudo* "habitude" (509C); *catena* "chain" (516C).
Names: *Philo; Diodorus; Stoici* "the Stoics" / *Stoicus* "the Stoic"; *Epicurus*; *Theocriti Bucolica* "the Bucolics of
Theocritus"; *Virgilius* "Virgil"; *Plato*; *Sagittarius; Aquarius*; *Athenae* "Athens"; *Aethiops* "an Ethiopian"; *Socrates*
(the marble Socrates, 514D).

- **Negations:** every printed negative in 0041–0045 carried (checked by script, sentence by sentence, against the Latin). 0041:
  lemma s1 *neque*, *non dixerit*, *non hic*; s2 *Non … nec*; s4 *non potest non fieri*; s5 *non sunt possibilia*; ⟦p2⟧ s1 *non ex*,
  *non tamen*; s2 *Non enim*, *non eveniendi*, *non est causa*; s3 *Non enim*; s4 *non dixisset*; s5 *non enim*; s6 *non
  praedicerent*, *nihil omnino*, *nihil … adjuvat*, *nihil interest* ×3, *nullus omnino*, *nec … nec*, *nec … ulla*, *nihil moveret*,
  *an non prediceretur* (P158); s11 *nulla*; s12 *impossibile*, *non absumere*; s17 *nihil … licere*, *non est*; s18 *non regunt*,
  *non est*, *nihil sponte*; s19 *impossibilia*, *neque* ×4, *non simplici*; s20 *non sunt*; s21 *Impossibilia*; s23 *nulloque*; s24
  *Nec*; s28 *non habent*; s31 *non tamen*; s32 *non fierent nisi*; s34 *nec … nec*; s36 *non aeque*, *nec … nec*; s37 *non oportebit
  neque … neque*, *neque* ×2. 0042: s1 *non semper*, *non esse* ×2; s2 *non fieri*; s3 *non incidetur*, *non incidi*; s4 *Non …
  nisi … non incidi*; s6 *non omnia*, *non magis*, *minime*. 0043: s2 *non sunt*; s3 *non sint*, *non esse*; s5 *non sit*, *nec*,
  *non sit*; s8 *non sit*, *non esse*; s10 *nihil extra*; s11 *nunquam*, *non necessarium*; s12 *Impossibile*, *nunquam*; s14
  *impossibile*, *non erit* ×2; s15 *Non necessarium*; s16 *nihil his prohibentibus*; s17 *Impossibile*, *nullam unquam*, *nulla
  ratione*; s18 *non rectam*; s19 *non potuisse*, *neque … neque*; s20 *non dicant*; s21 *impossibile*; s22 *impossibilia*; s24
  *Neque*, *nunquam*, *immortalis*; s25 *non ex eventu*; s26 *non vadam*, *non ire*; s28 *Non ergo*; s29 *ab impossibili*; s30
  *nullam*, *nunquam*; s31 *nunquam*; s33 *nullam*; s34 *nunquam*, *nihil proprium*; s35 *nullam*, *non sunt*; s37 *non secari*; s38
  *nihil*; s39 *neque … neque … non*, *non sunt* ×2; s40 *impossibilium*; s41 *Impossibile … nunquam*; s42 *nunquam non*, *non
  esse*; s43 *non semper*; s44 *non semper* ×2; s45 *non semper*, *et non*, *non sint*, *non esse* ×2, *non fieri*; s46 *non ante*,
  *non ferro*; s47 *non solum*, *non enim … non secari, nisi*; s48 *non secatur*; s55 *nihil* ×2; s56 *non actu*; s58 *non eodem*;
  s61 *nihil omnino*, *nunquam*, *nec … ulla*, *nulla quies*; s62 *nihil autem*; s66 *non admitti*; s67 *ulla*, *neque*, *nihil*;
  s68 *Nec*; s71 *non esset*, *non essent*, *non maneret*; s72 *nec* ×3; s76 *non lecturum*; s77 *non magis*; s78 *non legere*;
  s79 *non se aequaliter*, *non tamen*; s80 *non canescat*; s81 *minime*; s82 *non esse veram*. 0044: lemma s1 *non esse … non
  est … non est*; s2 *non omne*, *nec omne … non est … non esse*; s3 *Non enim*; s4 *non est*; ⟦p2⟧ s1 *non enim*, *nunquam non*;
  s2 *non sedere*, *non sedet*; s3 *non sedere non possit*, *non potest non sedere*, *non potest*, *non sedeat*; s4 *non sedet* ×2,
  *non sedere*; s5 *Non enim*, *non sedere*, *non sedet* ×2, *non sedeat*; s6 *non illam*; s7 *Non enim*; s8 *Nec*; s10 *Non enim*;
  s11 *non sedere*; s12 *non sedendum*; s14 *non accidisse non potest*; s15 *non accidat*, *impossibile*; s16 *non simpliciter*;
  s18 *non simpliciter*; s21 *non dicitur*; s22 *Neque … nisi*, *non potest non sedere*, *non ex necessitate*; s24 *non potest*,
  *nulla ratione*; s25 *non est* ×2, *non esse*, *non sine*, *non esse*; s26 *nullius*; s27 *Neque*, *non esse*, *non est*, *non
  esse*; s29 *non est*; s30 *Non … non est, non esse*, *non est*, *non esse*, *non simpliciter*. 0045: lemma s2 *non esse*, *non*;
  s3 *Non tamen*; s4 *non futurum* ×2, *non necesse*; s5 *non esse*; ⟦p2⟧ s1 *non ut*; s2 *non occidet*, *non occidere*; s3 *nulla*,
  *non sunt* ×2; s4 *non ita*, *non est*, *non esse*, *non nobis*; s5 *non est*, *non lecturus*; s6 *nullus*, *non eum*; s7 *non
  quod … nesciamus*, *non esse*; s8 *non ex*, *impossibilitas*; s9 *Non enim*; s10 *nesciamus*; s11 *nequit*, *non ex*, *non
  tamen*; s12 *non fieri*, *non tamen*, *non fiet*; s13 *non fiet*, *non potest*; s15 *non est*; s16 *nulla*; s18 *nunquam*, *non
  esset*, *nulla*; lemma ⟦p3⟧ s2 *non semper* ×2, *non sunt*; ⟦p4⟧ s3 *non semper* ×2, *non sunt*; s4 *neque … neque … non*; s6 *non
  esse*; s7 *non fuit* ×2; s8 *non esse*; s9 *non erit*; lemma ⟦p5⟧ s2 *non tamen jam* (and the `[cj:]` on *Nam*); s3 *non est
  necesse*; ⟦p6⟧ s1 *non esse definite*; s2 *non tamen*; s4 *non necesse*; s6 (the `[cj:]`, dropped *non*); s7 *non est*, *non
  tamen omnino*, *non contingit*; s8 *neque*, *non esse*. None added, none dropped.
- **New markers:** two `[cj:]`, both polarity: 517B (0045 ⟦p5⟧⟦s2⟧ lemma, printed *Nam* for *Non*) and 517C (0045 ⟦p6⟧⟦s6⟧, dropped
  *non*). No `[sic:]`, no `[d:]`.
- **Pending patches:** P158–P165 (§2): 5 digitization faults (P158, P160, P161, P164, P165), 1 digitization punctuation (P163), and
  2 E11 on worn first-printing sorts toward w2 (P159, P162).

## Stint 15 (chunks 0046–0049; 518B–525; 3,752 Latin words)

Stint 15 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips, 600 dpi zooms at 517D, 522A and
522B), first-printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p265, p267 opened) and second printing w2
(`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p260, p262 opened) at every site in question, every foot strip read full width:
**p264 (from the 518B lemma *Neque enim quemadmodum*, the debt from stint 14, to the foot: the LIBER QUARTUS head and the prooemium
cols. 517D/518D), p265 (519/520), p266 (521/522), p267 (523/524), p268 (525/526, through the full-width 525 list and the lines
below it)**. Corners read on each (517/518 … 525/526). **Foot notes: none, any layer, pp. 264–268** (checked zero). Text = TEI
except P166 (§2). Plate reads in `data/briefs/7770-PLATE-READS-O.json`.

- **How Book IV opens on the plate (p264).** Col. 518 runs down to 518D *prolixitatem voluminis terminemus.*; a full-width rule;
  the head **LIBER QUARTUS.** set full width and centred; then two columns, the left headed with band **D** in the gutter and numbered
  by the TEI 517D (*Est siquidem libri hujus … lectoris et diligentiae*), the right 518D (*et studio, cupientis … ab Aristotele su-*).
  The column numbers therefore step back from 518 to 517 at the head, which is why the TEI (and the chunk) set a bare `[0517]` in
  its own paragraph (⟦p3⟧) before `[0517D]`. No separate head for the prooemium, no dedication, no ornament: Boethius's prooemium
  (on the obscurity of the book, the two commentaries, and the promised *breviarium*) runs straight into the commentary at 519A
  (*Nunc vero quoniam ab Aristotele supra monstratum est …*) with no break, in the same paragraph (⟦p4⟧). Translated as printed,
  no comment of ours: `## BOOK FOUR.`, the bare `⟦p3⟧ ⟦s1⟧ [0517]` mirrored (precedent 0034 `## BOOK THREE.`), then ⟦p4⟧.
- **Head DE ENUNTIATIONIBUS INFINITIS. (standing-heads ruling).** Printed on p265, col. 520, in small capitals centred directly above
  the 520B lemma *Quoniam autem est affirmatio*, exactly where the TEI puts it (the last line of 0046). Translated: `## ON INFINITE
  ENUNCIATIONS.` (7771's English head, with 7770's printed stop).
- **517D Greek *Περὶ ἐρμηνείας* (the owed breathing read).** At 600 dpi: ours p264 ink-filled (no decision); **w3 p265 and w2 p260 both
  set a smooth breathing over the epsilon** (a comma-form mark, head on top and tail descending on its right; a rough breathing would
  turn the other way). Correct Greek is ἑρμηνείας; Migne prints ἐ on both copies that can be read. TEI ἐρμηνείας = plate: no patch,
  carried verbatim (C1 Greek rule). *Περὶ*: the accent on iota is not separable from the sort at any resolution; TEI's grave kept.
  The only Greek in the range.
- **`[cj:]` 522A (0048 ⟦p1⟧⟦s1⟧, polarity, *finito* for *infinito*):** *faciens hujusmodi divisionem principalem, ut sit:
  Propositionum aliae sunt ex finito nomine, aliae ex finito.* All three copies print *finito* twice (ours p266 at 600 dpi, w3 p267,
  w2 p262), so it is Migne's. As printed the "principal division" divides propositions into the finite and the finite; the
  sentence's own lead-in names the two members (*quae ex infinito nomine, et finito nomine fiunt*), and so do 521A ⟦s11⟧ (*aut
  ex infinito … aut ex simplici et finito*) and 521B ⟦s15⟧ (*aliae … ex infinito nomine subjecto, aliae vero ex finito*), each time
  infinite first. One member lost its privative *in-*, which reverses that member: polarity class by effect. The bracket goes on the
  first *ex finito nomine*, since Boethius puts the infinite first all three times; the fault could equally sit on the second, and
  the gloss is the same either way. English: "some are from a finite name [cj: *ex finito nomine*; read *ex infinito nomine*, "from an
  infinite name"], others from a finite." No patch (the plate prints it).
- **`[cj:]` 522B (0048 ⟦p1⟧⟦s4⟧, polarity, dropped *non*):** *Si negativa, negativam servaret enuntiationem, negativa autem est, ut
  est non homo ambulat.* All three copies print the example without a second *non* (ours at 600 dpi, w3, w2). The sentence gives the
  example of a NEGATIVE that the infinite name keeps negative, and prints the affirmative of ⟦s3⟧ word for word (*ut est non homo
  ambulat*). The argument requires *non homo non ambulat*, the negative from an infinite name in Boethius's own table (522A ⟦p6⟧).
  English: "but a negative is, as is not-man walks [cj: *non homo ambulat*; read *non homo non ambulat*, "not-man does not walk"]."
  No patch.
- **0048 ⟦s12⟧ 522C *Qualis autem debeat esse propositio de qua tractat, ostendi dicens, unum autem oportet esse …*:** *ostendi* on all
  three copies. It parses (first person perfect, "I have shown"), but what follows *dicens* is Aristotle's lemma (520B), so the sense
  wants *ostendit* ("he showed, saying"). A merely odd reading that construes: rendered as printed, "I have shown, saying", crux only.
  **Question for the orchestrator** whether this is rather a `[sic:]` (no printing gives *ostendit*).
- **0047 ⟦s24⟧ 521C–D *Sunt enim infinitae propositiones simplices hae: homo ambulat, homo non ambulat*:** = plate. These are the
  *indefinitae* of the table (522A ⟦p3⟧ *Indefinitae ex simplici nomine subjecto*); Boethius calls the indefinite *infinitae* here.
  Not a reversal (both privative); rendered "the infinite simple propositions", crux only.
- **0046 ⟦s17⟧ 519C *Qualitate igitur potius quam nulla discrepant quantitate*:** = plate p265. The sense wanted is "by quality rather
  than by any quantity"; *nulla* after *quam* reads as an emphatic negative agreeing with the argument (they do not differ in
  quantity), not a reversal of its clause. Rendered literally, negative carried: "They differ therefore by quality rather than by no
  quantity." Crux only. **Flag for the blind read.**
- **0046 ⟦s30⟧ 520A *sed non est verum homo ambulat, si non homo ipse ambulet*:** the *si non homo ipse ambulet* can be "if man himself
  does not walk" (as ⟦s34⟧ *nisi ipse homo ambulet*) or "if not-man itself walks" (the horse, ox, lion). Rendered "if man himself does
  not walk", the negative carried; the second reading noted here. Crux only.
- **0046 ⟦s9⟧ 519B:** *… adjectione nominis infiniti. [0519B] Sed quoniam propositiones omnes …*: two printed sentences in one TEI ⟦s⟧
  (= plate *infiniti. Sed*). Pattern 8: stop kept inside ⟦s9⟧. ⟦s9⟧'s second sentence, like 0047 ⟦s6⟧ (*Sed quoniam cum de nomine
  loqueretur … profertur.*), is a *quoniam* clause with no main verb before the printed stop: rendered as printed.
- **0047 ⟦s2⟧ 520D *homo rationalis … ut totus intellectus sit homo rationabilis est*:** = plate. *rationabilis* for the *rationalis* of
  the same example: both rendered "rational", since the example is one. Crux only.
- **0047 ⟦s9⟧ 521A *Quandoque in nomine infinitum etiam nomen dicitur*:** rendered "Since at times under name an infinite name too is
  spoken of" (*quandoque* as causal, the clause giving the reason for *necesse est*). Crux only.
- **0048 ⟦s5⟧ 522B *Verba vero quae sunt infinita juncta in propositione non affirmationem, sed perficere negationem*:** an
  accusative-infinitive with its governing verb (*noverat*, ⟦s3⟧) before two printed stops. Rendered "But that verbs which are
  infinite, joined in a proposition, effect not an affirmation, but a negation, …", the "that" carrying the dependency. Crux only.
- **0048 ⟦s22⟧ 523A *cum diffinitio verborum, daretur*:** the comma between subject and verb is printed (p267). Kept: "when the
  definition of verbs, was given".
- **0048 ⟦s38⟧ 523D–524A (the Stoics):** *ut esset non homo ambulat negatio … cum dicimus non homo, an infinitum nomen esset, an vero
  finitum cum negatione conjunctum*: the point is the ambiguity, so the English leaves both *non homo* UNHYPHENATED here ("not man
  walks", "not man"), against the house hyphen for the infinite name, which would settle the question the sentence leaves open.
- **0049 ⟦s20⟧–⟦s27⟧ 525D–526B *Socrates philosophus est*:** the same Latin is read two ways (*Socrates-philosopher exists* = lives;
  *Socrates is a philosopher*). The English keeps one rendering of the printed example both times, word for word, "Socrates
  philosopher is" (and "Socrates philosopher lives", "Socrates philosopher"), so the ambiguity Boethius is exploiting survives; the
  glosses inside ⟦s25⟧ (*Socratem philosophum esse atque vivere* / *Socratem philosophari et philosophum esse*) are rendered in
  ordinary English. *Lycaeo* "the Lyceum".
- **0049 ⟦s11⟧ 525C *in quibus est tertium adjacens est, secundum praedicatum*:** *secundum praedicatum* = "according to the predicate"
  (answering *de subjecto considerationem fecit* in the same sentence), not "the second predicate". Crux.
- **0049 ⟦s37⟧ 526C:** the four propositions are listed *homo justus est, homo est non justus, non est non justus homo, non est justus
  homo* (= plate), in a different order and word order from the lemma (⟦s8⟧–⟦s11⟧) and the list (⟦p3⟧–⟦p6⟧). House example style
  throughout ("man is just, man is not-just, man is not not-just, man is not just"); order as printed.
- **0049 lemma ⟦s1⟧ *Quando autem est tertium adjacens praedicatur*:** without 7771's comma after *tertium*; rendered "But when is is
  predicated third adjacent" (*tertium adjacens* "third adjacent", §0). In the commentary the cited word is quoted ("is"); where
  Boethius re-quotes the lemma's clause (⟦s5⟧, ⟦s10⟧) it is set as in the lemma.
- **Tables and list.** 521/522 (0047 ⟦p3⟧–⟦p14⟧): one English row per printed row, two cells ` | ` (§1 conv. 4); the last row's *amb.*
  (printed abbreviation, for width) is expanded "walks", the row kept as the TEI's two ⟦s⟧. 525 (0049 ⟦p3⟧–⟦p6⟧): the TEI `<list>`
  carried as the chunk's four bullets with their ⟦s⟧, in the plate's reading order (row by row across both columns). Stops: P166.
- **`non omnino` / *omnino* sites:** one *omnino*, no *non omnino*: 520D 0047 ⟦s4⟧ *aut omnino nomen esset* "was either altogether a
  name".
- **Running lists:** *placitum* none, and the list is now closed at 39 (the fortieth token is 0008's frontmatter incipit; §0).
  *animus* 1 site "mind" (524C); no *anima*, no *mens* (§0). Lemma differences for 518B, 520B, 524D logged (§0).
- **Anchors:** every column anchor reproduced in order (script check), mid-sentence where the chunk sets it: 0046 ⟦s5⟧ "he has not
  [0518C] posited", ⟦s27⟧ "But not [0520A] Socrates walks", ⟦s33⟧ "in that which is, [0520B] man walks"; 0047 ⟦s24⟧ "man does not
  [0521D] walk"; 0048 ⟦s56⟧ "only those contrajacent [0524D] contradictorily" (*solum [0524D] contradictorie*); 0049 lemma ⟦s5⟧ "to
  just, [0525A] or to not-just", ⟦s16⟧ "the whole [0526A] proposition". The bare `[0525]` opening the 525 list kept as the chunk sets
  it. ⟦p⟧/⟦s⟧ markers identical to the Latin in all four chunks; frontmatter copied verbatim; both heads mirrored.
- **Lemmata:** italic paragraphs 0046 ⟦p1⟧, 0047 ⟦p1⟧, 0049 ⟦p1⟧. Boethius's quotations of them inside the commentary are roman.

**Terms §0 lacks (used here; propose for the glossary):** *breviarium* "breviary" (518D, the promised abridgement); *commentatio*
"commentation" (held); *diffusio; diffundere; diffuse* "diffusion; to diffuse; diffusely"; *stylus* "style" (manner, 518D);
*altitudo* "depth"; *subtilitas* "subtlety"; *prolixitas* "prolixity"; *ambulabilis* "able to walk"; *particularitas;
universalitas* "particularity; universality"; *proprietas* "property"; *privatio* "privation" (held); *subripere* "to steal away"
(522D); *subauditio* "understanding beneath" (523A; from *subaudire*); *perficere* "to effect" (522B); *privare ac destruere* "to
deprive and destroy" (524B); *contrajacens* "contrajacent" (held); *extrinsecus* (of times) "outside" (7771); *ratio* (lemma 520C)
"account" (7771); *disputare* "to dispute"; *philosophari* "to philosophize"; *Lycaeum* "the Lyceum"; *Stoici* "the Stoics" (held).

- **Negations:** every printed negative in 0046–0049 carried (checked by script, sentence by sentence, against the Latin; the five
  count-differences it reports are *non posse*/*non possit* rendered "cannot"). 0046: lemma *Neque … non sunt … non esse*; ⟦p2⟧ s3
  *Non enim*; s4 *non eumdem*, *minime*; s5 *non utraque*; s7 *non sunt*, *non sint*; s8 *Non enim*; s10 *nulla*; ⟦p4⟧ s1 *non
  hanc … nisi*, *nihil labori*; s5 *non stabili neque*; s6 *non homo*; s8 *non homo*; s11 *non homo*; s13 *non homo* ×2; s14 *non
  homo* ×2; s17 *nulla*; s19 *non homo*; s20 *non est necesse*; s21 *non ambulare*; s25 *Nisi*, *non est verum*; s27 *Non autem*,
  *nisi*, *non homo*; s28 *non homo*, *non quidem*; s30 *non homo*, *non est verum*, *si non*; s33 *Non etiam*, *nisi*, *non homo*;
  s34 *non homines*, *non homo*, *non autem*, *nisi*; s35 *non homo*. 0047: lemma s3 *non homo*, *non dico*; s5 *non currit, non
  verbum*; s7 *nulla*; s8 *non est* ×2, *non homo* ×2; s9 *non est* ×2, *non homo* ×2; ⟦p2⟧ s6 *non esset*; s12 *non homo*; s24 *non ambulat* ×2, *non homo* ×2, *nullus*; s25 *non homo* ×2, *nullus*; s26 *non ambulat*; s27 *non homo* ×2, *non ambulat*;
  table rows ⟦p4⟧–⟦p14⟧ every *non*/*Nullus*. 0048: s1 (the `[cj:]`); s2 *non solum*; s3 *non homo*; s4 *non homo* (and the `[cj:]`);
  s5 *non affirmationem*; s10 *non homo*; s11 *non homo*; s13 *non homo*, *non diceret*, *non vocaret*, *non homo*; s14 *non currit*,
  *non simpliciter*; s18 *Neque … unquam ulla … non possit*; s20 *non est nomen*, *non potest*; s23 *non est dubium*, *nulla*; s24
  *non posse*; s25 *nulla ratione*, *nihil*, *non debet*; s26 *non homo*; s28 *Ne*, *non potest*, *nemo*, *nec*; s29 *nulla …
  unquam*; s31 *non ambulat*; s32 *non jam*, *non* (the particle), *non ambulat* ×2, *non ambulare*, *non posse*; s33 *non
  infinitum*, *non particula*; s34 *nullam*; s36 *non … jam*; s38 *non homo* ×2; s41 *non ambulat*; s42 *non etiam*; s44 *Neque*;
  s45 *non est*, *non necesse*; s46 *non homo*, *non negatio*; s47 *non homo*, *non homine*; s48 *non ambulat*, *non potius*; s49
  *non ambulat*, *non … praedicat*; s53 *Non est*; s56 *non solum*. 0049: lemma s4 *minime*; s5 *non justo*; s9 *non est*; s10 *non
  justus*; s11 *non est non justus*; s12 *non est*, *non justo*; ⟦p2⟧ s5 *non enim*; s7 *non ita*; s8 *non tertium*; s10 *non
  quoniam*; s11 *non etiam*; s15 *non praedicatur*; s16 *non quasi*; s17 *non constituit*, *non dixit*; s18 *Non enim*; s23 *non
  etiam*; s25 *non jam*; s27 *non simpliciter*; s30 *nihil*; s36 *non subjectum*; s37 *non justus* ×2, *non est* ×2; list ⟦p4⟧ s3,
  ⟦p6⟧ s1, s3. None added, none dropped.
- **New markers:** two `[cj:]`, both polarity, both in 0048: 522A ⟦s1⟧ (*finito* for *infinito*) and 522B ⟦s4⟧ (dropped *non*). No
  `[sic:]`, no `[d:]`.
- **Pending patches:** P166 (§2): digitization punctuation, two unprinted stops in the table and list rows.
- **Owed to stint 16:** nothing from p268: its text below the 525 list (0050 ⟦s1⟧–⟦s4⟧, 525D *Simplices in supraposita descriptione*
  … 526D *ad pau-*) was collated in this visit (= TEI) and its foot strip read (no notes), recorded in the p268 entry. Stint 16 opens
  at p269 (527/528).

## Stint 16 (chunks 0050–0051; 525D–532B; 2,307 Latin words)

Stint 16 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips; the 531B table at 600 dpi), first
printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p270, p271, p272 opened) and second printing w2
(`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p266, p267 opened) at every site in question, every foot strip read full width:
**p269 (527/528), p270 (529/530), p271 (531/532: both columns down to the full-width table, and the table)**. Corners read on each
(527/528, 529/530, 531/532; w3 p272 = 531/532, w2 p266 = 529/530, p267 = 531/532). **p268** (525/526: 0050 ⟦s1⟧–⟦s4⟧, 525D
*Simplices in supraposita descriptione* … 526D *ad pau-*) was collated by stint 15 in its p268 visit (= TEI, no notes; recorded in
`7770-PLATE-READS-O.json`), not reopened. **Foot notes: none, any layer, pp. 269–271** (checked zero). Text = TEI except P167, P168
(§2). Plate reads in `data/briefs/7770-PLATE-READS-P.json`.

- **The 531B table (0051; the descent 532B→531B is the plate's reading order at a full-width element, as stint 1 found).** Set full
  width across both columns under 531B/532B, three rows of five cells: a quality label, a proposition, the row label (centred in the
  gutter), a proposition, a quality label. At 600 dpi (ours p271):
  `Affirmatio. | Est justus homo. | Simplices. | Non est justus homo. | Negatio.`
  `Negatio. | Non est justus homo. | Privatoriæ. | Est justus homo. | Affirmatio.`
  `Negatio. | Non est non justus homo. | Infinitæ. | Est non justus homo. | Affirmatio.`
  All 15 cells = TEI except P168 (row 1 *Affirmatio:* colon; the plate a stop). The TEI's row order and cell order are the plate's
  (left to right across the gutter). English: one paragraph per printed row, cells ` | ` (§1 conv. 4, as 0047), ⟦s⟧ kept where the
  chunk sets them (row 1's ⟦s1⟧ holds two cells because of the TEI colon: P168). Row labels "Simples. / Privatives. / Infinites."
  (plural, as 0047's "Indefinites", "Universals").
- **`[cj:]` ×2, 531B table row 2 (0051 ⟦p2⟧⟦s2⟧, ⟦s4⟧; polarity, a lost privative *in-*):** the PRIVATORIAE row prints *Non est justus
  homo.* and *Est justus homo.*, on ours (600 dpi), w3 p272 and w2 p267 alike, so it is Migne's in both printings. As printed the
  "privatives" are the two simple propositions over again with their quality swapped, and the table no longer shows what it was set
  to show. The text that introduces it says exactly what goes there (0050 ⟦s93⟧ *sub ea quae dicit, est homo justus, ponatur quae dicit
  non est homo injustus, et sub ea quae dicit non est homo justus, ponatur ea quae proponit est homo injustus*; ⟦s95⟧ *privatoria, quae
  dicit est injustus homo … privatoria quae dicit non est injustus homo*), and ⟦s91⟧ names the privatives *est injustus homo* / *non
  est injustus homo*. A prefix loss that reverses its member: the polarity class by effect (522A ruling). English: "Man is not just
  [cj: *Non est justus homo*; read *Non est injustus homo*, "man is not unjust"]" and "Man is just [cj: *Est justus homo*; read *Est
  injustus homo*, "man is unjust"]". No patch (the plate prints it). Two brackets, one per cell, because each cell is a separate
  printed proposition; the orchestrator may prefer one bracket on the row.
- **`[cj:]` 530C (0050 ⟦s75⟧, polarity, a lost privative *in-*):** *Denuntiant autem privationem hae quae dicunt, homo injustus est, homo
  injustus non est; ergo istiusmodi, quae proponunt, homo injustus est, homo justus non est. Illae, inquit, consentiunt quae sunt ex
  infinito praedicato …* All three copies print *homo justus non est* (ours p270, w3 p271, w2 p266). The *ergo istiusmodi* clause
  repeats the privative pair just named, as the thing the infinite-predicate propositions *consentiunt* with (⟦s76⟧–⟦s77⟧, ⟦s81⟧
  *hae privatoriis consentiunt*); its second member has lost *in-* and become the simple negation, which is not a privative at all
  (⟦s91⟧). Bracket on the printed proposition: "man is not just [cj: *homo justus non est*; read *homo injustus non est*, "man is not
  unjust"]". The sentence is Herminus reported, and still elliptical with the bracket (*istiusmodi … Illae … consentiunt* has no
  verb of its own until ⟦s76⟧); the English keeps the stop where the plate has it.
- **`[cj:]` 529B (0050 ⟦s54⟧, *quod liber* for *quodlibet*; NOT polarity — question for the orchestrator):** *qui dicunt exempla hic
  esse finiti praedicati et infiniti, in quibus quod liber praedicatum sit, aeque accipi oportere*. All three copies print *quod liber*
  as two words with normal spacing (ours p270, w3 p271, w2 p266). As divided it does not construe: *liber* is masculine nominative
  and has nothing to agree with (*praedicatum* is neuter, which would want *liberum*), and "that the predicate be free" is not a
  sense the sentence can carry. *quodlibet* gives exactly the sense of ⟦s52⟧ *volens sumere quodcunque praedicatum* and ⟦s55⟧ *in
  quibuscunque nominibus*. Fired under the C12 1147B ruling (*interea*: "Migne's word division is printed text, and as divided it does
  not construe" → `[cj:]`) and the C13 construe test for non-polarity conjectures; no printing construes, but the words are words, so
  not `[sic:]`. English keeps the printed words' sense: "in which, that the predicate be free [cj: *quod liber*; read *quodlibet*,
  "whatever"], must be accepted equally". **If the orchestrator holds this to the "merely odd reading" limit, it drops to a crux and
  the bracket comes out; the English stays.**
- **527D (0050 ⟦s21⟧) *si quis resolvere praepositiones velit in suis terminis*:** *praepositiones* on ours and w3 (p270), = TEI. The
  sense wants *propositiones* (resolving a proposition into its terms). A real word (*praepositio* "preposition"), the clause construes,
  and the slip names a fact, not a reversal: crux only. Rendered "prepositions".
- **530D (0050 ⟦s84⟧) *quae vero non exponent nihil planum fecit*:** *exponent* (future, "they will expound") on all three copies; the
  sense wants a participle, *exponens* ("expounding, he made nothing plain"). A word, construing after a fashion as an aside: crux
  only. Rendered "and which not, they will expound, he made nothing plain". (*fecii* is P167.)
- **530D (0050 ⟦s83⟧) *longe a toto intellectum et ratione sententiae discrepans*:** *intellectum* accusative after *a* beside the
  ablative *ratione* (= plate, ours p270, w3 p271). A case slip that still reads: rendered "from the whole understanding and reason of
  the sentence", crux only.
- **527B (0050 ⟦s15⟧) *Ita igitur ex sex propositionibus, id est homo, non est homo, est justus, non est justus est non justus, non est
  non justus*:** = plate p269. The first member lacks *est* (absorbed by *id est*?), and no comma between *non est justus* and *est non
  justus*. Rendered as printed: "that is man, man is not, just is, just is not not-just is, not-just is not". Not polarity (no
  negative reversed); crux only.
- **529A (0050 ⟦s50⟧) *sed non eum oportuit confundi*:** *eum* on ours and w3 (= TEI). "but it was not fitting for him to be confused";
  ⟦s53⟧ *Non ergo oportuit Alexandrum conturbari* the same construction. The negative carried both times.
- **528D (0050 ⟦s47⟧)** *est enim hoc loco et non est, homini et non homini adjacet, turbabat expositores*: the quoted clause is the
  subject of *turbabat*; rendered as printed with the quotation as subject ("for is in this place and is not, lies adjacent to man and
  to not-man, troubled the expositors"), no "that" supplied. ⟦s47⟧ *sed justo non justo dicens* (no *et*, = plate): "but to just,
  not-just, saying".
- **528C (0050 ⟦s40⟧–⟦s41⟧):** two printed sentences without a main verb (*Hoc autem cur evenit, quoniam … duas faciens propositiones.
  Non est iterum negatio cum justo et non justo alias duas negationes.*). Rendered as printed, no verb supplied.
- **527C (0050 ⟦s18⟧) *ut hoc quod ait tertium non ad praedicationem referatur potius quam ad ordinem*:** the negative carried where it
  stands, "is referred not to predication rather than to order" (the sense: to order rather than to predication; the scope is the
  printed one).
- **531B (0050 ⟦s91⟧) *haec rursus injustitia subjectum privat*:** the same construction as *justitia subjectum privat* in the same
  sentence, rendered in parallel: "deprives the subject of justice … deprives the subject of injustice". Printed so; crux only.
- **0050 ⟦s92⟧ *nec non etiam sint aliae duae infinitae*:** the affirming idiom, "and also there are" (399B precedent).
- **0050 ⟦s29⟧, ⟦s68⟧ *duae vero minime*:** "but two not at all", as the 0049 lemma.
- **Terms:** *colligens* (⟦s60⟧) "gathering" (literal gathering of what was said above, as stint 15's *Haec igitur colligens*; not the
  ruled "to infer"); *accidentia* (⟦s28⟧, ⟦s30⟧) "accidence" (what befalls the four propositions; kept apart from *accidens*
  "accident"); *denuntiare* "to announce" (§0 stint 3); *astringere* "to bind" (§0 stint 7); *consentire* "to consent" (§0
  *consentiens* "consenting"); *privatorius* "privative" (7771 §0; the substantive *privatoriae* "privatives"; C12's "privatory" was
  ruled for 7778, where Boethius sets *privatoria* against *privantia*: no such pair here); *descriptio* "description" (§0, the
  tables); *expositor* "expositor"; *scriptura; scriptio* "writing" (Alexander's emendation of the text of Aristotle); *editio*
  "edition" (⟦s69⟧ *in prima editione hujus operis* "in the first edition of this work"); *quinarius; senarius* "quinary; senary";
  *rationabiliter* "reasonably"; *solertissimus* "most skilful"; *acumen* "acumen"; *facultas* "faculty".
- **Running lists:** *placitum*: none (list closed at 39). *animus*: 1 site, 530B ⟦s70⟧ "mind" (§0). No *anima*, no *mens*. No
  *omnino* / *non omnino* site in 0050–0051. Lemma quotations logged in §0 (no lemma in this range).
- **Anchors:** every column anchor reproduced in order (script check): 0050 [0525D] [0526D] [0527A] [0527B] [0527C] [0527D] [0528A]
  [0528B] [0528C] [0528D] [0529A] [0529B] [0529C] [0529D] [0530A] [0530B] [0530C] [0530D] [0531A] [0531B] [0532A] [0532B]; 0051
  [0531B]. Mid-sentence where the chunk sets them ("to fewer [0527A]", "for is [0528D] in this place", "by false [0529D] writing",
  "announce privation [0530C]", "man is not [0530D] unjust"). ⟦p⟧/⟦s⟧ markers identical to the Latin; frontmatter copied verbatim.
- **Negations:** every printed negative in 0050–0051 carried (script count sentence by sentence against the Latin; the only
  differences are ⟦s66⟧ *neutra* "neither" and ⟦s92⟧ *nec non* "and also"). 0050: s1 *non est*; s2 *non justus* ×2, *non est*; s4
  *Nec*; s5 *non est* ×3, *non justus* ×2; s6 *non homo* ×2, *non est*; s11 *non est* ×2; s12 *non est*; s14 *non justus* ×2, *non est*;
  s15 *non est* ×3, *non justus* ×2; s16 *non justo*; s17 *non intellexisse*; s18 *non ad praedicationem*, *non, inquit*; s19 *non
  ad praedicationem*; s20 *non simpliciter*; s21 *Neque*, *non resolvit*; s23 *non in terminis*; s27 *non ad praedicationem*; s29
  *minime*; s32 *non justo*; s34 *non justo* ×2; s35 *non justo* ×4, *non est* ×2, *non* (the particle); s36 *non justo*, *non
  justus*; s37; s38 *non* (particle), *non justo*; s39 *non justo*, *non est* ×2, *non justus*; s40 *non est*, *non justo* ×2; s41
  *Non est*, *non justo*; s44 *non homini*; s46 *non est*; s47 *non justus* ×2, *non est* ×3, *non homini* ×3, *non apposuit*, *non
  justo*; s48 *non est*; s49 *non justus* ×2, *non est* ×2, *non justo*, *non dixit*, *non hominem*; s50 *non homini*, *non justo*,
  *non est*, *non philosophi*, *non eum*, *non homine*, *non justum*; s51 *non homini*, *non homo*; s52 *non homo*, *non justus*,
  *non justum*; s53 *Non ergo*; s54 *non turbabat*, *non homini*, *non est*, *non album*; s55 *non homini* ×2, *non ita*, *non homine*,
  *non justo* ×2, *non homo* ×3; s56 *non justus*; s58 *non alba*, *non ergo*, *non homini*, *non justum*; s59 *non justum*, *non homo*;
  s60 *non scriptura*, *non est*; s61 *non est* ×2; s62 *Non est*; s63 *non est*; s64 *non est*; s65 *non est*, *non justo*; s68
  *minime*; s73 *non homo* ×2, *non justus* ×2; s75 *non est* ×2; s76 *non justus* ×2, *non est*; s77 *non justum*; s78 *non homo* ×2,
  *non justus*, *non consentiunt*; s79 *Nulla*, *non homo*; s80 *Nec*, *non homo*, *non justus*, *non est*; s84 *non exponent*,
  *nihil*, *nihilo*; s86 *non est*; s87 *non justus* ×2, *non est*; s88 *non justus* ×2, *non est*, *nullum*, *nec* ×2; s89 *non est*;
  s91 *non est*; s92 *nec non*, *non est*; s93 *non est* ×2; s95 *non est* ×2, *non justus* ×2. 0051: every *Non*. None added, none
  dropped; the three `[cj:]` sites gloss a lost *in-*, not a negative particle.
- **New markers:** four `[cj:]`: three polarity (0050 ⟦s75⟧ 530C; 0051 ⟦p2⟧⟦s2⟧ and ⟦s4⟧ 531B table), one word-division (0050 ⟦s54⟧
  529B *quod liber*, flagged for ruling). No `[sic:]`, no `[d:]`.
- **Pending patches:** P167 (530D *fecii* → *fecit*, E11), P168 (531B table *Affirmatio:* → stop, digitization punctuation) (§2).
- **For the blind read:** 0050 ⟦s15⟧ list as printed; ⟦s18⟧ *non … potius quam* scope; ⟦s21⟧ *praepositiones*; ⟦s47⟧ quoted clause as
  subject; ⟦s54⟧ *quod liber* cj; ⟦s55⟧ *intulit justo et non justo* "brought it in to just and to not-just"; ⟦s75⟧ cj; ⟦s84⟧
  *exponent*; ⟦s91⟧ *injustitia … privat*; 0051 row 2 cj ×2.
- **Owed to stint 17:** p271 below the 531B table (531C–D, 532C–D: chunk 0052 onward), with its foot strip (read here: no notes) to be
  recorded in its own full read.

## Stint 17 (chunks 0052–0053; 531C–542A + the 541/542 table; 4,052 Latin words)

Stint 17 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips; the 541/542 table and 538D at 600
dpi), first printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p272–p276 opened) and second printing w2
(`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p267, p268, p269, p271 opened) at every site in question, every foot strip read full
width: **p271 below the 531B table (531C–D, 532C–D; the debt from stint 16), p272 (533/534), p273 (535/536), p274 (537/538), p275
(539/540), p276 (541A and 542A above the table, and the table)**. Corners read on each (ours 531/532 … 541/542; w3 p272–p276 = 531/532 …
539/540; w2 p267 = 531/532, p268 = 533/534, p269 = 535/536, p271 = 539/540). **Foot notes: none,
any layer, pp. 271–276** (checked zero). Text = TEI except P169, P170, P171 (§2). Plate reads in `data/briefs/7770-PLATE-READS-Q.json`.

- **The 541/542 table (0053 ⟦p3⟧–⟦p16⟧; the descent 542A→541B is the plate's reading order at a full-width element, as stint 1
  found).** Set full width under 541A/542A in two blocks. Block 1: three rows label | proposition (*Affirmatio simplex. | Homo justus
  est.* …), then the head *Indefinitae.* centred, then three rows proposition | label (*Homo justus non est. | Negatio simplex* …).
  Block 2 the same with *Definitae* (no stop) centred between its halves. At 600 dpi all 24 cells and both heads = TEI, cell for cell,
  including the bare *Negatio simplex* (no stop) and the bare *Definitae*. ⚑ The only difference is PLACEMENT: the TEI sets both heads
  first, as ⟦p3⟧ and ⟦p4⟧, before the twelve rows; the plate centres each between the third and fourth row of its own block. Moving
  them would renumber the chunk's ⟦p⟧ stamps (the P26 proviso forbids a re-stamp), so no patch: recorded here, the English mirrors
  the chunk's order. English: one paragraph per printed row, cells ` | ` (§1 conv. 4, as 0047 and 0051); heads "Indefinites." /
  "Definites" (italic as the chunk sets them). The table agrees with the text that announces it (0053 ⟦s13⟧–⟦s20⟧) at every cell.
- **`[cj:]` 533B (0052 ⟦s26⟧, polarity, an affirmation printed as a negation):** *Affirmatio enim privatoria quae dicit, est injustus
  homo, consentit infinitae affirmationi, quae dicit non est justus homo.* On ours p272, w3 p273 and w2 p268 alike, so it is Migne's.
  The member named "the infinite AFFIRMATION" is given as *non est justus homo*, the simple NEGATION, which reverses its quality: the
  printed *non* stands before *est* where the infinite affirmation has it after (*est non justus homo*, the form at ⟦s5⟧, ⟦s6⟧, ⟦s32⟧,
  ⟦s95⟧ and the 531B table). And the clause as printed contradicts the sentence's own *idem enim significant utraeque privatoria
  affirmatio et infinita affirmatio*, and ⟦s96⟧–⟦s97⟧, where the simple negation *plurimum dissidet* from the privative. Polarity by
  effect (C13/C14 rulings). English: "man is not just [cj: *non est justus homo*; read *est non justus homo*, "man is not-just"]".
  No patch.
- **`[cj:]` 534A (0052 ⟦s36⟧, polarity, a lost privative *in-*, the 530C class):** *quoniam affirmatio simplex quae dicit est justus
  homo, non sequitur privatoriam negationem quae est, non est justus homo*. On ours p272, w3 p273 and w2 p268. The member named "the
  privative negation" is given as the SIMPLE negation, which is not a privative at all (530C ruling); the same sentence names the
  privative negation correctly a line above (*privatoria negatio quae est, non est injustus homo*), and the point "as we have shown
  above" (⟦s9⟧–⟦s14⟧) is about *non est injustus homo*. English: "man is not just [cj: *non est justus homo*; read *non est injustus
  homo*, "man is not unjust"]". No patch.
- **`[cj:]` 536D (0052 ⟦s69⟧, polarity, *finita* for *infinita*, the 522A class):** *neque enim sequebatur negationem infinitam simplex
  affirmatio, aut simplicem negationem finita affirmatio*. On ours p273 and w3 p274 (w2 p269 clips the right margin at the site). The
  sentence restates the two that do NOT follow: the simple affirmation (to the infinite negation) and the INFINITE affirmation (to the
  simple negation), as ⟦s60⟧ *aut infinita affirmativa simplicem negativam sequitur*, ⟦s64⟧, ⟦s93⟧. As printed the second member is
  the finite (= simple) affirmation, which the work never says of the simple negation; the prefix loss reverses the member. English:
  "or the finite [cj: *finita*; read *infinita*, "the infinite"] affirmation the simple negation". (Contrast ⟦s35⟧ and ⟦s76⟧, where
  *finita affirmatio* is right: there it IS the simple affirmation, *est justus homo*.) No patch.
- **531D (0052 ⟦s4⟧) *duae negationes, una privatoria quae est non est injustus homo, et altera infinita quae est non est injustus
  homo*: CRUX ONLY, and a QUESTION for the orchestrator.** All three copies (ours p271, w3 p272, w2 p267) give the INFINITE negation
  the privative's proposition, word for word; the 531B table sets *Non est non justus homo* in the Infinitae row, and the parallel
  ⟦s5⟧ gives the infinite affirmation correctly (*est non justus homo*). This is a misnaming, not a reversal: *injustus* and *non
  justus* are both negative of *justus*, and Boethius holds that the privative and the infinite *idem significant* (⟦s26⟧). Under the
  C14 limits (polarity by effect; a merely odd reading crux only) I have NOT fired it: the English carries the print, "and the other
  infinite which is man is not unjust". If the orchestrator holds that a member naming the wrong one of two propositions the
  description itself distinguishes is a `[cj:]` (the 530C logic, where the misnamed member was "not a privative at all"), the bracket
  is `[cj: *non est injustus homo*; read *non est non justus homo*, "man is not not-just"]` on the second occurrence.
- **532A–B (0052 ⟦s7⟧) *et in veritate simplicem affirmationem privatoriam negatio sequitur*:** = plate (ours p271, w3, w2).
  *privatoriam* agrees with *affirmationem*, so the Latin says "negation follows the simple privative affirmation"; the sense (⟦s8⟧
  *Sequitur ergo affirmationem simplicem privatoria negatio*) wants *privatoria negatio*. A case slip in a word that construes (C14
  limit): rendered as printed, "the negation follows the simple privative affirmation", crux only. **For the blind read.**
- **534B (0052 ⟦s37⟧) *sequitur indefinita affirmatio*:** = plate (ours p272, w3 p273): *indefinita* for *infinita* (cf. 521C, stint
  15, *infinitae* for the indefinites). Not a reversal (both privative-prefixed); rendered "indefinite", crux only.
- **534B–C (0052 ⟦s39⟧) *Dico enim affirmationem simplicem … sequi infinitam negationem*:** a double accusative with an infinitive;
  either can be the subject. The English takes *infinitam negationem* as the subject ("the infinite negation … follows the simple
  affirmation"), as the sentence's own *sicut eamdem quoque simplicem affirmationem sequebatur privatoria negatio* and ⟦s40⟧ *simplicem
  affirmationem sequitur infinita negatio* fix it. Same reading at ⟦s52⟧ *affirmationem infinitam sequi simplicem negationem* ("the
  simple negation follows the infinite affirmation", ⟦s49⟧).
- **535B (0052 ⟦s52⟧) *sicut affirmatio quoque privatoria sequebatur*:** = plate. Nominative: as printed the privative affirmation is
  the one that "used to follow", which the next sentence denies (⟦s53⟧ *sicut eam nec privatoria affirmatio sequebatur*); the sense
  wants the accusative (*affirmationem … privatoriam*, the simple negation following it, as ⟦s49⟧). A case slip that construes:
  rendered as printed, "as the privative affirmation also used to follow", crux only. **For the blind read** (agency mis-bound by the
  print, 7a mechanism 5, ours not repaired).
- **538B (0052 ⟦s89⟧) *si quemadmodum affirmativa privatoria quae dicit, est injustus homo, non ita infinita affirmatio … non
  sequeretur simplicem negationem*:** = plate. The *quemadmodum* member has no verb, and *non ita … non sequeretur* doubles the
  negative. Read with the ellipsis (*non sequitur*) the double negative is coherent: a disagreement would exist only if the infinite
  affirmation DID follow where the privative does not. Both negatives carried ("not so the infinite affirmation … did not follow");
  no marker (the doubled negative agrees with the argument). **For the blind read.**
- **539B (0052 ⟦s95⟧) *nam omnino non contingit simplex affirmatio privatoriam affirmationem*:** = plate (ours p275, w3 p276, w2
  p271). *contingere* + accusative "to touch, reach"; the sense of the passage is *consentit* (⟦s96⟧). A word that construes:
  rendered "for the simple affirmation does not at all touch the privative affirmation", crux only (§0 *contingere* "to be possible /
  to happen" is the modal sense; this is the literal one).
- **538B (0052 ⟦s90⟧) *et illos nihil per hanc rationem, quam volunt addere recte disserere*:** = plate. Read as *illos … nihil … recte
  disserere* ("that they … discourse nothing rightly") with *quam volunt addere* as the relative; rendered so, crux only.
- **0052 ⟦s82⟧, ⟦s89⟧ anacolutha:** *Illi autem qui sumpserunt … non ita oportuit discrepantiam sumere* and *Illi vero qui … voluerunt
  … non ita oportuit colligi discrepantiam*: the nominative *Illi* has no verb of its own; rendered as printed ("But those who …, it
  was not fitting so to …"). *colligi* (⟦s89⟧) "to infer" (ruled; the logical sense). ⟦s66⟧ and ⟦s67⟧ are *quoniam* clauses with no
  main clause, and ⟦s70⟧ a *ne* clause standing alone: all rendered as printed, no verb supplied.
- **0052 ⟦s28⟧, ⟦s29⟧, ⟦s56⟧, ⟦s73⟧, ⟦s93⟧:** where the Latin fronts the followed proposition and the anchor or the following
  relative clause needs the Latin order, the English uses the passive ("is followed by"); the direction of following is the
  Latin's at every site (checked against the case endings).
- **0053 ⟦p2⟧⟦s1⟧ *quae sine nulla determinatione dicebantur*:** = plate p275. An emphatic negative after *sine* that agrees with
  the argument (they had no determination): crux only (461A–B, 519C class). Carried literally, "which were spoken without no
  determination". **For the blind read.**
- **0053 ⟦s8⟧ *non aiunt similiter solum se habere determinatas propositiones … sed etiam ad consequentiam*:** the *non* is printed
  before *aiunt* and governs *solum … sed etiam*: rendered "do not say that the determined propositions hold themselves similarly only
  …, but also as to consequence", the negative where it stands.
- **0053 ⟦s3⟧ *in his quae infinitae sunt et indeterminatae*:** = plate: Boethius's *infinitae* for the indeterminate (unquantified)
  propositions, as 521C; rendered "infinite", crux only.
- **Worn marks and press variants (crux only, no patch):** 538A (⟦s89⟧) ours a speck after *simplicem* reads as a semicolon, w3 p275 a
  clear comma = TEI (worn-mark rule); 538B ours *di^ere* (a worn *c*), w3 the same, TEI *dicere* (E11, TEI already right); 539D
  (⟦s100⟧) ours *locum ;* a speck, w3 p276 a comma = TEI; 540A (0052 ⟦s101⟧) *videamus* with NO stop on both first-printing copies
  (ours p275, w3 p276; = TEI), w2 p271 *videamus.*: base text, the English ends without a stop (Pattern 8); 540A lemma *Negatio,
  non omnis* comma on ours and w3, w2 *Negatio non*: press variant.
- **Greek:** 539D ἀναλυτικὰ = TEI (stint 1's read); carried verbatim. *in primi libri priorum resolutoriorum … fine* "at the end of
  the first book of the *Prior Resolutories*"; *in resolutoriis* "in the *Resolutories*" (as 0049).
- **Names:** *Porphyrius* Porphyry; *Herminus* (printed *Hermino*) Herminus; *Aspasius*; *Alexander*; *Aristoteles* Aristotle.
- **Terms (used here; §0 or earlier stints unless marked new):** *consentire* "to consent" (*consentiens* "consenting"); *concordare;
  concordans* "to accord; concordant" (new as verb; *concordia* "concord" §0); *discrepare; discrepantia* "to disagree;
  disagreement" (stint 5 row); *dissidere* "to dissent" (new; 7778 *dissidens* "disagreeing"; "dissent" keeps it apart from
  *discrepare*); *discordare* "to be at discord" (new); *angulariter respicere* "to look at angularly"; *angulares* "the angulars"
  (7771 lemma English); *dissimilitudo* "unlikeness" (new, against *similitudo* "likeness" §0); *conversio; convertere* "conversion;
  to convert" (7771); *econverso* "conversely" (7775/7777); *continua … et conjuncta propositio* "a continuous and joined proposition"
  (the conditional); *praeloqui* "to say beforehand" (new); *latitudo* "breadth" (new); *prolixitas* "prolixity" (stint 15);
  *caligo* "fog" (§0 486D); *edere* "to put forth" (of an expositor's exposition; *editio* "edition" for Boethius's own first
  commentary, stint 16); *animadvertere* "to take notice" (⟦s94⟧, new; the verb, not *animus*); *privatio* "privation",
  *privationes* "the privations" (the lemma's word, 0049); *privatorius* "privative" (7771; stint 16).
- **Running lists:** *placitum*: none (list closed at 39). *animus*: 1 site, 540C ⟦s8⟧ "mind" (§0). No *anima*, no *mens*.
  ***omnino* / *non omnino* sites** (by sense, each logged): 0052 ⟦s10⟧ *non omnino verum est dicere* "it is not altogether true to
  say" (not necessarily: the horse); ⟦s19⟧ *non est omnino verum* "it is not altogether true"; ⟦s50⟧ *non omnino necesse est* "it
  is not altogether necessary"; ⟦s95⟧ *omnino non contingit* "does not at all touch"; ⟦s100⟧ *exponi omnino non posse* "could not …
  be expounded at all" (*omnino non*, the negative after: "not at all"); ⟦s82⟧ *nulla est omnino discrepantia* "there is no
  disagreement at all"; ⟦s83⟧ *nihil omnino discrepant* "they disagree … in nothing at all"; *omnino homo* (⟦s11⟧ *neque enim omnino
  homo est*, ⟦s19⟧, ⟦s41⟧, ⟦s42⟧, ⟦s51⟧) "a man at all". Lemma differences for 540A and the commentary's quotations of the 524D and
  540A lemmata logged (§0).
- **Anchors:** every column anchor reproduced in order (script check): 0052 [0531C] [0531D] [0532B] [0532C] [0532D] [0533A]–[0533D]
  [0534A]–[0534D] [0535A]–[0535D] [0536A]–[0536D] [0537A]–[0537D] [0538A]–[0538D] [0539A]–[0539D] [0540A]; 0053 [0540B] [0540C]
  [0540D] [0541A] [0542A]. Mid-proposition where the chunk sets them ("man is [0533A] unjust", "man is not [0532D] unjust", "man is
  not [0539B] unjust"). ⟦p⟧/⟦s⟧ markers identical to the Latin in both chunks; frontmatter copied verbatim. Bands on the plate
  checked at each anchor: positional, all printed.
- **Negations:** every printed negative in 0052–0053 carried (script count sentence by sentence against the Latin; the only
  differences are *non … potest* / *nec … potest* rendered "cannot" at 0052 ⟦s12⟧, ⟦s20⟧, ⟦s51⟧). Doubled negatives carried at
  ⟦s64⟧ (*Duae vero minime … non sese habebunt* "But two not at all … will not hold themselves"), ⟦s89⟧ (above), 0053 ⟦s1⟧ (above).
  *nunquam* ⟦s72⟧ "never"; *nemo* ⟦s51⟧ "no one" ×2 (*nullus … potest* "no one can"); *nil* ⟦s26⟧ "in nothing"; *nisi tantum*
  ⟦s26⟧ "except only". None added, none dropped; the three `[cj:]` gloss a misprinted member, the printed words keep their English.
- **New markers:** three `[cj:]`, all polarity, all in 0052: 533B ⟦s26⟧, 534A ⟦s36⟧, 536D ⟦s69⟧. No `[sic:]`, no `[d:]`.
- **Pending patches:** P169 (536B *negationum* → *negationem*), P170 (538D *infinitorum* → *infinitarum*), both digitization; P171
  (540A lemma *nabent* → *habent*, E11) (§2).
- **For the blind read:** 0052 ⟦s4⟧ (question above); ⟦s7⟧ *privatoriam*; ⟦s26⟧, ⟦s36⟧, ⟦s69⟧ cj; ⟦s37⟧ *indefinita*; ⟦s39⟧/⟦s52⟧
  subject of the double accusative; ⟦s52⟧ nominative *affirmatio … privatoria*; ⟦s89⟧ *non ita … non*; ⟦s95⟧ *contingit*; ⟦s90⟧
  *recte disserere*; 0053 ⟦s1⟧ *sine nulla*; ⟦s8⟧ *non aiunt … solum*.
- **Owed to stint 18:** p276 below the 541/542 table (541B–D, 542B–D: chunk 0054 onward, opening *In hoc ordine propositionum*), with
  its foot strip (read here: no notes) to be recorded in its own full read.

## Stint 18 (chunks 0054–0056; 541B–549D + the 547/548 and 549A tables; 3,518 Latin words)

Stint 18 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips; the 549A table, 544D *hoc*, the
548B lemma *auae* and the p277 corner at 600 dpi), first printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p278, p280, p281
opened) and second printing w2 (`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p275, p276 opened) at every site in question,
every foot strip read full width: **p276 below the 541/542 table (541B–D, 542B–D; the debt from stint 17), p277 (543/544), p278
(545/546), p279 (547/548, with the 2×2 table), p280 left column (549A–D, through the 549D lemma and 0057's first line)**. Corners read
on each (ours 541/542 … 549/550; ours p277's left numeral is ink-filled and reads like *545*, w3 p278 prints a clear *543*).
**Foot notes: none, any layer, pp. 276–280** (checked zero). Text = TEI except P172, P173, P174 (§2). Plate reads in
`data/briefs/7770-PLATE-READS-R.json`.

- **The 547/548 table and the 548A→547 descent (owed, stint 1).** p279 opens with five lines across each column (547A *infinitae,
  determinatione tamen adjecta … sub affirmatione uni-*; 548A *versali simplici … homo non justus.*), then a full-width table of two
  rows, two cells each (*Omnis est justus homo.* | *Non omnis est justus homo.* / *Omnis est non justus homo.* | *Non omnis est non
  justus homo.*), the left cells centred in col. 547, the right in col. 548; then both columns resume (547A *His ergo ita
  dispositis*; 548A *esse posse supra docuimus*). The TEI's [0547A] … [0548A] (end of 0054) → table [0547] → [0547A] … [0548A] (0055)
  is that reading order: confirmed, no patch. Cell by cell at 300 dpi: all four = TEI, every cell with its stop. The TEI carries the
  table as a two-item `<list>`, one item per printed row, each cell its own ⟦s⟧; the English keeps the chunk's bullets and ⟦s⟧, as
  0049's 525 list (stint 15), no ` | `. (w2 p275 resets the table stacked, one proposition per line: a second-printing layout, not
  followed.)
- **The 549A table (549A *jutus*, owed).** Two rows of two cells set across col. 549 (not full width): *Est non homo justus* | *Non
  est non homo justus* / *Est homo non justus* | *Non est non homo non justus.* (only the last cell has a stop). **549A *jutus*
  verdict: the plate prints *justus*, clear at 600 dpi on ours, and w3 p281 and w2 p276 the same; the TEI's *jutus* is a
  digitization fault: P174.** Each row is one TEI ⟦s⟧ holding two cells, so the English sets ` | ` between the cells inside the ⟦s⟧
  (0047 setting); the bare rows keep no stop.
- **`[cj:]` 549A table row 2 cell 1 (0055 ⟦p7⟧⟦s1⟧, polarity, a member given a proposition with different truth conditions):** the
  plate prints *Est homo non justus* (ours, w3 p281, w2 p276 alike: Migne's). The sentence that introduces the table says the four
  are those in which *non homo* is posited as subject (⟦p5⟧⟦s6⟧ *Si quis enim ponat non homo quidem subjectum*), and the next says of
  all four *non homo quidem subjectum est* (⟦p8⟧⟦s1⟧); the cell's own row-mate is *Non est non homo non justus*, and Boethius's list at
  ⟦p8⟧⟦s7⟧ gives the pair as *non homo non justus est, non homo non justus non est*. As printed the cell is the finite-subject,
  infinite-predicate affirmation (*man is not-just*), the proposition of an earlier table, whose truth conditions differ from those
  of *not-man is not-just* (the 533B line: different truth conditions, not a misnaming of form). English "Man is not-just [cj: *Est
  homo non justus*; read *Est non homo non justus*, "not-man is not-just"]". No patch (the plate prints it).
- **`[cj:]` 549A (0055 ⟦p8⟧⟦s1⟧, polarity, an *in-* the argument does not have):** *sed in superiori oppositione finitum quidem
  praedicatur nomen quod est justus, in inferiore vero infinitum quod est non injustus.* On ours, w3 p281 and w2 p276 alike. The
  infinite predicate of the lower opposition is *non justus*, as the table's row 2 and ⟦p5⟧⟦s6⟧ (*aut infinitum, ut est non justus*)
  print it; *non injustus* "not unjust" is the negation of the privative, which says the reverse of *non justus* (Boethius's own
  equation, 0054 ⟦s13⟧ *idem enim est esse injustum quod non justum*). The member is named with a term of the opposite sense:
  polarity by effect (C13/C14 rulings; the 530C/534A class run the other way, an *in-* added where 530C lost one). English "an
  infinite which is not unjust [cj: *non injustus*; read *non justus*, "not-just"]". No patch. **Flag for the orchestrator**: if
  *non injustus* is held to be a misnaming of form (531D), the bracket comes out and the crux stands.
- **Pending patches** (§2): P172 547C *continge at* → *contingebat* (E11, broken *b* in both first-printing copies); P173 548B lemma
  *auae* → *duae* (E11, broken italic *d* in both first-printing copies, w2 *duae*); P174 549A table *jutus* → *justus*
  (digitization).
- **544C (0054 ⟦s31⟧) *sed duae affirmationes universales privatoria et indefinita non sequuntur*:** = plate p277 (ours). *indefinita*
  for *infinita* (the same sentence names the pair *privatoriam atque infinitam* twice): the 534B class (stint 17), both prefixed, no
  reversal; rendered "privative and indefinite", crux only.
- **546A (0054 ⟦s51⟧) *et sic haec similitudo ad infinitas angulares*:** = plate p278. *infinitas* for the indefinite angulars (the
  comparison is with the indefinites, ⟦s52⟧ *illic negationes … indefinitae*): the 521C/0053 ⟦s3⟧ class; verbless as printed; rendered
  "and so this likeness to the infinite angulars", crux only.
- **0054 ⟦s45⟧ *sicut in his quae indefinitae erant, et affirmationes affirmationibus … poterant consentire*:** *sicut* sets a
  contrast as a comparison (the definite affirmations "by no reason" consent, "as" the indefinite could). No negative reversed; rendered
  "as in those which were indefinite, … could consent", crux only. **For the blind read.**
- **0054 ⟦s49⟧ *affirmationes affirmationibus angulares veras esse aliquando nulla ratione contingit*:** *aliquando* with *nulla
  ratione*: "it is by no reason possible at some time", the negative carried where it stands (the sense: never).
- **Anacolutha and verbless members, rendered as printed, no verb supplied:** 0054 ⟦s7⟧ (the first member has no *angularis est*;
  the sentence runs on into *angulares sunt igitur*); ⟦s16⟧ and ⟦s27⟧ (*quoniam enim* / *Etenim quoniam* clauses with no main
  clause); ⟦s28⟧–⟦s29⟧ (a printed stop after *omnis est homo injustus* leaves ⟦s29⟧'s accusative *Simplicem particularem negationem*
  with no verb of its own: = plate p277); ⟦s51⟧ end; ⟦s54⟧ (*Et ea … et ea …*); ⟦s65⟧–⟦s66⟧ (governed by ⟦s64⟧ *proponet*); 0055
  ⟦p3⟧⟦s7⟧ (*Hae enim … contingebat*: nominative with an impersonal verb); ⟦p5⟧⟦s3⟧ (*Et quoniam …* with no main clause).
- **0055 ⟦p3⟧⟦s6⟧ *contrariae erit opposita ei quae proponit*** and **⟦s19⟧ *Est enim ei contradictoriae opposita*:** = plate p279.
  *contrariae*/*contradictoriae* read as datives agreeing with *ei*, as stint 11 read 483A *uni negationi … contradictoriae*: "will be
  opposed to that contrary one which puts forward", "For it is opposed to it, a contradictory one". Crux only (476D/483A class).
- **0055 ⟦p8⟧⟦s2⟧ *quae infinitum habent subjectum aut praedicatum, vel finitum vel infinitum*** (the sense: an infinite subject,
  and a predicate either finite or infinite; *aut* for *et*) and ***quae sive finito praedicato sive infinito ex finito, tamen
  subjecto consisterent*** (the comma after *ex finito* parts *finito* from *subjecto*): = plate p280; construes after a fashion;
  rendered as printed, crux only.
- **0055 ⟦p3⟧⟦s17⟧ *coeperis*:** here the true *coepi* ("if thou hast begun from the particular infinite negation"), the object *a …
  negatione* fixing it; not the *ceperit* class (C14 ruling at 430B).
- **The *ut est* formula (0055 ⟦p5⟧⟦s4⟧, ⟦p8⟧⟦s5⟧–⟦s7⟧):** where a complete proposition with its own *est* follows, "as is, …" (478D
  precedent); where none does, *est* is the proposition's verb in house order (⟦p8⟧⟦s5⟧ *ut est, homo justus, non est homo justus*
  "as, man is just, man is not just", the printed comma kept after "as"; ⟦s6⟧ *ut est non homo justus* "as not-man is just").
  ⟦p5⟧⟦s6⟧ *ut est justus … ut est non justus* (predicates alone): "as is just … as is not-just".
- **Worn marks and sorts (crux only, no patch):** 541C *asp ciat*, *ju tus* (ours, TEI right); 544D ours *hec* (worn), w3 p278 *hoc* =
  TEI; 546B *dicit. non* a worn point with lower case after, TEI comma (worn-mark rule); 547A *si mo strat* (ours and w3 a dropped
  *n*; w2 *monstrat* = TEI: E11, TEI already right); 549D lemma *neaationem* (worn *g*, ours), TEI *negationem*; 549C *oppo itio*
  (worn *s*), TEI *oppositio*.
- **Terms (used here; §0 or earlier stints unless marked new):** *angularis* "angular" (§0), *angulares* "the angulars"; *secundum
  diametrum* "according to the diameter" (new; the diagonal of the description, kin to *angularis*); *definitus / diffinitus*
  "definite" (both spellings one English; *definitae* "the definite"), *indefinitus* "indefinite"; *universalitas; particularitas*
  "universality; particularity" (stint 15); *participes* "partakers" (new); *rationalitas* "rationality"; *irrationalis* "irrational";
  *non rationalis* "not-rational"; *naturalis / impossibilis / possibilis* (of terms) "natural / impossible / possible"; *distantia*
  "distance" (new; kept apart from *differentia* "difference", which 0055 ⟦s20⟧ also uses); *similitudo* "likeness"; *consentire*
  "to consent"; *convenire* "to agree" (new as verb; *convenientia* "agreement", 514C); *speculari* "to consider" (7771);
  *perspicere* "to examine" (7771); *respicere* "to look back"; *aspicere* "to look at"; *descriptio* "description"; *varietas*
  "variety" (7771); *enumerare* "to enumerate"; *agnoscere* "to recognize", *cognoscere* "to know" (kept apart); *expositio; exponere*
  "exposition; to expound"; *ordinem turbare* "to disturb the order"; *intellectus* "understanding" (⟦s62⟧ *Plenus … intellectus*);
  *apponere* "to add" (the 549D lemma; see §0); *nec non* "and also" (0055 ⟦p8⟧⟦s4⟧, the affirming idiom); *nulla ratione* "by no
  reason" (house, 0043–0048); *nulla rerum ratione* "by no reason of things".
- **Running lists:** *placitum*: none (list closed at 39). *animus*: none; no *anima*, no *mens* (§0). ***omnino* / *non omnino*
  sites** (by sense, each logged): 545C–D 0054 ⟦s48⟧ *negationibus autem affirmationes non omnino consentiunt* "affirmations do not
  altogether consent to negations" (not in every case: the negations follow, the affirmations do not); 547D 0055 ⟦p3⟧⟦s16⟧ *sed non,
  inquit, omnino* "but not, he says, altogether" (true at times, not always); 547D ⟦s19⟧ *non omnino veram necesse est esse* "it is
  not altogether necessary that that be true" (as stint 17's ⟦s50⟧). Lemma differences for 548B and 549C–D, and the commentary's
  quotations of the 540A and 548B lemmata, logged (§0).
- **Anchors:** every column anchor reproduced in order (script check): 0054 [0541B]–[0541D] [0542B]–[0542D] [0543A]–[0543D]
  [0544A]–[0544D] [0545A]–[0545D] [0546A]–[0546D] [0547A] [0548A]; 0055 [0547] [0547A]–[0547D] [0548A]–[0548D] [0549A]–[0549C]; 0056
  [0549D]. Two moved by a word or two for English order, order kept: 0054 ⟦s14⟧ "affirmation [0542D]" (Latin *affirmationem [0542D]
  universalem*), ⟦s42⟧ "themselves [0545B]" (Latin *consentire [0545B] non possunt*); 0055 ⟦p5⟧⟦s6⟧ "not-man [0549A]" (Latin *non
  [0549A] homo*, the hyphened infinite name kept whole). [0544A] stands inside 0054 ⟦s26⟧ as the chunk sets it (a printed stop before
  *Quare*, kept). ⟦p⟧/⟦s⟧ markers identical to the Latin in all three chunks; frontmatter copied verbatim. Bands on the plate
  positional, all printed.
- **Negations:** every printed negative in 0054–0056 carried (script count sentence by sentence against the Latin; the differences
  are *non possunt / non posse* rendered "cannot" (0054 ⟦s37⟧, ⟦s41⟧–⟦s44⟧, ⟦s46⟧, ⟦s50⟧, ⟦s60⟧), ⟦s51⟧ *non possunt* "cannot",
  0055 ⟦p8⟧⟦s4⟧ *nec non* "and also", and the two `[cj:]` glosses). *nihil prohibet* "nothing prevents" (⟦s34⟧–⟦s36⟧); *nulla
  ratione* (⟦s45⟧, ⟦s49⟧); *sicut nec … quoque* (⟦s22⟧, ⟦s29⟧) "as neither … either"; *neque … nec* ⟦s38⟧; 0055 ⟦s11⟧–⟦s12⟧ *non
  consentit*; ⟦s19⟧ *non necesse* ×2, *non recta expositione* "by an exposition not right"; lemma *non sunt*, ⟦p8⟧⟦s5⟧ *non erunt*;
  0056 lemma every *non*. None added, none dropped.
- **New markers:** two `[cj:]`, both polarity, both in 0055: 549A table row 2 cell 1 (⟦p7⟧⟦s1⟧) and 549A *non injustus* (⟦p8⟧⟦s1⟧).
  No `[sic:]`, no `[d:]`.
- **For the blind read:** 0054 ⟦s7⟧, ⟦s16⟧, ⟦s27⟧, ⟦s29⟧ anacolutha; ⟦s31⟧ *indefinita*; ⟦s45⟧ *sicut*; ⟦s48⟧ *non omnino*; ⟦s49⟧
  *aliquando nulla ratione*; ⟦s51⟧ *infinitas*; ⟦s23⟧ *nec in his consentit* (subject the truth of the affirmations); 0055 ⟦p3⟧⟦s6⟧,
  ⟦s19⟧ *contrariae / contradictoriae*; ⟦s7⟧ *Hae … contingebat*; ⟦s16⟧, ⟦s19⟧ *non omnino*; ⟦s20⟧ *ei … consentiet*; ⟦p7⟧⟦s1⟧ and
  ⟦p8⟧⟦s1⟧ cj; ⟦p8⟧⟦s2⟧ *aut* and the comma; 0056 lemma *apponi* (7771 *opponi*).
- **Owed to stint 19:** p280 right column (col. 550, 550A–D: chunk 0057 from *tertium adjacens praedicatum est*), collated with
  0057; p280's foot strip read here full width (no notes) and recorded in the p280 entry, which covers col. 549 only. 0057's first line
  (549D *Sunt quaedam propositiones in quibus est quidem*) was collated here (= TEI). The 553–556 table (pp. 282–283) and missing bands
  553D/554D remain stint 19's.

## Stint 19 (chunks 0057–0058; 549D–556B + the 553–556 table; 2,631 Latin words)

Stint 19 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips; the table and the 553C
*perspi-|tiamus* line at 600 dpi), first printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p281, p282, p283, p284 opened) and
second printing w2 (`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p276, p277, p278, p279 opened) at every site in question, every
foot strip read full width: **p280 right column (550A–D, the debt from stint 18), p281 (551/552), p282 (553/554 with table rows
1–20), p283 (table rows 21–24, 555A–D, 556A–B to *nihil prohibet inveniri*)**. Corners read on each (ours 549/550 … 555/556).
**Foot notes: none, any layer, pp. 280–283** (checked zero; p282's foot carries only the signature *PATROL. LXIV.* and *18*). Text =
TEI except P175 (the table) and P176 (§2). Plate reads in `data/briefs/7770-PLATE-READS-S.json`.

- **THE 553–556 TABLE (owed since stint 1): P175, full write-up `data/briefs/7770-TABLE-553-556.md`.** Syrianus's enumeration as
  Migne prints it: two columns (affirmations *Est …* | negations *Non est …*), no heads, every cell with its stop, **24 rows in 6
  blocks of 4** (bare · *omnis* · *quidam* · *Socrates*): *est* alone with finite subject; *justus* with infinite subject; *est*
  alone with infinite subject; *non justus* with finite subject; *justus* with finite subject; *non justus* with infinite subject
  (= the six affirmations of 554A–B, ×4 = 24, + negations = the 48 of ⟦s50⟧). Rows 1–20 full width at the foot of p282 under
  553C/554C; rows 21–24 at the head of p283 (col. 555). Ours, w3 and w2 identical cell for cell. **Polarity: every right cell is
  *Non* + its left cell, every block's *non* as its type requires: the plate has no wrong cell, no `[cj:]`.** TEI: left column lost
  for rows 1–20; row 14 drops *non* (*Non est justus omnis homo.* for *Non est non justus omnis homo.*); rows 21–24 carry block 1's
  left cells (*Est homo.* … *Est Socrates.*) against block 6's negations; [0553] set at row 21 after [0555]. **Mapping 1:1 onto the
  existing stamps** (rows 1–20 → ⟦p1⟧–⟦p20⟧, anchor-only ⟦p21⟧ [0555] kept, rows 21–24 → ⟦p22⟧–⟦p25⟧): a stamp-preserving fold,
  cells added with ` | `, plus **[0553] moved from ⟦p22⟧ to ⟦p1⟧** (548A→[0547] precedent). Ready-to-apply block in the brief file;
  NOT applied to `src/latin/7770/0058.md` (orchestrator folds). **The English 0058 is written to the restored block** (one ⟦pN⟧ ⟦s1⟧
  per row, cells ` | `, bullets kept as the chunk sets them). House renderings: *Est homo.* "Man is.", *Non est omnis homo.* "Every
  man is not." (negation on the verb, as *omnis homo non currit* "every man does not run"), *non Socrates* "not-Socrates".
- **Missing bands 553D/554D (ruling: crux only):** p282 prints A, B, C between the columns and **no D on cols 553/554**: the
  full-width table occupies the lower quarter where D would stand (w3 p283, w2 p278 the same). p283 prints A–D.
- **`[cj:]` 551A (0057 ⟦s12⟧, polarity, dropped negative the argument requires):** Plato's syllogism *Sensus … non contingit
  rationem substantiae, quod non contingit rationem substantiae, ipsius veritatis notionem contingit. Sensus igitur veritatis
  notionem non contingit.* The minor premise prints no *non* on ours p281, w3 p282 and w2 p277 alike (Migne's). Boethius's whole
  point is that the syllogism is *ex duabus negativis* (⟦s11⟧) / *ex omnibus negativis* (⟦s14⟧), and the conclusion's *non contingit*
  follows only from a negative minor; as printed the premises yield the opposite of the conclusion. English "attains the notion of
  truth itself [cj: *ipsius veritatis notionem contingit*; read *ipsius veritatis notionem non contingit*, "does not attain the
  notion of truth itself"]". No patch.
- **`[cj:]` 554A–B (0057 ⟦s48⟧, polarity, an *in-* lost; the 522A/536D class):** *aut cum utraque finita sunt, ut est, justus homo,
  aut cum utraque finita sunt, ut est, non justus non homo.* The second member is the both-infinite proposition (its own example;
  the table's block 6; 0055 ⟦p8⟧⟦s7⟧ *ex utrisque infinitis*), named with the first member's *finita*: plate p282 (ours, w3 p283,
  w2 p278 all *finita* twice). Bracket on the second (the first is right). English "or when both are finite [cj: *utraque finita
  sunt*; read *utraque infinita sunt*, "both are infinite"], as, not-man is not-just". No patch.
- **Pending patches** (§2): **P175** the table (one patch, stamp-preserving, anchor move named); **P176** 550D *sine dub o* →
  *dubio* (E11, worn *i* in both first-printing copies; w2 *dubio*).
- **551A–B (0057 ⟦s14⟧) *aiunt infinitum verbum quod est non contingit pro principio infinito profuisse, id est non contingens
  est*:** = plate (ours, w3 p282). *principio* where ⟦s15⟧ restates the same doctrine as *pro participio esse positum*, and the
  gloss *id est non contingens est* is a participle; *profuisse* "served" where *posuisse/positum* is the sense. Both words construe
  ("served for an infinite principle"); the gloss keeps the sense intact: a misnaming of form (531D class), crux only, rendered as
  printed. **For the blind read.**
- **552A (0057 ⟦s22⟧) *mediam ponens determinationem, quae est omnis, intercurrit quod est praedicatio, et subjectum quod est
  homo*:** *intercurrit* fused on all three copies (ours p281, w3 p282, w2 p277). The sense wanted is *inter currit … et subjectum*
  ("between *currit*, which is the predication, and the subject"); as printed the relative clause has a verb of its own, *intercurrit*
  "runs between", whose objects are *quod est praedicatio* and *subjectum*. It construes (barely), so crux only (not the 529B *quod
  liber* class, which did not construe); rendered as printed, "which is "every", runs between that which is the predication, and the
  subject which is "man"". **Question for the orchestrator:** if this is held not to construe, it becomes `[cj: *intercurrit*; read
  *inter currit*, "between "runs""]` (529B).
- **550D (0057 ⟦s9⟧) *in quibuscunque infinitum verbo praedicatur*:** = plate (ours, w3, w2 *verbo*); "in whatever ones the infinite
  is predicated with the verb" (*verbum* would be smoother); construes, crux only.
- **553C (0057 ⟦s44⟧) *perspitiamus*:** ours *perspi-|[t]iamus* (first letter worn), w3 the same, w2 p278 *tiamus* clearly *t*;
  *ti*/*ci* before a vowel is an attested spelling (Pattern 9, the *coeperit/ceperit* ruling): no marker, no patch; "let us examine".
- **552C (0057 ⟦s28⟧) *quod omnis determinatio in terminorum numero non ascribitur*:** read as "the determination "every"" (⟦s29⟧
  *determinatio omnis*), not "every determination … is not", which would move the negative's scope; *sed significat quidem
  universale, quod est homo universaliter*: as printed ("it signifies indeed the universal, which is man, universally"), the lemma's
  *sed quoniam universaliter* paraphrased. Crux only.
- **Anacolutha and odd members, rendered as printed:** 0057 ⟦s30⟧ (*sed ne forte quis dubitet, ut … dicat*: no main clause); ⟦s37⟧–⟦s38⟧
  (*quod cum in affirmatione fuerit infinitum.* ends ⟦s37⟧ at a printed stop; ⟦s38⟧ *sicut enim … ut dicamus …* has no *ita* until
  ⟦s39⟧ *Ita quoque*); ⟦s40⟧ *praeter universalitatis determinationem determinatae* ("determinate apart from the determination of
  universality"); ⟦s52⟧ (*eas quae sunt, quadraginta octo propositiones … subter ascripsimus*: object resumed); 0058 ⟦p26⟧⟦s2⟧ (*Simul
  etiam, quoniam male doctus … confundebat*: no main clause); 0058 ⟦p28⟧⟦s10⟧ (*Sed quoniam his oppositae erunt …*: no main clause).
- **0057 ⟦s49⟧ *Magis autem plures his non erunt oppositiones*:** "But there will not be more oppositions than these" (*magis*
  redundant with *plures*; stint 18's rendering of the same phrase in 0055 ⟦p8⟧⟦s5⟧ kept).
- **Word order of the lemma's examples (0057 ⟦s19⟧–⟦s28⟧):** *currit omnis homo* "runs every man" etc., in the Latin order, because
  the commentary argues from it (the determination "in the middle"; where *non* stands); logged with the lemma differences (§0).
- **Literal *colligere* (glossary "to infer", ruled; literal gathering gets a crux):** 0057 ⟦s46⟧ *colligitur mihi numerus
  affirmationum … colligitur etiam negationum* "the number … is gathered for me" (a count); 0058 ⟦p26⟧⟦s1⟧ *Syriano calculis
  colligente* "Syrianus gathering them by reckonings". 0057 ⟦s11⟧ *colligerent* is the logical sense: "inferred".
- **Names:** *Alexander Aphrodiseus* → "Alexander of Aphrodisias" (established form); *Syrianus … cui Philoxeno cognomen* "whose
  surname … Philoxenus" (0003, 0015 precedent); *Plato*; *Socrates*, *non Socrates* "not-Socrates".
- **Terms (§0 or earlier stints unless marked new):** *tertium adjacens* "third adjacent"; *solvere in participium atque verbum*
  "to resolve into a participle and a verb" (new); *prolatio* "proffering"; *sonus* "sound"; *potestate* "in power" (*potestas*
  "power", ruled); *participium* "participle"; *currens est* "is running", *non currens* "not-running"; *praedicamentum* "predicament"
  (⟦s10⟧, C13 ruling); *ratio substantiae* "the account of substance", *notio veritatis* "the notion of truth" (new); *interrogare
  syllogismum* "to ask a syllogism" (new); *categoricus* "categorical"; *praedicativus* "predicative"; *qualitas* "quality";
  *quaternarius / binarius / ternarius numerus* "the quaternary / binary / ternary number" (new); *multiplicare* "to multiply";
  *ducere per / in* "to lead through / into" (new); *numerositas* "multitude" (new); *inesse* "to be in"; *speculatio*
  "consideration"; *disputatio* "disputation"; *perpendere* "to weigh" (new); *calculus* "reckoning" (new); *nominatim* "by name"
  (new); *dispositio; disponere* "disposition; to set out / dispose"; *subcontrarius* "subcontrary"; *aureum / ferreum saeculum*
  "the golden / iron age" (new); *nihil prohibet* "nothing prevents"; *nulla rerum ratione* "by no reason of things".
- **Running lists:** *placitum*: none (closed). *animus*: none; no *anima*, no *mens* (only *animal* ×10, 0058). ***omnino* / *non
  omnino***: none in 0057–0058. Lemma differences: 555A lemma vs 7771 (*verae*/*vere*, word order) and Boethius's quotations of the
  549C–D lemma logged in §0.
- **Anchors:** every column anchor reproduced in order (verify): 0057 [0550A]–[0550D] [0551A]–[0551D] [0552A]–[0552D]
  [0553A]–[0553C] [0554A]–[0554C]; 0058 (restored order) [0553] [0555] [0555A]–[0555D] [0556A] [0556B]. Moved by a word for English
  order, order kept: 0057 ⟦s10⟧ "every man is running [0551A]" (Latin *currens [0551A] est*), ⟦s31⟧ "opposed as a contradictory
  [0552D]" (Latin *contradictoriae [0552D] opposita*). ⟦p⟧/⟦s⟧ markers identical to the Latin in both chunks; frontmatter copied
  verbatim (0058's from the UNFOLDED Latin: if the fold changes `words`/`incipit`, copy them across).
- **Negations:** every printed negative carried (script count sentence by sentence against the Latin: 0057 all equal; 0058 prose all
  equal; 0058 table rows differ from the unfolded Latin only by the restored cells, and equal the plate). *non possunt* "cannot"
  (0058 ⟦s2⟧, ⟦s9⟧, ⟦s11⟧, ⟦s14⟧; 0057 ⟦s9⟧, ⟦s10⟧, ⟦s11⟧, ⟦s14⟧, ⟦s16⟧ *non posse*); *nunquam … neque … neque* "never … neither … nor"
  (7771's English shape, 0058 ⟦p27⟧, ⟦s2⟧, ⟦s7⟧); ⟦s12⟧ *nunquam quisquam poterit* "never will anyone be able"; *nihil prohibet*
  ⟦s3⟧, ⟦s14⟧; 0057 ⟦s9⟧ *non eodem modo*; ⟦s41⟧ *Nihil … nisi*; *ne quem* "lest … anyone" (0058 ⟦s3⟧).
- **New markers:** two `[cj:]`, both polarity, both in 0057: 551A Plato's minor premise (⟦s12⟧), 554B *utraque finita* (⟦s48⟧). No
  `[sic:]`, no `[d:]`. None in the table.
- **For the blind read:** 0057 ⟦s12⟧ and ⟦s48⟧ cj; ⟦s14⟧ *principio … profuisse*; ⟦s22⟧ *intercurrit*; ⟦s28⟧ *omnis determinatio*;
  ⟦s9⟧ *verbo*; ⟦s30⟧, ⟦s37⟧–⟦s38⟧, ⟦s40⟧, ⟦s52⟧ anacolutha; the Latin-order examples ⟦s19⟧–⟦s28⟧; 0058 table English ("Every man is
  not" for *Non est omnis homo*); ⟦p26⟧⟦s2⟧, ⟦p28⟧⟦s10⟧ anacolutha; ⟦p28⟧⟦s11⟧ *quaedam* "in certain cases".
- **Owed to stint 20:** p283 right column below 556B (the 556B lemma *Sequitur vero hanc quidem quae est, nullus homo est justus …*
  and 556C–D, chunk 0059); p283's foot strip read here (no notes) and recorded in the p283 entry, which covers 555–556B only.

## Stint 20 (chunks 0059–0062; 556B–566A; 4,063 Latin words)

Stint 20 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips; 557A *His ergo*, 558D, 564B
*monstrabunt* and the 563D lemma end at 600 dpi), first printing second copy w3 (`pl64-w3.pdf`, (column + 13)/2: p285, p286, p288
opened) and second printing w2 (`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p279–p284 rendered; p280, p281, p283 opened at
sites), every foot strip read full width: **p283 right column below 556B (the debt from stint 19), p284 (557/558), p285 (559/560),
p286 (561/562), p287 (563/564, with the head of Book V), p288 left column (565A–D) and right column to the end of the 566A table**.
Corners read on each (ours 555/556 … 565/566). **Foot notes: none, any layer, pp. 283–288** (checked zero). Text = TEI except P177
(§2). Plate reads in `data/briefs/7770-PLATE-READS-T.json`.

- **BOOK V opens at 564B/563C (0062).** Plate p287: the two columns close on 563B (left) and 564B (right) above a full-width rule;
  **LIBER QUINTUS.** centred full width, a short rule under it; then two columns again, numbered 563 and 564 a second time (the
  descent 564B → [0563] is plate order, as at Books II–IV). The prooemium (563C, *Maximam operis hujus emensi partem … rectam
  commentationis seriem conteximus.*) is ONE short roman paragraph with no head of its own, then the italic indented lemma *Transposita vero
  nomina et verba …* (563C–D), then the commentary (563D, 564C–D). Set as 0014/0046 set theirs: `## BOOK FIVE.`, the anchor-only
  ⟦p1⟧ ⟦s1⟧ [0563], the prooemium translated as printed with no commentary of ours (⟦p2⟧), the lemma in italic (⟦p3⟧). No section
  head printed, so none set (STANDING HEADS).
- **`[cj:]` 557B (0059 ⟦p5⟧⟦s7⟧, polarity; the 549A class, ruled):** *Si quis ergo ita proponat, aliquis homo non est non justus,
  quem dicit non esse non injustum, justum esse confirmat.* Plate *non injustum* on ours p284, w3 p285 and w2 p280 alike (Migne's).
  The argument is the double negative: "not not-just" = just (⟦s8⟧ *quoniam non justus non est, erit justus*). Boethius treats
  *injustus* as *justus*'s privative and, beside *non justus*, as equivalent to it for this purpose (0057–0058; 561C *privatoria*), so
  *non esse non injustum* = "not to be not-unjust" = **not just**, the reverse of the *justum esse confirmat* it is meant to
  establish. Bracket on *non injustum*. English "him whom he says not to be not unjust [cj: *non injustum*; read *non justum*,
  "not-just"], he confirms to be just." No patch.
- **`[sic:]` 560C (0060 ⟦p2⟧⟦s39⟧) *tamtum*:** *unam esse tamtum solam in singularibus oppositionem*. Non-word on ours p285, w3 p286
  and w2 p281 alike: no printing construes, so `[sic:]`, rendered "only [sic: *tamtum*]" (the sense of *tantum*, with *solam*
  "sole" kept: "one only sole opposition"). No patch (the TEI = plate).
- **Pending patch** (§2): **P177** 564B *mostrabunt* → *monstrabunt* (the plate's reading; digitization fault).
- **Worn marks (crux only, TEI kept):** 557A (0059 ⟦p5⟧⟦s1⟧) *His ergo*: ours tightly set with a hair space, w2 p280 a clear space,
  TEI right; 558D (0060 ⟦p2⟧⟦s6⟧–⟦s8⟧) worn line ends (*infinit[o]*, *mod[o]*), TEI right; 559A (⟦s12⟧) *dicit enim* followed by
  a worn mark on ours (w2 comma = TEI); 559D (⟦s28⟧) *sapiens est. ut respondentis*: a worn point with lower case after, TEI comma
  kept (the worn-mark rule); 562A (0061 ⟦p4⟧⟦s2⟧) *ei disponantur*: ours a worn *e*, TEI right; 563D lemma end *duae unius,*: a
  comma on ours (600 dpi), w2 p283 a stop: a paragraph cannot close on a comma (181D rule), TEI stop kept.
- **0059 ⟦p5⟧⟦s10⟧ *Sed haec non consentit ei quae dicit, quidam homo non justus est, non igitur haec consentit ei quae proponit,
  non omnis homo est non justus*:** (Latin *quidam homo non justus est*, 557C) = plate. Both *haec* must be *quidam homo justus est*
  for the step to run, and the inference (from non-consent with the contradictory to consent with its contradictory) is loose,
  but it construes and polarity is intact: crux only, rendered as printed. **For the blind read.**
- **0059 ⟦p5⟧⟦s5⟧ *nam si quod dicitur, non omnis, tantumdem est, tanquam si quis dicat, quidam non est*:** the *si* clause has no
  apodosis; rendered as printed ("for if what is said, "not every", is just as much as if anyone should say, "some … not"").
  Anacoluthon.
- **0060 ⟦p2⟧⟦s30⟧ *Illa namque est universalis affirmatio, haec vero particularis negatio, illa vero contraria*:** two *illa*
  with different referents (the question; the infinite universal affirmation, ⟦s31⟧–⟦s32⟧); = plate; rendered as printed ("but that
  one contrary"). ⟦s31⟧ *si non negatio* = "the negation "not"" (the particle named).
- **0060 ⟦p2⟧⟦s42⟧ *Haec ergo simplex oppositio sibi consentire non potest, nam et illa quae est universalis negatio perimit, et
  illa, quae est particularis negatio, definite partem*:** the object of *perimit* is understood (the affirmation); rendered "takes
  away … a part definitely". Construes; crux only.
  **CORRECTED by the fixer (blind read D):** the quotation above is not what the Latin twin carries. Twin 0060 ⟦p2⟧⟦s42⟧ (= TEI, no
  pending or folded patch at this site): *Simplex ergo haec oppositio sibi non potest consentire, illa enim tollit quae est universalis
  negatio, illa partem diffinite, quae est particularis negatio* (*Simplex* first, *non potest consentire*, *enim tollit*, no
  *perimit*, *diffinite*). The English renders the twin: "This simple opposition therefore cannot consent to itself, for that one
  which is the universal negation destroys, that one, which is the particular negation, a part definitely." Object of *tollit*
  understood (the affirmation). The fixer did not re-open the plate. Verdict on *Simplex* (reader D: read *Duplex*?) below, Fixer section.
- **0061 ⟦p2⟧⟦s5⟧ *secundum infinitum nomen verbum*:** no *vel* (plate p286 = TEI): asyndeton; "according to the infinite name,
  verb". Crux only.
- **0061 ⟦p2⟧⟦s6⟧ *non quod simplicia aliquid verum falsumve significent*:** a concessive correction, kept negative ("not that the
  simple signify something true or false"); the *licet … tamen* of the same sentence kept.
- **0061 ⟦p11⟧⟦s5⟧ *ut ea quae dicit, omnis est homo injustus, cum diversa sit*:**
  (Latin *omnis est homo injustus … nullus est homo justus*, *si affirmatio privatoria praecesserit*) *injustus* is the privative (*privatoria*, "privative affirmation"), distinct from the infinite *non justus*; English "unjust",
  not "not-just". ⟦s6⟧ *quod omnino sibi non consentiant* "that they do not consent to each other at all" (omnino site).
- **The 562B diagram (0061 ⟦p5⟧–⟦p10⟧):** type set at angles in col. 562, no rules: the two universal affirmations/negations at the
  corners, *Consentientes* down the verticals, *Contrariae* across the diagonals. TEI = plate in content; English one ⟦pN⟧ per
  printed element ("Consenting", "Contraries"), cells ` | ` as the chunk sets them. Not a figure to trace (labels only); logged.
- **The 563/564 list (0061 ⟦p12⟧–⟦p15⟧):** plate p287 prints two small 4-line tables, one at the foot of each column (left: *Est omnis
  non homo non justus. / Nullus non homo justus est. // Quidam non homo justus est. / Non est omnis non homo non justus.*; right the
  four with *justus*/*non justus* exchanged). The TEI pairs them row by row ACROSS the columns (each ⟦pN⟧ = the left and right
  entry of the same rank). Content and order of reading within each column identical; no patch. English in house order ("Every not-man is not-just." for *Est omnis non homo non justus.*; "No not-man is
  just." for *Nullus non homo justus est.*), negations counted cell by cell.
- **0062 ⟦p4⟧⟦s11⟧ *Haec enim particula quae negativa est, id est, non, multum valet*:** the particle "not" **has much force** (a
  polarity trap: *non* here is the cited particle, not a negation of *valet*). English "this particle which is negative, that is,
  "not", avails much". Likewise ⟦s16⟧ *idem non* "the same "not"", ⟦s19⟧ and ⟦s24⟧ *non particula* "the particle "not"".
- **Word order of the examples (0062):** *est albus homo* / *est homo albus*, *homo albus est* etc. rendered in the LATIN order
  ("is white man", "is man white", "man white is") because the argument is about transposition (7771's English "is white man, is
  man white"; 0057's precedent). ⟦s12⟧–⟦s24⟧ where the place of *non* is the point: Latin order kept ("man white is not", "man
  not-white is", "not every man white is", "man not every white is", "man just is not … man is not just … is not man just"). ⟦s15⟧
  *omnis homo non justus est* "every man not-just is" (the infinite predicate) beside ⟦s16⟧ *non omnis homo justus est* "not every man
  just is". The 565D and 566A lists in the same order.
- **Book V prooemium (0062 ⟦p2⟧):** *Maximam operis hujus emensi partem* "Having traversed the greatest part of this work" (the
  deponent participle with its object); *animosius* "more spiritedly" (adverb, not *animus*); *dialecticae doctrinam*
  "the doctrine of dialectic" (Latin *totius dialecticae doctrinam*); *commentationis seriem* "the series of the commentation" (§0 *commentatio*); *conteximus* "we weave
  together". No commentary of ours.
- **Quotations:** 564B–C (0062 ⟦s4⟧) Cicero, *In Cat.* 1.25, *Ad hanc te amentiam natura peperit, voluntas exercuit fortuna servavit*
  (no comma after *exercuit*, = plate), and the transposed version; rendered word-for-word in the printed order to keep the point
  ("To this madness thee nature bore, will trained fortune preserved"). 564C (⟦s6⟧) Virgil, *Aen.* 6.852, *Pacique imponere morem*
  and *et morem imponere paci* ("And upon peace to impose custom" / "and custom to impose upon peace"). Not identified in the text
  (Migne prints no locator); no `[f:]`.
- **Anacolutha, rendered as printed:** 0060 ⟦p2⟧⟦s5⟧ *Si quis enim interroget alium.* (a printed stop ends a bare protasis; ⟦s6⟧
  opens *Putasne …*); ⟦s9⟧ *Facientes …* (participial sentence, no main verb); 0061 ⟦p2⟧⟦s7⟧ *Sed quod quanquam … tamen … proponit* (*quod* without a governing clause: "But because, although …").
- **Terms (§0 or earlier stints unless marked new):** *contrajacens* "contrajacent"; *consentire / consentiens* "consent /
  consenting"; *consequentia* "consequence"; *privatorius* "privative"; *indefinitus* "indefinite"; *infinitus / finitus* "infinite /
  finite"; *dictio* "diction"; *determinatio* "determination"; *universalitas* "universality"; *particula negativa* "the negative
  particle"; *subaudire* "to understand beneath"; *praedicatio* "predication"; *significantia* "significance"; *commentatio*
  "commentation"; *conclusio* "conclusion", *responsio* "answer", *interrogatio* "question" (0060 ⟦s23⟧–⟦s28⟧); *transponere*
  "to transpose", *transferre* "to transfer", *permutare* "to exchange" (new for this sense); *compositio orationis* "the composition
  of speech" (new); *ornamentum* "ornament"; *mutatus ordo* "the changed order"; *quadrupes* "four-footed" (new); *Romanus* "Roman".
- **Running lists:** *placitum*: none (closed at 39). *animus*: 1 site, 564C 0062 ⟦p4⟧⟦s5⟧ *auribus animisque* "ears and minds"
  (§0); *animosius* not a site. No *anima*, no *mens* (grep). ***omnino***: 562D 0061 ⟦p11⟧⟦s6⟧ *quod omnino sibi non consentiant*
  "that they do not consent to each other at all"; no *non omnino*. **Greek: none** printed in 556B–566A (read at the plate).
  Lemma differences (556B, 558B, 560D, 561D, 563C) and Boethius's quotations logged in §0.
- **Anchors:** every column anchor reproduced in order (verify): 0059 [0556C] [0556D] [0557] [0557A]–[0557D] [0558A] [0558B]; 0060
  [0558C] [0558D] [0559A]–[0559D] [0560A]–[0560D]; 0061 [0561A]–[0561D] [0562A] [0562B] [0562C] [0562D] [0563A] [0563B] [0564A]
  [0564B] [0563] [0563B] [0564B]; 0062 [0563] [0563C] [0563D] [0564C] [0564D] [0565A]–[0565D] [0566A]. 0061 ⟦p11⟧⟦s8⟧ [0564A] stands
  inside *non [0564A] homo*, kept between the two English words "not-just not-man [0564A] is". ⟦p⟧/⟦s⟧ markers identical to the
  Latin in all four chunks (script check); frontmatter copied verbatim.
- **Negations:** every printed negative carried (script count sentence by sentence against the Latin: all equal, the only
  differences being *non posse / non possint / non potest* "cannot", 0060 ⟦s4⟧, ⟦s42⟧, 0061 ⟦s9⟧, 0062 ⟦s31⟧). Traps read against
  the argument: 0059 ⟦s7⟧ (the `[cj:]`); 0060 ⟦s14⟧ *non … ut … sed ut* (the denial is of "every", not of wisdom); ⟦s36⟧ *non …
  duplices … sed una tantum*; 0061 ⟦p1⟧⟦s2⟧ *non plus … sed etiam minus*, *si non aliquid addatur*; ⟦p2⟧⟦s6⟧ *non quod*; 0062
  ⟦s11⟧ (above), ⟦s29⟧ *quod si hoc falsum est, et non sint eaedem, sed a se diversae sunt*; ⟦s31⟧ *non sunt eaedem, sed diversae*.
- **New markers:** one `[cj:]` (557B *non injustum*, polarity), one `[sic:]` (560C *tamtum*). No `[d:]`.
- **For the blind read:** 0059 ⟦s7⟧ cj; ⟦s10⟧ *haec … haec*; 0060 ⟦s39⟧ sic; ⟦s30⟧ *illa … illa*; ⟦s42⟧; 0061 ⟦s5⟧ *injustus*
  "unjust"; ⟦p11⟧⟦s8⟧ anchor inside the phrase; the 563/564 list's pairing; 0062 ⟦s11⟧ "avails much"; the Latin-order examples
  ⟦s12⟧–⟦s31⟧; Cicero and Virgil word-for-word.
- **Owed to stint 21:** p288 right column below the 566A table (566B *His igitur ita discretis* through 566D, chunk 0063); p288's
  foot strip was read here (no notes) and the p288 entry covers 565A–566A only.

## Stint 21 (chunks 0063–0066; 566B–575B; 4,180 Latin words)

Stint 21 (C14, Opus, 2026-12-22). Pages collated word by word at the plate (300 dpi column strips; 600 dpi at the 567C/567D lemma
*sit*, 568B *de*, 569D *propositiones,*, 571D *utquid*, 573B *re | tenent*, 575A *dicuntur*), first printing second copy w3
(`pl64-w3.pdf`, (column + 13)/2: p289–p294 rendered; p290, p291, p294 opened at sites) and second printing w2
(`patrologiaecurs12unkngoog.pdf`, (column + 3)/2: p284–p289 rendered; p284–p288 opened at sites), every foot strip read full
width: **p288 right column below the 566A table (the debt from stint 20), p289 (567/568), p290 (569/570), p291 (571/572), p292
(573/574), p293 left column 575A–B (the lemma, to *animal et bipes.*)**. Corners read on each (ours 565/566 … 575/576). **Foot notes:
none, any layer, pp. 288–292** (checked zero; p293's foot strip goes with the rest of that page to stint 22). Text = TEI throughout
(no pending patch). Plate reads in `data/briefs/7770-PLATE-READS-U.json`.

- **HEAD *DE CONJUNCTIS ET DIVISIS ENUNTIATIONIBUS.* (STANDING HEADS):** printed at the plate, centred small capitals at the foot of
  col. 567 (p289), between Boethius's 567D sentence *… transpositis verbis et nominibus.* and the 567D lemma *At vero unum de pluribus*,
  exactly where the TEI sets it (end of 0063). Translated: `## ON CONJOINED AND DIVIDED ENUNCIATIONS.` No patch.
- **`[cj:]` 571D (0065 ⟦p2⟧⟦s18⟧, word division that does not construe; the 529B *quod liber* class, ruled):** *Qui vero sic
  interrogat, utquid est aliqua res, velit dicere respondentem, non est illa interrogatio dialectica.* Fused *utquid* on ours (600
  dpi, *interrogat,utquid* set tight) and w2 p287 alike. As one word (*utquid* = *ut quid*, "why") the clause has no construction with
  *velit dicere respondentem*; divided, *ut quid est aliqua res velit dicere respondentem* "so that he wishes the one answering to say
  what some thing is" is exactly the *quid est animal?* question of ⟦s17⟧ and the *Quae res est ergo anima?* of ⟦s21⟧ that the
  passage rules undialectical (and the lemma's *nec hoc ipsum quid est*). English "But he who asks thus, why [cj: *utquid*; read *ut
  quid*, "so that … what"] some thing is, he wishes the one answering to say, that question is not dialectical." No patch.
  **Question for the orchestrator:** *utquid* is an attested (Vulgate) spelling of interrogative *ut quid* "why"; if that is held to
  construe, this falls to crux only (the 552A *intercurrit* class).
- **566D (0063 ⟦p1⟧⟦s9⟧) *Duae igitur negationes non est albus homo, et non est albus homo*:** the same example printed twice (ours
  p288, w2 p284 alike; TEI = plate) where the two negations must be *non est albus homo* and *non est homo albus* (the clause that
  follows names them so). Under the thesis being proved the two have the same truth conditions, so nothing is reversed; a repeated
  example, not a dittography of running text: crux only, rendered as printed. **For the blind read** (if held a member given the
  wrong proposition, it becomes `[cj:]` on the second).
- **567B (0063 ⟦p1⟧⟦s21⟧) *erit negatio vel ea quae est, non est albus homo, vel quaecunque alia*:** Boethius's paraphrase names *non
  est albus homo* as the first candidate where the lemma (0062 ⟦p3⟧) has *non est non homo albus, vel … non est homo albus*; the
  general *vel quaecunque alia, … quam hic quoque posuit* then covers the lemma's candidates and ⟦s22⟧ names both correctly. A
  generalising restatement, not a misnaming of the lemma's defining term: crux only (C13 268C limit). **For the blind read.**
- **566B–C (0063 ⟦p1⟧⟦s6⟧) *ut magis secundum quantitatem non sint sibi oppositae potius quam secundum qualitatem*:** read with the
  negative on *sint oppositae* (indefinites failing to divide true and false is a matter of quantity, not of the negation's form);
  *magis … potius quam* doubled comparative kept ("rather … more than"). Polarity checked against the example that follows. ⟦s5⟧
  *si verum est esse album hominem, falsum est non esse hominem album*: infinitive phrases in the Latin order ("for white man to be …
  for man white not to be").
- **568B (0064 ⟦p2⟧⟦s6⟧) *nam de° animali*:** a raised round mark after *de* on ours p289 and w3 p290 (none on w2 p285); no note at
  the foot of p289 (read full width). A stray mark of the first printing, not a key: no marker. Likewise 568C (⟦s12⟧) *calvus .est*
  stray point (ours), and w3 p294's mark after 575A *musicum* (absent on ours). Crux only.
- **569D/570A (0064 ⟦p2⟧⟦s35⟧) *multae sunt propositiones, Nec differt*:** the first printing (ours at 600 dpi, w3 p291) sets a clear
  comma at the column foot and a capital *Nec* at the head of col. 570; w2 p286 a stop (= TEI). The comma followed by a capital is the
  converse of the worn-mark case; TEI stop kept (181D/239D rule: the construing printing), English a stop. Crux only.
  **Question for the orchestrator** if a ruling on the converse case (clear comma + capital) is wanted.
- **573B (0066 ⟦p2⟧⟦s2⟧) *veritatem in praedicatione non re | tenent*:** a line end with no hyphen (600 dpi: the line above ends
  *con-* hyphenated, this one *re* bare). *retenent* is not a word (*retinent*); *re tenent* construes (*re* "in reality"), so the
  printed division stands (tier ruling 2026-12-04 joins only where the one word alone construes): "they do not in reality hold truth
  in predication". The *retinent* reading (a lost hyphen and *e*/*i*) is noted for the blind read; crux only.
- **575A (0066 ⟦p3⟧⟦s3⟧) *dicuntur, vel*:** ours a blot after *dicuntur*; w3 p294 a clean comma (= TEI). Worn/blotted mark, crux only.
- **0064 ⟦p2⟧⟦s40⟧ *quoniam nec si … unum aliquid praedicetur, … non fit una affirmatio nec una negatio*:** *nec si … non fit*: the
  emphatic negative agreeing with the argument (the lemma's *Quare nec si … erit affirmatio una*), the 461A–B class: rendered "that,
  not even if …, … there does not come about one affirmation nor one negation", both negatives carried; crux only.
- **0064 ⟦p2⟧⟦s36⟧ *et de homine quidem, et bipede, et mansueto fit unum*:** *homine* where the gloss of *animal, bipes, mansuetum*
  wants *animali*; it construes ("from man indeed, and two-footed, and tame one comes about"): crux only, rendered as printed.
- **0066 ⟦p2⟧⟦s15⟧ *et de eodem praedicare animal bipes, a veritate non discrepat*:** after *hominem extra et album* the joined
  example expected is *homo albus*; the printed *animal bipes* repeats the first example. Construes; crux only.
- **0066 ⟦p2⟧⟦s3⟧ *a propria veritate non discrepat*:** "it does not differ from its own truth" (*discrepare* "to differ / depart",
  ⟦s15⟧ "does not depart from the truth"). ⟦s9⟧ *non tamen esse bonus* "yet not be good" (no supplement). ⟦s11⟧ Tiberius Gracchus: the
  orator-definition *vir bonus dicendi peritus* (Cato, not named): no `[f:]`, Migne prints no locator.
- **Iterated predications (0066 ⟦p2⟧⟦s22⟧–⟦s27⟧):** the strings *Socrates homo albus albus est*, *homo ambulans ambulans musicus musicus
  est*, *Socrates Socrates bipes bipes homo est*, *Socrates igitur homo bipes bipes bipes est* rendered word for word in the Latin order
  with *is* where the Latin sets *est* ("Socrates man white white is"), because the point is the pile-up; the plain two-term examples
  in house style ("Socrates is a bald man", "a dog is an animal").
- **Interrogative examples (0065):** *Socrates animal est?* "Socrates is an animal?" (the Latin's statement-form question kept);
  *aut ita, aut non* "either so, or not"; *dies est?* "it is day?"; *non* as an answer "not"; *ita est* "it is so".
- **Names:** *Porphyrius* "Porphyry"; *Tiberius Gracchus*; *Cicero* (*domum Ciceronis* "the house of Cicero"); *Socrates*.
- **Terms (§0 or earlier stints unless marked new):** *praedicamentum* "predicament" (0066 lemma and ⟦s13⟧, C13 ruling; 7771's English
  "category"); *extra* "apart" (7771's row; 7770's lemma prints it where 7771 has *separatim*); *sigillatim* and *singulatim* "one by
  one" (*singulatim* new, ⟦p2⟧⟦s1⟧ only, never set against *sigillatim*); *complexio* "complexion" (§0, 406C row; 7771's English
  "combinations"); *citharoedus* "lyre-player" (7771); *simus* "snub-nosed" (new); *calvus / calvitium* "bald / baldness" (new);
  *latrabilis* "barking" (new); *coelestis / marinus / terrenus* "heavenly / marine / terrestrial"; *mansuetus* "tame"; *intercapedo*
  "interruption" (new); *intervallum* "interval"; *requiescere* "to rest"; *simplicitas* "simplicity"; *cautela* "caution" (new);
  *caligo* "darkness" (new); *secta* "sect"; *interrogatio* "question", *interrogare* "to ask", *responsio* "answer", *respondere* "to
  answer", *petitio* "asking" (7771); *dialectice* "dialectically"; *imperite / captiose* "unskilfully / captiously" (new);
  *reprehendere; reprehensibilis* "to reprehend; reprehensible" (new); *optio* "option"; *copia* "opportunity"; *annuere / abnuere*
  "to assent / to refuse"; *expositio* "exposition"; *hypotheticus modus … indemonstrabilis* "hypothetical mode … indemonstrable";
  *substantialis* "substantial"; *loquacitas* "loquacity"; *praedicatio* "predication".
- **Literal *colligere* (glossary "to infer"; literal gathering logged):** 0064 ⟦p2⟧⟦s20⟧ *vel si plura sint in unum collecta* "if there
  are several gathered into one". *congregare* (⟦s13⟧ *congregatis* "gathered together", ⟦s42⟧ *congregare* "gather together") is
  not this term.
- **Running lists:** *placitum*: none (closed at 39). *animus*: none; *anima* ×5 "soul" (§0); no *mens*. ***omnino* (no *non omnino*):**
  0064 ⟦p2⟧⟦s24⟧ *ne quis omnino putaret* "lest anyone at all should think"; ⟦s27⟧ *nihil omnino intelligunt* "understand nothing at
  all"; ⟦s39⟧ *nulla omnino species fit* "no species at all comes about"; ⟦s41⟧ *omnino non fit una affirmatio* "there does not at all
  come about one affirmation". **Greek: none** printed in 566B–575B (read at the plate). Lemma differences (567C, 567D, 570C, 572D,
  575A) and Boethius's quotations logged in §0.
- **Anchors:** every column anchor reproduced in order (verify): 0063 [0566B] [0566C] [0566D] [0567A] [0567B] [0567C] [0567D]; 0064
  [0568A]–[0568D] [0569A]–[0569D] [0570A] [0570B] [0570C]; 0065 [0570D] [0571A]–[0571D] [0572A]–[0572D]; 0066 [0573A]–[0573D]
  [0574A]–[0574D] [0575A] [0575B]. Moved by a word for English order, order kept: 0063 ⟦s18⟧ "a negation [0567B] is one" (Latin
  *negatio [0567B] una*); 0065 ⟦s6⟧ "to which thou hast assented, [0571A] to the affirmation" (Latin *annueris [0571A] ignoratur*);
  0066 ⟦p1⟧⟦s1⟧ "predicated [0573A] apart" (Latin *extra [0573A] praedicantur*), ⟦p2⟧⟦s1⟧ "hold [0573B] a true predication", ⟦s5⟧
  "a true [0573C] predication". ⟦p⟧/⟦s⟧ markers identical to the Latin in all four chunks; frontmatter copied verbatim; the 0063 head
  set as the Latin sets it (after ⟦p3⟧).
- **Negations:** every printed negative carried (script count sentence by sentence against the Latin: all equal, the only differences
  being *non posse / non possit / nequit / non poterit* "cannot" and *ignoratur / nescitur* "it is not known"). Traps read against the
  argument: 0063 ⟦s6⟧ (above); ⟦s10⟧ *hae a se diversae non sunt*; ⟦p3⟧ the second hypothetical mode (*secundum non est, primum igitur non
  est*, the *non sunt eaedem … duae sunt negationes; sed hoc impossibile est. Non igitur diversae*); 0064 ⟦s7⟧ *neque si … neque si …
  una affirmatio vel negatio est* "neither if … nor if … is it one affirmation"; ⟦s40⟧ (above); 0065 ⟦s14⟧ *non debet adhiberi, etiamsi
  vere*; ⟦s21⟧ *neque terram, neque aquam animam esse consenserit* "has agreed that the soul is neither earth nor water"; 0066 ⟦s2⟧ *non
  re tenent*; ⟦s15⟧ *nec si conjuncta sunt … amittunt* "and do not, if they are joined, lose"; lemma ⟦p3⟧⟦s3⟧ *nec si … tamen erit …
  unum aliquid* "nor, if …, yet will … be some one thing".
- **New markers:** one `[cj:]` (571D *utquid*, word division). No `[sic:]`, no `[d:]`. No pending patch (P178 not used).
- **For the blind read:** 0065 ⟦s18⟧ cj; 0063 ⟦s9⟧ repeated example; ⟦s21⟧ *non est albus homo* candidate; ⟦s6⟧ *magis … non sint …
  potius quam*; 0064 ⟦s36⟧ *de homine*; ⟦s40⟧ *nec si … non fit*; ⟦s23⟧ *exempli gratia* placement; 0066 lemma ⟦s7⟧ one *albus*; lemma
  ⟦s3⟧ comma; ⟦p2⟧⟦s2⟧ *re tenent*; ⟦s15⟧ *animal bipes*; the Latin-order iterations ⟦s22⟧–⟦s27⟧.
- **Owed to stint 22:** p293 below 575B (575B *Quae superius comprehendit* on, 575C–D, col. 576, chunk 0067) and p293's foot strip;
  the p293 entry here covers 575A–B only.

## Stint 22 (chunks 0067–0070; 575B–584C; 4,153 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p293 (575B on; stint 21 read 575A–B) through p297 to 584C *hoc modo:*. Second witnesses opened at every site in question: w3 (first printing) p294–p298 and w2 (second printing) p289–p293. At 600 dpi: 576B *aliquid ;*, 576D lemma *inest,*, 582B *positam*, 582C *ponatur non,*, 584A *possibilium ;*. **No foot-of-page note on any page, 293–297, on any layer.** Record: `data/briefs/7770-PLATE-READS-V.json`.

- **Head (0069, 580A):** *DE ENUNTIATIONIBUS MODORUM POSSIBILIS, CONTINGENTIS, IMPOSSIBILIS, ET NECESSARII.* is printed in centred small capitals at the top of col. 580 (ours p295), exactly where the TEI sets it. Under the STANDING HEADS ruling it is translated: "## ON ENUNCIATIONS OF THE MODES OF THE POSSIBLE, OF THE CONTINGENT, OF THE IMPOSSIBLE, AND OF THE NECESSARY." The blank-line structure is the Latin's. There is no comma after MODORUM on the plate (7771's head has one), so the genitives are rendered as depending on *modorum*. No patch.
- **`[cj:]` 582B (0070 ⟦s32⟧)** *Atque ideo non a negatione perempta est res, quippe quam negatio **positam** invenit, sed tantum modum*. All three copies print *positam* (ours, w3 p297, w2 p292). As printed, the negation "found [the thing] posited". That contradicts ⟦s31⟧ (*nec in affirmatione quidem posita est res*), which is the reason given for the thing NOT being destroyed: a negation can destroy only what was posited. This is a dropped negative that the argument requires, and the class is polarity by effect. Form: `[cj: *positam*; read *non positam*, "not posited"]`. The English keeps the printed sense ("since the negation found it posited"). No patch (a `[cj:]` is not a TEI correction).
- **`[cj:]` 582C (0070 ⟦s36⟧)** *Sin vero ad modum ponatur non, praedicatum a subjecto dividitur.* This prints identically on ours (600 dpi), w3 p297 and w2 p292. As printed it says that when "not" is put at the mode, the predicate IS divided from the subject, which is the very thing ⟦s34⟧ says of the negative put at the VERB (*praedicatum a subjecto disjungitur*). ⟦s37⟧ goes straight on with *Sed a praedicatione potius disjungitur modus … non ambulationem a Socrate propositio ista disjungit*. The argument needs "the predicate is NOT divided". The fault is a comma shift: *ponatur, non praedicatum* reads the *non* as negating *dividitur*, while the printed comma makes *non* the particle being placed. This is polarity by effect, on the C12 1141D comma-reversal precedent. Form: `[cj: *ponatur non, praedicatum*; read *ponatur, non praedicatum*, "is posited, the predicate is not"]`, placed after "But if 'not' is posited at the mode,". The English keeps the printed sense. ⚑ The printed form also construes as naming the particle (*ponatur non* "'not' is placed"), and the English gives that reading ("not" in quotation marks). The conjecture moves the comma only.
- **P178 (pending, §2):** 576D–577A, 0068 ⟦p1⟧⟦s2⟧, the lemma: *inest. [0577A] Quod* → first printing *inest, [0577A] Quod*. The English follows the comma: "is in, [0577A] which a contradiction follows, it is not true". ⚑ Question for the orchestrator against the 569D ruling; see §2.
- **Cruces (no marker):**
  - 581D (0070 ⟦s23⟧) *sed quod eum **scit** ambulare possibile*: *scit* on ours, w3 and w2 alike. It construes ("but that he knows it possible for him to walk"); *sit* would be easier ("but that it be possible for him to walk"). This is a merely odd reading that construes, so it is rendered as printed: "but that he knows that it is possible for him to walk".
  - 581D (⟦s24⟧) *ut supra dictum est*: ours is blotted, w3 p297 reads *ut*, w2 p292 reads *et supra*. This is a press variant between printings, and the TEI *ut* = the first printing.
  - 581C (⟦s21⟧–⟦s22⟧): ⟦s21⟧ opens *In his autem quae cum modo sunt, modum neget* and then gives the simple example *Socrates ambulat … rem ipsam … neget*. ⟦s22⟧ repeats *In his autem quae cum modo sunt*. The first clause reads as if it belonged after the simple example; the text construes as printed, so it is rendered as printed (plate = TEI).
  - 582C (⟦s38⟧) *quid **in esse** diffinire*: printed as two words. Compare ⟦s46⟧ *inesse tantum significantia*. Rendered "what to be in".
  - 584A (⟦s67⟧) *possibilem autem esse non consequitur esse*: plate *possibilem* (the accusative where *possibile* is expected). Odd, but it construes. Rendered "but to be does not follow the possible to be".
  - 584B (⟦s72⟧) *ut nunc sol moveatur, [0584B] hoc etiam possibile est cum dico, possibile est nunc me sumere codicem, non necesse est*: there is no stop after the first *est* on any copy (= TEI). The English uses a comma and does not supply a stop.
  - 0067 ⟦s5⟧ *Socrates albus musicus est*, where the surrounding argument has the order *musicus albus* (⟦s4⟧, ⟦s6⟧): the word order is as printed (plate = TEI), and so is the English.
  - 0067 ⟦s6⟧ *neque tunc cum vere praedicabatur …, neque tunc fuit vera*: an emphatic resumptive *neque … neque* agreeing with the argument. Rendered "not even then … not even then was it".
  - 0067 ⟦s13⟧ *Nec si … et hoc verum sit, non tamen necesse est*: an emphatic negative that agrees with the argument (461A–B class). Rendered "Not even if … yet it is not necessary".
  - 0068 ⟦s9⟧ *ut ea quae dicit cadaver, hominem mortuum vere dicit*: the construction is odd and is rendered literally ("as, of that which he calls a corpse, he truly says a dead man").
  - 0068 ⟦s18⟧–⟦s19⟧: an anacoluthon split by a printed stop (plate = TEI). Rendered as two sentences, with the stop kept.
- **Worn marks and stray marks (worn-mark rule; TEI kept):** 575D and 576B *accideus* (worn n); 576B *aliquid ; quanquam* (comma plus a stray dot; w3 p294 a clean comma = TEI); 577A *nor ·erum* (= *non verum*) and *homo· mortuus*; 578C *aliqua˙*; 579D *dubitatum e t* (= *est*); 580D *a'bus*; 584A *possibilium ; unum* (comma plus a stray dot; w3 p298 a comma = TEI).
- **Lemma differences:** logged in §0 under "Stint 22". The 576D–577A lemma joins 7771's ⟦p2⟧ and ⟦p4⟧⟦s1⟧–⟦s2⟧ in a single paragraph. The 579A lemma has *praedicatur* (singular) and a comma before *in his aliquid*. The 580A lemma is one sentence, and its head has no comma after MODORUM.
- **Terms:**
  - *colligit* 579A (0069 ⟦s1⟧) *Ea quae supra dixit una ratione colligit*: here it means summing up, not inferring, and is rendered "gathers together in one account". It is logged against the "to infer" ruling as a non-inferential site.
  - *veraciter* "truthfully" at 0067 ⟦s1⟧ and 0068 ⟦s9⟧; *vere* "truly" throughout.
  - *subruitur* "is undermined" (⟦s24⟧, ⟦s25⟧); *perimit/perimat/perempta* "destroy(s)/destroyed"; *auferunt* "take away"; *tulisse* "to have done away with" (*tollere*); *tollit* "does away with" (⟦s30⟧); *disjungit/disjungitur* "disjoin(s)/is disjoined"; *dividitur* "is divided"; *subtractum* "subtracted".
  - *modus*: "mode" for the modal sense throughout 0070. "Manner" at 0069 ⟦s18⟧ (*an idem modus esset propositionum*) and in *quemadmodum* "how". Elsewhere *hoc modo* "in this mode", *duplici modo* "in a twofold mode", and *contradictionis modo* "in the mode of contradiction", kept literal with the house usage.
  - *circenses* "circus games"; *privatio* "privation"; *incontingens* "incontingent" (quoted as a word); *opinabile/scibile* "opinable/knowable"; *opinatio* "opining".
  - The verb *est* named as a word is rendered "is" in quotation marks (0068 ⟦p4⟧, 0069 ⟦s5⟧, ⟦s8⟧, ⟦s9⟧). The particle *non* named as a word is rendered "not" in quotation marks (0070 ⟦s36⟧).
  - *Analyticorum* "the *Analytics*" (italic title); *de Interpretatione* "*On Interpretation*".
  - No new glossary row.
- **Running lists:**
  - *placitum*: none.
  - *animus*: none. *anima*: none.
  - *mens*: one, 582D (0070 ⟦s38⟧) *Analyticorum mentem* "the mind of the *Analytics*" (also logged in §0).
  - *non omnino*: no collocation. *omnino* sites: 0067 ⟦s7⟧ *dicat omnino quomodolibet* "altogether in any way whatever"; 0070 ⟦s9⟧ *Omnino enim lapis homo non est* "For a stone is not a man at all"; ⟦s27⟧ *nullus omnino actus* "no act at all"; ⟦s54⟧ *omnino nec sic aliquid* "not even so … anything at all"; ⟦s62⟧ *non esset omnino* "it would not be at all".
  - Greek: none.
- **Anchors:** all 34 + 54 + 29 + 101 marker and anchor tokens in 0067–0070 (⟦p⟧, ⟦s⟧, [col] and head) are identical in sequence to the Latin; this was checked by script. [0578C] stands at the head of ⟦p4⟧⟦s1⟧ as in the Latin.
- **Negations:** every *non/nec/neque/nihil/nullus/minime/nunquam/nusquam* was read against the argument and counted per sentence by script against the English. The counts agree everywhere except: 0070 ⟦s32⟧ and ⟦s36⟧ (the extra "not" is inside the `[cj:]` bracket), and ⟦s56⟧ (*ne non sint* rendered "lest they not be"; the *ne* is counted by the script but carries no separate English "not"). Sites read closely:
  - 0067 ⟦s1⟧ *non posse unam praedicationem fieri veram*; ⟦s6⟧; ⟦s13⟧; ⟦s16⟧ *ut non possit … nec … faciant*; ⟦s18⟧ *neque … nec … non sunt enim*; ⟦s22⟧ *neque hac differentia*.
  - 0068 ⟦s9⟧ *ut in se non habeant contradictionem*; ⟦s11⟧–⟦s12⟧ *non animal*; ⟦s19⟧ *non potest separari*; ⟦s23⟧ *an certe non semper*; ⟦p3⟧ *semper non verum … non semper verum* (the order kept: "always not true" / "not always true"); ⟦p4⟧⟦s2⟧ the same pair restated.
  - 0069 ⟦s5⟧ *non praedicabuntur simpliciter vere*; ⟦s12⟧ *non opinabile … non quia per se est*; ⟦s15⟧.
  - 0070 ⟦s7⟧–⟦s11⟧ *homo non albus est* against *homo albus non est* (the position of *non* kept in each example); ⟦s14⟧; ⟦s16⟧–⟦s17⟧ *posse non ambulare*; ⟦s18⟧ *Socrates velociter non ambulat* against *Socrates non velociter ambulat*; ⟦s19⟧ *non est negatio*; ⟦s23⟧ *in quibus non fieri quidem aliquid dicitur, et actus ipsius non additur modus*; ⟦s25⟧ *non perimant*; ⟦s28⟧ *non permanet … nec tunc … non est*; ⟦s32⟧ (cj); ⟦s36⟧ (cj); ⟦s37⟧ *non ambulationem … sed velocitatem*; ⟦s42⟧ *contingens vero minime*; ⟦s44⟧–⟦s45⟧ *nulla vero privatio … nullus dixerit*; ⟦s53⟧–⟦s56⟧; ⟦s59⟧ *nunquam esse non possit* "can never not be"; ⟦s62⟧–⟦s64⟧; ⟦s65⟧ *neque esse neque possibile esse necessitas ulla consequitur*; ⟦s67⟧–⟦s68⟧; ⟦s70⟧–⟦s71⟧; ⟦s76⟧–⟦s81⟧.
- **New markers:** two `[cj:]` (582B *positam*, 582C *ponatur non, praedicatum*). No `[sic:]`, no `[d:]`. One pending patch (P178).
- **For the blind read:** 0070 ⟦s32⟧ and ⟦s36⟧ cj; 0068 ⟦p1⟧⟦s2⟧ (the P178 comma) and ⟦p3⟧ *semper non verum*; 0069 ⟦p1⟧ *in his aliquid* placement; 0070 ⟦s21⟧–⟦s22⟧ order; ⟦s23⟧ *scit*; ⟦s67⟧ *possibilem*; ⟦s72⟧ no stop; ⟦s79⟧–⟦s81⟧ (the consequences of the negatives).
- **Owed to stint 23:** p297 below 584C: the table (*Possibile esse. | Non possibile esse.* …, 584C–D) and *Repetendum igitur …*, chunk 0071, with p297's lower right column. The p297 entry here runs to 584C only; p297's foot strip has been read (no notes).

## Stint 23 (chunks 0071–0073; 584C–593C; 3,979 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p297 below 584C (the table and 584C–D; stint 22 read p297 to 584C) through p298–p301 and p302's left column to 593C *communicet.*. Second witnesses opened at every site in question: w3 (first printing) p299–p301 and w2 (second printing) p293–p297. At 600 dpi: 586C lemma *non esse non hominem* and *sed non,*; 591D lemma *impossibile est,*; 592D *at unum* and *essent. simul*. **No foot-of-page note on any page, 297–302, on any layer.** No Greek. Record: `data/briefs/7770-PLATE-READS-W.json`.

- **Table (0071 ⟦p1⟧–⟦p5⟧, 584C–D):** the plate (ours p297; w2 p293 the same) prints one table of four rows and two columns, centred in the right column below *Disponantur enim in ordinem omnes hoc modo:*: *Possibile esse. | Non possibile esse.* / *Contingens esse. | Non contingens esse.* / *Esse. | Non esse.* / *Necesse esse. | Non necesse esse.* Every cell = TEI, polarity included (each left cell affirmative, each right cell the same mode with *non* at the mode). English one paragraph per printed row, cells ` | ` (0051 setting): "Possible to be. | Not possible to be." etc. The band D stands level with row 2; the TEI's anchor-only ⟦p3⟧ [0584D] between rows 2 and 3 is kept as the Latin has it (band letters are positional guides: no patch).
- **`[cj:]` 590C (0072 ⟦s71⟧)** *et rursus ejus quae proponit, est albus homo, illa negatio est quae dicit, non est albus homo, non ea quae proponit, **est albus homo**, hoc ipsum autem quoniam ejus quae dicit, est homo albus, negatio est, quae dicit, non est albus homo, non ea quae proponit, est non albus homo, sic demonstrat.* All three copies print the second *est albus homo* without *non* (ours p300, w3 p301, w2 p296). As printed, the rejected candidate negation is the affirmation itself, which no one proposes as its own negation; the argument (the lemma 586C *sed non, esse non album hominem*, the restatement in the same sentence *non ea quae proponit, est non albus homo*, and ⟦s76⟧–⟦s83⟧) names the infinite affirmation *est non albus homo* as the rejected member. A member given a proposition with different truth conditions; dropped negative (polarity by effect, 533B class). Form: `[cj: *est albus homo*; read *est non albus homo*, "is not-white man"]`. The English keeps the printed words ("is white man").
- **`[sic:]` 590C (0072 ⟦s73⟧)** *si **affirmato** vera est, falsam esse negationem*: ours p300 *affirma-|to*, w3 p301 the same, w2 p296 *sit affirma-|to* (worse). *affirmato* does not construe (*vera* wants its noun; the restatement in the same sentence has *falsa affirmatio*). No printing construes, the plate read on all three copies: `[sic: *affirmato*]` after "the affirmation". (A hyphenation where *affirma-|tio* lost its *i* is the likeliest history; the type is Migne's in both settings.)
- **Pending patches P179–P183 (§2):** P179 586B *in bis*→*in his*; P180 586C lemma *sed non;*→*sed non,*; P181 590B *in quit*→*inquit*; P182 591D *pronuntiat*→*pronuntiant*; P183 592D *essent simul*→*essent, simul* (worn-mark rule). All digitization or worn-mark; the English follows the plate.
- **Cruces (no marker):**
  - 592A lemma (0073 ⟦p3⟧⟦s6⟧) *Si ergo illud **impossibile** est, hoc erit magis eligendum*: clear on ours p301 (600 dpi) and w2 p297. 7771's lemma (0025 ⟦p5⟧⟦s6⟧) has *impossibilius*, and Boethius's own commentary quotes it as *impossibilius* (0073 ⟦p4⟧⟦s12⟧ *Si ergo, inquit, illud impossibilius est*), argues from the comparative (⟦s15⟧–⟦s18⟧ *minus … impossibile*, *impossibilius*) and names the word (⟦s19⟧ *Non autem dixit ita impossibilius est, tanquam si alterum impossibile sit*). Not a polarity reversal and the positive construes, so under this run's limits it is a crux, rendered as printed: "If therefore that is impossible". ⚑ **Question for the orchestrator:** C13's blind-read ruling gave a `[cj:]` where Boethius's adjacent paraphrase is the witness to his own lemma (0018 *maximae*→*maxime*, "class-3 logic in reverse"). Here the commentary does more than paraphrase: it quotes the lemma and comments on the very word. If that precedent governs, the form would be `[cj: *impossibile*; read *impossibilius*, "more impossible"]` in 0073 ⟦p3⟧⟦s6⟧ (one bracket; English otherwise unchanged).
  - 586C lemma *non esse hominem, non esse non hominem* without 7771's comma after the second *non* (all three copies): construes in the contrastive sense; the English comma ("not, to be a not-man") is ours. See §0 Stint 23. Named for the blind read.
  - 585A (0071 ⟦p6⟧⟦s7⟧) *non **videbit** vere dici*: all three copies (= TEI). ⟦s8⟧ has *videbitur*. *videbit* construes with an indefinite subject ("one will not see it truly said"), so rendered so.
  - 585A (⟦s8⟧) *Quod enim non esse potest, non videbitur vere dici, quoniam illud non necesse est esse, sed potius, quoniam illud necesse est non esse*: plate = TEI. As printed, of "what is able not to be" it denies that it is "not necessary to be" and asserts "necessary not to be", which fits *non potest esse* ("what cannot be"; compare ⟦s14⟧, ⟦s20⟧) rather than *non esse potest*. The order of *non* is the subject matter here, but the passage (⟦s6⟧–⟦s8⟧) is compressed and the intended member is not certain, so no marker: rendered literally ("what is able not to be"), for the blind read.
  - 585A (⟦s10⟧) *nec rursus quod non est necesse, id non potest fieri*: rendered "nor again is it that what is not necessary, that cannot come about" (the *nec* negates the whole clause; the resumptive *id* kept).
  - 586D (0072 ⟦s2⟧) *nullo extrinsecus impediente **causam***: accusative as printed (all copies); rendered "with nothing from outside impeding the cause".
  - 587A (⟦s4⟧) *cum possibile atque contingens idem in significationibus**,** sit diversum esse in enuntiationibus videatur*: the comma precedes *sit* on the plate (= TEI), leaving *sit … videatur* doubled. Construes only if *sit* is taken with the *cum* clause; English "although the possible and the contingent are the same in significations, it seems to be different in enunciations".
  - 587B (⟦s17⟧) the Stoic division ends *Rursus non necessariarum aliae possibiles* with no second member (= plate): rendered as printed.
  - 587C (⟦s20⟧) *ex veritate in **falsitate*** (ablative; ⟦s21⟧ *in falsitatem*): as printed, "from truth into falsity".
  - 588A (⟦s28⟧) ***Plures** autem propositiones vel contingentes eas esse dicimus*: all three copies. A word that construes ("several"), though *Possibiles* would pair with *vel contingentes*; crux only, rendered "But we say that those are several propositions, or contingent ones". For the blind read.
  - 589A (⟦s41⟧–⟦s43⟧) *Non autem perfecte speculantibus idem semper videri debet subjectum, quod primo loco reperiri dicitur. Id enim praedicatur semper, quod secundo loco praedicatur. In quibusdam enim verum est.* (= plate). The *non* is read with *perfecte* ("to those who do not speculate perfectly"), the naive view that ⟦s43⟧ grants "in some" and ⟦s44⟧ corrects; taken with *debet*, ⟦s42⟧ would contradict it. Named for the blind read (polarity-adjacent).
  - 589D (⟦s56⟧) *Quare quaecunque propositiones quemlibet illum in se retineant modum.* a stop before *Dubitandum* (= plate): fragment kept as two sentences. *quin non ad id quod ponit esse* rendered "that the negation is justly applied not to that which posits to be".
  - 590C–D (⟦s74⟧, ⟦s76⟧) *quoniam lignum**,** hoc est**,** albus homo* (commas printed): *hoc* read as the demonstrative of *lignum* and *est* the copula ("that the wood, this one, is a white man"), as 591A ⟦s82⟧ prints it without commas (*quoniam lignum hoc est non albus homo*).
  - 591B (⟦s87⟧) *in **quantiscunque*** (lemma *quibuscunque*): first printing = TEI. ⚑ w2 p297 has a dittography here (*… eodem modo est Quod si hoc | modo et in caeteris eodem modo est. Quod si hoc | faciet …*) and lacks *in quantiscunque esse non additur, idem*: a second-printing fault, no bearing on the base text.
  - 591C (⟦s93⟧) a fragment ending at a stop (= plate), kept.
  - 591D (0073 ⟦p2⟧⟦s1⟧) *in iis quae … pronuntiant* (P182).
  - 592D (0073 ⟦p4⟧⟦s13⟧) ***at** unum et idem dicere*: clear *at* at 600 dpi (ours p301; w2 p297 the same), where the pairing with the following *aut non secundum esse* (and ⟦s10⟧ *aut idem ipsum … aut non*) wants *aut*. A word that construes, however strained ("but to say …"): crux only, rendered "but". For the blind read.
  - 0072 ⟦s19⟧ *Novit autem Aristoteles id possibile quod non necessarium esse potest* rendered "which can be not necessary" (the *non* with *necessarium*, not with *potest*).
  - 0072 ⟦s67⟧ and 0073 ⟦p4⟧⟦s9⟧: verbless fragments ending at printed stops, kept.
- **Worn and stray marks (TEI kept):** 584D *e\identius* (worn v), *cont'ngentia* (worn i); 586B *Theophrastus* and *procedamus* stray raised marks; 586C lemma *aut negatio. lignum* (low point, lower case after: worn comma, = TEI comma; 590C ⟦s72⟧ prints the comma); 592C *non ambulare; et* (comma with a stray mark, = TEI comma).
- **Lemma differences:** logged in §0 under "Stint 23" (586B–C, 591C–D, 592A–B; Boethius's quotations in 0072 and 0073).
- **Terms (glossary rows added):** *essentia* "essence" (585A, 0071 ⟦s8⟧, ⟦s13⟧, ⟦s21⟧; Boethius's noun for *esse* beside *possibilitas* "possibility", *contingentia* "contingency", *necessitas* "necessity"); *subsistentia* "subsistence", *subsistendi qualitas* "quality of subsisting" (587D–588A); *commentatio* "commentary" (589D ⟦s63⟧ *commentationis virtus* "the virtue of a commentary"); *ambulabilis / visibilis* "walkable / visible" (lemma, 7771's English); *complecti* (of propositions) "to be complexed", *complexio* "complexion" (house usage from 0067; 7771's English "combined"); *speculari* "to regard / to speculate" (⟦s36⟧ "we regard", ⟦s41⟧ "who speculate"); *interclusum* "shut off"; *conversio* "conversion"; *confinis* "borders on". Modal formulas as 0070: *possibile esse* "possible to be", *non possibile esse* "not possible to be", *possibile non esse* "possible not to be", *contingens esse* "contingent to be", *contingere esse* "to be contingent to be", *necesse esse* "necessary to be", *posse esse / non posse esse / posse non esse* "to be able to be / not to be able to be / to be able not to be"; *potest non* "is able not to" (never "cannot"); *possibile est* "it is possible" where it is a mode (⟦s29⟧, ⟦s34⟧) and "the possible is" where the mode is the subject (⟦s32⟧, ⟦s38⟧–⟦s39⟧, Boethius's own gloss *tanquam si diceremus possibilitas est*). Cited single words in quotation marks ("well", "is speaking", "every", "none", "not every", "to be" as the place of the negation); whole example propositions unquoted ("is white man", "is not white man", "is not-white man", the hyphen marking the infinite name as house). *intelligentia* "intelligence" (593C, ruled). *colligimus* 589A ⟦s44⟧ "we infer" (it concludes: ruled sense).
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - *animus*: 4 sites, all "mind" (589B ⟦s49⟧, 589C ⟦s51⟧, 589D ⟦s58⟧, ⟦s59⟧ *animi intentio*); logged in §0. *anima*: none. *mens*: none.
  - *non omnino*: 2 sites, both "not altogether": 584D 0071 ⟦s5⟧ *quod enim non est, non omnino interclusum est ut esse non possit* "what is not is not altogether shut off so that it cannot be"; 585B ⟦s11⟧ *quod non est necesse esse, non omnino interclusum est ut esse non possit* (same form). Sense: not completely precluded (not "not at all", which would assert the opposite strength). *omnino* elsewhere: 590D 0072 ⟦s79⟧ *Quod enim omnino non est homo* "what is not a man at all".
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0071–0073 (60, 116, 53 tokens) is identical in sequence to the Latin; checked by script.
- **Negations:** every *non/nec/neque/nihil/nullus/minime/nunquam/ne* counted per sentence by script against the English; the counts agree everywhere except 0071 ⟦p6⟧⟦s13⟧ (*neque … vel … nec* → "neither … nor … nor") and ⟦s32⟧ (*ne* → "lest"). Sites read closely against the argument and the tables: 0071 ⟦s4⟧–⟦s15⟧ (each consequence checked against the 584C table and the affirmative order: not to be follows not possible; not possible does not follow not to be or not necessary; not to be and not possible do not follow not necessary), ⟦s18⟧–⟦s29⟧ (Theophrastus's ordering: *non necesse esse* with the possible, *non possibile esse* with the necessary), the lemma's *non esse non hominem*; 0072 ⟦s6⟧–⟦s10⟧, ⟦s19⟧, ⟦s41⟧, ⟦s48⟧–⟦s59⟧ (*non si loquatur*, *quin non ad id*, *ut non intendere*), ⟦s61⟧ (*possibile non esse* vs *non possibile esse*, the placement kept), ⟦s70⟧–⟦s89⟧ (cj ⟦s71⟧); 0073 ⟦p1⟧, ⟦p2⟧⟦s1⟧–⟦s5⟧, ⟦p3⟧⟦s4⟧, ⟦s7⟧, ⟦p4⟧⟦s2⟧, ⟦s5⟧–⟦s11⟧, ⟦s16⟧ *ut … non fiant* "do not come about", ⟦s18⟧, ⟦s20⟧ *non ad esse verbum, sed ad modum*.
- **New markers:** one `[cj:]` (590C *est albus homo*), one `[sic:]` (590C *affirmato*). No `[d:]`. Five pending patches (P179–P183).
- **For the blind read:** 0072 ⟦s71⟧ cj; ⟦s73⟧ sic; 0073 ⟦p3⟧⟦s6⟧ *impossibile* (question above); 0071 ⟦p7⟧⟦s1⟧ *non esse non hominem*; 0071 ⟦s7⟧–⟦s8⟧ (*videbit*; *non esse potest*); ⟦s10⟧; ⟦s14⟧–⟦s15⟧ (subject/object of *sequitur* with infinitives); ⟦s26⟧; 0072 ⟦s4⟧, ⟦s28⟧ *Plures*, ⟦s41⟧–⟦s43⟧, ⟦s74⟧/⟦s76⟧ *lignum, hoc est,*; 0073 ⟦s13⟧ *at*.
- **Owed to stint 24:** p302 below 593C: the lemma *Fiunt enim quemadmodum in illis esse et non esse appositiones* (593C–D) and col. 594 (right column), chunk 0074. The p302 entry here covers 593A–593C only; p302's foot strip has been read (no notes).

- **Orchestrator ruling 2026-12-22, 592A lemma (0073 ⟦p3⟧⟦s6⟧):** `[cj: *impossibile*; read *impossibilius*]` ADDED. The commentary quotes the lemma as *impossibilius* (⟦p4⟧⟦s12⟧) and comments on that very word (⟦s19⟧), and 7771 agrees: the commentary is the witness to its own lemma (C13 B5, 0018 *maximae*→*maxime*). The English keeps the printed "impossible".

## Stint 24 (chunks 0074–0077; 593C–601D; 3,883 Latin words; Book VI opens)

Plates read in full, every word collated and every foot strip read across the full width: ours p302 below 593C (the lemma *Fiunt enim quemadmodum*, 593C–D, and the whole right column, col. 594; stint 23 read p302 to 593C), p303 (595/596), p304 (597/598), p305 (599/600), and p306 from the head of both columns (601A, the 602A table and *Hac ergo descriptione … sextum volumen expediet*), the rule and the full-width LIBER SEXTUS, and the left column below it (601B–601D) to *Ait enim ita :*. Corners read on every page (593/594, 595/596, 597/598, 599/600, 601/602). Second witnesses at every site in question: w3 (first printing) p305, p306, p307 and w2 (second printing) p300, p301, p302 (calibration (col+13)/2 and (col+3)/2 hold). **No foot-of-page note on any page, 302–306, on any layer.** No Greek in the range (Latin grep: zero Greek characters). Record: `data/briefs/7770-PLATE-READS-X.json`.

- **How Book VI opens (p306; 7770 descent 602A→601 confirmed):** both columns run on from p305 at the head of the page: the left column finishes the commentary (601A, *…pretatione qua dicimus non possibile … quae quam sequatur agnoscere.*), the right column carries the two-column italic table (602A, eight rows) and *Hac ergo descriptione facta … sextum volumen expediet.* (the end of Book V). Then a full-width rule, the full-width centred head **LIBER SEXTUS.** (w2 adds a short rule under it), and below it the two columns begin again: the left column 601B *Sextus hic liber longae commentationi terminum ponit* (roman, indented, ONE paragraph with no head of its own, the prooemium running on without a break into *Ea quae communiter universaliterque de propositionibus … in superiori ipsarum propositionum descriptione disposuit. Nunc vero … persequitur. Ait enim ita :*), then the italic lemma *Ergo impossibile et non impossibile* (601D, chunk 0078); the right column 602B opens mid-lemma (*est, impossibile esse. Affirmatio enim est impossibilis esse, non impossibile vero negatio.*). So the plate order is 601A | 602A, head, 601B–D | 602B–D, and the TEI's descent (0076 ends [0602A]; 0077 opens `## LIBER SEXTUS.`, anchor-only ⟦p1⟧ [0601], then ⟦p2⟧ [0601B]) is that order. **Set as Book V (0062):** `## BOOK SIX.` / ⟦p1⟧ ⟦s1⟧ [0601] / ⟦p2⟧ [0601B] the prooemium translated as printed, no commentary of ours. Head = TEI (STANDING HEADS ruling: printed where the TEI puts it → translated). The prooemium's ⟦s8⟧ holds two printed sentences (*… revertamur. [0601D] Ea quae communiter …*: the sentence-marker did not split at the anchor); the English keeps both sentences inside ⟦s8⟧ with the anchor between them.
- **Table 602A (0076 ⟦p3⟧–⟦p10⟧):** the plate (ours p306; w3 p307 and w2 p302 the same) prints eight rows, two italic columns, the left headed nowhere: Boethius's *duos ordines*, the left the antecedents (*quae praecedunt*), the right the consequents (*quae sequuntur*), paired two rows to a group as the 598C lemma pairs them. Every cell = TEI except the end mark of row 6 right, *Impossibile esse,* on ours (a comma, or a stop with a tail; w3 and w2 a stop): a cell cannot end on a comma, so the TEI stop stands, crux only (181D class). English one paragraph per printed row, cells ` | `, each cell italic as printed (`*Possible to be.* | *Not impossible to be.*`).
- **`[cj:]` 602A table row 4, right cell (0076 ⟦p6⟧⟦s2⟧)** *Non possibile non esse* (ours p306, w3 p307, w2 p302: all three). The lemma (598C ⟦p1⟧⟦s3⟧) and Boethius's restatement (599D ⟦s28⟧–⟦s29⟧) make *possibile non esse* and *contingens non esse* (rows 3–4, left) consequent upon *non necessarium non esse* and ***non impossibile non esse***; row 3's right cell has the first, and row 4's prints *non possibile non esse*, which is the antecedent of the last group (row 7, left) and signifies *necesse esse* (⟦s53⟧–⟦s57⟧), the reverse of what follows from "possible not to be". A member given a proposition with different truth conditions (533B / 549A table class; an *in-* lost by effect). Form: `[cj: *Non possibile non esse*; read *Non impossibile non esse*, "not impossible not to be"]`; the English keeps "Not possible not to be".
- **`[cj:]` 598D–599A (0076 ⟦p2⟧⟦s4⟧)** *Quidquid ergo **impossibile** dici potest, idem in contingenti praedicatur*: *impossi-|bile* across the page turn p304/p305 on ours, on w3 (p305/p306) and on w2 (p300/p301). ⟦s2⟧–⟦s3⟧ have just shown that whatever is said of the possible is said of the contingent and that the two are converted (*quae sibi convertuntur, ea aequalia sunt atque eadem*); "whatever can be called impossible is predicated in the contingent" reverses that, and the next clause goes on with *haec ergo, id est contingens et possibile*. A privative *in-* that reverses its sentence (404D, 413D: polarity by effect). Form: `[cj: *impossibile*; read *possibile*, "possible"]`; English "can be said impossible".
- **`[cj:]` 600B (0076 ⟦p2⟧⟦s40⟧)** *Atque ideo affirmationem quae dicit posse esse possibile voco. **Nec eam** quae dicit aliquid posse non esse.* = plate (ours p305, w3 p306; w2 p301 clips the gutter after *voco.N*). ⟦s38⟧ has just defined possible propositions as those that show a possibility *vel in affirmatione vel negatione*, with *possibile aliquid non esse* as its own example, and ⟦s41⟧–⟦s43⟧ argue that Aristotle's *possibile non esse* asserts a possibility (*possibile esse ut non sit*), not an impossibility; "nor [do I call possible] that which says something is able not to be" denies what the paragraph asserts on both sides. A dropped negative the argument requires (*Nec* for *Necnon*, haplography of *non*): polarity by effect, 490D class. Form: `[cj: *Nec eam*; read *Necnon eam*, "and also that"]`, the bracket after "that"; English "Nor that … which says that something is able not to be". ⚑ **For the orchestrator / blind read:** the reading that would save the print ("I call the affirmation *posse esse* possible, and not [the negation] that which says *posse non esse*", i.e. *posse non esse* is not the negation of *posse esse*, 0074's thesis) needs a supplied noun the sentence does not have, and *possibile voco* is the only verb in reach; I judged the reversal to stand.
- **`[cj:]` ×2, *admodum* (594B, 0074 ⟦p2⟧⟦s9⟧; 596A, 0074 ⟦p2⟧⟦s41⟧)** *non ad esse vel ad ea verba quae esse continent … sed potius **admodum** intenditur animus audientis* and *Non enim **admodum** habet negativam particulam junctam, sed potius ea quae dicit, non impossibile esse … illius vero quae ad esse habet particulam negativam*: both fused on the plate (ours p302 right column and p303 right column, clean; the only two *admodum* tokens in the work's Latin outside *quemadmodum*). The argument at both sites is where the negation goes, *ad esse* or *ad modum* (594C ⟦s10⟧ *recte solis modis vis negationis apponitur*; 596B ⟦s1⟧ *negativa particula ad modum juncta*; 589C *Quare ad modum intendendus est animus*, printed divided); each sentence sets *admodum* against an *ad esse* (*non ad esse … sed potius admodum*; *Non … admodum … illius vero quae ad esse*), and the adverb ("very much") leaves the contrast without its second member and, at 596A, says that *impossibile non esse* "does not much have" a negative particle, when it has one at *esse*. A word division that does not construe with its own sentence (571D *utquid* / 529B class: the division that construes is *ad modum*). Form: `[cj: *admodum*; read *ad modum*, "to the mode"]`; English "very much". ⚑ **Question for the orchestrator:** *admodum* is a real adverb, so this sits near the *intercurrit* line (a real word that construes, however strained); I fired because the sentence's own *non ad … sed potius* shape fails with the adverb. If ruled crux only, delete the two brackets; nothing else changes.
- **`[sic:]` 599D (0076 ⟦p2⟧⟦s23⟧)** *Rursus quod **possibibile** est, non est verum dicere, quoniam necesse est*: a doubled syllable within the line (not at a break), clear on ours p305, w3 p306 and w2 p301 (*possibibile est, non est verum dicere*). Not a word, and no printing construes: `[sic: *possibibile*]` after "possible" (the sense rendered, Pattern 7 amended).
- **Pending patch P184 (§2):** 597C *partes sunt; una* → *sunt: una* (plate colon on all three copies). Digitization; the English follows the plate.
- **Cruces (no marker):**
  - 593D lemma (0074 ⟦p1⟧⟦s9⟧) *At vero **nec** possibile est non esse, et non possibile est non esse, **nunquam** simul verae sunt*: plate = TEI (ours p302); 7771's lemma the same (with a comma after *vero*). Boethius's own quotation at 595B ⟦s32⟧ lacks *nec*. An emphatic double negative that agrees with the argument (the pair is never true together: 461A–B / 519C class), so crux only; both negatives carried, "But indeed neither it is possible not to be, and it is not possible not to be, are never true at once" (7771's English carries both too). For the blind read.
  - 597A–B (0075 ⟦s22⟧–⟦s24⟧) Diodorus's definition printed ***quod est aut non est*** (ours p304, w3 p305, w2 p300 the same), and Boethius works with *non est* twice more (⟦s23⟧ *id quod Diodorus ait non est*, ⟦s24⟧ *Quod autem dixit Diodorus, est*). The Diodorean possible is usually reported as what is or will be; but the printed text is consistent with itself, and a misreport of an outside doctrine is not a polarity or lemma fault (421B class): rendered as printed ("what is or is not"; "is not", "is" in quotation marks as cited words).
  - 597C, 597D, 598A (0075 ⟦s26⟧, ⟦s31⟧, ⟦s40⟧) *semper actu fuit, aliquando res illa quae susceptibilis illius est fuit*: asyndetic *aliquando … fuit* rendered "once that thing which is receptive of it was" (from whenever the thing existed), each site the same.
  - 599A (0076 ⟦s4⟧) and 600D (⟦s48⟧) accusative-and-infinitive with two accusatives (*haec … sequi … illam propositionem*; *eam propositionem … consequi illas*): the Latin does not fix which follows which; the English takes the direction of the 598C lemma (the possible and contingent are followed by *non impossibile esse*, *non necesse esse*; *non possibile esse* by *necessarium non esse*, *impossibile esse*), as "are followed by". For the blind read (agency, Pattern 7a mechanism 5).
  - 600D (0076 ⟦s49⟧–⟦s51⟧) *Quod autem dicit, tale est. Non necesse esse contingens est esse. Necesse autem non esse non contingens esse, non est contingens, scilicet esse, et necessarium non esse.* = plate (ours p305, w3 p306, w2 p301). ⟦s50⟧ is not the third consequence ⟦s44⟧ announces, and ⟦s51⟧ does not construe cleanly (a list of formulas with *non est contingens* set in the middle). Rendered word for word, no marker (no single word to bracket; no polarity reversal identifiable with confidence). For the blind read.
  - 600D–601A (⟦s52⟧) *neque ullam habet hoc obscuritatem*: *neque … ullam* is the ordinary "nor … any", carried as "neither does this have any obscurity".
  - 599D (⟦s28⟧) the quotation runs into *propter eamdem causam hanc quoque consequentiam dicit* with no mark (= plate): no punctuation supplied in the English.
  - 601B (0077 ⟦s3⟧) *Neque ego arbitror quibusdam sinistre interpretantibus gloriose factum videri, ut quod dici breviter posset, id nos … tenderemus*, followed by ⟦s4⟧ *Quibus responsum velim*: as printed Boethius says he does NOT think it seems so to some, and then answers them. Construes (a real verb and a printed *Neque*; a disclaimer read as "nor do I suppose it seems so [rightly]" is possible), so crux only, rendered "Nor do I think that to some … it seems to have been done vaingloriously". For the blind read (polarity-adjacent).
  - 594A (0074 ⟦p2⟧⟦s5⟧) *id est in quibus modus aliquis praedicatur esse quidem subjectum est*: no comma after *praedicatur* (= plate); the English comma ("in which some mode is predicated, to be indeed is the subject") is ours, against the misreading "is predicated to be".
  - 594C (⟦s13⟧) *Affirmatio autem affirmationi nunquam opponitur contradictoriae*: *contradictoriae* agrees with *affirmationi*, rendered as the adjective (483A precedent): "an affirmation is never opposed to a contradictory affirmation".
  - 595C (⟦s33⟧) *Universaliter enim quaecunque idem de eodem haec ponit, haec aufert, …*: the relative *quaecunque* has no verb of its own; rendered "whichever, this one posits the same of the same, that one takes it away, …, are opposed".
  - 595C (⟦s34⟧) *Caetera jam ita ait, per se expedita sunt*: rendered "The rest now, he says thus, are clear by themselves".
  - 596C (0075 ⟦s3⟧) the contradiction formulas keep the printed word order (*verum est, non verum est, non autem non est verum*; *velociter ambulare, non velociter ambulare, … velociter non ambulare*): "true is, not true is, but not, is not true, swiftly to walk, not swiftly to walk, … swiftly not to walk". The modes cited as words in quotation marks ("truly", "well", "swiftly", "gladly", "heavily").
  - 594B (0074 ⟦s8⟧) *quoniam bene non loquitur, sed quoniam non bene loquitur*: the placement of *non* is the point; English keeps it, "that he well does not speak, but that he not well speaks".
  - 600A (⟦s34⟧–⟦s36⟧) *necesse esse non esse*, *impossibile esse non esse* rendered "to be necessary not to be", "to be impossible not to be" (the house shape of *contingere esse* "to be contingent to be"); ⟦s43⟧ *possibile esse non esse* "to be possible not to be", *possibile esse ut non sit* "to be possible that it not be".
- **Worn and stray marks (TEI kept):** 594A *impossibile 'est non esse* (lemma, stray raised mark); 594A *contradictiones.ponuntur* (a stray point between the words; TEI none, rightly); 597C *Hujus autem.non* (stray point); 597D *sentiretur; nec* on ours (a comma with a raised mark above it; w3 p305 and w2 p300 a plain comma = TEI); 602A table row 6 *Impossibile esse,* (above).
- **Lemma differences:** logged in §0 under "Stint 24" (593C–594A, 596A, 598C, and Boethius's quotations in 0074 and 0076).
- **Terms (glossary rows added):** *appositio* "apposition" (593C lemma, 594A ⟦s1⟧ *Appositiones vocat praedicationes*; 7771's English); *subscriptio* "subscription" (598C lemma *ex subscriptione*: 7771 0027 ⟦p16⟧'s rendering of the same phrase; the table written beneath); *descriptio* "description" (601A, 602A, 601D; as §0); *ordo* (of the table) "order" (*duos facimus ordines*); *consensus* "agreement" (596C; as 496C); *consentire* "to consent (with)" (7771 and 0050–0066 usage; 0073's "agree" is the same verb); *dissentire* "to dissent"; *discrepare* "to disagree" (as 424B); *intercludere* "to shut off" (600B, as 0071); *convertere* (of propositions) "to be converted with"; *sempiternus* "everlasting" (596D, as 487D); *aeternus* "eternal" (597A); *susceptibilis* "receptive" (597C, as 441C); *potestas* "power", *potentia* "potency" (597C ⟦s27⟧ *scribendi potentia* "the potency of writing" beside ⟦s28⟧ *ex potestate scribendi* "from the power of writing": kept apart, ruled); *actus; actu* "act; in act"; *possibilitas; impossibilitas* "possibility; impossibility"; *subsistendi possibilitas* "the possibility of subsisting"; *privatio* "privation" (601A); *peripatetica disciplina* "the Peripatetic discipline"; *commentatio* "commentation", *commentum* "commentary", *commentari* "to comment" (601B, as 433C–D); *editio prima / secunda* "the first / second edition" (601C, as 487C); *prooemium* "prooemium" (601D); *singulatim* "singly" (602A) beside *sigillatim* "one by one" (601D, §0); *vere / bene / velociter / laete / graviter* "truly / well / swiftly / gladly / heavily" (596C, as cited words).
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - *animus*: 1 site, "mind" (594B ⟦s9⟧); *mens*: 2 sites, "mind" (601A 0076 ⟦s58⟧, 601C 0077 ⟦s5⟧); no *anima*. Logged in §0.
  - *non omnino*: none. *omnino*: 594C 0074 ⟦s11⟧ *omnino negationes non sunt* "are not negations at all" (the *non* with *sunt*: they are no negations whatever, the sense ⟦s12⟧ *non esse negatio, sed potius affirmatio* confirms); 598A 0075 ⟦s38⟧ *Si enim esse non posset, nec esset omnino* "neither would it be at all".
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0074–0077 (66, 57, 106, 17 tokens) is identical in sequence to the Latin; checked by script.
- **Negations:** every *non/nec/neque/nihil/nullus/nunquam/ne/nemo/nequit* counted per sentence by script against the English; the counts agree in every sentence (the only differences are "cannot" counted twice by the script). Read closely against the lemmata and the table: 0074 lemma ⟦s3⟧–⟦s12⟧ (each negation member checked against 7771's lemma: *non possibile non esse* for *possibile non esse*, *non necessarium esse* for *necessarium esse*, *non necessarium non esse* for *necessarium non esse*, *non impossibile esse* for *impossibile esse*, *non impossibile est non esse* for *impossibile non esse*), ⟦s9⟧ *nec … nunquam*; ⟦p2⟧⟦s6⟧–⟦s8⟧ (*bene non* / *non bene*), ⟦s11⟧–⟦s14⟧, ⟦s16⟧–⟦s24⟧ (the walking and sun examples: *posse esse* true / *non posse esse* false, *posse consistere* false / *non posse consistere* true), ⟦s37⟧–⟦s41⟧; 0075 ⟦s3⟧, ⟦s12⟧–⟦s21⟧, ⟦s29⟧–⟦s34⟧ (*possum et non scribere*; *potest non loqui* "is able not to speak", never "cannot"), ⟦s38⟧–⟦s41⟧; 0076 lemma ⟦s2⟧–⟦s6⟧ against 7771 and the table, ⟦p2⟧⟦s4⟧ (cj), ⟦s7⟧–⟦s25⟧ (*non impossibile*, *non necesse*, *non potest non esse*), ⟦s28⟧–⟦s40⟧ (cj ⟦s40⟧), ⟦s44⟧–⟦s57⟧ (*quod non est possibile ut non sit* = *impossibile ut non sit* = *necesse esse*), the table (cj row 4); 0077 ⟦s3⟧–⟦s4⟧ (*Neque ego arbitror*, *non hoc tam mendaciter*, *neque brevius*), ⟦s5⟧ *nequit*, ⟦s7⟧ *nec … deterreat, cum nos non impedierit*, ⟦s8⟧ *ne … videatur*.
- **New markers:** four `[cj:]` sites / five brackets (599A *impossibile*; 600B *Nec eam*; 602A table row 4 *Non possibile non esse*; 594B and 596A *admodum* ×2), one `[sic:]` (599D *possibibile*). No `[d:]`. One pending patch (P184).
- **For the blind read:** 0076 ⟦p2⟧⟦s4⟧ cj; ⟦s40⟧ cj (question above); ⟦p6⟧⟦s2⟧ table cj; 0074 ⟦p2⟧⟦s9⟧, ⟦s41⟧ *admodum* cj (question above); 0074 ⟦p1⟧⟦s9⟧ *nec … nunquam*; 0076 ⟦s4⟧, ⟦s48⟧ direction of *sequi*; ⟦s49⟧–⟦s51⟧; 0075 ⟦s22⟧–⟦s24⟧ Diodorus *non est*; 0077 ⟦s3⟧ *Neque ego arbitror*.
- **Owed to stint 25:** p306 below *Ait enim ita :* (the left column's lemma *Ergo impossibile et non impossibile*, 601D, chunk 0078) and the whole right column below the LIBER SEXTUS head (602B–D). The p306 entry here covers 601A, 602A (the table and *Hac ergo … expediet*), the head and 601B–601D to *Ait enim ita :*; p306's foot strip has been read (no notes).

## Stint 25 (chunks 0078–0081; 601D–611B; 3,900 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p306 from the 601D lemma *Ergo impossibile et non impossibile* (left column) and the whole right column below the LIBER SEXTUS head (602B–D) (stint 24 read the rest of p306), p307 (603/604), p308 (605/606), p309 (607/608), p310 (609/610), and p311 (611/612) to 611B *rursus adjicit dubitationes.*. Corners read on every page. Second witnesses at every site in question: w3 (first printing) p307–p312 and w2 (second printing) p302–p307 (calibrations (col+13)/2 and (col+3)/2 hold; w2 p305 clips the right margin of col. 608). **No foot-of-page note on any page, 306–311, on any layer.** No Greek (Latin grep: zero Greek characters). Record: `data/briefs/7770-PLATE-READS-Y.json`.

- **`[cj:]` 602C (0078 ⟦p2⟧⟦s12⟧)** *Alioquin si ea quae dicit, non impossibile esse non sequitur possibilitatem, sequitur ejus affirmatio, id est impossibile esse. Erit ergo quod possibile est impossibile, quod **fieri potest**.* Ours p306, w3 p307 and w2 p302 all print *quod fieri potest*. The sentence is the absurd conclusion of an *Alioquin* reductio (what is possible will be impossible), and the next sentence draws the consequence of rejecting it (*Quod si impossibilitas possibilitatem non sequitur, non impossibile esse sequitur possibilitatem*); "which can come about" leaves the reductio without its absurdity. A dropped negative the argument requires (polarity by effect; 443C *Alioqui* class; compare 0080 ⟦s18⟧ *Sed hoc fieri non potest* in the same shape). Form: `[cj: *fieri potest*; read *fieri non potest*, "cannot come about"]`. The English keeps the printed sense ("which can come about"). **Added by the fixer (blind read E, ruled):** the printed *quod fieri potest* can also be construed as an appositive restating *quod possibile est* ("what is possible, what can come about, will be impossible"), so the printed Latin does not strictly fail; the `[cj:]` stands on the reading of the clause as the reductio's closing comment (the stock *quod fieri non potest*).
- **`[cj:]` 602D (0078 ⟦p2⟧⟦s17⟧)** *Et de contingenti hoc modo. Nam quod contingens est esse, illud est **non possibile**.* All three copies (ours p306, w3 p307, w2 p302). The sentence opens the contingent's half of the lemma (contingent → not impossible) and ⟦s18⟧ proves exactly that: *contingens etiam et non impossibile idem designant*. "What is contingent to be, that is not possible" makes the contingent the negation of the possible, which ⟦s18⟧ (*contingens et possibile sequuntur se*) and ⟦s26⟧ (*Affirmationem namque contingentis sequitur negatio impossibilitatis*) contradict. A lost privative *in-* that reverses the sentence (404D, 413D, 602A table class). Form: `[cj: *non possibile*; read *non impossibile*, "not impossible"]`. English "that is not possible".
- **`[cj:]` 603D lemma (0078 ⟦p7⟧⟦s1⟧)** *Necessarium vero quemadmodum **fit**, considerandum est.* Clear *fit* on ours p307 and w2 p303. 7771's lemma (0027) has *sit*, and Boethius's own commentary quotes the lemma as *sit* and glosses it (604D, 0078 ⟦p12⟧⟦s5⟧ *necessarium vero, inquit, quemadmodum sit, id est, quas habeat consequentias considerandum est*). Under this run's lemma rule (a lemma word the commentary quotes and comments on in a different form, 7771 agreeing: 592A *impossibile*→*impossibilius*), the bracket: `[cj: *fit*; read *sit*, "is"]`. The English keeps "comes about". ⚑ **Question for the orchestrator:** stint 13 left 501C's lemma *fit*/*sit* as crux only (construes), before the 592A ruling; here *fit* also construes ("how the necessary comes about"), and the commentary's comment is a gloss on the clause (*id est quas habeat consequentias*) rather than an argument from the very word, as 592A's was. If the 592A class is meant to need an argument from the word, delete the bracket; nothing else changes.
- **`[cj:]` 608D (0080 ⟦p5⟧⟦s1⟧)** *Si igitur neque ea quae dicit necesse est esse, neque huic opposita quae proponit non necesse est esse, nec necessitati contraria …, restat ut ei consentiat, quarta quae dicit, **non necesse est esse**, quae scilicet quarta aliquatenus etiam ipsi necessitati consentit.* Ours p309 and w3 p310 alike (w2 p305 clipped at the line end). The 608D table just above sets four propositions; the sentence has excluded three (*necesse est esse*, *non necesse est esse*, *necesse est non esse*) and names the remaining "fourth", which is *non necesse est non esse* (table row 2 right; ⟦s3⟧ *haec propositio quae dicit, non necesse est non esse, necessitati consentit*; ⟦s6⟧–⟦s7⟧; 0081 ⟦s26⟧ *quarta propositio … id est non necessarium non esse sequi possibile esse*). As printed the "fourth" is the second, which the same sentence has just excluded. A member given a proposition with different truth conditions (dropped negative; 533B / 590C class). Form: `[cj: *non necesse est esse*; read *non necesse est non esse*, "it is not necessary not to be"]`. English "it is not necessary to be". ⚑ w2 p305 also prints the excluded second member without its *non* (*huic opposita quae proponit necesse est ess[e]*): a second-printing fault, no bearing on the base text.
- **Pending patches P185–P186 (§2):** P185 607C *necessitarem*→*necessitatem*; P186 610D *cosentit*→*consentit*. Both digitization; the English follows the plate.
- **Tables (all roman, set as the TEI paragraphs; one English paragraph per printed row, cells ` | `):**
  - 603B (0078 ⟦p3⟧–⟦p5⟧, three rows, the TEI's list items kept as list items, 0049 setting): *Impossibile esse. | Non impossibile esse.* / *Non possibile esse. | Possibile esse.* / *Non contingens esse. | Contingens esse.* = TEI cell by cell, polarity included (left column under the impossible affirmation: what impossibility follows; right under its negation), as ⟦s29⟧–⟦s31⟧ dispose them.
  - 604C (0078 ⟦p9⟧–⟦p11⟧): the plate sets two rows, *Possibile esse. | Non possibile esse.* / *Non necesse esse. | Necesse esse non esse.*, and below them a V: *Contradictoriae* slanting down from the left (from *Non necesse esse*) and *Contrariae* slanting down from the right (from *Necesse esse non esse*), meeting at a centred *Necesse esse.* The TEI linearizes the V as one paragraph *Contradictoriae Necesse esse. Contrariae* (left label, foot, right label), every word = plate. Not a stint-1 figure (the inventory has f01/f02 only); kept as text by §1 convention 4, English "Contradictories | Necessary to be. | Contraries". Each label is true of its pair (*non necesse esse* the contradictory of *necesse esse*, *necesse esse non esse* its contrary: ⟦s6⟧–⟦s8⟧). For the orchestrator: if the diagram should be a `[fig:]`, that is an A8 decision for the fold (no re-stamp needed).
  - 608D (0080 ⟦p3⟧–⟦p4⟧): *Necesse est esse. | Non necesse est esse.* / *Necesse est non esse. | Non necesse est non esse.* = TEI (w3 p310 the same).
  - 609B (0080 ⟦p6⟧–⟦p7⟧): *Possibile est esse. | Non possibile est esse.* / *Non necesse est non esse. | Necesse est non esse.* = TEI; each column consistent with ⟦s7⟧–⟦s8⟧ (possible → not necessary not to be; not possible → necessary not to be).
- **Cruces (no marker):**
  - 601D lemma (0078 ⟦p1⟧⟦s1⟧) *sequuntur quidem **contradictoriae*** (ours p306; 7771 *contradictorie*): construes as the predicative adjective ("follow as contradictories"); Boethius quotes it both ways (602B ⟦p2⟧⟦s4⟧ *contradictoriae quidem*; 603B ⟦p6⟧⟦s5⟧ *contradictorie*), so the commentary is no witness against it. Crux only, rendered "as contradictories".
  - 601D lemma (⟦s3⟧) ***Ad enim quod est**, non possibile esse*: 7771 *Ad illud enim quod est*. Construes with the antecedent understood ("For upon that which is, not possible to be"); crux only, logged as a lemma difference.
  - 602B (0078 ⟦p2⟧⟦s2⟧) *Quam rem illa quoque secuta est*: *illa* (singular) has no clear antecedent (the *descriptio*? the *consequentia*?); rendered "That one too has followed this matter". ⟦s3⟧ *impossibile converso ordine necessarium est* is rendered literally ("the impossible in converse order is the necessary"; the sense is "agrees with the necessary in converse order", cf. 0079).
  - 602B (⟦s6⟧) *affirmationem privatoriam* "the privative affirmation" (§0 *privatorius*).
  - 604A (⟦p8⟧⟦s7⟧) *huic est opposita contradictoriae*: rendered "opposed to this as contradictory"; 604B ⟦s9⟧ *contradictio necessaria* "the necessary contradiction" (the contradiction of the necessary, as ⟦s17⟧ *necessitatis contradictio*); ⟦s13⟧ *Age enim oppositioni quae dicit possibile esse* (*oppositioni* for the expected *propositioni*; it construes): "with the opposition which says possible to be". All three = plate.
  - 0079 ⟦p1⟧ lemma *contrariae impossibile necessario redditur idem valens*: 7771's English ("the impossible is rendered to the necessary of the contrary as worth the same") kept for the same words; *idem valere* "to be worth the same" throughout.
  - 0079 ⟦s19⟧–⟦s20⟧ (606B–C): a long *an certe ita exponendum est* period whose second half (*Impossibile vero ei quod est non possibile, consentaneum sit id quod econtrario idem valet, id est necessarium non esse, id sequi …*) has a jussive *sit* and an accusative-and-infinitive with no governing verb; rendered word for word ("let the impossible be consentaneous … that this follows"), no marker. *impossibile necessario idem potest econtrario* "the impossible is capable of the same as the necessary from the contrary". For the blind read.
  - 0079 ⟦s16⟧ *quoniam impossibile est esse hoc est quod necesse est esse* rendered subject-first under the *hoc esse A quod B* ruling: "that what is necessary to be is this, impossible to be".
  - 606C lemma (0080 ⟦s8⟧) *Hoc vero illud quod est non necessarium **est** esse*: 7771 *non necessarium esse*. The extra *est* construes ("And this, that which is, it is not necessary to be"); crux only, lemma difference logged.
  - 0080 ⟦p2⟧⟦s6⟧ *ut hac ejus consensione mentiretur*: subject unexpressed (the consequence? Aristotle?); rendered "so that by this consenting of it it lied".
  - 0080 ⟦s14⟧ *Ergo recta consequentia ita dici, quod …*: no finite verb (= plate); rendered "Therefore the right consequence to be said thus". ⟦s25⟧ ends *quod quia perabsurdum est.* with no main clause (= plate): kept as a fragment. ⟦s43⟧ *Quod igitur ut neque …* likewise a fragment (= plate).
  - 0080 ⟦s24⟧ *quod [0608A] si ita est, aliquid impossibile consequentiis propositionum permutandum est*: *aliquid impossibile* is odd (one expects "something must be changed"), but construes: "something impossible must be changed in the consequences of propositions". For the blind read.
  - 0080 ⟦s26⟧ *Nullus enim dixerit necessitati possibilitatem esse contrariam, evenit enim quod necesse est, hoc fieri non posse*: the *evenit* clause is the absurdity that would follow if possibility were contrary to necessity (what is necessary could not come about); literal, the conditional unexpressed in the Latin and the English. ⟦s27⟧ *sicut potius contradictio necessarii … non sequatur* "just as rather … does not follow": as printed.
  - 0080 ⟦p5⟧⟦s1⟧ *necessitas vero ipsi possibilitati minime* (no verb; *consentit* understood): "but necessity with possibility itself by no means".
  - 0081 ⟦s10⟧ *quare si non possibile est esse, …, quod impossibile est, fiet id quod necessarium est esse*: the apodosis lacks its predicate (presumably *impossibile*, as ⟦s11⟧ states); rendered as printed, "that will come about which is necessary to be". Not polarity; for the blind read. **CORRECTED by the fixer (blind read E, ruled):** the apodosis does not lack its predicate: *quod impossibile est* IS the predicate (*fiet id quod necessarium est esse* [subject] *quod impossibile est* [predicate], hyperbaton), as ⟦s11⟧ *impossibile est esse, id quod necesse est esse* states. English now "that which is necessary to be will become what is impossible". Latin unchanged; no marker.
  - 0081 ⟦s14⟧ *non impossibilitatem* "not-impossibility" (the infinite noun, hyphen as house).
  - 0081 ⟦s29⟧ a *Nam cum … sequetur* clause closed by a printed stop with no main clause (= plate): kept as a fragment.
  - Commentary quotations that differ from their own lemma (logged with the lemma differences): 610B *At vero neque necessarium sequitur possibile esse* (lemma *necessarium esse sequitur ad*); 610C *non erunt* (lemma *nondum*); *Sin vero … necesse est esse et non esse* (lemma *Si vero … vel non esse*); 610D *de necessitate esse* (lemma and 7771 *de necesse esse*); 611A *Haec enim sit contradictio ejus quae sequitur id quod est non possibile esse* (lemma and 7771 *fit … ad non possibile esse*). In each, 7771 agrees with THIS work's lemma, so the commentary's form is not a witness against it: crux only, English renders each as printed ("of necessity to be", "let this be").
- **Worn and stray marks (TEI kept):** 603D lemma *autem· sunt* (stray raised point); 607D *consentit,.consentiet* (comma + stray point; TEI comma), *hoc modo :'* and *est'esse* (stray raised marks).
- **Lemma differences** (against 7771 0027–0029; for the print edition): 601D (0078 ⟦p1⟧): 7770 *non impossibile, ad illud quod est, contingens et possibile* (7771 no commas); *contradictoriae* (7771 *contradictorie*); *Illud enim quod est possibile esse* (7771 *est, possibile esse*); *Ad enim quod est, non possibile esse sequitur illud quod est, impossibile esse* (7771 *Ad illud enim quod est non possibile esse, sequitur illud quod est impossibile esse*); *Affirmatio enim est impossibile esse* (7771 *est, impossibile esse*). 603D (0078 ⟦p7⟧): *fit* (7771 *sit*; cj above); *non eodem modo, sed contrariae sequuntur. Contradictoriae autem sunt extra.* (7771 one sentence with commas); *Contingit enim esse veras utrasque in eodem. Quod enim est, necessarium non esse, non est necessarium esse.* (7771 commas, *quod enim est necessarium non esse non est*). 605C (0079 ⟦p1⟧): *sequantur* (7771 *sequatur*); *necesse est hoc, non quidem esse* (7771 no comma); *Quare si illa similiter sequuntur possibile, et non possibile haec e contrario* (7771 *possibile et non possibile, haec econtrario*); *necessarium et impossibile, sed (quemadmodum dictum est) conversim* (7771 *(sed quemadmodum dictum est)*). 606C–607A (0080 ⟦p1⟧): *quod est inconveniens* at ⟦s6⟧ (7771 *quod sane est inconveniens*); ⟦s8⟧ *non necessarium est esse* (7771 *non necessarium esse*); ⟦s12⟧ *Simul enim possibile est esse, et non esse* (7771 no comma); ⟦s14⟧ *non esse, sequi* (comma); otherwise = 7771 bar sentence division.
- **Terms:** no new glossary rows. Used as §0 and stints 22–24: *possibile / impossibile / contingens / necessarium esse* "possible / impossible / contingent / necessary to be"; *necesse esse non esse* "to be necessary not to be" (0076 house shape) beside *necesse non esse* "necessary not to be" and *necesse est non esse* "it is necessary not to be" (each kept to its printed form, tables included); *secundum esse / secundum non esse* "according to to be / according to not to be"; *conversim* "conversely"; *contrarie* "contrarily"; *contradictorie* "contradictorily"; *idem valere* "to be worth the same" (7771); *consentire* "to consent (with)", *convenire* "to agree", *consentaneus* "consentaneous"; *privatorius* "privative"; *subaudire* "to understand beneath"; *descriptio* "description", *dispositio* "disposition"; *inconveniens* "inconvenient" (7771); *permutare* "to change"; *impedimentum* "impediment"; *dubitatio* "doubt"; *possibilitas / impossibilitas / necessitas* "possibility / impossibility / necessity"; *non impossibilitas* "not-impossibility". *placet* (608A *illud intelligi placet*) "it is pleasing": the verb, not the *placitum* term (list closed).
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - *animus*: none. *mens*: none. *anima*: none.
  - *non omnino*: none. *omnino*: 603A 0078 ⟦p2⟧⟦s28⟧ *Omnino enim quidquid … proponitur* "For altogether whatever is proposed"; 608B 0080 ⟦s34⟧ *quae necessitati omnino contraria est* "which is altogether contrary to necessity"; 609A 0080 ⟦p5⟧⟦s5⟧ *ad supra scriptum omnino revertitur* "turns back altogether to what is written above".
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0078–0081 (131, 33, 102, 45 tokens) is identical in sequence to the Latin; checked by script. Band letters on the plate stand level with the TEI's anchors throughout (602D at *Et de contingenti*; 605C one line below the TEI's [0605C], 609B one line below: positional, no patch).
- **Negations:** every *non/nec/neque/nihil/nullus/nulli/nullo/minime/nunquam/ne* counted per sentence by script against the English (outside the `[cj:]` brackets); the counts agree in every sentence (the only difference is 0080 ⟦s11⟧ *nondum* → "not yet", which the script does not count on the Latin side). Read closely against the lemmata and every table: 0078 ⟦p2⟧⟦s6⟧–⟦s31⟧ (each consequence against the 603B table and the lemma: possible → not impossible, not possible → impossible, contingent → not impossible, not contingent → impossible; cj ⟦s12⟧, ⟦s17⟧), ⟦p6⟧⟦s5⟧–⟦s10⟧, ⟦p8⟧⟦s3⟧–⟦s22⟧ (possible → not necessary; not possible → necessary not to be, not necessary to be), ⟦p12⟧ (*non sequatur necessarium, sed potius contrarietas*; ⟦s10⟧ *non autem necesse esse*; ⟦s16⟧–⟦s18⟧ the four-footed man); 0079 ⟦p1⟧ lemma, ⟦p2⟧⟦s2⟧–⟦s20⟧ (*impossibile esse* = *necesse non esse*; *impossibile non esse* = *necesse esse*); 0080 lemma ⟦s1⟧–⟦s19⟧ against 7771, ⟦p2⟧⟦s11⟧–⟦s46⟧ (the reductiones at ⟦s14⟧–⟦s18⟧ and ⟦s23⟧–⟦s24⟧; *neque … nec … neque* ⟦s43⟧), the 608D and 609B tables, ⟦p5⟧⟦s1⟧ (cj) – ⟦s9⟧; 0081 ⟦s4⟧, ⟦s9⟧–⟦s18⟧ (*ne sequatur … ne … subsequatur* "lest"), ⟦s19⟧–⟦s36⟧ (the three excluded propositions of ⟦s25⟧ and the fourth of ⟦s26⟧ checked against the 608D table).
- **New markers:** four `[cj:]` (602C *fieri potest*; 602D *non possibile*; 603D lemma *fit*; 608D *non necesse est esse*). No `[sic:]`, no `[d:]`. Two pending patches (P185, P186).
- **For the blind read:** 0078 ⟦p2⟧⟦s12⟧ cj; ⟦s17⟧ cj; ⟦p7⟧⟦s1⟧ lemma *fit* cj (question above); 0080 ⟦p5⟧⟦s1⟧ cj; 0078 ⟦p2⟧⟦s2⟧–⟦s3⟧; ⟦p8⟧⟦s13⟧ *oppositioni*; the 604C diagram (⟦p11⟧); 0079 ⟦s19⟧–⟦s20⟧; 0080 ⟦s6⟧ *mentiretur*, ⟦s24⟧ *aliquid impossibile*, ⟦s26⟧–⟦s27⟧; 0081 ⟦s10⟧ *fiet id quod necessarium est esse*.
- **Owed to stint 26:** p311 below 611B: the lemma *Dubitabit autem aliquis si ad illud quod est necessarium esse, possibile esse sequatur* (611B, chunk 0082), 611C–D and the whole right column (col. 612). The p311 entry here covers 611A–611B to *rursus adjicit dubitationes.*; p311's foot strip has been read (no notes).

- **Orchestrator ruling 2026-12-22, 603D lemma *fit* (0078 ⟦p7⟧⟦s1⟧):** bracket REMOVED, crux only. *fit* construes ("how the necessary comes about"), and the commentary's *sit* is a quotation glossed as a whole (*id est quas habeat consequentias*), not an argument from the word as at 592A; consistent with 501C *fit*/*sit* (stint 13). The 592A class needs the commentary to argue from the word itself. **604C V-diagram:** stays text (chunks are stamped, so A8 injection is closed); this crux records the plate's layout (*Contradictoriae* / *Contrariae* slanting to *Necesse esse*) for the print edition.

## Stint 26 (chunks 0082–0084; 611B–619C; 3,595 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p311 from the 611B lemma *Dubitabit autem aliquis* (left column, 611B–D) and the whole right column (col. 612) (stint 25 read p311 above the lemma), p312 (613/614), p313 (615/616), p314 (617/618), and p315 left column from its head to *memoriter subjicit dicens :* (619A–619C). Corners read on every page (611/612, 613/614, 615/616, 617/618, 619/620). Second witnesses at every site in question: w3 (first printing) p312–p316, (col+13)/2 holds; w2 (second printing) p308 = 615/616 (w2 LACKS 613/614 and 617/618: w3 is the only second copy for p312 and p314). **No foot-of-page note on any page, 311–315, on any layer.** No Greek (Latin grep: zero Greek characters). No table or figure in the range (the 619/620 table falls in col. 620, stint 27's). Record: `data/briefs/7770-PLATE-READS-Z.json`.

- **`[cj:]` 613C–D (0083 ⟦p2⟧⟦s1⟧)** *cumque si possibilitas necessitate **consentiret**, quod erat incommodum, vel si possibilitas rursus necessitatem sequeretur, necessitas ipsa cui possibilitas consentiret in se et esse et non esse susciperet* (ours p312, w3 p313 alike; w2 lacks the leaf). Boethius is restating the dilemma of the 611B lemma as he set it out at 0082 ⟦p2⟧⟦s2⟧ (*Sive enim disponat consentire necessario possibile, sive quis neget, utrumque videtur incongruum*): one horn, possibility does NOT follow necessity (then its negation does, "inconvenient", ⟦s3⟧–⟦s4⟧, ⟦s21⟧), the other, it does (then the necessary admits both to be and not to be, ⟦s7⟧–⟦s8⟧, ⟦s25⟧–⟦s28⟧). As printed the first horn is the second over again (*consentiret* = *sequeretur*, joined by *vel … rursus*), and the disadvantage assigned to it belongs to the denial. A dropped negative the argument requires (polarity by effect, 490D class). Form: `[cj: *consentiret*; read *non consentiret*, "did not consent"]`; the English keeps "if possibility consented". (*necessitate*, ablative with *consentire*, construes, "consented with necessity": rendered so, no marker.)
- **`[cj:]` 616B lemma (0084 ⟦p1⟧⟦s4⟧)** *In utrisque autem verum est dicere non impossibile esse ambulare, vel esse, et quod **ambulantia**, et agit et ambulabile est.* All three copies (ours p313, w3 p314, w2 p308). The neuter plural participle has nothing to agree with (*quod* is singular, and *et agit et ambulabile est* is its predicate), so the clause has no verb for its first member: broken construction. 7771's lemma (0030 ⟦p2⟧⟦s5⟧) prints *et quod ambulat jam et agit*, and Boethius's own quotation of THIS lemma (0084 ⟦p2⟧⟦s50⟧ *vel esse quod ambulat jam et quod agit et ambulabile*) and his argument from it (⟦s51⟧ *vel ambulare quod jam ambulat*; ⟦s41⟧–⟦s42⟧ the possible *quod jam agitur*) read *ambulat jam*: *ambulantia* is a mis-set *ambulat iam*. Both the broken-construction class (529B / 571D) and the narrow 592A lemma class (the commentary argues from the lemma's very word, 7771 agreeing). Form: `[cj: *ambulantia*; read *ambulat jam*, "already walks"]`; the English keeps "what walking things". ⚑ For the orchestrator: named for the blind read.
- **`[sic:]` 613B (0082 ⟦p2⟧⟦s29⟧)** *quod si quis **Aristoteles** verbis seriem nostrae expositionis annectat*: nominative *Aristoteles* where the genitive is required (the subject is *quis*; the same sentence has *in Aristotelis sermonibus*). Clear on ours p312 and on w3 p313; w2 lacks the leaf, so no printing construes. Rendered with the sense, "to Aristotle's [sic: *Aristoteles*] words" (Pattern 7 amended). ⚑ For the orchestrator: a real form in the wrong case rather than a non-word; if this is ruled a crux-only odd reading, the bracket goes and "Aristotle's" stays.
- **Pending patches P187–P192 (§2):** P187 612B *volant*→*volunt*; P188 613B *disreget*→*disgreget*; P189 614B *mibi*→*mihi*; P191 616A *invenire*→*inveniri* (digitization); P190 616A *nis*→*his* (E11: the first printing's *nis* in both copies, w2 *his*); P192 618C TEI stop → the first printing's clear colon (P178 rule; see the stamp note in §2). The English follows the plate/patched reading at each.
- **Cruces (no marker):**
  - 617A (0084 ⟦p2⟧⟦s13⟧) *Neque ignis ut nunc non caleret, aliquando non caluit.* = plate (ours p314, w3 p315). The main clause (*Neque … aliquando non caluit*, fire was never not hot) agrees with the argument (powers always in act, ⟦s11⟧–⟦s12⟧ the sun); the purpose clause *ut nunc non caleret* ("so that it would now not be hot") makes little sense, and *ut nunc caleret* ("so as to be hot now", i.e. passing from not-hot to hot) is the expected reading. Not fired: the polarity of what the sentence asserts is right, and the clause's *non* may be read as part of a compressed "as if it were not now hot". Rendered literally, all three negatives: "Nor was fire, so that it would now not be hot, at some time not hot." ⚑ **For the orchestrator / blind read** (an intrusive negative in a subordinate clause: if the doubled-negative ruling reaches it, `[cj: *ut nunc non caleret*; read *ut nunc caleret*, "so as now to be hot"]`).
  - 0082 ⟦s10⟧ *dictum supra fit quoties cum modo propositiones dicuntur …* (plate *fit*, clear): *fit* as auxiliary, "it is said above that whenever …"; *sit* would be smoother. Crux only.
  - 0082 ⟦s13⟧ *si igitur possibilitas non sequitur necessitatem, erit enim quod necesse est contingens*: the *enim* in an apodosis is odd (= plate); rendered "then", the sense (on the opponents' contradiction *possibile non esse*, the necessary becomes contingent) unchanged.
  - 0082 ⟦s20⟧ *Nam quod possibilitas non sequitur*: "For in that possibility does not follow". ⟦s27⟧ *si non est, nulla ratione contingit* literal ("if it is not, by no reason does it happen").
  - 0083 ⟦p2⟧⟦s1⟧ *Non vere illud metuit* (= plate): the subject of *metuit* is unexpressed (the one who doubted, i.e. Aristotle in the 611B lemma?); rendered "He did not truly fear that", for the blind read.
  - 0083 ⟦s19⟧ *licet in solis venire possit* (= plate; *inveniri* would be the expected verb, cf. ⟦s22⟧ *in solis irrationabilibus invenitur*): *venire* construes impersonally, "although it can come about in these alone"; crux only.
  - 0083 ⟦s20⟧ *Ergo et frigescere potest facile … potest frigescendi vim non habere* (= plate, both first-printing copies): "grow cold" where ⟦s37⟧ speaks of the power *frigefaciendi* "of making cold"; construes, crux only.
  - 0083 ⟦s27⟧ *quod omne quod ambulat potest* (= plate; *ambulare potest* expected): rendered as printed, "that everything which walks is able, or which is able to be, cannot do opposites".
  - 0083 ⟦s29⟧ *non omne possibile frequenter solemus usurpare* (no relative; = plate): "not every possible we are often accustomed to use … is capable of opposites".
  - 0083 ⟦s33⟧ *licet sit irrationabilis*: "although it is irrational" (the concession is odd, since irrationality is the reason; nothing reversed).
  - 0083 ⟦s39⟧ *nihil evenire contrariorum*: "nothing of the contraries comes about" (no absurdity follows).
  - 0083 ⟦s40⟧ *nec quaecunque secundum eamdem speciem dicuntur quod ait: Nec quaecunque …* no mark between the quotation and *quod ait* (= plate): none supplied in the English.
  - 0083 ⟦s41⟧ *Non modo omne quod dicitur possibile contrariorum esse non potest*: the *omne … non* scope is kept in the English order ("Not only everything which is said to be possible cannot be of contraries"), the sense being "not every possible can", as ⟦s40⟧ states; no repair.
  - 0084 ⟦p2⟧⟦s2⟧ *hunc secundum nos expositionis sumimus laborem*: *secundum* read as the ordinal with *laborem* ("this second labour of exposition", the editio secunda), not the preposition.
  - 0084 ⟦s5⟧ *ut ipsa quoque potestas aequivocum est*; ⟦s7⟧ *dicitur eo quod agere non prohibetur a potestate possibilitas nominatur* (two finite verbs run together; = plate); ⟦s30⟧ *Restat igitur ut quoniam … esse possibile.* and ⟦s59⟧ *Quae vero nos distulimus, ut doceremus immobilia esse divina.* and ⟦s63⟧ *Ergo quae neque generantur … permutantur.* (no main clause; = plate): each rendered word for word, fragments kept.
  - 0084 ⟦s20⟧ *non aequivoca est, sed genus*; ⟦s28⟧ *sub ea pluralitate* "under that plurality" (= plate).
  - 0084 ⟦s56⟧ the gloss chain *partem suam, id est speciem, id est id quod est universale, id est genus sequitur*: all three *id est* kept.
  - 0084 ⟦s63⟧ *nec de Deo aliquid intelligi fas est* "nor is it right that anything be understood of God" (= plate), as printed.
  - 615A (0083 ⟦s32⟧) *in his quidem* = TEI: ours p313 shows *bis* (a worn *h*), w3 p314 and w2 p308 *his*. Crux only, no patch.
  - 614C (0083 ⟦s20⟧) *potestatem, dum aqua sit*: ours p312 shows a semicolon (600 dpi), w3 p313 a plain comma = TEI: a comma with a speck (worn-mark rule), crux only.
- **Worn and stray marks (TEI kept):** 612C *Dubitabit autem , inquit* (a low mark after *autem*, TEI none); 612A a tick under *velit esse*; 613A *non·esse*; 616B lemma *ambulabile 'est*; 617C *duo. sint*; 618D *enim 'est*; marginal blots at 613A and 619A (not note keys).
- **Lemma differences (against 7771; for the print edition):**
  - 611B (0082 ⟦p1⟧) vs 7771 0029 ⟦p8⟧: 7770 *si ad illud quod **est** necessarium esse**,** possibile* (7771 *quod necessarium esse**.** possibile*); *necesse **est** ipsum dicere* (7771 *necesse **esse est***); *At vero rursus idem* (7771 *rursus, idem*); *incidi**,** et non incidi**,** et esse**,** et non esse* (7771 no commas but one). English "it is necessary that he himself say" (7771's "it must needs be").
  - 613B (0083 ⟦p1⟧) vs 7771 0029 ⟦p10⟧: 7770 *non omne possibile vel esse vel ambulare* (7771 commas); ***Ac** primum* (7771 *At*); *irrationabilem**. Ergo*** and *sunt**. Irrationabiles*** (7771 one sentence with commas); *calefacere et non calefacere* (7771 comma); *dicuntur* (7771 *dicantur*). 7771's English otherwise kept.
  - 616A–B (0084 ⟦p1⟧) vs 7771 0030 ⟦p2⟧: 7770 *aequivoc**ae*** "equivocal" (7771 *aequivoce* "so equivocally"); *non **simpliciter*** (7771 *non **similiter***); *verum est ut in actu* (7771 comma); *quoniam jam est actu quod* (7771 *est jam actu, quod*); *forsan ambulabit* (7771 *forsitan*); *in mobilibus solis est potestas, illa vero, et in immobilibus* (7771 *in solis mobilibus … potestas. Illa vero et immobilibus*); *In utrisque **autem*** (7771 *vero*); *non impossibile **esse** ambulare, vel esse* (7771 *est*); ***et quod ambulantia, et agit*** (7771 *et quod ambulat jam et agit*: the `[cj:]`); *Sic **ergo*** (7771 *igitur*); *alterum autem **dicere** verum est* (7771 no *dicere*); *sequitur posse esse* (7771 *consequitur*). 7771's English kept where the words agree ("in general", "is followed by can be, but not altogether").
  - Boethius's quotations inside 0082–0084 (rendered as printed): 612C ⟦s18⟧ *si illud quod est necessarium esse, possibile esse sequitur* (no *ad*; *sequitur*); ⟦s19⟧ *contradictio consequitur* (lemma *sequetur*); 612D ⟦s21⟧ *si quis non hanc dicat esse contradictionem* (order); ⟦s24⟧ *Rursus videtur idem esse possibile incidi et non incidi* (no *At vero*, no *et esse et non esse*); ⟦s27⟧–⟦s28⟧ *erit necesse esse contingens non esse*; 614C ⟦s26⟧ *non omne possibile vel esse, vel ambulare, opposita valet* (no *et*); 615C ⟦s38⟧ *alia vero possunt quaedam opposita, etiam secundum irrationabiles potestates* (paraphrase); 615D ⟦s40⟧ *Sed hoc **quidem** idcirco … **nec** quaecunque* (lemma no *quidem*, *neque*); 618B ⟦s41⟧ *et hoc partitur* interposed, *quoniam **jam** ambulat*; ⟦s45⟧ *Illud vero quod forsitan aget* (no *quoniam*), *quoniam ambulabit* (no *forsan*); ⟦s50⟧ *In utrisque **vero** … vel esse quod ambulat jam et quod agit et ambulabile* (7771's reading); ⟦s53⟧ *Sic **igitur*** (7771's word); 618D–619A ⟦s56⟧ *partem **suam*** and *sed non, inquit, **omne*** (lemma *omnino*): "not, he says, all". In each, 7771 agrees with the lemma or with the quotation in a way that is no witness against this lemma except at *ambulat jam* (the `[cj:]` above).
- **Terms (glossary rows added):** *potestas* "power" / *potentia* "potency" (0083 ⟦s44⟧ *contrariorum esse potentia* "be in potency of contraries", beside *potestas* throughout: kept apart, ruled); *possibilitas* "possibility"; *aequivocus; aequivoce* "equivocal; equivocally" (§0); *opposita valere / posse* "to be capable of opposites" / "can (do) opposites" (7771 "is capable of the opposites too" for *et opposita valet*); *calefactibilis* "capable of heating" (7771); *calefacere* "to heat", *frigefacere* "to make cold", *frigescere* "to grow cold", *humectari* "to be moistened"; *rationabilis / irrationabilis* "rational / irrational"; *irrationabiliter* "irrationally"; *rationabilitas* "rationality"; *mobilis / immobilis* "movable / immovable" (7771); *ambulabilis* "walkable" (7771); *actus; actu; in actu* "act; in act"; *migrare* "to migrate", *transire* "to pass", *verti* "to be turned"; *subjectum* "subject"; *corporalis / incorporalis* "corporeal / incorporeal", *corporeus* "bodily"; *corruptibilis* "corruptible"; *divinus* "divine"; *motus* "motion" (*sex motus species* "six species of motion"; *Praedicamentorum liber* "the book of the *Predicaments*", predicament ruling; *Physica* "the *Physics*"); *incommodum; incommoda* "a disadvantage; disadvantages"; *incongruus* "incongruous" (§0 2391); *ambiguitas* "ambiguity"; *ambigere* "to be in two minds"; *adminiculari* "to prop up"; *disgregare* "to disjoin"; *compensare* "to make up"; *astruere* "to establish"; *libare* "to sample"; *memoriter* "from memory"; *integra consequentia* "a sound consequence".
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - *animus*: 1 site, "mind" (614B 0083 ⟦s17⟧ *animi ratione vel appetentia*); logged in §0. *anima*, *mens*: none.
  - *non omnino*: **616B lemma (0084 ⟦p1⟧⟦s6⟧) *sequitur posse esse, sed non omnino*** "but not altogether" (by sense: not every possibility follows the necessary, as ⟦s34⟧ *sed non omne* and ⟦s56⟧ *sed non, inquit, omne* gloss it; 7771's English the same). *omnino*: 616B lemma ⟦s2⟧ and 618B ⟦s41⟧ *et omnino possibile est esse* "and in general" (7771); 616C ⟦s6⟧ *nihil omnino prohibet* "nothing at all prevents"; 618D ⟦s53⟧ *simpliciter et universaliter atque omnino praedicare* "altogether"; 619A ⟦s61⟧ *tanquam si omnino sex sint* "as if there were altogether six"; 619B ⟦s64⟧ *ea omnino non esse mobilia* "they are not at all movable".
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0082–0084 (44, 66, 88 tokens) is identical in sequence to the Latin; checked by script. Band letters on the plate stand level with the TEI anchors (611C beside *dicat*, 612B, 612C, 612D, 613B–D, 614B–D, 615B–D, 616B–D, 617B–D, 618B–D, 619B–C): positional, no patch.
- **Negations:** every *non/nec/neque/nihil/nullus/nunquam/ne/minime* counted per sentence by script against the English (outside the markers); the counts agree in every sentence (the two differences, 0084 ⟦p2⟧⟦s36⟧ *nihilque* and ⟦s62⟧ *nullam*, are forms the script does not count on the Latin side). Read closely against the lemmata and the argument: 0082 lemma ⟦s1⟧–⟦s4⟧ against 7771; ⟦p2⟧⟦s2⟧–⟦s5⟧ (the two horns), ⟦s8⟧–⟦s15⟧ (*non possibile esse* / *possibile non esse* / *possibile esse non esse* kept distinct in every sentence), ⟦s19⟧–⟦s23⟧ (*fieri non potest ut non possibile sit*; *ut possibile sit non esse*), ⟦s27⟧–⟦s28⟧; 0083 lemma ⟦s1⟧–⟦s6⟧ against 7771, ⟦p2⟧⟦s1⟧ (cj), ⟦s2⟧–⟦s9⟧ (*Neque … omne … et possibile est non esse*; *non est possibile ut non calefaciat*), ⟦s12⟧–⟦s14⟧, ⟦s19⟧ (*non omnis … opposita non potest*: both negatives), ⟦s21⟧–⟦s23⟧, ⟦s26⟧–⟦s31⟧ (*non omne possibile* scope, kept against Boethius's warning in ⟦s27⟧), ⟦s36⟧–⟦s45⟧; 0084 lemma ⟦s1⟧–⟦s6⟧ against 7771, ⟦p2⟧⟦s6⟧–⟦s7⟧ (*non quoniam … sed quoniam … nihil impedit*), ⟦s11⟧–⟦s14⟧ (*nunquam*, *Neque … non egit*, ⟦s13⟧ the three negatives), ⟦s23⟧–⟦s29⟧ (*nunquam relinquit*; *non necessaria*; *non impossibiles*; *ne in hac quidem*), ⟦s32⟧–⟦s36⟧, ⟦s46⟧, ⟦s51⟧–⟦s57⟧, ⟦s62⟧–⟦s64⟧.
- **New markers:** two `[cj:]` (613C–D *consentiret*; 616B lemma *ambulantia*), one `[sic:]` (613B *Aristoteles*). No `[d:]`. Six pending patches (P187–P192).
- **For the blind read:** 0083 ⟦p2⟧⟦s1⟧ cj; 0084 ⟦p1⟧⟦s4⟧ cj; 0082 ⟦s29⟧ sic (question above); 0084 ⟦s13⟧ *ut nunc non caleret* (question above); 0083 ⟦s1⟧ *Non vere illud metuit*; ⟦s27⟧ *ambulat potest*; ⟦s41⟧ *omne … non* scope; 0084 ⟦s7⟧, ⟦s30⟧.
- **Owed to stint 27:** p315 from the 619C lemma *Et est quidem fortasse principium quod necessarium* (left column) and the whole right column (col. 620, with the *Necesse esse / Non necesse esse* table). The p315 entry here covers 619A–619C to *memoriter subjicit dicens :*; p315's foot strip has been read (no notes).

- **Orchestrator rulings 2026-12-22, stint 26:** 613B *Aristoteles verbis*: `[sic:]` REMOVED, crux only — a real form in the wrong case is the person/number/case-slip class (C13), not a non-word; the English gives "Aristotle's". 617A *Neque ignis ut nunc non caleret, aliquando non caluit*: crux only, all three negatives rendered; named for the blind read (the doubled-negative class needs the argument reversed, and here the main clause's sense survives). P192 (618C stop → colon at an ⟦s⟧ boundary) ACCEPTED: one character, stamps unchanged, P178 rule.

## Stint 27 (chunks 0085–0089; 619C–627D; 3,825 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p315 from the 619C lemma *Et est quidem fortasse principium* (left column) and the whole right column (col. 620, with its table) (stint 26 read p315 above the lemma), p316 (621/622), p317 (623/624), p318 (625/626), and p319's left column to 627D *ex quibus est ipsa fallacia.* Corners read on every page (619/620, 621/622, 623/624, 625/626, 627/628). Second witnesses at every site in question: w3 (first printing) p316–p320, (col+13)/2 holds; w2 (second printing) p309 = 619/620, **621/622 ABSENT** (w3 p317 the only second copy for p316), (col−3)/2 p310–p312 holds. 600 dpi at 620A *consquentiae* (ours, w2) and 624B *nonunt* (ours). **No foot-of-page note on any page, 315–319, on any layer.** No Greek (Latin grep: zero Greek characters). No figure. Record: `data/briefs/7770-PLATE-READS-AA.json`.

- **Head (end of 0085, 621C):** *QUAE MAGIS APTAE ENUNTIATIONES CONTRARIAE DICANTUR.* is printed in centred small capitals at 621C in the left column, directly above the italic lemma *Utrum autem contraria sit* (ours p316; w3 p317), exactly where the TEI sets it (the last `## ` line of 0085, before 0086's lemma). STANDING HEADS ruling: translated, "## WHICH ENUNCIATIONS ARE MORE APTLY CALLED CONTRARY." (*aptae* agrees with *enuntiationes* and is predicative with *contrariae dicantur*; the English carries it adverbially, "more aptly called contrary", rather than "which more apt enunciations"). No patch. This is the last of the 19 real heads; it was not in 7771's setting.
- **Table 620A (0085 ⟦p3⟧–⟦p4⟧):** the plate (ours p315; w3 p316 and w2 p309 the same) prints two rows, two roman columns, centred in the right column below *sintque consquentiae hoc modo :*: *Necesse esse. | Non necesse esse.* / *Non possibile non esse. | Possibile non esse.* Every cell = TEI, polarity included: each column pairs a necessity proposition with the possibility proposition that consents with it (*necesse esse* ↔ *non possibile non esse*; *non necesse esse* ↔ *possibile non esse*), as ⟦p5⟧⟦s2⟧–⟦s3⟧ spell out. The TEI carries the rows as two paragraphs (⟦p3⟧, ⟦p4⟧), not list items; the English keeps paragraphs, one per printed row, cells ` | ` (0051 setting): "Necessary to be. | Not necessary to be." / "Not possible not to be. | Possible not to be."
- **`[cj:]` 623A lemma (0087 ⟦p1⟧⟦s3⟧)** *Quare considerandum est quae opinatio **vera, falsae** opinationi contraria sit, utrum negationis, an certe ea quae contrariorum esse opinatur.* Ours p316 and w3 p317 alike (w2 lacks the leaf). 7771's lemma (0032 ⟦p1⟧⟦s4⟧) has *quae opinio **falsa** opinioni **verae** contraria sit*. The two candidates the lemma names (the opining of the negation, that of the contrary) are the FALSE opinions (the lemma's own next sentence: *alia vero falsa … alia quod malum est: quaenam ergo harum contraria est verae?*; Boethius ⟦p2⟧⟦s8⟧–⟦s12⟧ *contra eam duae falsae … quaerendum est quae magis sit contraria verae*). As printed the sought member is called true and the thing it opposes false: the truth-values are reversed against 7771 and against the lemma's own question. Lemma polarity reversed against 7771 (the C14 ruling's class), here truth polarity rather than a particle. Form: `[cj: *vera, falsae*; read *falsa, verae*, "false, to a true"]`, bracket after "a false"; English keeps the printed words: "which opining, true, is contrary to a false opining". ⚑ **For the orchestrator:** the C14 lemma class has so far been negation/privation; this applies it to a *verus/falsus* interchange. If ruled crux only, delete the bracket; nothing else changes.
- **`[cj:]` 624A (0087 ⟦p2⟧⟦s23⟧)** *Nam qui negationem ponit, id quod est **dicit esse**; qui vero privationem, id quod non est dicit esse.* All three copies (ours p317, w3 p318, w2 p310). ⟦s22⟧ says the two propositions are used *alio modo* even where they signify alike, and ⟦s19⟧–⟦s20⟧ have just set the two acts apart (*cum bonum negatur … Cum vero malum ponitur*): the negation says of what is that it is NOT (*bonum non est*), the privation says that what is not is (*malum est*). As printed the negation "says that what is, is", which is the true affirmation, and the contrast collapses (both members *dicit esse*). Compare 626D 0089 ⟦s26⟧ *quae negat id quod est*. A dropped negative the argument requires (polarity by effect, 490D class). Form: `[cj: *dicit esse*; read *dicit non esse*, "says is not"]`; the English keeps "says that what is, is".
- **`[cj:]` 624D (0088 ⟦p2⟧⟦s9⟧)** *Hoc autem modo hujusmodi opiniones **contrariae esse possunt**, quae de eadem quodammodo affectione animi proficiscuntur, id est opiniones cognoscentes quidquam quod verum est.* All three copies (ours p317, w3 p318, w2 p310). ⟦s7⟧–⟦s8⟧ have just said that opining good good and bad bad is not contrary, *utraeque enim verae sunt*, and that contrariety is known by truth and falsity; ⟦s10⟧ draws the conclusion *Non igitur … statim necesse est subsequi … contrarietatem*. "In this manner opinions can be contrary which … are opinions cognizing something true" asserts of two true opinions from the same affection of the mind exactly what the paragraph denies of them. A dropped negative the argument requires (polarity by effect). Form: `[cj: *contrariae esse possunt*; read *contrariae esse non possunt*, "cannot be contrary"]`; the English keeps "can be contrary". ⚑ For the blind read: *Hoc … modo* might be taken as "only in this manner", but the defining clause (*cognoscentes quidquam quod verum est*) names the class that cannot be contrary, so I fired.
- **Pending patches P193–P196 (§2):** P193 620A *consquentiae* → *consequentia* (E11, w2); P194 621C lemma *en* → *an* (digitization); P195 624B *nonunt* → *ponunt* (worn in both first-printing copies, w2 clear: E11); P196 626A *per vagatum* → *pervagatum* (clear first-printing division that does not construe; w2 joins: E11, ⚑ alternative `[cj:]` named in §2). The English follows the patched reading at each, no marker.
- **Cruces (no marker):**
  - 621A (0085 ⟦p2⟧⟦s14⟧) *ut numerus infinitus Crescere enim numerus potest in infinita*: no stop before the capital *Crescere* (ours p316, w3 p317; = TEI). Rendered with no mark supplied: "as infinite number For number can grow into infinite things".
  - 620A–B (0085 ⟦p5⟧⟦s2⟧) *quod esse aliarum propositionum vel non esse secundum consequentiam [0620B] consensum constitueret* (= plate): two accusatives (*esse … vel non esse* and *consensum*) with no conjunction; rendered "which would establish the to be or not to be of the other propositions according to the consequence, [0620B] an agreement" (the comma is ours, to keep *consensum* from reading as governed by *secundum*).
  - 620B (⟦s3⟧) *quae scilicet non esse denuntiat (tollit enim possibile quod nondum est)*: literal, "which namely announces not to be (for it takes away the possible which is not yet)".
  - 620D (⟦s8⟧) *erunt etiam potestate … priora* and the lemma 619C ⟦s4⟧ *potestate priora sunt*: *potestate* read as the ablative of comparison ("prior to power"), as ⟦s10⟧ *posterior est potestate* and ⟦s14⟧ *prior vero eadem potestate*.
  - 621A (⟦s13⟧) *generosius* "more excellent", kept apart from ⟦s11⟧ *nobilius* "nobler".
  - 622B (0086 ⟦s10⟧) *universale esse dubium inter universalem affirmationem privatoriam, et universalem negationem, quae esset opposita contrariae* (= plate): rendered "that the doubt is universal between …, which would be opposed to the contrary" (*contrariae* dative; the sense, which of the two is the contrary opposed to the universal affirmation, is compressed).
  - 622D (⟦s16⟧) *proxime efficaciusque destruat ac perimat*: superlative and comparative kept ("most nearly and more effectively"); *destruere* "pull down" at this one doublet so that *perimere* keeps the house "destroy" (stint 22); logged as a departure from §0's *destruere* "destroy" for this site only.
  - 622D lemma (0087 ⟦s2⟧) *sed ea quae est dicta negatio* (7771 *quae dicta est, negatio*): "but that which is the negation spoken of".
  - 622D lemma (⟦s3⟧) *an certe ea quae contrariorum esse opinatur* (7771 *contrarium esse*): genitive plural as printed, "that which opines to be of contraries".
  - 623A (0087 ⟦p2⟧⟦s1⟧) *Haec est investigatio? quae magis sit …*: the question mark is printed (all copies, = TEI) and kept: "This is the investigation? which is more contrary …".
  - 623B (⟦s5⟧) *quod in his fuerit repertum, ad voces rationabiliter transferatur*: jussive, "let what has been found in these be transferred reasonably to utterances" (no *ut* printed).
  - 623B (⟦s7⟧) *Quod si illud magis non repererit*: no expressed subject (= plate); "But if it will not have found that more".
  - 623D (⟦s16⟧) *In contrariis igitur **immedietas** idem privatoria affirmatio quod negatio valet*: *immedietas* on all three copies; a real noun that leaves the sentence with two nominatives (*immediatis* "in immediate contraries" expected, cf. ⟦s15⟧ *immediata*, 624B ⟦s26⟧ *in immediatis contrariis*). Merely odd, a real word (C14 limits): crux only, rendered "In contraries therefore immediacy the privative affirmation is worth the same as the negation". For the blind read.
  - 624B (⟦s26⟧) a long anacoluthon (*quoniam … dicunt, qui … ponunt, et qui negationem secundum quam contraria magis est propositio, utrumne …*), = plate: the *qui … et qui* clauses moved before their verb in the English ("since those who posit … do not say …"), nothing supplied.
  - 0087 ⟦s21⟧ *ut Aristoteli videtur* "as seems good to Aristotle".
  - 625B (0088 ⟦s17⟧) Boethius's quotation *eadem fortasse est* against the lemma's *eadem est fortasse opinio*; 625B ⟦s24⟧ *Sunt autem, inquit, ista contraria* against the lemma's *contraria ista*: each rendered as printed.
  - 625C (⟦s26⟧) *poterunt non esse contrariae* "they will be able not to be contrary" (the *non* with *esse*, not "cannot").
  - 625D (0089 ⟦s4⟧) *illa tota infinitas **propositionem** uni propositioni contraria esse non poterit*: accusative on the plate (ours p318; w3, w2 the same), where the genitive *propositionum* is expected. A case slip (613B ruling class): crux only, rendered with the sense, "that whole infinity of propositions".
  - 626B (⟦s15⟧) *si quis hoc esse bonum quod non est bonum putet*: rendered "if anyone thinks the good to be this which the good is not" (the examples that follow are attributes the good lacks).
  - 626B–C (⟦s17⟧) *ut non putet bonum neque malum esse id quod non est, neque expetendum esse id quod in se habet*: as printed, the third opiner does not think the good either bad (which it is not) or desirable (which it has); one might expect the second member to name the second error (*non expetendum*), but read as "he does not think about the attributes at all, false or true" the clause construes and nothing is reversed: crux only, rendered "so that he does not think the good either to be bad, which it is not, or to be sought, which it has in itself". The sentence ends without an apodosis (= plate). For the blind read (polarity-adjacent).
  - 626C (⟦s22⟧) *Neque enim aliqua per id effici possunt*: "For neither can some things be effected through that" (one expects *multa*; = plate).
  - 626D (⟦s27⟧) *confusionem non minimam fecit*: litotes, rendered "made a confusion not the smallest" (not "not the least", which English hears as "none").
  - 627A (⟦s29⟧) *opiniones veris opinionibus **opponendum** esse contrarias*: gerund where the gerundive *opponendas* is expected (= plate); rendered by sense, "opinions … are to be opposed as contrary to true opinions".
  - 627A (⟦s33⟧) *Ergo cum non fuerit id quod fuit tunc gignitur*: literal, "when that which was has not been, then it is begotten".
  - 627B (⟦s38⟧) *et caeterae generationes ex **generationibus** potius proficiscuntur*: all copies; the examples (*ex non dulci*, *ex non albo*) want "from negations / privations". A real word: crux only, rendered "from generations". For the blind read.
  - 627B–C (⟦s39⟧) *dubium non est quin negationis opinatio magis contraria sit **ei opinioni** quae contrarium aliquid in arbitratione confirmat*: as printed the negation's opining is "more contrary to that opinion which confirms something contrary", where the argument concludes that it is more contrary to the TRUE opinion than the contrary-asserting one is (one expects *quam ea opinio*). The thesis (the negation is the more contrary) survives; the comparison's second term is misconstrued. No particle, no lemma: crux only, rendered literally. ⚑ For the blind read / orchestrator: if the paraphrase-misnames-its-own-argument class reaches a misbuilt comparison, the form would be `[cj: *ei opinioni*; read *quam ea opinio*, "than that opinion"]`.
  - 627C (⟦s42⟧) *neque quaecunque non esse quod est* (no verb, as in the lemma 625D ⟦s2⟧): the ellipsis kept, "nor whatever that what is, is not" (7771's English supplies "opine"; not supplied here). ⟦s42⟧ quotation *opinatur* (lemma *opinantur*).
  - 627C (⟦s43⟧) *Cur autem ista non opinantur contrariae*: deponent, "why these do not opine as contraries".
  - 627D (⟦s46⟧) *Omnis enim … generatio ex eo quod non est id quod fuit*: verbless (= plate), kept.
  - 0089 ⟦s19⟧ *Possumus enim per multa colligere falsa* "we can gather through many things false things": *colligere* non-inferential (logged against the "to infer" ruling, as 579A).
- **Worn and stray marks (TEI kept):** 619C lemma *consequen'ia* (worn t); 620A *consquentiae* (stray mark over *n*: P193); 621A *Nibii* (= *Nihil*), *nnnquam*; 622A *ut d ctum*; 623D *privatoria .affirmatio* (stray point); 624B *no-|nunt* (P195).
- **Lemma differences (against 7771; for the print edition):**
  - 619C (0085 ⟦p1⟧) vs 7771 0030 ⟦p4⟧: 7770 *quod necessarium est**,** et quod non necessarium est**,** omnium* (7771 no commas). 7770's lemma continues with four more sentences (*Manifestum est autem … sed potestate solum*) which 7771's lemma at this point lacks. English otherwise 7771's ("the consequents of these").
  - 621C (0086 ⟦p1⟧) vs 7771 0032 ⟦p1⟧⟦s1⟧–⟦s2⟧: 7770 *contraria **sit*** (7771 *est*); *et oratio **orationi*** (7771 *et oratio,*); *ut quae dicit, **quoniam** omnis homo* (7771 *ut quae dicit omnis, homo*); *en* (TEI; plate *an* = 7771: P194); *Callias injustus est, quaenam harum contraria est?* one sentence with a question mark (7771 two sentences, stops).
  - 622D–623A (0087 ⟦p1⟧) vs 7771 0032 ⟦p1⟧⟦s3⟧–⟦s6⟧: 7770 *ei quae est, omnis homo injustus* (7771 *injustus est*); *sed ea quae **est dicta** negatio* (7771 *quae dicta est, negatio*); ***opinatio vera, falsae opinationi*** (7771 *opinio falsa opinioni verae*: the `[cj:]`); *contrari**orum** esse* (7771 *contrarium*); *Dico autem hoc modo**:** Est* (7771 comma); *boni, quoniam bonum est**;** alia* (7771 stop); *alia **quod** malum est**:*** (7771 *alia quoniam malum est,*); *contraria est verae**?** Et si est una secundum quam contraria?* (7771 one sentence, no question marks).
  - 624B–C (0088 ⟦p1⟧) vs 7771 0032 ⟦p3⟧: 7770 *eadem **est fortasse opinio et vera*** (7771 *eadem fortasse opinio est et vera*); *Sunt autem **contraria ista*** (7771 *ista contraria*). English "the same is perhaps the opinion, and true", "But contraries are these".
  - 625C–D (0089 ⟦p1⟧) vs 7771 0032 ⟦p5⟧: 7770 *Si ergo **est** boni quoniam **est bonum** opinatio* (7771 *Si ergo boni, quoniam bonum est, opinatio est*); *alia vero quoniam non est bonum, est vero et alia* (7771 a stop after *bonum*); *aliquid aliud* (7771 *aliud aliquid*); *neque potest esse. Aliarum* (7771 the same division); *quod est (infinitae …)* (7771 a stop before the parenthesis); ***est** fallacia* order (7771 *fallacia est*); *ex oppositis vero sunt generationes, quare* (7771 a stop before *Quare*).
  - Boethius's quotations: 623D ⟦s12⟧, 624B ⟦s25⟧ *Et si est una, secundum quam contraria?* (comma, unlike the lemma); 625B ⟦s15⟧ *contrariorum sint* (lemma *sunt*); 627C ⟦s41⟧ *Si ergo, inquit, est boni, quoniam bonum est opinatio* (*bonum est* order); ⟦s42⟧ *quod non est neque potest esse* (no comma), *opinatur* (lemma *opinantur*); 627D ⟦s44⟧ *In quibus est, inquit, fallacia*. Each rendered as printed.
- **Terms:** no new §0 rows. Used: *opinio* "opinion" / *opinatio* "opining" (kept apart, 7771); *opinari* "to opine", *arbitrari* "to judge", *putare* "to think", *suspicari* "to suspect"; *perimere* "to destroy" (stint 22), *oppugnare* "to assail", *destruere* "to pull down" (one site, above); *privatorius* "privative"; *medietas* "middle" (stint 9 second sense), *immediatus* "immediate", *immedietas* "immediacy"; *fallacia* "deceit" (7771); *generatio* "generation", *gigni* "to be begotten", *genitum / ingenitum* "begotten / unbegotten"; *detrimentum* "loss"; *permutatio* "change"; *infinitas* "infinity", *finitus / infinitus* "finite / infinite", *definitus* "definite", *definito modo* "in a definite manner"; *contrarie* "contrarily" (named as a word in quotation marks at 625C); *contrarietas* "contrariety"; *prolatio* "proffering"; *motus animi* "motion of the mind"; *affectio animi* "affection of the mind"; *mendacior* "more lying" (*mendacium* "falsehood"); *integerrima falsitas* "the most entire falsity"; *bonitas* "goodness"; *essentia* "essence"; *expetendus* "to be sought"; *vitabilis* "to be avoided"; *usurpare* "to use" (as 0083); *numerositas* "multitude" (§0 stint 19); *sempiternus* "everlasting"; *remigrare* "to migrate back"; *nobilius* "nobler", *generosius* "more excellent"; *subintelligere* "to understand beneath"; *in Praedicamentis* "in the *Predicaments*" (ruling), *in Categoriis* "in the *Categories*" (the title as printed, C13 *categoria* ruling); *consensus* "agreement"; *consequentia* "consequence", neuter plural "consequents" (lemma 619C, P193).
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - *animus*: 4 sites, all "mind" (623D, 624A, 624B, 624D); *anima* 1 "soul" (622D lemma); *mens* 1 "mind" (621D). Logged in §0.
  - *non omnino*: 1 site, 624B 0087 ⟦p2⟧⟦s26⟧ *Non enim dicit quod **omnino** negatio et privatio unum sunt, sed in his in quibus idem sunt* "For he does not say that negation and privation are altogether one, but in those in which they are the same" (by sense: "not altogether", not "not at all", since the same sentence grants they are one in immediate contraries). No other *omnino*.
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0085–0089 (0085 5/37/8, 0086 2/17/5, 0087 2/32/6, 0088 2/30/5, 0089 2/50/9) identical in sequence to the Latin; checked by script. Band letters on the plate stand level with the TEI's anchors (619D at *apponit*, 620B–D, 621B–C, 622A–D, 623A–D, 624A–D, 625A–D, 626A–D, 627A–C): positional, no patch.
- **Negations:** every *non/nec/neque/nihil/nullus/nulla/nunquam/ne/nisi/minime/nondum* counted per sentence by script against the English (outside the `[cj:]` brackets); the counts agree in every sentence but four, each a form the script does not pair (0087 ⟦s26⟧ the TEI *nonunt*; 0089 ⟦s17⟧ *non putet … neque … neque* → "does not think … either … or"; ⟦s21⟧ and ⟦s39⟧ *nisi* → "except"). Read closely against the lemmata, the 620A table and the argument: 0085 lemma ⟦s1⟧ against 7771, ⟦s6⟧ *nunquam … sed potestate solum*; ⟦p2⟧⟦s2⟧ *ut non potius … sed*; ⟦s7⟧ *quae sempiterna non sunt*; ⟦p5⟧⟦s2⟧–⟦s3⟧ (each consent checked against the table: *necesse esse* ↔ *non possibile non esse*, *non necesse esse* ↔ *possibile non esse*; *non esse possibile ut non sit*; *nondum*; *sine ulla dubitatione*); ⟦s6⟧–⟦s9⟧ (*non veniunt*, *nunquam reliquerint, neque … neque*, *nullae sunt potestates*); ⟦s14⟧–⟦s19⟧ (*nunquam actus*, *nunquam est infinitus*, *non actu*, *Nihil*); ⟦s20⟧ *non ita putandum*; 0086 lemma (*nullus homo justus est*, *Callias justus non est*); ⟦s2⟧ *non ignoratur*; ⟦s6⟧ *non possunt*; ⟦s7⟧ *nullus ignorat … nisi … fieri non potest*; ⟦s8⟧ *non secundum eum modum … sed*; ⟦s10⟧ *non oportet*; ⟦s11⟧ *non hoc … sed*; ⟦s13⟧ *non solum … sed ne … non erant contrariae*; ⟦s15⟧ *Nec solum*; 0087 lemma ⟦s2⟧ *neque … nec … sed*, ⟦s4⟧ *bonum non est*; ⟦p2⟧⟦s4⟧ *Neque … non prius*; ⟦s7⟧ *magis non repererit*; ⟦s10⟧ *bonum non esse*, *non bonum*; ⟦s12⟧–⟦s14⟧ *nulla medietas*, *non ejusdem*; ⟦s17⟧–⟦s18⟧ *non idem*, *Neque … non esse bonum*; ⟦s21⟧ *non idem*, *nihil … discrepet*; ⟦s23⟧ (cj); ⟦s26⟧ *Non … omnino*, *non secundum unum motum*; 0088 ⟦s4⟧ *Neque*, ⟦s6⟧ *non sunt*, ⟦s7⟧ *Neque*, ⟦s9⟧ (cj), ⟦s10⟧–⟦s11⟧ *Non … non est*, ⟦s14⟧ *si non*, ⟦s15⟧ *non oportere … sed*, ⟦s17⟧ *non sibi … sed*, ⟦s22⟧ *Nec*, ⟦s24⟧ *non in eo*, ⟦s26⟧ *non de una … non esse*; 0089 lemma ⟦s1⟧–⟦s2⟧ (*non est bonum*, *quod non est, neque potest esse*, *nulla … neque … neque … non esse quod est*), ⟦p2⟧⟦s4⟧ *non poterit*, ⟦s6⟧ *non solum … non infinita*, ⟦s10⟧–⟦s12⟧, ⟦s15⟧–⟦s17⟧, ⟦s19⟧–⟦s22⟧ (*nullus*; *non esse*; *nisi semel non potest*; *Neque … non esse bonum … non est … non habere*), ⟦s24⟧, ⟦s26⟧ (*negat … negat … non habet*), ⟦s27⟧ *non recto … non minimam*, ⟦s28⟧ *non debere*, ⟦s31⟧ *nisi … non potest*, ⟦s33⟧–⟦s35⟧, ⟦s37⟧–⟦s39⟧ (*non fit ex albo, sed ex non dulci*; *non … nisi*; *dubium non est*), ⟦s41⟧–⟦s43⟧, ⟦s46⟧.
- **New markers:** three `[cj:]` (623A lemma *vera, falsae*; 624A *dicit esse*; 624D *contrariae esse possunt*). No `[sic:]`, no `[d:]`. Four pending patches (P193–P196).
- **For the blind read:** 0087 ⟦p1⟧⟦s3⟧ cj (question above); ⟦p2⟧⟦s23⟧ cj; 0088 ⟦p2⟧⟦s9⟧ cj; 0087 ⟦s16⟧ *immedietas*; ⟦s26⟧ anacoluthon; 0085 ⟦p5⟧⟦s2⟧ *consequentiam consensum*; 0086 ⟦s10⟧ *universale esse dubium … opposita contrariae*; 0089 ⟦s13⟧ P196 *pervagatum*; ⟦s17⟧ *neque expetendum* (polarity-adjacent); ⟦s38⟧ *ex generationibus*; ⟦s39⟧ *ei opinioni* (question above).
- **Owed to stint 28:** p319 from the 627D lemma *Si ergo quod bonum est, et bonum, et non malum est* (left column foot, chunk 0090) and the whole right column (col. 628, with the inline bracket *[F. quae vera]* at 628C, Migne's own conjecture: Pattern 19 / tier ruling, translated in brackets). The p319 entry here covers 627A–627D to *ex quibus est ipsa fallacia.*; p319's foot strip has been read (no notes).

## Stint 28 (chunks 0090–0092; 627D–635D; 3,814 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p319 from the 627D lemma *Si ergo quod bonum est* (left column foot) and the whole right column (col. 628) (stint 27 read p319 above the lemma), p320 (629/630), p321 (631/632), p322 (633/634, with both tables), and p323's left column (635A–D) to *nec quidquam in ordine fallitur.* Corners read on every page (627/628, 629/630, 631/632, 633/634, 635/636). Second witnesses at every site in question: w3 (first printing) p320–p323, (col+13)/2 holds; w2 (second printing) p312 (627/628), p313 (629/630), p314 (631/632), p315 (633/634), (col−3)/2 holds. **No foot-of-page note on any page, 319–323, on any layer.** No Greek (Latin grep: zero Greek characters). No figure. Record: `data/briefs/7770-PLATE-READS-AB.json`.

- **Migne's inline conjecture 628C (0090 ⟦p2⟧⟦s12⟧)** *Falsa enim propositio quae illi verae contraria est, quae [F. quae vera] secundum se est, magis falsa est quam ea quae eam veram perimat, quae secundum accidens est.* The bracket is printed in the running text, roman, between *quae* and *secundum*, on all three copies (ours p319; w3 p320; w2 p312, the second printing keeps it). TEI = plate. Migne's own apparatus (CLAUDE.md "Migne's conjecture notes", Pattern 19): not ours, no `[cj:]`/`[sic:]`. ⚑ **Form in the English: "[perhaps: which true]"**, translated and kept in square brackets at the same point, per the tier ruling of 2026-12-04 (`BOETHIUS-TIER-C-BRIEF.md` "Orchestrator rulings during the run": Migne's inline brackets TRANSLATED, as 7773 "[perhaps: they are pronounced]", 7778 1068B *[F. esse]* "[perhaps: to be]", 7781 "[perhaps: rightly]", 7787 "[perhaps: they are pronounced]"). The stint prompt asked for the bracket verbatim, *[F. quae vera]*, "as earlier works carry *[F. esse]*, *[F. recte]*"; those works in fact carry the translated form, so I followed the written ruling and flag it: if the orchestrator wants it verbatim, replace "[perhaps: which true]" with "[F. quae vera]" in 0090 ⟦p2⟧⟦s12⟧, nothing else changes. The sentence is translated as printed around it: "For the false proposition which is contrary to that true one, which [perhaps: which true] is according to itself, is more false than that which destroys the true one which is according to accident." What the conjecture changes: as printed, the second *quae* can be read as the false proposition's (nominative, "the false proposition …, which is according to itself"); Migne's *quae vera* ties the clause to the TRUE proposition ("to that true one which, true, is according to itself"), which is what the argument needs (⟦s13⟧ *veriorem … perimit*; the per-se TRUE opinion is the one the negation destroys). The English keeps the printed ambiguity, the comma as printed.
- **`[cj:]` 633D (0092 ⟦p12⟧⟦s5⟧)** *Dico enim quoniam huic opinioni quae arbitratur **non esse bonum quod bonum est**, quoniam contra illam est quae arbitratur id quod bonum non est bonum esse.* All three copies (ours p322; w3 p323; w2 p315). ⟦s4⟧ has just set the task, *quemadmodum sit prima ad tertiam*, and *prima* in the re-ordered scheme (⟦p6⟧⟦s6⟧, table ⟦p10⟧) is *non boni quoniam bonum non est*, "that what is not good is not good" (true); the contrary claimed for it here is the third, *id quod bonum non est bonum esse*; and the conclusion ⟦s16⟧–⟦s17⟧ is *Contraria igitur est non boni quoniam non bonum est, ei quae est non boni quoniam bonum est*. As printed the subject is "that what is good is not good", i.e. the FOURTH (false) opinion, and the sentence pairs two false opinions as contraries, which the whole proof (⟦s7⟧ *Contrariae … opiniones simul nunquam verae*; the true/false likeness of ⟦s21⟧) denies. A member given a proposition with different truth conditions (533B class): the second relative has lost its *non* (*quod bonum [non] est*). Form: `[cj: *non esse bonum quod bonum est*; read *non esse bonum quod bonum non est*, "that what is not good is not good"]`, after the printed words; English keeps "that what is good is not good".
- **`[cj:]` 633D (0092 ⟦p12⟧⟦s6⟧)** *Age enim si potius est contra eam opinionem quae id quod bonum non est, **bonum putat**, sit ea quae id quod bonum non est, malum putat; sed hoc fieri non potest.* All three copies (ours p322; w3 p323; w2 p315). *eam opinionem* is ⟦s5⟧'s *huic opinioni*, the first (true) opinion, for which an alternative contrary is now tried: the candidate *malum putat*, refuted in ⟦s7⟧–⟦s9⟧ because *possunt … simul hae esse verae* (the parricide thought both not good and bad), and ⟦s9⟧ restates the pair exactly: *non est contraria opinio ea quae id quod bonum non est **non bonum** putet, ei quae id quod bonum non est malum arbitratur*; ⟦s10⟧ then tries a second candidate against *eidem opinioni de non bono quoniam non est bonum*. As printed, the opinion is "which thinks what is not good, good" (the false third), and then ⟦s7⟧'s "these can be true at once" is false of the pair. A dropped negative the argument requires (haplography after *non est,*; polarity by effect, 490D class). Form: `[cj: *bonum putat*; read *non bonum putat*, "thinks not good"]`; English keeps "thinks what is not good, good". ⚑ **For the blind read / orchestrator:** a strained construal takes the relative clause as the SUBJECT ("if rather the one which thinks the not-good good is against that opinion, let it be [instead] the one which thinks it bad"), *potius* doing the work of a missing *quam*; I judged it does not construe (there is no *quam*, and the clause stands next to *opinionem*). If that construal is accepted, delete this bracket and crux it; nothing else changes. Two `[cj:]` in successive sentences: ⟦s5⟧ is independent of ⟦s6⟧ (each misdescribes the first opinion in a different way: ⟦s5⟧ as the fourth, ⟦s6⟧ as the third).
- **Inline parenthesis 635C (0092 ⟦p12⟧⟦s27⟧)** *quaenam est contraria? (hoc quasi interrogativo modo dictum est.) Non ea quae dicit*: printed in the running text, roman, in parentheses, on ours p323 (the TEI's one `<note>`, stint 1's owed check: CONFIRMED inline at the plate, = TEI). The Latin carries it as `[n: (hoc quasi interrogativo modo dictum est.)]`. It is a statement, not a citation, so the English gives `[nt: (this has been said as if in an interrogative manner.)]` at the same position (Pattern 15; verify passes).
- **Tables (0092; p322, both full width across the page):**
  - **633B/634B table (⟦p3⟧–⟦p5⟧):** heads *Praecedentes.* | *Sequentes.* (roman, centred over each half); rows *1. Boni quoniam bonum est.* | *2. Boni quoniam bonum non est.* / *3. Non boni quoniam non bonum est.* | *4. Non boni quoniam bonum est.* Every cell = TEI, polarity included (ours p322; w3 p323 and w2 p315 the same): 1 and 3 true, 2 and 4 false, as ⟦p6⟧⟦s3⟧ says. TEI *4.Non* lacks the space after the numeral (= rendering only; English "4. Of the not-good"); TEI's cell 4 has no ⟦s⟧ of its own (the English matches).
  - **633C/634C table (⟦p7⟧–⟦p11⟧):** the plate centres *Veræ.* ABOVE the middle of the table, level with the heads, and *Falsæ.* BELOW it, between the two halves, i.e. labelling row 1 (both true) and row 2 (both false); the TEI sets *Verae.* (with the [0633] anchor) and *Falsae.* as two paragraphs BEFORE the heads. Re-stamp needed to move them (stint 17 *Indefinitae/Definitae* class): crux only, no patch. Rows *1. Non boni quoniam bonum non est* | *2. Boni quoniam bonum est.* / *3. Non boni quoniam bonum est* | *4. Boni quoniam bonum non est.* = TEI cell by cell, including the absent stops after cells 1 and 3 (all three copies). Polarity checked against ⟦p6⟧⟦s6⟧ (the re-ordered prior/following) and ⟦p12⟧⟦s1⟧–⟦s3⟧: row 1 true, row 2 false. English one paragraph per printed row, cells ` | `, numerals kept; *Praecedentes / Sequentes* "Preceding / Following", *Verae / Falsae* "True / False".
- **Pending patches P197–P199 (§2):** P197 629C TEI *éi* → *ei* (digitization); P198 632B *talc* → *tale* (first printing both copies, a non-word; w2 *tale*: E11); P199 634D TEI *pe se* → *per se* (digitization). The English follows the patched reading, no marker.
- **Cruces (no marker):**
  - 627D lemma (0090 ⟦p1⟧⟦s3⟧) *ejus quae secundum se **et** falsa est* (all three copies, = TEI); Boethius's own quotation of it (0090 ⟦s26⟧, twice) reads *ejus quae secundum se est falsa est* / *est, falsa est*; 7771 *secundum se falsa est*. A quotation in a different form (592A narrow class: Boethius does not argue from *et*): crux only. Rendered with *et* as "also": "is also false of that which is according to itself" (⟦s26⟧ "is false of that which is according to itself").
  - 628B (⟦p2⟧⟦s4⟧) *hoc autem per veritatem dicendum est* "but this is to be said through truth" (i.e. by the measure of truth): literal.
  - 628C (⟦s13⟧) *minus tamen quia de rei accidente pronuntiat* (no *vera* repeated) "is yet less so, because …"; *minus veriorem* "the less truer" (double comparative kept).
  - 628D (⟦s16⟧) *quam ea quae veram quanquam vera sit, minus tamen est vera* (= plate): *perimit* is understood from the first member; the English supplies "destroys" once ("than that which destroys the true one which, though it be true, is yet less true"), nothing else. *negatio magis falsior* "more falser" (as 629B *magis falsior*): kept.
  - 629C (⟦s27⟧) *falsa est, et **apta** ei propositioni quae est secundum accidens vera* (all three copies): "fitted to that proposition"; one expects *opposita* (cf. ⟦s26⟧ *id est opposita*). A real word that construes: crux only, for the blind read.
  - 629D (⟦s30⟧–⟦s31⟧) *accidere* named as a word: "befall" in quotation marks (convention 1).
  - 630A (⟦p4⟧⟦s2⟧) *quia necesse est etiam falsum …* "because it is necessary that the false too …" (one might expect *quare*): literal.
  - 630B (⟦s9⟧) Boethius quotes the lemma as *Falsus est autem **magis*** (lemma *Falsus autem est **maxime***): rendered as printed, "more false".
  - 630B (⟦s10⟧) *possit esse quilibet falsus, etiamsi … non habeant*: singular subject, plural verb (= plate); "even if they do not have": number slip, crux only.
  - 630D lemma (⟦p5⟧⟦s2⟧) *necesse est **forte** idem ipsum opinari* (all three copies; 7771 *fore*): rendered "perhaps". Boethius's own comment 631A (0091 ⟦s8⟧) *hoc quoque cautissime addidit* "this too he added most cautiously" reads as a comment on exactly such a hedge, so *forte* is not a slip to be corrected: lemma difference logged.
  - 630D–631A (0091 ⟦s4⟧) *nisi bonum non sit, Quare qui …*: comma then capital across the column break (ours p320/p321; = TEI): kept, "unless it is not good, [0631A] Wherefore he who …".
  - 631C lemma (0091 ⟦p2⟧⟦s4⟧) *contradictiones* ends without a visible stop on ours p321 (worn; TEI stop kept).
  - 632A (0091 ⟦p3⟧⟦s9⟧) *Si ergo huic **contrariae** opinioni quae est de homine quoniam homo est*: the opinion "that man is a man" is the TRUE one; *contrariae* (dative with *opinioni*; one expects *verae*, or a predicative *contraria* with *illa*) is a real word, no particle, and the sense of the sentence (the negation is opposed to it) survives: crux only, rendered "to this contrary opinion". For the blind read.
  - 632B (⟦s13⟧) *manifestum est Quod si*: no stop on ours p321 or w3 p322 (= TEI); w2 p314 prints *est. Quod si*. First printing kept (181D: TEI = first printing); no mark supplied in the English: "is contrary But if".
  - 632B (⟦s13⟧) *Quod si in aliis minime, in his quoque quae supra posuit* (verbless, = plate): "But if in others by no means, in these too which he posited above".
  - 632B–C (⟦s15⟧) *Aut enim ubique ea quae est contradictionis, aut nusquam alicubi quidem contrariam reperiet.* (= plate; no stop after *nusquam*): kept as one sentence, "or nowhere somewhere indeed he will find a contrary". The lemma's *contradictio* is quoted as *contradictionis* (and ⟦s20⟧ *et illae aliae quae sunt contradictionis* for the lemma's *etiam aliae quae sunt contradictiones*): rendered as printed.
  - 632C (⟦s17⟧) *praedicamenta docuerunt*: "the *Predicaments* taught us" (title per the *praedicamentum* ruling).
  - 632C (⟦s19⟧) *Hoc enim sola contrarietas verae propositionis invenitur* (= plate): neuter *Hoc* with feminine *sola contrarietas*; "For this is found the sole contrariety of the true proposition". Odd, nothing reversed: crux only.
  - 633A (0092 ⟦p2⟧⟦s5⟧) *secundus 6 rursus inchoantibus, tertius 4*: "the second 6, beginning again, the third 4" (the second pair starts afresh): literal.
  - 633B–634A (⟦s9⟧) *sicut **quaternarius** praecedens ad sequentem, ita alius praecedens ad alium sequentem*: the alternation argued is two:six :: four:twelve, so the first member ought to name the binary (or "the one preceding"); the quaternary is then the *alius praecedens*. A real word, sense of the proportion survives: crux only. *ad quatuor qui sunt praecedentes duo medietas est*: "to four two, which are the preceding, is the half". ***medietas* "half" here** (a third sense: arithmetic half; §0 "mediation" 395B, "middle" stint 9): logged by sense.
  - 634A (⟦s10⟧) *hoc respicitur, dum est, quod si …* "this is looked to, while it is, that if …": literal.
  - 634A (⟦s12⟧) *Si enim prima boni quoniam bonum est, hanc sequitur …* (= plate; *Sit* expected, parallel to ⟦s13⟧ *Rursus sit praecedens tertia*): "For if the first is that of the good, that it is good, that of the good, that it is not good, follows this". Crux only.
  - 634B (⟦p6⟧⟦s5⟧) *opinio boni quoniam non est* (no *bonum*, = plate): "the opinion of the good, that it is not" (ellipsis of *bonum*, as the second member *non boni quoniam bonum est* shows the pattern); kept.
  - 634C (⟦s4⟧) *Quod si ita est et eodem modo … et quemadmodum …, ita sese habebit*: the apodosis begins at the second *et*; rendered "then also as the first holds itself to the third, so will the second …".
  - 634D (⟦p12⟧⟦s14⟧) *nihil ejus opinioni falsitatis incurrit* (first printing, both copies) vs w2 p315 *falsitas incurrit*: press variant, both construe; first printing kept, "nothing of falsity befalls his opinion". *si non malum putet* "if he thinks it not bad" (the *non* with *malum*, as ⟦s10⟧ *non esse malum*); *vere arbitretur* "he would judge truly".
  - 635A (⟦s18⟧) *Sed hic ita sese habet opinio non boni quoniam bonum est* [third], *ad opinionem non boni quoniam non bonum est* [first], *quemadmodum opinio boni quoniam bonum est* [second], *ad eamdem opinionem quae est boni quoniam non bonum est* [fourth]: third:first :: second:fourth, i.e. one side inverted (one expects first:third :: second:fourth, as ⟦s19⟧–⟦s20⟧ use it). Contrariety is symmetrical, so the conclusion survives: a misbuilt comparison whose sense survives (627B–C ruling): crux only. *eamdem* "the same" kept.
  - 635B (⟦s21⟧) *si una falsarum uni verarum opinionum inventa fuerit, contraria erit reliqua falsa, reliquae verae contraria*: *contraria* is not printed in the protasis; rendered literally ("if one of the false has been found to one of the true opinions, the remaining false one will be contrary, contrary to the remaining true one"), nothing supplied.
  - 635C (⟦s24⟧) *colligitur* inferential: "it is inferred" (§0 ruling).
  - 635C (⟦s26⟧) Boethius's quotation *similiter se habet* (lemma *se habent*), *super has* (lemma *ad has*), *quae sunt utraeque mendaces* (his gloss): each rendered as printed ("over these", "lying", 7771's word for *mendax*).
  - 635D (⟦s30⟧) *Relinquitur ergo ei quae est non boni quoniam non bonum est, **quae verae est contraria**, ea quae est …*: *verae* dative ("which is contrary to the true one"), so placed that it seems to describe the first member; kept in place.
- **Worn and stray marks (TEI kept):** 628A lemma *opinio,`* (stray mark after the comma, ours p319); 630B *abs:stentes* (worn *i*, = *absistentes*); 631C lemma *contradictiones* no visible stop; 631D *ses^* (= *sese*), *in his* worn; 632D lemma *sc habent* (worn *e*, = *se*; w3 the same); 634D *boni·* stray point.
- **Lemma differences (against 7771; for the print edition):**
  - 627D–628A (0090 ⟦p1⟧) vs 7771 0033 ⟦p2⟧: 7770 *et bonum**,** et non malum* (7771 no comma); *malum non esse**;** magis autem **est** in unoquoque vera quae secundum se est* (7771 *non esse, magis autem in unoquoque vera est, quae*); *siquidem et vera**. Ergo*** (7771 *vera, ergo*); *ejus quae secundum se **et** falsa est* (7771 *secundum se falsa est*, no *ejus*); *quoniam malum **est, ejus*** (7771 *quoniam malum, est ejus*). Last sentence the same.
  - 630A (0090 ⟦p3⟧) vs 7771 ⟦p4⟧: 7770 *Contraria enim **eorum sunt*** (7771 *sunt eorum*). Otherwise the same.
  - 630D (0090 ⟦p5⟧) vs 7771 ⟦p6⟧: 7770 *quoniam malum est**,** quod bonum est* (7771 no comma); *necesse est **forte*** (7771 *fore*: crux above).
  - 631C (0091 ⟦p2⟧) vs 7771 ⟦p8⟧: 7770 *si etiam **similiter in aliis*** (7771 *in aliis similiter*; Boethius's own quotation at 632B ⟦s13⟧ has 7771's order); *videbitur* (7771 *videtur*; the quotation *videbitur*); four sentences (7771 one); *Si ergo hae contrariae sunt, **etiam aliae*** (7771 *ergo si hae …, et alia*).
  - 632D–633A (0092 ⟦p1⟧) vs 7771 0034 ⟦p2⟧: 7770 one sentence *…non bonum est, et ad has, boni …* (7771 two); *Illi ergo quae non boni* (no *est*; 7771 *quae est non boni*): English "the one of the not-good"; *verae **opinioni*** (7771 *opinationi*) with a question mark (7771 a stop); *Non enim ea quae dicit quoniam malum est, simul enim aliquando erunt verae.* one sentence (7771 two); *vera verae contraria est* (7771 *verae est contraria*); *malum, quare contingit* one sentence (7771 two); *quae est quoniam non malum* (7771 *est, quoniam*); *ei quae est **non bonum**, quoniam non bonum est, contraria, ea quae est **non boni** quoniam bonum est* (7771 *non bonum … non bonum*); ***falsa enim haec**. Quare et **ea** quae est boni quoniam non bonum est, **ei** quae est boni quoniam bonum est* (7771 *Falsa enim haec, quare et **ei** quae est boni quoniam bonum est, **ea** quae est boni quoniam non bonum est*: the two members' order reversed). Each rendered as printed.
- **Terms:** no new §0 rows. Used: *secundum se* "according to itself", *secundum accidens* "according to accident" (7771, §0), *per se* "through itself", *per accidens* "through accident"; *secundum rem ipsam* "according to the thing itself"; *secundo loco* "in the second place"; *principaliter* "principally"; *accidenter* "accidentally"; *implicitus* "involved" (7771), *simplex* "simple"; *proportio* "proportion", *praecedens / sequens* "preceding / following", *similitudo* "likeness"; *quaternarius / senarius / duodenarius* "the quaternary / senary / duodenary" (stint 19 *quaternarius* "quaternary"); *medietas* "half" (this site, above), "middle" 631A ⟦s8⟧ (stint 9 sense); *verior / falsior* "truer / falser"; *magis falsior* "more falser"; *perimere* "destroy", *interitus* "destruction", *auferre* "take away"; *opinio* "opinion", *opinari* "to opine", *arbitrari* "to judge", *putare* "to think"; *mendax* "lying" (7771); *bonitas* "goodness"; *parricidium* "parricide"; *expedire* "dispatch"; *sententia* "sentence" (as 0089); *ordo sermonum* "the order of the speeches"; *colligere* "infer" (635C); *Praedicamenta* "the *Predicaments*" (ruling).
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - *animus*: none; *anima*: none; *mens*: none.
  - *non omnino* / *omnino*: none.
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0090–0092 (⟦p⟧/⟦s⟧/column: 0090 5/56/12 incl. the lemma anchor [0630A] before the lemma's asterisk; 0091 3/39/8; 0092 12/74/17 incl. the table descents 633A→633B→634A→634B→[table]→633B→633C→634B→634C→[0633]→633C→633D→634C→634D→635A–D, which are the plate's reading order around the two full-width tables, stint 1's descent list) identical in sequence to the Latin; checked by script. Band letters on the plate stand level with the TEI's anchors (628A–D, 629A–D, 630A–D, 631A–D, 632A–D, 633A–D, 634A–D, 635A–D; 634C printed one line above the TEI's [0634C]): positional, no patch.
- **Negations:** every *non/nec/neque/nihil/nullus/nulla/nunquam/minime/nusquam/nisi/ne* counted per sentence by script against the English (outside the `[cj:]` brackets); the counts agree in every sentence but six, each a form the script does not pair (0091 ⟦s13⟧ and 0092 ⟦s6⟧ ⟦s27⟧ ⟦s30⟧ "cannot"; ⟦s14⟧ "to no purpose" for *nequidquam*; ⟦s15⟧ "neither" for *neutri*). Read closely against the lemmata, both tables and the argument: 0090 lemma (*non malum*, *malum non esse*, *non est bonum*); ⟦p2⟧⟦s14⟧ (*non malum*, *malum non est* ×2); ⟦s15⟧–⟦s19⟧ (*non esse bonum quod bonum est* ×4 vs *malum esse*; *non malum esse*); ⟦s22⟧–⟦s23⟧; ⟦s26⟧ (*non est bonum* ×2, *negat bonum esse*); ⟦s27⟧ (*bonum non esse malum*); ⟦s30⟧–⟦s33⟧ (*ut malum non sit, non ita*; *Neque enim*; *non est malum*); ⟦p4⟧⟦s10⟧ (*non habeant*), ⟦s12⟧ (*non nisi*); ⟦p5⟧ lemma (*non bonum est*); 0091 ⟦s2⟧–⟦s7⟧ (*non sit simplex*; *bonum non esse*; *Neque … nisi bonum non sit*; *non esse bonum*; *Non … simplex*; *non est bonum*; *non illi … necesse*; *et non esse … et malum non esse*); ⟦s9⟧–⟦s15⟧ (*non est simplex*; *bonum non est*; *nihil indigens*, *non possit*, *nec reliqua*; *non sufficiet, nisi*; *non sufficit, nisi*); ⟦p2⟧ lemma (*non est contrarium*, *non putat*); ⟦p3⟧⟦s1⟧–⟦s20⟧ (*Neque … verisimile*; *nihil est dubium*; *non habere*; *dubium non est*, *non est contrarietas*; *homo non est*; *non potius … nec … oporteret … nulla est*; *non habet … non esse*; *minime*; *non invenitur*; *neque alium*; *nusquam*; *minime*, *non est contrarium*, *nulla*; *nulla*, *non putat*; *non habent*); 0092 lemma (*non boni … non bonum* throughout; *Non enim*; *Nunquam*; *non bonum, malum*; *nec … non malum*); ⟦p2⟧⟦s12⟧–⟦s13⟧; both tables; ⟦p6⟧⟦s2⟧–⟦s6⟧; ⟦p12⟧⟦s1⟧–⟦s32⟧ (the two `[cj:]` above; ⟦s7⟧ *nunquam*; ⟦s8⟧–⟦s9⟧ *non … non esse bonum … non est bonum malum*, *non est contraria … non bonum*; ⟦s10⟧–⟦s14⟧ *non esse malum*, *non est*, *nec malum*, *Neque … non sunt … non sint … nec mala*, *non bonum*, *si non malum*, *nihil*; ⟦s15⟧–⟦s17⟧; ⟦s21⟧–⟦s23⟧; ⟦s27⟧–⟦s30⟧ *Non ea*, *non potest*, *nunquam*, *non bonum malum*, *nec … non malum*, *non potest*).
- **New markers:** two `[cj:]` (633D ⟦s5⟧ *non esse bonum quod bonum est*; 633D ⟦s6⟧ *bonum putat*). No `[sic:]`, no `[d:]`. One `[nt:]` (the 635C inline parenthesis). Three pending patches (P197–P199).
- **For the blind read:** 0092 ⟦p12⟧⟦s5⟧ cj; ⟦s6⟧ cj (alternative construal named above); ⟦s18⟧ inverted proportion; ⟦s21⟧ elliptic protasis; ⟦s30⟧ *quae verae est contraria*; ⟦p2⟧⟦s9⟧ *quaternarius*; ⟦s12⟧ *Si*/*Sit*; 0090 ⟦s27⟧ *apta*; ⟦s16⟧ supplied "destroys"; 0090 ⟦p1⟧⟦s3⟧ lemma *et falsa*; 0091 ⟦p3⟧⟦s9⟧ *contrariae*; ⟦s15⟧ *nusquam alicubi*; ⟦s19⟧ *Hoc … sola contrarietas*; 0090 ⟦p2⟧⟦s12⟧ the Migne bracket form (question above).
- **Owed to stint 29:** p323's right column (col. 636, from the top: *versalis negatio erit contraria …*, the end of the 635D lemma *Manifestum est autem quoniam nihil interest*, chunk 0093) and the left column's last two lines (the 635D lemma's opening, *Manifestum est autem quoniam nihil interest, nec si universaliter ponamus affirmationem; huic enim uni-*), not collated by this stint. p323's foot strip has been read across the full width (no notes); w3 p324 and w2 p316 = 635/636 by the maps above.

## Stint 29 (chunks 0093–0094; 635D–640A, end of the work; 1,336 Latin words)

Plates read in full, every word collated and every foot strip read across the full width: ours p323's last two left-column lines (the 635D lemma *Manifestum est autem quoniam nihil interest*) and the whole right column (col. 636); p324 (637/638) both columns; p325 (639/640) the editor's note above the rule, and the rest of the page viewed to confirm what follows. Corners read on every page (635/636, 637/638, 639/640). Second witnesses at every site in question: w3 (first printing) p324–p326, (col+13)/2 holds; w2 (second printing) p316 (635/636) and p317 (639/640), (col−3)/2 and p317 = 639/640 hold; **w2 LACKS 637/638, so w3 is the sole second copy for p324.** **No foot-of-page note on pp. 323–325, any layer.** No Greek (Latin grep: zero Greek characters). No figure, no table. No `## ` head in range (the heads on p325 belong to 7774). Record: `data/briefs/7770-PLATE-READS-AC.json`.

- **⚑ The end of 7770 and the 640A *officio* crux (0094 ⟦p3⟧).** After *non oportebit, obloquitur.* (638D) the right column leaves a space and an italic editor's note begins at its foot, *Ne quid in his Anicii Manlii Severini Boetii operibus*, and runs on at the top of p325 under the running head *AN. MANL. SEV. BOETII*, two lines under 639A and two under 640A: *possit amplius requiri, priorum et posteriorum Analyticorum Aristotelis libros Latinitate ab hoc auctore | donatos, adjunximus, ubique studentes ne nostro defuisse videamur*. Italic throughout, unsigned, no rule above it. **Readings:** ours p325 and w3 p326 (both first printing, 600 dpi) print ***ne nostro deluisse videamur*** (the *f* worn to an *l*-shape, in both copies the same; *nostro*'s last letter ink-filled but closed, an *o*, not the open *e* of *ne* beside it) **with no *officio* and no final stop**; w2 p317 (second printing) prints *ne nostro of-|ficio defuisse videamur.* with a stop. **Decision: the first printing, by the base-text rule.** It is legible in both copies and it construes: *deesse* takes a dative, and *nostro* is a substantival neuter, "to what is ours" (our part, our charge), an ellipse the reset second printing has filled out with *officio*. The TEI (= first printing, *nostro defuisse*) stands: no word patch. The TEI's final stop is the second printing's: P201 (§2). English: "striving everywhere lest we seem to have been wanting to what is ours" (no stop), nothing supplied, no marker. w2's *officio* recorded here only. The note is translated as printed (italic paragraph, no commentary of ours); "Latinity" for *Latinitas* (stint 5 row); the [0639A] and [0640A] anchors sit where the TEI has them (*operibus* | *possit*; *auctore* | *donatos*). ⚑ The *Analytics* are named inside an italic paragraph, so the title is not separately italicised.
- **What follows 640A on p325:** a heavy full-width rule; then, full width, *PRIORUM ANALYTICORUM ARISTOTELIS / LIBRI DUO / AN. MANL. SEV. BOETIO INTERPRETE. / LIBER PRIMUS*; then two columns, *CAPUT PRIMUM. / De propositione, termino et syllogismo. / Primum dicendum circa quid et de quo est intentio …* (639B), *CAPUT II.*, *CAPUT III.* (640). That is the next work (7774), NOT ours. No FINIS or other end-mark is printed for 7770. **7770 stops at 640A with *videamur*; 639B–D and 640B–D are 7774's** (as stint 1 found; the TEI anchors agree).
- **Pending patches P200–P201 (§2):** P200 636B *part cularitatis* → *particularitatis* (first printing both copies lacks the *i*; w2 whole; E11). P201 640A TEI final stop → none (first printing both copies; base text). English follows the patched reading, no marker.
- **Cruces (no marker):**
  - 635D lemma (0093 ⟦p1⟧) *nihil interest**,** nec si*: both first-printing copies show a low mark set off by a space (*interest . nec*), a worn comma or a point before lower-case *nec*; w2 p316 a comma. TEI comma kept (worn-mark rule; a stop before *nec* would not construe). ⚑ **w2's lemma lacks *enim*** (*huic uni-|versalis*): press variant; first printing *huic enim uni-* (ours, w3) = TEI.
  - 636A–B (⟦p2⟧⟦s2⟧) *utrum eadem demonstratio eis quae definitae sunt, eveniret* "whether the same demonstration would come out for those which are definite": literal. ⟦s4⟧ *cum argumento determinationis* "with an argument of determination" (*argumentum* here the sign, token; kept "argument", for the glossary consolidation). *Nihil enim interest inter* "there is no difference between" (the negation kept as "no").
  - 636C lemma (⟦p3⟧⟦s1⟧) *si universaliter sit bonum* "if the good be universally" (7771's English); *eadem est ei quae opinatur* "is the same as that which opines".
  - 636D (⟦p4⟧⟦s3⟧) *Universalitas enim quantitati opponitur* (all three copies): one expects universality to be a KIND of quantity (the sentence before refers the difference *ad quantitatem*), so *apponitur* or *supponitur* would fit better; a real word that construes, nothing reversed in the argument (the point that the difference is of quantity, not quality, stands): crux only, "For universality is opposed to quantity". For the blind read.
  - 636D (⟦s4⟧) ***Et sensus quidem homini est**, verba vero sic sunt* (ours p323, w3 p324, w2 p316 all *homini*). The formula elsewhere is *Sensus quidem hic est, verba autem sic constant* (638B–C, 0094 ⟦s11⟧). *homini* is a word and construes as a dative of possession, "the man's" (Aristotle's): "And the sense indeed is the man's, but the words are thus". Crux only (a real word that construes; *hic* would be the expected form), for the blind read.
  - 636D–637A (⟦s9⟧) *quae opinatur non bonum esse* "which opines that it is not good" (the subject understood from *in non bono*; "it" is the English pronoun only).
  - 637A (⟦p6⟧⟦s1⟧) ***Superius omnes argumentationes ad bonum tollit*** (ours, w3; w2 lacks the leaf) "Above he takes up all the argumentations to the good": *tollere* "take up" by sense (raises them to the example of the good), not §0's "do away with": departure logged (C12/stint 6 by-sense rule). One might expect *retulit* / *contulit*; real word, construes: crux only. ⟦s1⟧ also holds *Supra enim negationes et affirmationes earum contrarietates … pensare oportere praedixerat* (no ⟦s⟧ stamp at *Supra*; one sentence as stamped): "that one must weigh negations and affirmations, their contrarieties, from opinions" (the apposition kept).
  - 637B (⟦s2⟧) *quas manifestum est quoniam voces sunt et significative animi passiones designare*: *quoniam … sunt* then an infinitive *designare* (mixed construction, = plate): "which it is manifest that they are utterances and significatively designate the passions of the mind" (kept).
  - 637B–C (⟦s3⟧) *nunc ea velut probaturus quoniam …, idem quod arbitratur in vocibus provenire, hoc est …, contradictorias vero eas quae cum affirmatio universalis esset particularis negatio inveniretur*: an anacoluthon (no main verb for *probaturus*; *eas quae* without a verb of its own). Rendered word for word, nothing supplied.
  - 637C (⟦s4⟧) *nec aliquis in verbis error est* "nor is there any error in the words"; *ut caetera* "as in other things".
  - 637C (⟦s5⟧) Boethius quotes the lemma's *notae **eorum** quae sunt in anima* as *notae **earum*** (feminine, after *affirmationes et negationes*): "of those" both; quotation in a different form, crux only (592A narrow class: he does not argue from the gender). (⟦s6⟧) *quae sunt voce* (no *in*; all copies) "which are by utterance".
  - 637D (⟦s6⟧) *illam quidem … illam vero* "that one indeed … but that one" (literal, as printed).
  - 638A (⟦s9⟧) *magis esse contrariam … potius quam* "is more contrary … rather than" (doubled comparative kept).
  - 638B (0094 ⟦p2⟧⟦s2⟧) *ea quae sunt contraria; opposita sunt* (ours p324 and w3 p325 a raised mark over a comma, = TEI semicolon): the point splits subject from predicate; kept as printed, "those which are contraries; are opposites" (worn-mark rule).
  - 638B (⟦s9⟧) *Idcirco quoniam de quibus affirmatio et negatio simul verae esse possunt, illa simul eidem insunt.* (= plate): a causal clause with no main clause; rendered literally "For this reason, since …, those are in the same thing at once". Polarity checked across ⟦s3⟧–⟦s10⟧ and ⟦s17⟧ (the syllogism: contraries cannot be in the same thing at once; what can be truly said at once can be in the same thing; so true-at-once are not contraries): every *non* where the argument needs it.
  - 638C (⟦s13⟧) *Si opinio non est vera verae contraria* "If an opinion, a true one, is not contrary to a true one"; *multo magis nec contradictio* "much more neither is the contradiction". (⟦s15⟧) *De ea enim non agebatur* "For it was not that which was being treated".
  - 638D (⟦s20⟧) *his qui harum rerum scientia complectendarum cupiditate tenebuntur* "those who will be held by the desire of embracing these things in knowledge" (gerundive with *rerum*, *scientia* ablative).
  - 638D (⟦s21⟧) ***labori nostro nihil ut alii nocituro, et si non oportebit, obloquitur.*** (ours p324, w3 p325; = TEI; w2 lacks the leaf): no subject for *obloquitur*, and *nihil ut alii nocituro* is compressed. Read as *alii* dative singular ("to another"): our labour, which is to do harm to no one else; someone (unexpressed) speaks against it even if it shall not be fitting. Rendered close to the words: "he speaks against our labour, which is to harm nothing, as to another, even if it shall not be fitting." Real words, construes (with an understood subject): crux only, for the blind read.
- **Worn and stray marks (TEI kept):** 636A *S·d* (= *Sed*, worn); 636C *quæcunquo*, *sermono* (worn *e*); 638B *esse* / *vero* / *igitur* at the right edge (end letters heavy); 640A *deluisse* (= *defuisse*, worn *f*, both first-printing copies; w2 *defuisse*).
- **Lemma differences (against 7771 0034; for the print edition):**
  - 635D–636A (0093 ⟦p1⟧) vs 7771 ⟦p10⟧⟦s1⟧–⟦s2⟧: 7770 *nec si universaliter ponamus affirmationem; huic enim* one sentence (7771 *nec si universaliter, ponamus affirmationem. Huic enim*, two, comma after *universaliter*: 7771's English "not even if universally, we posit", ours "not even if we posit the affirmation universally"); *ea quae est quoniam nihil horum quae bona sunt bonum est* (7771 *ea quae est, quoniam nihil horum quae bona sunt, bonum est*).
  - 636B–C (⟦p3⟧) vs 7771 ⟦s3⟧–⟦s5⟧: 7770 ***Nam ea** quae est boni* (7771 *Nam **ejus** quae est boni*: 7771 "For of that which is of the good", ours "For that which is of the good"); *opinatur id quod bonum est, quoniam* (7771 *opinatur, id quod bonum est quoniam*). Rest the same.
  - 637A (⟦p5⟧) vs 7771 ⟦s6⟧–⟦s8⟧: in 7770 a separate lemma (7771 runs on in one); *sic se habet**:** sunt autem* (7771 *. Sunt*); *Manifestum est quoniam* (7771 *est, quoniam*); *ea quae est quoniam nullum vel nullus**. C**ontradictoriae autem quoniam non omne aut non omnis* (7771 *ea quae est, quoniam nullum, vel nullus, contradictoriae autem, quoniam non omne, aut non omnis*).
  - 638A (0094 ⟦p1⟧) vs 7771 ⟦p12⟧: 7770 *opposita sunt**. C**irca eadem* (7771 *opposita sunt, circa eadem*): four sentences against three; words the same.
- **Terms:** no new §0 rows. Used: *argumentatio* "argumentation"; *argumentum (determinationis)* "argument (of determination)" (sign: above); *determinatio* "determination"; *universalitas / particularitas* "universality / particularity"; *definitus / indefinitus* "definite / indefinite"; *infinitus* "infinite"; *qualitas / quantitas* "quality / quantity"; *disponere; dispositio* "dispose; disposition"; *speculari* "contemplate", *speculatio* "speculation"; *demonstratio* "demonstration"; *proferre* "proffer"; *proponere* "put forward"; *discrepare* "disagree"; *distare* "stand apart"; *nota* "mark"; *vox* "utterance"; *passiones animae / animi* "passions of the soul / of the mind"; *significativus; significative* "significative; significatively"; *designare* "designate"; *contrarietas* "contrariety"; *contradictio; contradictorius* "contradiction; contradictory"; *oppositum* "opposite"; *disjunctim* "disjointly"; *ingressus* "entry"; *expedire* "dispatch" (as 0092), "unfold" (*expediemus*, 637C, of a later treatment, as 7771 "will unfold"); *enodare* "unknot" (stint 12 row); *notitia* "knowledge"; *Latinitas* "Latinity"; *tollere* "take up" (637A, above).
- **Running lists:**
  - *placitum*: none (list closed at 39).
  - ***animus*: 2** — 637B ⟦p6⟧⟦s2⟧ *animi passiones* "the passions of the mind"; 637C ⟦s6⟧ *cum ipse animus in cogitatione sua* "when the mind itself in its thinking". *anima* ×4 "soul": 637A lemma *in anima*; 637B ⟦s3⟧ *passiones animae*; 637C ⟦s5⟧ (quoted lemma) and ⟦s6⟧ *in anima*. (⟦s2⟧–⟦s3⟧ set *animi passiones* and *passiones animae* side by side for the same thing: for the D1 tier split.) *mens*: none.
  - *non omnino*: none. *omnino*: 1 — 636C ⟦p4⟧⟦s1⟧ *ut nihil omnino distet* "so that it stands apart in nothing at all".
  - Greek: none.
- **Anchors:** every ⟦p⟧, ⟦s⟧ and column anchor in 0093–0094 identical in sequence to the Latin (0093: 6 ⟦p⟧ / 29 ⟦s⟧ / 9 column [0636A]–[0638A]; 0094: 3 ⟦p⟧ / 26 ⟦s⟧ / 5 column [0638B]–[0640A]; checked by script); band letters on the plate stand level with the TEI's anchors (636A–D, 637A–D, 638A–D; 639A and 640A at the head of p325): positional, no patch. 639B–D / 640B–D not 7770's.
- **Negations:** every *non/nec/neque/nihil/nullus/nisi/ne* read against its lemma and the argument, sentence by sentence: 0093 lemma *nihil interest, nec si*, *nihil horum*; ⟦p2⟧⟦s2⟧ *non eamdem … posse*, *nihil interesse*; ⟦s3⟧ *non aliam … quam*; ⟦s4⟧ *Nihil … nisi*, *nihil interest nec si*, *nihil eorum*; ⟦p3⟧ *nihil differt*, *in non bono*; ⟦p4⟧⟦s1⟧ *nihil omnino*, *nihil differt*; ⟦s2⟧ *sed non … nec … sed*; ⟦s5⟧–⟦s9⟧ *nihil interesse*, *nihil intersit*, *nihil discrepat*, *nihil differt* ×2, *in non bono*, *non bonum* ×2, *omne quod bonum non est non est bonum*; ⟦p5⟧ *nullum vel nullus*, *non omne aut non omnis*; ⟦p6⟧⟦s3⟧ *non affirmationem … sed universalem negationem*; ⟦s4⟧ *nec aliquis … error*, *nihil ambiguum*; ⟦s6⟧ *ne disjunctim*; ⟦s7⟧ *nullum … nullus*; ⟦s8⟧ *non omnis*, *non omne*; ⟦s9⟧ *nullus*, *injustus*. 0094 lemma *non contingit … nec … nec*, *non contingit*; ⟦p2⟧⟦s1⟧ *non esse contrarias*; ⟦s3⟧–⟦s10⟧ (seven *non*); ⟦s12⟧–⟦s17⟧ (*non contingit*, *non posse*, *nec … nec*, *non est*, *nec*, *non agebatur*, *non contingit*, *non possunt* ×2); ⟦s19⟧ *Nihil*; ⟦s21⟧ *nihil*, *non oportebit*. All agree with the English; no polarity fault found.
- **New markers:** none. No `[cj:]`, no `[sic:]`, no `[d:]`, no `[nt:]`. Two pending patches (P200–P201).
- **For the blind read:** 0093 ⟦p4⟧⟦s3⟧ *quantitati opponitur*; ⟦s4⟧ *homini*; ⟦p6⟧⟦s1⟧ *tollit*; ⟦s3⟧ anacoluthon; 0094 ⟦p2⟧⟦s2⟧ semicolon; ⟦s9⟧ *Idcirco quoniam*; ⟦s21⟧ *nihil ut alii nocituro … obloquitur*; ⟦p3⟧ the *officio* decision.
- **Owed:** nothing. 7770 is translated to its end (640A). Verify (`node scripts/verify-english.mjs 7770`): fails only on the expected 0026 guillemets error (until P118 folds).

## Fold (after the stints)
Fold pass, 2026-12-22 (standing ruling, C13 precedent b9121c24: every pending TEI patch folded after the stints, in place, stamps
unchanged). No re-chunk, no re-stamp, no `mark-sentences` run. Every pending patch P83–P201 of §2 was checked against RUN.md's
Orchestrator rulings and the stint-section rulings: **none is withdrawn or ruled crux-only** (P83, P111, P118, P120, P128, P136, P178,
P192, P196, P201 ruled or accepted as filed). `data/tei-patches/7770.json` now holds **201 entries**: P1–P82 (pre-chunk, kept first: P114,
P171 and P173 would otherwise also match the synthetic heads P1–P82 remove) + **119 new, in P-number order** (P83–P201 less P120, with
P166 as two entries, 522A and 525). Each find was resolved mechanically against the TEI with P1–P82 applied, unique and in its
declared column, and the Latin chunk edited at the same words, only the characters the patch changes. **Tally: 119 P-numbers,
118 folded here (95 text, 22 punctuation, 1 figure caption), P175 already in its chunk (TEI entry added), 0 not folded.**

**Gates.** `node scripts/patch-audit.mjs 7770`: 201 patches, 0 failed, 0 warnings. `node scripts/verify-english.mjs 7770`: **verify OK,
95 chunks** (the 0026 guillemets error is gone with P118). `plate-gate 7770`: OK. Every edited chunk's sequence of ⟦p⟧/⟦s⟧ stamps and
column anchors checked identical to the committed one. **Identity check:** `chunk-work.mjs 7770 --out` (scratch) with all 201 patches,
compared with the edited chunks stamp-stripped: **bodies identical in all 95 chunks.** Frontmatter differences left: the `words:` counts
of 16 chunks, ±1–2 where a patch joined, split or added a word (0001 2256/2255, 0007 2036/2037, 0008 1333/1331, 0020 790/789, 0022
626/627, 0023 1368/1367, 0026 243/242, 0033 779/778, 0036 1442/1441, 0055 1166/1165, 0057 1885/1884, 0072 2179/2178, 0089 1126/1125,
0093 947/946; ours/regenerated), kept to match the English twins (C13 practice); 0058 833/853, the regeneration also counting the 20
` | ` separators the restored list rows carry (the orchestrator's stint-19 count did not); and 0058's `incipit:` (ours `"- Est homo. |
Non est homo."`, regenerated `"- Est homo. | Non est homo. -"`), the orchestrator's stint-19 call, left. `data/plate-notes/coverage.json`
unchanged by the scratch runs. `src/latin/7770/manifest.json` not edited (C13 did not edit 7769's).

**Folded, text (TEI patch + Latin chunk; English already rendered the plate, unchanged):** P83 *Cur* · P84 *praedicamentorum* · P85
*atque* (0001) · P87 *quae* (0005) · P89 *vel* · P90 *si* · P91 *divisione declarat* (0007) · P92 *aliquibus affectibus* · P94
*nominibusque* (0008) · P96 *vel erit* (0010) · P97 *veritas* (0017) · P98 *philosophum* (0019) · P99 *conjunctione* (0020) · P101 *ponat*
· P102 *prolatione* · P103 *negationis* (0021) · P104 *enuntiatione* · P105 *in Cancro* · P106 *monstrabo* · P107 *affirmationes* (0022) ·
P108 *affirmatione* · P109 *simul esse* · P110 *praedicata* · P111 *Censorio* · P112 *junxit* (0023) · P114 *universalia* · P115 *quod* (0024)
· P116 *qualitates* · P117 *aequaliter* (0025) · P119 *affirmatio* (0027) · P122 *tota* · P123 *terminum* · P124 *meliorem* · P125
*universaliter* (0028) · P126 *angustius* (0029) · P127 *universalis* · P128 *quas* · P129 *universali* (0030) · P130 *turpis* (0031) · P131
*affirmativa* · P133 *his* · P134 *inveniri* (0032) · P136 *universalitas* · P137 *albus* (0033) · P138 *veram* (0034) · P141 *fieri* · P142
*Aristotelica* · P144 *dulcia et* · P145 *principia* · P146 *animantibus* · P147 *His* · P148 *pertinentibus* (0035) · P149 *ullus* · P150
*negationes* (0036) · P151 *arbitrati* (0037) · P152 *eventus* · P153 *contraria* · P154 *mentitus* · P155 *neque* (0038) · P156 *in* · P157
*contingenter* (0040) · P158 *praediceretur* · P159 *propositionum* · P160 *vere* · P161 *fiat* · P162 *facultate* (0041) · P164 *vera* · P165
*cras* (0045) · P167 *fecit* (0050) · P169 *negationem* · P170 *infinitarum* (0052) · P171 *habent* (0053) · P172 *contingebat* · P173 *duae*
· P174 *justus* (0055) · P176 *dubio* (0057) · P177 *monstrabunt* (0061) · P179 *his* (0071) · P181 *inquit* (0072) · P182 *pronuntiant*
(0073) · P185 *necessitatem* (0080) · P186 *consentit* (0081) · P187 *volunt* · P188 *disgreget* (0082) · P189 *mihi* · P190 *his* · P191
*inveniri* (0083) · P193 *consequentia* (0085) · P194 *an* (0086) · P195 *ponunt* (0087) · P196 *pervagatum* (0089) · P197 *ei* (0090) ·
P198 *tale* (0091) · P199 *per se* (0092) · P200 *particularitatis* (0093). **95.**

**Folded, punctuation (TEI patch + Latin chunk; English unchanged, it already followed the patched mark):** P86 *quantitas est; sed*
(0003) · P88 comma (0005) · P93 comma · P95 comma (0008) · P100 comma (0021) · P113 colon *habebit:* (0023) · P118 » → colon *subjecta:*
(0026; this is what clears verify's guillemet error: the Latin no longer has a » for the English to carry) · P121 stop (0028) · P132
comma · P135 comma (0032) · P139 stop · P140 stop · P143 comma (0035) · P163 comma (0043) · P166 no stop ×2 (0047 522A table row, 0049
525 list row) · P168 *Affirmatio.* (0051) · P178 comma *inest,* (0068) · P180 comma (0071) · P183 comma (0073) · P184 colon (0075) ·
P192 colon *ambulabit:* (0084, the character before the ⟦s46⟧ stamp, stamp kept) · P201 no final stop (0094). **22 P-numbers** (23
entries). No stamp moved: every new or removed stop falls inside an existing ⟦s⟧ or, for P192, beside the existing ⟦s46⟧.

**Folded, figure caption (`data/plate-figures/7770.tsv` + Latin `[fig:]` together, no tei-patches entry):** P120 f02: the first
(left-bar) *Subal-ternae* → *Subal.-ternae* in the tsv caption and the Latin `[fig: f02 | …]` line (0027 ⟦p2⟧ ⟦s1⟧); the tsv note's
"side bars Subal.|ternae (both)" → the left with a point, the right without. English caption "Subalterns": unchanged. **1.**

**Recorded, already folded:** P175 (553–556 table): the TEI entry is added now (the `<list>` items get their left cells as `cell |
cell`, row 14's *non*, rows 21–24's left cells corrected, `<pb n="0553"/>` moved from the table's first cell to the first list item);
Latin 0058 body unchanged since the orchestrator's stint-19 fold, and the regeneration reproduces it exactly. **1.**

**Frontmatter that followed a patch (Latin AND English together, C13 P7/P23 precedent):** `incipit:` 0024 *un versalia,* → *universalia,
illa* (P114; the chunker's 8-word cut now ends one word later), 0051 *Affirmatio:* → *Affirmatio.* (P168), 0053 *nabent* → *habent*
(P171). **0058 `colFirst` "0555" → "0553"** (Latin and English): with [0553] at ⟦p1⟧ since the stint-19 fold the chunk's first anchor is
0553, and the regeneration says so; the stint-19 fold had left the old value. 0057 `colLast` "0554C" unaffected.

**NOT folded:** none.

**Applied otherwise than written (each a matter of form, sense as filed):**
- P143: filed at 492B; the comma stands before `<pb n="0492B"/>`, so the entry declares **0492A** (the audit checks the column of the
  edit).
- P175: declared **0554C**, the column of the first changed character (the first list item, before the moved mark); the table spans
  553–555.
- P108, P110: the TEI and the chunk carry a column mark inside the filed phrase (*in [0459C] affirmat one*; *praedicta [0459D] sint*);
  the finds include it, the edits do not touch it.
- P113, P118: colon set close (*habebit:*, *subjecta:*), the TEI's and the chunks' style (no ` : ` anywhere in the TEI), not w2's spaced
  colon.
- P166: one P-number, two TEI entries (522A table row; 525 list row *Homo justus non est*).
- P192: the edit is the one character before ⟦s46⟧; the stamp is kept (checked: every chunk's stamp and anchor sequence unchanged).

## Fixer (after the blind read)
Fixer pass, 2026-12-22. Reports `data/briefs/7770-BLIND-READ-{A,B,C,D,E}.md` (A 0000–0017, B 0018–0035, C 0036–0053, D 0054–0072,
E 0073–0094); orchestrator rulings as given to the fixer. Each item re-read Latin twin against English before editing. English only;
no Latin chunk edited; no ⟦p⟧/⟦s⟧ stamp, column anchor or frontmatter changed (checked by script on all 28 edited chunks against the
pre-fix copies). `verify-english 7770` OK (95 chunks); `plate-gate 7770` OK.

### Part 1. Fixes (before → after)
**Our negation-scope fixes (12 sites):**
- **B-3 0025 ⟦p1⟧⟦s63⟧ 466C** *non enim est justus omnis homo*: "for every man is not just" → "for not every man is just". DONE.
- **B-8 0031 ⟦p2⟧⟦s25⟧ 480D** *nec omnino quotiescunque*: "not at all, whenever" → "not altogether, whenever" (= ⟦s28⟧). DONE.
- **C 0042 ⟦p1⟧⟦s6⟧ (lemma 510B)** *alterum vero minime*: "but the one not at all" → "and the one not" (the lemma's English names the
  usual outcome "the one"). **0043 ⟦p1⟧⟦s81⟧** "But the other not at all" → "And the other not". DONE (both).
- **D F58-1/F61-1 0058 table**, the six *Non est … omnis* rows (⟦p2⟧, ⟦p6⟧, ⟦p10⟧, ⟦p14⟧, ⟦p18⟧, ⟦p23⟧): "Every man is not" etc. → "Not
  every man is.", "Not every not-man is just.", "Not every not-man is.", "Not every man is not-just.", "Not every man is just.", "Not
  every not-man is not-just." 0061 ⟦p15⟧ already "Not every …": unchanged. Every row of both tables re-checked against its Latin row
  after the change (the *Est …* cells, the *quidam* and singular rows, the hyphen of the infinite term): all consistent. DONE.
- **D F66-2 0066 ⟦p2⟧⟦s8⟧ 573C** *Haec conjungere non necesse est, ut sit verum*: judged at the text: the *non necesse* governs *ut sit
  verum* (⟦s7⟧ *juncta vero qualitatem veritatis amittunt*, ⟦s9⟧ *Potest enim … non tamen esse bonus*), not *conjungere*. "It is not
  necessary to join these so that it be true" → "To join these, it is not necessary that it be true". DONE.
- **D F55-1 0055 ⟦p3⟧⟦s19⟧ 547D** *non omnino veram necesse est esse*: judged: the sentence's own conclusion is the flat *ergo non necesse
  est … veram esse* and *potest fieri ut utraeque sint falsae*; necessity has no degrees, so "not altogether necessary" says what the
  argument does not. → "not at all necessary". DONE. (⟦s16⟧ *sed non, inquit, omnino* "not altogether" = "not in every case": stands.)
- **D F71-2 0071 ⟦p6⟧⟦s5⟧ 584D and ⟦s11⟧ 585B** *non omnino interclusum est ut esse non possit*: judged: the claim (Trajan's forum,
  ⟦s5⟧–⟦s6⟧) is that what is not is not barred at all from being possible; "being shut off so that it cannot be" is all-or-nothing, so
  "not altogether" implies a partial shutting-off the argument never has. → "not at all shut off" (both). Supersedes stint 23's
  *non omnino* note (which held "not at all" would assert the opposite strength). DONE.
- **E 0083 ⟦p2⟧⟦s15⟧ 614B** "For to practise medicine is both possible for me, and not possible." → "For it is both possible for me to
  practise medicine, and possible not to." (the *non* with the act; ⟦s16⟧ *ambulare et non ambulare*). DONE.
- **E 0083 ⟦p2⟧⟦s41⟧ 615D** *Non modo omne … non potest*: "Not only everything which is said to be possible cannot be of contraries" →
  "Not only is not everything which is said to be possible able to be of contraries" (⟦s21⟧ *non omnis potestas valet opposita*). DONE.
- **E 0080 ⟦p1⟧⟦s13⟧ (lemma 606D), 0081 ⟦p1⟧⟦s25⟧ 610C** *non erit possibile utrumque*: "both will not be possible" → "it will not be
  possible for both". DONE (both).

**Other fixes (construal, quotation, referent, idiom, register):**
- **B-1 0023 ⟦p2⟧⟦s23⟧ 460C** "if only" → "merely if". DONE.
- **A-2 0001 ⟦p1⟧⟦s80⟧ 397B** "For Andronicus, whom Alexander has truly and stoutly refuted, does not think this book to be
  Aristotle's." DONE.
- **A-8 0017 ⟦p1⟧⟦s8⟧ 443A** "but since he did not say thus: But there is one enunciative speech, …" (the wording Aristotle avoided, set
  as ⟦s12⟧ sets it). DONE.
- **A-3 0003 ⟦p1⟧⟦s118⟧ 404C** *proxime*: "nearly" → "proximately". §0 had no row; the other *proxim-* sites are comparative of closeness
  (0086 ⟦s16⟧, 0089 ⟦s25⟧ "most nearly", 0003 ⟦s22⟧ *non proxime* "not from close at hand") and stand. DONE.
- **C 0050 ⟦p1⟧⟦s15⟧** list comma supplied in the English only: "just is not, not-just is". DONE.
- **C 0038 ⟦p2⟧⟦s28⟧** *sed magis quoniam contingit esse*: "that it is possible for it to be" → "that it happens to be" (the same
  sentence renders its two earlier *contingit* "happens"). DONE.
- **D F66-3 0066 ⟦p3⟧⟦s1⟧ (lemma 575A)** "*That therefore, if anyone say simply that complexions come about, it follows that one says very
  many inconveniences, is manifest.*" (*quoniam* = "that", *contingit dicere* "it follows that one says"). DONE.
- **D F67-1 0067 ⟦p1⟧⟦s7⟧ 575D** *dicere contingit*: "it is possible to say" → "it follows that one says". (*Quoniam igitur* there opens
  Boethius's paraphrase without *manifestum est*: "Since therefore" kept.) DONE.
- **D F63-3 0063 ⟦p2⟧⟦s1⟧ (lemma 567C)** "*That therefore, the name and the verb being transposed, the affirmation and negation be the
  same, is manifest.*" DONE.
- ***contingit*, the rest of the work:** 85 sites surveyed. Kept "it is possible" where *contingit* renders the lemma's modal (the
  *angulares contingit veras esse* lemma and its quotations 0053–0055; 0039 where Boethius himself glosses *non nobis contingit dicere,
  hoc est impossibile est dicere*; 0094) and "contingent" in the modal chapters; "it happens" elsewhere. No further site changed.
  §0 row amended with the four senses and the 0066/0067 departure.
- **D F58-2 0058 ⟦p26⟧⟦s2⟧ 555A** "putting affirmations indeed in the place of negations, but through negations in the place of
  affirmations, was confounding the whole order." DONE.
- **D F72-1 0072 ⟦p1⟧⟦s35⟧, ⟦s85⟧** *Videsne* "Do you see" → "Dost thou see" (as 0062, 0085). DONE (both; no other "Do you see" in the work).
- **E 0081 ⟦p1⟧⟦s10⟧ 609D** "…that which is necessary to be will become what is impossible." Stint 25's crux corrected in place. DONE.
- **E 0074 ⟦p2⟧⟦s13⟧** "never opposed to an affirmation as its contradictory"; **0089 ⟦p2⟧⟦s43⟧** "why these are not opined to be
  contraries"; **0082 ⟦p2⟧⟦s10⟧** *dandae tamen manus sunt* "yet we must yield the point". DONE (all three).
- **Latin negative idioms (ruled):** **0053 ⟦p2⟧⟦s1⟧** *quae sine nulla determinatione dicebantur*: "without no determination" →
  "without any determination". **0041 ⟦p2⟧⟦s6⟧** *an nullus omnino aliquid, nec in affirmatione nec in negatione praedicat*: "anything
  neither in affirmation nor in negation" → "anything, either in affirmation or in negation". **0046 ⟦p4⟧⟦s17⟧** *Qualitate igitur
  potius quam nulla discrepant quantitate*: "rather than by no quantity" → "rather than by any quantity". ⚑ JUDGED: the ruling keeps a
  literal English "that already reads correctly (e.g. 'rather than none')"; this site's English was not "rather than none" but
  "rather than by no quantity", which for an English reader names *no quantity* as the rejected alternative and so implies they DO
  differ in quantity (reader C). *quam nulla* after *potius* is the pleonastic *nullus* = *ullus* after a comparative, the *sine nulla*
  class; rendered by its sense. Orchestrator to revert if "rather than by no quantity" was meant to stand. Each of the three: Latin
  printed negative kept in the twin; its earlier crux (0053, 0046 stint 15/17; 0041 none) now carries this rendering.

### Part 1. New `[cj:]`
- **FIRED 0052 ⟦p1⟧⟦s4⟧ 531D** (second occurrence): `man is not unjust [cj: *non est injustus homo*; read *non est non justus homo*, "man
  is not not-just"]`. The gloss is the house form of 0051's and 0052's glosses ("man is not not-just") rather than the ruling's word
  order "is not not-just man"; same sense. Stint 17's crux-only verdict (531D class) superseded by ruling.
- **FIRED 0071 ⟦p6⟧⟦s8⟧ 585A**: `of what is able not to be [cj: *non esse potest*; read *non potest esse*, "what cannot be"]`. At the
  text: ⟦s7⟧ has just said what can not-be is *non necesse esse*; ⟦s8⟧ as printed denies exactly that of it and assigns it *necesse est
  non esse, id est, nullam essentiam habere*, which is the profile of what cannot be (⟦s20⟧). The placement of *non* reverses the
  sentence: polarity by effect.
- **FIRED 0013 ⟦p1⟧⟦s50⟧ 434A**: `is nothing not, [cj: *nihil est non, quoniam*; read *nihil est, non quoniam*, "is nothing, not
  because"] since it signifies nothing, but since …`. The plate's comma (all copies, stint 6) makes the English give as the reason the
  very ground the *sed* clause rejects; 582C comma-shift form.
- **NOT FIRED 0012 ⟦p1⟧⟦s5⟧ lemma 429A** *quae circa sunt* (A-6). The commentary does argue from *complectitur* (⟦p2⟧⟦s6⟧), but 7771's
  printing of the same lemma (src/latin/7771/0005 ⟦p11⟧⟦s2⟧) also reads *illa vero quae circa sunt*, and 7771's commentary uses both
  (*circa ipsum praesens est, idque complectitur*). The second condition fails: crux only, stint 5's crux stands.

### Part 1. Crux only / stands (verdicts recorded)
- **A-1** 393A *Vegetius* → "Vettius": stands (RULED: a variant of the same person's name is normalized). **421B *Aristoteles***
  "Aristotle": stays crux (a printed name naming a DIFFERENT person is rendered as printed). **A-4** = 421B: crux stands. **A-5**
  *Tirtamus* "Tyrtamus": stands (normalized spelling, ruled). **A-9** 0017 ⟦s65⟧ *unum quodque subjectum*: crux stands, no marker.
- ***coeperit*** read *ceperit* (430B, 431B, 431C): stands (Pattern 9 ruling); reader A's request for a marker declined by ruling.
- **B-4** 0025 ⟦s75⟧ *Haec ergo, non omnis, et quidam*: crux only (English literal). **B-5** skipped (ruled). **B-9** 0034 ⟦s14⟧
  *sententia Aristotelis omnino non sequitur*: stands.
- **C 0052 ⟦s7⟧ *privatoriam*** (case slip): crux only (stint 17's crux stands; reader C's lean to `[cj:]` declined). The ***infinitae /
  indefinita*** items (0047 ⟦s24⟧, 0052 ⟦s37⟧, 0053 ⟦s3⟧, 0054 ⟦s31⟧ = F54-1): crux only.
- **D F63-1** 566D repeated example: crux stands (ruled). **F72-2** 589A *Non autem perfecte*: stands as read. **F57-1** 551A *principio*:
  crux only (531D class, ruled). **F67-2** 576C *neque hac differentia*: crux only (recorded here; English literal). **F54-1/F54-2**:
  crux / no smoothing. **F72-3** *Plures*: crux. **F55-2** 547B *contrariae* construal: stands. **F66-1** *non re tenent*: stands (crux,
  ruled).
- **D F60-1 0060 ⟦p2⟧⟦s42⟧ *Simplex*** judged at the text: crux only, no marker. *Simplex … haec oppositio* construes as the opposition of
  the SIMPLE (finite-name) propositions, set against ⟦s43⟧'s *universali affirmationi ex infinito nomine*; it does not reverse the
  sentence (both negations do oppose the universal affirmation, which is what ⟦s42⟧ says), so it is not polarity by effect.
  **Stint 20's crux corrected** in place: it quoted *Haec ergo simplex oppositio sibi consentire non potest, nam et illa … perimit, et
  illa …*, which the twin does not carry (twin: *Simplex ergo haec oppositio sibi non potest consentire, illa enim tollit …, illa partem
  diffinite …*); the English renders the twin. The fixer did not re-open the plate.
- **E 0074 ⟦p2⟧⟦s36⟧** *quas negationes esse dicit*: crux only (English literal). **0093 ⟦p4⟧⟦s4⟧ *homini***: crux (stint 29's crux stands;
  all three copies print it). **0089 ⟦p2⟧⟦s39⟧ *ei opinioni***: crux (ruled). **0078 ⟦p2⟧⟦s12⟧** `[cj:]` stands; its crux now adds the
  appositive construal (done).

### Part 2. Glossary consolidation
DONE: a consolidated table after the stint-1 additions in §0 (about 150 terms from the "Terms" bullets of stints 15–29), plus four §0
rows amended with their stated departures (*contingere* four senses + the 0066/0067 departure; *medietas* "middle"/"half"; *colligere*
literal sites; *sigillatim*/*singulatim* pointer). No chunk English changed for it. **Two renderings of one term in one sense, no
stated reason (reported here; RESOLVED by Wilson 2026-12-22, see the §0 rows: 1, 2, 4, 6, 7 changed; 5 *speculari* stands, the sense
varies; 3 *ambulabilis* still OPEN, because 7771 and Boethius's own gloss "walkable, that is, what can walk" support "walkable"):**
1. *commentatio*: "commentation" (0014, 0035, 0046 ×2, 0062, 0077) vs "commentary" 0072 ⟦p1⟧⟦s63⟧.
2. *caligo*: "fog" (0026, 0034, 0052) vs "darkness" 0064 ⟦p2⟧⟦s1⟧.
3. *ambulabilis*: "able to walk" 0046 ⟦p4⟧⟦s12⟧, ⟦s29⟧ vs "walkable" (0073, 0084, 7771).
4. *singulatim*: "one by one" 0066 ⟦p2⟧⟦s1⟧ vs "singly" 0076 ⟦p11⟧⟦s2⟧ (stint 24 gives a nearness reason only).
5. *speculari*: "speculate" / "contemplate" / "regard" / "consider"; *speculatio*: "speculation" (0016, 0094) vs "consideration" (0057).
6. *tollere* (not the moved-word sense): "do away with" (ruled, most sites) vs "destroys" 0060 ⟦p2⟧⟦s42⟧, "take away" 0060 ⟦p2⟧⟦s14⟧,
   0085 ⟦p5⟧⟦s3⟧ (and 0040 ⟦s13⟧, 0041 ⟦p2⟧⟦s19⟧ in stints 13–14).
7. *consentire* of propositions: "consent" (house) vs "agree" 0071 ⟦p6⟧⟦s28⟧, 0073 ⟦p4⟧⟦s10⟧ ×3, ⟦s14⟧, ⟦s18⟧.
