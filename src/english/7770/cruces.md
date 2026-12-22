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
| *placitum; secundum placitum* | pleasure; according to pleasure | 301C | **departure from 7784** ("by convention"); follows 7787. Literal, so that *secundum ponentium placitum* "according to the pleasure of those who posit" keeps its agent |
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
| *contingens; contingere* | contingent; to be possible / to happen (by sense) | 329B | *futura contingentia* "future contingents" |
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
| *sigillatim* | one by one | 354C | |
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
| *medietas* | mediation | 395B | *per intellectuum medietatem* "through the mediation of the understandings" |
| *conceptio (animi)* | conception (of the mind) | 395C | |
| *qualitas* | quality | 395C | *vocis quaedam qualitas* "a certain quality of utterance"; of propositions (*qualitas* = affirmative/negative) also "quality" |
| *quantitas* | quantity | 400C | of propositions (universal/particular) "quantity" (7784/7787/7789) |
| *simpliciter* | simply | 399B | as 7772 |
| *secundum aliquid* | in respect of something | — | not in this work's Latin (0 hits); listed by the brief |
| *determinatus / indeterminatus; determinatio* | determinate / indeterminate; determination | 394A / 466D | 394A *per linguam determinata* "determined through the tongue" (participle) |
| *consequentia* | consequence | 398C | *consecutio* does not occur (0 hits) |
| *colligere* | to infer | (ruled) | 398B *colligerentur* is the literal "be gathered together" (of men), and 398B *collecti* "gathered" (understandings): not the logical sense |
| *passibilis* | passible | 398B | kin to *passio* |
| *utilitas* | utility | 398B | |
| *considerator* | considerer | 398C | the agent noun kept |

**Running lists (binding to keep up, every stint):**

- ***placitum*** (7771 "pleasure; according to pleasure"; tier ruling OPEN, do not switch): 39 hits in our Latin, first in chunk 0008.
  Sites logged so far: none (chunks 0000–0002 have none).
- ***animus*** (rendered "mind", as 7769; tier split pending "mind"/"spirit"): 74 hits. Logged: 395A s39 *in animi intellectibus*
  "in the understandings of the mind"; 395B s40 *intellectus animi* "the understandings of the mind"; 395C s41 *animi medius …
  intellectus* "the mediating understanding of the mind"; 395C s44 *conceptiones animi* "the conceptions … of the mind"; 396A s53
  *animus exspectat audire* "the mind still expects to hear"; 397C s81 *de intellectibus animi* "about the understandings of the
  mind"; 398B s93 *passiones animi* "passions of the mind" (beside *passiones animae* "passions of the soul", 397C, 398A: kept apart);
  398C s97 *animum … adverterit* "has turned his mind".
- **Lemma differences from 7771's printing of the same lemma:** 398D *Primum oportet constituere quid sit nomen, et quid **sit**
  verbum, postea quid negatio* (7770) vs 7771 (296C) *… et quid verbum, postea quid **est** negatio*. Each translated as printed.

## §1. CONVENTIONS

1. 7771's conventions hold: examples in roman, capitalised as printed, unquoted when a whole proposition; a cited single word in
   quotation marks (393D *hic sermo, "man"*, *"blictiri"*); titles italic (*On Interpretation*, *On the Art of Poetry*, *On the Soul*,
   *On Affirmation and Negation*); the *Analytics* and *the ten predicaments* as Boethius names them; Greek carried verbatim.
2. Lemmata (Boethius's Latin Aristotle) are italic paragraphs, translated as Latin (no English Aristotle), as Migne sets them.
3. Verse quotations (396B) run in, as printed; *tu*-forms "thou".
4. Tables the TEI carries as text are text (one English row per printed row, cells ` | `); only f01/f02 are `[fig:]`.
5. Names in established English form (Porphyry, Themistius, Theophrastus, Andronicus, Aspasius, Alexander), except where the
   printed name is a different name (393A *Vegetius*: question below).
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

## Stint 1 (chunks 0000–0002; 393A–398D; 2,298 Latin words)

Pages collated word by word at the plate: **p202 (393/394), p203 (395/396), p204 (397/398)**, every column, 300 dpi, with w3/w2 at
the three faults. Text = TEI except P83–P85. Chunk boundary: 0000–0002 = 2,298 words; the next boundary (0003, 2,683 words, one
printed paragraph) would make 4,981, so the stint stops at 398D. p205 (399/400) onward is owed to stint 2.

- **0001 ⟦s2⟧ 393A *Vegetius praetextatus*.** The plate prints *Vegetius prætextatus* (lower-case p). The translator of the
  *Analytics* via Themistius is Vettius Agorius Praetextatus; *Vegetius* is another name. Rendered "Vegetius Praetextatus" (name as
  printed, capitalised as a name). No marker. **Ruling asked** whether the names rule turns *Vegetius* into "Vettius".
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
