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
