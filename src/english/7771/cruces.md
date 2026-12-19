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
| *potestas; actus* | potency; act | 306C | *actu* "in act" |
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
