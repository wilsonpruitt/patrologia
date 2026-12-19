# *In librum De interpretatione, editio prima* (text 7771, work 2778; PL 64.293D–392D), cruces

Boethius's first (shorter) commentary on Aristotle's *De interpretatione*, two books, printed by Migne among the logical works
(running heads *IN LIBRUM DE INTERPRETATIONE EDITIO PRIMA* / *AN. MANL. SEV. BOETII*). The lemmata are Boethius's own Latin Aristotle
and are translated as Latin (tier brief: no English Aristotle read or followed, nothing "corrected" toward the Greek).
Stint 1 (C11a, Opus, 2026-12-19): plate read of the whole work (pp. 150–201 of `raw/scans/pl064/pl064.pdf`, every page, corners
first) for paragraph breaks, foot notes of every layer, Greek, figures and tables; nine TEI patches; two figures (f01, f02) rowed,
traced and viewed; chunk (35 chunks, 43,803 words); sentence anchors (stamped once, 342 paragraphs, 2,148 sentences); chunks
**0000–0002** (cols 293D–301C, 2,978 Latin words) translated and collated word by word at the plate (pp. 150–154). Later stints
append below under their own headings and KEEP §0–§2. **This glossary is the glossary of record for C14** (the *editio secunda*).

**Apparatus fired in 0000–0002: 1 `[sic:]` · 3 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists in the work).**

## Titles, bounds, layout (reported, NOT changed)

- **Plate title block (p150, under the end of *In Categorias*, which fills 293A–C and 294A–C):** `AN. MANL. SEV. BOETII / IN LIBRUM
  ARISTOTELIS DE INTERPRETATIONE / LIBRI DUO. / EDITIO PRIMA, SEU MINORA COMMENTARIA. / LIBER PRIMUS.` Our TEI carries only the last
  two lines (→ `## FIRST EDITION, OR THE LESSER COMMENTARIES.` / `## BOOK ONE.`); the rest is not added. Wilson decides site title
  and byline.
- The work begins at 293D (left column under the title block) and runs on at 294D; it ends at **392D** (*secundae editionis series
  explicabit.*) at the foot of p201 over a double rule.
