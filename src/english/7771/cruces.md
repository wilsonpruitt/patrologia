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

## Stint 7 (chunks 0016–0018)

Stint 7 (C11g, Opus, 2026-12-19): chunks **0016–0018** (cols 338C/D–346D, 3,763 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p174** (337/338) collated below 338C (lemma
*Igitur esse quod est …* and 338C–D, the item stint 6 owed); **p175** (339/340); **p176** (341/342, *LIBER SECUNDUS*); **p177**
(343/344); **p178** (345/346). **Second printing** (`patrologiaecurs12unkngoog.pdf`, (col+7)/2, no repeat): corners read on w2 p172
(337/338), p173 (339/340), p174 (341/342), p175 (343/344), p176 (345/346); every marker site, every TEI fault and every doubtful reading
re-read there. **Foot notes: checked zero on pp. 174 (below 338C), 175, 176, 177, 178** (every layer, foot of both columns). No Greek,
no figure. Tables the TEI carries as text: 345B (full width) and the two squares at 345D and 346D (below). Stopped at 0018 (3,763
words; 0016–0017 alone would have been 2,227).

**Apparatus fired in 0016–0018: 0 `[sic:]` · 1 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 3** (one word E11, two punctuation E11), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **344D, 0018 ⟦p1⟧ s28 `[cj: *finitimis*; read *finitis*, "finite"]`.** Both printings (ours p177, w2 p175) set *ex finiti-*|*mis
  nominibus*: the word printed is *finitimis*, "neighbouring", a real word. The four propositions are two from finite names and two
  from infinite names (the same sentence goes on *duae ex infinitis nominibus*; 345C *ex finito nomine et infinito*); "neighbouring
  names" misleads. Literal + `[cj:]` (Pattern 18), the anchor `[0344D]` after the marker (Latin *finitimis [0344D] nominibus*).
- **338C lemma, 0016 ⟦p1⟧ s1, TEI fault (E11):** TEI *et non esse, quoa non est*; our scan p174 (300 and 600 dpi) prints *quoa* (italic,
  the last letter without an ascender), second printing p172 *quod* cleanly. English "what is not"; pending patch toward w2; no marker.
- **344A, 0018 ⟦p1⟧ s10, TEI fault (E11, punctuation):** TEI *rursus adjunximus Iterum, est non justus homo*; our scan p177 sets
  *adjunximus* at a line end with no mark, *Iterum* capitalised on the next line; w2 p175 *adjunximus.Iterum,est*. The English carries
  the stop ("we have adjoined again to just. Again, a man is not-just."); pending patch.
- **344B–C, 0018 ⟦p1⟧ s22, TEI fault (E11, punctuation):** TEI *privatoria est quae dicit. [0344C] homo est injustus.* (lower-case
  *homo*, inside one stamped sentence); our scan p177 *dicit.* (a point), w2 p175 *dicit,*. The point strands the example; the English
  follows w2 with a comma ("that which says, [0344C] man is unjust."); pending patch.
- **344B, 0018 ⟦p1⟧ s16 *per strinxit*:** both printings *per-*|*strinxit* (ours p177, w2 p175), hyphenated at the line end: one
  word, *perstrinxit*, "compressed" (2026-12-04 join ruling). TEI `per strinxit` carried as is (a line-break artefact, not patched, as
  stint 5's *id circo*).
- **LIBER SECUNDUS (p176, 0016/0017 edge).** Full width across p176 under a rule; 341A and 342A above it close Book I (0016 ends
  `[0342A]`), 341B and 342B below open Book II (0017 begins `[0341B]`), as stint 1 recorded: the plate's reading order, no fault. Under
  it, at the head of the left column, *DE ENUNTIATIONIBUS INFINITIS* (ours no stop; w2 *INFINITIS.*), = TEI; the English heads "BOOK
  TWO." / "ON INFINITE ENUNCIATIONS". On our scan the one gutter letter **B** stands at the first line below the head; on w2 p174 the B
  stands at the last line ABOVE the rule (*divise ac* B *definita*): a different setting of the band letter; our TEI follows our scan.
  The empty paragraph 0017 ⟦p1⟧ `[0341B]` is mirrored.
- **345B–346D, 0018: reading order around the full-width table.** p178 sets 345A–B (left) and 346A–B (right) above a full-width
  three-row table, then the left column below it (TEI repeats `[0345B]`, *Sed hae, inquit*) and the right column below it (TEI repeats
  `[0346B]` inside *nisi in his tan-*|*tum*): exactly the TEI's sequence (stint 1). The two squares (345D *Angu-lares* ×2 cut across the
  diagonals; 346D *non sit / verae* and *Simul / verae* on the diagonals) are carried as the TEI's paragraphs, one English row per
  printed row: "Angulars" (×2); "not be true", "Together true" (capitals as cut).
- **346D square, 0018 ⟦p12⟧ *non sit verae*.** Both printings *sit* (ours p178, w2 p176) with plural *verae*; the two diagonals together
  read *non sit … verae* / *Simul … verae* (the universal angulars cannot be true together; the particular ones can). Rendered "not be
  true", the number kept; crux only.
- **0018 tables, ours *nomo*:** the 345D table on our scan p178 prints *Est justus nomo. Non est justus nomo.* (600 dpi), w2 p176 *homo*
  = TEI. A printing difference; English "man".
- **0016 ⟦p4⟧ s8 *non tantum jam semper veram vel falsam*:** both printings (ours p175, w2 p173) *tantum*, where the lemma (⟦p3⟧ s3)
  has *non tamen jam veram vel falsam*. Rendered as printed, "not only already always true or false"; crux only.
- **0016 ⟦p4⟧ s9 *non necesse esse omnes affirmationes et negationes definite veras esse, sed deest definite*:** both printings print
  *definite* in the paraphrase AND say it is lacking (Boethius supplies the word in the paraphrase that the lemma, 340B, lacks).
  Rendered as printed; *subaudiendum est* "it must be understood" (supplied in thought).
- **0016 ⟦p4⟧ s17 *Quod si res illae minime sunt, constat unam quidem veram esse*:** "But if those things are not at all" (the three
  cases just refuted), literal; construes.
- **0016 ⟦p1⟧ s2, s5 (lemma) and ⟦p2⟧ s8 (re-quotation):** *Sed non omne quod est, necesse est esse* "But not everything which is, is it
  necessary to be" keeps *non* on *omne* (never "it is not necessary that everything be"); *esse quidem vel non esse omne, necesse est,
  et futurum esse, vel non* "that everything indeed be or not be, is necessary, and that it be future, or not", the same words at ⟦p2⟧ s8 and
  in 0016 ⟦p4⟧ s14 (where the plate's colon, *non esse: omne necesse est*, is kept).
- **0016 ⟦p2⟧ s17 *in quo igitur similitudo est contingentis contradictionis et temporalis, neque simplicis necessitatis?*:** "and not of
  simple necessity", the question mark and the lower-case sequel (*in eo scilicet*) as printed.
- **0016 ⟦p2⟧ s14 *constitute et definite*** "settledly and definitely"; *res constituta* (⟦p4⟧ s4) "the thing … settled".
- **0017 ⟦p2⟧ lemma *alia … verba*:** our scan p176 *alis … verbu* (worn sorts, 600 dpi), w2 p174 *alia … verba* = TEI. No action.
- **0017 ⟦p3⟧ s9–s10:** ours p176 *Nam qui dicit currit currens est dicit … et qui dicit curret* = TEI; w2 p174 *qui dicit curro …
  et quid dicit curret*. A printing difference; ours construes. *currens est / fuit / erit* "is / was / will be running".
- **0017 ⟦p3⟧ s6 *Erunt igitur … praeter verbum autem nulla est affirmatio vel negatio, planissime docuit, quae pars …*:** the
  quotation runs into *planissime docuit* without a connective (both printings); kept as printed.
- **0017 ⟦p3⟧ s1 *apud veteres … apud antiquos*:** two words, kept apart: "among the men of old … among the ancients".
- **0017 ⟦p5⟧ s12 *intelligamus*:** ours p177 no stop at the paragraph end (600 dpi), w2 p175 and TEI *intelligamus.*. No action.
- **0017 ⟦p6⟧ lemma s2 *Dico autem, ut est justus homo est, tertium dico adjacere nomen vel verbum in affirmatione*:** both *est*
  carried, and both *dico*: "But I say, as, a man is just, is, I say, lies adjacent as a third name or verb in the affirmation" (the
  second *est* is the word "is", as Boethius's re-quotation at 344A shows, *est tertium adjacere his*). s1 *est tertium, adjacens* "is,
  a third, is predicated adjacent" (comma as printed). s11 *Est … et non est justo et non justo adjacet* singular kept ("lies").
- **Examples, 0017–0018 (a convention for C14):** *est homo / non est homo* "man is / man is not" (as 0000); *est non homo* "not-man
  is" (*non homo* "not-man", hyphenated, as 0003); *est justus homo* "a man is just" (as 0010's *est albus homo*), *est non justus homo*
  "a man is not-just" (the hyphen marks the infinite name: an affirmation, never "a man is not just"); *non est non justus homo* "a man
  is not not-just"; *est injustus homo* "a man is unjust"; *est omnis homo (non) justus* and *omnis est homo (non) justus* both "every
  man is (not-)just"; *est homo non animal / non lapis* "a man is a not-animal / a not-stone". *non currit* "not runs" (as 0005). The
  verb *est* mentioned as a word: "is" (*verbum est* "the verb is").
- **0018 ⟦p1⟧ s3 *quanquam primo dicantur in eo quod est, est justus homo*:** in the Latin *est* and *justus* stand first; the English
  example ("a man is just") puts "man" first, so "although they are said first" refers to the Latin order. Recorded here; the example is
  rendered by the convention above.
- **0018 ⟦p1⟧ s25 *Nec his rursus pura negatio est*:** both printings *his* (the sense is *haec*, "nor is this a pure negation").
  Construes as a dative: "Nor again for these is it a pure negation"; crux only.
- **0018 ⟦p1⟧ s15:** TEI *quia superius* = w2 p175 *quia*; our scan p177 *quis* (600 dpi; the last letter as *s*). Printing difference;
  English "because". *eo scilicet loco* (ours *eo* at the line end, w2 *eo*).
- **0018 ⟦p1⟧ s17, s41 *ad consequentiam*** "with respect to consequence" (*ad similitudinem* "with respect to likeness"), kept apart from
  the lemma's *secundum consequentiam* "according to consequence" (0017 ⟦p6⟧ s3).
- **0018 ⟦p5⟧ s1 *in Analyticis, id est resolutoriis*** "in the *Analytics*, that is, the *Resolutories*" (7789/7781); s2 *duos
  resolutorios libros de Syllogismo* "two resolutory books on the Syllogism"; 0017 ⟦p6⟧ lemma *in resolutoriis* "in the *Resolutories*".
- **0018 ⟦p10⟧ s5 *de Sylla … de Catone*** "of Sulla … of Cato" (names in English form, as the tier).
- **0018 ⟦p10⟧ s1 *nunquam cum hac vera esse potest: illa quae dicit*:** the plate's colon (both printings) kept: "never can it be true
  with this: that which [0346C] says …".
- **Anchors:** 0016 ⟦p2⟧ s10 `[0339C]` inside "one true [0339C] part" (Latin *unam veram [0339C] habere partem*); s17 `[0340A]` before
  "what is apart from the addition of time"; 0017 ⟦p4⟧ s1 "man [0342C] is not", ⟦p5⟧ s3 "not-man [0342D] is not"; 0018 ⟦p5⟧ s2 "two
  [0345C] resolutory books", s9 "of the [0345D] infinite name". Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *innominatum* "the unnamed" (341B); *cognatio* "kinship" (340B, as 7789);
*nuncupatio* "naming" (339A, as 7777); *necessarium temporale; temporaliter* "the temporal necessary; temporally" (338D); *constitute*
"settledly"; *divise* "dividedly" (341D); *dividere* (a contradiction) "to divide"; *provenire* "to come forth"; *dubitabilis* "doubtful";
*diversitas* "diversity" (342A); *subaudire* "to understand (supply in thought)"; *informare* "to give form to" (341C); *principatus*
"primacy"; *veteres / antiqui* "the men of old / the ancients"; *extrinsecus (tempora)* "(the times) outside" (342C); *quantitas* "quantity"
(342D, the determinations *omnis/quidam*); *habitus* "habit" (344C, as 7784); *privatorius* "privative" (§0) and *privatoriae* (pl.)
"privative (ones)"; *injustus; justitia* "unjust; justice"; *finitimus* "neighbouring" (the `[cj:]`); *resolutorius* "resolutory",
*Resolutorii / Analytica* "the *Resolutories* / the *Analytics*"; *expositio; explanatio; expositor* "exposition; explanation;
expositor"; *perstringere* "to compress"; *secludere* "to shut off"; *compar* "peer"; *reponere* "to restore"; *fugare* "to put to
flight"; *subtrahere* "to withdraw"; *recedere* "to recede"; *subscribere* "to write below"; *Alexander, Porphyrius, Aspasius,
Herminus* "Alexander, Porphyry, Aspasius, Herminus"; *Philoxenus, Romulus, Sylla, Cato* "Philoxenus, Romulus, Sulla, Cato".

**Differences between the two printings, 338C–346D (no action unless stated):** 338C ours *quoa* / w2 *quod* (pending patch); 341A–B
the band letter B set above the rule on w2, below it on ours; 341B head ours *INFINITIS* / w2 *INFINITIS.*; 341B lemma ours *alis …
verbu* / w2 *alia … verba* = TEI; 342A ours *currit … qui dicit curret* = TEI / w2 *curro … quid dicit*; 343A ours *intelligamus* / w2
*intelligamus.* = TEI; 344A ours *adjunximus Iterum* / w2 *adjunximus.Iterum* (pending patch); 344A ours *quis* / w2 *quia* = TEI; 344B ours
*dicit.* = TEI / w2 *dicit,* (pending patch); 345D ours *nomo* (×2) / w2 *homo* = TEI. The two printings set every page of the range with
different line breaks.

**Polarity read (0016–0018), every *non, nec, neque, nisi, nullus, nihil, nunquam, minime, ne … quidem* checked paragraph by paragraph
against the English:** all carried. 338C lemma *non omne … nec omne … non esse* "not everything … nor everything … not to be" (never
"nothing"); 339A *non sedeam … non ex necessitate inest* "that I not sit … is in me not from necessity"; 339A *fieri ut non sit non
potest* "it cannot come about that it not be"; 339B *nec idem est … non esse … non inest … non habeo* (eight negatives, eight in the
English); 339C *sed non est necesse esse, nec rursus necesse est non esse*; 339C *non erit ipsorum una definite vera* "one of them will
not be definitely true" (never "neither"); 339D *nullus potest dividere* "no one can divide"; 340A *neque simplicis necessitatis* "and not
of simple necessity"; 340A lemma *non semper sunt, et non semper non sunt* both kept; 340B lemma *non est necesse omnis affirmationis*
"it is not necessary, of every affirmation"; 340C *si … semper non essent, eas non esse, necesse esset* both kept; 341A *nunquam
definite* "never … definitely"; 342A *utraeque enim non erunt simul … nec quoniam neutrum verum est*; 342A *minime sunt* "are not at
all"; 341B lemma *non homo … non dico … non currit, non verbum dico*; 342D *in terminis non haberi* "are not had in the terms"; 343A–B
lemma *duae vero minime* "but two not at all"; *non est non justus homo* "a man is not not-just" (two negations, the second the
infinite name's); 344C *neque illa … plena affirmatio est* "neither is that a full affirmation"; *Nec his … pura negatio est*; 345A
*non solum negatio* "not only a negation"; 345B *Nihil enim similis* "in nothing similar"; *nulla rationis similitudine* "by no
likeness"; 346A *non conjunguntur*; *Neque enim quisquam … nec vero*; 346B *a se … non recedunt* "do not recede from one another";
346C *nunquam cum hac vera esse potest* "never can it be true with this"; *ne hae quidem simul verae esse possunt* "not even these can
be true at once"; 346C *non insint … non insunt* "are not in naturally"; 346D square *non sit verae* "not be true".

## Stint 8 (chunks 0019–0021)

Stint 8 (C11h, Opus, 2026-12-19): chunks **0019–0021** (cols 347A–354B, 3,307 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p179** (347/348), **p180** (349/350), **p181**
(351/352), **p182** (353/354; the left numeral damaged), collated to the end of the *Contradictio* table at 354B; the rest of p182 (head
*DE CONJUNCTIS ET DIVISIS ENUNTIATIONIBUS*, lemma *At vero unum de pluribus …*, 354C–D) read for notes only and owed to 0022.
**Second printing** (`patrologiaecurs12unkngoog.pdf`, (col+7)/2): corners read on w2 p177 (347/348), p178 (349/350), p179 (351/352),
p180 (353/354); every marker site, every TEI fault and every doubtful reading re-read there. **Foot notes: checked zero on pp. 179–182**
(every layer, foot of both columns). No Greek, no figure. Tables the TEI carries as text: 350D (full width) and 354A–B (below). Stopped
at 0021 (3,307 words): with 0022 the stint would have run to 4,496.

**Apparatus fired in 0019–0021: 0 `[sic:]` · 2 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 5** (two words, one letter, one E11 letter, one punctuation), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **347C, 0019 ⟦p1⟧ s11 `[cj: *definitae*; read *indefinitae*, "indefinite"]`.** Both printings (ours p179, w2 p177) *Non ergo
  similiter in his quae sunt definitae, angulares sibimet congruunt, ut in his quae definitae sunt.* The comparison is between the
  definite (quantified) and the indefinite propositions: the same paragraph says *sed hoc dissimiliter quam in indefinitis* (s8) and
  *quod in his quae indefinitae sunt, contingebat* (s17). The faithful English compares the definite with the definite. A dropped
  *in-*, as stint 5's 324D: literal + `[cj:]`.
- **354A, 0021 ⟦p1⟧ s12 `[cj: *non est albus homo*; read *non est homo albus*, "is not man white"]`** (E13 transposition). Both
  printings (ours p182, w2 p180) *Nunc vero monstramus illam quoque quae dicit non est albus homo ejus affirmationis negationem esse
  quae dicit est albus homo*. The sentence before has just said that *non est albus homo* was laid down before (*posita est quidem
  prius*) as the negation of *est albus homo*; *illam quoque* "that one too" needs the other, transposed negation, which is what the
  next sentence pairs with *est albus homo* (*est albus homo, et non est homo albus*) and what the table under it sets on the crossed
  diagonal. The author's own text settles the order, so `[cj:]`, not a crux. **Not fired, crux only:** in s11 the three earlier
  *non est albus homo* (*et negatur non est albus homo*; *de Socrate … non est albus homo*; *negatio sit ea quae dicit non est albus
  homo*) may want the transposed order too, but each also reads as the plain pair it states; printed so in both printings, rendered as
  printed.
- **347D lemma, 0019 ⟦p2⟧ s2, TEI fault:** TEI *Est non justus non homo, non est justus non homo*; both printings (ours p179, w2 p177)
  *non est non justus non homo*: the TEI dropped the second *non* (the negation of *est non justus non homo*, as the commentary lists
  it at 348A–B). English "a not-man is not not-just"; pending patch.
- **351A lemma, 0020 ⟦p9⟧ s8, TEI fault:** TEI *Hoec*; both printings *Hæc*. English "this"; pending patch.
- **351B–C, 0020 ⟦p10⟧ s6, TEI fault:** TEI *Haec enim ex illius responsione*; both printings *Hoc enim* (ours at 600 dpi). English
  "this" for either; pending patch.
- **352D, 0020 ⟦p14⟧ s2, TEI fault (E11):** TEI *elque consentit*; our scan p181 *e·que* (the *i* a damaged sort, 600 dpi), w2 p179
  *ei-*|*que*. English "and consents with it"; pending patch toward w2; no marker.
- **354B table, 0021 ⟦p6⟧, TEI fault (punctuation):** TEI *Est homo albus.* with a stop (and so a stamped s1/s2 split); both printings
  set the cell with no stop (ours p182 at 600 dpi). The English row has no stop; the stamps are kept. Pending patch.
- **CONVENTION, the transposition passage (0020 ⟦p15⟧ lemma, all of 0021, a convention for C14):** the argument turns on the ORDER
  of *albus* and *homo*, which the ordinary English example ("a man is white") cannot show. In this passage only, the examples keep
  the Latin word order, *est* first: *est albus homo* "is white man", *est homo albus* "is man white", *non est albus homo* "is not
  white man", *non est homo albus* "is not man white", *est non homo albus* "is not-man white", *non est non homo albus* "is not
  not-man white" (*non homo* "not-man", hyphenated, as before). Everywhere else the stint 7 convention holds (*est justus homo* "a man
  is just"; *est non justus homo* "a man is not-just").
- **Examples with an infinite subject (0019, 0020; a convention for C14):** *est justus non homo* "a not-man is just"; *non est justus
  non homo* "a not-man is not just"; *est non justus non homo* "a not-man is not-just"; *non est non justus non homo* "a not-man is not
  not-just"; *est omnis non homo justus* "every not-man is just"; *omnis non justus non homo est* and *est omnis non justus non homo*
  "every not-man is not-just" (predicate *non justus*, subject *non homo*, as Boethius sorts them at 352D–353A); *nullus est justus
  non homo* "no not-man is just". With a verb other than *est*: *currit omnis homo / omnis homo currit* "every man runs"; *non currit
  omnis homo / omnis homo non currit* "every man does not run" (the *non* on the verb; Boethius equates it with *omnis homo currens non
  est* "every man is not running"); *currit non omnis homo* "not every man runs" (the *non* on the determination). *Socrates non
  sapiens est* (concluded from a *Non*, an affirmation from an infinite name) "Socrates is not-wise". *non currit* mentioned as the
  infinite verb stays "not runs" (stint 7).
- **0019 ⟦p1⟧ s6 *ea quae dicit, et omnis homo non justus*:** both printings *et* (sense *est*, "every man is not-just"). "And" misleads
  no one, so crux only: rendered "that which says, and every man not-just".
- **0019 ⟦p1⟧ s15 *Sed non similiter angulares, contingit veras esse*:** the re-quotation with the plate's comma (the lemma at 343B has
  none): "But not similarly the angulars, is it possible to be true."
- **0019 ⟦p3⟧ s5, s6 *in quibus est verbum tertium praedicatum (sit)*:** "in which the verb is is predicated as third"; s6's trailing
  *sit* has no construction and is not rendered separately (it repeats the predication). Crux only.
- **0019 ⟦p3⟧ s9 *tamen cum infinito junctum nomen est*:** literal, "yet when joined with an infinite it is a name" (sense: the word
  *nomen* with *infinitum* joined, "infinite name", is a kind of name).
- **0019 ⟦p8⟧ lemma *Sequuntur vero hae, eam quidem quae est, nullus est homo justus, illa quae est, omnis est homo non justus*:** the
  case says which follows which (*eam* accusative, *illa* nominative); the English states it: "that which is, every man is not-just,
  follows the one which is, no man is just", and in s2 "the opposite, not every man is not-just, follows that which is, some man is
  just".
- **0020 ⟦p8⟧ s1–s2 *huic opposita est, contradictoriae particularis affirmatio*; *huic contradictoriae particularis opponitur*:**
  both printings *contradictoriae* (dative/genitive, where the adverb *contradictorie* is the sense). Rendered "as contradictory" both
  times; crux only.
- **0020 tables (350D):** labels "Negation. / Consentaneous. / Affirmation." and the vertical *Oppositae* on both sides "Opposites
  Opposites" (as the TEI's row); rows as the TEI's paragraphs, one English row per printed row.
- **0020 ⟦p9⟧ lemma *Putasne …?*** "Dost thou think …?" (Pattern 17), and *tu concludas / concludes tu* "thou must conclude / thou
  wilt conclude"; *concludere* "to conclude", *conclusio* "conclusion" (*colligere* does not occur in the range).
- **0020 ⟦p10⟧ s3 *omnis igitur homo non sapiens est. hoc enim falsum est*** and s9 *quae dicit. omnis homo igitur*: the plate's
  stops with lower-case sequels (both printings) kept (Pattern 8).
- **0020 ⟦p11⟧ lemma *Qui vero dixit non homo, non plus dicente homo, sed etiam minus, verus vel falsus fuit*:** "not more than one
  saying man, but even less, was true or false", the comparison kept as printed; s10's paraphrase *nihil magis de homine* "nothing more
  than of man".
- **0020 ⟦p12⟧ s11 *ipsam quidem rem tulit*:** *tulit* in the sense of *sustulit*, "has taken away the thing itself" (the contrast with
  *rem constituit*, *nihil addidit*).
- **0020 ⟦p12⟧ s6 *quare in his quae infinita sunt; minus illa veritas*:** the plate's semicolon kept (Pattern 8).
- **0020 ⟦p7⟧ s1 *aureo … saeculo … ferreo*** "in the golden age … in the iron"; *coelestes potestates* "the heavenly powers" (*potestas*
  "power" per the ruling).
- **0021 ⟦p1⟧ s13 *quare evenit ut unius affirmationis duplex sit negatio*:** the reductio's conclusion ("wherefore it comes about that
  of one affirmation the negation is twofold"), which the argument rejects; rendered as printed.
- **354A *ne-*|*gatio nem*:** our scan sets *gatio nem* with a space after the line-break hyphen; w2 *ne-*|*gationem*. One word by the
  2026-12-04 join ruling; TEI `negatio [0354A] nem` carried as is (the anchor sits in the space), English "the negation [0354A]".
- **354A–B table:** "Contradiction." above and below; the two diagonals *Contra / dictio* (the word cut across the crossing, both
  printings) are the TEI's "Contradictio" paragraphs, "Contradiction" (one word each); the diagonals join *Est albus homo* with *Non est
  homo albus* and *Est homo albus* with *Non est albus homo*, as the argument needs. Rows: "Is white man Is not white man", "Is man white
  Is not man white".
- **Anchors:** 0019 ⟦p5⟧ s12 `[0349D]` inside "not every [0349D] man runs" (Latin *currit [0349D] non omnis homo*); 0020 ⟦p8⟧ s7
  "not every man [0351A] is not-just"; ⟦p14⟧ s1 "signifies nothing the same [0352D] as"; 0021 ⟦p1⟧ s12 "the negation [0354A] of".
  Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *consentaneus* "consentaneous" (§0; the table label *Consentaneae*
"Consentaneous"); *oppositae* (table label) "Opposites"; *contrajacens* "contrajacent" (§0, 351C, 352A); *interrogare; interrogatum;
interrogatus* "to ask; the thing asked; the one asked"; *respondere; responsio* "to answer; answer"; *concludere; conclusio* "to
conclude; conclusion"; *sapiens* "wise"; *permutare* "to interchange"; *transponere; transpositus* "to transpose; transposed" (§0);
*descriptio* "description" (the tables); *dividere verum falsumque* "to divide the true and the false"; *vivens* "living thing";
*coelestes potestates* "the heavenly powers"; *aureum / ferreum saeculum* "the golden / iron age"; *laborare* "to labour"; *propinquus*
"near"; *prolatio* "proffering" (§0); *angulariter* "angularly"; *dissimilitudo; dissimiliter* "unlikeness; dissimilarly"; *convenire;
congruere; consentire* "to agree; to accord; to consent" (kept apart); *perimere* "to do away with" (as stint 4).

**Differences between the two printings, 347A–354B (no action unless stated):** 348C lemma ours *non currit non homo* = TEI / w2 *non
currit non.*; 348D lemma ours *nisi quoa* (italic *d* without its ascender, as stint 7's 338C) / w2 *quod* = TEI; 350C lemma ours *illa
quæ est, omnis* = TEI / w2 *est;omnis*; 350D table ours *Nullus homo justus est,* = TEI / w2 *est.*; 352D ours *e·que* / w2 *ei-*|*que*
(pending patch); 354A ours *ne-*|*gatio nem* / w2 *ne-*|*gationem*. Worn sorts on ours only (TEI follows the sound reading): 347B
*dissimilit r*, 348A *inveuiri*, 350B *e dem*.

**Polarity read (0019–0021), every *non, nec, neque, nullus, nihil, nunquam, nisi, nihilominus, ullus* checked paragraph by paragraph
against the English (counted per paragraph: Latin and English agree in 25 of 30; the five differences are 0019 ⟦p1⟧ *in nullo* "in no"
(not in the count's word list), 0019 ⟦p2⟧ the plate's extra *non* (TEI fault above), 0019 ⟦p3⟧ *nihilominus* "nevertheless", 0020 ⟦p14⟧
*ulli earum* "any of them" under *nec*, 0021 ⟦p1⟧ before a wording fix, now equal):** all carried. 347A *nunquam vera esse potest*
"can never be true"; 347B *in his quae naturaliter non sunt* "in those things which are not naturally"; *non est non justus homo* "a
man is not not-just" (two negations, the second the infinite name's); 347C–D *affirmativas nunquam simul veras* "never … true
together"; 348C lemma *Non enim dicendum est non omnis homo* "For one must not say not every man"; *Omnis enim non universale
significat* "For every does not signify the universal"; 349B *ipsum enim omnis non est universalis terminus, nec omnino terminus*;
349C *non dicamus, currit non omnis homo* "let us not say, not every man runs"; 350A lemma *nunquam erunt, neque vere simul, neque in
eodem ipso* (all three); 350A *simul verae esse non possunt, neque in eodem*; 350B *sed non eodem tempore*; *Nullum vivens justum est*;
351A *si … non omnis homo non justus est* "if not every man is not-just"; 351A lemma *Non. Socrates igitur non sapiens est* "No.
Socrates therefore is not-wise"; *In universalibus vero non est vera quae similiter dicitur*; *sed non igitur omnis homo sapiens est*
"but, not therefore every man is wise"; 351B *non necesse est ita concludere* "it is not necessary so to conclude"; *nec hoc evenit
necessario*; 351D *verum falsumque non dividit* "does not divide true and false"; *Non igitur ita debet fieri* "Not therefore ought it
to be done so"; 352A lemma *sed non sunt*; *non plus … si non aliquid addatur*; 352A *neque verum aliquid enuntiavit neque falsum*;
352B *nisi aliquid addatur*; *neque nomina sunt simpliciter, neque verba*; 352C lemma *nulli illarum idem, nec huic opposita* "the same
as none of those, nor does its opposite"; 352D *nulli enim similis est earum, … nec … ulli earum idem significat*; 353A lemma *si non
est eadem*; 353B *non eaedem … non idem significat*; 353C *si non est eadem*; 354A *Neque enim fieri potest … ut utraeque sint verae*
"For it cannot come about that … both be true" (never "neither").

## Stint 9 (chunks 0022–0024)

Stint 9 (C11i, Opus, 2026-12-19): chunks **0022–0024** (cols 354C–362B, 3,736 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p182** (353/354, the left numeral damaged)
collated below 354B (head *DE CONJUNCTIS ET DIVISIS ENUNTIATIONIBUS*, lemma *At vero unum de pluribus …*, 354C–D: the item stint 8
owed); **p183** (355/356); **p184** (357/358); **p185** (359/360, the left numeral damaged); **p186** (361/362; signature `PATROL.
LXIV.` / `12`), collated to 362B (*… per se in natura.*). The rest of p186 (head *DE ENUNTIATIONIBUS MODORUM …*, its lemma, 362C–D)
read for notes only and owed to 0025. **Second printing** (`patrologiaecurs12unkngoog.pdf`, (col+7)/2): corners read on w2 p181
(355/356), p182 (357/358), p183 (360; the left numeral clipped), p184 (361/362); every marker candidate, TEI fault and doubtful
reading re-read there. **Foot notes: checked zero on pp. 182 (below 354B), 183, 184, 185, 186** (every layer, foot of both columns).
No Greek, no figure, no table in the range. Stopped at 0024 (3,736 words), at the chapter end before the modal head.

**Apparatus fired in 0022–0024: 0 `[sic:]` · 0 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 5** (four letter/word faults, all E11 toward the second printing, and one punctuation E11), filed in
`data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **362B head, checked at the plate (stint 1's applied patch):** p186 right column, under 362B, sets *DE ENUNTIATIONIBUS MODORUM,
  POSSIBILIS, CONTINGENTIS, IMPOSSIBILIS, ET NECESSARII.* centred in small capitals over two lines, then the italic lemma *His vero
  determinatis …*: a chapter head, as patched. It opens chunk 0025 (`heads` of 0025), not ours.
- **355A, 0022 ⟦p2⟧ s8, TEI fault (E11):** TEI *duae res tates*; our scan p183 (300 and 600 dpi) *ta·es*, the third letter a worn
  sort (no full ascender, no crossbar: not a *t*); second printing p181 *tales* cleanly. English "such"; pending patch; no marker.
- **356B, 0022 ⟦p4⟧ s18, TEI fault (E11, punctuation):** TEI *aut non est Qui autem ita interrogat* (no stop, one stamped sentence);
  our scan p183 prints no mark after *est* (capital *Qui* follows), second printing p181 *aut non est.Qui*. The English carries the
  stop inside s18 ("either is, or is not. But he who asks thus"); pending patch. w2 also prints *interrogante aliquo. Quid est
  animale?dicturus est.Non?* and *velit patrem* (its own misprints); ours = TEI, no action.
- **358D, 0023 ⟦p3⟧ s2, TEI fault (E11):** TEI *autunum accidens*; our scan p184 (600 dpi) sets *autunum* fused, no space; second
  printing p182 *aut unum*. English "or one accident"; pending patch toward w2; no marker (a printing difference accuses no one).
- **360A, 0024 ⟦p1⟧ s19, TEI fault (E11):** TEI *in definitione animal s bipes*; our scan p185 (600 dpi) *animal s* (the *i* not
  inked, a gap where it stood); second printing p183 *animalis*. English "of animal"; pending patch; no marker.
- **360D lemma, 0024 ⟦p4⟧ s1, TEI fault (E11):** TEI *Non autem semper, sea quando*; our scan p185 italic *sea* (the *d* without its
  ascender, the class of stints 7–8's *quoa*); second printing p183 *sed quando*. English "but when"; pending patch; no marker. In
  the same lemma w2 prints *oppositorum idest* where ours = TEI *inest*: ours construes, no action.
- **355B, 0022 ⟦p2⟧ s12 *Sin vero quis ducat*:** both printings *ducat* (ours p183, w2 p181), where the parallel clause before it has
  *si quis dicat*. *ducere* "to reckon" construes ("But if anyone reckon, a man is white walking") and asserts nothing false, so
  crux only (as stint 5's *et tunica alba*); the sense is "say".
- **356B, 0022 ⟦p4⟧ s19 *Eodem modo quoque si dicat est animal, ad causam.*** Both printings (ours p183, w2 p181). After *Quid est
  animal?* the answer *est animal* is as unfit as *Non*; *ad causam* "to the cause" does not say so plainly (the sense wanted is
  "beside the point" or "no answer to the case"). Rendered literally, "In the same way too if he say, is animal, to the cause."
  Crux only: no reading of ours is offered.
- **356B, 0022 ⟦p4⟧ s15 *Similiter autem manifestum est, quoniam nec hoc ipsum quid est, dialectica est interrogatio, qualis …
  exsequitur*:** the re-quotation has *Similiter* where the lemma (s3) has *simul*, and no construction joins it to *exsequitur*.
  Both as printed; anacoluthon kept.
- **357A, 0023 ⟦p1⟧ s2 *in quibus plura saepe de uno sigillatim veraciter praedicant*:** both printings active *praedicant* (sense
  passive). Rendered literally, "in which several things often predicate truly of one, one by one"; crux only (as stint 5's
  *servet*). s1 *Postquam … terminavit.* has no main clause; the plate's full stop kept (Pattern 8).
- **358D–359A, 0023 ⟦p3⟧ s5 *ut illud album musicum, est non idem est album musicum*:** printed so in both printings (ours p184, w2
  p182). Rendered word for word, "as, that white musical, is not the same is white musical"; crux only. s6 *Quare non erit album
  musicum* lacks the lemma's *unum aliquid* (s5 of the lemma): rendered as printed, "the white musical will not be".
- **362A, 0024 ⟦p7⟧ s7 *tali utebantur syllogismo, quod est, opinabile est*:** our scan p186 prints the comma after the first *est*
  (= TEI): "what is, is opinable". The second printing p184 prints *quod est opinabile est* with no comma, which reads "what is
  opinable, is", the premise the argument wants (with *quod non est opinabile est* understood, the conclusion *quod non est igitur
  est* follows). Our reading construes grammatically, so E11 does not reach it: rendered as our plate prints; recorded here for C14
  and the blind read.
- **0022 ⟦p5⟧ lemma *Quare et omne. Rursus si album, et omne*:** *omne* "the whole" (the compound *homo albus*), literal. s9
  *Socrates est, et homo* "Socrates is, and man" (the elliptical lemma kept).
- **CONVENTION, the combination passage (0022 ⟦p5⟧ lemma to 0024 ⟦p2⟧; a convention for C14).** The argument stacks and doubles the
  words of a predication (*homo homo albus albus est*), which the ordinary English example ("a man is white") cannot show without
  reordering. In this passage the stacked examples keep the Latin words in the Latin order, without articles, with "is" placed after
  the subject word as English needs: *homo albus est* "man is white" (of the man), *homo homo albus albus est* "man is man white
  white", *ille homo homo albus est* "that man is man white", *Callias homo albus (albus) est* "Callias is man white (white)",
  *Socrates Socrates homo est* "Socrates is Socrates man", *homo animal animal est* "man is animal animal", *homo bipes bipes est* "man
  is two-footed two-footed", *homo musicus albus ambulans est* "man is musical white walking"; without *est*, *erit homo albus albus
  (albus)* "there will be man white white (white)", *erit Socrates Socrates homo (bipes)* "there will be Socrates Socrates man
  (two-footed)", *homo homo bipes* "man man two-footed". The est-first example *ut est musicus albus* (358D) is rendered by
  stint 8's est-first convention, "as, is musical white". Plain examples outside the stacking keep natural English (*Marius malus
  dux est* "Marius is a bad general"; *homo animal est* "man is an animal"; *animal rationale bipes homo est* "a man is a rational
  two-footed animal", the subject *homo* first as Boethius's gloss *unum hominem … subjecit* requires).
- **Glossary held, with the sense recorded:** *praedicamentum* "category" (0022 ⟦p5⟧ lemma *ut unum sit omne praedicamentum*; 0023
  ⟦p1⟧ s10 *ut eorum praedicamentum unum sit*; 0024 ⟦p5⟧ s9 *unum praedicamentorum*): the sense is "predicate / predication", kept per
  §0 as stints 1–5. *convenire* "to agree" (0022 s9 *in unam naturam non conveniunt* "do not agree into one nature"; 0024 s2 *haec ratio
  et accidentibus convenit* "this account agrees"); *congruere* "to accord" (0023 s10 *in unum congruat* "accords into one").
  *opinio* "opinion" (0024 s8) kept apart from *opinatio* "opining" (lemma 361D, s6). *colligere*, *potestas*, *potentia*, *casus*,
  *praedicere* do not occur.
- ***extra / praeter / separatim / sigillatim* kept apart:** "apart" / "without" / "separately" / "one by one" (*praeter mortuum*
  "without dead", *praeter animam* "without soul", *praeter poetam* "without poet").
- **0022 ⟦p2⟧ s9 *candido aliquo homine ambulante*** "when some fair man is walking": *candidus* "fair", kept apart from *albus*
  "white" (the example's own word).
- **0022 lemma ⟦p3⟧ s3 and ⟦p4⟧ s14 *in Topicis*** "in the *Topics*" (title italic; inside the italic lemma it toggles to roman, as
  0017's *Resolutories*).
- **0024 ⟦p4⟧ lemma *semper non verum est*** "it is always not true" (word order kept, never "never true"); *quod consequitur
  contradictio* "which a contradiction follows" (*contradictio* the subject).
- **0024 ⟦p5⟧ s5** is an accusative-infinitive hanging on s4's *verius dicitur*: "that not always is any of those … truly predicated
  simply", the construction kept.
- **Anchors:** 0022 ⟦p2⟧ s11 `[0355B]` inside "a rational [0355B] two-footed animal" (Latin *homo animal [0355B] rationale bipes est*);
  0023 ⟦p3⟧ s4 `[0358D]` after "according to accident," (Latin *accidens [0358D] dicuntur*); 0024 ⟦p7⟧ s2 `[0362A]` after "true"
  (Latin *verum [0362A] fortasse dixerit*). Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *conjunctus / divisus* (head) "joined / divided"; *unitas* "unity";
*sigillatim* "one by one" (§0); *separatim* "separately"; *discretim* "discretely" (354D, kept apart from *separatim*); *discerptim*
"piecemeal"; *extra* "apart"; *praeter* "without"; *mansuetus* "tame"; *informare* "to give form to" (as stint 7); *coire* "to come
together"; *multiplex* "manifold" (as stint 5); *latrabilis / marinus (canis)* "barking / sea (dog)" (as stint 3); *dialecticus;
dialectica ars* "dialectical; the dialectical art"; *interrogatio; interrogare* "question; to ask"; *responsio; respondere* "answer;
to answer" (as stint 8); *petitio; petere* "asking; to ask for"; *optio* "option"; *electio* "choice" (as 7774); *particula* "small
part"; *Topica* "the *Topics*"; *citharoedus / citharaedus* (both spellings printed) "lyre-player"; *imperitus* "unskilled"; *dux*
"general"; *orator* "orator"; *calvus* "bald" (as stint 5); *musicus* "musical"; *complexio; complecti* "combination; to combine"
(as 7775); *implicitus* "involved"; *locutio* "locution" (as 7772/7775); *superfluus* "superfluous" (as stint 4); *inconveniens*
"inconvenient; (pl.) inconveniences" (as stint 6); *incongruus* "incongruous"; *continentia* "containing" (as the tier); *adjicere;
adjectum* "to add; what is adjoined"; *animatus* "animate"; *cadaver* "corpse" (the tier's "carcass", 8961, is a different register:
the dead man here); *jacere* "to lie"; *comitari* "to accompany"; *patefacere* "to disclose"; *conjuncte* "conjointly"; *opinabilis*
"opinable" (as the tier); *opinatio* "opining"; *scibilis* "knowable"; *ignorabilis* "ignorable"; *nescibilis* "unknowable";
*scientia* "science"; *accidere* "to befall"; *per accidens* "by accident" (kept apart from *secundum accidens* "according to
accident"); *per se / secundum se* "through itself / according to itself"; *substantialiter; substantialis* "substantially;
substantial"; *ratio* "account" (0023 ⟦p3⟧ s1 *duplex ratio* "the account is twofold"; 0024 s2), *nulla ratione* "on no account".

**Differences between the two printings, 354C–362B (no action unless stated):** 355A ours *ta·es* (worn) / w2 *tales* / TEI *tates*
(pending patch); 356B ours *non est Qui* / w2 *non est.Qui* (pending patch); 356B w2 *interrogante aliquo. Quid est animale?dicturus
est.Non?* / ours = TEI; 356C w2 *patrem* / ours *partem* = TEI; 358B ours lemma *Eorum igitur* / w2 *Eorum, igitur*; 358C ours
*subjecto prædicatur* = TEI / w2 *prædicantur*; 358D ours *autunum* = TEI / w2 *aut unum* (pending patch); 360A ours *animal s* = TEI /
w2 *animalis* (pending patch); 360A ours *al quibus* (worn) / w2 *aliquibus* = TEI; 360D lemma ours *sea* = TEI / w2 *sed* (pending
patch); 360D lemma w2 *idest* / ours *inest* = TEI; 362A ours *quod est, opinabile est* = TEI / w2 no comma (crux above); 362A w2
*Opinato* / ours *Opinatio* = TEI; 362A w2 *per accidens prædicatio est illa* / ours *est, illa* = TEI. Worn sorts on ours only (TEI
follows the sound reading): 354B lemma *a ffir|matio* (line end), 355C *aliad*, 361C *prædicamentoı um*. The two printings set every
page of the range with different line breaks.

**Polarity read (0022–0024), every *non, nec, neque, nullus, nihil, nunquam, nisi, nequeat* checked paragraph by paragraph against the
English (counted per paragraph: Latin and English agree in 15 of 16; the difference is 0023 ⟦p1⟧ s26 *Nec non* "And also", litotes,
as stint 2's 307C):** all carried. 0022 lemma *non est affirmatio una, neque negatio* "is not one affirmation, nor negation"; *non si
unum nomen* "not if one name"; *non fit autem unum ex illis* carried as printed; *Quare nec si … erit affirmatio una* "not even if …
will there be one affirmation"; 355A *nequeat* "cannot"; 355A *non conveniunt, nec fit*; 355B *nihil unum fit* "nothing one comes
about"; *nulla una natura … nulla una substantia* "no one nature … no one substance"; *et non una* "and not one"; 0022 lemma ⟦p3⟧
*Neque enim est una interrogatio, nec si sit vera* "For neither is it one question, not even if it be true"; *nec hoc ipsum* "not
even this very thing"; *an non hoc* "or not this"; 355D *aut est … aut non*; *anima immortalis non est*; *Videtur mihi non esse
immortalis*; 356A *non facit … ad quam sit una negatio*; *nec si vera sit, debet esse una responsio* "not even if it be true ought
there to be one answer"; *non est ad hanc una facienda responsio* "one answer is not to be made to this"; 356B *haec non est dialectica
interrogatio*; *aut est, aut non est*; *nullum illi locum … relinquit* "leaves him no place"; *dicturus est, Non?*; lemma *alia vero
non*; *Sed non si citharaedus est et bonus, est et citharaedus bonus* "But not, if he is a lyre-player and good, is he also a good
lyre-player" (never "if he is not"); 357A *nulla ratione sunt vera* "are on no account true"; 357B *quae non sunt eo modo*; 357C *Sed
non et si … idcirco jam bonus est etiam citharoedus*; 358B *nullus ignorat* "no one is ignorant"; *Non igitur dicendum est … semper
poterunt* "It must not therefore be said … will always be able" (never "will never"); 0023 lemma *haec non erunt unum*; *Sed non est
idem*; *nec si … tamen erit* "not even if … yet will"; *Quare non erit … unum aliquid*; *Quocirca nec citharaedus bonus simpliciter*
"Wherefore neither a good lyre-player simply"; *Non enim sunt secundum accidens*; 358D *copularique non possunt*; *unum non faciunt*;
*est non idem est*; *nec in unam substantiam coeunt*; 359A *non quod ex his unum aliquid fiat*; *Quare non erit album musicum*; *Nec
rursus … neque enim bonus et citharoedus talia sunt*; *non secundum accidens*; lemma *Amplius nec quaecunque insunt in altero. Quare
neque album frequenter, neque homo* "Further, not whatever … Wherefore neither white frequently, nor man"; 0024 s1 *non posse*; s2
*non semper simul juncta* "not always … joined at once"; s7 *non in prolatione … non recte fecerit*; s12 *nihil differt* "differs in
nothing"; s15 *Nihil … aliud dicit*; s16 *Quare neque … nec ea quae … non sunt* (three carried); *si nec accidentia sint, nec alterum
in altero*; s18 *Nam neque … nec*; s19 *Non enim sumitur … non inest*; s21 *neque accidentia … nec alterum … non posse praedicari*;
360C *hoc non in omnibus eveniet* "this will not come about in all things"; *non potest praedicari … dicere non potest*; 360D *non
potest praedicari*; lemma *Non autem semper … non verum … Quando autem non est … semper non verum est … non inest, non semper verum
est … an non … sed non secundum se* (eight carried, *semper non* kept apart from *non semper*); 361A *qui mortuus est non vivit; vivit
autem et non vivit*; 361B *non est verum unum simpliciter praedicari*; *non jungitur … sed nec hoc semper … nunquam verum est* "not
joined … but not even this always … it is never true"; *non inest, non semper vere*; *non sunt opposita*; *Ergo non semper quando
oppositio non est … verum est* "Therefore not always, when there is no opposition … is it true" (never "never true"); 361C *non
simpliciter*; *Non enim quia est*; *non per se*; lemma 361C–D *contrarietas non inest … et non secundum accidens … Quod autem non est
… non est verum … non quoniam est, sed quoniam non est*; 361D *non apparet … opposita non sunt*; *non secundum accidens*; 362A *non
ideo … sed hoc non secundum accidens*; *neque oppositio … nec ipsa per accidens*; *non est verum dicere esse aliquid*; *Opinatio enim
non est, quoniam est* "For the opining is not that it is"; *id quod non est … quod non est igitur est … non opinabilia … quod autem non
est … nulla etiam scientia claudi* "enclosed by no science"; 362B *non idcirco est opinabile … quoniam non est … sed est non per se …
non tamen est per se … non tamen est aliquid per se*.

## Stint 10 (chunks 0025–0026)

Stint 10 (C11j, Opus, 2026-12-19): chunks **0025–0026** (cols 362C–368C, 2,950 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p186** (361/362; the left numeral damaged;
signature `PATROL. LXIV.` / `12`) collated below 362B (head *DE ENUNTIATIONIBUS MODORUM …*, lemma *His vero determinatis …*, 362C–D:
the item stint 9 owed); **p187** (363/364); **p188** (365/366); **p189** (367/368), collated to the end of the lemma *Universaliter vero
… verum, non verum.* (368C). The rest of p189 (commentary *Regulam dat universalem …*, 368C–D, and the full-width *Oppositiones* table
across the foot of the page, the TEI's bare `0367` anchor) read for notes only and owed to 0027. **Second printing**
(`patrologiaecurs12unkngoog.pdf`, (col+7)/2): corners read on w2 p184 (361/362), p185 (363/364), p186 (365/366), p187 (367/368); every
marker site, TEI fault and doubtful reading re-read there (p187 also at 600 dpi). **Foot notes: checked zero on pp. 186 (below 362B),
187, 188, 189** (every layer, foot of both columns). No Greek, no figure; the only table in sight (p189 foot) is 0027's.

**Apparatus fired in 0025–0026: 0 `[sic:]` · 1 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 3** (one letter E11, one punctuation E11, one letter), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **366D, 0026 ⟦p5⟧ s4 `[cj: *deesse*; read *de esse*, "of to be"]`.** Both printings (ours p188 at 300 and 600 dpi, w2 p186) set
  *Modus autem* at a line end and *deesse prædicatur* at the start of the next: one word, mid-line, not a line-break division (so the
  2026-12-04 join ruling does not reach it). *deesse* is a real word ("to be lacking") and the faithful English, "the mode is predicated
  to be lacking", misleads: the sentence before has just made *esse* the subject (*esse quidem subjectum est*) and the next one says
  *esse subjecimus, possibile prædicamus*, i.e. the mode is predicated OF to be. Literal + `[cj:]` (Pattern 18); a fused word printed so
  in both printings is Migne's (CLAUDE.md, 9004 *prava indirecta*).
- **366D, 0026 ⟦p5⟧ s2, TEI fault (E11):** TEI *appositiones quaed m*; our scan p188 *quæd m* (worn sort), w2 p186 *quædam*. English
  "certain"; pending patch; no marker.
- **366C–D, 0026 ⟦p5⟧ s2, TEI fault (E11, punctuation):** TEI *res subjectum est Appositio autem* (no stop, one stamped sentence); our scan
  p188 no mark at the line end (capital *Appositio* follows), w2 p186 *subjectum est.* The English carries the stop inside s2; pending
  patch.
- **368A, 0026 ⟦p9⟧ s8, TEI fault:** TEI *siquidem barum negatio*; our scan p189 (600 dpi) an *h* with a worn stem, w2 p187 (600 dpi)
  *harum* cleanly. English "of these"; pending patch.
- **363D, 0025 ⟦p4⟧ s6 *Igitur nec ea quae dicit, est albus non homo, negatio est ejus quae dicit, est albus homo*:** both printings
  (ours p187, w2 p185) *albus non homo* ("a not-man is white"), where the whole paragraph has argued about *est non albus homo* ("a man is
  not-white", three times in s4–s6, refuted by the wood). *Igitur* reads as that argument's conclusion, which wants *est non albus homo*;
  but *nec* ("neither … either") can also add a further, unargued proposition with an infinite subject, which is true and construes.
  E13: no internal control settles the order, so **crux only**, rendered as printed ("a not-man is white", the stint 8 convention).
- **367C lemma, 0026 ⟦p8⟧ s7 *At vero, nec possibile est non esse, et non possibile est non esse, nunquam simul verae sunt*:** printed so
  in both printings (ours p189, w2 p187). *nec … nunquam* is cumulative (the preceding sentence has *nunquam simul … verae sunt* of the
  other pair, and Boethius's restatement at 368A, 0026 ⟦p9⟧ s7, is *simul esse non poterit*: never true together). Both negatives carried
  without letting them cancel: "But indeed, neither these, it is possible not to be, and it is not possible not to be, never are they true
  at once" (*nec* as "neither these", additive to the pair before; *nunquam* "never"). No marker: the sense is not flipped.
- **366A, 0026 ⟦p1⟧ s12 *Secundum esse autem et non esse affirmationem non fieri et negationem non esse impossibile est*:** both printings
  (ours p188, w2 p186). The argument requires "is NOT impossible" (that, not according to to be, is the merely less possible branch; the
  first branch is the impossible one). *non esse impossibile est* is taken as the negated predicate ("it is not impossible"; the *esse …
  est* doubling has no English exponent): "But for the affirmation not to come about according to to be and not to be, and the negation,
  it is not impossible". Three negatives, three in the English. Crux only.
- **363A, 0025 ⟦p3⟧ lemma s3, s20 *aut dictio est, aut negatio*:** *dictio* "diction" per §0; Boethius glosses it *id est affirmatio* (s20),
  rendered as printed.
- **363A lemma s4 *quibuscunque* / 364B re-quotation s23 *quantiscunque*:** two printed words (both printings), "for whatever things" /
  "for however many things".
- **0025 ⟦p4⟧ s1 *illae solae sunt, inquit, contradictiones. Quaecunque secundum esse …*:** the plate's stop splits the lemma's relative
  clause from its antecedent (both printings); kept (Pattern 8), the stranded *Quaecunque* clause opening s2.
- **0025 ⟦p4⟧ s18 *Rursus de his in quibus est tertium praedicatur*:** "in which is is predicated as a third" (stint 8's *verbum tertium
  praedicatum*). *non hic subaudiendum est, illa est negatio …* "it must not be understood here, that is the negation …".
- **0025 ⟦p2⟧ s6 *multa causatio est*** "there is much complaint" (*causatio*, a grievance or pretext; not "causation").
- **0026 ⟦p6⟧ lemma *posse vero et contingere appositiones determinantes quemadmodum in illis esse et non esse veritatem et falsitatem*:**
  no finite verb (both printings); kept elliptical: "but can, and to be contingent, appositions determining, as in those to be and not to
  be, truth and falsity".
- **0026 ⟦p10⟧ lemma *affirmationem vero et negationem haec facientem ad esse et non esse apponere*:** *haec* = the modes (Boethius's gloss
  in 0027: *modos enim ipsos … pro affirmationibus ordinantes*): "but, making these the affirmation and negation, appose them to to be and
  not to be".
- **0026 ⟦p5⟧ s2 *Appositio autem quaedam et praedicatio est et non est*:** "But a certain apposition and predication is, is and is not"
  (the second and third *est* are the words mentioned). s1 *si contingens est ad contingere, si possibilis ad possibile …*: the genders
  (*possibilis*, *impossibilis* agreeing with *propositio*; *necessarium* neuter) have no English exponent.
- **CONVENTION, the modal formulae (0025–0026; a convention for C14 and 0027–0030).** *possibile est esse* "it is possible to be";
  *possibile est non esse* "it is possible not to be"; *non possibile est (non) esse* "it is not possible (not) to be"; without *est*,
  *possibile esse* "possible to be", *non possibile esse* "not possible to be"; *esse possibile / esse non possibile* "to be possible / to
  be not possible" (word order kept: the argument is about which word is subject); the same for *necessarium, impossibile, contingens*.
  *contingere esse* "to be contingent to be", *contingere non esse* "to be contingent not to be", *non contingere esse* "not to be
  contingent to be" (see new terms). Accusative-infinitive examples: *esse hominem* "to be a man", *esse non hominem* "to be a not-man",
  *esse (non) album hominem* "to be a (not-)white man" (the infinite name hyphenated, as stint 7). Finite examples by the stint 7
  convention (*est non albus homo* "a man is not-white", *non est albus homo* "a man is not white", *est albus non homo* "a not-man is
  white"; *ambulat homo* "a man walks", *ambulat non homo* "a not-man walks", *non ambulat homo* "a man does not walk"; *est ambulans homo*
  "a man is walking"). *potest non ambulare* "can not walk" (the possibility of failing, as stints 5–6). *possibile est hodie pluviam non
  esse* "it is possible for there not to be rain today"; *hodie pluviam esse possibile est* "that rain be today is possible" (*esse* first,
  because the next words are *esse subjecimus*).
- **Glossary held:** *potentia, potestas, colligere, casus, praedicere, liberum arbitrium, per accidens* do not occur in the range.
  *posse* "can" (§0; 0026 ⟦p6⟧ *posse vero* "but can"); *actus / actu* "act / in act", *opere* "in work"; *contrajacens* "contrajacent"
  (§0); *dictio* "diction"; *modus* "mode" (modal), "manner" (*hoc modo* "in this manner", *simili modo* "in a like manner").
- **Anchors:** 0025 ⟦p2⟧ s4 `[0362D]` after "similarly" (Latin *Similiter [0362D] autem*); ⟦p4⟧ s6 holds two printed sentences across
  `[0363D]` and the English repeats the id (one-to-many); ⟦p4⟧ s24 "in them is [0364C] enunciated"; 0026 ⟦p1⟧ s7 "to be is [0365D]
  possible"; ⟦p5⟧ s2 `[0366D]` at the end of "is, is and is not" (Latin *est et non [0366D] est*). Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *modus* (the modal sense, §0) and *secundum modum* "according to the mode";
*praeter modum* "without a mode"; *contingere* in the modal formula "to be contingent" (kept apart from *posse / possibile*, which the
argument sets beside it; non-modal *contingit* "it happens", 365A lemma, 365C s7); *appositio; apponere; appositum* "apposition; to
appose; what is apposed"; *determinare* "to determine" (§0; *appositiones determinantes* "appositions determining"); *complecti* "to be
combined" (passive sense, glossed by Boethius *quarum natura in complexione est*; stint 9 "to combine"); *complexio* "combination" (as
stint 9); *disponere* "to dispose"; *digerere* "to set out" (*quas supra digessimus*; *oppositiones digerit*); *exsequi* "to set out"
(*planius exsequitur*), *persequi* "to pursue"; *perspicere* "to examine"; *speculari* "to consider"; *miscere* "to mix"; *causatio*
"complaint"; *terminare* "to settle" (362D *terminata sunt*), "bounded" (367A *falsitas terminata*); *subaudire* "to understand" (as stint
7); *pronuntiare* "to pronounce" (as stint 6); *sermo* "discourse" (§0); *obscurus* "obscure"; *inductio* "induction" (as stint 5);
*probare* "to prove", *approbare* "to confirm" (kept apart, both in 0025 ⟦p4⟧); *valere* "to be worth"; *possibilitas* "possibility";
*possibilius / impossibilius* "more possible / more impossible"; *minus possibile* "less possible"; *eligere* "to choose"; *referre* "to
refer"; *dimovere* "to move away"; *ambulabilis; visibilis* "walkable; visible"; *secari* "to be cut"; *actu et opere* "in act and in
work"; *coelum; motus; moveri* "the heaven; motion; to be moved"; *pluvia* "rain"; *lignum* "wood"; *aptare* "to fit"; *accommodare* "to
accommodate"; *convenientes (negationes)* "agreeing (negations)" (*convenire* "to agree", as stints 8–9); *consentire / dissentire* "to
consent / to dissent"; *disjungere* "to disjoin"; *perimere* "to do away with" (as stint 4); *integer* "entire"; *naturaliter* "naturally";
*singuli (modi)* "the single (modes)"; *universaliter* "universally" (§0).

**Differences between the two printings, 362C–368C (no action; our TEI follows a reading that construes at each):** 363A lemma ours
*ejus auæ est* (italic *q* worn to an *a*-shape, 600 dpi) / w2 *quæ* = TEI; 364A ours *negatio est. non esse hominem* (a point, 600 dpi)
/ w2 *est,* = TEI; 366B lemma ours *contingens esse, etenim* = TEI / w2 *contingens, etenim* (no *esse*); 366C lemma ours *simili modo.
ut* (a point, 600 dpi) / w2 *modo, ut* = TEI; 367C lemma ours *sed non impossibile esse* = TEI / w2 *sed non impossibile est*. Worn sorts
on ours only (TEI follows the sound reading): 362C lemma *determ natis*, 365B *Cur aut m*, 368A *dicit eni n*. The two printings set every
page of the range with different line breaks.

**Polarity read (0025–0026), every *non, nec, neque, nullus, nihil, nunquam, nisi, minime* counted paragraph by paragraph against the
English (*not, no, never, neither, nor, nothing, none, cannot*): Latin and English agree in all 15 paragraphs** (0025: 2/2, 2/2, 19/19,
67/67, 7/7; 0026: 31/31, 4/4, 6/6, 1/1, 5/5, 3/3, 4/4, 31/31, 30/30, 7/7). All carried. Lemma 362C *de possibili esse et non possibili,
de contingenti et non contingenti*; 362C *non possibile est hoc fieri* "it is not possible for this to come about"; lemma 363A *negatio
est, non esse hominem, non, esse non hominem* (the bare *non,* carried as "not,"); *sed non, esse non album hominem*; lemma 363A *ambulat
non homo … non ambulat homo* kept apart ("a not-man walks" / "a man does not walk"); 363B lemma *et non ambulare et non dividi*;
363B–C *non est negatio … est non homo … non est non homo* (every infinite *non* hyphenated, every negating *non* free); 363C *hominem
quidem esse non tamen album* "a man, yet not white"; *quare non sunt sibimet oppositae*; 363D *Igitur nec* "Therefore neither"; 364A–B
*non illa negatio est … Non illa quae dicit … non hic subaudiendum est*; 364D *sed non ea quae est non possibile est esse*; 365B lemma
*non semper in actu est … et non ambulare … et non videri … Non igitur … negatio est possibile est non esse*; 365B *nulla ratione possunt
non esse* "can on no account not be"; 365C *non potest convenire* "cannot agree"; *nulla ratione conveniunt* "on no account agree";
365D *potest non ambulare* "can not walk"; 366A s10 *non sic dictum est … et non secundum esse, vel non esse*; s12 (crux above); s13
*quam ut non secundum esse et non esse*; 366B lemma *et non ea quae est possibile non esse*; 366B *inveniri non possunt … fieri non
potest, nec hoc in solis possibilibus*; 367C lemma *nunquam simul in eodem verae sunt* "are never true at once"; s7 *nec … nunquam*
(crux above); 367D *non modo non esse negationem … sed omnino negationem non esse* "not only is not … but is not a negation at all";
368A *simul esse non possint* "cannot be at once"; *simul esse non poterit* "will not be able to be at once"; 368A *non oportet dici*
"one ought not to say"; 368B *non dicenda est illa esse negatio* "that must not be said to be the negation"; lemma 368C *non possibile,
non contingens, non impossibile, non necessarium, non verum* (five carried).

## Stint 11 (chunks 0027–0028)

Stint 11 (C11k, Opus, 2026-12-19): chunks **0027–0028** (cols 368C/D–375D, 3,141 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p189** (367/368) collated below 368C (commentary
*Regulam dat universalem …*, 368C–D, and the full-width *Oppositiones* table at the foot: the item stint 10 owed); **p190** (369/370);
**p191** (371/372); **p192** (373/374); **p193** (375/376), collated down the left column to the end of the lemma *At vero illud … quod sane
est inconveniens.* (375D). The rest of p193 (375D *Dicimus ei quod …* and all of col. 376) read for notes only and owed to 0029.
**Second printing** (`patrologiaecurs12unkngoog.pdf`): ⚠ **the map shifts and a leaf is missing.** w2 p187 = 367/368 (stint 10),
**p188 = 371/372**, p189 = 373/374, p190 = 375/376, p191 = 377/378 (corners read on all): from 371 the map is **(col+5)/2**, and **the
w2 scan has no 369/370 page at all.** For cols 369–370 the only other witness is the THIRD COPY `raw/scans/pl064-w3/pl64-w3.pdf`
(a Google scan of the FIRST printing, same setting as ours): **p191 = 369/370, (col+13)/2** (corners read), used for every doubtful
reading on 369–370; it is a second photograph, not a second printing. Every marker site, TEI fault and doubtful reading on 371–375 re-read
on w2. **Foot notes: checked zero on pp. 189 (below 368C), 190, 191, 192, 193** (every layer, foot of both columns). No Greek, no figure.

**Apparatus fired in 0027–0028: 0 `[sic:]` · 2 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 4** (one letter E11, one word E11, one punctuation E11, one hyphen), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **369D, 0027 ⟦p26⟧ s5 `[cj: *ut sit*; read *ut non sit*, "that it not be"]`.** Our scan p190 and the third copy p191 (both first
  printing; no second printing exists for this leaf) *sed quod potest fieri ut non sit, non est impossibile ut non sit: ergo quod contingit
  non esse, non est impossibile ut sit, sed quod non est impossibile non esse, non idcirco …*. The second order runs *possibile non esse →
  contingit non esse → non impossibile non esse → non necessarium non esse*; the conclusion drawn after *ergo* repeats the clause just
  proved, which has *ut non sit*, and the next clause takes it up as *quod non est impossibile non esse*. The faithful English concludes
  a different (unargued) proposition. A dropped *non*, the author's own text settling it: literal + `[cj:]` (Wilson's ruling (2)).
- **374B, 0028 ⟦p14⟧ s5 `[cj: *hoc necesse est non esse*; read *hoc necesse est esse*, "this is necessary to be"]`.** Both printings (ours
  p192, w2 p189) *Rursus quod impossibile est non esse, hoc necesse est non esse. Rursus quod impossibile est non esse, hoc necesse est esse,
  ut igni …*. The first sentence states the contrary of the lemma (*Quod vero impossibile est non esse, hoc necessarium est esse*, 373C) and
  of the sentence that follows it; an intrusive *non*, literal + `[cj:]`. With the conjectured reading s5 and s6 say the same thing (the
  first is probably a garbled anticipation of the second); the marker does not resolve that, it only stops the English asserting the false
  equivalence.
- **0371B, 0027 ⟦p32⟧ s4, TEI fault (E11):** TEI `contrad ctoriae`; ours p191 *contrad ctoriæ* (the *i* not inked), w2 p188
  *contradictoriæ*. English "as contradictories"; pending patch. (Ours sets the same worn gap in *contrad ctoria* at 372C, where the TEI
  already reads *contradictoria*.)
- **0372A, 0027 ⟦p34⟧ s1, TEI fault:** TEI `ejus-quae`; both printings *ejus quæ* (no hyphen, mid-line). Markup; pending patch.
- **0371D–0372C, 0028 ⟦p3⟧ s2, TEI fault (E11, punctuation):** TEI *non possibile est esse.* at the foot of 371D, then `[0372C]` *illa quae
  dicit … comitatur*; ours p191 a round mark at the baseline (600 dpi: point or worn comma, not decidable), w2 p188 a comma. The stop breaks
  *eam … comitatur*; the English carries the comma; pending patch. (w2 *ea quæ* for ours *eam quæ* = TEI: ours construes, no action.)
- **0373D–0374B, 0028 ⟦p14⟧ s4, TEI fault (E11):** TEI and ours p192 (300 and 600 dpi, heavy ink) *junctum eum esse efficit*; w2 p189
  *junctum cum esse efficit*. *cum esse* answers *ad id quod est non esse* in the same sentence; *eum* has no antecedent. English "joined
  with to be"; pending patch; no marker.
- **370D, 0027 ⟦p28⟧ s8 *Negatio vero impossibilia*:** TEI *impossibilia*. On our scan p190 (300 and 600 dpi) and on the third copy p191
  the last letter of the word is a damaged sort (not a clean *a*, not a clean *s*), and no second printing exists for this leaf. The
  sentence is the pair of s7 (*affirmatio impossibilis*) and of s6 (*Negatio vero impossibilis, ea quae dicit*): sense "the negation of
  the impossible", E12 style, **crux only, no patch** (a reading not seen is not written), no marker.
- **370A, 0027 ⟦p26⟧ s7 *quod igitur necesse est, non esse impossibile est esse*:** both first-printing copies (ours p190, w3 p191) set the
  comma after *necesse est* (sense *necesse est non esse, impossibile est esse*, the third order's last step). Rendered by the sense,
  "what therefore is necessary not to be, is impossible to be"; the displaced comma is recorded here, not reproduced (it would strand *non
  esse*), as stint 5 did at 332A.
- **369A, 0027 ⟦p13⟧ *verum est / verum non est / non verum est / non verum non est*:** the argument is where *non* stands, so the
  Latin word order is kept (as stint 8's transposition passage): "true is / true is not / not true is / not true is not". Elsewhere
  *verum, non verum* (the lemma's pair) "true, not true".
- **CONVENTION, the modal tables (0027–0028; for C14).** Cells by stint 10's modal formulas, capitalised as the plate's cells: *Possibile est
  (non) esse* "It is possible (not) to be", *Non possibile est (non) esse* "It is not possible (not) to be"; the same for *impossibile,
  necessarium / necesse* (both "necessary": §0 gives one English to *necesse* and *necessarius*, so *Necessarium est esse* (the
  *Oppositiones* tables) and *Necesse est esse* (the others) read alike; recorded here). **Finite *contingit esse*** (new in this range)
  "it is contingent to be", *non contingit esse* "it is not contingent to be" (stint 10's infinitive *contingere esse* "to be contingent to
  be" kept for the infinitive, 371A); *contingens esse* "contingent to be". In the argument *contingit aliquando ut sit* "it is contingent at
  some time that it be" (Boethius equates it with *contingit esse*: *et hoc est contingit esse*), but non-modal *contingit* "it happens"
  (0027 ⟦p33⟧ s3 lemma *contingit enim esse veras utrasque* "for it happens that both are true"; 0028 ⟦p26⟧ s2 lemma *Quare contingit*).
  Labels: *Oppositiones* "Oppositions"; *Affirmatio / Negatio* "Affirmation / Negation"; *Contradictio* "Contradiction"; *Contraria*
  "Contrary"; *Consentientes* "Consenting"; the plate's abbreviations carried as abbreviations (*contradict.* "contradict.", *Affirm.*
  "Affirm.", *impossib.* "impossib.", *possib.* "possib."); stops and their absence as printed in each cell.
- **The tables: how many, where, reading order.** Eight in the range, all carried as the TEI's text paragraphs (§1.7), one English row per
  printed row, in the TEI's order, which is the plate's: **(1)** p189 foot, full width under 367D/368D, *Oppositiones* I (4 rows, two
  cells); **(2)** p190 head, full width over 369A/370A, *Oppositiones* II (label on the first row, as on the plate; TEI bare `[0369]`);
  **(3)** p190 left column 369B–C, the *subscriptio* (8 rows of two cells, in the column, not full width; the band letter C beside row 5,
  the TEI's `[0369C]`); **(4)** p191 head, full width over 371A/372A (3 rows, four cells, *contradict.*; TEI bare `[0371]`); **(5)** p191
  middle, full width between 371C/372C above and 371C–D/372C–D below, the brace table (two braced groups: *Affirmatio. Necesse est (non)
  esse. { Contradictio / Contraria } { … } { Negatio / Affirmatio }*), carried as the TEI's two lines per group, 0027 ⟦p35⟧–⟦p36⟧ and 0028
  ⟦p1⟧–⟦p2⟧ (stint 1's patch *sese* → *esse* confirmed at the plate: *Necesse est esse.*); **(6)** p192 head, full width over 373A/374A (2
  rows); **(7)** p192 middle, full width between 373B/374B above and 373C/374B below (5 centred lines); **(8)** p193 left column 375A, the
  *Consentientes* table (8 rows in the column). **Reading order confirmed at the plate for all three TEI descents:** 368D→`0367` (p189: both
  columns end, then table 1 across the foot; p190 opens with table 2, then 369A); 372C→371C (p191: 371A–C left and 372A–C right above,
  table 5 across, then the LEFT column below, 371C–D, then the RIGHT, 372C–D; the TEI repeats `[0371C]` and `[0372C]` at the resumptions);
  374B→`0373` (p192: 373A–B left, 374A–B right, table 7 across, then 373C–D left, then 374B–D right; the TEI's bare `[0373]` opens the
  lower left column and `[0374B]` repeats at the lower right). TEI = plate throughout: no fault.
- **Ambiguous *sequi*.** With two neuter terms (*id … illud*) or two infinitive phrases, the Latin does not show which follows which; the
  English takes the direction the argument and the tables fix (possible → not impossible → not necessary; not possible → impossible →
  necessary not), using "is followed by" where the following term stands second (0027 ⟦p14⟧ lemma, ⟦p27⟧ s2; 0028 ⟦p3⟧, ⟦p6⟧ s3, ⟦p14⟧,
  ⟦p25⟧ s2, where *ut id quod esset possibile sequeretur illud quod est non necessarium* is fixed by *secundum praecessionem possibilis*).
  The lemma 0028 ⟦p26⟧ s1 keeps the Latin order and its ambiguity ("that which is possible to be, not impossible to be follows").
- **0028 ⟦p3⟧ s3 and ⟦p6⟧ s1 *contradictio ejus quae est, necesse (est) esse*:** both printings. Read as "the contradiction of that which
  is, necessary to be", this misnames the term (the contradiction of *necesse esse* is *non necesse esse*); read as "its contradiction,
  which is, necessary to be" (*ejus* = *non necesse esse*), it says what the argument needs. Rendered literally by the formula used
  everywhere else ("the contradiction of that which is, it is necessary to be"); crux only.
- **0028 ⟦p14⟧ s17 *et hanc quoque sequitur id quod proponimus, non impossibile est non esse, non necesse est non esse*:** *hanc* has no
  clear antecedent; the pair named is the second row of the *Consentientes* table. Rendered literally; crux only.
- **0028 ⟦p6⟧ s7–s8:** the plate's stop after *possibile est non esse* (both printings) strands *sed negationem eam quae est …* from the verb
  of the next sentence (*Non sequitur affirmatio …*): kept (Pattern 8), the English s7 ending on "of that affirmation which is, it is possible
  not to be." **⟦p14⟧ s10, s12** (*Nam quoniam non impossibile esse, sequitur possibile esse.*; *Rursus id quod est impossibile esse, quoniam
  sequitur non possibile esse.*): subordinate clauses standing alone between stops, kept as printed.
- **0028 ⟦p24⟧ s1 lemma *An certe impossibile est sic poni necessarii contradictiones.*** an unmarked question, stop as printed (both
  printings). ⟦p25⟧ s1 *Forte, inquit* is Boethius's "Perhaps, he says", not an editor's *Forte*.
- **0027 ⟦p1⟧ s3:** *aut ad id quod dicimus est, et non est, apponamus* has no second *aut*; "either to that which we say" kept. *in
  contrarium disponantur* "are disposed contrariwise".
- **0027 ⟦p13⟧ s1 *ad demonstrationem omnium modorum valet*** "is of worth for the demonstration of all the modes" (*valere* "to be worth",
  as stint 10; *idem valere* "to be worth the same", 0028 ⟦p14⟧).
- **0028 ⟦p13⟧ lemma s1 *quoniam contrariae impossibile necessario redditur idem valens*** "that the impossible is rendered to the
  necessary of the contrary as worth the same"; s4 *haec econtrario* "these from the contrary".
- **0028 ⟦p12⟧ s4 *integre descriptum esse ratione perspiciet*** "he will perceive by reason that it has been described entirely"
  (*perspicere* "to perceive" here; stint 10 "to examine").
- **Anchors:** 0027 ⟦p1⟧ s3 `[0368D]` after "a certain predicate" (Latin *praedicatum [0368D] est … quoddam*); ⟦p14⟧ s5 "not [0369B] to
  be"; ⟦p26⟧ s5 "has such [0369D] a consequence"; ⟦p27⟧ s2 "the negation [0370C] of the impossible"; 0028 ⟦p3⟧ s2 `[0372C]` before "is
  accompanied" (Latin *esse. [0372C] illa quae dicit … comitatur*), "to be [0372D] cold"; ⟦p6⟧ s4 "necessary [0374A] to be"; ⟦p14⟧ s16
  "in converse manner [0375A] rendered"; ⟦p23⟧ s1 "made [0375B] contrariwise". Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *regula* "rule"; *ordinare* "to order"; *ordo* "order" (*ordine converso* "in
converse order"); *series* "series"; *in contrarium* "contrariwise" (*in contrarium locatae / ductae* "placed / drawn contrariwise");
*conversim* "conversely" (§0 *convertere* "to convert": *convertitur* "is converted", *conversae* "converted", *conversio* "conversion");
*econtrario* "from the contrary"; *contrario modo* "in a contrary manner"; *contrarietas* "contrariety"; *subscriptio* "subscription" (the
table written below); *descriptio* "description" (as stint 4); *praecessio* "precedence"; *socius* "companion"; *comitari* "to accompany" (as
stint 9); *expedire* "to dispatch"; *pertractare* "to treat thoroughly"; *commode* "fittingly"; *consequentes / consequentia* "consequents /
consequence"; *demonstratio* "demonstration"; *liquere* "to be clear"; *reticere* "to pass over in silence"; *reprehendere* "to reprove";
*flectere* "to bend"; *proprietas* "property"; *collocare* "to place"; *inchoare* "to begin"; *permutare* "to interchange" (as stint 8);
*speculari* "to consider" (as stint 10); *idem posse* "to be able to do the same" ("can do the same"); *valere* "to be worth" (as stint
10); *ignis; calor; frigidus* "fire; heat; cold"; *inesse* "to be in" (as stint 4); table labels *Oppositiones, Consentientes, Contraria*
(above).

**Differences between the printings and copies, 368C–375D (no action unless stated):** 369–370 have no second-printing leaf (w2 skips from
367/368 to 371/372); 369B lemma ours and w3 *illa quæ est. necesse* (a point) / TEI comma: construes either way, no action; 371B ours
*contrad ctoriæ* / w2 clean (pending patch); 371D ours *eam quæ* = TEI / w2 *ea quæ*; 371D foot ours a round mark / w2 comma / TEI stop
(pending patch); 372A lemma w2 *sequntur* / ours *sequuntur* = TEI; 372A ours *non impossibile. contradictionem* (a point) / w2 comma = TEI;
373D ours *eum* = TEI / w2 *cum* (pending patch). Worn sorts on ours only (TEI follows the sound reading): 372C *contrad ctoria*, 372D
*ne·esse*, *quæ e t*, 373A *Dissimill*, 373B *inte re*, 369B lemma *Consequen'iæ … nen'ibus*. The two printings set 371–375 with different
line breaks.

**Polarity read (0027–0028), every *non, nec, neque, nullus, nihil, nunquam, nisi, minime, nemo* counted paragraph by paragraph against the
English (*not, no, never, neither, nor, nothing, none, cannot*), the `[cj:]` text excluded: Latin and English agree in all 36 paragraphs of
0027 and in 25 of 26 of 0028**; the one difference is 0028 ⟦p12⟧, where the English *unlike* (for *Dissimili*) is counted and the Latin
*dis-* is not (2/3). All carried. The modal formulas keep every *non* in its place: *non possibile est non esse* "it is not possible not to
be", never "it is necessary"; 0027 ⟦p13⟧ *verum non est … non verum est … non verum non est* in the Latin order; 0027 ⟦p26⟧ (72 negatives)
*non idcirco jam necesse est esse* "is not for that reason already necessary to be", *non est impossibile ut non sit*, *ut sit* carried and
marked `[cj:]`, *quod nunquam contingit, nunquam esse potest* "what is never contingent, can never be", *non contingit coelum non moveri*
"it is not contingent for the heaven not to be moved"; 0027 ⟦p32⟧ *affirmatio non sequitur affirmationem*; ⟦p33⟧ lemma *Non enim est
negatio … non necesse est esse* "For the negation … is not, it is not necessary to be"; *non eodem modo* "not in the same manner"; ⟦p34⟧ *non
sequitur … sed potius contraria*; *quae tametsi non significent necessitatem*; 0028 ⟦p3⟧ *neque enim dici potest consentire* "for neither
can … be said to consent"; *necesse est non esse ignem frigidum, non necesse est esse ignem frigidum* "it is necessary for fire not to be
cold, it is not necessary for fire to be cold"; ⟦p6⟧ *quae non sunt contradictoriae*; *non sequitur*; ⟦p14⟧ *nullus enim dixerit* "for no
one would say"; *non ergo necesse est esse* "not therefore is it necessary to be"; s5 *hoc necesse est non esse* carried and marked
`[cj:]`; *ut igni impossibile est non inesse calorem* "as it is impossible for heat not to be in fire"; ⟦p25⟧ *nam si non* "for if not";
*non a possibili inchoandum* "one must not begin from the possible"; *non igitur verum est* "therefore it is not true".

## Stint 12 (chunks 0029–0030)

Stint 12 (C11l, Opus, 2026-12-19): chunks **0029–0030** (cols 375D–382B, 3,097 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p193** (375/376) collated below 375D (commentary
*Dicimus ei quod …* and all of col. 376: the item stint 11 owed); **p194** (377/378); **p195** (379/380); **p196** (381/382; the first
digit of 381 and the last of 382 damaged, the sequence confirmed by p195 and w2 p193), collated to the end of the lemma *Et est quidem
fortasse … considerare oportet.* (382B). The rest of p196 (382C *Principium, inquit …* to the foot) read for notes only and owed to
0031. **Second printing** (`patrologiaecurs12unkngoog.pdf`, (col+5)/2): corners read on w2 p190 (375/376), p191 (377/378), p192
(379/380), p193 (381/382); every marker site, TEI fault and doubtful reading re-read there (600 dpi where a point or a letter was in
doubt). **Foot notes: checked zero on pp. 193 (below 375D), 194, 195, 196** (every layer, foot of both columns). No Greek, no figure.

**Apparatus fired in 0029–0030: 0 `[sic:]` · 1 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 2** (punctuation; one where both printings agree against the TEI, one E11), filed in
`data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **⭐ *potestas* "power" / *potentia* "potency" (orchestrator ruling 2026-12-19): THE PASSAGE THE RULING WAS MADE FOR, and the ruling
  holds.** Every *potestas* in the range is "power" (0029 ⟦p10⟧ lemma ×3; 0030 ⟦p1⟧ passim, ⟦p2⟧ s3, ⟦p3⟧ s9, s12, s13, s16, s21), every
  *potentia* "potency" (two, both read at the plate on both printings: 380B, 381B); *actus* "act", *actu* and *in actu* "in act",
  *agere* "to act", *possibilitas* "possibility", *vis* "force" (379A lemma *vim irrationabilem* "an irrational force"). The two key
  sentences read:
  - 380B (0030 ⟦p1⟧ s16), *ut doceremus non omnem potestatem oppositorum esse potentiam, sed alias veras esse hujusmodi potestates quae
    actu essent, et unam rem solam possent, ab oppositorum vero potestate discederent*: "that we might teach that not every power is a
    potency of opposites, but that others are true powers of this sort, which were in act, and could do one thing alone, but departed
    from the power of opposites." *oppositorum* is construed with *potentiam* (the lemma glossed, 379A, is *non omnis potestas
    oppositorum est*, "not every power is of opposites"); the other construal ("not every power of opposites is a potency") says
    nothing the passage argues. With the ruling the English says exactly what the Latin says and shows the reader that Boethius
    changes the word inside the sentence; the sense is not falsified.
  - 381B (0030 ⟦p3⟧ s13), *illa vero quae sunt immobilia … id est divina solam illam habent potentiam quae secundum actum dicitur*: "but
    those which are immovable … that is, divine things, have only that potency which is said according to act." Read against the
    sentence before (*illa potestas, quae non secundum actum dicitur*, "that power … which is said not according to act"), Boethius
    uses *potentia* here for the same genus he has just called *potestas*; the English shows the change and does not hide it. ⚠ In
    English school vocabulary "potency" and "act" are opposites, so "potency … according to act" can read as a paradox. The paradox is
    the Latin's own (*potentia secundum actum*: the "power" of what already is, as fire's to be hot, 381D *eam quae secundum actum est
    potestatem*), not one the ruling creates. **Readable and true as ruled; no alternative needed.** (Were one wanted, "power" for both
    words would read more smoothly and lose the visible change of word at both sites; not recommended.)
- **379D, 0030 ⟦p1⟧ s8 `[cj: *et non*; read *et non calefacere. Omnis*, "and not to heat. Every"]`.** Both printings (ours p195, w2 p192)
  *Irrationabilis vero non omnis, sed quemadmodum dictum est, ignem non est possibile calefacere, et non omnis, inquit, secundum rationem
  potestas opposita quoque valet.* The sentence copies the lemma (379A) word for word as far as *calefacere, et non*, then runs into a new
  clause without the lemma's *calefacere*. As printed the English says "not every power according to reason is capable of the opposites
  too", which contradicts the lemma (*secundum rationem potestates eaedem plurimorum etiam contrariorum sunt*), s4–s5 of the same paragraph
  (rational powers *non unius possibilitatis, sed plurimorum … atque oppositorum*), and s9, which sets the irrational against it
  (*Irrationabilium vero non omnis*). The author's text settles it: the printed *non* belongs to the lost *non calefacere*, and *omnis …
  secundum rationem potestas opposita quoque valet* is the affirmative re-statement. Literal + `[cj:]` (Wilson's ruling (2), tier brief).
  The printed form opened in the marker is *et non*: the anchor `[0379D]` stands between *non* and *omnis* in the Latin twin, so *non
  omnis* is not a verifiable string. The English keeps "and not [0379D] every".
- **377D lemma, 0029 ⟦p8⟧ s1, TEI fault (punctuation):** TEI *quod necessarium esse, possibile esse sequatur*; both printings (ours p194,
  w2 p191, both at 600 dpi) print a point after *esse* with lower-case *possibile* following (a round dot; the comma after *sequetur* on the
  next line has its tail). Pattern 8, as 0020 ⟦p10⟧ s3: the English carries the stop inside the one stamped sentence ("whether to that which
  is necessary to be. possible to be follows."); pending patch.
- **382A, 0030 ⟦p3⟧ s30, TEI fault (E11, punctuation):** TEI *possibile esse eique consentit* (no mark); ours p196 a point (lower-case
  *eique*; *consen·it*, the *t* worn), w2 p193 a comma. The English carries the comma; pending patch.
- **0029 ⟦p1⟧ s1 *sequitur ergo eam quae est non necesse esse, illam quae dicit, necesse est esse, eique consentit*:** both pronouns are
  accusative (both printings); no subject is printed for *consentit*. The chain argued (necessary → possible, as proposed → not impossible →
  not necessary) makes "not necessary to be" the follower: "therefore that which is, not necessary to be, follows that which says, it is
  necessary to be, and consents with it, which is impossible." Crux only.
- **0029 ⟦p3⟧ s2 *quod autem necesse esse non esse, non potest esse*:** the first *esse* is the copula of *necesse* (the pair of *quod
  necesse est esse* before it): "but what is necessary not to be, cannot be". ⟦p3⟧ s14 *non necesse esse non esse* "not necessary to be not
  to be" is kept word for word (it is the proposition named).
- **0029 ⟦p3⟧ s14 *unde etiam secutus est*:** masculine (Aristotle): "whence too he has followed". Both printings.
- **0029 ⟦p8⟧ lemma s2 *necesse esse est ipsum dicere possibile non esse*:** "it must needs be that he himself say possible not to be"
  (*necesse esse est* = "it must needs be"; *ipsum* "he himself"). Boethius's gloss (⟦p9⟧ s3) confirms the sense: the objector must name
  *possibile est non esse* as the negation. s4 *Quare erit necesse esse, contingens non esse* rendered word for word, "Wherefore it will
  be necessary to be, contingent not to be" (Boethius: *erit contingens quod necessarium est*).
- **0029 ⟦p2⟧ lemma s2 *Illi enim utraque contingit accidere, horum autem utrumlibet verum fuerit, nondum erunt illa vera*:** *contingit*
  is modal here (Boethius's gloss, ⟦p3⟧ s9: *id est posse esse et posse non esse*): "For to it both are possible to befall" (§0
  *contingere* "to be possible" by sense; not the modal formula *contingit esse*). The lemma prints no *si*; the conditional is carried
  by inversion, "should either one of these have been true" (*utrumlibet* the plain pronoun "either one", stints 3 and 5); the gloss
  (⟦p3⟧ s11) has *si utrumlibet*, "if either one".
- **0030 ⟦p2⟧ lemma s2 *non similiter dicitur* / re-quotation ⟦p3⟧ s7 *non simpliciter dicitur*:** two printed words, in both printings
  (w2 p192 *similiter dicetur*, w2 p193 *simpliciter*): "is not said similarly" / "is not said simply".
- **0030 ⟦p2⟧ lemma s1 *Quaedam vero potestates aequivoce sunt*** (and the re-quotation ⟦p3⟧ s6): "But certain powers are so equivocally"
  (*aequivoce* the adverb, §0's family; "so" = powers).
- **0030 ⟦p1⟧ s5 *ut possibilitas medicinae est curare, quae quoniam … non solum potest curare*:** *quae* (the possibility) is left as the
  subject of *potest*, though the sense is the physician's: "which … not only can cure"; *est rationabilis potestas medico curandi* "the
  physician has a rational power of curing" (dative of possession). Anacoluthon kept.
- **0030 ⟦p1⟧ s9 *ignis autem cum irrationabilis potestas sit calefacere non potest et non calefacere*:** parallel to *cum ferrum calere
  sine ratione potestas sit … potest etiam non calere*: "but fire, since to heat is an irrational power, cannot also not heat". s10
  *irrationabiles potestates non omnes non posse contraria* "the irrational powers not all cannot do contraries" (both negations); *non
  calefactibilis non est* "is not not-capable of heating" (the infinite term hyphenated).
- **0030 ⟦p3⟧ s21 *et nunquam esse non potest calidus*:** both printings. Taken word for word, "and it never cannot be hot", a weaker claim
  than the parallel *nunquam possit non esse* ("can never not be") in the same sentence, but not a false one (fire is never unable to be
  hot), so no marker: rendered literally, crux only.
- **0030 ⟦p1⟧ s3 *Alia vero sunt quae mutari possunt, ut coelum unam rem solam potest*:** the heaven is printed as the example of things
  that can be changed, and then as able to do one thing alone (to be moved); as printed.
- ***posse* + accusative / *valere*:** *opposita possunt / potest* "can do (the) opposites", *unum possunt* "can do one thing" ("do"
  supplied, as English needs an object verb); absolute *possunt* "are able" (0029 ⟦p10⟧ lemma *in his quae non secundum rationem
  possunt* "in those which are able not according to reason", so the English does not read "cannot"). ***opposita valet*** (0029 ⟦p10⟧
  lemma; 0030 ⟦p1⟧ s3, s8, s9) "is capable of the opposites": the sense differs from stints 10–11's *valere* "to be worth" (*idem valet*),
  which stands for that sense; here it is Aristotle's capacity.
- ***lumen* / *lux*:** 381C *habet in se lumen* and *habere lucem* both "light" (no second English word that is not a gloss); recorded
  here. *lucidus* "bright", *lucere* "to shine".
- ***praeter rationem aliquam*** "without any reason" (*praeter* "without", stint 9) and ***sine ratione*** "without reason" (*sine*
  "without", as 0003 *sine tempore*): the work already renders both "without"; recorded.
- **Ambiguous *sequi* (stint 11's rule):** where two neuter terms or two infinitive phrases leave the direction open, the English takes
  the direction the argument fixes (possible → not impossible → not necessary not; not possible → impossible, necessary not): 0029 ⟦p1⟧
  s1, s5, ⟦p7⟧ s9 ("not possible to be is followed by both of these"), s11; 0030 ⟦p2⟧ s7 ("what is from necessity is followed by can be",
  as Boethius's gloss ⟦p3⟧ s27 *consequens est id quod est posse esse* shows). The lemma 0029 ⟦p2⟧ s5 keeps the Latin order and its
  ambiguity ("For that follows this which is, impossible to be, and necessary not to be"). ⟦p9⟧ s11 *ita sequitur* "he follows on
  thus" (proceeding, not consequence).
- **The table (377A/378A, 0029 ⟦p4⟧–⟦p6⟧):** full width across p194 between the upper and the lower halves of both columns; three rows,
  four cells each, carried as the TEI's paragraphs by the stint 11 convention: "Affirmation. It is impossible to be. Contradict. It is
  not impossible to be." / "Negation. It is not possible to be. Contradict. It is possible to be." / "Affirmation. It is necessary not to
  be. Contradict. It is not necessary not to be." **Reading order at the descent 378A→377A:** p194 sets 377A (left) and 378A (right) above
  the table, then the lower left (377A–D, the TEI repeats `[0377A]` at *Haec enim quae dicit*), then the lower right (378A–D, `[0378A]`
  repeated at *ipsum [0378A] dicere*): = TEI, no fault.
- **0030 ⟦p3⟧ s10** holds two printed sentences (*… et in immobilibus. [0381B] Mobilia vocat …*); the English keeps them in the one stamp,
  the anchor between them.
- **Glossary held:** *praedicare* "to predicate" throughout 0030 (*praedicatur, praedicentur, praedicari, praedicantur*); *secundum praedictum modum* (0029 lemma ⟦p2⟧ s6, ⟦p7⟧ s11) "according to the aforesaid manner" (*praedicere* in its plain sense "to say before", not "to foretell": nothing is foretold). *colligere, casus, liberum arbitrium, placitum, subalternus* do not occur. *contingere* non-modal "to happen" (*nihil impossibile contingit* "nothing impossible happens"; *aliquid impossibile … contingit* "something impossible … happens"), modal at 0029 ⟦p2⟧ s2 (above); *contingens* "contingent".
- **Anchors:** 0029 ⟦p1⟧ s1 "not impossible [0376A] to be"; ⟦p2⟧ s6 "These [0376C] contradictions" (Latin *Sequuntur [0376C] igitur*);
  ⟦p3⟧ s13 "to walk, [0378A] it is not necessary" (the first of the two `[0378A]`, at the top of the right column above the table);
  ⟦p8⟧ s2 "he himself say [0378A]"; ⟦p9⟧ s6 "will be contingent [0378D]" (Latin *contingens [0378D] quod necessarium est*); 0030 ⟦p1⟧
  s16 "a skin can be cut [0380B]" (Latin *secari [0380B] pellis*); ⟦p3⟧ s5 "cannot [0381A] be not hot" (Latin *non [0381A] potest*); s24
  "can not [0382A] be". Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *rationabilis / irrationabilis* "rational / irrational" (as C6/C9);
*secundum rationem* "according to reason"; *vis* "force"; *possibilitas* "possibility" (as stint 10); *aequivoce* "equivocally";
*calidus* "hot"; *calere* "to be warm"; *calefacere* "to heat"; *calefactibilis* "capable of heating"; *frigidus; frigus* "cold (adj.);
cold (n.)"; *lucidus; lucere* "bright; to shine"; *lumen; lux* "light" (both); *sol* "the sun"; *nix* "snow"; *ferrum* "iron";
*pellis* "skin"; *secari* "to be cut" (as stint 10); *incidi* "to be cut" (lemma 378A; the same English, a different verb, recorded);
*medicina; medicus; curare* "medicine; physician; to cure"; *mobilis / immobilis* "movable / immovable"; *generatio; corruptio;
corrumpi* "generation; corruption; to be corrupted"; *generatus* "generated"; *mortalis* "mortal"; *nasci; mortem oppetere* "to be
born; to meet death"; *divina* "divine things"; *sempiternus* "everlasting"; *fixus; constitutus* "fixed; settled" (stint 7
*constitute* "settledly"); *universalitas* "universality" (as stint 4); *significatio possibilitatis* "signification of possibility";
*principium* "principle" (as stint 6); *consequentia* (n. pl.) "the consequents" (lemma 382B); *oportet* "it behoves"; *subruere*
"to undermine"; *subvertere* "to overturn"; *auferre* "to take away"; *suscipere* "to receive"; *capere (frigus)* "to admit (cold)";
*discedere* "to depart"; *discernere* "to discern"; *vertere* "to turn"; *interclusus* "shut off" (as stint 5); *eventus* "outcome"
(as stint 5); *dictio* "diction" (§0; *ad contrariam dictionem* "toward the contrary diction"); *subaudire* "to understand" (as stint
7); *sequentia* "sequence"; *permutare* "to interchange" (as stint 8); *statuere* "to settle"; *explicare* "to unfold"; *cogitare;
perspicere* "to think; to examine" (as stint 10); *dubitatio; dubitare* "doubt; to doubt" (as stint 5); *ordinare* "to order" (as
stint 11); *conversim* "conversely" (as stint 11); *converso ordine* "in converse order" (as stint 11); *ordo verborum* "the order of
the words"; *sermonum ratio* "the account of the discourses" (§0 *sermo* "discourse").

**Differences between the two printings, 375D–382B (no action unless stated):** 376A w2 *non cesse est esse*, *Qui igitur* / ours
*necesse*, *Quid* = TEI; 376B w2 *consentiunt possibile esse* (no comma) / ours comma = TEI; 376D ours *possibile est esse. nec* and *quæ
dicit. necessarium* (round marks) / w2 commas = TEI; 377D lemma ours AND w2 *necessarium esse. possibile* / TEI comma (pending patch);
379A lemma ours *irrationabilem. ergo* / w2 comma = TEI; 379A lemma w2 *plurimum* / ours *plurimorum* = TEI; 379B ours *ambulare. id
est* / w2 comma = TEI; 379B w2 *non omue* / ours *omne* = TEI; 380A ours *contraria. sed* / w2 comma = TEI; 380A w2 *uec quæcunque* /
ours *nec* = TEI; 380C lemma ours *aget. ut* / w2 comma = TEI; 380C lemma w2 *dicetur* (600 dpi) / ours *dicitur* = TEI; 381 running
head ours *IN LIBRUM INTERPRETATIONE* / w2 *IN LIBRUM DE INTERPRETATIONE* (a running head, not text); 382A ours *esse. eique consen·it*
/ w2 *esse,eique consentit* / TEI no mark (pending patch). Worn sorts on ours only (TEI follows the sound reading): 379B *poss bilitas*,
379C *contr·ria*, 380A *potes·atem*, 381D *quidem·sit*. The two printings set every page of the range with different line breaks.

**Polarity read (0029–0030), every *non, nec, neque, nullus, nihil, nunquam, nisi, minime, neuter, nondum, nusquam* counted paragraph by
paragraph against the English (*not, no, never, neither, nor, nothing, none, cannot, nowhere*), the `[cj:]` text excluded: Latin and
English agree in 12 of 14 paragraphs;** the two differences are 0029 ⟦p9⟧ s3 (*ne haec quidem* "not even this", which the Latin count
does not match) and 0030 ⟦p3⟧ s13 (*nisi* "except", which the English count does not match). All carried. The modal formulas keep every
*non* in place (*non necesse est non esse* "it is not necessary not to be", never "it is possible to be"); 0029 lemma ⟦p2⟧ *neque … neque*
"neither … nor", *nondum erunt* "will not yet be", *non erit possibile utrumque* "both will not be possible" (never "neither will be");
⟦p3⟧ s5 *et potest esse, et potest non esse* "both it can be, and it can not be" (the possibility of failing, as stints 5–6); s6 *neutra
… nec … nec* "neither … not … nor"; s11 *quod si neque … nec … consequetur* "if neither … nor … will follow"; s13 *non est necesse non
ambulare* "it is not necessary not to walk"; ⟦p7⟧ s4, s11 *nihil evenit / contingit impossibile* "nothing impossible comes about /
happens"; ⟦p8⟧ lemma *Nam si non sequitur … non hanc esse contradictionem* "if it does not follow … that this is not the contradiction";
⟦p9⟧ s3 *ne haec quidem … convenire potest* "not even this can agree"; s5 *dici non potest fieri posse ut non sit, sed potius non posse
fieri ut non sit* (four carried); s9 *ut non sit, fieri non potest* "that it not be cannot come about"; ⟦p10⟧ lemma *non omne possibile*
"not every possible" (never "nothing possible"), *irrationabiles vero non omnes* "the irrational not all"; *non omnis potestas
oppositorum est* "not every power is of opposites"; 0030 ⟦p1⟧ s1 *non etiam aliud aliquid quod non sunt*; s3 *non moveri non potest* "not
to be moved, it cannot"; *non omne … non omne* "not everything … not everything"; s4 *non est enim reddere rationem* "there is no
rendering a reason"; *non potest non calere* "it cannot not be warm"; s8 *et non omnis* carried and marked `[cj:]`; s10 *non omnes non
posse contraria* (both); *non calefactibilis non est* (both); s12 *non potest non lucere* "it cannot not shine", *nunquam potest esse non
frigida* "can never be not cold"; s13 *non capit … nec illa* "does not admit … neither can those"; s16 *non omnem potestatem* "not every
power"; s20 *nulla oppositorum est illi potestas* "it has no power of opposites"; ⟦p2⟧ lemma *non impossibile est* "it is not
impossible"; *possibile non est verum … dicere* "it is not true to say possible"; ⟦p3⟧ s5 *non esse non possit … non potest esse non
calidus*; s13 *Nusquam … nisi* "nowhere … except"; *mutari moverique non possint* "cannot be changed and moved"; s14 *non permutatur,
neque movetur … ut non habere non possit*; s21 *nunquam possit non esse … nunquam esse non potest* (crux above); s22 *nullo modo
praedicatur* "is in no manner predicated"; s30 *non omnis significatio* "not every signification", *nulla ratione* "on no account";
s31 *non modo … sed etiam* "not only … but also"; ⟦p4⟧ lemma *quod non necessarium est … vel non esse*.

## Stint 13 (chunks 0031–0032)

Stint 13 (C11m, Opus, 2026-12-19): chunks **0031–0032** (cols 382B/C–386B, 1,794 Latin words) translated and collated word by word
at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p196** (381/382; the first digit of 381 and the
last of 382 damaged, as stint 12 recorded) collated below 382B (commentary *Principium, inquit …*, 382C–D, the lemma *Manifestum est
autem …* and *Patet, inquit …* to the foot: the item stint 12 owed); **p197** (383/384; running head *AN. MANL. SEV. BOETII*);
**p198** (385/386), collated down the right column to the end of the lemma *… Quare etiam fallaciae.* (386B). The rest of p198 (386B
*Hujus argumenti principium est …* to the foot of 386D) read for notes only and owed to 0033. **Second printing**
(`patrologiaecurs12unkngoog.pdf`, (col+5)/2 holds): corners read on w2 p193 (381/382), p194 (383/384), p195 (385/386); every TEI fault
and doubtful reading re-read there. 600 dpi on ours for p196 (382C) and p198 (385B, 385C, 386A). **Foot notes: checked zero on pp. 196
(below 382B), 197, 198** (every layer, foot of both columns; w2 pp. 193–195 also show none). No Greek, no figure, no table in the range.
The head *QUÆ MAGIS APTÆ ENUNTIATIONES CONTRARIÆ DICANTUR.* is printed at 383C, left column, in small capitals (both printings) = TEI.

**Apparatus fired in 0031–0032: 0 `[sic:]` · 0 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 1** (punctuation, E11), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **384D, 0032 ⟦p2⟧ s16, TEI fault (E11, punctuation):** TEI *nigrum esse monstravit Potest enim esse et rubrum* (no stop, one stamped
  sentence); our scan p197 sets *monstravit* at a line end with no mark (capital *Potest* on the next line), w2 p194 *monstravit.* The
  English carries the stop inside s16 ("he has not for that reason shown it to be black. For it can also be red."); pending patch; no
  marker (the class of 344A, 356B, 366C–D).
- **382B–C, 0031 ⟦p1⟧ s1–s2 *Principium, inquit, est fortasse harum propositionum consequentias inveniendi. Si quis primo in loco …*:**
  both printings put the full stop after *inveniendi*. *est* is taken as existential ("There is perhaps, he says, a principle of finding
  …"), the reading under which the stop stands; the *Si quis … ponat* clause of s2 then has no apodosis of its own (the sentence runs
  on through *naturaliter enim … nam si …* to *recte … sumemus*). Anacoluthon kept; crux only.
- **0031 ⟦p1⟧ s4 *velut in natura ipsa praecedentes subsequuntur*:** accusative *praecedentes* with *esse necessarium et non
  necessarium*: "follow after to be necessary and not necessary, as things preceding in nature itself". Word order of the modal terms
  as stint 10's convention (*esse necessarium* "to be necessary").
- **0031 ⟦p1⟧ s5:** the re-quoted lemma (382B) rendered as stint 12 rendered it (0030 ⟦p4⟧ s2: "And it behoves to consider the others
  as the consequents of these"), Boethius's *id est* gloss set inside it. s2 *quae harum propositionum consequentia sit* "what the
  consequence of these propositions is"; s1, s3 *consequentias inveniendi* "of finding the consequences" (§0 *consequentia*).
- **0031 ⟦p2⟧ lemma s2 *et quae actu sunt, potestate priora sunt*:** *potestate* is an ablative of comparison, as Boethius's gloss
  shows (⟦p3⟧ s3 *his quae sunt potestate priora sunt*): "the things also which are in act are prior to power".
- **383A, 0031 ⟦p3⟧ s5 *non eas quas in praedicamentis primas esse monstravit*:** Aristotle's book, rendered "in the *Categories*"
  (title italic, as stint 7's *in resolutoriis* "in the *Resolutories*"). §0 *praedicamentum* "category" is held for the term; the
  book's English title happens to be the same word.
- **0031 ⟦p3⟧ s4 *a potestate vero quae praeter actum solet esse, relinquitur*** "but it is left behind by the power which is wont to
  be without act" (*praeter* "without", stint 9).
- **0031 ⟦p3⟧ s8 *Ars vero ipsa actum cogitatione praecipit*** "art itself anticipates the act in thought" (*praecipere*, to take
  beforehand; not "to command").
- **0031 ⟦p3⟧ s9 *ut numerus infinitus quidem est, quod cum semper in infinitum possis augere, sed actu infinitus non est*:** both
  printings; the *cum* clause has no main clause before *sed*. Rendered as printed, "in that since thou canst always increase it into
  the infinite, but in act it is not infinite"; crux only. Pattern 17 "thou" (*possis, sumpseris, dicas*).
- **0032 head *QUAE MAGIS APTAE ENUNTIATIONES CONTRARIAE DICANTUR.*** "WHICH ENUNCIATIONS, AS MORE APT, ARE CALLED CONTRARY." (*aptae*
  kept as an adjective on *enuntiationes*).
- **0032 ⟦p1⟧ lemma s1 *ut quae dicit omnis, homo justus est*:** the comma after *omnis* is printed in both printings: kept ("as that
  which says every, man is just"). s2 *Quaenam harum contraria est.* an unmarked question, stop as printed. s3 holds two printed
  sentences across `[0383D]` (*sese habere. [0383D] Quod si …*): one stamp, as printed.
- **0032 ⟦p2⟧ s9 *considerandum est cui opinioni falsae opinio vera sit contraria*:** the paraphrase inverts the lemma's *quae opinio
  falsa opinioni verae contraria sit* (⟦p1⟧ s4) (both printings). It construes and asserts nothing false: rendered as printed ("to which
  false opinion the true opinion is contrary"); crux only.
- **0032 ⟦p2⟧ s6 *Quod autem dicit, quod si neque illic contrarii opinatio contraria est.*** a sentence with no main verb between
  stops, kept (Pattern 8): "But as to what he says, but if neither there is the opining of the contrary contrary." Likewise s17 *Et
  quidquid aliud in talium contrariorum medietate locatum est.* and s22's last member (*… et sint unae significatione.* before
  *Quaerendum est*), and 0032 ⟦p4⟧ s6.
- **0032 ⟦p2⟧ s12 *ei quae dicit esse, id quod est*:** the comma after *esse* (both printings) kept: "to that which says that it is,
  that which is".
- **0032 ⟦p2⟧ s14–s15 *alia vero sunt non habentia … illorum quae habent*:** no object printed: "others are not having … of those which
  have" (*medium* understood).
- **0032 ⟦p2⟧ s20 *Hoc est enim diem non esse, quod esse noctem.*** The *hoc esse A quod B* ruling, subject-first: "For that night is,
  is this: that day is not." The examples *diem (non) esse / noctem esse* are "that day is (not) / that night is" throughout s19–s24.
- **0032 ⟦p2⟧ s22 *idem valet / idem valeat*** "is worth the same / are worth the same" (*valere* "to be worth", stints 10–11; not
  stint 12's capacity sense *opposita valet*).
- **0032 ⟦p3⟧ lemma s3 *sed magis in eo quod contrarie* / re-quotation ⟦p4⟧ s9 *sed magis eo quod contrariae*:** the lemma prints the
  adverb, the re-quotation the feminine plural (and *contrariae sunt* for the lemma's *contraria*), in both printings. Two printed
  wordings, both rendered as printed: "but rather in that contrarily" / "but rather in that they are contrary".
- **0032 ⟦p3⟧ lemma s2 *eadem fortasse opinio est et vera*** "the same opinion perhaps is, and true" (word order kept: Boethius's gloss
  ⟦p4⟧ s7 argues what *eadem* goes with). ⟦p4⟧ s7 *vera namque verae … eadem sunt* "for true ones are the same as true ones" (feminine:
  opinions understood, not supplied); *ad id … quod post secutus est* "to that which he followed with afterwards" (the lemma's *et vera*).
- **0032 ⟦p4⟧ s10–s12 *contrariae suspicantur*:** nominative feminine plural (the opinions), "they suspect as contraries"; s10
  *diverso modo et contrariae* "in a diverse manner, and as contraries"; s12 *nunc bene, nunc vero male* "now well, but now badly",
  literal.
- **0032 ⟦p5⟧ lemma s3:** the parenthesis as printed, closing before lower-case *sed in quibus fallacia est*, which continues the
  sentence outside it (both printings): kept.
- **Glossary held:** *potestas* "power" throughout 0031 (no *potentia* in the range); *actus / actu* "act / in act"; *possibilitas*
  "possibility"; *sempiternus* "everlasting"; *principium* "principle", *initium* "beginning" (kept apart, 0031 ⟦p1⟧ s2); *opinio*
  "opinion" and *opinatio* "opining" kept apart (stint 9; the lemma's *opinatio vera boni* "true opining of the good"); *opinari* "to
  opine", *arbitrari* "to judge", *putare* "to think", *suspicari* "to suspect" (stint 6); *proponere* "to put forward" (*res proposita*
  "the thing put forward", *propositae enuntiationi* "the enunciation put forward"); *ponere* "to posit"; *habitus et privatio* "habit
  and privation" (as stint 7); *contrarie* "contrarily" (stint 4). *colligere, casus, praedicere, placitum, subalternus, liberum
  arbitrium, potentia* do not occur.
- **Anchors:** 0031 ⟦p1⟧ s2 "for if necessary [0382C] are those things" (Latin *si necessaria [0382C] sunt ea*); ⟦p3⟧ s3 "those things
  which [0383A] are everlasting"; s6 "divine [0383B] and everlasting"; s10 "a finite [0383C] numerousness"; 0032 ⟦p2⟧ s4 "every man to
  be unjust, [0384B] in utterances" (Latin *injustum [0384B] esse*); s11 "that [0384D] it is bad" (Latin *quoniam [0384D] malum est*);
  s25 "if it is one [0385B] according to which"; ⟦p4⟧ s7 "to that [0385D] which he followed with"; ⟦p5⟧ s3 "that what [0386B] is, is not"
  (Latin *quod [0386B] est*). Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *bonum / malum* "good / bad" (the lemma's *boni … mali*; *malus* "bad" as
stint 9's *malus dux*); *bene / male* "well / badly"; *injustus* "unjust" (as stint 7); *medium* "middle"; *medietas* "midst"; *carere*
"to lack"; *album / nigrum / rubrum* "white / black / red"; *dies / nox* "day / night"; *fallacia* "deceit" (*fallax* "deceitful", stint
4); *generatio* "generation" (as stint 12); *famulari* "to serve"; *suspicari* "to suspect"; *quaestio* "question" (*propositio
quaestionis* "the proposition of the question"), kept apart from *interrogatio* "question" only by context (both "question"; recorded);
*disputatio* "disputation"; *investigare* "to investigate"; *requirere* "to inquire"; *quaerere* "to ask"; *tractare* "to treat";
*definire / determinare* "to define / to determine" (§0); *patere; liquere* "to be open; to be clear"; *praecipere* "to anticipate";
*fabricari* "to be built"; *designare* "to designate" (§0); *efficere* "to effect"; *ars* "art"; *cogitatio* "thought"; *forma* "form";
*domus* "house"; *numerus; numerositas* "number; numerousness"; *augere* "to increase"; *concrescere* "to grow together"; *complecti*
"to embrace" (here active, of number; stints 9–10 "to combine" for the propositions); *finitus / infinitus* "finite / infinite" (§0);
*in infinitum* "into the infinite"; *primae substantiae* "the first substances"; *individuus* "individual" (as stint 2); *divinus*
"divine"; *sempiternus* "everlasting" (as stint 12); *initium* "beginning"; *speculari* "to consider" (as stint 10); *praecedere /
subsequi* "to precede / to follow after"; *relinquere* "to leave behind".

**Differences between the two printings, 382B–386B (no action unless stated):** 384D ours *monstravit* (no mark, line end) / w2
*monstravit.* (pending patch, above); 382C ours *quæ. harum* (a low round mark, 600 dpi) / w2 *quæ harum* = TEI; 383C lemma w2 *qua
sunt in voce*, *similiter esse habere*, *ea que dicta est* / ours *quæ*, *sese*, *quæ* = TEI; 384A w2 *De* | *quare hanc viam* (one word
after the line break) / ours *De qua re* = TEI; 384D w2 *meditate* / ours *medietate* = TEI; 385C w2 *tracta*, *falsem* / ours *tractat*,
*falsam* = TEI; 386A lemma ours *alia vero•* (a round mark, 600 dpi: point or worn comma, not decidable) / w2 *vero,* = TEI. Worn sorts on
ours only (TEI follows the sound reading): 382C and 383B *ex bis*, *de bis* (an *h* with a broken arch, 600 dpi; the class of stint 10's
368A *barum*, here the TEI already reads *his*), 383D lemma *similitrr*, 385D *c ntraria*, 386A lemma *a'ia*, *nnlla*, *n i i* (for
*non*). Specks, no mark: 385A *propositiones•*; 385B *affirma-*|*tio,* and 385C *boni,* and 386A *subjecto,* are commas at 600 dpi (= TEI).
The two printings set 383–386 with nearly the same line breaks (w2 p194 begins col. 384 one line earlier).

**Polarity read (0031–0032), every *non, nec, neque, nullus, nihil, nunquam, nisi, minime, nemo* counted paragraph by paragraph against
the English (*not, no, never, neither, nor, nothing, none, cannot, nowhere*): Latin and English agree in all 8 paragraphs** (0031: 5/5,
1/1, 9/9; 0032: 5/5, 24/24, 1/1, 6/6, 10/10). All carried. 0031 ⟦p1⟧ *et non necessarium* "and the not necessary" (never "the
unnecessary": the term is named); lemma ⟦p2⟧ *alia vero nunquam sunt actu* "others are never in act"; ⟦p3⟧ s4 *ut sol non potestate
movetur … potestatem non habet, quae non est quidem* "is moved not in power … does not have that power … which is not indeed"; s5
*nunquam vero potestate* "but never in power", *non eas quas* "not those which"; s9 *actu quidem nunquam sunt … actu infinitus non est*;
s11 *non tamen ut quilibet actu sit numerus infinitus* "yet not so that any number whatever be infinite in act" (never "no number").
0032 lemma ⟦p1⟧ s1 *Callias justus non est* "Callias is not just" (kept apart from *Callias injustus est* "Callias is unjust"); s3 *Quod
si neque illic … nec affirmatio … erit* "But if neither there … neither will the affirmation be"; s6 *quoniam bonum non est* "that it is
not good"; ⟦p2⟧ *nullus homo justus est* "no man is just" every time (never "not every"); s5 *non haec magis opponitur* "this one is not
more opposed"; s8 *contraria non est, non erit* "is not contrary, neither … will"; s15 *non necesse est* "it is not necessary"; s16 *non
est album, non idcirco … monstravit* "it is not white, he has not for that reason shown"; s18 *nihil differt* "it differs nothing"; s19
*diem non esse* "that day is not"; s21 *Nihil enim est inter* "there is nothing between"; ⟦p4⟧ s4 *utraeque verae esse non possunt* "cannot
both be true" (never "neither can be true"); s8 *contraria esse non poterunt* "will not be able to be contraries"; s9–s11 *sed non eo
quod … non tamen contraria … non eo quod* carried; s11 *verae simul esse non possunt* "cannot be true at once"; lemma ⟦p5⟧ *quoniam non
est bonum … quod non est, neque potest esse … nulla ponenda est, neque … neque … non esse quod est … quod non est … non esse quod est*
(ten carried, every *quod non est* "what is not" and *non esse* "is not" in place).

## Stint 14 (chunks 0033–0034)

Stint 14 (C11n, Opus, 2026-12-19; the LAST stint): chunks **0033–0034** (cols 386B/C–392D, 3,121 Latin words) translated and
collated word by word at the plate. **PDF pages read (our scan `pl064.pdf`, (col+11)/2), corners first:** **p198** (385/386)
collated below 386B (commentary *Hujus argumenti principium est …* to the foot of 386D: the item stint 13 owed); **p199** (387/388;
the last digit of 387 damaged, the sequence confirmed by p198, p200 and w2 p196; running head *AN. MANL. SEV. BOETII*); **p200**
(389/390); **p201** (391/392). **Second printing** (`patrologiaecurs12unkngoog.pdf`, (col+5)/2 holds): corners read on w2 p195
(385/386), p196 (387/388), p197 (389/390), p198 (391/392); every marker site, TEI fault and doubtful reading re-read there (p197 at 600
dpi). **Third copy** `pl64-w3` (first printing) p201 = 389/390 (corners read; (col+13)/2 holds) for 389A and 390D at 600 dpi. 600 dpi
on ours for p198 (386C) and p200 (389A, 390D). **Foot notes: checked zero on pp. 198 (below 386B), 199, 200, 201** (every layer, foot
of both columns; on p201 the space under the rule is blank but for specks). No Greek, no figure. Table: 390A–B (four rows, below).

**THE END OF THE WORK (p201).** *… secundae editionis series explicabit.* closes the right column at 392D about five-sixths of the way
down p201; the left column (391C–D) runs to the same depth; a **full-width double rule** crosses the page under both columns, and the
rest of p201 is blank. C14 (*editio secunda*) begins at the head of the NEXT page, p202 (393/394, running head *… EDITIO SECUNDA*),
under its own title block. Nothing of C14 stands on p201. (w2 p198 sets a short single centred rule instead: a setting difference.)

**Apparatus fired in 0033–0034: 0 `[sic:]` · 1 `[cj:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**
**TEI faults found: 3** (all E11 toward the second printing), filed in `data/briefs/7771-PENDING-TEI-PATCHES.md`.

- **389A "mulum" (owed since stint 1), 0033 ⟦p6⟧ s1 lemma — DECIDED: E11, no marker.** The FIRST printing prints italic *quoniam
  mulum est quod bonum est* (our scan p200 at 300 and 600 dpi: the second letter an open italic *u*, not the closed bowl of the italic
  *a* in the same line; the third copy w3 p201 at 600 dpi, a second photograph of the first printing, also *mulum*). The SECOND
  printing w2 p197 (600 dpi) prints *malum* cleanly. *mulum* ("mule") is a real word that does not construe with the argument (the
  lemma restates the opinion *quoniam malum est* named at 386B, 388D and 389A, and Boethius glosses it at 389B *malum esse quod bonum
  est*). Both printings are Migne; the English follows the one that construes, "that what is good is bad"; pending patch toward w2;
  no `[sic:]` (a printing difference accuses no one), no `[cj:]` (a printed reading exists). Same lemma: ours and w3 *necesse est fore
  idem ipsum opinari* = TEI, w2 *forte*; both construe, so E11 does not reach it: "it is necessary that the same man himself will
  opine" (*fore* future).
- **390C, 0034 ⟦p9⟧ s12 `[cj: *malum esse quod bonum non est*; read *malum non esse quod bonum non est*, "that what is not good is not
  bad"]`.** Both printings (ours p200, w2 p197 at 600 dpi) *sed nec illa poterit esse contraria huic, quae dicit malum esse quod bonum
  non est.* s8–s11 have just disposed of the opinion that the not-good is bad; this clause introduces the second candidate, and the
  reason given (s13, *Possunt enim quaedam non quidem esse bona, non esse tamen mala*), the conclusion (s14, *id quod est non bonum
  quoniam malum non est*) and the lemma glossed (390A, *At vero nec illa quae est, quoniam non malum*) all name the opinion that the
  not-good is NOT bad. A dropped negative, the author's own text settling it: literal + `[cj:]` (Wilson's ruling (2), tier brief).
- **390D, 0034 ⟦p9⟧ s16, TEI fault (E11):** TEI *sic opininio boni*; our scan p200 *opininio* (a non-word), = TEI; w2 p197 *opinio*.
  English "the opinion"; pending patch; no marker.
- **390D, 0034 ⟦p9⟧ s17, TEI fault (E11):** TEI *quoniam bonum* / *ni non est, opinionon boni quoniam bonum est;*; our scan p200 and
  w3 p201 (600 dpi) *bonum* | *ni non est, opiniouon boni* (a stray *ni* opening the line; a fused non-word); w2 p197 *bonum non est,
  opinio non boni quoniam bonum est;*. English follows w2: "the opinion of the not-good, that it is not good, the opinion of the
  not-good, that it is good;" (w2's two nominatives kept as printed; the sense is the dative of the next clause, *opinioni*, which no
  printing gives here). Pending patch; no marker.
- **0033 ⟦p1⟧ s13 *Ex oppositis vero generationes, quare etiam fallacia opinioni, inquit, de bono …*:** both printings run the
  re-quoted lemma (*Quare etiam fallaciae*, 386B, plural) into the next clause with the singular *fallacia* and no stop. Rendered as
  printed, "wherefore also deceit to the opinion, he says, of the good, …, that one alone is to be posited contrary"; crux only.
- **0033 ⟦p1⟧ s20–s22 *Prima … fallacia est non putare aliquid esse quod est. Secunda putare esse quod non est … Secunda malum esse
  arbitrari quod bonum est*:** two "second" deceits, both printings; as printed.
- **0033 ⟦p3⟧ s17 *secundum se veritatis peremptoria est ea, vero quae dicit*:** both printings (ours p199, w2 p196) put the comma
  after *ea* (sense *est, ea vero quae dicit*). Rendered by the sense ("is destructive of truth according to itself, but that which
  says"); the displaced comma recorded here, not reproduced (it would strand *vero*), as stint 5 at 332A and stint 11 at 370A.
- **0033 ⟦p3⟧ s10 *opinionem eam quae putat bonum esse, quod bonum est, secundum se esse*:** the comma after *esse* is printed (both);
  kept ("which thinks to be good, what is good, is according to itself").
- **0033 ⟦p3⟧ s1 *tali ratione*** "on such an account" (§0 *ratio* by sense); *proxime* "most nearly"; *propinquius* "more nearly";
  *mendacior* "more lying" (*mendax* "lying", stint 5); *fallacior* "more deceitful"; *peremptorius* "destructive" (*perimere* "to do
  away with"); *interimere* "to destroy"; *tollere* "to remove"; *intercipere* "to intercept".
- **0033 ⟦p6⟧ s2 / ⟦p7⟧ *implicita*** "involved" (as stint 9's *implicitus*).
- **0034 ⟦p1⟧ s4 *Si quis enim putet hominem hominem esse, vera esse, verum est*:** both printings (ours p200, w2 p197). *vera esse*
  has no construction (sense: the opinion is true, *vera est*). Rendered word for word, "that it is true, is true"; crux only.
- **0034 ⟦p2⟧ lemma s9 *ei quae est non bonum quoniam non bonum est, contraria ea quae est non bonum quoniam bonum est*:** both
  printings (w2 p197 at 600 dpi) print the nominative *non bonum* where the paired formula is *non boni* (s1–s3). Rendered as printed,
  "that which is, not-good, that it is not good"; crux only.
- **0034 ⟦p2⟧ lemma s3 *… quaenam est contraria.*** an unmarked question, stop as printed.
- **0034 ⟦p10⟧ lemma s3 *Nam ejus quae est boni quoniam bonum est, si universaliter sit bonum, eadem est ei quae opinatur, id quod
  bonum est quoniam bonum est*:** the genitive *ejus* has no construction with *eadem est ei*; rendered literally, crux only.
- **0034 ⟦p10⟧ s8, ⟦p11⟧ s10–s11 *nullum / nullus*; *non omne / non omnis*:** the neuter (of *bonum*) and the masculine (of *homo*)
  have one English word each unless kept apart: "none / no one", "not every / not every one"; s11 *Nullus illi … opponit* "No one … he
  opposes". 
- **0034 tables (390A–B, ⟦p4⟧–⟦p8⟧):** four rows set IN THE RIGHT COLUMN (not full width), one row per line, each with a stop (both printings); the band letter B in the gutter beside the fourth row, the TEI's empty ⟦p7⟧ `[0390B]`, mirrored. Rows
  rendered "True of the good that it is good." etc. (*Vera / Falsa* "True / False", the opinion understood, not supplied).
- **Examples, 0033–0034 (a convention for C14):** *opinio boni quoniam bonum est* "the opinion of the good, that it is good"; *non boni
  quoniam non bonum est* "of the not-good, that it is not good" (the subject term *non bonum* hyphenated as the infinite name, stint 7;
  the predicate *non bonum est* / *bonum non est* "is not good", a negation; Boethius treats the two orders as one, 390A–B); *quod non
  bonum est* in a *quod* clause "what is not good"; *omne bonum bonum est* "every good is good", *nullum bonum bonum est* "no good is
  good", *omne bonum malum est* "every good is bad"; *quidquid bonum est bonum non est* "whatever is good is not good". The *hoc esse A
  quod B* ruling governs *putat bonum esse quod bonum est* "thinks that what is good is good" throughout.
- **Glossary held:** *colligere* "to infer" (0034 ⟦p13⟧ s1 *illud quoque colligit, quod …* and s2 *per syllogismum colligit*: both
  draw a conclusion); *in praedicamentis* "in the *Categories*" (0034 ⟦p13⟧ s6, the book: stint 13's ruling); *contingere* modal "to be
  possible" in the lemma ⟦p12⟧ (*non contingit esse contrariam*, *contingit verum dicere*, *non contingit eidem inesse*) and in s6, s8
  repeating it; non-modal "to happen" at 0034 ⟦p2⟧ s7 (*Quare contingit simul esse veras*, as stint 11's lemma *contingit enim esse
  veras utrasque*), ⟦p11⟧ s8 (*quidquid contingit in anima*) and ⟦p13⟧ s1 (*ut … contingat*). *nota* "mark" (0034 ⟦p10⟧ s7, ⟦p11⟧ s8);
  *passiones animae* "the passions of the soul"; *convertitur* "it is converted"; *angulares* "angular"; *contrarie* "contrarily".
  *potestas, potentia, casus, praedicere, placitum, subalternus, liberum arbitrium* do not occur. *praedicari* "to be predicated".
- **Anchors:** 0033 ⟦p1⟧ s22 "to be bad [0387B] what is good"; ⟦p2⟧ s2 "but more [0387C] in each one"; ⟦p3⟧ s4 "truer [0387D] is";
  s7 "according to itself [0388A]," (Latin *secundum se [0388A] est*); s12 "the nature [0388B] of the good itself" (Latin *ipsius boni
  [0388B] naturam*); s16 "nearer [0388C] is"; ⟦p8⟧ "the true [0389C] one"; 0034 ⟦p9⟧ s7 "not [0390C] good"; s13 "neither bad [0390D]
  nor good"; ⟦p10⟧ s8 "contrary [0391B] indeed"; ⟦p11⟧ s9 "in utterances [0391D]"; s10 "every good is good [0392A]" (Latin *bonum
  [0392A] est*); ⟦p13⟧ s9 "true at once [0392D]" (Latin *simul [0392D] esse*). Order unchanged throughout.

**Terms §0 lacks (used here; propose for the glossary):** *confessus* "admitted" (*pro confesso*); *probatus* "proved"; *honestus*
"honourable"; *utilis / inutilis* "useful / useless"; *utilitas* "usefulness"; *expetendus* "to be sought"; *turpis; turpitudo* "base;
baseness"; *quantitas* "quantity" (as stint 7); *rejicere* "to reject"; *sumere* "to take up"; *fallacia* "deceit" (as stint 13);
*fallax* comparative *fallacior* "more deceitful"; *generatio* "generation" (as stints 12–13); *oriri* "to arise"; *dulcis; durus;
liquidus; calidus* "sweet; hard; liquid; hot"; *qualitas* "quality"; *accidentaliter* "accidentally"; *naturalius* "more naturally";
*proxime / propinquius / propior* "most nearly / more nearly / nearer"; *verior / verius* "truer"; *mendacior* "more lying";
*persubtilis* "very subtle"; *subnectere* "to subjoin"; *intercipere* "to intercept"; *interimere* "to destroy"; *auferre* "to take away"
(as stint 12); *tollere* "to remove"; *peremptorius* "destructive"; *consistere* "to consist" (*secundum se consistentis* "of a thing
consisting according to itself"); *distare* "to stand apart"; *cogitare* "to think" (as stint 12); *implicitus* "involved" (as stint 9);
*duplex / simplex* "twofold / simple"; *vestigare* "to track"; *proportio* "proportion"; *similitudo* "likeness" (§0); *disponere* "to
dispose" (as stint 10); *exsequi* "to set out" (as stint 10); *Aristotelicus* "Aristotelian"; *arbor; ramus; defringere; laedere* "tree;
branch; to break off; to harm"; *commemorare* "to recall"; *constitutus* "constituted"; *redire* "to return"; *universalitas*
"universality" (as stint 4); *edocere* "to teach"; *pati* "to suffer" (§0; *natura non patitur* "nature does not suffer"); *permittere*
"to permit"; *convertere* "to convert"; *suspicari* "to suspect" (as stint 13); *exprimere* "to express"; *brevitas expositionis* "the
brevity of the exposition"; *tractatus* "treatment"; *altior* "loftier"; *series* "series" (as stint 11); *explicare* "to unfold" (as
stint 12); *secunda editio* "the second edition" (§1.8).

**Differences between the printings and copies, 386B–392D (no action unless stated):** 389A lemma ours and w3 *mulum* / w2 *malum*
(pending patch, E11); 389A lemma ours and w3 *fore* = TEI / w2 *forte*; 389A ours *quam e· quæ dicit* (worn sort, 600 dpi) / w2 *ea* =
TEI; 390C ours *bonum non est Sunt* (no stop) / w2 *non est. Sunt* = TEI; 390D ours *opininio* = TEI / w2 *opinio* (pending patch);
390D ours and w3 *ni non est, opiniouon* / w2 *non est, opinio non* (pending patch); 386D ours *opinionem sumendæ* = TEI / w2 *opinionum
sumendæ*; 386C ours *Infinita erge* / w2 *Infinita orgo* (a worn sort in each, different letters) = TEI *ergo*; 387C ours *formata
est ·* (a worn colon) / w2 *formata est:* = TEI; 390C w2 *pona* / ours *bona* = TEI; 391A–B lemma w2 *contraria quidem negationi* /
ours *negatio* = TEI; p201 the double rule full width on ours, a short single rule on w2. Specks, no mark (= TEI): 386C *est, quod ait*
(a tail on the *t*, 600 dpi), 388C a dot before the lemma *Falsus*. Worn sorts on ours only (TEI follows the sound reading): 387A
*oppo ita*, 387C *a·tem*, *s·ilicet*, 388A *no est*, 388B *n n esse*, *acc dentaliter*, 390B *fals·r*, 391C *b·num*. The two printings
set 386–392 with nearly the same line breaks.

**Polarity read (0033–0034), every *non, nec, neque, nullus, nihil, nunquam, nisi, minime, nusquam, ne, nequeunt* counted paragraph by
paragraph against the English (*not, no, never, neither, nor, nothing, none, cannot, nowhere, except*), the `[cj:]` text excluded:
Latin and English agree in all 8 paragraphs of 0033 and in 12 of 13 of 0034** (0033: 46/46, 3/3, 17/17, 0/0, 3/3, 1/1, 5/5, 3/3); the
one difference is 0034 ⟦p9⟧ s17, where the plate's fused *opinionon* hides the *non* that the English (following w2 *opinio non*)
carries. All carried. 0033 ⟦p1⟧ s1 *non possint esse contraria* "cannot be contraries"; s5 *multa non esse, quae sunt* "many things
not to be … which are"; *honestum non est … utile non est … expetendum non est*; s8 *nec ea … nec ea … non esse* "neither those … nor
those … not to be"; s9 *nulla ponenda est, neque … neque … non esse … non est … non est*; s11 *ad nullam … opinionem* "for no opinion";
s15–s16 *non fit … nec … nec … sed ex non albo … neque … nec … nec … nisi … non dulci*; s20 *non putare* "not to think"; s26 *non illud
quod est malum esse* "not that which is, to be bad"; ⟦p3⟧ s1–s18 every *non malum / non esse malum / non esse bonum* in place
(*aufert non malum* "takes away not-bad"); ⟦p5⟧ s7 *nullum bonum bonum est* "no good is good"; ⟦p7⟧ s2 *aliter non potest, nisi …
non esse bonum* "it cannot … otherwise, except … not good"; ⟦p8⟧ lemma *aut nusquam, quibus vero non est contrarium … non putat*.
0034 ⟦p1⟧ s2 *ne hic quidem* "not even here"; s3 *contrarium non habent*; s5 *nullus dixerit* "no one would say", *non esse hominem*;
s6 *non contrarii affirmationis, sed negationis*; ⟦p2⟧ lemma *Non enim ea … nunquam autem vera verae … nec illa … non malum* (all);
⟦p9⟧ s8 *sed non est contraria*; s11 *contrariae non sunt*; s12 *nequeunt … nunquam … nec illa* (and the `[cj:]`); s13 *non … bona,
non … mala, … nullius utilitatis … nihil laedat, neque malum neque bonum* (six); s15 *nec hae*; ⟦p10⟧ lemma *nihil interest, nec si*
"it matters nothing, not even if"; *nihil horum* "nothing of those"; *non omne, aut non omnis* "not every, or not every one"; ⟦p11⟧
*nihil differt* ×3 "differs nothing"; *non universaliter*; *nullum bonum bonum esse* "no good to be good"; *bonum non est* ×2; ⟦p12⟧
lemma *non contingit … nec … nec … non contingit*; ⟦p13⟧ s1 *nec … nec … non solum … neque enim* "neither … nor … not only … for
neither"; s4 *inesse non possunt … non patitur … inesse non possunt*; s5 *nulla naturae ratione* "by no reason of nature"; s6 *nec fieri
potest … non contineantur* "nor can it come about … are not contained"; *aliquid bonum non esse* "that something is not good"; s7
*bona non sint … bona … non est*; s8 *non contingit*; s9 *inesse non possunt … esse non possunt … nec … possunt*; s10 *Non igitur fieri
potest* "It cannot therefore come about".

## Stint 14: whole-work verify fixes

`node scripts/verify-english.mjs 7771` run over all 35 chunks after 0033–0034 were written: **`verify OK: 35 chunks, columns/notes/
sections aligned, no duplicate paragraphs`**, no warnings printed. The pre-stint run failed only on the two missing chunks (0033, 0034).
**No fix to any earlier chunk was needed; none was made.**

## Blind read (R-A/R-B/R-C) and fixes, 2026-12-19

Reports: `data/briefs/7771-BLIND-READ-{A,B,C}.md` (chunks 0000–0011 / 0012–0023 / 0024–0034). **Our-defect negation sites: 0
across all three readers.** Orchestrator rulings applied by the fixer; every ⟦p⟧/⟦s⟧ stamp, anchor and marker kept.
**Apparatus added: 1 `[cj:]` (325B); no `[sic:]`/`[var:]`.**

**Fixed (English edited):**
- **A#1, 323A, 0010 ⟦p7⟧ s7 *ut dicatur, omne animal esse hominem*.** The acc.+inf. construes either way; the argument (the universal
  *animal* predicated universally, s4 *omnis homo omne animal est*) needs *hominem* as subject. A construal, not an emendation: no
  `[cj:]`. Now "so that it be said that man is every animal".
- **A#3, 308A, 0005 ⟦p8⟧ s3 *quod neque oratio est*.** *quod* "that", not causal. Now "will be shown a little later, and that it is
  not a speech either."
- **A#4, 301A, 0002 ⟦p5⟧ s7.** Pattern 8: the plate's comma restored after *falsitatemque*, so *praeter …* stays in the *si*-clause.
  Now "And if he enunciates nothing apart from truth and falsity, the hearer understands …".
- **B#1, 346D, 0018 ⟦p10⟧ s6 *semper angulares simul veras esse contingit*.** Modal *contingere* (§0; as 0019 ⟦p1⟧ s2). Now "it is
  always possible for the angulars to be true at once."
- **A#5, 325D, 0011 ⟦p8⟧ s6 *non tamen ex necessitate idem utraque significat*.** Scope made unambiguous. Now "yet not by necessity do
  both signify the same."
- **C#4, 361B, 0024 ⟦p5⟧ s5.** The acc.+inf. hangs on s4 *verius dicitur quoniam*; supplied "[it is said more truly] that not always
  is any of those …".
- **C#8, 382A, 0030 ⟦p3⟧ s30.** Reordered so "follows" runs possible ← necessary: "namely, that proposition which says possible to be
  follows the proposition which says necessary to be".

**`[cj:]` (plate-read, both printings):**
- **A#2, 325B, 0011 ⟦p6⟧ s2 `[cj: *hominem esse foedum*; read *hominem non esse pulchrum*, "a man is not beautiful"]`.** Our scan p166
  (corners 325/326) and second printing p166 (corners 325/326), 300 dpi, both print *verum est dicere hominem esse pulchrum et
  hominem esse foedum, uno eodemque tempore*. The premise *qui autem foedus est, pulcher non est* exists only to convert *foedus*
  into *non pulcher*; the parallel s1 concludes *est homo albus, et non est homo albus*, and the lemma ⟦p5⟧ has *et quoniam est homo
  pulcher, et non est homo pulcher*. As printed the conclusion restates the premise. Literal + `[cj:]` (tier ruling: printed
  reversals). May be Boethius's own looseness; the marker records the reading the argument needs, not a plate fault.

**Crux only (no edit):**
- **C#3, 361B, 0024 ⟦p5⟧ s4 *Quando autem hujusmodi oppositioni ei quod praedicatur, non jungitur*.** Printed dative *oppositioni*
  leaves the clause without a subject; a literal "when to an opposition of this sort, to that which is predicated, [it] is not
  joined" names nothing that is joined. English keeps the sense (nominative *oppositio*: "when an opposition of this sort is not
  joined to that which is predicated"); recorded here. Not plate-read.
- **A#8, 326A, 0011 ⟦p8⟧ s11 *potest quidam esse non albus … neque tamen omnes esse non albi*.** Left unhyphenated. *esse non albus*
  here is the truth-maker of the negation *homo albus non est*, and *neque omnes esse non albi* stands for the universal negation
  *nullus homo albus est*: plain predicate negation, not the infinite name of stint 7's *est non albus homo*. Hyphenating would import
  the infinite-name doctrine into an argument about negations.

**Left (blind-read concurrence with existing entries; no edit):**
- **B#2, 346D, 0018 ⟦p12⟧ square cell *non sit verae*:** concurs with the stint 7 crux (both printings *sit*); kept literal.
- **B#3, 353D, 0021 ⟦p1⟧ s11 *non est albus homo*:** concurs with the stint 8 crux; crux kept, the s12 `[cj:]` not extended.
- **B#4, 333B, 0014 ⟦p1⟧ s19 *aut* (for *autem*):** concurs with the logged crux; literal.
- **B#5, 340D, 0016 ⟦p4⟧ s8 *tantum* (for *tamen*):** concurs with the logged crux; literal.
- **B#6, 331A / 334D "can not" for *potest non*:** the logged choice stands.
- **C#1, 362A, 0024 ⟦p7⟧ s7 *quod est, opinabile est*:** concurs with the logged punctuation crux.
- **C#2, 361B–C *praedicamentum* "category":** glossary held.
- **C#5, 370A, 0027 ⟦p26⟧ s7:** concurs with the logged repunctuation crux.
- **C#6, 370D, 0027 ⟦p28⟧ s8 *impossibilia*:** concurs with the logged crux.
- **C#7, 380C/381A *similiter* / *simpliciter*:** concurs with the logged crux; both literal.
- **A#6, 311C, 0006 ⟦p5⟧ s10:** concurs with the stint 3 crux.
- **A#7, 327A, 0011 ⟦p14⟧ s4 *quod ait aliquis*:** concurs with the stint 5 crux.