- **PAGE MAP AND ITS BREAK.** pp. 150–170 = (col+7)/2 (p150 = 293/294 … p170 = 333/334). Our scan then **repeats two leaves**: p171 =
  331/332 again, p172 = 333/334 again. From p173 (335/336) to p201 (391/392) the map is **(col+11)/2**. Signatures: p152 `PATROL. LXIV.
  / 10`, p168 `/ 11`, p186 `/ 12`. Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`: (col+7)/2 throughout the pages
  checked (p144, p150–153, p163, p164, p178 = 349/350).
- *LIBER SECUNDUS* is full width in the middle of p176 (341/342): 341A and 342A above it close Book I, 341B–D and 342B–D below it open
  Book II. The chunk edge 0016 `…0342A` / 0017 `0341B…` is that two-column order, not a fault.
- **Paragraphs:** the TEI's paragraph breaks are the plate's on every page (lemma paragraphs set in italic, commentary paragraphs
  indented); no paragraph patch. 342 stamped paragraphs (including the two figure blocks and the rows of the text tables). Longest:
  1,057 words (chunk 0018 ⟦p1⟧); none over 1,600. The introduction *Magna quidem…* (293D–296B, 710 words) is one printed paragraph.
- **Foot notes: CHECKED ZERO** on all 52 pages, every layer. `data/plate-notes/7771.tsv` is the header row only (the A7 convention for
  a checked zero); injector: 0 notes, 0 injected, 0 skipped.
- **Greek:** 294D Περὶ ἑρμενείας (printed so in BOTH printings, read at 600 dpi on ours and 400 dpi on the second: ε, not η; kept as
  printed), 309C τὸ τρέχειν, τοῦ τρέχειν; 314C λόγον, λόγος, λόγον; 318C Περὶ σοφιστικῶν ἐλέγχων. All agree with the TEI. Greek is
  carried verbatim in the English.
- **Figures (A8):** two woodcuts the TEI lacks, rowed in `data/plate-figures/7771.tsv`, traced, SVGs viewed (both clean):
  - **f01** p163, 320C–D, after *sit autem harum talis descriptio:* — five circles: *Substantia. / Accidens. / Vniuersale. /
    Particulare.* (centre empty), bars *Asystaton* (×2), *Et in subiecto non est / De subiecto dicitur*, *De subiecto non dicitur /
    Et in subiecto e t.*, diagonals *neq; in subiecto est*, *& in subiecto est*, *de subiecto dicitur*, *neq; de subiecto dicitur*.
    **Crux (stint 1, for the stint that reaches 320C):** this is the Categories' fourfold scheme of things, not the square of
    contraries/subcontraries the sentence announces. Printed so in BOTH printings. Recorded, not moved; translate the caption as
    printed.
  - **f02** p164, 321B, after *Sit autem plenissima hoc modo descriptio.* — square of opposition, headings *Affirmatio universalis /
    Negatio universali* (final *s* absent in both printings), circles *omnis / nullus / quidā … homo iustus (non) est*, bars
    *Contrariae, Subalternae (×2), Subcōtrariae*, diagonals *Cōtradictoriae* (×2).
  - The injector sets both after the paragraph that contains the anchor words, so **f01 stands after 321B with f02**, not at 320C
    where the plate has it (the paragraph runs on over the column break). Both in chunk 0009.
- **Tables the TEI carries as text** (7787 convention: one English row per printed row, cells joined ` | `; no `[fig:]`): 345B (full
  width, *Affirmatio/Negatio*), 345D (*Angulares*), 346D, 349D/350D (*Oppositae / Consentaneae*), 354A–B (*Contradictio*), 367D/368D
  and 369A/370A (the two *Oppositiones* tables), 369B–C, 370D/371A, 371C/372C (brace table), 372D/373A, 373B/374B, 375A, 377A/378A,
  390A–B.
- **TEI anchor sequence (pbMonotonic false):** six descents — 342A→341B, 346B→345B, 368D→0367, 372C→371C, 374B→0373, 378A→377A —
  are the plate's two-column reading order around the full-width *LIBER SECUNDUS* (p176) and around full-width tables (bare anchors
  0367, 0369, 0373 are the TEI's table anchors). Band anchors repeat at 345B, 346B, 371C, 372C, 374B, 377A, 378A for the same reason.
  **No fault; no patch.**

## §0. GLOSSARY (whole work; read ahead in all 35 chunks; binding for later stints and for C14)

Wilson's rulings are binding: *colligere* "to infer", *subalternus* "subaltern". First column = first occurrence in our Latin.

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
| *praedicamentum* | category | 295B | as the A-tier; 295B *ex significantibus per se praedicamentis* "from categories signifying through themselves" kept so |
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

## §1. CONVENTIONS

1. **Lemmata** (Boethius's Latin Aristotle) are separate italic paragraphs in Migne and in our Latin (`*…*`); the English keeps them
   italic, whole paragraphs, stamps inside the asterisks as in the Latin. Re-quotations inside the commentary stay roman as printed.
2. **Examples** are printed in roman, introduced by *ut*, *ut est*, often capitalised after a colon (*ut: Homo currit*); the English
   keeps roman and the capitalisation as printed (*Man runs*). Single mentioned words stay unitalicised as in the Latin (*as is man*);
   *non* mentioned as a word (300A) is "the negative adverb, not" (Pattern 7: carried). Italic only where Migne sets italic (*si,* 296A
   → *if,*).
3. **Pattern 8:** punctuation as printed, incl. the run-on at 298C s38 (*eaedem significant autem*, no stop).
4. **Pattern 17:** *tu* forms "thou" (Virgil 296B *flecteris* "thou art bent"; 297D *invenies* "thou wilt find"; 300C *intelligis*).
5. **Migne's parentheses** (*(ut dictum est)*) are translated inside the same parentheses.
6. **Greek** carried verbatim, never transliterated or corrected.
7. **Tables the TEI carries as text** are text (one English row per printed row, cells ` | `); only f01/f02 are `[fig:]`.
8. **Titles mentioned**: *On Interpretation*, *On Animal* italic (the book-titles Boethius names); *the second edition* = his *editio
   secunda* (C14).

## §2. TEI patches (`data/tei-patches/7771.json`, 9, all applied by `chunk-work.mjs`)

| col | change | ground |
|---|---|---|
| 297B | `intellectus,,\nvox littera` → `intellectus,\nvox, littera` | E11: our scan p152 doubled comma; second printing p152 `intellectus, vox, littera` |
| 301A | `Sed nisi aut esse` → `Sed nisi ei aut esse` | plate p154 prints *ei*; TEI dropped it |
| 314D | `<note>(Ratio enim … definitio.)</note>` → text | printed inline roman in parentheses; markup only |
| 350D | `prae-<LACUNA> \nea quae dicit` → `praedicatum,\nea quae dicit` | E11: our scan p180 blank (dropped type); second printing p178 `prae-|dicatum,` |
| 351A | closing `</LACUNA>` removed | markup only |
| 362B | `<p><emph>DE ENUNTIATIONIBUS MODORUM …</emph></p>` → `</div2><div2><head>…</head>` | plate p186 centred small-capital chapter head |
| 368D | `</div2>` before the first *Oppositiones* removed | no head on the plate there |
| 0369 | `<div2><head>Oppositiones</head>` → `<p>Oppositiones</p>` | *Oppositiones* is the label of the p190 table, as of the p189 one |
| 372C | `Necesse est sese.` → `Necesse est esse.` | plate p191 (300 dpi) |

Not patched (Migne's own, printed in both printings): 297B *rigitur*, 296D *aequeve*, 298D *lapides*, 300D *falsitate*, f02
*universali*, f01 *e t.*; 389A *mulum* (printed so on our scan at 300 dpi; second printing not yet checked: owed to the stint that
reaches 389A).

## Stint 1 (C11a): cruces in 0000–0002

Every marker below was read at the plate on our scan and on the second printing (both print the same).

- **296D, 0001 s23 `[cj: *aequeve*; read *aequaevae*, "coeval"]`.** Plate (p151, 300 dpi) and second printing (p151) both print
  *æqueve*: *aeque* + *-ve* does not construe with *sibimet sint* ("are equally-or to one another"). Boethius's word for species of
  one genus is *aequaevae* (coeval, simultaneous by nature); the English gives "equally" for the printed *aeque* and the marker
  carries the reading.
- **297B, 0001 s7 `[sic: *rigitur*]`.** Both printings *Cum rigitur*: a non-word; sense "Since therefore" (*igitur*).
- **298D, 0001 s48 `[cj: *lapides*; read *lapidis*, "of the stone"]`.** Both printings *intellectum lapides*: a real word (plural
  "stones") that misleads; the sense wants the genitive.
- **300D, 0002 p5 s2 `[cj: *falsitate*; read *veritate*, "from truth"]`.** Both printings *falsitate ac mendacio separata sunt*:
  "falsity and falsehood" says the same thing twice, while the argument (and the lemma *neque verum aut falsum*) needs truth and
  falsity.
- **300D lemma, 0002 p4 s1:** printed *si non esse, vel non esse, addatur* (both printings). Rendered "if to be, or not to be, is not
  added", carrying the printed *non* (Pattern 7); no marker (it construes).
- **300A, 0002 p1 s15:** *si huic adverbium negativum non junxero … id non quod est adverbium negativum* — *non* is the word
  mentioned: "if to this I join the negative adverb, not … that not, which is the negative adverb". Not a negation of *junxero*.
- **295B, 0000 s18 *praedicamentis*:** rendered "categories" by the glossary; here the sense is "terms predicated". Kept.

**Differences between the two printings, 293D–301C (no action, our TEI follows a sound reading in each):** 297B ours *intellectus,,
vox littera* / w2 *intellectus, vox, littera* (patched); 297B ours *id quod intellectu* / w2 *ad quod*; 298C ours *voces]* (a speck) /
w2 clean; 298D ours *quae prima* / w2 *quae primae*.

**Polarity read (0000–0002):** every *non, nec, neque, nullus, nihil, nisi* carried; *neque verum neque falsum* kept as two
negations; 297D *Neque … non … est* / *neque … putant* kept; lemma 300D *si non esse* carried.

## Stint 2 (chunks 0003–0005)

Stint 2 (C11b, Opus, 2026-12-19): chunks **0003–0005** (cols 301C/D–309B, 3,462 Latin words) translated and collated word by
word at the plate on our scan pp. 154–158 (corners 301/302, 303/304, 305/306, 307/308, 309/310; p158 to 309B only, the rest read for
notes). **Foot notes: checked zero on pp. 154–158** (every layer; stint 1's zero confirmed). No Greek, no figure, no table in the
range. Every site below re-read on the second printing (w2 pp. 155–156 = (col+7)/2, corners 303/304, 305/306 read).

**Apparatus fired in 0003–0005: 1 `[sic:]` · 2 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: none** (no entry owed to `data/briefs/7771-PENDING-TEI-PATCHES.md`; the file is not created).

- **303A, 0003 ⟦p4⟧ s5 `severed [sic: *se juncta*]`.** Our scan p155 and w2 p155 both print *a tota compositione se juncta* (two
  words, mid-line, not a line-break division, so the 2026-12-04 join ruling does not reach it): the split of *sejuncta*. Rendered by
  sense beside the marker, as stint 1's *rigitur* (Pattern 10 + 7a⁗-b: the sense is kept outside the quarantine).
- **304A, 0003 ⟦p10⟧ s7 `[cj: *nomina sunt*; read *nomina non sunt*, "they are not names"]`.** Both printings (ours p155, w2 p155)
  *Sed haec naturaliter significant, atque ideo nomina sunt; quod igitur naturaliter significat, nomen non est.* The printed clause
  contradicts the next one and the whole paragraph (animal cries are not names). A dropped negative: literal, with `[cj:]`
  (Wilson's ruling (2), tier brief).
- **306B, 0005 ⟦p2⟧ s4 `[cj: *ut actum*; read *aut actum*, "or an act"]`.** Both printings (ours p156, w2 p156) *principaliter enim
  aut passionem designat, ut actum, ut cum dico, accuso vel accusor*: the *aut … aut* pair is broken and the faithful English makes
  act an instance of passion; the examples (*accuso / accusor*) and the next sentence (*actus passionisque*) want *aut actum*.
- **303C, 0003 ⟦p8⟧ s5 *Ac rursus est hujus constituere subjectum, nominis autem significare subjectum est.*** Both printings.
  Rendered literally "to constitute the subject belongs to this one"; *hujus* has no clear referent (the positor? *hominis*?). Crux
  only: it construes.
- **303D, 0003 ⟦p8⟧ s6 *nomen dicatur quasi notamen*:** Boethius's etymology; *notamen* carried in italics (it is the word argued).
- **302C–303B, 0003 ⟦p3⟧–⟦p6⟧ *equiferus, ferus, equi, homo*:** carried in Latin (roman, as the plate sets mentioned words) because
  the argument divides them into syllables (*fe* and *rus*, *ho* and *mo*); the speech *equus ferus* is "wild horse" (its two words
  are argued as two signifying things, which English keeps). *So, cra, tes* stand with "Socrates".
- **302D, 0003 ⟦p4⟧ s4 *aliquid significare; arbitremur*:** the plate's semicolon (both printings) is kept at the same point
  (Pattern 8).
- **304C–D, 0003 ⟦p12⟧ s17–s18:** *Quare quoniam … intelligit.* has no main clause; the plate's full stop before *Dicatur, inquit* is
  kept (Pattern 8), anacoluthon and all.
- **305C, 0004 ⟦p1⟧ s8 *Catonis, et Catoni, et Catonem*:** "of Cato, and to Cato, and Catonem": the accusative has no English
  exponent and would collide with the nominative Cato that the argument sets against it, so it is carried.
- **305D, 0004 ⟦p2⟧ lemma *nomen vero semper, ut Catonis est, vel non est*:** printed so in both printings; rendered literally ("but
  the name always, as of Cato is, or is not"), no correction toward the sense the commentary gives.
- **308A, 0005 ⟦p8⟧ s1 *proprietatemque contendit Ait enim*:** no stop on the plate (both printings); none supplied.
- **308D, 0005 ⟦p10⟧ s6 *quod cui dicit currit*:** construes ("to whomever he says runs"); no marker.
- **Glossary held:** *praedicamentum* "category" at 305A (*hujusmodi praedicamentum*), 307A (*idem praedicamentum*), 308B (*hujus
  praedicamenti … ipsum praedicamentum*): as at 295B, the sense is "the predicated term", kept per §0.
- **Terms §0 lacks (used here; propose for the glossary):** *inflexio; inflectere* "inflection; to inflect" (305B); *casus rectus*
  "the upright" (305C, *rectum, quasi a nullo inflexum*); *nominativus, genitivus, dativus, accusativus, vocativus, ablativus* by their
  English names (305B–C); *illitteratus sonus* "unlettered sound" (303D); *notamen* carried (303D); *permistio* "mixture" (302D);
  *consignificatio* "co-signification" (303B); *imaginatio* "imagination" (302B); *significantia* "significance" (303A);
  *designativus* "designative" (302C); *quale* "quality" (302C, *unum substantia, alterum quale*); *individuus / generalis* (accidents)
  "individual / general" (307C); *denominative* "denominatively" (307C); *subsistere* "to subsist" (308C); *actio; actus* "action;
  act" (306B); *sibilus* "whistle" (304A); *definitum* "defined" (304D).

**Differences between the two printings, 301C–309B (no action; our TEI follows our scan, which construes at each):** 303C ours
*Non gitur* (the *i* not printed or not inked) / w2 *Non igitur* (TEI *igitur*); 303C ours *nullius separatim* / w2 *nullus
separatim*; 306A ours *aut non est junctum* / w2 *aut non junctum*; 306B lemma ours *de altero praedicantur* / w2 *praedicatur*;
306C ours *segregatur* / w2 *segregratur*; 306C ours *inter haec est* / w2 *inter hae est*. The two printings set the columns with
different line breaks from 303 on (w2 p155–156).

**Polarity read (0003–0005), every *non, nec, neque, nisi, nullus, nihil, nondum, ne … quidem* checked paragraph by paragraph
against the English:** all carried. *nulla … ne imaginatio quidem* (302B) "not even an imagination" (one English negation for the
emphatic pair); *Nec non etiam* (307C) is litotes, "And also"; 304A *nomina sunt* carried without its missing *non* and marked
`[cj:]`; 307D *de nullo alio praedicatur subjecto, nisi tantum in subjecto est* "of no other subject, except that it is only in a
subject"; lemma 305D *neque verum neque falsum* kept as two negations; *nondum* "not yet".

## Stint 3 (chunks 0006–0008)

Stint 3 (C11c, Opus, 2026-12-19): chunks **0006–0008** (cols 309C–317B, 3,490 Latin words) translated and collated word by word
at the plate on our scan pp. 158–162 (corners 309/310, 311/312, 313/314, 315/316, 317/318; p158 collated from 309C, the part stint 2
owed; p162 collated to 317B, the rest read for notes only). **Foot notes: checked zero on pp. 158–162** (every layer, foot of both
columns on every page). Greek re-read: 309C τὸ τρέχειν, τοῦ τρέχειν; 314C λόγον, λόγος, λόγον (agree with the TEI). No figure, no
table in the range. Marker sites and doubtful readings re-read on the second printing (w2 pp. 159, 160, 161 = (col+7)/2, corners
311/312, 313/314, 315/316 read).

**Apparatus fired in 0006–0008: 0 `[sic:]` · 2 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 1**, filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **312D, 0007 ⟦p4⟧ s8 `[cj: *negatione*; read *negatiove*, "or negation"]`.** Both printings (ours p159, w2 p159) *ut enuntiatio
  constitui possit, affirmatio negatione perficitur*: the faithful English says the affirmation is accomplished by negation, while
  the lemma just glossed (*erit affirmatio vel negatio, si quid addatur*) and the next sentence (*homo vivit, affirmatio est; homo non
  vivit, negatio*) want the pair.
- **316C, 0008 ⟦p6⟧ s7 `[cj: *a non Socrate*; read *a Socrate*, "from Socrates"]`.** Both printings (ours p161, w2 p161) *disputare
  unum terminum, a non Socrate alio termino, praedicando disjunxi*: the negation *Socrates non disputat* disjoins disputing from
  Socrates, the other term; the printed *non* makes it "from not Socrates". An intrusive negative that flips the sense: literal +
  `[cj:]` (Wilson's ruling (2), tier brief).
- **313C, 0007 ⟦p8⟧ s11, TEI fault:** TEI `signficant`, plate (ours p160 and w2 p160) *significant*. English "signify"; pending patch.
- **311C, 0006 ⟦p5⟧ s10 *Haec igitur sine compositis in verbo est, nullus valet advertere.*** Both printings (ours p159, w2 p159).
  No construction joins the clauses (the sense wants *hanc … esse*, "that this [force] is in the verb without the things composed, no
  one can perceive"). Rendered as printed, "This therefore without the things composed is in the verb, no one is able to perceive."
  Crux only: every word is sound and no reading of ours is offered.
- **316A, 0008 ⟦p4⟧ s5 *enuntiatio nulla est, quod et cum superiore interrogatione conjungat, tunc …*** (ours p161): *quod* has no
  construction (*quod si*, "but if", is the sense). Rendered literally, "there is no enunciation, that he also join it with the
  question above, then from the conjunction … an enunciation is born". Crux only.
- **316A, 0008 ⟦p4⟧ s6 *neque dicente aliquo … nec respondente, potest quisquam dicere*:** the negation rides on *neque … nec*;
  "neither when … nor when he answers, can anyone say": both negatives carried, no marker.
- **313D, 0007 ⟦p10⟧ s1–s2 *ut. Utinam*:** the plate's stop after *ut* (both printings) is kept: "as. Would that …" (Pattern 8).
  **s4 *Cape, da hoc, Portio*:** printed so (ours p160); *Portio* carried as a name.
- **313D, 0007 ⟦p10⟧ s5:** Virgil's line as stint 1 rendered it at 296B, "Almighty Jupiter: if thou art bent by any prayers"
  (the plate's colon kept). Species names as 0001: optative, vocative, imperative, deprecative, enunciative; *deprecatio*
  "deprecation" to keep it visibly the deprecative species.
- **314A, 0007 ⟦p12⟧ s3 *utrumlibet horum*** "either of these": the plain pronoun, not the modal *(ad) utrumlibet* of §0.
- **313B–C, 0007 ⟦p8⟧ *sententia(e)*** kept "sentence(s)" (as 0005), here in the older sense of a thought held (*instrumentum, id est
  sententiarum*; *per quas proprias sententias demonstremus*); *sensa* "thoughts".
- **315A, 0008 ⟦p1⟧ lemma *Plures autem, quae plura, et non unum*:** elliptical; "which signify" supplied from the first clause.
- **315B, 0007 ⟦p18⟧ s7 *quod est primi opus philosophi*** "which is the work of the first philosopher": literal (first
  philosophy is meant).
- **309D–310A, 0006 ⟦p1⟧:** the Latin examples are rendered in English where they are argued as phrases (*id quod est currere* "that
  which is to run"; *hac ambulatione* "than this walking"); *cur, re, re* (syllables of *currere*) and 0007 *sorex, rex, so, ho, mo*
  are carried in Latin, since the argument divides them into syllables (as stint 2's *equiferus*).
- **Anchor placement:** 0008 ⟦p2⟧ s1 `[0315C]` and ⟦p6⟧ s7 `[0316D]` stand at the end of their clause in the English (the Latin
  word order puts them before the last word); order unchanged.

**Terms §0 lacks (used here; propose for the glossary):** *ad placitum* "at pleasure" (313C; keeps *placitum* one word with
*secundum placitum* "according to pleasure"; 7774 has "by agreement"); *articulus; articularia praepositiva* "article; prepositive
articles" (309C–D; *articulus* "article" as in the tier glossaries); *supellex* "equipment" (313B, as the tier); *sensa* "thoughts" (313B); *instrumentum* "instrument";
*optativa, vocativa, imperativa, deprecativa* (*oratio*) "optative, vocative, imperative, deprecative"; *deprecatio* "deprecation";
*gressibile; bipes* "walking; two-footed" (315A, as 7773); *Hippocentaurus* "Hippocentaur" (310A); *speculatio* "speculation"
(314A); *discretio* "discerning"; *affectus* "affections"; *translatio* "translation" (314C, Boethius's own); *terminus minor / major*
"the lesser / greater term" (316C); *propinque; continue* "near together; continuously"; *inconjunctus* "unconjoined"; *canis
latrabilis / marinus / coelestis* "the barking / sea / heavenly (dog)"; *Metaphysica* "Metaphysics" (315B).

**Differences between the two printings, 309C–317B (no action; our TEI follows a reading that construes at each):** 313A ours *rex
significat,* / w2 *rex, significat,*; 313B ours *oratio rerum naturalium* / w2 *oratorio*; 313B ours *supellectilem* / w2
*suppellectilem*; 312B ours *scpra* and lemma *honinis* (worn sorts on our scan at 300 dpi) / w2 *supra*, *hominis* (TEI follows w2).

**Polarity read (0006–0008), every *non, nec, neque, nisi, nullus, nihil, nondum, minime* checked paragraph by paragraph against
the English:** all carried. 310B *non consistit … nisi in toto* "does not stand, except in the whole"; lemma 311A *Nec si …*
"Not even if thou say"; 311A–B *Non quod omnino nihil … non nihil est* kept as printed; 313C *non dicit non per hoc instrumentum
sensa proferri* kept as two negations; lemma 314B and 315A *si non … addatur* "be not added" carried; 313D *minime* "not at all";
316A *neque … nec … potest quisquam* (above); 316C *a non Socrate* carried and marked `[cj:]`; 317A *Socrates non vivit / non vixit /
victurus non est* carried.

## Stint 4 (chunks 0009–0010)

Stint 4 (C11d, Opus, 2026-12-19): chunks **0009–0010** (cols 317C–324B, 2,711 Latin words) translated and collated word by word
at the plate on our scan pp. 162–165 (corners 317/318, 319/320, 321/322, 323/324; p162 collated from 317C, the part stint 3 owed;
p165 collated to 324B, the rest of it, head *DE REGULIS OPPOSITORUM* and 324C–D, read for notes only and owed to 0011). **Foot
notes: checked zero on pp. 162–165** (every layer, foot of both columns). Greek re-read at 600 dpi: 318C Περὶ σοφιστικῶν ἐλέγχων
(agrees with the TEI; the third letter of the second word is worn). Both figures read at the plate (f01 p163, f02 p164) and their
traced SVGs viewed (clean, same blocks). Marker site and doubtful readings re-read on the second printing (w2 p163, p165 = (col+7)/2,
corners 319/320, 323/324 read). Stopped at 0010 (2,711 words): with 0011 the stint would have run to 4,009.

**Apparatus fired in 0009–0010: 0 `[sic:]` · 1 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 1**, filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **323A, 0010 ⟦p7⟧ s5 `[cj: *hoc non dicit*; read *hoc nunc dicit*, "this he now says"]`.** Both printings (ours p165, w2 p165)
  *Ergo hoc non dicit, in eo vero quod universale praedicatur, ut animal de homine*: the faithful English ("Therefore he does not say
  this") denies what the next clauses go on to state as Aristotle's point (the lemma just glossed, *In eo vero quod universale
  praedicatur … non est verum*). The same formula with *nunc* stands at 318D (*Ergo nunc hoc dicit*). Literal + `[cj:]`.
- **319C, 0009 ⟦p8⟧ s5, TEI fault (E11):** our scan p163 prints *e·se* (the first *s* a damaged sort: a mark at mid-height, read at
  600 dpi), which the TEI copied as `e se`; the second printing p163 prints *esse* cleanly. English "to be"; pending patch toward the
  construing printing. No marker (a printing difference accuses no one).
- **f01, 0009 ⟦p11⟧ caption.** Translated in the order of the tsv row: *Substantia.* "Substance.", *Accidens.* "Accident.",
  *Vniuersale.* "Universal.", *Particulare.* "Particular.", *neq; in subiecto est* "nor is in a subject", *& in subiecto est* "& is in a
  subject" (the ampersand as cut), *Et in subiecto non est* "And is not in a subject", *De subiecto (non) dicitur* "Is (not) said of a
  subject", *de subiecto dicitur* "is said of a subject", *neq; de subiecto dicitur* "nor is said of a subject"; *Asystaton* carried
  (§0). The block's line-break hyphens (*subie-cto*) are not carried. **"And is in a subject" renders *Et in subiecto e t.***, where the
  block has lost the *s* of *est* (both printings; stint 1): sense plus crux (E12), the gap recorded here, not in the caption. Capitals
  as cut (the diagonals lower-case, the bars capitalised). Stint 1's crux stands: the woodcut is the fourfold division of things, not
  the square of contraries and subcontraries that *sit autem harum talis descriptio* (320C) announces; translated as printed. The marker
  stands after 321B with f02 (injector placement, RUN.md ruling), so 321A *Ergo neque superiores …* runs on in the English from 320C,
  as in the Latin, with the anchors `[0320D] [0321A]` adjacent.
- **f02, 0009 ⟦p12⟧ caption.** *Negatio universali* (final *s* absent in both printings, stint 1) rendered "Universal negation", the
  heading's pair with *Affirmatio universalis*: sense plus crux (E12; the dative/ablative *universali* would make no heading).
  *Contrariae, Subalternae, Cōtradictoriae, Subcōtrariae* "Contraries, Subalterns, Contradictories, Subcontraries" (the adjectives
  agree with *propositiones* understood; the text's *hae dicuntur subalternae* is rendered "these are called subalterns" to match);
  *omnis / nullus / quidā homo iustus (non) est* "every / no / some man is (not) just", lower-case as cut; *quidā* expanded.
- **318A, 0009 ⟦p2⟧ s18:** the re-quoted lemma prints *affirmatio et negatio opposita* (singular), the lemma *oppositae* (both read on
  p162); English has one form for both ("opposed").
- **317D, 0009 ⟦p2⟧ s12 *omne contigit*:** printed so (perfect; the lemma has *contingit*). Rendered "it has been possible"; a real form,
  the English does not mislead, no marker.
- **318B–C, 0009 ⟦p3⟧ lemma *Dico autem opponi ejusdem de eodem*:** subject understood; "But I say that they are opposed of the same
  concerning the same" (the affirmation and negation of the previous lemma), kept in the re-quotation at s8.
- **318D, 0009 ⟦p4⟧ s10 *mendaces colligunt syllogismos*:** *colligere* "to infer" per the ruling ("infer lying syllogisms": the
  sophists draw false conclusions). *fallaces argumentatores* "deceitful arguers"; *importunitas* "importunity".
- **322C–D, 0010 ⟦p5⟧ s1 *colligit … totam colligit humanitatem*:** literal gathering (*omnis* "gathers that of which it is predicated,
  and brings it into one body"), so rendered "gathers", not "infers" (the ruling's carve-out).
- **319A–B, 0009 ⟦p6⟧ s6–s7 *si hoc est universale quod de pluribus praedicatur … si hoc rursus est singulare, quod de nullo alio
  praedicatur*:** the *hoc esse A quod B* idiom, subject-first per the ruling ("if what is predicated of several is universal"). The
  definitions without *hoc* (s4 *Universale est quod …*; 0010 ⟦p9⟧ s6 *proprium … est hominis, quod est risibile* → "what is risible is
  a property of man") likewise keep the *quod* clause as subject where the idiom is in play; s4's definition kept "Universal is that
  which …" (the defined term is the subject).
- **319B–C, 0009 ⟦p8⟧ s4 *animal illi inesse affirmatio proposuit. Quae dixit, Homo animal est, et non inesse negatio quae ait …*:**
  the plate's full stop after *proposuit* (both printings) is kept (Pattern 8): "the affirmation put forward that animal is in him.
  Which said, Man is an animal, and the negation which says, Man is not an animal, that it is not in him." The relative *Quae dixit*
  belongs to *affirmatio*; the stop strands it, and the English keeps it stranded.
- **319D, 0009 ⟦p10⟧ s5 *sed etiam omne et universale, id est omne adjecimus universali*:** construes loosely ("but also every and
  universal, that is, we have added every to the universal"); rendered literally. Crux only.
- **321A, 0009 ⟦p10⟧ s19 *hae enim neque verae possunt inveniri, neque falsae*:** the plural predicates say "both"; rendered "can be
  found neither true together, nor false together" so the English does not deny each a truth value (the next clause, *una vera est,
  altera falsa*, is the sense). Both negations carried.
- **321A, 0009 ⟦p10⟧ s22 *si despexeris*:** printed *despexer s* (worn *i*) on our scan, = TEI. *despicere* in its literal sense "to look
  down upon (from above)", "if thou look down upon this in any terms whatever"; not "despise". Pattern 17 "thou". No marker.
- **322C, 0010 ⟦p2⟧ lemma *ut est albus homo, non est albus homo*:** read as Aristotle's pair *est albus homo / non est albus homo*
  after *ut* ("as, a man is white, a man is not white"), not *ut est* "as is" + *albus homo* (which breaks the pair). Both printings
  have no comma after *ut*.
- **322C, 0010 ⟦p3⟧ *Et quod dicat esse universale, non universaliter praedicare*:** literal ("what he means by saying to be universal,
  not to predicate universally").
- **322D, 0010 ⟦p6⟧ lemma *In eo vero quod universale praedicatur, id quod est universaliter praedicare, non est verum*:** "But in that
  in which a universal is predicated, that which is to predicate universally is not true." Kept as printed; the re-quotation at 323A
  is rendered the same way.
- **323C–D, 0010 ⟦p10⟧ lemma *quae universaliter significat ei quae non universaliter*** and the re-quotation (⟦p11⟧ s5) ***quae
  universale significat eidem quoniam non universaliter***: two different printed wordings, both rendered as printed ("that which
  signifies universally to that which not universally" / "that which signifies the universal, to the same, that not universally").
- **324A, 0010 ⟦p12⟧ lemma *ut, omnis homo justus est.*** one example only (both printings); not completed.
- **324A–B, 0010 ⟦p13⟧ s5 *sic quoque nec contrarie, ut utraeque simul sint verae fieri potest*:** *nec* governs *fieri potest*: "so too
  neither contrarily can it come about that both be true at once". One negation, carried.
- **Anchors:** 0009 ⟦p4⟧ s6 and ⟦p10⟧ s6, and 0010 ⟦p5⟧ s1, each hold two printed sentences across a column anchor (`[0318C]`,
  `[0320A]`, `[0322D]`); the English repeats the id (one-to-many), order unchanged. 0009 ⟦p1⟧ `[0317C]` stands after "what is not" (the
  Latin *non [0317C] est*).

**Terms §0 lacks (used here; propose for the glossary):** *inesse* "to be in" (319B, as 7781); *abnuere / annuere* "to refuse / to
assent" (319B; 323C *abnuit* "refuses", as 7788); *importunitas* "importunity" (318B); *argumentator* "arguer"; *fallax* "deceitful";
*sophista* "sophist"; *pugna* "fight" (318A); *perimere* "to do away with" (318B); *natum est (praedicari)* "is of a nature to (be
predicated)" (318D lemma); *universalitas* "universality" (320A, as 7773); *humanitas* "humanity" (322D); *risibilis* "risible" (323B,
as C6/C9); *superfluus* "superfluous"; *angularis* "angular" (§0); *subalternae / subcontrariae / contradictoriae* (as nouns)
"subalterns / subcontraries / contradictories"; *contrarie; contradictorie* "contrarily; contradictorily"; *Alexander Magnus /
Trojanus* "Alexander the Great / the Trojan"; *descriptio* "description" (the figure, 320C, 321B, 322A, 323D).

**Differences between the two printings, 317C–324B (no action unless stated):** 319C ours *e·se* (damaged sort) / w2 *esse* (pending
patch, above); 320A ours *falsæ;inveniri* (a mark squeezed in without a space: a speck) / w2 *falsæ inveniri* (TEI follows w2); 323A
ours *De omni enim homine* / w2 *De omni homine* (TEI follows ours; both construe). The two printings set these columns with different
line breaks (w2 p163, p165).

**Polarity read (0009–0010), every *non, nec, neque, nisi, nullus, nihil, nunquam, neq;* checked paragraph by paragraph against the
English (counted per paragraph: Latin and English agree in all 25 paragraphs):** all carried. The four *non esse* of the 317B lemma kept
in their places ("what is, not to be … what is not, not to be"); 318B *Neque enim se perimunt* "For they do not do away with each other";
320C *nec istae etiam* "not even these"; 321A *neque superiores … neque inferiores* "neither the upper … nor the lower"; 321A *neque verae
… neque falsae* (above); 322A–B *contrariae non sunt … contraria non est*; 322D lemma *non est verum*; 323A *hoc non dicit* carried and
marked `[cj:]`; 323A *in nulla … affirmatione concedit* "he grants … in no affirmation"; 323C–D *non omnis homo albus est* "not every man
is white" (never "no man"); 324A–B *nec contrarie* (above); f01 *neq;* "nor" (×2) and *non est / non dicitur*; f02 *non est*.

## Stint 5 (chunks 0011–0013)

Stint 5 (C11e, Opus, 2026-12-19): chunks **0011–0013** (cols 324C–332B, 3,510 Latin words) translated and collated word by word
at the plate on our scan pp. 165–169 (corners 323/324, 325/326, 327/328, 329/330, 331/332; p165 collated below 324B, the item stint 4
owed: head *DE REGULIS OPPOSITORUM* and 324C–D; p169 collated to 332B, the rest of the page, 332B–D, read for notes only and owed to
0014). Signatures p168 `PATROL. LXIV.` / `11`. **Foot notes: checked zero on pp. 165–169** (every layer, foot of both columns). No
Greek, no figure, no table in the range. Every marker site and doubtful reading re-read on the second printing (w2 pp. 165–169 =
(col+7)/2, corners 323/324, 325/326, 327/328, 329/330, 331/332 read). Stopped at 0013 (3,510 words): with 0014 the stint would have run
to 4,949.

**Apparatus fired in 0011–0013: 0 `[sic:]` · 2 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 2** (punctuation), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **324D, 0011 ⟦p4⟧ s1 `[cj: *definitae*; read *indefinitae*, "indefinite"]`.** Both printings (ours p165, w2 p165) *Quae vero sunt,
  inquit, definitae, ut neque universalem habeant, neque particularem determinationem*: propositions with neither determination are
  the indefinite ones (the lemma glossed, *universalium non universaliter*; 0010 ⟦p1⟧ s2 *indefinitae vocantur*; 325B *indefinitam
  affirmationem negationemque*). The faithful English calls them "definite": a dropped *in-*, literal + `[cj:]`.
- **327C, 0012 ⟦p2⟧ s6 `[cj: *ut non sit simplex*; read *ut sit simplex*, "that it is simple"]`.** Both printings (ours p167, w2 p167)
  *Eoque fit, ut non sit simplex propositionis significatio, et quae unum significet, una sit*: the paragraph has just shown that one
  predicate of one subject signifies single things, so the signification is simple and the proposition one; the printed *non* makes the
  English deny it in the same breath as *una sit*. An intrusive negative: literal + `[cj:]` (Wilson's ruling (2), tier brief).
- **326D, 0011 ⟦p12⟧ s1, TEI fault:** TEI *exemplorum subjecit* without a stop; both printings print *subjecit.* The English has the
  stop. The clause *et in medio exemplorum subjecit* "and he subjoined in the middle of the examples" has no object (the lemma that
  follows is what he subjoined); rendered as printed.
- **332A, 0013 ⟦p6⟧ s3–s4, TEI fault:** TEI *alioque negante. Socrates coenaturus non est*; both printings (ours p169 at 600 dpi, w2
  p169) have NO stop after *negante*: the stamped sentence break is the TEI's, not Migne's. The English runs on across ⟦s4⟧ ("and
  another denying ⟦s4⟧ Socrates is not going to sup [0332A], that both happen true …?"), the question closing at s4's end as printed.
  The anchor `[0332A]` (Latin *coenaturus [0332A] non est*) stands at the end of its clause.
- **327A, 0011 ⟦p14⟧ s4 *Et erit id quod ait aliquis, vel de alio idem.*** Both printings *aliquis*. The words cited are the lemma's
  second clause (*Si autem aliud aliquid de eodem vel de alio, idem*), so *aliquid* (or *ait: aliud*) is the likely sense; but
  "what someone says" asserts nothing false about the argument, so crux only, rendered literally: "And this will be what someone says,
  or of another the same."
- **328C, 0012 ⟦p10⟧ s2 *si quis enim dicat, et tunica alba*:** both printings *et* (sense *est*, "a tunic is white", as the lemma and
  s3). A real word that misleads no one: rendered "and a tunic white", crux only.
- **328D, 0012 ⟦p12⟧ s2 *Nihil autem id circo*:** ours prints *id* at the end of a line and *circo* at the start of the next, no hyphen
  (w2 *id-|circo*, hyphenated): one word by the 2026-12-04 line-break ruling, "for this reason". TEI `id circo` carried as is (a
  line-break artefact, not patched).
- **328A, 0012 ⟦p6⟧ s2 *ut subjecti quoque simplex significatio servet*:** both printings *servet* (intransitive; sense *servetur*).
  Rendered "keep simple"; crux only.
- **328A, 0012 ⟦p6⟧ s3 *vel quodlibet in propositione verbum*:** §0 holds *verbum* = "verb" throughout; here the sense is "any word"
  (the example that follows equivocates in the SUBJECT, *tunica*). Kept "any verb whatever" per §0; the sense is recorded here.
- **328B–329A, 0012 ⟦p8⟧, ⟦p12⟧ *liber*:** the equivocation (*liber* "free" / *Liber* = Dionysius) has no English carrier, so the word is
  carried in Latin, in italics as a carried Latin word (as stint 2's *notamen*), lower-case as printed: "as *liber*", "Dionysius is
  called *liber*, and the free-born man", "a man is *liber* if thou refer it to free birth". *ingenuus* "free-born (man)";
  *ingenuitas* "free birth".
- **328D, 0012 ⟦p12⟧ s2 *talis juncturae quae res sibimet incontextas copulant*:** singular *juncturae*, plural *copulant*; rendered
  "of such a juncture, which couple things not interwoven with one another", the mismatch kept.
- **328D–329A lemma *neque enim est aliquis homo equus*** "for neither is anyone a man horse" and the re-quotation (329A) ***Neque enim
  est aliquid homo equus*** "For neither is anything a man horse": two printed wordings, both rendered as printed. *homo equus* "a man
  horse" (no hyphen, as printed).
- **332A, 0013 ⟦p6⟧ s5 *unus ergo eorum verum dicturus, est alius mentietur*:** both printings put the comma before *est* (sense
  *dicturus est, alius mentietur*). Rendered "one of them therefore is about to speak the truth, the other will lie"; the displaced
  comma is recorded here, not reproduced (it would strand *est*).
- **329D, 0013 ⟦p2⟧ s4 *et ita rursus falsa negatio est in praesentibus quoque idem esse necesse est*:** no stop between the clauses
  on the plate (ours p168); the run-on kept (Pattern 8). s3–s4: the plate's full stop after *veneno peremptus est* splits the example
  pair (*Socrates veneno peremptus est. Socrates veneno peremptus non est, vera est affirmatio*): kept.
- **325D, 0011 ⟦p8⟧ s3** ends with a full stop on the plate (an unmarked question): kept.
- **0013 *utrumlibet*:** the term (*utrumlibet vocamus / vocatur*, 330C–D, s10, s14) "either-way" per §0; where it is the plain pronoun
  with a partitive or an apposed pair (s11 *utrumlibet contingit, aut affirmatio, aut negatio*; s15; s29 *utrumlibet ipsorum*) "either
  one", as stint 3's *utrumlibet horum*. *potentia* (s14) "power" (kept apart from *potestas* "potency") [superseded by the orchestrator ruling in §0: "potency"].
- **0013 ⟦p2⟧ s8 *in singularibus atque individuis praedicamentis*; ⟦p4⟧ s23 *singularium praedicamentorum*:** "categories" per §0
  (sense: the singular predicated terms), as stints 1–2 held it.
- **0013 ⟦p2⟧ s1 *dicit definite, unam semper veram*:** the plate's comma after *definite* is kept ("He says of … , definitely, that one
  is always true"). *privata conspiratione* "by a private conspiracy"; *Veientes* "the Veientes"; *veneno peremptus* "done away with by
  poison" (*perimere* as stint 4).
- **0013 *pransurus / prandere*** "going to dine / to dine"; ***coenaturus*** "going to sup" (two meals, two verbs). *in Arietem* "into
  the Ram". *lavandus* "to be washed".
- **0011 ⟦p6⟧ s1 *Documentum*** "evidence"; *probatio* "proof". ⟦p8⟧ s1 *Tacitae hominum dubitationi* "the unspoken doubt of men".
  ⟦p14⟧ s5 *contendit* "presses on"; 0013 *contendit astruere / probare* "strives to establish / to prove".
- **0012 ⟦p1⟧ lemma *vel cum sit universale universaliter, vel non similiter*** rendered literally "either when the universal is
  universally, or not similarly".
- **0011 ⟦p2⟧ s7 *ad unum idemque relatum*** "to one and the same relative" (the relative term of the familiar list of conditions).

**Terms §0 lacks (used here; propose for the glossary):** *documentum* "evidence" (325A); *probatio* "proof" (325B); *dubitatio* "doubt"
(325C); *inductio* "induction" (326C); *proportionaliter* "proportionally" (326B); *revolvere* "to go back over" (327B, 327C);
*fictitius (exemplum)* "feigned (example)" (328B); *ingenuus; ingenuitas* "free-born; free birth" (328B, 329A); *liber* carried (328B);
*tunica* "tunic" (328B); *junctura* "juncture"; *incontextus* "not interwoven" (328D); *multiplex* "manifold" (329A); *particularitas*
"particularity" (329C); *individuum* "individual" (329C); *calvus; calvitium* "bald; baldness" (330B); *potentia* "power" (330D);
*argumentatio* "argumentation" (330D, as the tier); *astruere* "to establish"; *indiscretus* "undiscerned"; *volubilis* "shifting"
(331C); *eventus* "outcome" (331B); *variabilis; instabilis* "variable; unstable"; *mendax* "lying" (329C).

**Differences between the two printings, 324C–332B (no action; our TEI follows our scan, which construes at each):** 324C ours
*universalter* (so it reads at 600 dpi: *li* worn or run together, no dot) / w2 *universaliter* (TEI *universaliter*); 324C w2 *sum
universaliter* (for *sunt*) / ours *sunt*; 324C–D w2 *negationes sunt, sibi angulariter* (no *si*) / ours *si sibi*; 328C ours *si quis
dicat* / w2 *si quid dicat*; 328D ours *non erit ullus intellectus* / w2 *non erit nullus intellectus* (a double negative in w2 only);
328D ours *id | circo* (no hyphen) / w2 *id-|circo*. The two printings set every page of the range with different line breaks.

**Polarity read (0011–0013), every *non, nec, neque, nisi, nullus, nihil, nemo, nondum, nunquam* checked paragraph by paragraph against
the English (counted per paragraph; where the counts differ the English splits a *neque … aut … aut* into "neither … nor … nor" or
renders *non possit / non potest* as "cannot"):** all carried. 324D lemma *non semper haec quidem vera est* "not always is this one
true"; 325A *Neque enim quidam, aut nullus, aut omnis* "neither some, nor no, nor every"; 325C lemma *nondum est* "it is not yet", and
the re-quotation *et non est* "it also is not"; 325D–326A *non est homo albus / nullus homo albus est* kept apart throughout ("a man is
not white" / "no man is white", never conflated); 326A *neque tamen omnes esse non albi* "and yet not all be not white" (both
negations); 327B *non omnis vera vel falsa contradictio* "not every contradiction is true or false"; 327C *ut non sit simplex* carried
and marked `[cj:]`; 328B *non est illa una affirmatio, neque una negatio*; 329A *nam si jungantur homo et equus, fit nihil*; 329B lemma
*nec in his necesse est*; 329C *non omnes Fabii perierunt* "not all the Fabii perished" (never "none"); 330C *nondum facta est*; 330D
*non interclusum est* "it is not shut off"; 331A *potest non evenire negatio* "the negation can not come about" (the possibility of
failing, not an impossibility); 331C *non est impossibile* "it is not impossible"; 332A *veri … esse non possunt* "cannot both be in
the true" (not "neither"); 332B lemma *et si non est, mentitur*.

## Stint 6 (chunks 0014–0015)

Stint 6 (C11f, Opus, 2026-12-19): chunks **0014–0015** (cols 332B/C–338C, 2,940 Latin words) translated and collated word by word
at the plate. **PDF pages read, column by column (our scan `pl064.pdf`):** 332B–D on **p169** (corners 331/332; the item stint 5 owed,
collated below 332B from *Quod de futuro*); 333–334 on **p170** (333/334); **p171 and p172 opened and read at the corners: 331/332 and
333/334 again** (the scan's repeated leaves; not pixel-identical to p169/p170, a second photograph of the same leaves, same type and
same damage, e.g. *nen fiat*, *emaque*); 335–336 on **p173** (335/336); 337–338 on **p174** (337/338), collated to 338C (*necesse non
est.*), the rest of p174 (lemma *Igitur esse quod est …* and 338C–D) read for notes only and owed to 0016. **Second printing**
(`patrologiaecurs12unkngoog.pdf`): (col+7)/2 holds through the range, it does **not** share our scan's repeat: w2 p170 = 333/334,
p171 = 335/336, p172 = 337/338 (corners read on all three). **Foot notes: checked zero on pp. 169, 170, 173, 174** (every layer, foot of
both columns). No Greek, no figure, no table in the range. Stopped at 0015 (2,940 words): with 0016 the stint would have run to 4,298.

**Apparatus fired in 0014–0015: 1 `[sic:]` · 0 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 3** (one punctuation, one E11, one word), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **333B, 0014 ⟦p1⟧ s18 `[sic: *emaque*]`.** Our scan p170 (300 and 600 dpi) *omnia ex necessitate contingent, vel non contingent.
  emaque et casus, et p ssibilitas, et liberum perit arbitrium*; second printing p170 *contingent,emaque et casus,et possibilitas*. A
  non-word in BOTH printings: Migne's. Carried, with the rest rendered: "[sic: *emaque*] both chance, and possibility, and free choice
  perish" (the singular *perit* has three subjects; English "perish" hides nothing that matters). The sense wanted is a connective or
  a verb of destroying (*itaque*? *perimiturque*?): not decidable from the page, so no reading is offered in the text. The mark after
  *contingent* (ours a point, w2 a comma) is absent from the TEI: pending patch; the English has the comma. *p ssibilitas* (dropped *o*)
  is our scan only (w2 and TEI *possibilitas*).
- **334C lemma, 0014 ⟦p10⟧ s1, TEI fault (E11):** TEI *contingit atcere*; our scan p170 prints *contingit a*-|*cere* with a damaged
  sort at the line end (600 dpi: no clean *d*), second printing p170 *contingit di-*|*cere*. Boethius's re-quotation at 335A (0014
  ⟦p11⟧ s6) has *contingit dicere*. English "to say"; pending patch toward the second printing; no marker.
- **338B, 0015 ⟦p4⟧ s11, TEI fault:** TEI *non omnia ex necessitate vel fiunt, vel fiunt*; both printings (ours p174, w2 p172) *vel sunt,
  vel fiunt*, as the lemma at 337D. English "either are, or come about"; pending patch.
- **333B, 0014 ⟦p1⟧ s19 *Syllogismus aut hujusmodi est*:** both printings *aut* (sense *autem*). A real word; "Or the syllogism is of
  this sort" asserts nothing false (it reads as a second statement of the argument), so rendered literally, crux only.
- **333C lemma, 0014 ⟦p2⟧ *aut enim qui dicit; verus est, aut qui negat*:** the semicolon after *dicit* is printed in both printings
  and kept (Pattern 8: "for either he who says; is true, or he who denies"). After *verus est* ours prints a semicolon (or a comma
  with a speck), w2 a comma, = TEI: the English has the comma. *Nihil igitur neque est, neque fit, nec …*: "Nothing therefore is, nor
  comes about, nor by chance …": the first *neque* is absorbed into "Nothing … , nor" (English cannot carry *nihil … neque … neque*
  without flipping); every other negative is carried.
- **334B, 0014 ⟦p7⟧ s4 *quare definite quoque fuit quodlibet eorum quae facta sunt vere praedicere*:** both printings; *fuit* has no
  complement (sense: "it was [possible/true] to foretell"). Rendered literally, "wherefore definitely too it was, to foretell truly
  whichever of those things which have come about". Crux only.
- **334A, 0014 ⟦p7⟧ s1 *ne forte necesse sit suspicari id quod jam factum est vere dici potuisse antequam fieret, esse faciendum*:** two
  accusative-infinitives on one *id*; rendered "lest perhaps it be necessary to suspect that what has already come about could truly
  have been said before it came about, that it was to be done", the construction left as printed.
- **334B, 0014 ⟦p7⟧ s7 *Non enim qui haec dicit, licet ei laqueum … effugere*:** *non … licet*, "it is not open to him who says these
  things to escape the snare": one negation, carried.
- ***praedicare* / *praedicere*.** The range alternates them (332D–338C). Held apart by the glossary: *praedicare* "to predicate"
  (*praedicari*, *praedicatur*, *praedicatum erat*), *praedicere* "to foretell" (*praedici*, *praedicitur*, *praediceretur*, *praedixit*).
  At 337A (0015 ⟦p2⟧ s20–s21) the two run in one argument (*quidquid vere praedici potest, illud etiam si non praedicatur …*; *sive enim
  praedicatur, sive non praedicatur*), where *praedicare* has its older sense "to proclaim": kept "predicated" so the reader sees the
  printed verb change. 0014 ⟦p9⟧ s1 *quod vere definite praedicatum erat* "what had been truly definitely predicated" likewise.
- **335A, 0014 ⟦p11⟧ s1–s2 *Quatuor differentiis*:** the four are both-true, both-false, one-true-definitely, one-true-indefinitely;
  the plate's punctuation (semicolons) shows them; nothing missing.
- **335C–D lemma, 0015 ⟦p1⟧ s7 *Quare non oportebit neque consulere, neque negotiari*:** "it will not be needful, neither to deliberate,
  nor to busy ourselves": all three negatives carried with the comma, so the English does not read as "need not refrain". s11
  *etiamsi non hic quidem affirmaverit ille vero negaverit* "even if this one has not affirmed, and that one denied" (the *non* covers
  both clauses in the Latin; the English keeps one *not*).
- **0015 lemma ⟦p3⟧ s7 and ⟦p4⟧ s13–s14 *alterum … alterum … alterum*:** Boethius's gloss fixes the reference (more often = growing grey;
  "the other" possible = not growing grey; *alterum vero minime* = growing grey): rendered "the one … the other … the one", the
  lemma and the gloss alike.
- **338B, 0015 ⟦p4⟧ s11 *et aequaliter quidem fiunt, ut egredientem domo amicum videre, fit enim hoc et fit aequaliter*:** both printings
  (ours p174, w2 p172). The clause sits after *in paucioribus vero non fiunt*, so the order of the classes is odd and *fit et fit
  aequaliter* is not the "comes about and does not come about equally" the class wants. Every word real, no false assertion beyond
  the oddity: rendered literally, crux only. *frequentius fiunt; quam non fiunt*: the semicolon is printed in both, kept.
- **338C, 0015 ⟦p4⟧ s16 *Quod si haec impossibilia videmus, quod sumus enim aliquibus ipsi principium*:** both printings; Boethius's
  continuous restatement of the lemma's *Quod si haec non sunt possibilia*, with *quod … enim* not construing smoothly. Rendered as
  printed ("for that we ourselves are the principle for some things"). Crux only.
- **0015 ⟦p2⟧ s19 *scrupulum ipse dissolvit dicens.*** the plate's stop after *dicens* (both printings) kept: "saying." then the
  quotation as its own sentence.
- **0014 ⟦p1⟧ s9 *Evenient namque omnia, quaecunque sunt vel fiunt ex necessitate fieri*:** personal *evenient* with an infinitive,
  kept personal: "For all things will turn out, whatever are or come about, to come about from necessity".
- **Glossary held:** *potestas* "power" (338A, *sed potestate, quae potestas*), *potentia* "potency" (337D lemma *secundum potentiam*),
  per the 2026-12-19 ruling. *utrumlibet* "either-way" throughout (the term, including the lemma's *nec utrumlibet* and *utrumlibet
  fieri* "to come about either-way"); no plain-pronoun use in the range. *colligere* does not occur. *contingere* "to happen" /
  "to be possible" by sense (*contingit dicere* "it is possible to say"; *contingunt inconvenientia* "the inconveniences which
  happen").
- **Anchors:** 0014 ⟦p1⟧ s1 `[0332C]` before "the proposition speaks" (Latin *loquitur [0332C] propositio*); s17 `[0333B]` after "are
  followed by" (Latin *sequitur [0333B] eventus*, passive English); 0015 ⟦p3⟧ s5 `[0337D]` inside "that it [0337D] is first worn out";
  ⟦p4⟧ s10 `[0338B]` before "will come about" (Latin *mutabiliter [0338B] evenient*). Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *casus* (non-grammatical) "chance" (*a casu* "by chance"), split by sense
from §0's grammatical *casus* "case", as 7781's split; *liberum arbitrium* "free choice" (333A, kept apart from *libera voluntas* "free
will" 333C and *propria voluntas* "one's own will"); *moderamen* "governance"; *inconveniens* "inconvenient; (pl.) inconveniences" (335B,
as 7773); *incommodum* "disadvantage" (334B, 334C; NOT 7772's "the inconvenient", so the two Latin words stay apart here, where both
occur); *consilium; consiliari; consiliatio* "counsel; to take counsel; taking counsel"; *consulere; consultare* "to deliberate"
(lemma); *negotiari* "to busy oneself" (intransitive here; 7775 "to deal with"); *praedicere* "to foretell" (above); *pronuntiare* "to
pronounce"; *essentia* "essence" (332C); *eventus* "outcome" (as stint 5); *exitus* "issue" (334B); *principium* "principle" (337C–338C);
*hyperbaton* carried; *continuare* "to set out continuously"; *navale bellum* "naval war"; *vestis* "garment"; *tunica* "tunic" (stint
5); *incidere* "to cut"; *exterere* "to wear out"; *vetustare* "to grow old"; *attritus* "wearing"; *canescere* "to grow grey";
*sexagenarius* "a man of sixty"; *scrupulus* "scruple"; *laqueus* "snare"; *supervacuus* "needless" (kept apart from *superfluus*
"superfluous"); *immutabilis; immutabiliter; mutabiliter* "unchangeable; unchangeably; changeably"; *inevitabilis* "inevitable";
*solertia* "skill"; *verus* (of a speaker) "true".

**Differences between the two printings, 332B–338C (no action unless stated):** 333A ours *nen fiat* (600 dpi; a filled *o*) / w2 *non
fiat* = TEI; 333B ours *contingent.* / w2 *contingent,* / TEI no mark (pending patch, above); 333B ours *p ssibilitas* / w2 *possibilitas* =
TEI; 333C lemma ours *verus est;* / w2 *verus est,* = TEI; 334A ours *ut non fiat* (no stop) / w2 *ut non fiat.* = TEI; 334C lemma ours *a*-|
*cere* (damaged) / w2 *di-*|*cere* (pending patch, above); 334C lemma ours *cum hæc sit falsa* = TEI / w2 *sis*; 333B w2 *necessaries* /
ours *necessarius* = TEI; 336B ours *utrnmlibet* (a turned *u*) / w2 *utrumlibet* = TEI; 336D ours *differi*, *Non e im* (worn sorts in
the 335D lemma) / w2 clean = TEI. The two printings set every page of the range with different line breaks.

**Polarity read (0014–0015), every *non, nec, neque, nisi, nihil, neutrum, minime, ne* checked paragraph by paragraph against the English
(counted per paragraph: Latin and English agree in 12 of 15; the three differences are 0014 ⟦p2⟧ *Nihil … neque* (above), 0014 ⟦p7⟧
and 0015 ⟦p2⟧ *ne* "lest", which the count does not match):** all carried. 333A *ut non fiat non potest evenire* "it cannot come
about that it not come about"; 333C *non erit* … *nec non erit* kept as printed throughout; 334C–D *non evenire non poterat* "could not
not come about"; *potest non fieri* "it can not come about" (the possibility of failing, as stint 5); 334C lemma *nec quoniam neutrum
verum est … neque erit, neque non erit … negatio non vera … affirmationem esse non veram*: seven negatives, seven in the English;
335A *Non enim esse quidem et affirmationem et negationem veram* "that the affirmation and the negation are not indeed both true"
(never "neither is true", which is the next case); 335B *nec quod non esse negatio diceret, non esset* both negatives kept; 336A *nec non
erit ex necessitate* "nor will … not be from necessity"; 337A *quod nihil omnino homines oporteat consiliari* "that it behoves men to
take counsel about nothing at all"; 337B *nihil illi negatio officit … nihil affirmatio prodest* "harms it in nothing … profits it
nothing"; 337D lemma *non omnia ex necessitate* "not all things" (never "nothing"); *alterum vero minime* "the one not at all"; 338A *non
fit ex necessitate … non tamen necesse sit … sed non est necesse*; 338B *ut non fieri impossibile non sit* "that not to come about is
not impossible"; 338C *sed ut non eveniant necesse non est* "but it is not necessary that they not come about".
