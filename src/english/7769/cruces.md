# *In Categorias Aristotelis* (text 7769, work 2776; PL 64.159A–294C), cruces

Boethius's commentary on the *Categories* in four books. The lemmata are Boethius's own Latin Aristotle. Migne prints it between 7777
(*In Porphyrium commentaria*, which ends p82 at 157/158) and 7771 (*In librum De interpretatione editio prima*, which begins on p150
below 7769's last lines).

**Stint 1 (C13a, Opus, 2026-12-20).** Stint 1 did the following:
- read the corners of all 68 pages (pp. 83–150) in our copy, and the corners in w2 and w3;
- viewed every page whole for paragraphs, foot notes, figures and Greek;
- inventoried 5 figures and traced them;
- wrote 6 TEI patches (`data/tei-patches/7769.json`);
- chunked once: 45 chunks, 58,309 words, 545 column marks;
- stamped sentences once: 257 paragraphs, 2,505 sentences;
- restored `coverage.json` from the backup (verified with cmp);
- translated chunks **0000–0001** (159A–167A, 3,248 Latin words), collated word by word at the plate before chunking.

Later stints append below under their own headings and KEEP §0–§2.

**Apparatus fired in 0000–0001: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (164A) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]`.**

## Titles, bounds, layout (reported, NOT changed)

- **Page maps.** Calibrated at the corners of every page, in all three copies:
  - **Ours** (`raw/scans/pl064/pl064.pdf`, first printing): **PDF page = (col + 7)/2**, p83 = 159/160 to p150 = 293/294. No break.
  - **w2** (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, second printing): **(col + 9)/2** for p84–p112 (159/160–215/216).
    **Cols 217/218 are ABSENT from w2.** Then **(col + 7)/2** for p113–p150 (219/220–293/294). w2's line breaks largely match ours.
  - **w3** (`raw/scans/pl064-w3/pl64-w3.pdf`, first printing): **(col + 13)/2**, p86 = 159/160 to p153 = 293/294. No break.
  - ⚠ **Any reading in cols 217/218 has no w2 witness. Use w3.**
- **Where it begins.** p83 opens with a full-width title block, *AN. MANL. SEV. BOETII / IN CATEGORIAS ARISTOTELIS / LIBRI QUATUOR. /
  LIBER PRIMUS.*, and then 159A *Expeditis his…*. The TEI carries only *LIBER PRIMUS.*; the title block is not added, as precedent.
  There is no prooemium or dedication: the preface is the running text of 159A–163C.
- **Where it ends.** p150: 293 (*DE MODIS HABERE*) into the right column, and 294C *…quod sub se aliquas partes speciesque contineat.*
  Below it are a double rule and 7771's title block. p150's running head is already *IN LIBRUM DE INTERPRETATIONE EDITIO PRIMA.*
- **Anchor order.** 545 column marks. There are two descents, both at full-width book heads, and both are plate order, not a fault (no
  patch): 0202A→0201 (*LIBER SECUNDUS*, p104) and 0264A→0263 (*LIBER QUARTUS*, p135). *LIBER TERTIUS* stands at the top of p123
  (col 239) with no descent; *DE QUALITATE* heads col 240.
- **Heads (TEI = plate).** LIBER PRIMUS; DE AEQUIVOCIS; DE UNIVOCIS; DE DENOMINATIVIS; DE SUBSTANTIA; LIBER SECUNDUS; DE QUANTITATE;
  LIBER TERTIUS; DE QUALITATE; DE FACERE ET PATI; DE SITU ET POSITIONE; DE UBI ET QUANDO; DE HABERE; LIBER QUARTUS; DE OPPOSITIS; DE
  MODIS PRIORIS; DE MODIS SIMUL; DE SPECIEBUS MOTUS; DE MODIS HABERE.
  - There is no *DE AD ALIQUID* head. The relatives are treated inside book 2 under *DE QUANTITATE*'s run, and the TEI agrees with the
    plate.
  - ⚑ Corrected by stint 8 (P26) and recorded at the fold: there IS a *DE RELATIVIS.* head at 216D on the plate (centred, small
    capitals, roman, as the other section heads; ours p111, w3 p114, w2 p112). The TEI carries it as an italic paragraph and the chunks
    keep that form (0019 ⟦p2⟧ ⟦s1⟧); see "Fold (post-stint)" for why it was not converted.
- **Paragraphs.** The TEI has 250 `<p>`. The chunker has 257 paragraphs, because the figure blocks are counted. Indents detected on the
  plate total 228, and the per-page comparison agrees within ±1.
  - Every mismatch was checked by eye (p87, 96, 118, 128, 147). Each time the plate has the TEI's break: italic lemmata and commentary
    are both indented.
  - TEI paragraphs = plate paragraphs. No paragraph patches.
- **Lemmata.** Boethius's Latin Aristotle is set as italic paragraphs of its own (our Latin `*…*`, stamps inside). The English keeps
  them italic, as whole paragraphs. Re-quotations inside the commentary are roman as printed and stay roman and unquoted.
- **Foot notes: a checked zero, all layers.** No numbered, asterisk or letter note on any of the 68 pages. Every foot was viewed in
  foot-strip montages and full-page thumbnails.
  - `data/plate-notes/7769.tsv` is written header-only. That records the checked zero, so that `chunk-work` would not print the
    owed-spot-check line on a re-chunk.
  - **The coverage entry is the orchestrator's to write** (proposed: `"full"`). `chunk-work` did write coverage; it was restored from
    the backup and verified with cmp.
  - Signatures: PATROL. LXIV. 6 (p88), 7 (p104), 8 (p120), 9 (p136).
- **TEI `<note>` at 278D.** It wraps Boethius's own parenthesis *(ubi autem complexio non est … aut falsitas reperitur)*, which the
  plate (p142, right column) prints inline as running text. The tags were removed by a patch (§2) and the words are unchanged. 0 notes
  remain in the chunks.
- **Figures: five**, in `data/plate-figures/7769.tsv`, traced to `data/plate-figures/7769/f01–f05.svg`. Each anchor was checked
  unique. Woodcut long s is given as s.
  - **f01**: p91, 175B–176B, the woodcut square: *Substantia / Accidens / Vniuersale / Particulare / Asystaton*, *in subiecto / de
    subiecto*. Chunk 0003. The top band is smudged "Asystatan" on ours; w2 p92 reads *Asystaton*. The caption gives *Asystaton*.
  - **f02**: p119, 231A, a numbered square (*iiij a c iiij / xvi / iiij b iiij*). It stands mid-sentence at the top of col 231; the
    injector puts it after the paragraph ending 231B *…ulla notitia.* (chunk 0023).
  - **f03**: p119, 231A, a rectangle (*d viij c iiij / xvi xvi / iiij f viij e*). It is placed with f02 (chunk 0023).
  - **f04**: p140, 273B, the triangle of numbers *1 1 1 / 2 2 / 3* (chunk 0037).
  - **f05**: p149, 291C, the gnomon: *Gn* (= gnomon) / *Quadra*(tum) / an inverted word / *o m o*. The inverted word is unread on ours;
    w2 prints *aun*. The caption carries "aun [?]". Chunk 0043.
  - **For the stints that translate 0003, 0023, 0037, 0043:** the English carries `[fig: fNN | …]` at the same point, with letters and
    numerals unchanged and Latin words translated (e.g. "Substance (Substantia)", keep *Asystaton*, "not in a subject"…).
- **Greek** (13 TEI `<foreign>`). Every word was read at the plate (300–600 dpi), with accents read on w2:
  - **162A**: the first printing (ours and w3, 600 dpi) has lower-case **καθόλους Λόγους**; w2 and the TEI have *Καθόλους*. **Patched**
    toward the first printing.
  - 204A–B λόγος / λόγον ×6 (w2 accents acute; ours blotted), 212B σχέσεις, 252C and 262A Μετὰ τὰ φυσικὰ, and 259D ἐπιχείρημα agree.
  - **262A** Περὶ γενέσεος καὶ φθορᾶς: the first printing (ours and w3, filled) has γενέσεος; w2 has γενέσεως. A press variant: crux
    only, the TEI kept, no patch.
  - 272A Περὶ ἑρμενείας: printed so in all copies (Migne's spelling), kept.
  - The English keeps the Greek exactly as the Latin uses it.
- **Inline brackets.** Migne's round parentheses, such as 161D *(quanquam enim … partes)* and 166C *(ut dictum est)*, are kept as
  printed.

## §0. GLOSSARY (whole work; binding on every stint)

These renderings are inherited. C6 7789 and C10 7777 (the Porphyry commentaries) and C11 7771 (*De int.* ed. min.) are the closest
kin; 7784, 7772, 7781, 7773, 7788, 7787, 7774, 7775 and 7778 were read too. Departures are stated with the reason. The "first" column
is the first column where the term occurs in our Latin.

Ruled tier-wide and binding:
- *ad aliquid* "towards something";
- *colligere* "to infer" where it concludes;
- *subalternus* "subaltern";
- *intelligentia* "intelligence" / *intellectus* "understanding";
- *consecutio* "sequel" / *consequentia* "consequence";
- *hoc esse A quod B* = "what is B is A".

| Latin | English | first | note |
|---|---|---|---|
| ***praedicamentum*** | **predicament** | 159A | **Departure from 7771/7772/7773 ("category"); follows 7789/7777 and 7784's *Predicaments*.** This work sets *praedicamenta* and *categoriae* side by side (160A *de eisdem categoriis … quid praedicamentorum velit intentio*), and 162D argues the book's TITLE should be *de decem Praedicamentis*. One English word would erase both. |
| *categoria*; *Categoriae* (the book) | category; the *Categories* | 160A | *Categorias* in the title; 0000 s18 *categoriis* "categories" |
| *praedicare; praedicari; praedicatio* | to predicate; to be predicated; predication | 164A | *praedicationis vocabulum* "word of predication" (166C) |
| *aequivocus, -a; aequivocatio; aequivoce* | equivocal (*aequivoca* substantive "equivocals"); equivocation; equivocally | 163B | 166D *aequivocatio vero vocabulum* "equivocation is the word's" |
| *univocus, -a; univoce* | univocal ("univocals"); univocally | 163B | |
| *denominativus, -a* | denominative ("denominatives") | 163B | |
| *diversivocus; multivocus* | diversivocal; multivocal | 164A | Boethius's quartet, kept Latin-shaped |
| *substantia* | substance | 159C | *prima / secunda substantia* "first / second substance" (182B ff.); *substantialis* "substantial" |
| *accidens* | accident | 169A | *secundum accidens* "according to accident" |
| *in subjecto / de subjecto* | in a subject / of a subject | 169B | as 7771 f01; *subjectus* "subject" (*subjecta res* "a subject thing") |
| *genus; species; differentia; proprium* | genus; species; difference; property | 166A | plurals genera, species, differences, properties |
| *generalissimum; specialissimum* | most general; most special | 166A / 244D | |
| *individuum* | individual | 159D | |
| *quantitas; continua / discreta* | quantity; continuous / discrete | 169C / 201C | *quantum* "how much"; 164A *discreta sunt* "are distinct" (not the category sense) |
| ***ad aliquid*; *relativus*; *relatio*** | **towards something**; relative; relation | 169C / 211A | Tier ruling. **The category name**: *ad aliquid* is rendered "towards something" every time, including where the category is named (*ea quae ad aliquid* "those which are towards something"; *in ad aliquid* "in towards something"). *relativa* "relatives", kept apart from it. |
| *qualitas; quale* | quality; of what quality | 160D | |
| *habitus; dispositio* | habit; disposition | 218B / 175A | 7784 *habitus*; *habitus et privatio* "habit and privation" |
| *naturalis potentia / impotentia* | natural potency / impotency | 249C / 244B | *potentia* "potency" (orchestrator ruling 2026-12-19, 7771 §0); *potestas* "power" |
| *passio; passibilis (qualitas)* | passion; passible (quality) | 199D / 245D | **Departure from 7772/7778 "affection":** this work has ***affectio*** too (46×, 216A), so ***affectio* = "affection"**, *passio* = "passion" (7771) |
| *figura; forma* | figure; form | 159B | the 159B–163A figures of words (name and verb) are *figurae* as well, so the same English |
| *facere; pati* | to do; to suffer | 159D | **Departure from 7789 ("being affected")**: *pati* stays visibly kin to *passio* "passion" (7771 *pati* "to suffer"). Heads: *DE FACERE ET PATI* "ON DOING AND SUFFERING" |
| *situs; positio; jacere* | situation; position / positing; to lie | 169D | *positio* "positing" where names are posited (159B, 7771), "position" for the category (*DE SITU ET POSITIONE* "ON SITUATION AND POSITION") |
| *ubi; quando* | where; when | 161C / 169C | the category as substantive: "the where", "the when" |
| *habere* | to have; having | 164C | *DE HABERE* "ON HAVING"; *DE MODIS HABERE* "ON THE MODES OF HAVING" |
| *opposita; oppositio* | opposites; opposition | 200C | |
| *contrarius; contrarietas* | contrary; contrariety | 163A | |
| *privatio* | privation | 211D | |
| *affirmatio; negatio* | affirmation; negation | 162B / 180B | |
| *prius; simul* | prior; together (*simul esse* "to be together") | 159A / 192B | *DE MODIS PRIORIS* "ON THE MODES OF THE PRIOR"; *DE MODIS SIMUL* "ON THE MODES OF TOGETHER" |
| *motus* | motion | 160B | 160B *simplices … motus* "simple motions" (of beginners' minds), same word |
| *generatio; corruptio; augmentum; diminutio; alteratio; secundum locum mutatio* | generation; corruption; increase; diminution; alteration; change according to place | 270A ff. | *mutatio* "change"; *permutatio* "change" / "to be changed" (159D *permutari*) |
| *quies* | rest | 250C | |
| *significare; significatio; significativus* | to signify; signification; significative | 159C | *in eo quod significantes sunt* "in that they are signifying" |
| *vox* | utterance | 160B | 7784/7771 |
| *vocabulum* | word | 159A | |
| *nomen* | name | 159B | also the part of speech ("name" and "verb", 159B) |
| *verbum* | verb | 159B | |
| *sermo* | discourse | 161B | 7771 (not 7789 "utterance", which is *vox*) |
| *oratio* | speech | 161D | |
| *res* | thing | 159B | |
| *intellectus* | understanding | 159B | |
| *ratio* | account (the defining account, *ratio substantiae* "account of substance"); reason elsewhere | 159A | 166A *Ratio quoque multimodo dicitur*: the Latin word is cited and its senses are rendered by sense ("reason of the soul", "reckoning of computing", "reason of nature", "account") |
| *diffinitio / definitio; diffinire* | definition; to define | 161B | both spellings, one English |
| *descriptio* | description | 166A | |
| *proprietas* | property | 159B | **162A *proprietatis … calculum*** "the vote of propriety": see Stint 1 |
| *translatio; transferre* | transference; to transfer | 166D | the metaphor sense (*pes navis*); "transference", not "translation" or "metaphor" |
| *complexio* | complexion | 162B | *secundum nullam complexionem* "according to no complexion" |
| *convertere* | to convert | 165A | of definitions and predications |
| *consequentia* | consequence | 176B | ruled |
| *colligere* | to infer (concluding) / to gather (literal) | 169C | ruled |
| *casus / consilium* | chance / counsel | 166B | of equivocals |
| *proportio; similitudo* | proportion; likeness | 166B | |
| *scientia; scibile* | knowledge; knowable | 160B / 218A | |
| *sensus; sensibile* | sense; sensible | 172C / 167C | |
| *disciplina* | discipline | 160B | |
| *placitum* | see the running list | 198D | |

**Persons and books.** Names take their established English: *Archites* Archytas, *Jamblicus* Iamblichus, *Themistius*, *Porphyrius*
Porphyry, *Pyrrhus*, *Achilles*, *Priamus* Priam, *Alexander Magnus* Alexander the Great, *Pythagoricus* Pythagorean, *Tarentinus*
Tarentine, *Epirotes* the Epirote. Book titles are in italic: *Topics*, *Physics*, the first *Resolutories* (7789), *Perihermenias*
(kept as printed), *On things* / *On the genera of things* / *On the ten Predicaments* (162B–D).

**placitum sites** (running list; render "at / according to pleasure" unless the sense is otherwise, and say so):
- **198D** (chunk 0012 ⟦p2⟧ s9): *si quis recipiat placitum et orationem susceptibilia esse contrariorum*. This is the only site in the
  work (`placit`, whole Latin).
  - Here *placitum* stands beside *oratio* as a thing receptive of contraries. The previous sentence ends *opinione*, so the sense is
    probably "opinion / tenet" (Aristotle's δόξα), not "pleasure".
  - **The stint that translates 0012 decides, and states the reason.** Stint 1 leans "what is held (*placitum*)".
  - **DECIDED (stint 6): "the tenet"**, by sense, not "pleasure". Reason, in brief: the lemma pairs speech with *opinio* every other time
    (s4 *orationem et opinionem*, s8 *Oratio autem et opinio*), so *placitum* here is the second of the same two things, what is held; "if
    anyone should admit that pleasure and speech are susceptible of contraries" says nothing. "Tenet" (what one holds) is used, not
    "opinion", so that the reader can see a different Latin word from *opinio* "opinion" three sentences earlier. Read at the plate in
    both printings (ours p102, w2 p103): *placitum*. Not a legal sense. Full entry under Stint 6.

## §1. CONVENTIONS

1. **Base text = the first printing** (pl064, w3). Where it is a non-word, E11: follow the construing printing (w2) and patch the TEI
   toward it, with no marker. A printing difference gets no `[sic:]`/`[var:]`.
2. **Lemmata**: italic whole paragraphs; Boethius's Latin translated as Latin (no English Aristotle, no correction toward the Greek).
3. **Cited single words** go in quotation marks ("man", "animal", "only", "common"). Whole example propositions stay unquoted
   (*what is man, a rational mortal animal, it is true*).
   - Where a cited Latin form IS the point (*complector te / complector a te*, 164B; *Ratio*, 166A), the Latin is kept in italic or
     quotes with the English beside it.
   - 164A *gladius, ensis*: two names for one thing, rendered "sword", "brand" so that the multivocal point survives.
4. **Second person singular = "thou"** (165A *si dicas* "if thou say").
5. **Doubled negatives stay literal**, with `[cj:]` where the English flips the sense. Migne's brackets are kept. Line-break word
   divisions are joined.
6. **Book heads**: "BOOK ONE." … "BOOK FOUR."; the section heads are translated ("ON EQUIVOCALS.", "ON UNIVOCALS.", "ON
   DENOMINATIVES.", "ON SUBSTANCE.", "ON QUANTITY.", "ON QUALITY.", "ON DOING AND SUFFERING.", "ON SITUATION AND POSITION.", "ON WHERE
   AND WHEN.", "ON HAVING.", "ON OPPOSITES.", "ON THE MODES OF THE PRIOR.", "ON THE MODES OF TOGETHER.", "ON THE SPECIES OF MOTION.",
   "ON THE MODES OF HAVING.").
7. **Pattern 18** `[cj: *printed*; read *x*, "gloss"]` is used where a printed real word makes the English mislead. `[sic:]` is used
   only for a non-word that is Migne's own (it does not arise where a construing printing exists: E11).

## §2. TEI PATCHES

**Written before chunking** (`data/tei-patches/7769.json`, 6 patches, all applied; "applied 6 TEI patch(es)" at chunking):
1. **159D** `eduum` → `equum`. The first printing has a broken q, *eouum* (ours p83 at 600 dpi; w3 p86); w2 p84 has *equum*. E11.
2. **162A** `Καθόλους Λόγους` → `καθόλους Λόγους`. The first printing (ours p84, w3 p87, 600 dpi) has lower case; w2 has a capital.
   Patched toward the base text.
3. **166C** `salutaris\ne ca est` → `salutaris\nesca est`. The first printing has *saluta-|ris e ca est* (ours p86, w3 p89); w2 p87 has
   *esca*. E11.
4. **166D** `proprietatis est\nQuare` → `proprietatis est.\nQuare`. There is no point in the first printing (ours p86, w3 p89); w2
   has one. E11 (punctuation, as C12 1157B).
5–6. **278D** the `<note>` tags around Boethius's inline parenthesis were removed. The plate (ours p142, right column) prints it as
   running text.

**PENDING** (found after chunking; fold after the stints): none from stint 1.

From stint 2 (chunks 0002–0003; the English already renders the plate at each):
- **P1. 168D** (0002 ⟦p5⟧ ⟦s1⟧, lemma) `Aeorum quae dicuntur` → `Eorum quae dicuntur`. The first printing prints *Æorum* (ours p87, w3 p90), a
  non-word; w2 p88 has *Eorum*. E11.
- **P2. 170B** (0003 ⟦s11⟧) `fit universalia substantia` → `fit universalis substantia`. All three copies print *universalis* (ours p88,
  w3 p91, w2 p89). A digitization fault, plate read.
- **P3. 170C** (0003 ⟦s17⟧) `Aristote is scientia` → `Aristotelis scientia`. The first printing has a broken l, *Aristote is* (ours p88,
  w3 p91); w2 p89 has *Aristotelis*. E11.
- **P4. 170D** (0003 ⟦s26⟧) `in subjecto est ut color` → `in subjecto est, ut color`. The first printing has a low mark (point or worn
  comma, 600 dpi), w2 p89 a comma; the TEI has none. Punctuation, E11 (as 166D).
- **P5. 173C** (0003 ⟦s80⟧) `particulare a cidens` → `particulare accidens`. The first printing has a broken c (ours p90); w2 p91 has
  *accidens*. E11.
- **P6. f01 caption** (0003 ⟦p2⟧, and `data/plate-figures/7769.tsv` `caption_la`) `non in subiecto est` → `neque in subiecto est`. The
  woodcut's upper-left diagonal reads *neq; in subie-|cto est* (ours p91 at 600 dpi), the same abbreviation as the lower-right *neq; de
  sub-|iecto dicitur* (w2 p92 at 600 dpi), which the tsv already expands to *neque*; 7771 f01 (the same woodcut) reads *neq; in
  subie-cto est*. The English caption already reads "nor is in a subject". A caption fault, not a TEI one: the fold edits the tsv row
  and the Latin chunk's `[fig:]` line in place, together (no re-chunk).

From stint 3 (chunks 0004–0006; the English already renders the plate at each):
- **P7. 175C** (0004 ⟦p1⟧ ⟦s1⟧, lemma; also the chunk's `incipit:` line) `Quando alter mode altero` → `Quando alterum de altero`. The first
  printing prints *alter m de* with the u missing (ours p91 at 600 dpi; w3 p94), a broken run the digitization read as *alter mode*;
  w2 p92 has *alterum de*. Boethius's own re-quotation of the lemma at 179C (0005 ⟦s47⟧) prints *Quando alterum de altero*. E11.
- **P8. 178D** (0005 ⟦s30⟧) `cum dicit; Quare` → `cum dicit: Quare`. Both printings print a colon (ours p92, w2 p93); the TEI has a
  semicolon. Punctuation, plate read.

From stint 4 (chunks 0007–0008; the English already renders the plate at the site):
- **P9. 183C** (0007 ⟦p2⟧ ⟦s25⟧) `sed in hominibus singulis` → `sed in omnibus singulis`. The first printing prints *om ibus* with a broken n
  (ours p95 at 600 dpi; w3 p98 *om ibus*); w2 p96 prints *omnibus*. No copy prints *hominibus*: a digitization fault, plate read.

From stint 5 (chunks 0009–0010; the English already renders the plate at each):
- **P10. 189B** (0009 ⟦p4⟧ ⟦s3⟧, lemma) `et animal grammaticam dicis` → `et animal grammaticum dicis`. The first printing prints *grammaticum*
  (ours p98 at 600 dpi, the i's dot worn); w2 p99 prints *gram-|maticum*. No copy prints *grammaticam*: a digitization fault, plate read.
- **P11. 190B** (0009 ⟦p7⟧ ⟦s10⟧) `Aristoteles in venerit` → `Aristoteles invenerit`. The first printing sets the line tight and the gap
  after *in* is no wider than the letter spacing (ours p98 and w3 p101, both at 600 dpi: ambiguous); w2 p99 prints *invenerit*. As divided
  it does not construe: joined (tier ruling on word divisions; E11).
- **P12. 192D** (0010 ⟦p2⟧ ⟦s19⟧) `in ipsa composita sub tantia sunt` → `in ipsa composita substantia sunt`. The first printing has a broken
  s, *sub·tantia* (ours p99 at 600 dpi); w2 p100 prints *substantia*. E11.
- **P13. 194B** (0010 ⟦p6⟧ ⟦s19⟧) `animatum atque se sibile` → `animatum atque sensibile`. The first printing has a broken n, *se sibile*
  (ours p100 at 600 dpi); w2 p101 prints *sensibile*. E11.

From stint 6 (chunks 0011–0013; the English already renders the plate at each):
- **P14. 194D** (0011 ⟦p1⟧ ⟦s4⟧) `significari In secundis` → `significari. In secundis`. The first printing has no point and a capital after
  (ours p100 at 600 dpi; w3 p103); w2 p101 prints *significari. In*. Two sentences run together do not construe: E11 (punctuation, as 166D).
  The stamper left both inside ⟦s4⟧; the English keeps the anchor and has the stop.
- **P15. 196A** (0011 ⟦p3⟧ ⟦s5⟧) `ipsas substant as` → `ipsas substantias`. The first printing has a broken i, *substant'as* (ours p101; w3
  p104); w2 p102 prints *substantias*. E11.
- **P16. 196A** (0011 ⟦p3⟧ ⟦s7⟧) `quatuor ve quinque` → `quatuor vel quinque`. The first printing has a broken l, *ve!* (ours p101 at 600
  dpi); w2 p102 prints *vel*. E11 (the same pair prints *quatuor vel quinque* in the next clause).
- **P17. 196B** (0011 ⟦p3⟧ ⟦s10⟧) `non sunt quantum enim` → `non sunt, quantum enim`. Both printings print a comma (ours p101 at 600 dpi,
  w2 p102 *non sunt,quantum*); the TEI has none. Punctuation, plate read.
- **P18. 200A** (0012 ⟦p4⟧ ⟦s6⟧, lemma) `sui ipsius\nAc de substantia` → `sui ipsius.\nAc de substantia`. The first printing has no point at the
  line end and a capital after (ours p103; w3 p106); w2 p104 prints *sui ipsius.* E11 (punctuation, as 166D and P14). Both sentences stay
  inside ⟦s6⟧; the English has the stop.

From stint 7 (chunks 0014–0016; the English already renders the plate at P20–P22; at P19 the English keeps the anchor exactly as the
Latin chunk has it, so that verify passes until the fold):
- **P19. 202C, ANCHOR** (0014 ⟦p2⟧ ⟦s5⟧) the SECOND `[0202B]` (*tribus constare dimensionibus [0202B] quam esse album*) → `[0202C]`. The
  first `[0202B]` (⟦s3⟧ *aliquam accipit [0202B] qualitatem*) is right and stays. Plate: Migne's band letters stand in the gutter and serve
  both columns. On p104 the gutter prints B at the first line below the *LIBER SECUNDUS* head (= 0201B, the prologue, and 0202B), a
  **second B** at the line *sionibus quam esse album* (col. 202) / *Quantitatis autem, aliud quidem est discretum, aliud* (col. 201, the
  lemma's first line), then D at *sumit intentionem* / *Quod autem oratio*. There is no C anywhere on the page in the first printing:
  ours p104 at 600 dpi and w3 p107 both print B, unmistakably. **The second printing corrects it: w2 p105 prints C at the same line**
  (600 dpi). The TEI already reads that one shared mark as C for the left column (`[0201C]` at the lemma) and as B for the right (the
  second `[0202B]`), so it contradicts itself at a single printed letter. A column with A, B, B, D is not an address sequence (two
  `0202B` anchors make migne.app/pl/64/202b ambiguous); E11 (the construing printing, w2) for the band letter, as for a non-word. Fold
  edits the Latin anchor AND the English anchor in 0014 together (`[0202B] than to be white` → `[0202C] than to be white`), then
  verify-english. Not a re-chunk; `colFirst`/`colLast` unaffected.
- **P20. 207D** (0016 ⟦p1⟧ ⟦s9⟧) `futurum praesente; praesensque praeterito` → `futurum praesente, praesensque praeterito`. All three copies
  print a comma (ours p107, w3 p110, w2 p108); the TEI has a semicolon. Punctuation, plate read.
- **P21. 208C** (0016 ⟦p1⟧ ⟦s18⟧) `vis significationis evertitur, hic vero` → `vis significationis evertitur; hic vero`. The first printing prints
  a semicolon (ours p107 and w3 p110, the dot clear over the comma); w2 p108 prints a comma and the TEI follows w2. Toward the first
  printing (C12 ruling: the first printing is the base text).
- **P22. 209C** (0016 ⟦p3⟧ ⟦s6⟧) `album multum dicitur. non secundum se` → `album multum dicitur, non secundum se`. The first printing prints a
  point with lower case after (ours p108, w3 p111); w2 p109 prints a comma; the TEI keeps the point. Read as a worn comma by the
  worn-mark rule as extended (2026-12-20: a point with lower case after, w2 a comma). **Question for the orchestrator:** the rule says
  "keep the TEI/w2 mark", and here the two differ; I have read the site as a comma (the sentence runs on, *non secundum se* qualifies the
  clause before it) and filed it as a patch. If the point is to stand, the English changes at that one mark and nowhere else.

From stint 8 (chunks 0017–0019; the English already renders the plate at P23–P25; at P26 the English mirrors the Latin's present shape):
- **P23. 210B** (0017 ⟦p1⟧ ⟦s1⟧, lemma) `in definiti enim` → `in definitis enim`. The lemma's right margin is damaged in the first printing:
  *in definiti* stands at the line end with a vertical remnant after it (ours p108 at 600 dpi; w3 p111 the same); w2 p109 prints *definitis*.
  As printed in the TEI it does not construe (*in* + genitive). E11 (as P3 *Aristote is*, P12 *sub tantia*).
- **P24. 210B** (0017 ⟦p1⟧ ⟦s1⟧, lemma) `nihil est contrarium ut bicubito` → `nihil est contrarium, ut bicubito`. The first printing shows a low
  comma-shaped mark at the damaged line end (ours p108 at 600 dpi, w3 p111); w2 p109 prints a semicolon; the TEI has nothing. Toward the
  mark the first printing shows (C12 ruling: the first printing is the base text; a semicolon whose dot is lost at the margin cannot be
  excluded, and w2 is recorded here).
- **P25. 211C** (0017 ⟦p2⟧ ⟦s10⟧) `E dem quoque modo` → `Eadem quoque modo`. The first printing drops the a, *E dem* (ours p109; w3 p112);
  w2 p110 prints *Eadem*. E11.
- **P26. 216D, STRUCTURE** (0019 ⟦p2⟧ ⟦s1⟧) `*DE RELATIVIS.*` is carried as an italic paragraph; the plate (ours p111, w3 p114, w2 p112) sets
  it as a centred section head in small capitals, roman, exactly as *DE QUANTITATE* and the other section heads. Proposed: the fold
  makes it a head (`<head>` in the TEI; `## DE RELATIVIS.` in 0019's Latin and `## ON RELATIVES.` in the English at the same point, and
  `heads:` in both frontmatters), stamps unchanged. ⚑ **Question for the orchestrator**, since a head is not a word-level patch and the
  ⟦p2⟧ ⟦s1⟧ stamp sits on it. Until then the English mirrors the Latin: ⟦p2⟧ ⟦s1⟧ *ON RELATIVES.* (italic). Stint 1's §"Heads" list ("There
  is no *DE AD ALIQUID* head") should read: there is a *DE RELATIVIS* head at 216D, which the TEI does not mark as a head.

From stint 9 (chunks 0020–0022; the English already renders the plate at each):
- **P27. 227A** (0022 ⟦p3⟧ ⟦s1⟧) `argumentum in omnia secundum ad aliquid, praedicatione` → `argumentum in omni secundum ad aliquid, praedicatione`.
  All three copies print *omni* (ours p117, w3 p120, w2 p117). No copy prints *omnia*: a digitization fault, plate read.
- **P28. 227D** (0022 ⟦p3⟧ ⟦s15⟧) `ut sunt propria et species Relativa quoque` → `ut sunt propria et species. Relativa quoque`. The first
  printing has no point (ours p117 and w3 p120: a wide space, then a capital, in a smeared line); w2 p117 prints *species.Relativa*. Two
  sentences run together do not construe: E11 (punctuation, as 166D, P14, P18). Both sentences stay inside ⟦s15⟧; the English has the stop.

From stint 11 (chunks 0026–0028; the English already renders the plate at the site):
- **P29. 238D** (0026 ⟦p3⟧ ⟦s2⟧, the last words of Book II) `ponere minime ravabimur.` → `ponere minime gravabimur.` The first printing
  drops the g, *minime  ravabimur* with a gap before it (ours p122 at 300 dpi; w3 p125 the same), a non-word; w2 p122 prints *gravabimur*.
  E11. TEI `sources/pl/tei/7769.xml` line 5084 `ponere minime ravabimur.</p>`. The English has "we shall by no means be loath".

From stint 12 (chunks 0029–0031; the English already renders the plate at each):
- **P30. 252B** (0030 ⟦p3⟧ ⟦s16⟧) `animos non dum ad scientiam` → `animos nondum ad scientiam`. The first printing breaks the word at a line end
  with no hyphen, *non | dum* (ours p129; TEI lines 5931–5932 copy the break as two words); w2 p129 prints *non-|dum*. As divided it does not
  construe (*dum* has no clause): joined (tier ruling on word divisions; as P11 *in venerit*). The English has "not yet firm".
- **P31. 255A** (0031 ⟦p1⟧ ⟦s36⟧) `rel quomodolibet alio ab ipsis modo` → `vel quomodolibet alio ab ipsis modo`. The first printing's line-initial
  letters are worn on this run of lines (ours p131 and w3 p134 at 600 dpi, the same: *1apientiae*, *runque*, *rel*), and the v of *vel* prints
  with its left arm lost, reading as *rel*, a non-word; w2 p131 prints *vel*. E11. TEI line 6097. The English has "or".

From stint 13 (chunks 0032–0034; the English already renders the plate at each):
- **P32. 262A** (0033 ⟦p7⟧ ⟦s2⟧) `ut hoc ipsum de [0262A] facere et patre in his libris` → `… facere et pati in his libris`. The first printing prints
  *pati* (ours p134 at 600 dpi, the i's dot worn: *patı*); w2 p134 prints *pati* cleanly (600 dpi). No copy prints *patre*: a digitization
  fault, plate read. TEI line 6533. The English has "doing and suffering".
- **P33. 264B** (0034 ⟦p6⟧ ⟦s13⟧) `quod nunc diligenter explicat\nFaciendi vero` → `quod nunc diligenter explicat.\nFaciendi vero`. The first printing has no
  mark at the line end and a capital after (ours p135 at 600 dpi; w3 p138 the same); w2 p135 prints *explicat.* Two sentences run together do not
  construe: E11 (punctuation, as P14, P18, P28). TEI line 6687. Both sentences stay inside ⟦s13⟧; the English has the stop.
- **P34. 264B** (0034 ⟦p6⟧ ⟦s13⟧) `agitatioque consideratur\nnecesse igitur fuit` → `agitatioque consideratur;\nnecesse igitur fuit`. The first printing has
  no mark at the line end (ours p135 at 600 dpi; w3 p138); w2 p135 prints *considera-|tur;necesse*. The *igitur* clause cannot run on from the
  *in quibus* clause unpunctuated: E11 (punctuation), toward w2's semicolon. TEI line 6689. Inside ⟦s13⟧; the English has the semicolon.

From stint 15 (chunks 0037–0039; the English already renders the plate at each):
- **P35. 273B** (0037 ⟦p9⟧ ⟦s1⟧, lemma) `non sic oppoununtur` → `non sic opponuntur`. All three copies print *opponuntur* (ours p140 at 600 dpi, w3
  p143, w2 p140). No copy prints *oppoununtur*: a digitization fault, plate read. TEI line 7247. The English has "are not so opposed".
- **P36. 278A** (0039 ⟦p3⟧ ⟦s2⟧) `et negatione fieri negatio non potest, ut si` → `et negatione fieri non potest, ut si`. All three copies print *fieri non
  potest* with no *negatio* (ours p142 at 600 dpi, w3 p145, w2 p142). No copy prints the intruded word: a digitization fault, plate read (as the
  TEI stands, *negatio* has no verb and the sentence does not construe). TEI line 7543. The English has "it cannot come about that".
- **P37. 276D** (0039 ⟦p1⟧ ⟦s3⟧) `rursusqua` → `rursusque`. The first printing prints *rursusqua* (ours p141 at 600 dpi), a non-word; w2 p141
  (600 dpi) prints *rursusque*. E11. TEI line 7469. The English has "and again".
- **P38. 276D** (0039 ⟦p1⟧ ⟦s3⟧) `quod trigidum est` → `quod frigidum est`. The first printing has a broken f, *trigidum* (ours p141 at 600 dpi), a
  non-word; w2 p141 (600 dpi) prints *frigidum*, as the line above prints *frigidum* in both printings. E11. TEI line 7470. The English has "what
  is cold".

From stint 16 (chunks 0040–0042; the English already renders the plate at each):
- **P39. 282D** (0040 ⟦p5⟧ ⟦s13⟧) `quod Socratis sanitati est contrarium\nSocrates enim` → `quod Socratis sanitati est contrarium.\nSocrates enim`.
  Both printings print the point before the capital (ours p144 at 600 dpi, w2 p144). The TEI drops it and runs two sentences together: a
  digitization fault, plate read (as P14, P18). TEI line 7839. Both sentences stay inside ⟦s13⟧; the English has the stop.
- **P40. 282D** (0040 ⟦p6⟧ ⟦s1⟧, lemma) `albede` → `albedo`. The first printing has a worn line-end *albed[a/e]* (ours p144 at 600 dpi; w3 p147 the
  same), a non-word; w2 p144 prints *albedo*, the form the same chunk prints at 282B and 283A. E11. TEI line 7845. The English has "whiteness".
- **P41. 283C** (0040 ⟦p9⟧ ⟦s3⟧) `Haec igtur` → `Haec igitur`. The first printing prints *igtur* (ours p145 at 600 dpi), a non-word; w2 p145
  prints *igitur*. E11. TEI line 7882. The English has "therefore".
- **P42. 285A** (0041 ⟦p5⟧ ⟦s2⟧, lemma) `proaemium` → `prooemium`. Both printings print *proœmium* with the oe ligature (ours p146 at 600 dpi, w2
  p146). No copy prints *ae*: a digitization fault (ligature misread), plate read. TEI line 7987. The English has "proem" either way.

From stint 17 (chunks 0043–0044; the English already renders the plate at each):
- **P43. 290B** (0043 ⟦p4⟧ ⟦s2⟧) `secundum locum tranferri necesse est` → `secundum locum transferri necesse est`. The first printing prints
  *tran-|ferri* at the line end (ours p148, w3 p151, both 300 dpi), a non-word; w2 p148 prints *trans-|ferri*. E11. TEI line 8332. The English
  has "be transferred".
- **P44. f05 caption** (0043 ⟦p7⟧ ⟦s1⟧, and `data/plate-figures/7769.tsv` `caption_la` + `note`) `aun [?]` (Latin `[fig:]` line `aun (?)`) →
  `aun`. Re-read at 600 dpi on all three copies (ours p149, w2 p149, w3 p152): the word under *Quadra* reads **aun, upright**, in every copy.
  w2 sets a clean italic *aun*; the first printing (ours and w3) has the same italic shapes (single-storey a, u, n with its out-turned tail),
  ink-filled on ours so that the u looks doubled (stint 1's "auun"). It is not printed upside down: the tsv note's "printed upside down on
  ours" should read "italic, upright in all three copies; sense unknown (not a Latin word; not guessed)". As a caption fault, the fold edits
  the tsv row and the Latin chunk's `[fig:]` line in place together (P6 precedent), then preflight's figure check. The English caption already
  reads "aun". If the orchestrator prefers to keep the query mark for the word's unexplained sense, the English becomes "aun (?)" at that one
  place and nothing else changes.

## Stint 1 (chunks 0000–0001; 159A–167A; 3,248 Latin words)

**Collation result.** Collated word by word at 300 dpi (half-column crops):
- pp. 83–86 whole, and p87 from the column head to 167A *nunc de univocis pertractemus.*;
- candidates were checked on w2 (p84–p88) and w3 (p86–p90).

The TEI matches the plate everywhere except the four sites patched above (159D, 162A, 166C, 166D). Printed forms kept as printed:
- 162B *que* (= *quae*) and 165D *ex equivocis*: e/ae spelling, Pattern 9, no marker;
- 165A *labet ac titubet*;
- 165A *hoc hac significatione praemittit*;
- 162A *Archites*;
- 166C *libri hujus intentio est. Cur* (the point is printed).

**Markers (1).**
- **164A, 0001 ⟦p2⟧ s6** `[cj: *vacatur*; read *vocatur*, "is called"]`. All three copies print *vacatur* (ours and w3 damaged
  "vac.tur", w2 clear). It is a real word ("is vacated"), so not E11. The quartet's other three members each say *vocantur* (s4, s5,
  s8), so the printed word misleads.

**Sense, as printed** (crux only, no marker):
- **163B, 0000 s58** *post theorematum ordo conteritur*. All three copies have *conteritur* ("is worn / trodden"). It is rendered
  "the order of the theorems is trodden through". The sense ("is gone through") stands without emendation; it does not meet the
  Pattern 18 bar.
- **160D, 0000 s22** *et si qua sunt alia quae certae sunt infinita vocabula*. *certae* agrees with nothing in the clause. It is
  construed as a genitive with an understood noun: "which are infinite words of a certain kind" (the "kind" is ours). Not emended.
- **160A, 0000 s18** *quod nemo huic in praesentia sententiae repugnare miretur*: *quod* is taken as the subject of *repugnare* ("our
  judgement … which no one should wonder is at odds with this view at present").
- **162A, 0000 s38** *sed hic proprietatis liber calculum coepit*: "but this book has taken the vote of propriety", that is, it has
  been judged Aristotle's own.
  - *proprietas* here means genuineness, not the glossary's "property". It is rendered "propriety" to keep the vote metaphor and
    avoid a false technical sense.
  - Printed *coepit* (for *cepit*) is construed as *cepit*.
- **159C, 0000 s12** *id quod dicitur homo, nomen est hominis*. It is rendered "of that which is said, 'man', 'name' is the name": the
  second-order name of the word "man".
- **166C, 0001 s55–s56**. The printed point splits *At si … intentio est.* from *Cur de aequivocis … tractavit?*; the English keeps
  the two sentences, as printed.
- **167A, 0001 s64** *ut quia jam dicitur quidam auriga, dicitur etiam gubernator*. The second subject is unexpressed; the English
  supplies "another" ("because a certain one is already called charioteer, and another is called helmsman too").
- **165D, 0001 s32** *rationabilia* is rendered "reasonable", kept apart from *rationalis* "rational".

**Polarity read (own).** Every *non / neque / nec / nullus / nisi* in 0000–0001 was reread against the English. No flip.
- 0000 s34 *Nec illud fere dubium est* is rendered "Nor is that almost doubtful", literal.
- 0001 s24 *hoc non modis omnibus verum est* is rendered "not true in all ways".
- 0001 s57 *nihil … nisi* is kept.

**placitum sites:** none in 0000–0001.

**Owed to stint 2** (from chunk 0002, 167B):
- open p87 again from 167A (the DE UNIVOCIS lemma onward) and collate it; stint 1 collated it only to 167A;
- read the glossary rows marked as departures (*praedicamentum*, *passio/affectio*, *pati*) before translating;
- the figure stints are 0003 (f01), 0023 (f02/f03), 0037 (f04) and 0043 (f05);
- the *placitum* decision at 198D (0012);
- cols 217/218 (chunk 0019) have no w2 witness: use w3.

## Stint 2 (chunks 0002–0003; 167B–175C; 3,620 Latin words)

**Read first:** the C13 brief and every file it names, `translate/boethius-c13/RUN.md`, §0–§2 and stint 1 above, 0000–0001 as the style
anchor, and the 7771 f01 precedent (`src/english/7771/0009.md` ⟦p11⟧).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at the punctuation sites and the f01 diagonal), corners first:
- **p87** from the 167A DE UNIVOCIS head and lemma to the foot (owed by stint 1); **p88** (169/170, signature 6); **p89** (171/172);
  **p90** (173/174); **p91** (175/176) from the column head to 175C *…angulariter et per latera designantes.* and the woodcut below it.
- Candidates checked on w2 (pp. 88–92, (col+9)/2, calibrated at the corners) and w3 (pp. 90–94, (col+13)/2).
- **Foot notes: a checked zero** on all five pages (no number, asterisk or letter). No Greek in 0002–0003.
- Plate reads: `data/briefs/7769-PLATE-READS-b.json`, one `"depth": "full"` entry per page (5).
- **Owed to stint 3: p91 below 175C** (the lemma *Quando alterum de altero praedicatur…* and all of col. 176), chunk 0004.

The TEI matches the plate except the six PENDING items in §2 (P1–P6). Kept as printed, no marker:
- **173B** *quod ita sit in altero* (first printing; w2 *sint*): press variant, the TEI follows the first printing.
- **168D** *Marcus Portius Cato* (first printing; w2 *Porcius*): press variant. The English gives the established name, "Marcus Porcius
  Cato" (names ruling, C12).
- **Low marks in the first printing where w2 has a colon or comma** (169B lemma *in quo est . ut*, 169C lemma *aliqua esse. quaedam*,
  173A *separari . ut*): each is a single low point, set off with the space the printing puts before a colon, with lower case after; in
  every case w2 prints a colon or comma and the TEI agrees with w2. Read as worn colon/comma; the English follows the TEI (colon, comma,
  comma). Where the TEI has nothing, P4. Where the first printing's point is clear and the TEI keeps it (170C *fiat. neque*, 173A
  *discedere . accidens*, 173C *est. Ad universale*), the English keeps the full stop.

**Markers (1).**
- **168D, 0002 ⟦p4⟧ ⟦s21⟧** `[cj: *Diversifica*; read *Diversivoca*, "diversivocals"]`. All three copies print *Diversifica*. It is a real
  late-Latin word (*diversificus*, "diversifying"), so not E11 and not `[sic:]`. But s18 has just named the pair *Multivoca vero et
  diversivoca respuit … utraque diffinienda sunt*, and s20 defines the first; s21 defines the second under a different name, so the
  faithful English would introduce a third class. The definition (neither name nor definition the same) is the diversivocals' (0001 s5).

**Sense, as printed** (crux only):
- **170A, 0003 ⟦s9⟧** *quoniam Socrates de nudo subjecto dicitur*: "Socrates is said of a bare subject". Two sentences later (s13)
  the particular is "predicated of no subject"; *nudo* is not emended (it construes, and may mean the bare individual itself). **For
  the blind read.**
- **170B, 0003 ⟦s9⟧** *ut si omnis res aut substantia aut accidens*: verbless; "as if every thing were either substance or accident".
- **0003 ⟦s94⟧** holds two printed sentences (*…dividuntur. [0174C] Omne individuum…*): the stamper did not split at the anchor. The
  English keeps both inside ⟦s94⟧, anchor in place.
- **0003 ⟦s19⟧** *fiat. neque enim* (point, lower case; w2 colon): kept as a full stop inside the one stamp.
- **0003 ⟦s80⟧** is a printed fragment (*Postquam igitur … in quo est.*) whose main verb is in s81 (*revertitur*); kept as two
  sentences, as printed (cf. stint 1, 166C).
- ***hoc esse A quod B*** (tier ruling) at 0003 ⟦s25⟧ *id substantiam esse dicens quod in subjecto non esset* ("saying that what would
  not be in a subject is substance"), ⟦s66⟧ *Hoc … dico esse accidens, quod sit in subjecto* ("What is in a subject, he says, this I say
  is accident") and ⟦s68⟧ *illud est accidens quod semper ita …* ("what is always so … that is accident"): subject-first.
- **0003 ⟦s98⟧** *in subjecto autem ea nihil prohibet eorum aliqua esse*: *ea* and *eorum aliqua* both stand; "nothing prevents them,
  some of them, from being in a subject".
- **0003 ⟦s103⟧, ⟦s106⟧** *non omnia individua non sunt in subjecto*, *non omnia non sunt in subjecto*: doubled negatives, literal ("not
  all individuals are not in a subject"); the sense is right as printed (some individuals are in a subject), so no `[cj:]`.
- **0002 ⟦p4⟧ ⟦s12⟧** *ut si quis, cum sit virtus, virtute ipsa participet, nullo eum alio nomine nisi sapientem vocamus*: "since there
  is virtue" (*cum sit virtus*), as printed.
- **0002 ⟦p4⟧ ⟦s14⟧–⟦s15⟧** *musica*: a woman musician and the discipline share the word, so the English quotes "music" for both
  (the equivocal point); *mulier musica* "woman musician".
- **0002 ⟦p2⟧ ⟦s1⟧** *terminus* "term": here it means the definition (*ipso quoque termino conjunguntur*), rendered "term" both times.
- **0003 ⟦s29⟧** *cunctis ipsa substantia est* "itself is substance to all things" (the etymology of *sub-stare*), literal.
- **0003 ⟦s113⟧** *contrariam superiori accidenti* "contrary to the accident above" (the universal accident set earlier in the order).
- **0003 ⟦s27⟧** *tollat* "do away with" (C12 ruling on *tollere*).

**Figure f01** (0003 ⟦p2⟧ ⟦s1⟧): `[fig: f01 | …]` carried with the same id; the caption translated item by item in the Latin order, as
7771 f01: "Substance. · Asystaton · Accident. · nor is in a subject · & is in a subject · And is not in a subject · Is said of a subject ·
Is not said of a subject · And is in a subject · is said of a subject · nor is said of a subject · Universal. · Asystaton · Particular."
*Asystaton* kept (Greek in Latin letters, as printed). The fourth item follows the plate (*neq;*), not the tsv's *non*: P6.

**Glossary additions** (from 167B; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *nuncupare; nuncupatio* | to name; naming | 167B | 7777; *nominare* also "to name" |
| *appellatio* | appellation | 167D | 7789 |
| *casus* (grammatical) | case | 167D | the grammarians' *casus*; *casus* "chance" (§0) holds for equivocals by chance |
| *transfiguratio; transfigurare* | transfiguration; to transfigure | 167D | change of a name's ending |
| *participare; participatio* | to participate (in); participation | 168A | |
| *principale nomen* | principal name | 168A | |
| *terminus* | term | 167B | of a definition here; "ending" for *terminus syllabarum* (168C) by sense |
| *designatio; designare* | designation; to designate | 167B | |
| *univocatio* | univocation | 167D | |
| *diversificus* | diversifical | 168D | only in the `[cj:]` site |
| *prolatio; proferre* | proffering; to proffer | 168D | 7771 §0 (*vox* holds "utterance") |
| *complecti* | to complex | 169A | kin to *complexio* "complexion" (§0) |
| *universalitas; particularitas* | universality; particularity | 169D | *universaliter / particulariter* "universally / particularly" |
| *descriptio* | description | 170D | as §0 (the descriptions of the most general genera) |
| *permiscere* | to mingle | 171C | *miscere* "to mingle" too |
| *individuus; individuum* | individual | 170A | as §0 |
| *subaudire* | to understand beneath | 174D | *Subaudiendo* "By understanding beneath it" |
| *congregatim* | collectively | 174D | |
| *disgregare; segregare; separare* | to sunder; to set apart; to separate | 175A / 173A / 172D | kept apart |
| *latus; angulariter* | side; angularly | 175A / 175B | of the figure |
| *intelligentia* | intelligence | 173B | tier ruling, here *si intelligentia capiamus* "if we grasp it by intelligence" |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / minime / nusquam* in 0002–0003 reread against the English.
No flip. Checked closely: 0002 ⟦p2⟧ s1 *nihil aliud … nisi*; ⟦p4⟧ s10–s13 (*re non participet, neque nomine*; *nomine vero minime*);
s16; 0003 s2, s5–s6, s9 (*non potest nisi*), s19–s22, s29 (*nec ullo subjecto alio nititur*), s38, s40 (*erit substantia non in
subjecto*), s66 (*color nusquam est*), s77 (*Sed non hoc ait … non potest*), s103 and s106 (double negatives, literal), s111.

**placitum sites:** none in 0002–0003.

**Apparatus fired in 0002–0003:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (168D) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]`; 1 `[fig:]` (f01).

**verify-english 7769:** fails only on the missing chunks 0004–0044 (no other line).

**For the blind read:** 0003 ⟦s9⟧ *de nudo subjecto*; 0002 ⟦p4⟧ ⟦s21⟧ *Diversifica* cj; 0003 ⟦s103⟧/⟦s106⟧ doubled negatives;
0003 ⟦s25⟧/⟦s66⟧/⟦s68⟧ *hoc esse A quod B*; 0003 ⟦s98⟧ *ea … eorum aliqua*; 0003 ⟦s80⟧–⟦s81⟧ fragment; 0002 ⟦p4⟧ ⟦s12⟧ *cum sit virtus*.

## Stint 3 (chunks 0004–0006; 175C lemma–181D; 2,707 Latin words)

**Read first:** the C13 brief and every file it names, `translate/boethius-c13/RUN.md` (rulings incl. the worn-mark rule), §0–§2 and
stints 1–2 above, 0000–0003 as the style anchor, and the 7777 conventions for *in eo quod quid / quale sit* (7777 cruces "Conventions
added", from C6).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at the 175C lemma and the 177D/178D punctuation sites), corners first:
- **p91** (175/176) from the 175C lemma *Quando alterum de altero…* below f01 to the foot of col. 176 (owed by stint 2); **p92** (177/178);
  **p93** (179/180); **p94** (181/182) col. 181 only, to 181D *…ad tractatum substantiae transeamus.*
- Corners read in all three copies: w2 p92 = 175/176, p93 = 177/178, p94 = 179/180, p95 = 181/182 ((col+9)/2 holds); w3 p94 = 175/176 …
  p97 = 181/182 ((col+13)/2 holds). Candidates checked on both.
- **Foot notes: a checked zero** on all four pages (no number, asterisk or letter; p94's foot viewed whole). No Greek; no figure.
- Plate reads: `data/briefs/7769-PLATE-READS-c.json`, one `"depth": "full"` entry per page (4).
- **Owed to stint 4: p94 below 181D** (the *DE SUBSTANTIA* head, its lemma *Substantia autem quae proprie…* and *Quaeritur cur
  praedicamentorum tractatum a sub-*, all set at the foot of col. 181 in band D) **and all of col. 182**: chunk 0007.

The TEI matches the plate except P7 and P8 (§2). Kept as printed, no marker:
- **Worn-mark rule** (RUN.md ruling): 178D *diversas . cui* and *videtur . cum* (0005 ⟦s30⟧), 180D *currit . vincit* (0006 ⟦s8⟧): a low
  point in the first printing with a space before and lower case after; w2 prints a comma at each and the TEI agrees with w2. Read as
  worn commas; the English follows the TEI (commas).
- 177D *genera ut substantia* (0005 ⟦s13⟧): the first printing has a blot on the *a* of *genera*, no space, no mark (600 dpi); w2 has
  nothing. No punctuation.

**Markers: none.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

**Sense, as printed** (crux only):
- **0004 ⟦p2⟧ ⟦s1⟧** *dicens illud esse quod neque pars esset alicujus, nec sine subjecto posset ullo modo permanere*: *hoc esse A quod B*,
  subject-first: "saying that what would neither be a part of anything nor be able in any way to remain without a subject is that thing".
- **0004 ⟦p2⟧ ⟦s9⟧** *Ergo quoniam ista consequentia, et animal de Socrate … praedicabitur*: verbless *quoniam* clause (copula understood).
  Rendered "since that is the consequence"; *consequentia* "consequence" (ruled).
- **0004 ⟦p2⟧ ⟦s15⟧** *quod minus adverterint illam esse diffinitionem de subjecto praedicationis, quae in eo quod quid sit unumquodque et in
  ejus substantia praedicaretur*: *quae* is taken with the predicated thing (the definition is OF what is predicated in respect of what
  it is), not as the *hoc esse A quod B* idiom: "that this is the definition of predication of a subject: what would be predicated in
  respect of what each thing is and in its substance". **For the blind read.**
- **0004 ⟦p2⟧ ⟦s20⟧** *si ad eorum subjectum … praedicatio perveniri non potest*: impersonal passive *perveniri* with a nominative
  *praedicatio* standing beside it; rendered "if to the subject … the predication … cannot come", the sense the sentence plainly carries.
- **0004 ⟦p2⟧ ⟦s6⟧ / ⟦s8⟧** *in eo quod quid sit* of Socrates: the fixed formula "in respect of what it is" is kept even where the
  subject is a person (7777 convention).
- **0005 ⟦s2⟧–⟦s6⟧** the definitions *Dicitur enim genus quod …*, *Species vero est quod …*, *Differentia vero est quae …*: definitions with
  a noun subject keep it first (7777 stint 4 convention), "genus is said to be what is predicated …".
- **0005 ⟦s9⟧** *ut gravitas de sola terra, levitas de solo igne, proprie dicitur*: the trailing *proprie dicitur* kept at the end, as
  printed ("is properly said").
- **0005 ⟦s28⟧** *animalium alia sunt quae pascantur herbis*: Pattern 1 (no "of animals some"): "some animals are those which feed on
  grasses"; *avium sunt aliae* "there are some birds".
- **0005 ⟦s30⟧–⟦s32⟧** *ut emendandum crederent locum non ut esset ita. Quare … subjecti, sed ut hoc modo. Quare … praedicati.*: the
  would-be emenders' two readings are given as Boethius sets them, three printed sentences; ⟦s31⟧ ends "but as in this way."
- **0005 ⟦s35⟧** *completivae praedicati et cujuslibet illius speciem informantes*: "completive of the predicate and informing the species of
  whatever thing of it you please" (literal; *illius* = the predicate).
- **0005 ⟦s40⟧** *potest eam non habere avis*: "is able not to have it" (not "cannot have it", which would flip the sense).
- **0005 ⟦s43⟧** *aliquando non praedicari de subjecto non possunt*: both negatives printed (p93, checked); *aliquando* with the double
  negative = "cannot at any time not be predicated", i.e. are always predicated; consistent with ⟦s44⟧, ⟦s48⟧, ⟦s50⟧. No marker.
- **0005 ⟦s50⟧** *ad quodcunque ut subjecto praedicatur illud quod ipsae differentiae informant*: *ad … ut subjecto* (not *de … ut de
  subjecto*) as printed, both printings; "to whatever, as to a subject, that is predicated which the differences themselves inform".
- **0005 ⟦p2⟧** (lemma) *Situm, ut sedet, jacet*: the category name in the accusative as printed, rendered "Situation"; the example verbs
  as bare verbs, "sits, lies". *figuraliter* "in outline" (7775). *superiori anno* "last year".
- **0006 ⟦s1⟧** *excogitari potest quare [0180C] facit*: no mark before *quare* in either printing; the English supplies none (Pattern 8):
  "…be rightly devised beyond ten wherefore he makes…".
- **0006 ⟦s7⟧** Boethius's re-quotation of the lemma omits *aut negatione* and *vel negatio*, and has *videtur enim … vel falsa esse vel
  vera*; rendered as he quotes it, not assimilated to the lemma.
- **0006 ⟦s17⟧–⟦s18⟧** *ex integris compositis* "out of entire things put together"; *ex neutris integris* "from neither entire" (of the
  two members of a compound word); *flammiger, multisonus, fluctivagus* "flame-bearing", "many-sounding", "wave-wandering".
- **0006 ⟦s21⟧** *a diffinitione relinquitur* "is left behind by definition".
- **Cited words.** Single cited words take quotation marks where they are cited AS words (0004 ⟦s16⟧ "man"; 0006 ⟦s4⟧ "are said", ⟦s9⟧,
  ⟦s17⟧, ⟦s18⟧); the lemma's and the commentary's example lists (*homo, album, currit, vincit*; *gressibile, volatile …*) stay unquoted,
  as 0003 does with its examples.

**Glossary additions** (from 175C; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *in eo quod quid sit* | in respect of what it is | 176A | 7777/7789 convention |
| *in eo quod quale sit* | in respect of of-what-quality it is | 177C | 7777/7789 convention (kept for tier consistency) |
| *designativus* | designative | 176D | 7784, 7787, 7771 |
| *nominum nomina* | names of names | 176D | |
| *subalternatim* | subalternately | 177A | 7775, 7777 (same lemma, 7777 0002 s33) |
| *gressibilis; volatilis; bipes; aquatilis; quadrupes; multipes* | walking; flying; two-footed; aquatic; four-footed; many-footed | 177A / 178A | *gressibile, bipes* as 7773 |
| *disterminare* | to mark off | 177B | |
| *rationabilitas; irrationabilitas* | rationability; irrationability | 177C | 7777; kept apart from *rationalis* "rational" |
| *discrepare* | to be at variance | 178A | tier |
| *informare* | to inform | 178A | 7777 |
| *adjectio* | adjection | 178B | 7775 |
| *completivus; specificus; effectivus* | completive; specific; effective | 179A / 179C | 7777 *completivus*, *differentia specifica*; 7775 *effectivus* |
| *divisivus; divisibilis* (of a difference) | divisive; divisive | 179B | **One English for two Latin words**, by C12 7778 stint 2 (*differentia divisibilis* "divisive"): Boethius uses them as synonyms here (⟦s40⟧ *divisivae … divisibilis*), and "divisible" would say the difference is divided rather than dividing. Logged. |
| *redundare* | to redound | 179A | |
| *theorema* | theorem | 180A | as 0000 *theorematum* |
| *figuraliter* | in outline | 180A | 7775 |
| *enumeratio; partitio; divisio* | enumeration; partition; division | 180B | tier; kept apart (⟦s1⟧–⟦s2⟧ turn on *enumeratio* vs *divisio*) |
| *propositio* | proposition | 180D | tier |
| *integer* | entire | 181B | tier |
| *conficere* | to make up | 181B | |
| *pronuntiare* | to pronounce | 181A | tier |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / minime / neuter / nunquam* in 0004–0006 reread against the
English. No flip. Checked closely: 0004 ⟦p2⟧ s1, s4, s13–s16 (*minime verum*; *non dicitur … non est, sed tantum*; *Neque enim si quis …
nominavit*), s19–s20; ⟦p3⟧ lemma (*nulla harum est, neque enim … differt*); 0005 s9 (*non nisi de una specie* "of no more than one
species"), s12, s27, s30 (*non ut esset ita*), s33, s38, s40, s43–s44, s48, s50 (doubled negatives, literal, and the sense right as
printed), s51; 0006 s1, s3, s9–s12, s15, s18 (*ex neutris*), s20 (*nulli unquam* "never … to any"), s22.

**placitum sites:** none in 0004–0006.

**Apparatus fired in 0004–0006:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

**verify-english 7769:** fails only on the missing chunks 0007–0044 (no other line).

**For the blind read:** 0004 ⟦p2⟧ ⟦s15⟧ construal of *illam esse diffinitionem … quae*; 0004 ⟦p2⟧ ⟦s1⟧ *illud esse quod* (subject-first);
0004 ⟦s20⟧ *praedicatio perveniri*; 0005 ⟦s43⟧ *aliquando non … non possunt*; 0005 ⟦s40⟧ *potest eam non habere*; 0005 ⟦s50⟧ *ad quodcunque
ut subjecto*; 0005 ⟦s30⟧–⟦s32⟧ the emenders' readings; 0006 ⟦s1⟧ unpunctuated *quare*.

## Stint 4 (chunks 0007–0008; 181D *DE SUBSTANTIA*–187D; 2,597 Latin words)

**Read first:** the C13 brief and every file it names, `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–3 above, and 0004–0006 as
the style anchor.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at the 181D lemma end and the 183A/183C sites), corners first:
- **p94** (181/182) from the *DE SUBSTANTIA* head at the foot of col. 181 (owed by stint 3), through the lemma and *Quaeritur cur
  praedicamentorum tractatum a sub-*, and all of col. 182; **p95** (183/184); **p96** (185/186); **p97** (187/188) col. 187 only, to the end
  of the 187D lemma *…quam aliquis bos.*
- Corners in all three copies: ours p94 right corner prints a worn "18+" (= 182; w2 p95 and w3 p97 read 181/182); p95 = 183/184 (ours
  filled, w2 p96 clear); p96 = 185/186; p97 = 187/188. w2 (col+9)/2 holds (p95–p98); w3 (col+13)/2 holds (p97–p100).
- **Foot notes: a checked zero** on all four pages (no number, asterisk or letter). No Greek; no figure.
- Plate reads: `data/briefs/7769-PLATE-READS-d.json`, one `"depth": "full"` entry per page (4).
- **Owed to stint 5: p97 below the 187D lemma** (the paragraph *Praedictum est quoque, ut Porphyrius…*, set at the foot of col. 187)
  **and all of col. 188**: chunk 0009.

The TEI matches the plate except P9 (§2). Kept as printed, no marker:
- **181D lemma end** (0007 ⟦p1⟧ ⟦s4⟧) *ut est homo atque animal,*: the first printing closes the lemma with a **comma** (ours p94 at 600 dpi,
  and w3 p97, same shape); w2 p95 prints a full stop and the TEI has the stop. A paragraph cannot close on a comma, so E11: the TEI's
  stop is kept, no patch, crux only. **Question for the orchestrator** (C12 ruling "patch toward the first printing" vs E11 for a mark
  that does not construe): I read it as the E11 case, like 1157B.
- 181D lemma *subj cto* (broken e, first printing): TEI and w2 *subjecto*. Nothing to do.
- 183A *accidentia;* on ours is a speck over a comma (w3 p98 and w2 p96 print a comma; TEI comma kept).
- 184A *in hoc opera* (both printings): *opera* (ablative of *opera*, "work") construes, "in this work". Kept.

**Markers (1).**
- **182B, 0007 ⟦p2⟧ ⟦s7⟧** `[cj: *ne*; read *de*, "of"]`. All three copies print *Quoniam vero particulares individuique sunt, ne nullo
  subjecto praedicantur* (ours p94, w2 p95, w3 p97). *ne* is a real word, so not E11 and not `[sic:]`; but the faithful English ("lest …
  no subject", or *ne* as "not", a double negative) asserts that first substances are predicated of some subject, the opposite of the
  sentence's own argument: s4 *de subjecto non praedicatur*, s5 *neque de subjecto dicuntur*, the parallel s6 *in subjecto nullo sunt*,
  and the lemma. *de nullo subjecto praedicantur* is the work's own formula (0008 ⟦s16⟧, ⟦s18⟧). **Polarity-class; for the blind read.**

**Sense, as printed** (crux only):
- **0007 ⟦p2⟧ ⟦s1⟧** *omnis res aut in subjecto est, aut subjecto non est* (all three copies, no second *in*): the English carries the
  preposition of the first member into the second ("or is not in a subject"), an ellipsis of the printed construction, not an
  emendation; "or is not a subject" would change the division.
- **0007 ⟦p2⟧ ⟦s10⟧** *quod hominem quidem idem ipsam speciem, et animal, quod est genus, non nisi ex individuorum cognitione colligimus*
  (all three copies *idem*): rendered literally, "man indeed, the same, the species itself"; the sense wanted is probably *id est*, but
  *idem* construes in apposition and the English does not mislead, so no marker. *colligimus* "gather" (literal: abstraction, not a
  conclusion).
- **0007 ⟦p1⟧ ⟦s3⟧** (lemma) *Et hae quidem et harum specierum genera, ut aliquis homo, in specie quidem est in homine*: elliptical as
  printed (understand *secundae substantiae dicuntur*); rendered "And these indeed, and the genera of these species, as some man is
  indeed in a species, in man…".
- **0007 ⟦p2⟧ ⟦s15⟧** *Maxime autem substantia prima dicitur*: *substantia* taken as predicate, *prima* as subject, "the first is called
  substance most of all" (the sentence explains why first substance is *maxime* substance; s17 *maxime substantiae nuncupantur*).
- **0007 ⟦p2⟧ ⟦s14⟧** *quod prius subjectum est, hoc substantia principaliter appellatur*: *hoc … quod*, subject-first (tier ruling): "what is
  first subject is principally called substance".
- **0007 ⟦p2⟧ ⟦s22⟧** *Sed dicat aliquis quemadmodum … pereant?*: Pattern 8b, the indirect question put direct behind a colon, "But
  someone may say: how will individuals be able to be first substances, when … do not perish?"
- **0007 ⟦p2⟧ ⟦s27⟧** holds two printed sentences (*…arbitramur. [0183D] Qui enim primus…*): the stamper did not split at the anchor; both
  stay inside ⟦s27⟧, anchor in place (as 0003 ⟦s94⟧). *proxime nuncupanda* "to be named nearest". *hominem dixit* "said 'man'" (cited word).
- **0007 ⟦p2⟧ ⟦s33⟧–⟦s34⟧** *materia, species, et quae ex utrisque conficitur*: *species* here is the form of the matter–form pair; the
  glossary's one rendering "species" is kept (Boethius's word), not "form" (*forma* holds "form").
- **0007 ⟦p2⟧ ⟦s20⟧** Boethius's re-quotation *in quibus speciebus illae … insunt; haec et harum specierum genera* differs from the lemma
  (*species, in quibus*; *Et hae quidem*): rendered as he quotes it (as stint 3, 0006 ⟦s7⟧); roman, unquoted.
- **0008 ⟦p1⟧ ⟦s1⟧** *sed non omnia quaecunque in subjecto sunt, de subjectis propriis dicuntur, namque quod in subjecto aliquo est, de
  proprio subjecto praedicatur*: the *namque* clause seems to give the reverse of what it explains; printed so (p95), rendered literally
  ("for what is in some subject is predicated of its proper subject"). No marker: it is not a negation fault and the passage's point
  (s6–s8) is made unambiguously after it. **For the blind read.**
- **0008 ⟦p1⟧ ⟦s27⟧** Boethius's paraphrase of the lemma (*Si accidens in nullo subjecto corpore esset, nec in corpore esset omnino*)
  rendered as he gives it.
- **0008 ⟦p2⟧ ⟦s3⟧** (lemma) *Et cum aliquam arborem reddideris, manifestius assignabis, cum arborem reddideris, quam plantam*: the
  doubled *cum … reddideris* as printed (p96).
- **0008 ⟦p3⟧ ⟦s9⟧** *Et quod in eo quod quid sit, assignata species convenientius … assignet, genus vero longinquius atque communius*:
  a printed fragment (a *quod* clause with no governing verb), kept as a fragment.
- **0008 ⟦p5⟧ ⟦s11⟧** *Sed ne quis nos arbitretur dicere quod … non possunt, sed in eo quod sunt genera, species esse non possunt*: a
  printed fragment (the *ne* clause has no main clause); kept so, polarity unchanged.
- **0008 ⟦p3⟧ ⟦s8⟧** *primis et maxime substantiis* "the first and most of all substances" (adverb with the noun, as printed).
- **0008 ⟦p1⟧ ⟦s11⟧** *recto nomine* "by the direct name", kept apart from *proprio nomine* "by the proper name" (s8).
- **0008 ⟦p1⟧ ⟦s8⟧, ⟦p3⟧ ⟦s3⟧** *ad corpus … dicitur*, *ad primam substantiam dicitur*: "is said to body / to first substance"; "towards"
  is kept for *ad aliquid* alone.
- **Lemma vs commentary *dicitur*.** Where *dici* takes a predicate (*substantiae dicuntur*) the English is "are called"; *dici de
  subjecto* is always "said of a subject".
- ***tollere*** (C12 ruling "do away with"): *sublatis* "done away with" throughout 0007 ⟦s22⟧–⟦s28⟧; *auferre* "take away".

**Glossary additions** (from 181D; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *principaliter; principalis* | principally; principal | 181D | as 0000; *principales substantiae* "principal substances" |
| *maxime; maximus* | most of all; greatest | 181D / 186D | *maximae substantiae* "greatest substances"; *maxime substantiae* "substances most of all" |
| *inesse* | to be in | 181D | 7771/7781 tier |
| *subsistentia* | subsistence | 183A | |
| *generalitas* | generality | 182C | |
| *singulus; singula* | single; single things / single ones | 182C | *singularis* "singular" |
| *cognitio* | cognition | 182C | as 0000 |
| *intellectibilis; intelligibilis* | intellectible; intelligible | 183D / 184A | kept apart: both in two sentences (⟦s31⟧–⟦s32⟧) |
| *incorporalitas* | incorporeality | 184A | |
| *materia* | matter | 184A | as 0000 |
| *compactus; incompositus* | compacted; incomposite | 184A / 184B | *compositus* "composite / composed" |
| *per transitum* | in passing | 184B | |
| *animus; anima; mens* | mind; soul; mind | 183D / 185A / 183C | *animus* "mind" as 0000 (7775/7778 have "spirit"; this work's 0000 set "mind"); *anima* "soul" (*virtus in anima*) |
| *se habere ad* | to be disposed to | 187A | 7773 §0 "to be disposed"; "towards" reserved for *ad aliquid* |
| *rectum nomen; proprium nomen* | the direct name; the proper name | 185C / 185A | |
| *assignare; reddere* | to assign; to render | 186B | as 0001 |
| *subjacere; subjicere* | to underlie; to subject | 184A | *subjectus* "subject" (§0) |
| *perimere* | to destroy | 183C | *perire* "to perish"; *interire* "to perish" |
| *niti* | to lean on | 186A | as 0003 (*nititur*) |
| *objicere* | to present | 183D | *sensibus objiciuntur* "are presented to the senses" |
| *univoca praedicatio* | univocal predication | 185A | |
| *trina partitio* | threefold partition | 185C | *partitio* "partition" (tier) |
| *propinquus; proxime; longinquius* | near; nearest; more remotely | 186B / 183C / 187A | |
| *familiarius* | more familiarly | 187D | |
| *manere; remanere; permanere* | to abide; to remain; to remain | 186B / 183D / 182A | *permanere* "remain" as 0004 |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / minime / nunquam* in 0007–0008 reread against the English.
One fired (*ne nullo*, above). Checked closely: 0007 ⟦p2⟧ s1 (*nihil eorum … praeter substantiam poterit permanere* "nothing … apart
from substance"), s2, s4, s6, s8, s10 (*non nisi* "do not … except"), s18, s20, s21, s22, s25–s28, s31, s33; ⟦p3⟧ lemma s3–s6, s8
(*Non existentibus* "if … do not exist"); 0008 ⟦p1⟧ s1, s6 (*neque nomen ipsum* "not even the name itself"), s7–s9, s16, s18, s21, s23,
s27–s30; ⟦p3⟧ s2, s5–s6, s8; ⟦p4⟧ s2; ⟦p5⟧ s5–s7, s9, s11–s13; ⟦p6⟧ (*nihil magis* "in nothing more", *nihil … familiarius*).

**placitum sites:** none in 0007–0008.

**Apparatus fired in 0007–0008:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (182B) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

**verify-english 7769:** fails only on the missing chunks 0009–0044 (no other line).

**For the blind read:** 0007 ⟦p2⟧ ⟦s7⟧ *ne nullo* cj (polarity); 0007 ⟦s1⟧ *aut subjecto non est* (ellipsis); 0007 ⟦s10⟧ *idem ipsam
speciem*; 0007 ⟦s15⟧ *substantia prima dicitur* construal; 0007 ⟦p1⟧ ⟦s3⟧ lemma ellipsis; 0008 ⟦p1⟧ ⟦s1⟧ *namque* clause; 0008 ⟦p3⟧ ⟦s9⟧ and
⟦p5⟧ ⟦s11⟧ fragments; 0008 ⟦p4⟧ ⟦s2⟧ *se habere ad* "disposed to".

## Stint 5 (chunks 0009–0010; 187D *Praedictum est quoque*–194C; 2,926 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register and plate sections), `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–4 above, and 0007–0008 as the style anchor.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 189B, 190B–C, 191A–B, 192D, 193C, 194B–C), corners first:
- **p97** (187/188) from the paragraph *Praedictum est quoque, ut Porphyrius…* at the foot of col. 187 (owed by stint 4) and all of col. 188;
  **p98** (189/190); **p99** (191/192); **p100** (193/194) col. 193 whole and col. 194 to the end of the 194C lemma *…quam hominem.*
- Corners: ours (col+7)/2 holds (p97–p100). w2 (col+9)/2 holds: p99 = 189/190, p100 = 191/192, p101 = 193/194; from p99 w2 is a
  different setting (its line breaks diverge from ours). w3 (col+13)/2 holds: p101 = 189/190, p102 = 191/192.
- **Foot notes: a checked zero** on all four pages (no number, asterisk or letter; each foot viewed whole). No Greek; no figure.
- Plate reads: `data/briefs/7769-PLATE-READS-e.json`, one `"depth": "full"` entry per page (4).
- **Owed to stint 6: p100 below the 194C lemma** (the paragraph *Postquam superius geminas dixit substantiae consequentias…* in col. 194)
  and everything after it: chunk 0011.

The TEI matches the plate except P10–P13 (§2). Kept as printed, no marker:
- **Worn-mark class** (RUN.md ruling): 190B *consequentia quidem dicuntur. non tamen vere propria* (0009 ⟦p7⟧ ⟦s9⟧; the point is in both
  first-printing copies, ours and w3 p101 at 600 dpi, with lower case after; w2 p99 a comma) and 193C *de aliquo ho-|mine. et homo dicitur*
  (0010 ⟦p6⟧ ⟦s5⟧; w2 p101 a comma). The TEI has a comma at each and the English follows it. Neither point has the space before it that the
  ruling describes; both are read as worn commas because the sentence runs on in lower case and w2 corroborates.
- **Specks over commas** (as stint 4's 183A): 191B *quod in subjecto non sit; verum* (ours reads as a semicolon at 600 dpi, but w3 p102,
  the same printing, prints a comma, and w2 p100 a comma), 194B *se sibile;* and the 194C lemma *qualitatem ;* (w2 p101 commas). TEI commas
  kept; no patch.
- 191A *in subjecto non,esse* (0009 ⟦p7⟧ ⟦s27⟧): a stray speck between the words on ours; w2 p100 has nothing; TEI nothing.
- 189D lemma *s c etiam* (broken i): TEI *sic*. 188A *Porp' yrius* (broken h): TEI *Porphyrius*.

**Markers: none.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

**Sense, as printed** (crux only):
- **0009 ⟦p1⟧ ⟦s5⟧** *si aequaliter species hae … ad primas substantias sunt*: "stand equally to first substances" (the verb "stand" for bare
  *sunt ad*; "towards" is kept for *ad aliquid*, stint 4).
- **0009 ⟦p1⟧ ⟦s6⟧** *una quaelibet species sit, quae comparata ad propriam speciem minus illa superior videatur esse substantia*: the
  relative *quae* is left without a verb and *illa superior* takes over as subject, as printed; the English keeps the anacoluthon.
- **0009 ⟦p1⟧ ⟦s13⟧** *Quod quoniam species hae … absunt, aequaliter substantiae dicuntur*: connective *quod*, rendered "Now since …".
- **0009 ⟦p3⟧ ⟦s3⟧** *et in eo quod quid sit Socrates interrogatus, recte hominem vel animal esse respondet*: *interrogatus* is the one
  questioned, not Socrates; "and one asked in respect of what Socrates is rightly answers that he is man or animal".
- **0009 ⟦p4⟧ ⟦s3⟧** (lemma) "grammarian" for *grammaticum* (the plate's reading; P10).
- **0009 ⟦p5⟧ ⟦s2⟧** *idcirco primae dicuntur esse substantiae, et quod aliis cunctis subjaceant*: *idcirco … et quod* as printed, "for
  this reason, and because they underlie all others" (the *idcirco* points forward to s3).
- **0009 ⟦p7⟧ ⟦s8⟧** *illa duo superiora … esse quaedam propria dicebamus*: "those two above … we were saying are certain properties", one
  sentence as printed.
- **0009 ⟦p7⟧ ⟦s9⟧** *illa autem superiora consequentia quidem dicuntur*: *consequentia* is the neuter plural of *consequens*, rendered
  "consequents"; the ruled noun *consequentia* "consequence" is a different word.
- **0009 ⟦p7⟧ ⟦s12⟧, ⟦s29⟧** *hoc esse A quod B*, subject-first: "what are converted, those are properties"; "what would be in all and
  alone, this has been said to be most of all a property". 0009 ⟦p7⟧ ⟦s3⟧ and 0010 ⟦p2⟧ ⟦s10⟧ are definitions with a noun subject and keep it
  first ("a property is what befalls…", "difference is what is predicated…"; 0005 convention).
- **0009 ⟦p7⟧ ⟦s12⟧** *ad loci ipsius orationem expositionemque*: "the speech and exposition of the passage itself" (*oratio* "speech", §0).
- **0009 ⟦p7⟧ ⟦s24⟧** *omne quod est in subjecto, aequivoce de subjecto dicitur*: "equivocally", as printed (Boethius's contrast with
  *univoce* in s25); not adjusted to "denominatively".
- **0010 ⟦p2⟧ ⟦s1⟧** *ad illud namque recurritur*: impersonal, "for recourse is had to that".
- **0010 ⟦p2⟧ ⟦s7⟧** *Esset enim proprium substantiae in subjecto non esse*: a bare counterfactual (understand "if difference were
  substance"); rendered literally, "For it would be proper to substance not to be in a subject". Likewise ⟦s8⟧ *esset enim in subjecto*
  and ⟦s12⟧. **Polarity-adjacent; for the blind read.**
- **0010 ⟦p2⟧ ⟦s13⟧** *An magis ex substantia et qualitate differentia ipsa conficitur, … aqua non peribit.*: printed with a full stop, not a
  question mark; "Or rather difference itself is made up…", as a statement. The heat-in-water example runs on as printed.
- **0010 ⟦p2⟧ ⟦s16⟧** *quoniam qualitas est, a substantia relinquitur*: "it is left behind by substance" (as 0006 *a diffinitione
  relinquitur*).
- **0010 ⟦p2⟧ ⟦s18⟧** *Post hoc illuc quoque dicit*: *illuc* ("thither") as printed (all copies); "he says there too".
- **0010 ⟦p4⟧ ⟦s2⟧** *Illa enim accidentia esse diffinita sunt in subjecto, quae non essent ut quaedam pars*: subject-first (tier ruling),
  "For what would not be as a certain part, those were defined to be accidents in a subject".
- **0010 ⟦p4⟧ ⟦s3⟧** Boethius's re-quotation of the definition adds *et* (*non sicut quaedam pars et impossibile est*); rendered with
  "and", otherwise in 0003's words.
- **0010 ⟦p4⟧ ⟦s4⟧** *partes substantiarum, partes accidentium esse nullus recte suspicari potest*: literal, "to be parts of accidents".
  The sense wanted is "to be accidents"; *partes* may be "role" ("to play the part of accidents"). Printed so (p100, w2 p101); construes;
  no marker. **For the blind read.**
- **0010 ⟦p6⟧ ⟦s12⟧** *Nam cum sit gressibilis differentia de aliquo homine praedicatur*: no subject is expressed for *praedicatur* apart
  from the *cum* clause; rendered "For since walking is a difference, it is predicated of some man" (the "it" is ours). **For the blind read.**
- **0010 ⟦p6⟧ ⟦s15⟧** the quoted definition *Homo est quod …* (capital on the plate) behind a colon.
- **0010 ⟦p6⟧ ⟦s18⟧** *illa quam supra docuit Aristoteles nos admonens dixit*: Aristotle taken as subject of both verbs, "that which
  Aristotle taught above he stated, admonishing us".
- **0010 ⟦p7⟧ ⟦s4⟧** (lemma) *complectitur*: "embraces". **Departure from the glossary's *complecti* "to complex" (stint 2)**: here
  the word is about extension (animal comprehends more than man), not the joining of terms, and "complexes more" would mislead. Logged.

**Glossary additions** (from 187D; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *praeesse* | to be set over | 188A | species *solis individuis praesunt* |
| *consentire; dissentire* | to agree; to dissent | 191B / 188B | 7778 family |
| *extranee* | extraneously | 188D | lemma |
| *alienus; alienissime* | alien; most alienly | 190B / 189A | |
| *evenire* | to befall (with dative); to come about (impersonal) | 190A | as 0003/0005 |
| *accidere* | to happen to | 190D | kin to *accidens*; kept apart from *evenire* |
| *contingere* | to fall to | 190C | |
| *interimere* | to abolish | 192A | kept apart from *perimere* "destroy" and *interire* "perish" (stint 4) |
| *risibilis* | risible | 190B | |
| *consequentia* (neut. pl. of *consequens*); *consequens est* | consequents; it is consequent | 190B / 191B | the ruled noun *consequentia* stays "consequence" |
| *hoc aliquid; quale aliquid / quale quid* | this something; something of what quality | 194B lemma | 7773/7774 *hoc aliquid*; *quale* "of what quality" (§0) |
| *communitas* | community | 193B | 7777/7778 |
| *appellatio; nuncupatio* | appellation; naming | 193D / 192A | as stint 2 |
| *determinare; determinatio* | to determine; determination | 192A | |
| *conturbare; praemonere; suspicari; confiteri* | to trouble; to forewarn; to suspect; to confess | 192C–D | |
| *substantialis; substantialiter* | substantial; substantially | 192B | |
| *subdere; supponere* | to put under; to place under | 189C | *subjacere* "underlie" (stint 4) |
| *constare* (personal) | to stand | 189D lemma | impersonal *constat* "it is established" |
| *interrogatio; interrogare* | question; to ask | 189A | |
| *imago* | image | 190C | |
| *complecti* (extension) | to embrace | 194C lemma | departure, above |
| *accipiter; vultur* | hawk; vulture | 188B | |

**Persons.** *Porphyrius* Porphyry (his book on the five, 188A, given by its subject, not titled); *Aristarchus*; *Plato*; *Cicero*.

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nequaquam / impossibile* in 0009–0010 reread
against the English. No flip; nothing fired. Checked closely: 0009 ⟦p1⟧ s5 (*non quod omnes … sed quae*), s6, s11, s15 (*neque minus,
neque magis*); ⟦p3⟧ s2 (*nihil aliud … nisi*), s4 (*nihil convenienter unquam profert*), s5 (*nihil eorum quae non sunt*); ⟦p6⟧ lemma; ⟦p7⟧
s3–s5 (*omni et non soli*, *soli et non omni*), s9 (*non tamen vere propria*), s10, s12 (*neque ulli alii magis, neque ulli minus*),
s14–s19 (*Nunquam*, *non in ipsis sunt*, *nec eorum universalia*, *non etiam ut*), s20 (*rationem vero nunquam*), s25–s29; 0010 ⟦p1⟧
lemma (*nihil prohibet*, *impossibile est*, *non … neque*); ⟦p2⟧ s5 (*nequaquam*), s6–s8 (counterfactuals), s9–s10 (*non veniunt*, *non
perimunt*, *non vocamus*), s11–s13, s17 (*proprium substantiae non est non esse in subjecto*), s18, s20; ⟦p3⟧; ⟦p4⟧ s1–s4; ⟦p5⟧ s2; ⟦p6⟧
s2; ⟦p7⟧ s3–s4.

**placitum sites:** none in 0009–0010.

**Apparatus fired in 0009–0010:** none. 4 pending patches (P10–P13).

**verify-english 7769:** fails only on the missing chunks 0011–0044 (no other line).

**For the blind read:** 0010 ⟦p2⟧ ⟦s7⟧ / ⟦s8⟧ / ⟦s12⟧ bare counterfactuals (polarity-adjacent); 0010 ⟦p4⟧ ⟦s4⟧ *partes accidentium*;
0010 ⟦p6⟧ ⟦s12⟧ *cum sit gressibilis differentia*; 0009 ⟦p1⟧ ⟦s6⟧ anacoluthon; 0009 ⟦p3⟧ ⟦s3⟧ *interrogatus*; 0009 ⟦p7⟧ ⟦s9⟧ *consequentia*
"consequents"; 0010 ⟦p2⟧ ⟦s13⟧ *An magis* as a statement; 0010 ⟦p4⟧ ⟦s2⟧ subject-first; 0010 ⟦p6⟧ ⟦s18⟧ subject of *dixit*.

## Stint 6 (chunks 0011–0013; 194C *Postquam superius*–201B; 3,160 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections, the runbook's 1a–4b), `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–5 above, and 0009–0010 as
the style anchor.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 194D, 196A, 196B), corners first:
- **p100** (193/194) col. 194 from the paragraph *Postquam superius geminas dixit…* below the 194C lemma (owed by stint 5) to the foot;
  **p101** (195/196); **p102** (197/198); **p103** (199/200); **p104** (201/202) the top band of both columns (201A, 202A), the full-width
  *LIBER SECUNDUS* head and the prologue in the left column below it, 201B *Et si nos curae…ordinemque contexam.*
- Corners in all three copies: ours (col+7)/2 holds (p100–p104; p104's right corner worn "20+"). w2 (col+9)/2 holds: p101 = 193/194 …
  p105 = 201/202. w3 (col+13)/2 holds: p103 = 193/194 … p107 = 201/202. Candidates checked on both.
- **Foot notes: a checked zero** on all five pages (no number, asterisk or letter; each foot viewed whole; p104 carries the signature
  PATROL. LXIV. 7). No Greek; no figure.
- Plate reads: `data/briefs/7769-PLATE-READS-f.json`, one `"depth": "full"` entry per page (5).
- **Owed to stint 7: p104 below the prologue** (the *DE QUANTITATE* head at the foot of 201B, its lemma *Quantitatis autem…*, the rest of
  col. 201 and all of col. 202 below the head): chunk 0014. ⚑ **Heads-up for stint 7:** 0014's Latin carries **two `[0202B]` anchors**
  (*aliquam accipit [0202B] qualitatem* and *tribus constare dimensionibus [0202B] quam esse album*). The plate (ours p104) prints a B in
  the gutter at the first line below the head, between the columns, and a second B at col. 202 *sionibus quam esse album*, then D at
  *sumit intentionem*; I saw no C in col. 202. Not collated by me (not my range): stint 7 settles it at the plate (patch or crux).

The TEI matches the plate except P14–P18 (§2). Kept as printed, no marker:
- **Worn-mark rule** (RUN.md): 198C lemma *tamen modo differt . nam ea quae* (0012 ⟦p2⟧ ⟦s6⟧) and 198D lemma *autem falsa fit . similiter*
  (⟦s8⟧): low points with a space before and lower case after in the first printing; w2 p103 prints a comma at each and the TEI has
  commas. Read as worn commas; the English follows the TEI.
- 197D *aequaliter enim duplus est quaternarius : ad binarium* (0012 ⟦p1⟧ ⟦s10⟧): the colon is printed in both printings; kept (Pattern 8),
  "the quaternary: to the binary".
- 197A *qua propter* (0011 ⟦p4⟧ ⟦s3⟧, lemma, two words, both printings): construes as *quapropter*, "wherefore".
- 0011 ⟦p2⟧ ⟦s1⟧ (lemma) *primae enim substantiae quid erit contrarium, ut alicui homini vel alicui animali, nihil enim est contrarium*: no
  question mark in either printing (commas). Pattern 8: none supplied; "for what will be contrary to first substance, as to some man or to
  some animal, for nothing is contrary," reads as printed.
- Specks mid-sentence (195B *Qualitas.vero*, 196C *quantitatibus.consideratur*, 201A *èt*): nothing in w2 or the TEI; ignored.

**Markers: none.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

***placitum* (198D, 0012 ⟦p2⟧ ⟦s9⟧, lemma): "the tenet".** *si quis recipiat placitum et orationem susceptibilia esse contrariorum*, "if
anyone should admit that the tenet and the speech are susceptible of contraries". Rendered by sense, not "at / according to pleasure":
- the lemma treats two things throughout, speech and *opinio* (⟦s4⟧ *orationem et opinionem*, ⟦s8⟧ *Oratio autem et opinio*), and
  Boethius's exposition picks them up as *oratio et opinio* (⟦p3⟧ ⟦s7⟧, ⟦s14⟧; ⟦p4⟧). *placitum* is the lemma's word for the second of
  the pair: what is held. "Pleasure" makes the clause say nothing;
- "tenet" and not "opinion", so that the English shows a different Latin word from *opinio* (glossary "opinion") three sentences earlier.
  Not a legal sense. The only site in the work.

**Sense, as printed** (crux only):
- **0012 ⟦p2⟧ ⟦s9⟧** (lemma) *Quapropter quo admodum saltem substantiae proprium est, eo quod secundum mutationem suam captabilis est
  contrariorum*: *quo admodum* is two words in both printings (ours p102, w2 p103). Construed with *eo quod* as a correlative ("that
  whereby … is this, that"): "Wherefore that whereby, at least, it is quite proper to substance is this, that according to its own change
  it is apt to take contraries". *admodum* "quite". A run-together *quodammodo* ("in a certain way") is a possible reading; not adopted,
  since the printed words construe and the English does not mislead. **For the blind read.**
- **0012 ⟦p1⟧ ⟦s5⟧** *quaelibet illa substantia non dicitur magis et minus substantia*: the clause says "is not said more and less
  substance", and the next clause says Aristotle does *not* deny that man is more and less substance (*non dicit quoniam homo non est magis
  et minus substantia*). Both printings agree. Boethius's own point (⟦s6⟧) is "not more or less *man*"; *substantia* here seems to mean
  "this substance, as what it is". Rendered literally; no marker (no negation is at fault, and ⟦s6⟧ states the point at once).
  **Polarity-adjacent; for the blind read.**
- **0011 ⟦p1⟧ ⟦s1⟧** *et eas a maximae proprio substantiae separavit*: *maximae* agrees with *substantiae*: "from what is proper to the
  greatest substance" (§0 stint 4: *maximae substantiae* "greatest substances"). Not adjusted to "what is most of all proper".
- **0011 ⟦p1⟧ ⟦s7⟧** *talem scilicet quae individuis nominetur*: dative, "such, namely, as is named for individuals".
- **0011 ⟦p1⟧ ⟦s12⟧** *Qualem ergo substantiam monstrant secundae substantiae*: "a substance of a certain quality" (as 0010 ⟦p7⟧ *qualem quamdam
  substantiam*).
- **0011 ⟦p3⟧ ⟦s10⟧** *multae paucis* (feminine, agreeing with nothing; both printings): Pattern 9, "many to few".
- **0011 ⟦p4⟧ ⟦s1⟧** (lemma) *non quod substantia a substantia non sit magis et minus substantia*: *a* with the comparative is "than"
  (also 0012 ⟦p1⟧ ⟦s1⟧–⟦s3⟧ *magis … ab alia substantia*, *ab homine*, *ab animali*).
- **0012 ⟦p1⟧ ⟦s8⟧** *fit enim aliquoties bono melius et deterius, et calido ferventius et tepidius*: dative of reference, "for at times
  good becomes better and worse, and hot more fervid and more tepid".
- **0012 ⟦p1⟧ ⟦s7⟧** *conferatur … comparatus*: "brought together with … compared to", kept apart.
- **0012 ⟦p3⟧ ⟦s7⟧** the long *Si quis autem opponat …* period: protasis, the objector's case, a colon, then *videtur …*; kept as one
  sentence with the printed colons. Example propositions (*Cicero sedet*) unquoted (§1.3).
- **0012 ⟦p3⟧ ⟦s15⟧** *Ipse rursus adjecit.* closes with a full stop on the plate, not a colon: kept, "He himself has added again."
- **0013 ⟦p1⟧ ⟦s1⟧** *hoc est circa hoc esse opinionem vel orationem*: "that is, that the opinion or speech is about this".
- **0013 ⟦p1⟧ ⟦s4⟧** *nec quidquam in eis fit, atque evenit contrarium*: the *nec* is taken to govern both members ("nor does anything come
  about in them and a contrary befall them"); "and a contrary befalls" would assert what the sentence denies. **Polarity-adjacent; for the
  blind read.**
- **0013 ⟦p1⟧ ⟦s8⟧** *Sed si quis forsitan dicat cur … siccitatem.*: a protasis with no apodosis, printed as a sentence; kept as a fragment
  (cf. 0008 ⟦p5⟧ ⟦s11⟧).
- **0013 ⟦p1⟧ ⟦s10⟧** *ea contraria suscipere videntur substantiae quae sunt in ejus natura non insita*: plural *substantiae*, singular
  *ejus* and *suscipit*, as printed: "substances seem … its nature; otherwise it does not receive".
- **0013 ⟦p1⟧ ⟦s13⟧** *Frigus enim non suscipit*: *enim* where *vero* is expected; "For it does not receive cold", as printed.
- **0013 ⟦p2⟧** the bare anchor paragraph `[0201]` under the book head is carried as is (stint 1: plate order).
- **0013 ⟦p3⟧** (the Book II prologue, Boethius's consular preface): *elucubratae rei doctrina* "by the teaching of a thing worked out by
  lamplight"; *ego id saltem quod reliquum est … instruxero* "I at least, what remains, shall have instructed"; *ne hoc quidem ipsum
  consulis vacat officio* "not even this very thing is free of the office of a consul"; *Romani … fuerit moris* "it has always been of the
  custom of the Romans"; *propositi sententiam operis ordinemque contexam* "weave together the sense and the order of the proposed work".
  The head *LIBER SECUNDUS* "BOOK TWO." (§1.6).
- *hoc esse A quod B*: no instance in 0011–0013.

**Glossary additions** (from 194C; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *consequentia* (fem. noun, pl.) | consequences | 194C | *geminas … substantiae consequentias*; ruled noun. 198A *consequentia substantiae* (neut. pl. of *consequens*) "consequents" (stint 5) |
| *quale quiddam* | something of what quality | 194D | as *quale aliquid* (stint 5) |
| *terminare; terminatus* | to bound; bounded | 195A / 196B | *circa substantiam terminatur* "is bounded about substance"; *terminata quantitas* "bounded quantity"; *determinare* "determine" (stint 5) |
| *determinatus; definitus / diffinitus; indeterminatus; indefinitus* | determinate; definite / defined; indeterminate; indefinite | 195D / 196A / 196B | |
| *concludere; includere; claudere* | to enclose; to include; to shut in | 195C / 194D / 195A | kept apart |
| *communio* | communion | 195C | kept apart from *communitas* "community" (stint 5) |
| *inductio; sigillatim* | induction; one by one | 195D | |
| *suscipere* | to receive | 196D | as 0010 (7771); also of accepting a claim (198C *si quis hoc suscipiat*) |
| *recipere* | to admit | 197A | *non recipit magis et minus* "does not admit more and less"; *si quis recipiat* "if anyone should admit" |
| *susceptibilis; susceptivus; capax; captabilis* | susceptible; susceptive; capable; apt to take | 198B / 198D / 198B / 198D | kept apart (7777 *susceptibilis* "susceptible"; 7789 *capax* "capable") |
| *magis et minus; plus* | more and less; more | 196D / 197C | 7777 |
| *placitum* | tenet | 198D | by sense; above and the running list |
| *opinio; opinatio; opinari; putare; arbitrari* | opinion; opining; to opine; to think; to deem | 198B / 198C / 199B / 198C / 199B | |
| *mutatio; mutare; permutare; alterare* | change; to change; to change; to alter | 198C / 198C / 197D / 198C | §0 (*permutatio* "change") |
| *immutatus / impermutatus; immutabilis; immutabiliter* | unchanged; unchangeable; unchangeably | 199C / 199D / 200D | two Latin words, one English, logged |
| *movere; immobilis* | to move; immobile | 198C | *motus* "motion" (§0) |
| *transducere* | to carry over | 197C | |
| *opponere* (an objection) | to object | 199B / 200C | *opponuntur* of qualities (196A) "are opposed"; *opposita* "opposites" (§0) |
| *insistere* | to insist | 198B | |
| *studiosus; pravus* | zealous; depraved | 198B | was "virtuous"; harmonized at the fold to the work-wide ruling (*studiosus* "zealous", RUN.md 2026-12-20), 0012 ⟦p2⟧ ⟦s1⟧ ⟦s3⟧ ⟦s6⟧ (3 sites) |
| *candidus; candor; albus; albedo; niger; nigredo; nigrescere* | fair; fairness; white; whiteness; black; blackness; to grow black | 199A / 200A / 194D / 195A / 198B / 200A / 199A | |
| *sanus; sanitas; aeger; aegrotus; aegritudo; languor* | healthy; health; sick; ailing; sickness; languor | 198D / 198D / 198D / 201A / 198D / 200A | |
| *calor; frigus; calidus; frigidus; fervens; tepidus* | heat; cold; hot; cold; fervid; tepid | 196A / 196A / 196D / 198B / 197C | |
| *humor; humiditas; humidus; siccitas* | moisture; humidity; moist; dryness | 196A / 200D / 200C / 196A | kept apart |
| *substantialiter; extrinsecus; insitus* | substantially; from outside / outside; implanted | 200C / 200C / 200B | |
| *bicubitus; tricubitus* | two-cubit; three-cubit | 195D | lemma |
| *quaternarius; binarius; denarius; quinarius; duplum* | the quaternary; the binary; the denary; the quinary; the double | 197D | Boethius's arithmetical terms kept |
| *conjunctio* | conjunction | 197C | *sub eadem conjunctione* |
| *conferre; comparare* | to bring together; to compare | 197C | |
| *conticere* | to pass over in silence | 197D | |
| *repudiare; adhaerere* | to repudiate; to adhere | 200D | |
| *praeesse* | to be set over | 202A | as stint 5 |
| *otium; opera; respublica; dominatio; imperium; mores* | leisure; effort; commonwealth; dominion; empire; ways | 201B | the Book II prologue |
| *elucubrare* | to work out by lamplight | 201B | |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nondum* in 0011–0013 reread against the English. No
flip; nothing fired. Checked closely: 0011 ⟦p1⟧ s1 (*quod non sit in omni substantia*), s3, s5 (*non sunt unae, nec … non hoc aliquid
significavi, neque enim*), s9, s13–s14, s17 (*non tam plurima*), s20; ⟦p2⟧ lemma (*nihil … at vero nec … nec*, *Nisi quis forte*,
*nullum ulli*); ⟦p3⟧ s2, s5 (*sed non sunt*, *nihil quisquam*), s7 (*neque … nec … nec*, *cur non*, *nulla … cur … non sint*), s8, s10,
s13 (*non habent … nihil omnino impedit … proprium non esse … non habere*), s14, s16; ⟦p4⟧ lemma (*non quod … non sit*, *nec ipse seipso,
nec alter altero*, *nec recipit*); 0012 ⟦p1⟧ s1, s3 (*non hoc dicit, quoniam non inveniuntur*), s5 (above), s6 (*non est enim aliquis homo*
"no man is"), s7, s8 (*neque … neque*), s9–s10 (*non solum … non suscipiunt*), s12–s13 (*nondum*); ⟦p2⟧ lemma (*non habebit quisquam* "no
one will have", *non erit … neque*, *In nullis … nisi*); ⟦p3⟧ s2–s4, s6 (*Nulli … nisi*), s7 (*quod non sedet*, *non recipiunt*, *non
tamen*), s10 (*nihil passa*), s12–s14; ⟦p4⟧ lemma (*a nullo nec … nec* "neither … by anything"); 0013 s1 (*contrarii nullius … neque
enim*), s2–s4 (above), s8–s13, s15–s17; prologue *Nec male … merear*, *ne hoc quidem … vacat*, *quo minus*.

**placitum sites:** 198D only (decided above).

**Apparatus fired in 0011–0013:** none. 5 pending patches (P14–P18).

**verify-english 7769:** fails only on the missing chunks 0014–0044 (no other line).

**For the blind read:** 0012 ⟦p2⟧ ⟦s9⟧ *quo admodum … eo quod* construal and *placitum* "tenet"; 0012 ⟦p1⟧ ⟦s5⟧ *non dicitur magis et minus
substantia* (polarity-adjacent); 0013 ⟦p1⟧ ⟦s4⟧ *nec … atque evenit contrarium* (scope of *nec*); 0011 ⟦p2⟧ ⟦s1⟧ unpunctuated *quid erit
contrarium*; 0011 ⟦p1⟧ ⟦s1⟧ *a maximae proprio substantiae*; 0013 ⟦p1⟧ ⟦s8⟧ fragment; 0013 ⟦p1⟧ ⟦s10⟧ *substantiae … ejus*; 0012 ⟦p1⟧ ⟦s8⟧
*bono melius*.

## Stint 7 (chunks 0014–0016; 201C *DE QUANTITATE*–210B; 3,773 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections, the runbook's agent template), `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–6 above, and
0011–0013 as the style anchor. Chunk 0016 was taken as well (room to spare).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at the p104 gutter letters), corners first, in all three copies:
- **p104** (201/202) below the *LIBER SECUNDUS* head (owed by stint 6): the *DE QUANTITATE* head, the lemma and the rest of col. 201, and
  all of col. 202 below the head; **p105** (203/204); **p106** (205/206); **p107** (207/208); **p108** (209/210) col. 209 whole and col. 210
  to 210B *…quantitatum proprietas ingreditur.*
- Corners: ours (col+7)/2 holds (p104–p108; p104 right corner worn "20+", p108 left corner a broken "20S" = 209, the same in w3). w2
  (col+9)/2 holds: p105 = 201/202 … p109 = 209/210. w3 (col+13)/2 holds: p107 = 201/202 … p111 = 209/210.
- Ours is over-inked at the top of p105 (203A, 204A–B): those lines were read on w3 p108 (first printing) and w2 p106.
- **Foot notes: a checked zero** on all five pages (no number, asterisk or letter; each foot viewed whole). No figure.
- **Greek** 204A–B: λόγος, λόγος, λόγον, λόγον, λόγον, λόγος, read on w2 p106 (acute accents, as stint 1); TEI agrees; kept in the English as
  the Latin uses it.
- Plate reads: `data/briefs/7769-PLATE-READS-g.json`, one `"depth": "full"` entry per page (5).
- **Owed to stint 8: p108 right column below 210B**: the lemma *Amplius quantitati nihil est contrarium…* and the rest of col. 210
  (chunk 0017).

**The `[0202B]` finding (owed by stint 6).** Migne's first printing prints **B twice** in the p104 gutter (ours at 600 dpi and w3 p107) and
no C; the second printing (w2 p105) prints **C** at the second mark. The TEI reads the one shared mark as C for col. 201 and B for col.
202. The second `[0202B]` should be `[0202C]`: PENDING anchor patch **P19** (§2). Not edited here: the Latin and English chunks both
carry `[0202B]` twice, so verify passes, and the fold edits both together.

The TEI matches the plate except P19–P22 (§2). Kept as printed, no marker:
- **Worn-mark rule** (RUN.md): 210A *quod per se non est . secundum accidens est* (0016 ⟦p3⟧ ⟦s10⟧): a low point with a space before and lower
  case after on ours; w3 p111 and w2 p109 print commas; TEI comma; the English follows it. P22 (209C) is the case where the TEI keeps the
  first printing's point (§2, question).
- Specks: 206D *loco deesse; eo quod* (0015 ⟦p5⟧ ⟦s12⟧; w3 comma, TEI comma), 205A *movero ; caeteri* (0015 ⟦p1⟧ ⟦s14⟧; TEI comma).
- Broken sorts: 202A *Omnc* (TEI *Omne*), 201D *syl aba*, ours' blotted top of p105.
- 0015 ⟦p6⟧ ⟦s2⟧ (lemma) *quomodo positionem aliquam habebit, sed magis*: no question mark in any copy; none supplied (Pattern 8).

**Markers (1).**
- **210B, 0016 ⟦p3⟧ ⟦s13⟧** `[cj: *proprietas*; read *proprietates*, "the properties"]`. All three copies print *viam inveniendi quantitatum
  proprietas ingreditur* (ours p108, w2 p109, w3 p111). *proprietas* is a real word, so not E11 and not `[sic:]`; but as printed it is
  the nominative and so the subject of *ingreditur*: "the property of quantities enters upon the way of finding", which takes the act
  away from Aristotle, who is the subject of every verb of this kind in the passage (*transit*, *digerit*, *concludit*, *adjecit*), and
  leaves *inveniendi* with no object. *viam inveniendi quantitatum proprietates ingreditur* ("he enters upon the way of finding the
  properties of quantities") is what the next section does (the properties of quantity, *Amplius quantitati nihil est contrarium*).
  **For the blind read.**

**Sense, as printed** (crux only):
- **0014 ⟦p2⟧ ⟦s1⟧, ⟦s3⟧, ⟦s9⟧** *de quantitate … proposuerit / proposuit*: "put forward quantity" (*de* + the subject of a treatise, as
  ⟦s7⟧ *tractatus de quantitate* "the treatise on quantity").
- **0014 ⟦p2⟧ ⟦s8⟧** *id enim sumit intentionem quod potest sumere diminutionem*: *hoc esse A quod B*, subject-first: "for what can take
  diminution, that takes intension". *intentio* "intension" (C12 *intentio/remissio*).
- **0014 ⟦p2⟧ ⟦s12⟧** *alia modo partiamur* (feminine *alia* with *modo*; ours p104, w2 p105): Pattern 9, "in another way". *ut est:* "as
  is:" before the second division.
- **0014 ⟦p2⟧ ⟦s26⟧** *quod ex quantitatibus constat, id quantitatem esse quis dubitet?*: subject-first, "who would doubt that what consists
  of quantities is quantity?".
- **0014 ⟦p2⟧ ⟦s31⟧** *Sed si quis fortasse dicat …* a protasis printed as a sentence; the answer comes at ⟦s33⟧ *Illi dicendum est*. Kept as a
  fragment (as 0013 ⟦p1⟧ ⟦s8⟧).
- **0014 ⟦p2⟧ ⟦s34⟧** *si quis dicat, permutatis syllabis, quod est Cicero, ceroci*: "if anyone should say, with the syllables changed about,
  what is Cicero as *ceroci*".
- **0014 ⟦p2⟧ ⟦s36⟧–⟦s42⟧** Boethius speaks as the translator of the lemma: *hoc addidi* "I have added this" (the lemma's *Dico autem
  orationem cum voce factam*), *mendax translatio* "a lying translation", *transtuli* "I have translated". *translatio* here is his own
  translating, so "translation", not §0's "transference" (the metaphor sense); logged below. His re-quotations of his own lemma
  (⟦s37⟧ *Dico autem illam quae fit cum voce orationem*, ⟦s40⟧ *Dico vero …*) differ from the lemma's wording and are rendered as he gives
  them ("Now I mean that speech which comes about with utterance"), roman and unquoted. ⟦s40⟧ ends in a stray accusative
  (*praeter hanc solam quae fit cum voce orationem*), rendered "besides this speech alone which comes about with utterance".
- **0014 ⟦p2⟧ ⟦s42⟧** *etiam hoc quod Latinam orationem minus esset conveniens*: accusative where a dative is wanted; "this too, which was
  less fitting for Latin speech".
- **0014 ⟦p1⟧** (lemma) *Est autem discreta quantitas, ut numerus et oratio*: "Discrete quantity is, for example, number and speech"; *omnino
  autem non habeas … accipere* "thou canst not at all take" (*habere* + infinitive).
- **0015 ⟦p1⟧ ⟦s9⟧** *Corpus quoque solidum cum diviseris, duas … superficies facies, quae cum conjuncta sint atque indivisa, punctum quidem
  partium lineae intelligitur communis terminus*: the *quae* clause is left without its verb and the sentence turns back to the line's point,
  as printed (ours p105, w2 p106); the English keeps the anacoluthon. ⟦s10⟧ is verbless (*Linea vero superficiei, superficies autem solidi
  corporis*), kept.
- **0015 ⟦p1⟧ ⟦s6⟧** *quoddam parvissimum*: "a certain smallest thing" (the late superlative printed).
- **0015 ⟦p2⟧** (lemma) *Talium est autem et tempus et locus*: singular verb, "Of such things, moreover, is both time and place". Boethius
  re-quotes it twice in 0015 ⟦p3⟧ ⟦s9⟧ as *Sunt autem talium et locus et tempus* and *Sunt autem talium et tempus et locus*: rendered as he
  gives each ("And of such things are both place and time" / "… both time and place").
- **0015 ⟦p3⟧ ⟦s2⟧–⟦s3⟧** *res illa demonstrat, quod*: "that thing shows, that".
- **0015 ⟦p5⟧ ⟦s3⟧, ⟦s11⟧** *ne pereant* / *ut partes illae non pereant*: "that they do not perish" (the negative kept, not "that they
  perish").
- **0015 ⟦p5⟧ ⟦s12⟧** *Quod si quis dicat hanc rem loco deesse …* a protasis printed as a sentence; ⟦s13⟧ *Dicendum est* answers it. Kept.
- **0015 ⟦p5⟧ ⟦s14⟧** *cujus neque partes pereunt, et sibi … conjunctae sunt*: "whose parts do not perish, and are … conjoined to one another".
- **0015 ⟦p6⟧ ⟦s3⟧–⟦s4⟧** (lemma) *positionem vero non multum accipies* "but position thou wilt not much accept"; *sed et dictum est et non
  amplius sumi hoc*, elliptical, "but it both has been said, and this no longer to be taken"; *siquidem nihil permanent* (plural verb with
  *nihil*) "since nothing of them remains".
- **0016 ⟦p1⟧ ⟦s11⟧–⟦s12⟧** Boethius's gloss of the lemma's *non multum*: *penitus non accipias* "thou mayest utterly not accept it"; *Multum
  enim pro omnino videtur adjunctum, ac si diceret positionem vero non omnino accipies* "For 'much' seems to have been added for 'at all',
  as if he said, but position thou wilt not at all accept". *omnino* with the negative is "at all" here (so too 0014 ⟦p1⟧ ⟦s6⟧): "not
  altogether" would say position is partly accepted, the opposite of *penitus non*. **Polarity-adjacent; for the blind read.**
- **0016 ⟦p1⟧ ⟦s15⟧** Boethius's re-quotation *Sed dictum est, et non est ultra hoc sumi* differs from the lemma (*sed et dictum est et non
  amplius sumi hoc*); *est* + infinitive "it is not possible to take this any further" (as the lemma 0014 ⟦p3⟧ *est enim sumere* "it is
  possible to take").
- **0016 ⟦p1⟧ ⟦s16⟧** *nec ulla ratione poterit permanere*: "nor will it be able by any means to remain" (*ratio* in the idiom, by sense).
- **0016 ⟦p1⟧ ⟦s18⟧** *ut scindapsus nihil quidem significat*: the nonsense word is cited as a word, in quotation marks ("scindapsus"),
  unchanged.
- **0016 ⟦p1⟧ ⟦s25⟧** *si tamen oratio nihil significans dici possit, his dictis ipse concludit dicens*: one printed sentence (commas);
  "if, however, speech signifying nothing can be so called, with these things said he himself concludes".
- **0016 ⟦p3⟧ ⟦s1⟧** *Principaliter aliquid esse dicitur, quod per se tale est quale esse demonstratur*: subject-first, "What is through itself
  such as it is shown to be is said to be something principally". Likewise ⟦s7⟧ (*multum cursum illum dicat esse qui sit velocissimus*
  "that that running which is swiftest is much"), ⟦s9⟧ ×2 (*multum esse album quod in multa jaceat superficie* "what lies in much surface is
  much white"; *motum atque actionem multam quae …*), ⟦s10⟧ (*quod per se non est, secundum accidens est*).
- **0016 ⟦p3⟧ ⟦s3⟧** *Ergo quemadmodum … ; et dicitur …*: the *quemadmodum* clause has no main clause of its own; kept as printed. ⟦s4⟧'s list
  of quantities *per se* omits place (*linea, superficies, corpus, numerus, oratio, tempus*), as printed.
- **0016 ⟦p3⟧ ⟦s6⟧** holds two printed sentences (*…multum dicitur. [0209D] Actio quoque…*): the stamper did not split at the anchor;
  both stay inside ⟦s6⟧, anchor in place (as 0003 ⟦s94⟧). *multam aegritudinem* "a sickness much" kept literal (the word is the point).
- **0016 ⟦p3⟧ ⟦s9⟧** *proprio termino rationis includere*: "to include it within the proper term of an account" (*terminus* of a definition
  keeps "term"; see the glossary below for *communis terminus*).

**Glossary additions** (from 201C; one English each):
| Latin | English | first | note |
|---|---|---|---|
| ***communis terminus; terminus*** (of a continuum) | **common boundary; boundary** | 201C | **Departure from §0/stint 2 *terminus* "term"**: here the limit where the parts of a continuum meet (point, line, surface; *Lineae termini puncta sunt*), the geometric sense 7784 renders "boundary". "Common term" would read as logic. *terminus* of a definition keeps "term" (209D *proprio termino rationis*). |
| *particula* | particle | 201C | the lemma's word, kept apart from *pars* "part" |
| *copulare; conjungere; jungere; nectere; continuare* | to couple; to conjoin; to join; to knit; to continue | 201C / 201C / 203B / 207A / 206C | kept apart |
| *continuus; continuatio; continuatim; continentia* | continuous; continuation; continuously; contiguity | 201C / 202B / 207A / 206D | |
| *discretus; disgregatus; disjunctus; separatus* | discrete; sundered; disjoined; separated | 201C / 202D / 203B / 201C | *disgregare* "to sunder" (stint 2) |
| *positio* (of parts) | position | 201C | §0 "position" for the category, "positing" for names |
| *ad se invicem* | with respect to one another | 201C | "towards" reserved for *ad aliquid* (§0); "relation" reserved for *relatio* |
| *linea; superficies; planum; punctum* | line; surface; plane; point | 201C / 201C / 204C / 204C | |
| *corpus solidum; soliditas; crassitudo* | solid body; solidity; thickness | 204C / 205B | |
| *longitudo; latitudo; altitudo; dimensio; spatium* | length; breadth; height; dimension; space | 202A | |
| *praesens; praeteritum; futurum* | present; past; future | 205B | of time |
| *intentio; diminutio* | intension; diminution | 202D | C12 *intentio* "intension" |
| *afficere* | to affect | 202A | *afficitur qualitate* |
| *accipere* | to accept | 201D / 202A | as 0013 ⟦s14⟧; *suscipere* "receive", *recipere* "admit" (stint 6) |
| *constare ex* | to consist of | 201C | as 0000–0013 ("consist"); bare personal *constare* "to stand" (stint 5; 207C *positio … constat* "stands") |
| *quantum; multus, multum* | how much; much | 209A | §0 *quantum* "how much" |
| *per se; per accidens; secundum se* | through itself; through accident; according to itself | 209A | *secundum accidens* "according to accident" (§0) |
| *propriae quantitates; proprie* | proper quantities; properly | 209A | |
| *ordo; inordinatus* | order; unordered | 207D / 208D | |
| *cogitatio; ratiocinatio* | thought; reasoning | 204A | *animi cogitatio* "the thought of the mind" |
| *translatio; transferre* (translating) | translation; to translate | 204A / 204B | **Departure from §0 "transference / to transfer"** (the metaphor sense): here Boethius's own translating of Aristotle |
| *syllaba* | syllable | 201D | |
| *ternarius* | the ternary | 207D | with stint 6's arithmetical terms |
| *apponere* | to set beside | 203D / 204D | |
| *explicare; digerere* | to unfold; to set out | 204D / 206B | |
| *velocitas; velox* | swiftness; swift | 209D | |
| *modius; virgula; fistula* | peck; little rod; pipe | 205A / 204D / 208A | |
| *pelagus; fluvius; amnis; alluvio* | the sea; river; stream; flood | 208A–B | |
| *aes* | bronze | 205A | |
| *scindapsus* | "scindapsus" | 208C | the nonsense word, cited |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / minime / nunquam / nondum* in 0014–0016 reread against the
English. No flip; nothing fired on a negation (the one `[cj:]` above is not a negation). Checked closely: 0014 ⟦p1⟧ s5–s6 (*nullus est … ad nullum
… omnino autem non habeas*), s9–s10 (*ad nullum*, *Non enim est*); ⟦p2⟧ s1 (*ac non de qualitate*), s3 (*non omnis res*, *sub qualitatem vero
minime*, *qualitate vero nulla*, *non autem omnis res*), s8 (*nihil est contrarium … non recipit … nec quantitas recipit*), s12 (*alia non
gressibilia*), s14 (*et quae non haberent*), s17 (*nullo communi termino*), s20 (*nemo dubitat*), s21 (*non potest inveniri*), s22 (*nullus
inveniet*), s23 (*Nullus enim numerus*), s28–s29, s32 (*nihil significabit*), s33 (*sive nihil significent … nullus est*), s34–s36, s38–s42
(*nulla alia oratio … nequid deesset*); 0015 ⟦p1⟧ s5 (*divisa non esset*), s6 (*non possit*), s13–s14 (*non est*, *non moventur*, *non
omnia*, *nec granum*), s16 (*Non autem … nullaque res*), s17–s18 (*non erit pars*, *non erunt partes*); ⟦p4⟧ lemma (*ex non habentibus*);
⟦p5⟧ s2 (*nullam partium*), s3 (*ne pereant*), s4 (*non pereunt*), s6–s7, s11 (*non pereant*), s12 (*in loco non sit … non poterit*), s14
(*neque partes pereunt*), s15; ⟦p6⟧ lemma (*non poterit quisquam*, *neque illae*, *non enim permanent*, *non est permanens*, *non multum*, *non
amplius*, *non erit*, *nihil permanent*); 0016 ⟦p1⟧ s1 (*nullam positionem*), s2–s5 (*nec partes*, *non est ex iis*, *nec vero possis*, *nihil
horum*, *neque … nec*, *non permanent*, *non dicitur*), s6 (*in nulla unquam statione*, *non permanent*, *non dicitur*), s7, s10, s11–s12
(above), s13 (*cum nondum … permista est*), s14 (*nec … nec … nec cum*), s15 (*non est ultra*), s16 (*nec ulla ratione*, *non possunt*), s17,
s18 (*nihil significet, nec ordinem*, *nihil quidem*, *nulla est … nihil interest*), s19–s20 (*nec ordo*, *dici non potest quae nihil*, *nulla
est oratio, quae ordinem non habeat*), s24–s25; ⟦p2⟧ lemma (*neque enim horum singulum*, *aliorum vero nihil*); ⟦p3⟧ s2 (*non per se*, *color
non est*), s5–s6 (*non per se*, *non idcirco quod*, *non quoniam*, *non secundum se*, *non per se, nec principaliter*), s7 (*non utitur*), s8
(*non quantitas … non quanti*), s9 (*non per se*), s10 (*per se non est*, *non per se*), s12 (*non sunt*).

**placitum sites:** none in 0014–0016.

**Apparatus fired in 0014–0016:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (210B) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`. 4 pending
patches (P19 anchor, P20–P22 punctuation).

**verify-english 7769:** fails only on the missing chunks 0017–0044 (no other line).

**For the blind read:** 0016 ⟦p3⟧ ⟦s13⟧ *proprietas* cj; 0016 ⟦p1⟧ ⟦s11⟧–⟦s12⟧ *non multum* / *non omnino* "at all" (polarity-adjacent); 0015
⟦p1⟧ ⟦s9⟧ anacoluthon; 0014 ⟦p2⟧ ⟦s8⟧ *id … quod* subject-first; 0014 ⟦p2⟧ ⟦s34⟧ *quod est Cicero, ceroci*; 0014 ⟦p2⟧ ⟦s42⟧ *Latinam orationem …
conveniens*; 0015 ⟦p6⟧ ⟦s4⟧ lemma ellipsis *et non amplius sumi hoc*; 0016 ⟦p3⟧ ⟦s3⟧ no main clause; 0016 ⟦p1⟧ ⟦s25⟧ *si tamen … his dictis*;
0016 ⟦p3⟧ ⟦s6⟧ P22 comma (if the orchestrator rules for the point).

## Stint 8 (chunks 0017–0019; 210B *Amplius quantitati*–219C; 4,178 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections incl. E11, Patterns 7, 8, 8b, 9, 18, the runbook's 1a′–4b), `translate/boethius-c13/RUN.md`, §0–§2
and stints 1–7 above, and 0014–0016 as the style anchor. Chunk 0019 was taken as well (room to spare).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at the 210B lemma line ends, 211B *est Linea*, the 211D column foot,
the 212B Greek and 218A *ad genitivum*), corners first, in all three copies:
- **p108** (209/210) col. 210 from the lemma *Amplius quantitati nihil est contrarium…* (owed by stint 7) to the foot; **p109** (211/212);
  **p110** (213/214); **p111** (215/216); **p112** (217/218); **p113** (219/220) col. 219 to 219C *…probat exemplis; ait enim.*
- Corners: ours (col+7)/2 holds (p108–p113). w2 (col+9)/2 holds to p112 (= 215/216); **w2 has no leaf for 217/218**; w2 p113 = 219/220
  ((col+7)/2 from there, as stint 1). w3 (col+13)/2 holds (p111 = 209/210 … p116 = 219/220). **For p112 (217/218) the second witness is
  w3 p115**, which is the same (first) printing; there was no candidate on that page that needed the other printing.
- **Foot notes: a checked zero** on p108–p112 (no number, asterisk or letter; each foot viewed whole). p113's foot is stint 9's.
- **Greek** 212B σχέσεις: acute on the first ε, read at 600 dpi on ours and w3 p112 (w2 p110 clips the right margin there and shows
  nothing); agrees with the TEI; kept in the English as the Latin uses it.
- No figure.
- Plate reads: `data/briefs/7769-PLATE-READS-h.json`, one `"depth": "full"` entry per page (6).
- **Owed to stint 9: p113 below 219C**: the lemma *Ad aliquid ergo sunt quaecunque id quod sunt aliorum…* and the rest of col. 219, all of
  col. 220, and p113's foot (chunk 0020).

The TEI matches the plate except P23–P26 (§2). Kept as printed, no marker:
- **210B lemma *Nisi forte qui*** (0017 ⟦p1⟧ ⟦s2⟧): the first printing has a remnant after *qui* at the damaged margin (ours and w3, unread);
  w2 p109 prints *quis*. *qui* construes (the indefinite after *nisi*), so no patch: "Unless perhaps one should say". Boethius re-quotes
  it *Nisi multa paucis dicat quis* (0018 ⟦s7⟧).
- **Worn-mark rule** (RUN.md, extended): 212D lemma *mundi sit . videntur* (0017 ⟦p3⟧ ⟦s1⟧) and 213D *mons semper magnus . semperque*
  (0018 ⟦s19⟧): a low point with lower case after on the first printing; w2 p110 / p111 a comma; the TEI has a comma at each and the English
  follows it.
- **Specks**: 218A *ad genitivum; secunda* (0019 ⟦s29⟧) reads as a semicolon on ours at 600 dpi, but w3 p115 (the same printing) prints a
  clean comma: a speck over a comma; TEI comma kept. 211D column foot *habere contrarium,* (comma; TEI comma).
- **Press variant**: 211D *cui si quis dicat* (first printing; w2 *qui*); the TEI follows the first printing.
- **Broken sorts**: 213A *poss : esse* (TEI *posse*), *piures* (p110, TEI *plures*), 216B *simi'e* (TEI *simile*); the TEI already reads
  them.

**Markers: none.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

**Sense, as printed** (crux only):
- **0017 ⟦p1⟧ ⟦s2⟧** (lemma) *eo quod hoc quidem sui generis majus sit, illud vero minus sui generis*: "greater within its genus … less
  within its genus" (genitive of the class compared within). *milium* "millet" (a grain of it, as 0018 ⟦s20⟧ *grana milii*).
- ***plures*** (0017 ⟦p1⟧ ⟦s3⟧; 0018 ⟦s11⟧, ⟦s21⟧): "many" where it stands alone (*in vico plures homines esse dicimus*), "more" with the
  comparative (*cum tamen sint eis multo plures* "although there are many more in it"; *cum sint plures* "although there are more").
  *multos* "many" too: the lemma pairs them, and the English cannot keep three words apart without "more men in a village" reading as a
  comparison the Latin does not make.
- **0017 ⟦p1⟧ ⟦s7⟧, 0018 ⟦s33⟧** *ad hoc quidem parvum, ad aliud vero … magnum*: "small to this, but to another … great". "Towards" is kept
  for *ad aliquid* and the relatives' *dicitur ad* (0019 ⟦s10⟧ *dicitur enim ad servum* "he is said towards a slave"); *se habere ad*
  stays "disposed to" (stint 4).
- **0017 ⟦p2⟧ ⟦s1⟧** *quae alicujus termino numeri coercetur*: "confined by the boundary of some number" (*terminus* of a limit, stint 7;
  *terminare* "to bound", stint 6). *coercere* "to confine" (7789). Likewise *terminos mundi* "the boundaries of the world" (0017 ⟦p3⟧,
  0018 ⟦s1⟧–⟦s2⟧) and *terminum medietatis* "the boundary of its middle" (0017 ⟦p2⟧ ⟦s24⟧).
- **0017 ⟦p2⟧ ⟦s3⟧** *haec sibi Aristoteles opponit*: "Aristotle objects these to himself" (*opponere* of an objection, stint 6).
- **0017 ⟦p2⟧ ⟦s4⟧** *considerandum est Linea quidem contrario caret*: no point between *est* and *Linea* in either printing (ours p109
  at 600 dpi, broken t; w2 p110), and the TEI agrees. Pattern 8: none supplied. The English runs on as printed, "…or which have them
  Line indeed lacks a contrary", the capital marking where Migne's sentence turns. The stamper left both inside ⟦s4⟧.
- **0017 ⟦p2⟧ ⟦s9⟧** *quae contraria esse quis dubitat?*: "which who doubts to be contraries?" (the relative-interrogative kept).
- **0017 ⟦p2⟧ ⟦s10⟧–⟦s11⟧** *refellitur* "he is rebutted", *refutabitur* "he will be refuted": two verbs in two sentences, kept apart.
- **0017 ⟦p2⟧ ⟦s22⟧** *Herminius*: the Peripatetic whose established English name is **Herminus** (names ruling, C12/§0 "Persons"). Rendered
  "Herminus". ⚑ Orchestrator: confirm (the Latin form differs by a syllable, not by spelling only, as *Scevola*/*Scaevola* did).
- **0017 ⟦p2⟧ ⟦s23⟧** *Est enim res sursum atque deorsum, non est autem idem esse aliquid loci, quod locum*: "For up and down is a thing,
  but to be something of place is not the same as to be place"; *loci enim est positio in loco* "for of place is position in place".
- **0017 ⟦p2⟧ ⟦s26⟧** *quod esse contrarium longissime distare diffiniunt*: "they define that to be contrary is to be most far distant";
  *distare* "to be distant", *a se longe disjuncta* "far disjoined from one another" (*disjunctus*, stint 7).
- **0018 ⟦p1⟧ ⟦s2⟧** *ex hac igitur loci contrarietate et caetera definita esse contraria sic demonstrat*: "he thus demonstrates that the rest
  too have been defined to be contraries".
- **0018 ⟦s4⟧** *Sed quoniam ne ordo … impediretur, idcirco … adjecimus, et quaedam in medio praetermissa sunt, rursus … redeamus*: the
  *quoniam* clause takes in both members and the main verb is *redeamus*; kept as one printed sentence.
- **0018 ⟦s6⟧** *sed quaedam cum sint indefinita, nec quantitates et contraria videantur, haec rursus adjecit*: printed so in all three copies
  (ours p110, w2 p111, w3 p113). Construed with *nec* going with *sint* ("since certain things are indefinite, and not quantities, and seem
  to be contraries"), which is the argument (0017 ⟦p2⟧ ⟦s3⟧ *quae videntur esse contraria … dicens non esse quantitates*). The other
  construal ("and seem neither quantities and contraries") would deny what 0017 ⟦p2⟧ ⟦s3⟧ and 0018 ⟦s13⟧ (*dant imaginem contrarietatis*) assert.
  The printed words construe, so no `[cj:]`. **Polarity-adjacent; for the blind read.**
- **0018 ⟦s10⟧** *nunquam mons quidem aliquando parvus, milium vero nunquam magnum diceretur*: both *nunquam* and *aliquando* printed (p110);
  "a mountain would never indeed at any time be called small, and millet never be called great". No double negative: the second *nunquam*
  governs the second member.
- **0018 ⟦s13⟧** *Quemadmodum diffinitae quantitates contrariis non tenentur, ipse superius comprobavit*: *quemadmodum* "how" (an indirect
  question, object of *comprobavit*). *contrariis teneri* "to be held by contraries".
- **0018 ⟦s24⟧** *ut tres, duo, quatuor, lineam, superficiem, magnum parvumque, multa et pauca, a quantitatis divisione disjuncta sunt*:
  the list of proper quantities runs straight on into the new subject (*magnum parvumque …*) with only a comma, as printed (p110); kept so.
  *consistit* (impersonal) "it stands firm".
- **0018 ⟦s26⟧** *quomodo huic aliquid erit contrarium.*: a point, not a question mark, on the plate and in the TEI (0017 ⟦s6⟧ has the
  question mark); kept (Pattern 8).
- **0018 ⟦s38⟧** *Constat hoc et immutabile in propria ratione consistit*: "This is established, and consists unchangeable in its own account".
- **0018 ⟦s46⟧** *Nam si parvum magno est contrarium, eadem vero res … comparata.*: a protasis printed as a sentence; kept as a fragment
  (cf. 0014 ⟦p2⟧ ⟦s31⟧).
- **0018 ⟦s49⟧** *fastidio sit potius quam doctrinae*: double dative, "be a matter of distaste rather than of teaching".
- **0018 ⟦p2⟧** (lemma) *nihil enim magis tria dicentur quam quinque*: "for in nothing more will three be said than five" (*nihil magis*, as
  stint 4); *nec … magis et minus omnino dicitur* "nor … is more and less said at all" (*omnino* with the negative, stint 7).
- **0018 ⟦p3⟧ ⟦s7⟧** *Cujus enim esset alterius non suscipere magis et minus, tunc dixit cum de substantia disputaret*: "For of what other
  thing it would be not to receive more and less, he said then, when he was disputing about substance" (an indirect question: he said
  then whose property it was).
- **0018 ⟦p3⟧ ⟦s8⟧** *ad maxime propria solita constituendi ratione regressus est*: "he has gone back to the things most of all proper, by his
  accustomed reason of constituting".
- **0018 ⟦p4⟧ ⟦s1⟧, ⟦s5⟧** (lemma) *Proprium autem maximae quantitatis est* / *quantitatis maximae est proprium*: *maximae* is printed in both
  sentences (p111, both printings), agreeing with *quantitatis*: "a property of the greatest quantity". Rendered literally, as stint 6
  rendered *a maximae proprio substantiae* (0011 ⟦p1⟧ ⟦s1⟧). The sense wanted is the adverb ("most of all a property of quantity"), which
  Boethius himself uses one sentence earlier (0018 ⟦p3⟧ ⟦s8⟧ *ad maxime propria*) and glosses at 0019 ⟦s1⟧ (*Quantitatis proprium
  apertissime designat*). Printed twice, construes, not a negation: no marker. **For the blind read** (and for the orchestrator, since
  "the greatest quantity" will puzzle a reader; a `[cj:]` with *maxime* would have Boethius's own adverb behind it).
- **0018 ⟦p4⟧ ⟦s4⟧** (lemma) *non multum videbitur … non multum dicitur*: "will not much seem … is not much called" (stint 7's *non multum*
  "not much"; Boethius has not glossed it here).
- **0019 ⟦p2⟧** *DE RELATIVIS.*: "ON RELATIVES.", italic as the Latin carries it until P26 is ruled.
- **0019 ⟦p3⟧** (lemma) *quaecunque hoc ipsum quod sunt aliorum esse dicuntur*: "whatever are said to be, this very thing which they are,
  of others" (the clause kept between commas so that "of others" stays with *dicuntur esse*); *ut majus id quod est alterius dicitur*
  "as the greater is said to be that which it is of another". Boethius's re-quotations (0019 ⟦s4⟧, ⟦s6⟧, ⟦s25⟧) drop *esse* and are rendered
  as he gives them.
- **0019 ⟦p4⟧ ⟦s3⟧** *ideo quantitate finita de relatione, proposuit*: the printed comma before *proposuit* kept ("about relation, he put it
  forward").
- **0019 ⟦p4⟧ ⟦s4⟧** *hoc monstrat, quod non sicut quantitas per se et singulariter intelligi potest, eodem quoque modo substantia …, sicut per
  se constat, ita etiam … intelligitur: sic ad aliquid per se et singulariter capi intellectu non potest*: the *non* before *sicut* and the
  *non potest* of the main clause are both printed (p112); rendered literally ("not as quantity can be understood …: so towards something
  cannot be grasped"). The sense is plain (relatives, unlike the other predicaments, cannot be grasped singly); the doubled negative does
  not flip it. **Polarity-adjacent; for the blind read.**
- **0019 ⟦p4⟧ ⟦s6⟧** *relativorum intelligentiam* "the intelligence of relatives" (tier ruling *intelligentia* "intelligence").
- **0019 ⟦s16⟧–⟦s18⟧** the grammatical examples *dominus servi dominus*, *servus domini servus*, *pater filii pater* …: the Latin has no
  verb in these; the English supplies "is" once in each ("the master is master of a slave"), as the later examples print *est* (*sensus
  sensibilis rei sensus est*, ⟦s25⟧). *magister/discipulus* "teacher/pupil", kept apart from *dominus/servus* "master/slave" (0001 *servus*
  "slave"). *Eodem quoque modo sese habet* "In the same way too is disposed:".
- **0019 ⟦s22⟧** *at si convertas, fiet.*: the point is printed after *fiet* (p112), and ⟦s23⟧ gives the converted form; "it will become."
  kept with its stop.
- **0019 ⟦s24⟧, ⟦s26⟧, ⟦s29⟧** *casus septimus*: "the seventh case" (Boethius's name for the ablative), kept.
- **0019 ⟦s30⟧–⟦s31⟧, ⟦s24⟧** *duplum … medium* and *dimidium*: both "the half" (two Latin words, one English, logged; *medium* "middle"
  would make *duplum medii* nonsense).
- **0019 ⟦p5⟧** (lemma) *ut habitus, affectus, scientia, sensus, positio*: *affectus* (noun) "affect", kept apart from *affectio* "affection".
- **0019 ⟦p6⟧ ⟦s3⟧** *Idem vero est affectio quod dispositio*: *idem … quod* "the same as", not the *hoc esse A quod B* idiom.
- **0019 ⟦p6⟧ ⟦s17⟧–⟦s19⟧** *calens* "the warm" (and *caleat* "is warm"), kept apart from *calidus* "hot" (stint 6): ⟦s19⟧ *calens calore fit
  calidum* "the warm becomes hot by heat" turns on the pair.
- **0019 ⟦p6⟧ ⟦s25⟧** *vel quomodolibet, aliter ad aliud* (comma printed) and *jam diximus nunc quid sit; quod ait …* (no stop after
  *diximus*): both as printed (p113, TEI agrees); "we have already said now what it is; what he says, … must be inquired into".
- *hoc esse A quod B*: no instance in 0017–0019.

**Glossary additions** (from 210B; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *magnus; parvus; magnitudo; parvitas* | great; small; magnitude; smallness | 210B / 213D | as 0011 "great or small" |
| *multa; pauca* | many; few | 210B | *plures* "many" / "more" by construction (above) |
| *bicubitum; tricubitum* | two-cubit; three-cubit | 210B | as 0005, 0011 |
| *milium* | millet | 210B | *grana milii* "grains of millet" |
| *mons; collis* | mountain; hill | 210B / 213D | *Atlas* (*Atlantis altitudo*) |
| *vicus; civitas; domus; theatrum* | village; city; house; theatre | 210B | |
| *relatio; relativus; relative* | relation; relative; relatively | 210B / 216D / 218D | §0 |
| *habitudo* | habitude | 212B | 7789/7777/7781 (glossary of record); kept apart from *habitus* "habit" and *relatio* "relation" |
| *σχέσεις* | σχέσεις | 212B | Greek kept as printed |
| *coercere* | to confine | 211A | 7789 |
| *refellere; refutare* | to rebut; to refute | 211C / 211D | kept apart |
| *occurrere* | to meet (an objection) | 211C | *illud occurrit* "this comes to meet it" (213C) |
| *astruere* | to establish | 211B | |
| *rectitudo; curvitas; rectus; curvus* | straightness; curvature; straight; curved | 211B | |
| *lenis; asper; lenitas; asperitas* | smooth; rough; smoothness; roughness | 211C | |
| *corporalis; incorporalis* | corporeal; incorporeal | 211D | *incorporalitas* "incorporeality" (stint 4) |
| *lucidus; obscurus; lumen; obscuritas* | bright; dark; light; darkness | 211D | |
| *metiri* | to measure | 212A | *mensura* "measure" |
| *prolatio; proferre* | proffering; to proffer | 212A | as stint 2 |
| *sursum; deorsum* | up; down | 212A | |
| *distare; distantia; longe; longissime* | to be distant; distance; far; most far | 212C | |
| *convexitas; ambitus; vertigo* | convexity; circuit; whirling | 212C / 212B / 212D | *ordinata vertigo* "ordered whirling" (of the stars) |
| *medietas; medium* (place) | middle; the middle | 212C | *medium* "half" in the relatives (below) |
| *aequatio* | equating | 213C | with *comparatio* "comparison" |
| *inductio* | induction | 213D | as stint 6 |
| *consistere* | to consist; (impersonal) to stand firm | 214A | *constare* personal "to stand", impersonal *constat* "it is established" (stint 5) |
| *validus; firmus* | valid; firm | 214B / 215B | *validissimo argumento* "by a most valid argument" |
| *iteratio; fastidium* | iteration; distaste | 215B | |
| *aequalis; inaequalis; aequalitas; inaequalitas; aequaliter* | equal; unequal; equality; inequality; equally | 215D / 216B | tier |
| *similis; dissimilis; similiter* | like; unlike; alike / likewise | 216A | |
| *accommodatio; accommodatus; applicatio* | accommodation; accommodated; application | 216C / 218B | |
| *usurpatio* | usage | 216C | *recta nominis usurpatio* "the right usage of the name" |
| *perficere* | to accomplish | 216C | |
| *perdiscere* | to learn thoroughly | 216C | |
| *tractatus* | treatise | 216D | as 0014 |
| *dominus; servus; magister; discipulus; pater; filius* | master; slave; teacher; pupil; father; son | 217A / 217D | 0001 *servus* "slave" |
| *singulariter; simplicitas; pluralitas* | singly; simplicity; plurality | 217A / 217B | |
| *subsistere* | to subsist | 217B | *subsistentia* "subsistence" (stint 4) |
| *casus* (grammatical); *genitivus; nominativus; septimus casus* | case; genitive; nominative; the seventh case | 217C | §0/stint 2 |
| *conversio* | conversion | 218A | *convertere* "to convert" (§0) |
| *aptari* | to be fitted | 218A | |
| *duplum; dimidium; medium* | double; half; half | 216D / 218B | two Latin words one English, logged above |
| *affectus* (noun) | affect | 218B lemma | kept apart from *affectio* "affection" (§0) |
| *mobilis; permutabilis; immutabiliter* | mobile; changeable; unchangeably | 218B / 218C | *immutabilis* "unchangeable" (stint 6) |
| *accessio* | accession | 218C | |
| *inveteratus* | inveterate | 218C | |
| *inficere; fuscus* | to dye; swarthy | 218C | *fuscior* "swarthier" |
| *calere; calens* | to be warm; the warm | 218B / 219A | kept apart from *calidus* "hot" (stint 6) |
| *collocatio; collocare* | placing; to place | 218D | |
| *statio; sessio; inclinatio; accubatio; accubitus; accumbere* | standing; sitting; inclining; reclining; recumbency; to recline | 218D / 219B | *accubatio* and *accubitus* kept apart |
| *habilis* | habile | 219A | kept visibly kin to *habitus* and *haberi* ("what can be had"), which is Boethius's point |
| *documentum* | proof | 218D | *documento fuit* "served as a proof" |
| *dispar* | disparate | 219B | *disparibus vocabulis* "with disparate words" |
| *continens* (of the work) | connected | 216D | kept apart from *continuus* "continuous" and *continentia* "contiguity" (stint 7) |
| *continuo* (adverb) | forthwith | 216D | |
| *textus* | text | 217C | |

**Persons.** *Herminius* Herminus (above, question); *Plato* (the definition of relatives, 217C); *Atlas* (the mountain, 213D).

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / minime / nunquam / nondum / ne* in 0017–0019 reread against the
English. No flip; nothing fired. Checked closely: 0017 ⟦p1⟧ s1 (*nihil est contrarium* ×3), s2 (*Nisi forte*, *nihil … nunquam*), s4 (*non
significat*), s5 (*sive non ponat, nihil*), s6 (*non potest*), s9 (*nihil … nullus … nec … nihilque*), s11 (*non est igitur … nec*), s12
(*non relativorum … nihil*); ⟦p2⟧ s2 (*nulla ulli … neque … sicut neque … nec … nec*), s3, s4 (*non est hoc proprium … non habere*, *non enim
omnis*, *non habeant*, *non est*), s5–s7 (*Non enim in eo …*, *non lineae*, *non in eo quod quantitas*, *non secundum quod lineae*), s8–s11
(*nec superficies*, *non esse contraria*, *non secundum quantitatem*, *nec corpori quidquam*, *non secundum contrarietatem*), s13–s19 (*Nec
tempori*, *neque … neque*, *non habet*, *quod non est*, *non secundum id* ×2, *non esse contraria … non sunt, nec ullus*), s21–s23 (*non esse
quantitatis*, *non esse loca*, *non est autem idem … positio non est*), s24 (*nihil … nisi*), s26 (*non ob aliam causam … nisi*); 0018 ⟦p1⟧ s4
(*ne ordo … impediretur*), s6 (*nec quantitates*, above), s8, s10 (above), s12–s15, s18–s19 (*non ad … nunquam*), s24–s28 (*nihil ad aliud*,
*non quantitates*, *nihil illis … non est sumere*, *nihil … nisi soli*, *non tenentur*), s29 (*nec … non dicitur … nec*), s31, s34 (*non
suscipit … nullus … nec … nihilque*), s36–s39 (*non posse*, *non eodem tempore*, *fieri nequit*), s43–s48, s49 (*ne … fastidio sit*); ⟦p2⟧
lemma (*neque … neque … nihil … magis … nec … neque … nec … non suscipit*); ⟦p3⟧ s1–s8 (*non sit*, *cur tamen non sit*, *nullus … nec … nec*,
*non est magis homo, nec minus*, *hoc non est*, *non esse hoc proprium*, *non suscipere*, *nunquam*); ⟦p4⟧ lemma (*non sunt*, *non multum* ×3);
0019 ⟦p1⟧ s4 (*non est facile*, *non dicuntur*), s5 (*nondum*), s6 (*minime … non*), s7 (*non utitur*), s9 (*non dicitur, ita nec … nisi*);
⟦p4⟧ s4 (above), s5 (*nihil … si … desit*), s6 (*non potest*, *non dixit*, *non in simplicitate*, *non esse … sine*), s9–s11 (*nihil interest*,
*nihil sit … non est … non posse*), s19, s24, s26 (*non patitur*), s27 (*non eadem ratione, nec*); ⟦p5⟧ lemma (*non aliud*); ⟦p6⟧ s3 (*ne …
error*), s4 (*non facile*), s6 (*non autem omnis*), s7 (*ne multa*, *non similiter*).

**placitum sites:** none in 0017–0019.

**Apparatus fired in 0017–0019:** none. 4 pending patches (P23–P25 text and punctuation; P26 the *DE RELATIVIS* head).

**verify-english 7769:** fails only on the missing chunks 0020–0044 (no other line).

**For the blind read:** 0018 ⟦p1⟧ ⟦s6⟧ *nec quantitates et contraria videantur* (construal; polarity-adjacent); 0018 ⟦p4⟧ ⟦s1⟧/⟦s5⟧ *maximae
quantitatis* "the greatest quantity"; 0019 ⟦p4⟧ ⟦s4⟧ *non sicut … non potest* (polarity-adjacent); 0018 ⟦s10⟧ *nunquam … aliquando … nunquam*;
0018 ⟦p3⟧ ⟦s7⟧ *Cujus enim esset alterius*; 0017 ⟦p2⟧ ⟦s4⟧ unpunctuated *est Linea*; 0017 ⟦p2⟧ ⟦s23⟧ *Est enim res sursum atque deorsum*; 0018 ⟦s24⟧
run-on list; 0019 ⟦s16⟧–⟦s18⟧ copula supplied in the examples; 0019 ⟦s25⟧ *jam diximus nunc quid sit*; 0017 ⟦p1⟧ ⟦s2⟧ *qui* (w2 *quis*).

## Stint 9 (chunks 0020–0022; 219C *Ad aliquid ergo sunt*–229A; 4,321 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections incl. E11, Patterns 7, 8, 18), `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–8 above, and
0017–0019 as the style anchor. Chunk 0022 was taken as well (room to spare).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at the 223C lemma punctuation), corners first:
- **p113** (219/220) from the lemma *Ad aliquid ergo sunt quaecunque…* (219C, owed by stint 8) to the foot of col. 219, and all of col. 220;
  **p114** (221/222); **p115** (223/224); **p116** (225/226); **p117** (227/228); **p118** (229/230) col. 229 from the head to the end of the
  229A lemma *…simul cum scibili scientiam esse factam.*
- Corners: ours (col+7)/2 holds (p113–p118; p114 right, p116 left and p118 left corners worn). w2 (col+7)/2 holds (p113 = 219/220, p114,
  p115, p116, p117, p118 = 229/230). w3 (col+13)/2 holds (p119 = 225/226, p120 = 227/228).
- Ours is smeared (a doubled impression) at the head and foot of col. 227 and at the head of col. 229; **w3 p120 carries the same smear**
  (it is in the first printing, not in our photograph). Those lines were read on ours and w3 together and on w2 p117.
- **Foot notes: a checked zero** on p113–p117 (no number, asterisk or letter; each foot viewed whole). p118's foot is stint 10's.
- No Greek; no figure; no *placitum*.
- Plate reads: `data/briefs/7769-PLATE-READS-i.json`, one `"depth": "full"` entry per page (6; p118 partial).
- **Owed to stint 10: p118 below the 229A lemma** (the paragraph *Proposuit non in omnibus relativis esse hoc…*, the rest of col. 229),
  **all of col. 230, and p118's foot**: chunk 0023 (which also carries f02/f03, p119).

The TEI matches the plate except P27–P28 (§2). Kept as printed, no marker:
- **Worn-mark rule** (RUN.md, extended): 221D lemma *duplex . nec talium ullum* (0020 ⟦p5⟧ ⟦s2⟧), 222D *ad secundam . secunda* (0020 ⟦p8⟧
  ⟦s4⟧), 223C lemma *remus remitae rei remus . aut* (0021 ⟦p1⟧ ⟦s6⟧, 600 dpi): a low point in the first printing with lower case after; w2
  p114 / p115 a comma at each; the TEI has commas; the English follows them.
- 223C lemma *aliter : nomen* is a colon at 600 dpi (TEI colon).
- Specks over commas: 227B *bipes; idem*, 227C *referatur; pereatque* (ours; w3 p120 commas; TEI commas).
- Band letters agree with the TEI on every page (223B: the gutter B stands at the lemma line *signat, ut ala si assignetur avis*).

**Markers (1).**
- **225B, 0021 ⟦p3⟧ ⟦s1⟧** (lemma) `[cj: *nomen est positum*; read *non est nomen positum*, "no name is posited"]`. All three copies print
  *Sic autem fortasse quis facile sumet in quibus nomen est positum* (ours p116, w2 p116, w3 p119). The words construe, but the faithful
  English says that one will easily take the names "in those in which a name is posited", which is the opposite of what the lemma is
  about: the art of fashioning names where none exists. The work's own text says so four times: Boethius's lead-in just before
  (0021 ⟦p2⟧ ⟦s34⟧ *quae sit ars fingendi nomina sicubi desunt*), the earlier lemma (0021 ⟦p1⟧ ⟦s4⟧ *si non fuerit positum nomen*), the
  continuation of the same Aristotle passage (0022 ⟦p2⟧ ⟦s5⟧ *Ac si sit nomen positum, facilis erit assignatio; sin autem non sit … fingere
  nomen*) and Boethius's paraphrase (0022 ⟦p3⟧ ⟦s21⟧–⟦s22⟧). **Polarity class** (a dropped negative; tier ruling "printed reversals take
  `[cj:]`", as stint 4's 182B *ne nullo*). ⚑ **Question for the orchestrator:** the stint-8 ruling ("`[cj:]` only where the printed Latin
  fails to construe") was made on a non-negation site (*maximae*). I read the polarity ruling as governing here. If the stint-8 ruling is
  meant to cover polarity too, remove the bracket and nothing else changes in the English. **For the blind read.**

**Sense, as printed** (crux only):
- **0020 ⟦p1⟧ ⟦s1⟧** (lemma) *id quod sunt aliorum esse dicuntur*: "are said to be that which they are of others" (the 216D lemma's *hoc
  ipsum quod sunt* is "this very thing which they are", stint 8).
- **0020 ⟦p2⟧ ⟦s2⟧** *expediemus, in relatione per quam …*: comma, not a stop, on the plate and in the TEI; the English keeps one sentence.
- **0020 ⟦p2⟧ ⟦s3⟧–⟦s4⟧** *ad* in *mons magnus ad parvum montem* is "towards" (the relatives' *ad*, stint 8); the cited phrase *magnus mons
  parvum montem* (the accusative without the preposition) is rendered word for word, "great mountain small mountain".
- **0020 ⟦p4⟧ ⟦s1⟧** *virtus et vitia* (plural *vitia*, printed): "virtue and vices".
- **0020 ⟦p4⟧ ⟦s6⟧** *habentes enim dicimus aliquos rei habitus retinentes*: "for we call some men having, who retain the habits of a thing".
- **0020 ⟦p4⟧ ⟦s23⟧** *Quod vero neque soli neque omnibus inest*: "what is in neither one alone nor in all".
- **0020 ⟦p6⟧ ⟦s8⟧** *quod quoniam non est idem proprium quod est illud cujus est proprium*: *idem … quod* "the same as" (not the *hoc esse
  A quod B* idiom; as stint 8, 0019 ⟦p6⟧ ⟦s3⟧). Connective *quod* rendered "and".
- **0020 ⟦p6⟧ ⟦s9⟧** *simile similis simile*: genitive as printed, "the like is like of the like" (beside *aequale aequali aequale*, dative).
- **0020 ⟦p6⟧ ⟦s11⟧** *aeque uterque medietas*: "each equally a half" (the denary and the quaternary are each "a half" only of their double;
  as printed, all copies).
- **0020 ⟦p8⟧ ⟦s10⟧–⟦s11⟧** *hic genitivus est medius* "here the genitive is the middle"; *hic septimus praedicationem tenet* "here the
  seventh holds the predication" (the seventh case, stint 8).
- **0020 ⟦p8⟧ ⟦s14⟧** *nimis diligenter* "exceedingly diligently" (*nimis* as intensive, not "too").
- **0021 ⟦p1⟧ ⟦s2⟧, ⟦s5⟧** (lemma) *neque enim in eo quod avis est, in eo avis ala dicitur*: the doubled *in eo* kept ("for not in that it is
  a bird, in that is the wing called the bird's"); likewise ⟦s5⟧ and the commentary 0021 ⟦p2⟧ ⟦s10⟧–⟦s13⟧.
- **0021 ⟦p1⟧ ⟦s4⟧** (lemma) *si non fuerit positum nomen, et ad quod convenienter assignetur*: "if a name has not been posited, and one to
  which it may be fittingly assigned".
- **0021 ⟦p2⟧ ⟦s5⟧** *non uno modo, nec quomodolibet fieri potest*: "can come about not in one way, nor in any way you please" (the
  printed order kept; "cannot come about in one way only" would assert something the Latin does not).
- **0021 ⟦p2⟧ ⟦s24⟧** the objectors' example *cum dies est super terram, sol est*: word order as printed ("when it is day above the earth,
  there is sun"); Boethius's restatement at ⟦s30⟧ has *cum dies est, sol est super terram*. Not assimilated.
- **0021 ⟦p2⟧ ⟦s27⟧** *non enim inquit Aristoteles solis hoc relativis esse, sed, omnibus namque hoc relativis inest*: the lemma's words
  (0020 ⟦p7⟧ ⟦s1⟧ paraphrased) after *sed* are given as a quotation behind a colon, "but: for this is in all relatives".
- **0021 ⟦p2⟧ ⟦s28⟧** *Sed hoc potius accidentis est quam naturae*: "this [the first solution] is rather of accident than of nature",
  literal.
- **0021 ⟦p2⟧ ⟦s31⟧, ⟦s33⟧** *continentia utrorumque* "the contiguity of both": stint 7's one rendering of *continentia* is kept, though the
  sense here is the holding-together of correlatives, not the touching of parts. Logged.
- **0021 ⟦p3⟧ ⟦s1⟧** (lemma) *ab ala alatum, a remo remitum*: "from wing winged, from oar oared". The coined words are given as English
  coinages so that the derivation stays visible (0021 ⟦p2⟧ ⟦s20⟧ *alatum enim noviter factum est* "winged has been newly made").
- **0021 ⟦p4⟧ ⟦s7⟧** *statim reddit ex more conversio*: printed *reddit* in all copies (ours p116, w2 p116, w3 p119), "the conversion
  forthwith renders according to custom". Without an object *reddit* reads oddly, and four sentences earlier (⟦s3⟧) the same point is made
  with *redit consueta conversio* "the customary conversion returns", so *redit* is an attractive conjecture. It construes (*reddere*
  with an understood object), so crux only (stint 8 ruling). **For the blind read.**
- **0021 ⟦p4⟧ ⟦s8⟧** *Dicimus enim esse remum remitae rei esse remum*: the doubled *esse* is printed in all copies; the English keeps both
  verbs ("we say that the oar is, is the oar of an oared thing"). Not adjacent, so not Pattern 11's dittography; no marker.
- **0021 ⟦p4⟧ ⟦s14⟧** *ut ea quae prius dicitur ala, rei ad quam convertitur … fingendum est nomen alatum*: *ea quae* (ablative, "for that
  which") construed with *ala*; the English follows the printed order around the [0226A] anchor.
- **0022 ⟦p1⟧ ⟦s8⟧** *non quod homo sit accidens, aut bipes, differentia hominis accidenter insit*: two members with no connective before the
  second, as printed; "not because man is an accident, or two-footed, a difference of man, is in it accidentally".
- **0022 ⟦p1⟧ ⟦s12⟧** *secundum accidens dixit secundo loco*: "he said according to accident for in the second place".
- **0022 ⟦p1⟧ ⟦s13⟧** *Manifestum igitur est quoniam in his quoque quae confessae sunt ad aliquid, et in quibus nomina sunt.*: the *quoniam*
  clause has no verb; printed with a stop (all copies); kept as a fragment (cf. 0018 ⟦s46⟧).
- **0022 ⟦p1⟧ ⟦s14⟧** holds two printed sentences (*…fingeret Aristoteles. [0226D] Cum ergo…*): the stamper did not split at the anchor;
  both stay inside ⟦s14⟧, anchor in place (as 0003 ⟦s94⟧).
- **0022 ⟦p3⟧ ⟦s2⟧** *Quo enim permanente … et quo pereunte …, illud est ad quod convenienter nominis relatio referatur*: "For that by whose
  remaining … and by whose perishing …, that is what the relation of the name is fittingly referred to"; ⟦s13⟧ the same shape.
- **0022 ⟦p3⟧ ⟦s3⟧, ⟦s6⟧–⟦s7⟧, ⟦s12⟧** *scientiae perceptibilis*, *disciplinae perceptibile*: "perceptible of knowledge / of discipline",
  literal (the sense is "capable of receiving"; the lemma has *scientiae susceptibilis* "susceptible of knowledge", kept apart).
- **0022 ⟦p3⟧ ⟦s14⟧** *omnia quaecunque ad aliquid sunt aequa praedicatione converti*: Boethius's summary of Aristotle, rendered as
  reported speech behind the printed colon.
- **0022 ⟦p3⟧ ⟦s16⟧** *in eo quod est ala avis, minus est avis ala*: "the bird is less than the wing" (the wing has the wider extension;
  consistent with ⟦s17⟧ *major est navis remo*).
- **0022 ⟦p4⟧ ⟦s2⟧** (lemma) *In aliquibus autem verum non est: simul enim duplum est, et dimidium …*: the colon is printed (all copies), so
  the *enim* clause reads as if it gave the exceptions, though its examples (double and half, master and slave) are the cases where it IS
  true; the exceptions come in the next lemma (0022 ⟦p6⟧, knowledge and the knowable). Rendered as printed; not a negation fault (the
  *non* is right where it stands). **Polarity-adjacent; for the blind read.**
- **0022 ⟦p5⟧ ⟦s3⟧** *ut pereunte Hectore Priamus pereat* "as, when Hector perishes, Priam would perish" (names in English form).
- **0022 ⟦p5⟧ ⟦s4⟧** *Ergo quoniam vel interempto patris nomine, filii nomen perit, sublato quoque filii nomine nomen patris perit.*: the
  *quoniam* clause takes the first member and the second stands as main clause; *vel … quoque* kept ("either … too").
- **0022 ⟦p6⟧ ⟦s3⟧** (lemma) *prius rebus subsistentibus scientias accepimus*: "we have received knowledges of things subsisting before".
- *hoc esse A quod B*: no instance in 0020–0022.

**Glossary additions** (from 219C; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *convertentia* (neut. pl. participle); *ad convertentia dici* | converting things; to be said towards converting things | 222C lemma | 7773 has "convertibles", but this work has *convertibilis* "convertible" (226A lemma) too, so the participle is kept apart |
| *convertentia* (fem. noun); *ad convertentiam dici* | convertence; to be said towards convertence | 224C / 225B lemma | kept apart from *conversio* "conversion" |
| *convertibilis; conversim* | convertible; convertibly | 226A / 227A | |
| *conversio; reversio; reciprocus* | conversion; reversion; reciprocal | 222D / 224B / 224C | |
| *assignare; assignatio* | to assign; assignment | 223A | stint 4 *assignare* |
| *convenienter; conveniens; convenientia; inconveniens; incongruus* | fittingly; fitting; fittingness; unfitting; incongruous | 223A / 223A / 224A / 225C / 225C | as stint 8 *convenientibus … exemplis* "fitting examples" |
| *aptare* | to fit | 224B | *aptari* "to be fitted" (stint 8) |
| *ala; alatus, alatum; avis* | wing; winged, the winged; bird | 223A | *alatum* an Aristotelian coinage, given an English coinage |
| *remus; remitus, remitum, remita res; navis; linter; contus* | oar; oared, the oared, an oared thing; ship; skiff; pole | 223B / 224B | |
| *caput; capitatum, capitata res* | head; the headed, a headed thing | 223C | |
| *apis; vespertilio; ostreum; conchylium* | bee; bat; oyster; shellfish | 224A / 224B | |
| *fingere; effingere; confingere* | to fashion; to fashion out; to devise | 223B / 224C / 224C | *ars fingendi nomina* "the art of fashioning names"; *componere* "to compose" |
| *nomen ponere; positum nomen* | to posit a name; a posited name | 223B | *ponere* "posit" as §0 *positio* "positing" of names |
| *denominatio; denominare; denominative* | denomination; to denominate; denominatively | 219D / 220B | §0 *denominativus* "denominative" |
| *situs* (the predicament) | situation | 220C | §0 |
| *inscientia; inscius* | ignorance; unknowing | 220C / 221B | |
| *rimari* | to search out | 220C | |
| *commutabilis; mobilis* | commutable; mobile | 220C | kept apart from *permutabilis* "changeable" (stint 8) |
| *diuturnitas; perdurare* | long continuance; to endure | 220D | |
| *substituere* | to substitute | 221A | *supponere* "place under" (stint 5) |
| *pugnare* | to fight | 221C | *contrariis pugnat* "fights with contraries" |
| *intensio; remissio* | intension; remission | 222A | as *intentio/remissio* (C12, stint 7) |
| *locutio* | locution | 222C lemma | |
| *involutus; patefacere* | involved; to lay open | 222C | |
| *nuncupatio; sortiri* | naming; to obtain by lot | 223C | |
| *alternus; alterutra nuncupatio* | alternate; the naming of either | 224B / 223D | |
| *speculari; spectare* | to contemplate; to behold | 224B / 225A | |
| *purgare; culpandi studium* | to clear away; zeal of blaming | 224C | |
| *Jamblicus* | Iamblichus | 224D | §0 "Persons" |
| *pervacuus; perfortis; gravis; graviter* | very empty; very strong; weighty; weightily | 224D / 225A | |
| *officere; morari* | to hinder; to hold up | 224D | |
| *refugium; propugnaculum; concurrere; comparare* (procure) | refuge; bulwark; to run together; to procure | 224D | *comparare* "to compare" elsewhere (stint 6); here with *propugnaculum*, by sense |
| *concedere* | to yield | 225B | |
| *circumscribere; adimere; auferre* | to circumscribe; to remove; to take away | 226D lemma / 227A / 227C | *tollere* "do away with" (C12), *perimere* "destroy", *interimere* "abolish", *deperire* "perish utterly" |
| *intercipere* | to intercept | 227D | |
| *perceptibilis* | perceptible | 227B | *scientiae perceptibilis* "perceptible of knowledge"; kept apart from *susceptibilis* "susceptible" (stint 6) |
| *amplior; aequalis; dimensio* | ampler; equal; dimension | 227D / 228A | |
| *retorquere; fugere* | to turn back; to flee | 227D / 228A | |
| *consuetudo Aristotelica; accidenter; extraneus* | Aristotelian custom; accidentally; extraneous | 226C | *extranee* "extraneously" (stint 5) |
| *simul natura* | together by nature | 228B lemma | §0 *simul* "together"; *naturaliter* "naturally" |
| *inferre* | to bring in | 228C | |
| *essentia* | essence | 228D | |
| *aequare* | to make equal | 228D | |
| *Hector; Priamus* | Hector; Priam | 228C | §0 *Priamus* Priam |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nemo* in 0020–0022 reread against the English. One
fired (225B, a dropped negative, above); no flip of ours. Checked closely: 0020 ⟦p1⟧ s4 (*ipsa quidem non sunt positiones*); ⟦p2⟧ s2 (*nulla
conjunctio … nisi tantum*), s3 (*nullorum casuum*, *non tenet*, *nihil significet*), s4 (*non tamen hic vim casus tenet*, *nullis casibus*), s5
(*nulla relatio est*), s7 (*non est id quod*, *non enim idem*), s8 (*non tenentur*), s9 (*non ad relativa, sed*); ⟦p3⟧ lemma (*Non autem omnibus
… nihil … neque … nec*); ⟦p4⟧ s1 (*non recusant*), s3–s4 (*nihil prohibet* ×2), s9 (*nihil impedit*), s10 (*non possumus*), s14 (*nullus
intelliget*, *non recipit*), s15 (*non est … nisi*), s17 (*non habere*, *nec … pugnat*), s18 (*non carent*), s20 (*nec … ulla unquam*), s21
(*non est, nam neque … nec*), s22 (*non recipiunt*, *nullo modo*), s23 (*neque … neque … non est; non est igitur*); ⟦p5⟧ lemma (*Non autem omnia
… non dicitur … nec*); ⟦p6⟧ s2, s6 (*non suscipiat*), s7 (*non est proprium*, *non hoc ipsum*), s8 (*non est idem … non est quantitas*), s10
(*non capiunt*), s11 (*Nullus*), s13 (*neque … neque … non est*); ⟦p8⟧ s1 (*non involuta*), s8 (*nec omnia*), s10, s12 (*nullo … casu*), s13;
0021 ⟦p1⟧ lemma s1–s7 (*non videbitur … nisi*, *non convertitur*, *neque enim* ×2, *non sunt aves*, *si non fuerit*, *non erit*, *Neque enim …
non sunt … non convertitur … non dicitur*, *non est positum*, *neque enim … non habent*); ⟦p2⟧ s2 (*nullius … nisi*), s5 (above), s6–s10, s13,
s17–s18 (*penitus non utuntur* "use no oars at all"), s20 (*nunquam*), s23, s25, s27 (*nihil officere*, *non … solis*, *nec ulla ratione*, *non
dixit*, *non moratur*), s29–s30; ⟦p3⟧ (the cj); ⟦p4⟧ s1–s3, s7, s10; ⟦p5⟧ lemma (*non ad illud … non convertuntur*, *nec eorum … ullum … non ad
ea … non assignetur … non convertitur*, *Non enim*); 0022 ⟦p1⟧ s2 (*nullus negare poterit, quin*), s3–s5, s7, s8 (*non quod*), s12, s14 (*non
quemadmodum … neque … neque … nisi*; *si non … non teneret*); ⟦p2⟧ lemma (*non convenienter*, *non dicetur*, *non amplius* ×2, *non sit … non
est*, *non erit*, *nec ala*, *sin autem non sit*); ⟦p3⟧ s2, s4 (*non praedicabitur, si … non sit … nihil impedit*), s6 (*non dicitur*, *nulla*,
*non referatur*, *non erit*), s7–s10 (*non solum non convertitur, sed nec … ulla … nisi*), s16–s19 (*non habent*, *non sunt*, *non fit*, *nulla*,
*non fugit*, *Nunquam … nisi* ×2), s22; ⟦p4⟧ lemma (above; *non sit … non est* ×4); ⟦p5⟧ s3 (*non quod*), s5 (*nunquam*), s13 (*non
aequentur*); ⟦p6⟧ lemma (*Non autem in omnibus*, *In paucis vero vel nullis*).

**placitum sites:** none in 0020–0022.

**Apparatus fired in 0020–0022:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (225B) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`. 2 pending
patches (P27 text, P28 punctuation).

**verify-english 7769:** fails only on the missing chunks 0023–0044 (no other line).

**For the blind read:** 0021 ⟦p3⟧ ⟦s1⟧ *nomen est positum* cj (POLARITY); 0021 ⟦p4⟧ ⟦s7⟧ *reddit* (cj *redit*?); 0022 ⟦p4⟧ ⟦s2⟧ lemma colon
after *verum non est* (polarity-adjacent); 0021 ⟦p2⟧ ⟦s5⟧ *non uno modo, nec quomodolibet*; 0021 ⟦p4⟧ ⟦s8⟧ doubled *esse*; 0022 ⟦p1⟧ ⟦s13⟧
fragment; 0022 ⟦p5⟧ ⟦s4⟧ *quoniam vel … quoque*; 0020 ⟦p6⟧ ⟦s11⟧ *aeque uterque medietas*; 0020 ⟦p6⟧ ⟦s8⟧ *quod quoniam … idem … quod*;
0022 ⟦p3⟧ ⟦s16⟧ *minus est avis ala*; 0021 ⟦p2⟧ ⟦s31⟧ *continentia* "contiguity".

## Stint 10 (chunks 0023–0025; 229A *Proposuit non in omnibus*–238B; 4,066 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections incl. E11, Patterns 7, 8, 8b, 18), `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–9 above,
`data/plate-figures/7769.tsv`, and 0021–0022 as the style anchor. Chunk 0025 was taken as well (room to spare).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 236D *quo dicamus*, 235D *binarius est, et*), corners first:
- **p118** (229/230) from below the 229A lemma (*Proposuit non in omnibus relativis esse hoc…*, owed by stint 9) to the foot of col. 229, all
  of col. 230 and the foot; **p119** (231/232, with f02/f03); **p120** (233/234); **p121** (235/236); **p122** (237/238) col. 237 whole and
  col. 238 to the end of the 238B lemma *…nulla substantia relativorum est.*
- Corners: ours (col+7)/2 holds (p118–p122; p118 left and p122 left worn). w2 (col+7)/2 holds (p118 = 229/230 … p122 = 237/238). w3
  (col+13)/2 holds (p121 = 229/230 … p125 = 237/238).
- Ours carries a doubled impression over much of p118: semicolon-looking marks at 229A *hoc, ut*, *dicitur), non*, *factam, tale*, 230B
  *necesse est, alterum*, *tollunt, ipsa*, *inferunt, ut*, 230C *probat, quod*, 230D *c f, dico* are specks over commas (w3 p121 and w2
  p118 commas; TEI commas); 229A *possit. Hanc* looks like a colon on ours, a point in w3 and w2 (TEI point); 230D *angularis c f* looks like
  *e f* on ours, *c* in w3 and w2 (TEI *c*).
- Broken sorts the TEI already reads rightly: 231D lemma *de sensu. sunt* (a speck; w2 no point), 233D *quoqu: alias* (= *quoque*; w2
  *quoque*), 235C *diffin t* (= *diffinit*), 235D *binarius est, et* (a filled comma; w2 comma).
- **Foot notes: a checked zero** on p118–p121 and on p122 to the 238B lemma (no number, asterisk or letter; each foot viewed whole; a stray
  margin mark beside 229D on ours only, not in w3, no text). No Greek; no *placitum*.
- **Figures f02, f03** (p119, head of col. 231): every label in `data/plate-figures/7769.tsv` agrees with the plate (ours broken *vi'j* and
  blotted *iiij*; w2 p119 clean). The captions are numerals and letters only and stand unchanged in the English. No caption patch.
- Plate reads: `data/briefs/7769-PLATE-READS-j.json`, one `"depth": "full"` entry per page (5; p122 partial).
- **Owed to stint 11: p122 col. 238 from the paragraph *In capite, inquit, et in manu…* (238B) to the end of Book II, and p122's foot**
  (chunk 0026). LIBER TERTIUS stands at the head of p123.

The TEI matches the plate throughout 229A–238B. **No pending patch** (P-numbers stay at P28). Kept as printed, no marker:
- **Press variant 236D** (0025 ⟦p1⟧ ⟦s23⟧): the first printing (ours p121, w3 p124, 600 dpi) prints *solvi dubitatio, quo dicamus id quod
  ipse posteriore*; w2 p121 prints *quod dicamus*. The TEI follows the first printing; both construe. Rendered *quo* "whereby we may say".
  Crux only (as 8950's *Mititte*/*Mittite*).
- 236A: w2 appears to read *quaternarius rela-|tionem* where the first printing has *secundum quaternarii relationem* (TEI); seen at low
  resolution only, not confirmed. The English follows the TEI. Crux only.
  - **CONFIRMED by stint 11 (600 dpi, both printings, p121 head of col. 236): a press variant.** The first printing (ours) prints *secundum
    quaternarii rela-|tionem*; the second printing (w2 p121) prints *secundum quaternarius rela-|tionem*. w2's nominative does not construe
    after *secundum*; the first printing is the base text and construes, and the TEI follows it. 0025 ⟦p1⟧ ⟦s14⟧ "according to the relation
    of the quaternary" stands. No patch, no marker (as 236D *quo*/*quod*).
- 234A lemma: w2 *et quoddam caput: non dicitur*, the first printing a comma (TEI). Crux only.

**Markers (0).** No `[cj:]`, `[sic:]`, `[var:]`, `[d:]`, `[ed:]`.

**Sense, as printed** (crux only):
- **0023 ⟦p1⟧ ⟦s4⟧** the re-quotation *Namque in pluribus subsistentibus rebus scientias accipimus* differs from the lemma (0022 ⟦p6⟧ ⟦s3⟧
  *ut plurimum … prius rebus subsistentibus … accepimus*); rendered as Boethius gives it, "For in many things subsisting we receive
  knowledges".
- **0023 ⟦p1⟧ ⟦s16⟧** a long sentence whose *Sed quoniam …* never reaches its main clause cleanly (*atque ideo non est eorum scientia ulla*);
  kept as one sentence.
- **0023 ⟦p3⟧ ⟦s17⟧** *prius est id quod sciri potest quam illud quod comprehendere videlicet atque complecti notitia*: no finite verb in the
  *quod* clause; rendered literally, "prior to that which is, to wit, to comprehend and to embrace by notice".
- **0023 ⟦p3⟧ ⟦s21⟧–⟦s24⟧** the letters of the figure are italic in the Latin (*a b*, *c d e f*, *c f*, *f c*) and stay italic. ⟦s22⟧
  *angularis* "angular line" (the diagonal); *ab angulari* f c "the angular line *f c*".
- **0023 ⟦p3⟧ ⟦s25⟧** two anchors adjacent, `[0231A] … [0231B]`, because f02/f03 fill 231A; kept in place. *quaesitum est si sit propositum
  …* "it has been inquired if it be proposed that …".
- **0023 ⟦p3⟧ ⟦s27⟧** *quod (ut potuimus) conjectura depinximus* "which (as we could) we have depicted by conjecture": Boethius's own
  figure; the plate's f02/f03 follow the paragraph.
- **0023 ⟦p9⟧ ⟦s7⟧** *Nam cum ea quae sunt in rebus … teneatur.* has no main clause (anacoluthon); kept as one sentence.
- **0023 ⟦p9⟧ ⟦s11⟧** *Non igitur sicut sensibilis interemptio sensus interimit, sic …* rendered in order, "Not, therefore, as …".
- **0024 ⟦p1⟧ ⟦s13⟧–⟦s23⟧** Porphyry's quotation, introduced *Ait enim:* and closed *Haec Porphyrius.* "Thus far Porphyry." Not italic (not
  a lemma). ⟦s18⟧ *gustabile* "tasteable".
- **0024 ⟦p2⟧ ⟦s1⟧** (lemma) *utrum nulla substantia ad aliquid dicatur, quemadmodum videtur, si hoc contingat …*: *utrum … si*, as printed,
  "whether … , as it seems, if this happens …".
- **0024 ⟦p3⟧ ⟦s1⟧** *hoc ipsum quod essent aliorum dicerentur* "were said, this very thing which they were, of others" (stint 8's form).
- **0024 ⟦p3⟧ ⟦s17⟧** *Quid igitur dicendum est? aut enim …*: lower case after `?` kept, one sentence (Pattern 8).
- **0024 ⟦p4⟧ ⟦s3⟧** (lemma) and **0025 ⟦p1⟧ ⟦s24⟧** (its re-quotation) differ: the lemma *non tamen quod ipsa sint ad aliquid est hoc quod
  ipsa quae sunt aliorum dicuntur*, the re-quotation *non tamen hoc eis est esse, quod sint ad aliquid, quod ea ipsa quae sunt aliorum
  dicuntur*; each rendered as printed. Polarity read: the *non tamen* is the argument's (the prior definition follows all relatives, but
  is not their being).
- **0025 ⟦p1⟧ ⟦s1⟧** *difficile defendi poterit, aut fortasse nunquam, quasdam substantias non esse relativas*: as printed (it is hard to
  defend that some substances are not relative, under the prior definition); agrees with the lemma 0024 ⟦p4⟧ ⟦s1⟧. Polarity checked; no flip.
- **0025 ⟦p1⟧ ⟦s6⟧** *quae magis est apertior diffinitio* (doubled comparative) "what definition is more clearer"; direct question as printed.
- **0025 ⟦p1⟧ ⟦s8⟧** *hoc ipsum esse hominem quod hominem*: Boethius's example of a circular definition, rendered as the *hoc esse A quod B*
  idiom, "what is man, this very thing is man".
- **0025 ⟦p1⟧ ⟦s11⟧–⟦s17⟧** the quaternary/binary argument, as printed: ⟦s17⟧ *ut sit duplus quaternarius, non duobus, sed medietate
  eget* "that the quaternary may be double, it needs not two but a half" (it needs the binary *as* half, not as two).
- **0025 ⟦p1⟧ ⟦s18⟧** *Videsne …? et mutuantur …*: direct question, lower case continuing after `?`, one sentence (Pattern 8).
- **0025 ⟦p2⟧ ⟦s2⟧** (lemma) *eorum quae sunt aliquid* (no *ad*, both printings): "of those which are something"; the parenthesis after it
  has *ad aliquid*. Not marked: it construes.
- **0025 ⟦p3⟧ ⟦s2⟧** *ad quem quaternarius duplus est fieri; enim nullo modo potest, ut …*: the semicolon stands after *fieri*, not before it
  (both printings). Pattern 8, preserved: "towards which the quaternary is double to come about; for in no way is it possible that …".
- **0025 ⟦p4⟧ ⟦s3⟧** (lemma) *opinio enim id quidem sit, non disciplina* "for that indeed would be opinion, not discipline"; polarity checked.

**Glossary additions:**

| Latin | English | First | Note |
|---|---|---|---|
| *notitia* | notice | 229B | kept apart from *scientia* "knowledge", *cognitio* |
| *mathesis* (*in matheseos disciplina*) | the discipline of mathesis | 229A | |
| *quadratura circuli* | the squaring of the circle | 230A lemma | |
| *angularis* (line) | angular line | 230D | the diagonal of f03 |
| *spatium quatuor laterum* | a space of four sides | 230D | |
| *sensile; sensatum* | the sensile; the sentient | 231D lemma / 232C lemma | Aristotle's lemma words, kept apart from *sensibile* "sensible". *sensatum* was "the sensed" until the blind-read fixer (B1): at its one site (232C lemma) it is the sense-endowed animal (*simul enim et animal fit et sensus*), so "the sentient" |
| *sentire* | to sense | 231D | |
| *gustabile; gustare* | tasteable; to taste | 233C / 232C | |
| *comprehendere* / *complecti* | to comprehend / to embrace | 230C | |
| *dubietas* | dubiety | 234D | *dubitatio* "doubt" |
| *possessio* | possession | 234A lemma | |
| *mutuari* | to borrow | 236A | |
| *diffinite; indiffinite* | definitely; indefinitely | 237A lemma | |
| *opinio; disciplina* | opinion; discipline | 237C lemma | |
| *apertior; planior* | clearer; plainer | 235C | |
| *Anchises; Aeneas* | Anchises; Aeneas | 237D | |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nondum / minime* in 0023–0025 (0023: 40 *non*, 3
*neque*, 3 *nihil*, 2 *nisi*, 6 *nondum*, 7 *nullus*; 0024: 30 *non*, 13 *neque*, 5 *nec*, 1 *nisi*, 2 *nullus*, 1 *nunquam*; 0025: 32 *non*,
2 *neque*, 2 *nec*, 4 *nihil*, 1 *nisi*, 3 *nullus*, 1 *nunquam*, 1 *minime*) reread against the English. None fired; no flip of ours.
Checked closely: 0023 ⟦p1⟧ s1 (*non poterit esse scientia, nisi*), s16 (*nihil quod … non permanet, neque … consistit*; *non dicitur*; *non est
eorum scientia ulla*), s18 (*nulla*), s21 (*in nullis … in omnibus*); ⟦p2⟧ lemma (*non simul aufert*, *nihil prohibet*, *nondum*); ⟦p3⟧ s5,
s8–s10 (*nondum* ×2), s12, s13 (*non omnino*), s14, s17, s29–s32 (*nondum* ×3, *nullus*, *nulla*); ⟦p7⟧ s4 (*non sit … nullus … nihil
prohibet*); ⟦p8⟧ lemma (*non simul aufert*, *non perimit*, *non*); ⟦p9⟧ s3 (*non … perirent*, *non permanebit*), s5, s8, s11; 0024 ⟦p1⟧ s14–s22
(Porphyry: *non poterit*, *non sunt scibilia*, *non poterit sciri*, *non est scibilis*, *non erit gustabile*, *non sint*, *neque … neque*,
*nunquam … nisi*); ⟦p2⟧ lemma (*neque tota neque partes*, *non dicitur* ×6, *neque … nec*); ⟦p3⟧ s3, s5–s12 (*non dicuntur*, *neque* ×n,
*non in eo … sed in eo*); 0025 ⟦p1⟧ s1 (above), s4 (*non esse integram, nec … magis*), s5 (*nec … omnino*), s8 (*nihilo planior*), s13,
s15–s18 (*non … sed*, *nihil … mutatis* ×2), s21–s24 (*non necesse est* ×2, *non necessario*, *non omnino*, *non idcirco*); ⟦p3⟧ s2 (*nullo
modo … non illud quoque sciat*), s3 (*nullus … nisi*), s4 (*nesciat*); ⟦p4⟧ lemma (*non noverit … neque sciet*, *nihil … non novit*, *non
sciet* ×2, *non disciplina*, *nihil est pejus*); ⟦p5⟧ s1 (*non novimus … non possumus*), s6 (*non eodem modo*); ⟦p6⟧ lemma (*non necesse est*,
*non est … non erunt*, *nulla*).

**placitum sites:** none in 0023–0025 (grep confirmed).

**Apparatus fired in 0023–0025:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 2 `[fig:]` (f02, f03,
carried from the Latin). 0 pending patches.

**verify-english 7769:** fails only on the missing chunks 0026–0044 (no other line).

**For the blind read:** 0025 ⟦p1⟧ ⟦s23⟧ *quo dicamus* (press variant, w2 *quod*); 0025 ⟦p3⟧ ⟦s2⟧ *fieri; enim*; 0025 ⟦p2⟧ ⟦s2⟧ lemma *eorum
quae sunt aliquid*; 0025 ⟦p1⟧ ⟦s1⟧ *quasdam substantias non esse relativas* (polarity-adjacent); 0024 ⟦p4⟧ ⟦s3⟧ / 0025 ⟦p1⟧ ⟦s24⟧ the two
forms of the *non tamen* clause; 0023 ⟦p3⟧ ⟦s17⟧ verbless *quod* clause; 0023 ⟦p1⟧ ⟦s16⟧ and ⟦p9⟧ ⟦s7⟧ anacolutha; 0023 ⟦p3⟧ ⟦s22⟧ the
geometry as printed; *notitia* "notice" and *sensile* "the sensile" (new terms).

## Stint 11 (chunks 0026–0028; 238B *In capite, inquit*–247A; 3,625 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections incl. E11, Patterns 7, 8, 8b, 9, 18), `translate/boethius-c13/RUN.md`, §0–§2 and stints 1–10 above,
and 0023–0025 as the style anchor. Chunk 0028 was taken as well (room to spare).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 236A, 238D, 239D, 241D, 243C, 244B), corners first:
- **p122** (237/238) col. 238 from *In capite, inquit, et in manu…* (238B, owed by stint 10) to the end of Book II, and the foot; **p123**
  (239/240) with the LIBER TERTIUS head; **p124** (241/242); **p125** (243/244); **p126** (245/246); **p127** (247/248) col. 247 lines 1–2 only,
  to 247A *…aliquid patiantur.*
- Corners: ours (col+7)/2 holds (p122–p127). w2 (col+7)/2 holds (p121 = 235/236 … p127 = 247/248). w3 (col+13)/2 holds (p125 = 237/238 …
  p130 = 247/248). From 243C (*Sensus quidem*) w2 is a different setting (line breaks diverge), as stint 5 found from p99.
- Ours carries a doubled impression over the middle of col. 245 (245B–C); every word read through it and checked on w2 p126.
- **Foot notes: a checked zero** on p122–p126 (no number, asterisk or letter; each foot viewed whole). p127's foot is stint 12's.
- No Greek; no figure; no *placitum* (grep of 0026–0028 confirmed).
- Plate reads: `data/briefs/7769-PLATE-READS-k.json`, one `"depth": "full"` entry per page (6; p122 and p127 partial), plus a `"read"` entry for
  the owed 236A check on p121.
- **Owed to stint 12: p127 col. 247 from the lemma *Albedo autem et nigredo et alii colores…* (247A) to the foot, all of col. 248, and p127's
  foot** (chunk 0029).

**The book head (owed check).** p123 opens with a full-width *LIBER TERTIUS.* over both columns and a short rule, with no title block. Col.
239 begins below it (*Consueta in principio*, gutter A) and the centred *DE QUALITATE.* heads col. 240, so 239 follows 238 with no anchor
descent, exactly as stint 1 recorded. The TEI's shape agrees (`## LIBER TERTIUS.`, the bare `[0239]` paragraph, `[0239A]Consueta`, then
0027's `## DE QUALITATE.` and bare `[0240A]`). The English carries "BOOK THREE." and "ON QUALITY." (§1.6) and the bare anchors as 0013 does.
Band letters agree with the TEI on every page collated. w2's letters sit at different lines and twice differ: B for A beside the first line of
239, and B for D at 241D. These are second-printing errors; the first printing and the TEI agree.

**The 236A finding (owed by stint 10): CONFIRMED as a press variant.** Recorded under stint 10's crux above. First printing *quaternarii*, w2
*quaternarius* (600 dpi, both). w2 does not construe; the TEI and the English follow the first printing. No patch, no marker.

The TEI matches the plate except P29 (§2). Kept as printed, no marker:
- **239D, 0026 ⟦p5⟧ ⟦s18⟧** *incipiendum est de qualitate,*: the first printing closes the Book III prologue (a paragraph end) with a
  comma-shaped mark. It reads so on ours at 600 dpi and on w3 p126. w2 p123 prints a full stop, and the TEI has the stop. E11 by the 181D ruling
  (a paragraph cannot close on a comma): the TEI stop is kept, crux only.
- **Worn-mark rule** (RUN.md, extended): 241D *hic quidem perma-|neat . ille vero* (0027 ⟦p5⟧ ⟦s17⟧). It is a point with a space before and
  lower case after on ours at 600 dpi; w2 p124 prints a comma; the TEI has a comma; the English follows it.
- Specks: 238B *diffinite´sciturus*; 240C *calumnia est , rebus* (comma); 243C *genus, non* (a comma at 600 dpi); 244B lemma *quiá* (= *quia*,
  w2 *quia*); 244B *pati , ut* (comma). The many specks over the italic of the 244A–B lemma are print damage, read through.
- Broken sorts the TEI already reads rightly: 238 *dlci*, *hujusm·di*, *inaliis* (set tight); 239 *propric*; 241 *ēt*; 243 *necessari›o*;
  246 *illax*.
- **Press variant** (lemma 245D): w2 prints *Amplius, et calor: et frigus*, the first printing *Amplius et calor, et frigus*. The TEI follows
  the first printing.

**Markers (1).**
- **243B, 0028 ⟦p1⟧ ⟦s4⟧** `[cj: *immutabiliter*; read *mutabiliter*, "changeably"]`. Every copy prints *quod ab aliquo immuta-|biliter vel
  difficile immutabiliter habeatur*: ours p125 and w3 p128 (the first printing) cleanly; w2 p125 *immu:tabilitur* with a broken sort and a
  worn *-itur*, but the *im-* is plain there too. So the doubled negative is Migne's in both printings, not ours. The second *im-* doubles the negative. The faithful English ("had
  unchangeably or with difficulty unchangeably") makes the second member say that a habit is had in a way that is barely unchangeable, which
  is the mark of a disposition, the opposite of what the sentence defines. The work's own formula for habit is *difficile mutabilis / mobilis*
  on the preceding pages: 0027 ⟦p4⟧ lemma *difficile mobilis … affectus*, ⟦p5⟧ ⟦s30⟧ *Virtus enim nisi difficile mutabilis non est*, ⟦s32⟧
  *stabiliter permanentes, difficileque mutabiles*, ⟦s36⟧ *difficile mobilis*, ⟦p6⟧ lemma *difficile mobilia*, ⟦p7⟧ ⟦s1⟧ *difficile mobiles*. Polarity class (a doubled negative, tier ruling; RUN.md 2026-12-20: the construe test does not govern a doubled
  negative). **For the blind read.**

**Sense, as printed** (crux only):
- **0026 ⟦p1⟧ ⟦s5⟧ vs ⟦s8⟧** Boethius calls the rule that the thing defined must not be taken into its definition *omnino verum*
  ("altogether true", ⟦s5⟧). Then he says *Atque ita rem ipsam in sua diffinitione sumimus* "And thus we take the thing itself in its own
  definition", and that Aristotle placed the rule *inter verisimilia topicorum … argumenta* "among the likely arguments of the topics" (⟦s8⟧).
  Read as printed, ⟦s8⟧ says his corrected definition of white (*Album est quod …*) does what ⟦s5⟧ forbids, and that the rule is only a
  likely one. Both printings agree. No negative is at fault: *non oportere* stands in both sentences. Rendered literally.
  **Polarity-adjacent; for the blind read.** *topicorum* is lower case on the plate: "the topics" (likely the *Topics*, VI).
- **0026 ⟦p1⟧ ⟦s1⟧** *et ad quam referatur*: feminine *quam* with no feminine antecedent nearer than *manu*; "that to which it is referred".
- **0026 ⟦p1⟧ ⟦s5⟧** *Subjiciendum* "must be subjoined" (added below), by sense. Glossary *subjicere* "to subject" (stint 4) is the
  logical sense.
- **0026 ⟦p1⟧ ⟦s9⟧** *studiosus doctor* "the zealous teacher". Glossary *studiosus* "virtuous" (stint 6) is the ethical pair with *pravus*;
  here it is the teacher's zeal, by sense. Logged.
- **0026 ⟦p3⟧ ⟦s2⟧** *minime gravabimur* (P29) "we shall by no means be loath"; *in aliis* "in other places".
- **0026 ⟦p5⟧ ⟦s2⟧** *Mirabile enim fuerat* "For it would have been marvellous" (pluperfect indicative in an unreal sense).
- **0026 ⟦p5⟧ ⟦s5⟧–⟦s13⟧** *quale* as a substantive, the category's other name (*de quali et de qualitate*), is "the of-what-quality". This
  extends §0's *quale* "of what quality" (and 7777's "of-what-quality") so that the noun survives beside "quality", which is Boethius's whole
  point (⟦s13⟧ *illud dupliciter, illa simpliciter*). *quales / qualia* (persons, things) "of what quality" (as 0016 "we are said to be of
  what quality"). New glossary row.
- **0026 ⟦p5⟧ ⟦s16⟧** *diffinitionis nomen in rem descriptionis accipiat* "let him accept the name of definition for the thing of a
  description"; *signare* "to sign" (C12).
- **0027 ⟦p3⟧ ⟦s3⟧** *Nihil enim minus erit obscurius atque ignorabilius*: *minus* with comparative adjectives, printed so. Rendered
  literally, "in nothing less more obscure and more unknowable", as 0025 ⟦p1⟧ ⟦s6⟧ kept *magis … apertior* "more clearer". The sense is "no
  less obscure".
- **0027 ⟦p3⟧ ⟦s5⟧** *tanquam si diceret eam esse qualitatem quae qualitas sit*: *hoc esse A quod B*, subject-first, "as if he said that
  what is quality is quality".
- **0027 ⟦p3⟧ ⟦s7⟧, ⟦s8⟧** the printed commas kept: "he will be able to say in the same way, who retain …"; "to say that quality is,
  quality, than that quality is, according to which …".
- **0027 ⟦p3⟧ ⟦s11⟧, ⟦s17⟧** *probare* "to prove", *approbare* "to make good" (kept apart). *non ante perspecta descriptionis ratione*
  (ablative absolute) "the account of description not having first been looked into".
- **0027 ⟦p4⟧ ⟦s3⟧–⟦s5⟧** (lemma) *scientiae* "knowledges" (0023 precedent); *permanentium* "of permanent things"; *Affectiones vero
  dicuntur*: the lemma names the second member *affectiones*, where its first sentence has *dispositio*. Boethius then says (⟦p5⟧ ⟦s16⟧) that he
  uses *dispositio* and *affectio* indifferently. Both kept as printed. ⟦s7⟧ *habitudinem* "a habitude" (glossary *habitudo*; here
  Aristotle's lemma word for the habit).
- **0027 ⟦p5⟧ ⟦s3⟧** *Nos vero defendimus multipliciter dici, esse non una tantum significatione nominari*: "we defend that to be said in many
  ways is to be named not by one signification only" (*esse* taken as the copula of the two infinitives).
- **0027 ⟦p5⟧ ⟦s10⟧** *Cur vero dicit … quaeritur.*: an indirect question closed by *quaeritur* with a full stop. Rendered "But why he says
  … is inquired." Printed order kept; no question mark to move (Pattern 8b does not arise).
- **0027 ⟦p5⟧ ⟦s12⟧** *Genere enim ne distent, illa res praevenit*: *praevenire ne* "forestall that", rendered "that thing forestalls their
  being distant in genus". The polarity was checked: they do NOT differ in genus (⟦s14⟧).
- **0027 ⟦p5⟧ ⟦s15⟧** *Habitus namque [0241D] dispositio idem est secundum speciem, sed … dissentiunt*: no conjunction between the two
  nouns in any copy, but a plural verb follows. Rendered with the asyndeton, "For habit, disposition, is the same according to species, but
  they dissent …". Not supplied. **For the blind read.**
- **0027 ⟦p5⟧ ⟦s17⟧** *nec potius hoc modo distant* "nor rather are they distant in this way" (not as Socrates from Plato); the long
  comparison is one printed sentence and is kept whole. *ita nihil aliud interest inter* "so nothing else makes the difference between".
- **0027 ⟦p5⟧ ⟦s18⟧** *non nisi tantum diuturnitate differunt permanendi* "they do not differ except only by the long continuance of
  remaining" (the doubled restriction kept).
- **0027 ⟦p5⟧ ⟦s25⟧, ⟦s28⟧** *validioris passionis* "a more powerful passion", *fortioris passionis* "a stronger passion", kept apart.
  *validus* "valid" stays for arguments (stint 8); here, and of the body at 0028 ⟦p3⟧ ⟦s1⟧ (*validi corporis*), "powerful", by sense. Logged.
- **0027 ⟦p5⟧ ⟦s28⟧** *triangulum, duobus directis angulis, tres interiores similes habere angulos*: *similes* (all copies) "like to two
  right angles". The geometry wants *aequales* "equal"; *similes* construes and does not reverse anything. No marker.
- **0027 ⟦p5⟧ ⟦s30⟧** *neque enim quod semel juste judicat justus est*: *quod* causal, "for neither is one just because he once judges
  justly".
- **0027 ⟦p5⟧ ⟦s32⟧** *hoc tantum excepto, ut non eas vis aliqua major … impellat et destruat*: "this alone excepted, that some greater
  force … does not drive them and destroy them" (the proviso, polarity checked).
- **0027 ⟦p5⟧ ⟦s34⟧** *corporibus … indurantur* "are hardened … in bodies"; *percussus* "struck".
- **0027 ⟦p6⟧ ⟦s3⟧** (lemma) *quod hoc quidem facile mobile est, illud vero diuturnius*: "this … that", literal (*hoc* is the disposition,
  the nearer word).
- **0027 ⟦p7⟧ ⟦s1⟧** the *quod* clause's object (*eos quibus …*) stands first, before its verb *dicimus*; rendered in the printed order.
- **0027 ⟦p7⟧ ⟦s4⟧** *Omnes enim quicunque … dispositi, … non diuturnam in se receptionem habent, eos …*: anacoluthon (*Omnes* is never
  resumed; *eos* takes over). Kept.
- **0027 ⟦p8⟧** (lemma) and **0028 ⟦p1⟧ ⟦s10⟧** *non omnino* "not altogether". Here the sense is "not in every case": the lemma says
  dispositions need not be habits, so some disposed people do retain a habit. Stint 7's "not at all" (0014, 0016), which was ruled for those
  sites, would deny the lemma's own first clause. **Polarity-adjacent; for the blind read.**
- **0028 ⟦p1⟧ ⟦s3⟧** *Habitus ab habendo dictus est*: the etymology keeps the Latin beside the English (§1.3), "Habit (*habitus*) has been
  named from having (*ab habendo*)".
- **0028 ⟦p1⟧ ⟦s4⟧** *Idcirco quod …* is a printed sentence with no main verb (a fragment hanging on ⟦s3⟧). Kept as a fragment. *glauci
  oculi* "grey eyes", *aduncae nares* "hooked nostrils".
- **0028 ⟦p1⟧ ⟦s8⟧** the example (*ut si quis est homo, eum animal esse necesse est*) illustrates species → genus, though the sentence it
  hangs on is about genus → species; printed so, rendered so.
- **0028 ⟦p1⟧ ⟦s10⟧** *genus intentionis, remissionem esse non posse*: accusative subject *remissionem*, rendered with the printed comma,
  "of intension, remission cannot be the genus" (remission cannot be the genus of intension, so disposition cannot be the genus of habit).
- **0028 ⟦p1⟧ ⟦s11⟧** *eodem quoque modo nec dispositionis species, habitus.*: the subject is postponed behind a comma. Kept: "and in the
  same way too, not a species of disposition, habit." *auctior* "more augmented".
- **0028 ⟦p1⟧ ⟦s15⟧** *neque enim plus tunc vinum est*: "for neither is it then more wine". *alia vero* (neuter plural) "but other things".
- **0028 ⟦p2⟧ ⟦s1⟧, ⟦p3⟧ ⟦s4⟧, ⟦s14⟧** *pugillatores vel cursores … dicimus*: no object noun in the Latin, so the English uses "we speak of
  pugilists or runners" rather than supply "men". Where *dicimus* takes a predicate with no object (⟦p3⟧ ⟦s15⟧–⟦s16⟧, ⟦p3⟧ ⟦s9⟧), "men" or
  "them" is the English object pronoun only.
- **0028 ⟦p3⟧ ⟦s1⟧** one printed sentence whose second member (*et si quorum leve corpus aspicimus … eos tamen cursores … nominamus, … non
  absurde vocabimus*) runs into two main verbs; kept whole. *surae* "calves".
- **0028 ⟦p3⟧ ⟦s4⟧** *cur … secundum genus dixerit qualitatis et non speciem*: *secundum* is "second" (his own quotation *Aliud vero genus*
  follows, and the second species is the topic), not the preposition. The re-quotation has *vel salubres et insalubres* where the lemma has
  *vel … vel*; rendered as he gives it.
- **0028 ⟦p3⟧ ⟦s11⟧** *Pugilis enim est qui pugillatoria arte utitur*: genitive *Pugilis* (all copies), "For of a boxer is he who uses the
  pugilistic art" (genitive of description). The sense is "a boxer is he who …". It construes; no marker.
- **0028 ⟦p3⟧ ⟦s15⟧–⟦s19⟧** the potency/impotency formulas are rendered word for word. Salubrious: "impotency of suffering something".
  Insalubrious: "impotency of suffering nothing" = "potency of suffering something quickly". Hard: "potency of not being cut more quickly".
  Soft: "impotency of being cut with more difficulty". The lemma's (⟦p2⟧ ⟦s3⟧) "natural impotency of not suffering easily" is kept likewise.
  Each was read against its neighbours. They agree with one another as printed, so nothing fired. **Polarity-adjacent; for the blind read.**
- **0028 ⟦p5⟧ ⟦s2⟧** *convenientia* "agreement" (examples of their agreement, against *distantia*). This departs from stint 9's
  *convenientia* "fittingness", by sense. Logged.
- **0028 ⟦p5⟧ ⟦s5⟧** *Quod si secundum qualitatis quales vocamur, …*: *secundum* with a bare genitive and no noun (both printings). Read as
  an ellipsis of *diffinitionem* from ⟦s4⟧ and rendered "according to quality's". The sentence is a protasis printed as a sentence (its
  apodosis is ⟦s6⟧ *quis dubitet …?*); kept as a fragment.
- **0028 ⟦p5⟧ ⟦s6⟧** *in quibus qualitatis convenit diffinitio* "in which the definition of quality fits".
- **0028 ⟦p7⟧ ⟦s2⟧** *nec vero absinthium … amaritudinis horror infecit*: subject *horror*, object *absinthium*, "nor indeed has the horror
  of bitterness dyed wormwood" (*inficere* "to dye", stint 8). *dimittantur* "are let go".
- *hoc esse A quod B*: 0027 ⟦p3⟧ ⟦s5⟧ (above) only.

**Glossary additions** (from 238B; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *quale* (substantive, the category's name) | the of-what-quality | 239B | **Extends §0 *quale* "of what quality"** to the noun; *quales / qualia / qualis* "of what quality" (above) |
| *titulus* | title | 239B | |
| *nimis curiosus* | exceedingly curious | 239A | *nimis* "exceedingly" (stint 9) |
| *consimilis; innasci* | very like; to be born in | 239B / 239A | |
| *dupliciter; simpliciter* | doubly; simply | 239C | |
| *subjicere* (to add below) | to subjoin | 238C | by sense; *subjicere* "to subject" (stint 4) elsewhere |
| *studiosus* (of a teacher) | zealous | 238D | by sense; "virtuous" (stint 6) for the ethical pair |
| *verisimilis* | likely | 238D | |
| *gravari* | to be loath | 238D | P29 |
| *acumen* | sharpness | 238D | |
| *disceptatio* | debate | 240A | *disputatio* "disputation" (§0) kept apart |
| *adumbratio; calumnia* | adumbration; calumny | 240B | |
| *probare; approbare* | to prove; to make good | 240C / 240D | kept apart |
| *diuturnus; diuturnissime; perdurabilis* | lasting; most lastingly; enduring | 240D / 243A / 243B | *diuturnitas* "long continuance", *perdurare* "to endure" (stint 9) |
| *permanens; permanentior* | permanent / remaining; more permanent | 240D | |
| *frigiditas* | coldness | 241A lemma | *frigus* "cold" (stint 6) kept apart |
| *calefactio; perfrictio* | heating; chilling | 242C | |
| *multiplex; multiplicatio; multipliciter* | manifold; multiplication; in many ways | 241B | |
| *indiscrete* | without distinction | 241D | |
| *humanitas; persona; parvulus; pubescens* | humanity; person; little child; coming to puberty | 241D | |
| *meditari* | to study | 242B | |
| *validus* (of a passion, a body); *fortis* | powerful; strong | 242B / 244C | *validus* "valid" (stint 8) for arguments |
| *decoctus; vegetus* | wasted; vigorous | 242B | |
| *triangulus; angulus rectus / directus* | triangle; right angle | 242B | |
| *adulterium; adulter* | adultery; adulterer | 242B | |
| *Ethica* (Aristotle's) | *Ethics* | 242C | book title, italic |
| *cicatrix; insanabilis* | scar; incurable | 242C | |
| *inveteratio* | inveteration | 244A | *inveteratus* "inveterate" (stint 8) |
| *syllabatim; intercise; imperitia* | syllable by syllable; brokenly; unskill | 243A | |
| *receptio* | reception | 243A | |
| *glaucus; aduncus; nares; nasus; curvitas; caecitas* | grey; hooked; nostrils; nose; curvature; blindness | 243B / 243D | |
| *augmentum; incrementum; auctior* | increase; increment; more augmented | 243D | §0 *augmentum* "increase" |
| *lac; caseus; defigere; constipare; acidus* | milk; cheese; to fix; to compact; acid | 244A | |
| *pugillator; pugil; pugillatorius* | pugilist; boxer; pugilistic | 244A | **kept apart**: Boethius's point (245A–B) is that *pugillatores* are named from natural potency, *pugiles* from the art |
| *cursor; sura* | runner; calf | 244A / 244C | |
| *salubris; insalubris* | salubrious; insalubrious | 244A | kept apart from *sanus* "healthy" (stint 6): ⟦p3⟧ ⟦s3⟧ calls sick men salubrious |
| *potens* | potent | 245C | kin to *potentia* "potency" |
| *actu* | in act | 244D | |
| *durus; mollis; secari; sectio* | hard; soft; to be cut; cutting | 244B | |
| *luxuria; luxuriosus* | luxury; luxurious | 245A | |
| *denuntiare* | to announce | 245B | |
| *passibilis* | passible | 245D | §0 |
| *dulcedo; amaritudo; austeritas; mel; absinthium* | sweetness; bitterness; austerity; honey; wormwood | 245D / 246D | |
| *gustus; tactus; gustare* | taste; touch; to taste | 246C / 246D | |
| *perfectivus* | perfective | 246C | *passionis perfectiva* "perfective of a passion" |
| *convenientia* (agreement) | agreement | 246A | by sense, against *distantia*; "fittingness" (stint 9) elsewhere |
| *finis* | limit | 246B | *terminare* "to bound" (stint 6) |
| *dimittere; subire* | to let go; to undergo | 246D | |
| *edisserere* | to set forth | 246A | |

**Persons and books.** *Socrates*, *Plato* (241D); Aristotle's *Ethics* (242C); *quidam summus orator* (unnamed, 242B).

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nondum / minime / ne* in 0026–0028 was reread against
the English. One fired (243A, the doubled *im-*). No flip of ours. Checked closely:
- **0026:** ⟦p1⟧ s1 (*non est verum*), s2 (*dici … non potest*), s3 (*non dubitas*, *non proferes*), s4 (*non poterit*), s5 and s8 (*sumi non
  oportere* ×2; above); ⟦p2⟧ lemma (*nisi saepe*, *non erit inutile*); ⟦p3⟧ s1 (*nunquam … nisi*), s2 (*minime*); ⟦p5⟧ s2 (*non statim*, *non est
  mirabile*), s4 (*non discrepant*), s6 (*non aut … aut*), s7 (*non uno modo*), s12 (*non tenetur*, *non est*), s14 (*negent*, *nihil
  distare*), s16 (*nullus arbitretur*), s17 (*non debet*, *non enim potest*, *nullum*).
- **0027:** ⟦p3⟧ s3 (*Nihil … minus*), s5 (*nihil differt*), s8 (*nihil intererit*), s11 (*non diffinitio*, *non ante perspecta*), s16 (*non
  tenentur*), s17 (*nihil impedit*); ⟦p4⟧ lemma (*nisi forte* ×2, *non videntur … neque*); ⟦p5⟧ s3 (*non una tantum*), s8 (*non ad
  aequivocationem*), s12 (*ne distent*), s13 (*non ab Aristotele*), s14 (*neque … neque*), s17 (*nihil*, *nec potius*, *nisi quod*, *nihil
  aliud*), s18 (*non nisi tantum*), s19 (*non discrepet*), s20 (*non specie*), s23 (*non facile*), s24 (*non pereat*), s25 (*nulla vi*), s30
  (*nisi … non est*, *neque … neque*), s31 (*non putat*), s32 (*ut non*), s33 (*non tamen*, *nec perpetuo*), s36 (*non dispositio*); ⟦p6⟧ lemma
  (*non multum*, *non dicuntur*); ⟦p7⟧ s1 (*non fortiter*, *non dicimus*), s2 (*nondum*, *non tamen adhuc*), s4 (*non diuturnam*, *non dicimus*),
  s5 (*neque perdurabilis*); ⟦p8⟧ lemma (*non necesse*, *non omnino*; above).
- **0028:** ⟦p1⟧ s2 (*non necesse*), s4 (the `[cj:]`), s5 (*non necesse*, *non tamen*), s8 (*non necessario*), s9 (*non statim*), s10 (*non
  omnino*, *non posse*), s11 (*non potest*, *nisi forte*, *non est*, *nec*), s12 (*non per*, *neque*, *nondum*), s13 (*nulla*, *nunquam … non*),
  s15 (*non intentione*, *neque … plus*); ⟦p2⟧ lemma (*Non enim quoniam*, *nihil pati*, *non quod*, *nihil … facile*, *non facile patiendi*,
  *non facile secari*); ⟦p3⟧ s1 (*nondum* ×2, *neque*, *non in eo*, *nec sint*, *non quod*, *non absurde*), s3 (*non enim*), s4 (*non
  speciem*), s5 (*non habeat*), s6 (*nullas*), s7 (*nondum*, *nihil absurdum*), s8 (*non ita*), s9 (*non est proposita*), s10 (*non dicuntur*,
  *non sunt*, *neque*), s12 (*nulla*), s15–s19 (above); ⟦p6⟧ lemma (*non quod*, *neque*, *nec* ×2); ⟦p7⟧ s1 (*non tamen*, *non quod*, *nec
  quod*), s2 (*neque*, *nec vero … ab ulla*, *non idcirco*), s5 (*non quod*).

**placitum sites:** none in 0026–0028 (grep confirmed).

**Apparatus fired in 0026–0028:** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (243B, polarity) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0
`[fig:]`. 1 pending patch (P29).

**verify-english 7769:** fails only on the missing chunks 0029–0044 (no other line).

**For the blind read:** 0028 ⟦p1⟧ ⟦s4⟧ (243B) *difficile immutabiliter* cj (POLARITY); 0026 ⟦p1⟧ ⟦s5⟧ vs ⟦s8⟧ *omnino verum* / *rem ipsam in sua
diffinitione sumimus* (polarity-adjacent); 0027 ⟦p8⟧ and 0028 ⟦p1⟧ ⟦s10⟧ *non omnino* "not altogether" (polarity-adjacent); 0028 ⟦p3⟧
⟦s15⟧–⟦s19⟧ and ⟦p2⟧ ⟦s3⟧ potency/impotency formulas (polarity-adjacent); 0027 ⟦p5⟧ ⟦s15⟧ *Habitus namque dispositio* asyndeton; 0027 ⟦p5⟧
⟦s12⟧ *ne distent … praevenit*; 0027 ⟦p3⟧ ⟦s3⟧ *minus … obscurius*; 0028 ⟦p5⟧ ⟦s5⟧ *secundum qualitatis*; 0028 ⟦p3⟧ ⟦s11⟧ *Pugilis*; 0028 ⟦p1⟧
⟦s10⟧ *genus intentionis, remissionem*; 0027 ⟦p5⟧ ⟦s28⟧ *similes* angles; 0028 ⟦p3⟧ ⟦s4⟧ *secundum genus* "a second genus"; "the
of-what-quality" for substantive *quale*.

## Stint 12 (chunks 0029–0031; 247A *Albedo autem et nigredo*–256C; 3,992 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections incl. E11, Patterns 7, 8, 8b, 9, 18), `translate/boethius-c13/RUN.md` (incl. the *non omnino* ruling),
§0–§2 and stints 1–11 above, and 0027–0028 as the style anchor. Chunk 0031 was taken as well (room to spare).

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 247B *pallidus . et*, 247C *lecturus*, 255A line starts), corners first:
- **p127** (247/248) from the 247A lemma *Albedo autem et nigredo…* (owed by stint 11) to the foot of col. 247, all of col. 248 and the foot;
  **p128** (249/250); **p129** (251/252); **p130** (253/254); **p131** (255/256) col. 255 whole and col. 256 to 256C *…ad aliud nobis est transeundum.*
- Corners: ours (col+7)/2 holds (p127–p131). w2 (col+7)/2 holds (p127 = 247/248 … p131 = 255/256). w3 (col+13)/2 holds (p130 = 247/248 …
  p134 = 255/256).
- **Foot notes: a checked zero** on p127–p130 and under col. 255 (no number, asterisk or letter; each foot viewed whole). p131's foot under
  col. 256 is stint 13's.
- **Greek** 252C Μετὰ τὰ φυσικὰ: grave accents read on w2 p129; TEI agrees; kept in the English as the Latin uses it.
- No figure; no *placitum* (grep of 0029–0031 confirmed).
- Plate reads: `data/briefs/7769-PLATE-READS-l.json`, one `"depth": "full"` entry per page (5; p131 partial).
- **Owed to stint 13: p131 col. 256 from the lemma *Suscipit autem qualitas magis et minus…* (256C) to the foot, and p131's foot** (chunk 0032).

The TEI matches the plate except P30–P31 (§2) and the `[sic:]` site below. Kept as printed, no marker:
- **Press variant 247C** (0029 ⟦p4⟧ ⟦s4⟧) *et velut delictum lecturus effunditur*: the first printing prints *lecturus* (ours p127 and w3 p130 at
  600 dpi: a tall l, no crossbar, beside the crossbarred t's of *velut*, *delictum*); w2 p127 prints *tecturus*. Both are real words; the
  first printing is the base text and construes, and the TEI follows it. Rendered literally, "as if about to read the offence". *tecturus*
  ("as if about to cover the offence", the blush as a veil) is the better sense, but a printed variant is not a conjecture: no marker (as 236D
  *quo*/*quod*). ⚑ **Question for the orchestrator:** E11 governs only where the base does not construe; here it construes but reads oddly.
  If w2's reading should be followed (patch toward w2), the English changes at one word. **For the blind read.**
- **Worn-mark rule** (RUN.md, extended): 247B lemma *et timens pallidus . et unumquodque* (0029 ⟦p3⟧ ⟦s1⟧): a point with a space before and lower
  case after (ours 600 dpi); w2 p127 *pallidus,et*; TEI comma; the English follows it.
- **Press variants**: 253A lemma *tale est; quae* (first printing; w2 colon); 255A *eadem enim qualitas* (first printing; w2 *eamdem*, which does
  not construe). The TEI follows the first printing at both.
- Blots and worn sorts the TEI reads rightly: 247C left-margin blots (*ex quadam*, *naturali*, *rationem.*; read on w3 p130 and w2 p127); 250B
  *qu·dam*; 252A *na a est* (*nata*); 255A *1apientiae*.
- Band letters agree with the TEI on every page. 254B: the gutter B stands beside the line *nominative non dici, ut virtus; nam cum virtus qua-*;
  the TEI's `[0254B]` falls after *qualitas* at the next line's head (within the band; no patch).

**Markers (2).**
- **247C, 0029 ⟦p4⟧ ⟦s5⟧** `[cj: *innaturali*; read *naturali*, "a natural"]`. All three copies print *Quocirca si hoc ex innaturali passione
  contigerit, naturali facies rubore perfunditur* (ours p127, w3 p130, w2 p127). As printed, the prefix negates the condition: a blush from an
  UNnatural passion would leave natural redness. That is the opposite of the paragraph's argument, which runs from the passing blush of shame
  to the same effect coming about by a natural passion: ⟦s7⟧ *Quod si haec quoque naturalis passio det* (the parallel for pallor), the lemma
  ⟦p5⟧ ⟦s1⟧–⟦s2⟧ *si quis naturaliter aliquid talium passus est … secundum naturalem passionem eadem fiet affectio*, and ⟦p6⟧ ⟦s1⟧ *hi si naturaliter
  contigerint*. Polarity class (a negative prefix printed against the work's own argument, as 243B *immutabiliter*; RUN.md 2026-12-20: the construe
  test does not govern it). **For the blind read** (an *innaturalis* = "inborn" reading is not attested, so far as I know; the blind read may
  weigh it).
- **255A, 0031 ⟦p1⟧ ⟦s36⟧** `[sic: *quaerunque*]`. The first printing sets *quae-|runque* (ours p131 and w3 p134: the line start worn, but *runque*
  legible at 600 dpi) and w2 p131 prints *quae-|runque* cleanly. A non-word in both printings, with no construing printing (so not E11), so
  Migne's own: Pattern 12, the sense rendered ("whatever"), as C12's 1165A *ambigitu*. (Its neighbour two lines down, *rel* for *vel*, IS a
  first-printing-only fault: P31.)

**Sense, as printed** (crux only):
- **0029 ⟦p2⟧ ⟦s1⟧, ⟦s4⟧** two printed fragments: the *Quoniam* clause (⟦s1⟧) has no main clause, the sentence turning at the printed point to
  ⟦s2⟧; ⟦s4⟧ *Non enim quod … sed quod …* has no verb of its own. Kept as fragments (as 0028 ⟦p1⟧ ⟦s4⟧). ⟦s3⟧ *albedo vero et nigredo contrariae*
  "but whiteness and blackness the contrary" (verbless).
- **0029 ⟦p4⟧ ⟦s7⟧** *verisimile est eodem infectum calore procreari*: *calore* in all copies, "begotten dyed with the same heat". *colore*
  ("colour") is what the passage wants (dyeing, pallor); *calore* construes. Crux only.
- **0029 ⟦p6⟧ ⟦s1⟧** a long period whose last member (*et quae nunc non naturales … hi si naturaliter contigerint eisdem, … vultus aspicietur*)
  changes construction twice; kept as printed. ⟦s2⟧ *aestus* "burning heat" (kept apart from *calor* "heat").
- **0029 ⟦p10⟧ ⟦s8⟧** holds two printed sentences (*…inhaeserit. [0249C] Nam si quis…*): the stamper did not split at the anchor; both stay
  inside ⟦s8⟧, anchor in place (as 0003 ⟦s94⟧). Likewise ⟦s22⟧ (*…nuncupantur. [0250C] Si qua vero…*).
- **0029 ⟦p10⟧ ⟦s11⟧** *Sed quoniam … partitus est,* a long *quoniam* clause printed as a sentence; its question is ⟦s12⟧ *Quaeri potest*. Kept
  as a fragment. ⟦s13⟧ *quem sumpsit atque habuit* (masculine *quem* after *calorem atque frigus*) "which he took and had".
- **0029 ⟦p10⟧ ⟦s15⟧** *unam eamdemque rem gemino generi speciei suae supponere* "placing one and the same thing under a twin genus of its own
  species", literal.
- **0029 ⟦p10⟧ ⟦s20⟧** *Sed quod dudum promiscue passiones affectionum nomine vocabamus* "as for our calling passions … by the name of
  affections" (*affectio* "affection", §0; *passio* "passion").
- **0029 ⟦p10⟧ ⟦s22⟧** *ut hic sit integrum passionum affectionumque et habitus augmentum* "an entire increase of passions and affections and
  habit"; *augmentum* "increase" (§0).
- **0030 ⟦p1⟧ ⟦s2⟧, ⟦s4⟧** *formosos*, *formosus*: Boethius's point is that *formosus* is denominated from *forma*. The English "beautiful" hides it,
  so the Latin stands beside the English (§1.3), as *figuratus* "figured".
- **0030 ⟦p1⟧ ⟦s3⟧** *qualitas formaque nominatur: Has autem*: the colon and capital are printed; kept (Pattern 8).
- **0030 ⟦p1⟧ ⟦s6⟧** *est enim figura (ut geometrici diffiniunt) quae sub aliquo vel aliquibus terminis continetur*: definition with a noun
  subject, kept first; *terminus* "boundary" (stint 7, the geometric sense).
- **0030 ⟦p1⟧ ⟦s9⟧** *in dilatione quadam et spatio* (all copies) "in a certain extension and space".
- **0030 ⟦p3⟧ ⟦s2⟧** *mente atque animo judicantibus* "judge … with mind and spirit". **Departure** from §0/stint 4 (*animus*, *mens* both
  "mind"): the pair stands together here, and "with mind and mind" says nothing. By sense, this one site. Logged.
- **0030 ⟦p3⟧ ⟦s6⟧** *nec vero illud quoque distat, quod dicitur lene* "nor indeed is that which is called smooth distant from it either":
  i.e. smoothness too is a position of parts (⟦s7⟧). Polarity checked.
- **0030 ⟦p3⟧ ⟦s12⟧** *enumerationes … hic terminat* "here brings to a bound the enumerations" (*terminare* "to bound", stint 6).
- **0030 ⟦p3⟧ ⟦s15⟧** *elementi vicem* "the place of an element" (the book as an elementary text); *aditus atque pons* "an approach and a
  bridge".
- **0030 ⟦p3⟧ ⟦s19⟧** *ut nos ad exquirendas alias qualitates, non solum propriorum doctorum, sed etiam nostrorum aliquid inveniendi incitator,
  admitteret*: the nominative *incitator* stands in apposition to the subject of *admitteret*; "that he, an inciter of finding something not only
  of the proper teachers but also of our own, might admit us to seeking out other qualities". Printed so in both printings; literal.
- **0030 ⟦p3⟧ ⟦s20⟧** *quae sit hujusce propositionis sententia*: an indirect question with no mark, object of *contexit*; "what the sense of this
  proposition is, the following order of the exposition has woven together".
- **0030 ⟦p4⟧ ⟦s1⟧** (lemma) *ut cursor aut, pugillator*: the comma after *aut* is printed (both printings, TEI); kept, "as runner or, pugilist".
- **0030 ⟦p4⟧ ⟦s4⟧–⟦s5⟧** (lemma) *a virtute studiosus* "from virtue one is called zealous (*studiosus*)". **Departure** from the glossary's
  ethical *studiosus* "virtuous" (stint 6): the lemma's point is that *studiosus* is NOT named denominatively from *virtus*, and "virtuous" is
  denominated from "virtue" in English, so it would make the English assert the opposite. "zealous" (stint 11's sense rendering) keeps the
  point. Same in 0031 ⟦s23⟧–⟦s26⟧ (there Boethius's own examples are *probus*, *sapiens*: "upright", "wise").
- **0031 ⟦p1⟧ ⟦s5⟧** *quales quidem quia alia qualitate participant*: *alia* (ablative) "in another quality", as printed.
- **0031 ⟦p1⟧ ⟦s7⟧–⟦s14⟧** *pugil* "boxer", *pugillator* "pugilist", *pugillatorius* "pugilistic" (stint 11, kept apart: this is the passage the
  distinction serves). *palaestra* "the palaestra", *palaestricus* "palaestric", *palaestrizare* "to wrestle", *pugillare* "to box".
- **0031 ⟦p1⟧ ⟦s12⟧–⟦s13⟧** *Cur enim dicitur cursor, si interrogemur …? dicimus …*: direct questions, lower case after `?` kept (Pattern 8).
- **0031 ⟦p1⟧ ⟦s14⟧** *pugillator qui nondum est pugilis* (all copies): genitive *pugilis*, "who is not yet of a boxer" (as 0028 ⟦p3⟧ ⟦s11⟧
  *Pugilis*). Construes as a genitive of description; crux only.
- **0031 ⟦p1⟧ ⟦s17⟧** *Ut hoc scilicet demonstraret …* a purpose clause printed as a sentence (hanging on ⟦s16⟧, the quoted lemma); kept.
- **0031 ⟦p1⟧ ⟦s19⟧** Boethius's re-quotation of the lemma (*Non ita esse secundum potentiam naturalem, quemadmodum etiam in disciplinis…*) as
  reported speech after *dicens*, roman, unquoted; rendered as he gives it.
- **0031 ⟦p1⟧ ⟦s20⟧** *qui ad eas sunt continentes* "who are connected to them" (*continens* "connected", stint 8).
- **0031 ⟦p1⟧ ⟦s21⟧** *Docuit igitur omnia quae a quibusdam qualitatibus dici putarentur, vere quoque a qualitatibus non praedicari*: rendered in
  the printed order, "that all things which were thought to be said from certain qualities are also not truly predicated from the qualities";
  the sense is "not all" (the limiting case of the nameless qualities follows). **Polarity-adjacent; for the blind read.**
- **0031 ⟦p1⟧ ⟦s28⟧** *Dat … pluralitatis calculum* "gives the vote of plurality" (stint 1's *calculum* "vote").
- **0031 ⟦p1⟧ ⟦s32⟧, ⟦s34⟧** two *quoniam* clauses printed as sentences (the first resumed by ⟦s33⟧'s *hoc addidit*, the second by ⟦s35⟧); kept as
  fragments.
- **0031 ⟦p1⟧ ⟦s33⟧** *aut quomodolibet, aliter, id est …*: the printed commas kept, "or in any way you please, otherwise, that is …".
- **0031 ⟦p3⟧ ⟦s10⟧** *Contraria enim propriis nominibus … nominari, … habere tamen justitiam aliquam contrarietatem*: the objectors' view in
  reported speech (infinitives, no governing verb but ⟦s9⟧'s *putant*); rendered as their claim, closed by *quod omnino falsum est* "which is
  altogether false" (*omnino* with no negative).
- **0031 ⟦p3⟧ ⟦s11⟧** *habitudines* "habitudes" (§0 stint 8).
- **0031 ⟦p3⟧ ⟦s14⟧** *inauditio … invisio* "non-hearing … non-seeing" (the cited words in their bare form, as Boethius's examples of forms
  nobody uses).
- **0031 ⟦p4⟧ ⟦s3⟧** (lemma) ***nec omnino talium aliud*** "nor at all any other of such": a *non omnino*-class site (RUN.md ruling: by the sense
  of the site, logged). Here the sense is total exclusion (no predicament but *quale* fits), so "at all", not "altogether". Logged for the
  blind read's *non omnino* sweep.
- **0031 ⟦p4⟧ ⟦s1⟧, ⟦s3⟧; ⟦p2⟧ ⟦s1⟧** *quale* as the category's name (*secundum quale*, *nisi quale*) "the of-what-quality" (stint 11 ruling);
  *quale* as predicate "of what quality".
- **0031 ⟦p5⟧ ⟦s2⟧** *idcirco quod neque qualitas, neque ad aliquid, neque ubi, nec quando, nec aliud ullum praedicamentum est, … nisi sub sola
  qualitate*: printed *qualitas* in both printings (ours p131, w2 p131). As printed the sentence says justice is "neither quality … except under
  quality alone", self-contradictory; the lemma it paraphrases (⟦p4⟧ ⟦s3⟧) has *nec quantitas*, so *quantitas* is what was meant. A real word,
  not a negation, and it construes: by the stint-8 ruling, crux only, rendered literally ("neither quality"). ⚑ **Question for the
  orchestrator:** this is the 210B *proprietas* / 0018 *maximae* class with a sharper edge (the English asserts a contradiction); if a `[cj:
  *qualitas*; read *quantitas*, "quantity"]` is wanted, it is a one-bracket addition. **For the blind read.**
- *hoc esse A quod B*: no instance in 0029–0031.

**Glossary additions** (from 247A; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *color; coloratus* | colour | 247A | |
| *rubor; rubeus; rubescere; ruber / rubrum* | redness; red; to blush; red | 247B / 247A / 247A / 255A | *rubeus* (the man) and *rubrum* (the colour) both "red", logged |
| *pallor; pallidus* | pallor; pallid | 247C / 247A | |
| *verecundia; timor; metuere; timere* | shame; fear; to be afraid; to fear | 247B | |
| *innasci* | to be born (from) | 247A | stint 11 "to be born in" |
| *probabilitas* | probability | 247B | *rationis probabilitas* "the probability of the reasoning" |
| *praecordia* | the vitals | 247C | |
| *aestus* | burning heat | 248A | kept apart from *calor* "heat" |
| *decoquere; perurere* | to boil down; to burn through | 248A | |
| *infans* | infant | 247D | |
| *comessatio; comessator; comessari* | revelling; reveller; to revel | 248C | |
| *dissolutio; solvi* | dissolution; to be dissolved | 248C / 248C | |
| *dementia; demens; ira; iracundia; iracundus; iratus* | madness; mad; anger; irascibility; irascible; angered | 248D / 249C | |
| *alienatio* | alienation | 248D | of the mind |
| *contristatus* | saddened | 249A | |
| *duplicitas* | doubleness | 249D | |
| *persentire* | to feel through | 249D | |
| *filum* | thread | 250A | *ordine et filo quodam* |
| *possibilitas* | possibility | 250B | |
| *promiscue* | indiscriminately | 250B | |
| *calefacere* | to heat | 250B | *calefactio* "heating" (stint 11) |
| *prolixitas; brevitas; planities; longinquitas* | prolixity; brevity; plainness; length | 250C | |
| *figuratus; formosus* | figured; beautiful (*formosus*) | 251A | Latin kept beside where the derivation is the point |
| *triangulum, triangulus; quadratum, quadratus; quadrangulus; circulus* | triangle; square; quadrangular; circle | 250D / 251A | |
| *triangulatio; quadratura* | triangulation; quadrature | 251A | |
| *geometrici* | the geometers | 251A | |
| *dilatio* | extension | 251B | |
| *rarus; spissus; raritas; spissitas; spissitudo* | rare; dense; rarity; density; denseness | 251B / 251C / 252A | *spissitas* and *spissitudo* kept apart |
| *spongia; pumex; caverna; surculus; rima* | sponge; pumice; hollow; twig; cleft | 251D | |
| *ferrum; adamas; argentum; lima* | iron; adamant; silver; file | 252A | |
| *eminere; deprimere; extremitas* | to stand out; to press down; extremity | 252A | |
| *elementum; aditus; pons; introitus* | element; approach; bridge; entrance | 252B | |
| *incitator* | inciter | 252C | |
| *aptitudo* | aptitude | 252D lemma | |
| *palaestra; palaestricus; palaestrizare; pugillare* | the palaestra; palaestric; to wrestle; to box | 252D / 253C | |
| *studiosus* (lemma 252D, of the denomination point) | zealous | 252D | departure, above |
| *probus; sapiens; bonitas* | upright; wise; goodness | 254B | |
| *denominatio* | denomination | 254B | as stint 9 |
| *pluralitas* | plurality | 254C | stint 8 |
| *medietas* (of colours) | the middle | 255A | stint 8 *medietas* "middle" |
| *illiberalitas; imprudentia* | illiberality; imprudence | 255D | |
| *surditas; caecitas; inauditio; invisio; visus; auditus* | deafness; blindness; non-hearing; non-seeing; sight; hearing | 256A | |
| *subnectere* | to subjoin | 256C | *subjicere* "to subjoin" (stint 11, by sense) shares the English; logged |
| *animus* (with *mens*) | spirit | 251D | departure, this site only (above) |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nondum / minime / haud / ne* and every negating *in-/im-* in
0029–0031 reread against the English. One fired (247C *innaturali*). No flip of ours. Checked closely:
- **0029:** ⟦p1⟧ lemma (*non similiter*); ⟦p2⟧ s2 (*Non autem eodem modo*), s3–s4 (*non quod … sed quod*); ⟦p4⟧ s1 (*ex non longi temporis*), s5
  (the `[cj:]`), s8 (*quod naturale non est*); ⟦p6⟧ s1 (*nondum natus*, *non naturales*), s3 (*nondum geniti*), s4 (*non quod*); ⟦p7⟧ lemma (*non
  facile praeterit*); ⟦p8⟧ s3 (*non … solum*); ⟦p9⟧ lemma (*qualitates vero minime* ×3, *non enim dicimur*, *neque … nec*, *non naturales*, *omnino
  immobiles* (no negative), *non enim iracundus*); ⟦p10⟧ s1 (*non obscura*), s2 (*immutabiliter permanerent*; *non qualitates*), s3 (*non permanet*,
  *non vocatur*), s4 (*nullo modo*, *non qualitas*, *non ita*), s5 (*Non igitur … haud multo*), s8 (*non idcirco … sed si*), s10 (*non permanent*,
  *non qualitates*), s16–s17 (*eo modo minime*), s19 (*non secundum … sed*), s20 (*non longa*); s25 (*ne aut … aut*).
- **0030:** ⟦p1⟧ s3 (*nullus dubitat*), s6 (*non est qui dubitet*); ⟦p3⟧ s2 (*nec solum … sed etiam*, *non oportere*), s3 (*non qualitas*), s5
  (*nullum corpus*), s6 (*non qualitas, nec … distat*), s7 (*neutra … neutra*), s8 (*non aequalis*), s10 and s12 (*Non igitur*), s13 (*Non sunt
  tamen*), s15 (*nec perfectam*), s16 (*ne … nondum*), s18 (*non ingredientibus*), s19 (*non solum … sed etiam*); ⟦p4⟧ lemma (*non sint posita*, *non
  contingit*, *a nulla qualitate*, *Non enim posita sunt*, *non dicitur*, *non denominative*, *Non autem in pluribus*).
- **0031:** ⟦p1⟧ s5 (*non sit … non secundum eam*), s6 (*nullo proprio nomine*), s9 (*nondum … non secundum*), s10 (*non est*), s11 (*non eodem modo*,
  *distincta non est*), s12, s14 (*nondum*), s16 (*non sunt posita*, *impossibile*), s17 (*non vocari*, *non esset*), s18 (*a nulla*), s19 (*non ex
  potentia*, *Non ita*), s21 (above), s23 (*non dici*, *non secundum eam*), s25 (*nulla*), s26 (*neque … neque*, *non dicitur*), s27 (*non omisit*,
  *non potest*, *non dicantur*), s32–s35 (*non dicerentur*, *non esset*, *non secundum nomen*, *non sit*, *neutra*, *non denominative*); ⟦p2⟧ lemma
  (*non autem in omnibus*, *nihil contrarium*); ⟦p3⟧ s1 (*non est* ×2, *nullus*, *non habent*), s2 (*non potest*), s3–s7 (*Non est igitur*, *non
  esse*, *nihil*, *non in omni*, *non est*, *nec … neque … neque … nec ulla*, *non esse proprium*), s9 (*non esse contrariam*, *non tamen*), s10
  (*non contrarii*, *non sit inventum*), s11 (*nunquam … nisi*; *immutabiliter*), s12 (*neque … verum*), s14 (*Nullus … neque … nec*); ⟦p4⟧ lemma
  (*Nullum … nec … nec … nec … nec omnino … nisi*); ⟦p5⟧ s2 (*neque qualitas* (above) *… nec … nisi*, *non est dubium*).

**placitum sites:** none in 0029–0031 (grep confirmed).

**Apparatus fired in 0029–0031:** 1 `[sic:]` (255A) · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` (247C, polarity) · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0
`[fig:]`. 2 pending patches (P30, P31).

**verify-english 7769:** fails only on the missing chunks 0032–0044 (no other line).

**For the blind read:** 0029 ⟦p4⟧ ⟦s5⟧ *innaturali* cj (POLARITY); 0029 ⟦p4⟧ ⟦s4⟧ *lecturus* / w2 *tecturus* (press variant); 0031 ⟦p5⟧ ⟦s2⟧
*neque qualitas* (cj *quantitas*?); 0031 ⟦p1⟧ ⟦s36⟧ `[sic: *quaerunque*]`; 0031 ⟦p1⟧ ⟦s21⟧ *omnia … non praedicari* (polarity-adjacent); 0031 ⟦p4⟧
⟦s3⟧ *nec omnino* "at all" (*non omnino* sweep); 0029 ⟦p4⟧ ⟦s7⟧ *calore* (*colore*?); 0030 ⟦p3⟧ ⟦s19⟧ *incitator*; 0030 ⟦p4⟧ ⟦s4⟧ *studiosus*
"zealous" (departure); 0031 ⟦p1⟧ ⟦s14⟧ *pugilis*; 0029 ⟦p2⟧ ⟦s1⟧/⟦s4⟧ fragments; 0030 ⟦p3⟧ ⟦s2⟧ *animo* "spirit".

## Stint 13 (chunks 0032–0034; 256C *Suscipit autem qualitas*–264B; 3,347 Latin words)

**Read first:** the C13 brief and every file it names (tier brief, C8–C10, C1, C12 briefs, C12 RUN.md rulings, `translation-style.md`
register, plate and pattern sections incl. E11, Patterns 7, 8, 18), `translate/boethius-c13/RUN.md` (incl. the 256B, *studiosus* and *non
omnino* rulings), §0–§2 and stints 1–12 above, and 0031 as the style anchor. Chunk 0034 was taken as well (room to spare): Book III ends,
the LIBER QUARTUS head and the Book IV prologue to 264B.

**The owed 0031 edit (orchestrator ruling, RUN.md 2026-12-20).** 0031 ⟦p5⟧ ⟦s2⟧ (256B) now reads "that it is neither quality [cj: *qualitas*;
read *quantitas*, "quantity"], nor towards something …". Class: paraphrase-against-its-own-lemma (the lemma 0031 ⟦p4⟧ ⟦s3⟧ has *nec quantitas*;
as printed the sentence says justice is "neither quality … except under quality"). Nothing else in 0031 was touched. ⚑ **Form, for the
orchestrator:** the bracket is additive (Pattern 18; the work's six earlier `[cj:]` sites, e.g. 0001 "vacated [cj: *vacatur*; …]", 0029 "an
unnatural [cj: *innaturali*; …]", all keep the printed word's English and put the reading in the bracket), so "quality" stays before the
bracket and "quantity" stands inside it, as RUN.md's "one bracket; English otherwise unchanged" also reads. If the ruling meant the English word
itself to become "quantity", that is a one-word change at this site.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 259A, 262A, 263C, 264B on ours; 259D, 262A, 264B on w2), corners first:
- **p131** (255/256) col. 256 from the lemma *Suscipit autem qualitas magis et minus…* (256C, owed by stint 12) to the foot; **p132** (257/258);
  **p133** (259/260); **p134** (261/262); **p135** (263/264) the top band (263A, 264A), the LIBER QUARTUS head, the left column, and col. 264 to
  264B *…de habendi aequivocatione tractasse.* above the *DE OPPOSITIS* head.
- Corners: ours (col+7)/2 holds (p131–p135). w2 (col+7)/2 holds (p131 = 255/256 … p135 = 263/264). w3 (col+13)/2 holds (p134 = 255/256, p138 =
  263/264).
- **Foot notes: a checked zero** on p131 (under col. 256) and p132–p135 (no number, asterisk or letter; each foot viewed whole).
- **Greek:** 259D ἐπιχείρημα (w2 600 dpi: smooth breathing, acute on -ει-); 262A Περὶ γενέσεος καὶ φθορᾶς (first printing γενέσεος, w2 γενέσεως,
  stint 1's press variant) and Μετὰ τὰ φυσικὰ (w2 graves). TEI agrees with the first printing; kept in the English as the Latin uses it.
- No figure; no *placitum* (grep of 0032–0034: 0).
- **LIBER QUARTUS (p135).** A full-width head between rules under the top band (263A left, 264A right); below it 263B (left) and 264B (right),
  one gutter B serving both. The TEI's `[0264A]` → `## LIBER QUARTUS.` → bare `[0263]` → `[0263B]Expeditis` is plate order (stint 1's descent,
  confirmed). The English carries "BOOK FOUR." and the bare anchor as 0013 and 0026 do.
- Band letters agree with the TEI on every page.
- Plate reads: `data/briefs/7769-PLATE-READS-m.json`, one `"depth": "full"` entry per page (5; p131 and p135 partial).
- **Owed to stint 14: p135 col. 264 from the *DE OPPOSITIS* head (264B) and its lemma to the foot** (chunk 0035).

The TEI matches the plate except P32–P34 (§2). Kept as printed, no marker:
- **Press variant 264B** (0034 ⟦p6⟧ ⟦s13⟧): w2 p135 prints *necesse igitur fuit motu dicere*; the first printing (ours, w3) *fuit de motu dicere*.
  The TEI follows the first printing. Crux only.
- Filled points that look like commas at 300 dpi: 259A *quale est. Nam* (0032 ⟦p8⟧ ⟦s2⟧–⟦s3⟧), 263C *non putat. Cujus* (0034 ⟦p6⟧ ⟦s3⟧–⟦s4⟧):
  points at 600 dpi; TEI points kept.
- Specks over commas (TEI commas): 258A *ipsam est,. omnes*; 258D *quadratum,; neque*, *est,; suscipiunt*. Specks with nothing in the TEI: 256D
  *qualitatis .exclusit*, *alterum. altero*; 257A *relaxatio.in*.

**Markers (in 0032–0034): none.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`. Outside the range:
1 `[cj:]` added at 0031 ⟦p5⟧ ⟦s2⟧ by ruling (above).

**Sense, as printed** (crux only):
- **0032 ⟦p1⟧ ⟦s2⟧** (lemma) *Sed et ipsa crementum suscipiunt*: *crementum* "growth" (kept apart from stint 11's *incrementum* "increment").
  *ipsa* (neuter plural) has no expressed antecedent; "they themselves". *non tamen omnia, sed plura* "yet not all, but most".
- **0032 ⟦p1⟧ ⟦s4⟧** (lemma) *non multum aiunt magis et minus dici*: "not much" (stint 7's *non multum*; Boethius does not gloss it here).
  *justitia … a justitia* "than justice" (*a* with the comparative, stint 6); Boethius's re-quotation ⟦p2⟧ ⟦s8⟧ drops the *a* (*justitiam justitia*):
  the same English.
- **0032 ⟦p2⟧ ⟦s1⟧** *quod tractata ratione ab integra proprietate qualitatis exclusit* "which, the account having been handled, he has shut out
  from the entire property of quality".
- **0032 ⟦p2⟧ ⟦s2⟧, ⟦s5⟧–⟦s6⟧, ⟦s11⟧** *intendi* "to be intensified"; *intentio* "intension" (§0 stint 7), *relaxatio* "relaxation" (kept apart from
  *remissio* "remission", stint 9).
- **0032 ⟦p2⟧ ⟦s11⟧, ⟦s13⟧, ⟦s15⟧** reported opinions with no governing verb (infinitives), each a printed sentence; rendered "For that …", "But
  that …" as their claims.
- **0032 ⟦p2⟧ ⟦s12⟧** *Alia vero quae … non diceret …*: *Alia* is the second *sententia*; "But another, which would say …". Printed as a sentence
  without a main verb; kept.
- **0032 ⟦p2⟧ ⟦s14⟧** *posse sub examine compositionis venire*: all copies *compositionis* (ours p132, w2). Rendered literally, "can come under the
  examination of composition". The sense wanted is probably *comparationis* ("the scale of comparison", as ⟦s19⟧ *sub comparatione cadunt*), but
  *compositionis* construes and the sentence does not reverse; crux only. **For the blind read.**
- **0032 ⟦p2⟧ ⟦s20⟧–⟦s21⟧** *grammatica, id est litteratura* "grammar, that is, letters"; *litteratus* "lettered"; *Donatus grammaticus* "Donatus the
  grammarian".
- **0032 ⟦p3⟧** (lemma) *Triangulus vero et quadrangulus*: "the triangle and the quadrangular" (stint 12's glossary: *triangulus* "triangle",
  *quadrangulus* "quadrangular"); singular verb *videtur* kept ("do not seem" only because English needs the plural with two subjects).
- **0032 ⟦p4⟧ ⟦s4⟧** *si qua vero non suscipiunt, nullo modo sunt* "but if any do not receive it, in no way are they" (understand: forms of the
  circle or square).
- **0032 ⟦p4⟧ ⟦s5⟧–⟦s9⟧** *figura quae parte altera longior dicitur* "the figure which is called longer on one side" (the oblong). ⟦s6⟧ *quam quatuor
  lineae aequae sibi quidem non sunt* (all copies *quam*): rendered "whose four lines", taking *quam* as a relative of reference; ⟦s9⟧ *Ut qui circuli
  circulus, qui quadrati quadratus …* is elliptical (understand *diffinitionem suscipiunt … est*) and is rendered word for word with the plate's
  commas, "As those of the circle a circle, those of the square a square …".
- **0032 ⟦p4⟧ ⟦s10⟧** *neque omnino circulus est* "neither is it at all a circle": a *non omnino*-class site (RUN.md ruling); total exclusion
  (the triangle does not take the circle's definition), so "at all". Logged for the blind read's sweep. (⟦s8⟧ *omnino eadem sunt* and ⟦s10⟧ *omnino
  enim utraque … disjuncta sunt* have no negative: "altogether".)
- **0032 ⟦p6⟧ ⟦s4⟧** *non omnes qualitates aequae magis minusve suscipiunt*: *aequae* adjective (nominative plural), "not all qualities alike
  receive".
- **0032 ⟦p6⟧ ⟦s5⟧** *quod haec eadem in relatione reperias* "because thou mayest find these same things in relation" (§1.4).
- **0032 ⟦p8⟧ ⟦s7⟧** Boethius's re-quotation of the 177A lemma (*diversorum generum et non subalternatim positorum diversae species et differentiae
  sunt*) has no colon before it on the plate; none supplied (Pattern 8). *subalternatim* "subalternately" (stint 3).
- **0033 ⟦p1⟧ ⟦s1⟧, ⟦s15⟧** Boethius's two quotations of the lemma differ from it and from each other (*Pene enim ea quae sunt in omnibus his
  generibus*; *Pene enim in omnibus qualitatibus genera*): each rendered as he gives it, roman, unquoted.
- **0033 ⟦p1⟧ ⟦s4⟧** accusative-and-infinitive with no governing verb (the content of the *argumentatio*): rendered as the claim, "Among affections
  and habitudes of this kind, those alone which are genera among them can be brought back to towards something …". *reduci ad aliquid* keeps
  "towards" (the category).
- **0033 ⟦p1⟧ ⟦s13⟧** Boethius's paraphrase of the lemma has *alicujus dicitur scientia* where the lemma (0032 ⟦p9⟧ ⟦s3⟧) has *disciplina*:
  "knowledge" as he gives it.
- **0033 ⟦p1⟧ ⟦s2⟧, ⟦s15⟧–⟦s17⟧; ⟦p3⟧ ⟦s2⟧** *singulatim esse* "to be singly"; *a singulatim scientia* (adverb used as an adjective, all copies)
  "from knowledge singly". Kept apart from *singularis* "singular" and *singula* "single" (stint 4).
- **0033 ⟦p3⟧ ⟦s2⟧** *perhibetur* "is held" (so 0034 ⟦p3⟧ ⟦s4⟧).
- **0033 ⟦p3⟧ ⟦s7⟧** *illi quoque genere ipso carendum est* "by him the genus itself too must be lacked" (the gerundive kept).
- **0033 ⟦p3⟧ ⟦s9⟧** *hujusmodi habitudines quae in alterius relativis species sunt* "which in the relatives of another are species" (species whose
  genus is a relative), literal.
- **0033 ⟦p6⟧** (lemma) *Suscipit autem facere et pati* and *suscipit igitur magis et minus, facere et pati*: singular verb with the paired subject,
  as printed ("Doing and suffering … receives"; stint 7's *Talium est … et tempus et locus*).
- **0033 ⟦p7⟧ ⟦s2⟧** the Greek titles are carried as printed; *in physicis* (lower case) "in the *Physics*" (book title, §0 "Persons and books"),
  so ⟦s11⟧. *intentionem imminutionemque* "intension and lessening" (*imminutio* kept apart from *diminutio* "diminution"). The English has
  "doing and suffering" at *patre*: P32.
- **0033 ⟦p7⟧ ⟦s9⟧** *consideratur a quo veniat* "is considered as to whom it comes from".
- **0033 ⟦p8⟧** (lemma) *de situm esse* "about being situated" (*situs* "situation", §0); *quia habere quidem significat* "because having indeed
  signifies"; *in lyceo* "in the Lyceum".
- **0034 ⟦p2⟧ ⟦s1⟧** a printed fragment: *Positio quidem quoniam … numerata est, sed quoniam … denominetur.* (the second *quoniam* clause is answered
  by ⟦s2⟧ *Ita cum sit positio relativa …*); kept as printed.
- **0034 ⟦p2⟧ ⟦s3⟧** *positum* "placed", the Latin beside it (§1.3: the derivation from *positio* is the point). *ponere* keeps "posit" for names
  (stint 9); *ponitur* (⟦s5⟧) "is placed".
- **0034 ⟦p2⟧ ⟦s8⟧** Boethius's quotation of the 262B lemma (*De reliquis vero, id est, quando, et ubi, et habere; propterea quia …*) differs from
  it; rendered as he gives it. *eorum praedicta ponit exempla* "he puts the aforesaid examples of them".
- **0034 ⟦p3⟧ ⟦s3⟧** *Locum enim ubi, tempus vero quando, comitatur*: *ubi* and *quando* subjects, *locum*, *tempus* objects: "For where accompanies
  place, but when, time."
- **0034 ⟦p3⟧ ⟦s5⟧–⟦s6⟧** *infinite* "infinitely" against *diffinite* "definitely" (stint 10): two Latin words, kept apart from *indiffinite*
  "indefinitely".
- **0034 ⟦p3⟧ ⟦s11⟧** *nunc esse Orientis imperatorem, qui nunc Anastasius appellatur*: no subject for *esse*; "that there is now an emperor of the
  East, who is now called Anastasius". ⟦s12⟧ *Futurum autem esse aliquem, quae scilicet …* is a fragment (the infinitive hangs on ⟦s11⟧'s
  *Dicimus*); kept, "But that someone is going to be: which things …". *Apollinares ludi* "the Apollinarian games".
- **0034 ⟦p4⟧ ⟦s1⟧** *Habere autem est quoddam extrinsecus veniens, … in se retinere*: *quoddam … veniens* taken as the object of *retinere*
  ("Having is to retain in oneself something coming from outside …").
- **0034 ⟦p6⟧ ⟦s1⟧** *sicut ipse Categoriae prosunt* (masculine *ipse*, all copies): Pattern 9, "the *Categories* themselves". *non ignorans* has no
  expressed subject (Andronicus, or Aristotle in his report); "not being ignorant". *fuisse propositum* "there had been a proposal".
- **0034 ⟦p6⟧ ⟦s2⟧** *Sed haec Andronicus.* "But thus far Andronicus." (stint 10's *Haec Porphyrius.*).
- **0034 ⟦p6⟧ ⟦s5⟧** *haec diligenter supposita sunt* "these have been diligently set below" (placed at the end of the book); *ne … non firmus
  animus luderetur* "lest a mind not firm … be mocked" (polarity checked).
- **0034 ⟦p6⟧ ⟦s7⟧, ⟦s9⟧** verbless list and a *quod* fragment, as printed. ⟦s8⟧ *libri seriem terminavit* "he bounded the series of the book"
  (*terminare* "to bound", stint 6).
- **0034 ⟦p6⟧ ⟦s13⟧** three printed sentences in one stamp (P33, P34): the English has the stop and the semicolon w2 prints.
- *hoc esse A quod B*: no instance in 0032–0034.

**Glossary additions** (from 256C; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *crementum* | growth | 256C lemma | kept apart from *incrementum* "increment" (stint 11) |
| *intendi* | to be intensified | 256D | *intentio* "intension" |
| *relaxatio* | relaxation | 256D | kept apart from *remissio* "remission" |
| *imminutio* | lessening | 261D | kept apart from *diminutio* "diminution" |
| *comparatio; sub comparatione cadere* | comparison; to fall under comparison | 256D / 257C | |
| *examen* | examination | 257C | *sub examine compositionis* (crux) |
| *Platonici* | Platonists | 257B | |
| *mediocris; medius* (of arts) | middling; middle | 257B | |
| *litteratura; litteratus* | letters; lettered | 257C | *grammatica* "grammar", *grammaticus* "grammarian" |
| *Donatus* | Donatus | 257D | |
| *nix; marmor; detergere* | snow; marble; to wipe clean | 256D / 257A | |
| *figura parte altera longior* | the figure longer on one side | 258B | |
| *planus* (figure) | plane | 258A | |
| *subterponere* | to set underneath | 258D | |
| *argumentatio; ἐπιχείρημα* | argumentation; ἐπιχείρημα | 259D | tier *argumentatio*; Greek kept |
| *singulatim (esse)* | singly (to be singly) | 259D | kept apart from *singularis* "singular", *singula* "single" |
| *Aristarchus* | Aristarchus | 260A | stint 5 "Persons" |
| *geometria* | geometry | 260A | |
| *perhiberi* | to be held | 260D | |
| *vinculum; solvere; invitus* | bond; to loose; unwilling | 261B | |
| *annumerare* | to number among | 261C | |
| *frigefacere; frigefieri; calefieri* | to make cold; to be made cold; to be heated | 261D lemma | *calefacere* "to heat" (stint 12) |
| *delectari; contristari* | to be delighted; to be saddened | 261D lemma | *contristatus* "saddened" (stint 12) |
| *perstringere; tenuiter* | to touch; lightly | 261D | |
| *actus* | act | 262B | with *passio* "passion" |
| *calceatus; armatus; vestitus* | shod; armed; clothed | 262B lemma / 263D | |
| *lyceum; academia; forum* | the Lyceum; the Academy; the forum | 262B / 263A | |
| *statio; stare; accubitus; accumbere* | standing; to stand; recumbency; to recline | 262C | stint 8 |
| *positum* | placed (*positum*) | 262C | above |
| *alicubi; infinite* | somewhere; infinitely | 263A | |
| *Apollinares ludi* | the Apollinarian games | 263A | |
| *Scipio; Anastasius; Oriens* | Scipio; Anastasius; the East | 263D / 264A | |
| *innatus* | inborn | 264A | |
| *Andronicus* | Andronicus | 263B | |
| *conceptio animi* | conception of the mind | 263C | |
| *titulus* | title | 263C | stint 11 |
| *strictim; agitatio* | cursorily; agitation | 264B | |
| *perutilis; superfluus* | very useful; superfluous | 263C / 264B | |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / ne* in 0032–0034 (0032: 38 *non*, 17 *neque*, 10 *nec*, 4
*nihil*, 2 *nisi*, 7 *nullus*; 0033: 20 *non*, 9 *nihil*, 1 *nec*, 2 *nisi*, 2 *nullus*; 0034: 14 *non*, 3 *neque*, 1 *nec*, 2 *nihil*, 2 *nisi*, 2
*ne*) reread against the English. None fired; no flip of ours. Checked closely:
- **0032:** ⟦p1⟧ lemma (*non tamen omnia*, *non multum … nec*); ⟦p2⟧ s6 (*non est … neque enim sola … nec vero omnes*), s8 (*non magis vel minus … nec*),
  s12 (*non diceret*, *non dicitur … neque*), s14 (*nulla … nec*), s15–s16 (*non esse*, *Neque … quisquam*), s18, s20 (*non suscipit … nullus*), s22
  (*non possit*); ⟦p3⟧ lemma (*non videtur … nec*); ⟦p4⟧ s1 (*nulla ratione … nullus … nec … non dicit*), s4 (*non … nullo modo*), s5–s7 (*neque … neque
  … neque*, *non sunt*), s10 (*non capit, neque omnino … nec potest … non capiunt*); ⟦p5⟧ lemma (*non suscipiunt, nihil … nihil … nullum*, *non
  recipiunt … non dicetur … non ergo omnia*, *nihil est proprium*); ⟦p6⟧ s2–s5 (*non capiunt*, *neque … neque*, *non omnes*, *neque … neque … non est*);
  ⟦p7⟧ lemma (*non est … quam*); ⟦p8⟧ s2–s5 (*non dicimus, nisi*, *nec est … de nullo*, *non simile … sed*, *in nullo*), s7–s8 (*non subalternatim*,
  *non oportet*); ⟦p9⟧ lemma (*non decet*, *non autem aliquid*, *nihil … non dicitur … nec … nisi … non … non*, *non sunt*).
- **0033:** ⟦p1⟧ s2 (*nihil*), s4 (*non posse*), s6 (*nullus dicit*), s8–s12 (*non potest*, *Non igitur*, *non species*, *non dicantur*, *non dicitur*, *non
  secundum se*, *non potest*), s13–s15 (*non dicitur … nec … non*, *nihil est*, *non autem*, *nullo modo*), s16 (*non una*), s19 (*non esse*); ⟦p2⟧
  lemma (*non sunt*); ⟦p3⟧ s1 (*non quod*), s2 (*Nullus … nisi*), s6 (*non potest … non habuerit*), s8 (*non referri*); ⟦p4⟧ lemma (*nihil est
  inconveniens*); ⟦p5⟧ s1–s4 (*non posse*, *nihil tamen*, *nihil inconveniens*); ⟦p7⟧ s2 (*nihil … nisi*, *non illi minor*); ⟦p8⟧ lemma (*nihil … ultra
  … quam*).
- **0034:** ⟦p2⟧ s2, s5–s7 (*non tenetur*, *non ponitur*, *non invenitur*, *nihil est*), s8 (*nihil … ultra*); ⟦p3⟧ s2 (*non potest, nisi* ×2), s3 (*Non
  … nec*); ⟦p4⟧ s1–s2 (*neque innatum*, *non sunt, neque*); ⟦p6⟧ s1 (*non putat*, *non esse factam*, *non necessaria*, *non ignorans*), s3 (*non
  putat*), s5 (*ne … non firmus*), s10 (*non posse*), s11 (*ne … rumperetur*), s15 (*non … neque*).

**placitum sites:** none in 0032–0034 (grep confirmed).

**Apparatus fired in 0032–0034:** none. 3 pending patches (P32 text; P33, P34 punctuation). Outside the range: 1 `[cj:]` (0031, by ruling).

**verify-english 7769:** fails only on the missing chunks 0035–0044 (no other line).

**For the blind read:** 0031 ⟦p5⟧ ⟦s2⟧ 256B `[cj: *qualitas*; …]` (form question above); 0032 ⟦p2⟧ ⟦s14⟧ *examine compositionis* (*comparationis*?);
0032 ⟦p4⟧ ⟦s10⟧ *neque omnino* "at all" (*non omnino* sweep); 0032 ⟦p4⟧ ⟦s6⟧ *quam quatuor lineae*; ⟦s9⟧ elliptical *qui circuli circulus*; ⟦s4⟧
*nullo modo sunt*; 0032 ⟦p2⟧ ⟦s12⟧ *Alia vero quae* fragment; 0033 ⟦p1⟧ ⟦s4⟧ reported infinitives; 0033 ⟦p3⟧ ⟦s9⟧ *in alterius relativis*; 0033
⟦p6⟧ singular *Suscipit … facere et pati*; 0034 ⟦p2⟧ ⟦s1⟧ fragment; 0034 ⟦p3⟧ ⟦s11⟧–⟦s12⟧ *nunc esse Orientis imperatorem* and the fragment; 0034
⟦p4⟧ ⟦s1⟧ construal of *quoddam … retinere*; 0034 ⟦p6⟧ ⟦s13⟧ the P33/P34 stops; 264B press variant *de motu* / w2 *motu*.

## Stint 14 (chunks 0035–0036; 264C *De oppositis autem*–270B; 2,658 Latin words)

**Read first:** `data/briefs/BOETHIUS-C13-BRIEF.md` and the briefs it names (Tier C, C8–C10, C1, C12), `translate/boethius-c12/RUN.md` and
`translate/boethius-c13/RUN.md` (the 256B, *studiosus* and *non omnino* rulings), `translation-style.md` (register, plate, E11, Patterns 7–19),
`translation-runbook.md`, §0–§2 and stints 1–13 above, and 0034 as the style anchor. 0037 (f04) was **not** taken: it goes to stint 15 whole.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 268C and 270B on ours), corners first:
- **p135** (263/264) col. 264 from the *DE OPPOSITIS* head (264B, owed by stint 13) to the foot; **p136** (265/266); **p137** (267/268);
  **p138** (269/270) col. 269 whole and col. 270 to the end of the 270B lemma *…caecum vere esse privari et non privatio est.*
- Corners: ours (col+7)/2 holds (p135–p138). w2 (col+7)/2 holds (p136 = 265/266 … p138 = 269/270). w3 (col+13)/2 holds (p141 = 269/270).
- **Foot notes: a checked zero** under col. 264 and on p136–p138 (no number, asterisk or letter; each foot viewed whole).
- **Greek:** none in the range. No figure. No *placitum* (grep of 0035–0036: 0).
- Band letters agree with the TEI on every page.
- Plate reads: `data/briefs/7769-PLATE-READS-n.json`, one `"depth": "full"` entry per page (4; p135 and p138 partial).
- **Owed to stint 15: p138 col. 270 from *Hic verissima ratione* (270B) to the foot** (chunk 0037), then p139 and p140 (f04, 273B).

The TEI matches the first printing everywhere in the range: **no pending patch** (P35 stays free). Kept as printed, no marker:
- **266A** (0035 ⟦p5⟧ lemma) *sibi invicem dicuntur. neque enim*: a point with lower case after on ours, a comma on w2 p136. Worn-mark rule:
  TEI comma kept.
- **268B** *(ut Stbici putant)*: a broken *o* on ours; w2 *Stoici*. Not a reading.
- **Press variants 270B** (0036 ⟦p7⟧ ⟦s2⟧–⟦s3⟧): w2 p138 prints *quoties si habitum non habet* and *id quo casu*; the first printing (ours, w3 p141)
  *quoties is habitum* and *id quod casu*. The TEI follows the first printing; both construe. Crux only.
- Specks: 266C *oppositi suj* (TEI *sui*); 268D *teporem* (damaged *m*); 269C *recedit;* (damaged semicolon).

**Markers (in 0035–0036): 1 `[cj:]`, 1 `[d:]`.** 0 `[sic:]` · 0 `[var:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.
- **`[cj:]` 267D, 0036 ⟦p1⟧ ⟦s16⟧ — POLARITY.** *fieri non posse quin illic medietas ulla sit*, printed so in both printings (ours, w2 p137). As
  printed it says that where one contrary must be present, a middle cannot fail to be there. That reverses the claim the sentence exists to
  sum up: ⟦s5⟧–⟦s12⟧ (*quae medio carent … nulla inter ea medietas clauditur*), the lemma 0035 ⟦p7⟧ ⟦s1⟧ (*nihil horum est medium*) and the
  recapitulation ⟦s29⟧ (*nullam inter se retinent medietatem*). *ulla* is itself a negative-context word and wants *non posse ut*. The class
  is a doubled negative (*non … quin*) against the work's own argument (the 182B/225B/243B/247C precedents). The English keeps "but that"
  for *quin*, and the bracket follows: `[cj: *quin*; read *ut*, "that"]`. **For the blind read.**
- **`[d:]` 268D, 0036 ⟦p1⟧ ⟦s31⟧** *alia vero quae multas, et multas*, printed so in both printings. Two identical runs (*multas*), so
  Pattern 11: the second copy is wrapped, "others which many, [d: and many], as between white and black …". It reads as a compositor's
  doubling (the summary of ⟦s17⟧ *plures*); *et* goes inside the bracket because it only joins the copy.

**Sense, as printed** (crux only):
- **0035 ⟦p1⟧ ⟦s2⟧** (lemma) *ut figura dicam* "to speak in outline". *relativa quidem, ut duplum dimidio* "relatives indeed, as the double to the
  half".
- **0035 ⟦p2⟧ ⟦s2⟧** *aut ut aliquid*: all copies print no *ad* (264C, the lemma two lines above has *ut ad aliquid*). It construes; "or as
  something". Crux only (as 0025 ⟦p2⟧ ⟦s2⟧). **For the blind read.**
- **0035 ⟦p2⟧ ⟦s4⟧** *et ut ipsi inter se Peripatetici, diverse sectati sunt* "and the Peripatetics themselves, as among themselves, have
  followed diversely"; the comma as printed.
- **0035 ⟦p2⟧ ⟦s5⟧** Boethius's quotation of the lemma adds *hoc* and the gloss *id est quoties ad multiplicitatem pertinet aequivocationis*:
  rendered as he gives it, roman, unquoted.
- **0035 ⟦p2⟧ ⟦s8⟧** *nec servus atque dominus ejusdem, eodem tempore idem servus idem dominus est*: no verb for the first member and no
  comma before *idem*; "nor slave and master of the same, is the same man at the same time the same slave, the same master". "man" is
  supplied for *idem*.
- **0035 ⟦p6⟧ ⟦s14⟧** *ea quae similiter ad aliquid opponuntur*: the paragraph's own term is *secundum ad aliquid* (⟦s1⟧, ⟦p4⟧ ⟦s5⟧–⟦s6⟧),
  and *similiter* may be a misreading of it. All copies print *similiter*; it construes ("likewise towards something"). Crux only.
- **0035 ⟦p6⟧ ⟦s15⟧** *ut bonum contrarium esse dicatur oppositi sui non boni*: "the contrary of its opposite, not the good of it". *contrarium*
  takes a genitive here, against the dative everywhere else.
- **0035 ⟦p7⟧ ⟦s2⟧** (lemma) the second class's rule (*quorum vero non necessarium … horum aliquid est medium omnino*) comes before the first
  class's examples (*languor et sanitas … par et impar*) and is stated again in ⟦s3⟧. This is Aristotle's order (both rules, then the
  examples; Cat. 11b38–12a4), and Boethius's own partition in 0036 ⟦p1⟧ follows it. No marker. *omnino* (no negative) "altogether".
- **0035 ⟦p7⟧ ⟦s6⟧** *nomina quidem medio assignare promptum non est* "it is not ready indeed to assign names to the middle".
- **0036 ⟦p1⟧ ⟦s2⟧** *alia sunt habentia medietatem, alia vero non habentia* "some are having a middle, but others not having one" (the
  participle kept).
- **0036 ⟦p1⟧ ⟦s8⟧** *Nam quoniam … nata est, id est ita fieri solet, et ita omne natum est animal …*: a *quoniam* clause with no main clause
  (the *et* joins a second subordinate member); kept as printed. *sanitas et aegritudo … nata est* (singular verb) "are born" only because
  English needs the plural.
- **0036 ⟦p1⟧ ⟦s10⟧** *necesse alterum interesse subjecto*: all copies *interesse*, not *inesse*. It construes; "be present to the subject".
  Crux only.
- **0036 ⟦p1⟧ ⟦s12⟧** *quae possit interea subjectae inesse substantiae*: one word in all copies; "meanwhile" (*inter ea* "between them" is
  possible). *nec est quod propterea numero inesse possit* "nor is there anything which on that account could be in number" (*praeterea*
  "besides" is possible). Both construe; crux only. **For the blind read.**
- **0036 ⟦p1⟧ ⟦s14⟧** *contrarietatis vice* "by way of contrariety".
- **0036 ⟦p1⟧ ⟦s17⟧** *Eodem quoque modo et quae medietates habent, non necessario alterutra subjectis inesse*: an accusative-and-infinitive
  hanging on ⟦s16⟧'s *dictum est*; rendered "those which have middles, not necessarily is one or the other in the subjects" as printed.
- **0036 ⟦p1⟧ ⟦s22⟧** Boethius's quotation of the lemma (*Improbi vero et probi, quod neque probum est, neque improbum*) differs from 0035 ⟦p7⟧
  (*pravi vero et studiosi*); rendered as he gives it. *improbus* "unrighteous" (new, the pair of *probus* "upright").
- **0036 ⟦p1⟧ ⟦s23⟧** *ut interest virtutem atque turpitudinem*: joined in both printings. *intersum* "to be between", rendered "as there is
  between virtue and baseness"; the accusatives want *inter est* (a preposition). This does not change the English, so crux only, no
  `[cj:]`. The sentence is an anacoluthon (*Nam quod dictum est … sed hoc ipsum …*), kept with a semicolon before *but*. **For the blind
  read.**
- **0036 ⟦p1⟧ ⟦s24⟧** *sed eam utriusque contrarii negotiatione diffinivit*: *negotiatione* in ours (600 dpi) and w2. The sense wanted is
  *negatione*: the lemma 0035 ⟦p7⟧ ⟦s6⟧ (*per utrorumque extremorum negationem*), the quotation two sentences on (⟦s26⟧ *utriusque vero
  negatione diffinitur*) and ⟦s35⟧ (*negationibus diffinitur*). But *negotiatione* construes ("by the negotiation of each contrary") and
  does not reverse the sense. It is not a paraphrase contradicting its lemma in the 256B sense, so crux only. **Question for the
  orchestrator** (see the report) and **for the blind read**.
- **0036 ⟦p1⟧ ⟦s30⟧** *ut albedo atque nigredo, rubrum, frigidum atque calidum teporem*: an elliptical list (the middles *rubrum*, *teporem*
  set beside their pairs). Rendered word for word with the plate's commas: "as whiteness and blackness, red, cold and hot tepidity".
- **0036 ⟦p3⟧ ⟦s1⟧** *unam similitudinem posuit quae illi est cum contrarietate conjuncta* "one likeness which it has joined with contrariety".
- **0036 ⟦p3⟧ ⟦s6⟧** *continuata dispositione subjunxit* "he has subjoined in continued arrangement".
- **0036 ⟦p5⟧ ⟦s2⟧** *omne quod non sentit auditum* "everything which does not perceive hearing". *nemo enim neque … nec …* "no one would call
  either a wall blind, or a stone deaf" (*nemo … neque* is not a double negative, checked).
- **0036 ⟦p5⟧ ⟦s5⟧** *non satis digne* "not quite fittingly".
- **0036 ⟦p5⟧ ⟦s8⟧** *quibus adhuc nondum hujusmodi aetas est* "to whom there is as yet not yet such an age" (*adhuc nondum* kept double).
  *si quis puerorum septimo anno omnino nullum creaverit* "has created none at all": *creaverit* in all copies, against ⟦p7⟧ ⟦s3⟧ *creverint*
  "have grown". It construes; crux only. *illos* plural after the singular *quis*, as printed.
- **0036 ⟦p7⟧ ⟦s2⟧** *cujuslibet incursione casus* "by the onset of some chance or other".
- **0036 ⟦p7⟧ ⟦s3⟧** *id quod casu aliquo vel aegritudine officiente factum est* "a thing which has been done by some chance or by sickness
  hindering" (*officere* "to hinder").
- **0036 ⟦p8⟧ ⟦s2⟧** (lemma) *caecum vere esse privari et non privatio est*: *vere* in all copies (ours 600 dpi, w2, w3), not *vero*. It
  construes; "to be blind truly is to be deprived". Crux only.
- ***non omnino* sweep:** 0036 ⟦p7⟧ ⟦s3⟧ *si vero omnino non creverint dentes* "if teeth have not grown at all" (total, the case set against
  having lost them). 0036 ⟦p5⟧ ⟦s8⟧ *omnino nullum* "none at all" and ⟦p7⟧ ⟦s2⟧ *aut omnino aut certo tempore* "either altogether or at a
  certain time" are not *non omnino* sites; logged for the sweep.
- *hoc esse A quod B*: no instance in 0035–0036.

**Glossary additions** (from 264B; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *quadrupliciter; figura (ut figura dicam)* | in four ways; in outline (to speak in outline) | 264B lemma | |
| *Stoici; Peripatetici* | the Stoics; the Peripatetics | 264C | |
| *sectari* | to follow | 264C | |
| *repugnans* | repugnant | 265A | |
| *distantia* | distance | 265B | with *differentia* "difference" |
| *discrepare; dissentire; discrepantia* | to be at variance; to dissent; variance | 265D / 266C | |
| *partitio* | partition | 267A | stint 3 |
| *par; impar; paritas; imparitas* | even; odd; evenness; oddness | 266D lemma / 267C | |
| *medietas; medium* | middle | 266C | §0; both "middle" in this book |
| *complecti; amplecti* | to embrace; to clasp | 267C / 268D | kept apart |
| *interesse* | to be present to | 267C | crux |
| *venetum* | blue | 268A | |
| *tepor; tepidus* | tepidity; tepid | 268A | |
| *improbus* | unrighteous | 268A | the pair of *probus* "upright" |
| *indifferens; indifferentia* | indifferent; indifferents | 268B | |
| *virtus; turpitudo; divitiae; pulchritudo* | virtue; baseness; riches; beauty | 268B | |
| *posteriores; priores* | later men; earlier men | 268B | |
| *negotiatio* | negotiation | 268C | crux (*negatione*?) |
| *inconveniens* | unfitting | 268C | |
| *albedo; nigredo* | whiteness; blackness | 268D | |
| *visio* | vision | 269A lemma | kept apart from *visus* "sight" |
| *similitudo* | likeness | 269B | |
| *paries; lapis* | wall; stone | 269C | |
| *catulus; ostreum; infantulus; puer* | whelp; oyster; little infant; boy | 269D / 270A | |
| *edentulus* | toothless | 269D | |
| *patefieri; haurire* | to be laid open; to drink in | 269D | |
| *clementia; parturire* | clemency; to bring forth | 267D | |
| *compos* | possessed of | 270B | |
| *incursio* | onset | 270B | |
| *adultus* | grown | 270A | |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nunquam / ne / nondum / nemo / quin* in 0035–0036 (0035: 22 *non*, 9 *neque*,
4 *nec*, 3 *nullus*, 2 *nihil*, 1 *quin*; 0036: 45 *non*, 20 *neque*, 8 *nec*, 6 *nullus*, 1 *nihil*, 1 *nunquam*, 1 *ne*, 2 *nondum*, 1 *nemo*,
2 *quin*) reread against the English with the lemma in view. **One fired (267D *quin*, above); no flip of ours.** Checked closely:
- **0035:** ⟦p2⟧ s7–s10 (*simul esse non possunt* ×2, *nec … nec*, *non possint, nulli dubium*, *non aequivoce*); ⟦p4⟧ s3 (*nulla est dubitatio
  quin*: the *quin* is right, the claim is positive); ⟦p5⟧ lemma (*nullo modo … neque … nec*); ⟦p6⟧ s2, s6–s16 (*non dicuntur*, *non tamen*, *non
  diceretur*, *Nec*, *non dicitur … non dicuntur*, *non dicantur*, *nullo modo*, *Non enim*, *minime*, *non boni*, *cum non dicamus*); ⟦p7⟧
  lemma (*nihil horum*, *non necessarium* ×3, *nihil est in medio … neque … neque*, *non enim omne*, *non est necessarium*, *non enim omnia*, *neque
  pravum, neque studiosum*, *promptum non est*, *neque bonum … neque injustum*).
- **0036:** ⟦p1⟧ s2 (*non habentia*), s10–s13 (*nulla … clauditur*, *non sunt talia*, *medietas nulla*, *nihil habent … nec est*, *non est
  necesse*), s14 (*non omne corpus*), s16 (*non sunt aliquae … non posse quin … ulla*: fired), s17 (*non necessario … non est necesse … non est
  dubium quin*: the second *quin* is right), s20–s27 (*in aliis non*, *Non est … neque … neque*, *non autem necesse*, *non sit*, *neque … neque*,
  *nunquam*, *nullo nomine*, *neque … neque* ×2, *ne videatur*, *non est … assignare*, *neque … neque*), s29–s30 (*nullam … medietatem*, *non ita
  sunt*), s34–s35 (*non est*, *non habet*, *neque … neque* ×2); ⟦p3⟧ s2–s3 (*non est*, *non recedit*); ⟦p5⟧ s2–s8 (*Neque … non habent*, *nec …
  non sentit*, *nemo … neque … nec … nec*, *non habent*, *non dicimus … non potuit*, *non est, non satis*, *nondum*, *non habeant*, *neque …
  non habent … nec … nondum*, *non habet*); ⟦p6⟧ lemma (*non qui non habet … nec … non habet … non habet*, *neque … neque … non dicuntur neque*);
  ⟦p7⟧ s1–s3 (*non omne quod non videt … nec quod … non habet*, *non possunt*, *non habet*, *non habeant*, *omnino non creverint*); ⟦p8⟧ lemma
  (*non est* ×2, *nec*, *non privatio*).

**placitum sites:** none in 0035–0036 (grep confirmed).

**Apparatus fired in 0035–0036:** 1 `[cj:]` (267D, polarity), 1 `[d:]` (268D). No pending patch.

**verify-english 7769:** fails only on the missing chunks 0037–0044 (no other line).

**For the blind read:** 0036 ⟦p1⟧ ⟦s16⟧ 267D `[cj: *quin*; read *ut*]` (polarity); 0036 ⟦p1⟧ ⟦s24⟧ *negotiatione* (*negatione*?; question
to the orchestrator); 0036 ⟦p1⟧ ⟦s23⟧ *interest* (*inter est*); 0036 ⟦p1⟧ ⟦s31⟧ `[d: and many]`; 0036 ⟦p1⟧ ⟦s12⟧ *interea*, *propterea*;
0036 ⟦p1⟧ ⟦s10⟧ *interesse*; 0035 ⟦p2⟧ ⟦s2⟧ *aut ut aliquid*; 0035 ⟦p6⟧ ⟦s14⟧ *similiter*; 0036 ⟦p1⟧ ⟦s30⟧ elliptical list; 0036 ⟦p5⟧ ⟦s8⟧
*creaverit*; 0036 ⟦p8⟧ ⟦s2⟧ *vere*; 0036 ⟦p7⟧ ⟦s3⟧ *omnino non* "at all" (*non omnino* sweep); 270B press variants *is*/*si*, *quod*/*quo*.

## Stint 15 (chunks 0037–0039; 270C *Hic verissima ratione*–280B; 4,314 Latin words)

**Read first:** `data/briefs/BOETHIUS-C13-BRIEF.md` and the briefs it names (Tier C, C8–C10, C1, C12), `translate/boethius-c12/RUN.md` and
`translate/boethius-c13/RUN.md` (incl. the 268C *negotiatione* ruling), `translation-style.md` (register, the plate rule, E11, Patterns 1, 7–11,
18), §0–§2 and stints 1–14 above, and 0036 as the style anchor. 0039 was taken as well (room to spare).

**The owed 0036 edit (orchestrator ruling, RUN.md 2026-12-20).** 0036 ⟦p1⟧ ⟦s24⟧ (268C) now reads "but he defined it by the negotiation
[cj: *negotiatione*; read *negatione*, "by negation"] of each contrary." Pattern 18 form: the printed word's English ("negotiation") stays, the
reading is in the bracket (as 0031 ⟦p5⟧ ⟦s2⟧). Class: a paraphrase that misnames its own lemma's defining term (the lemma 0035 ⟦p7⟧ ⟦s6⟧, ⟦s26⟧,
⟦s35⟧ all *negatione*). Nothing else in 0036 was touched.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 273B, 274D, 276D, 277D, 278A on ours; 271A, 272A, 276D on w2), corners first:
- **p138** (269/270) col. 270 from *Hic verissima ratione* (270B, owed by stint 14) to the foot; **p139** (271/272); **p140** (273/274, f04);
  **p141** (275/276); **p142** (277/278); **p143** (279/280) col. 279 whole and col. 280 to the end of the 280B lemma *…quaecunque tanquam affirmatio
  et negatio opposita sunt.*
- Corners: ours (col+7)/2 holds (p138–p143). w2 (col+7)/2 holds (p139 = 271/272 … p142 = 277/278). w3 (col+13)/2 holds (p143 = 273/274, p145 =
  277/278).
- **Foot notes: a checked zero** under col. 270 and on p139–p142, and under col. 279 (no number, asterisk or letter; each foot viewed whole).
- **Greek:** 272A Περὶ ἑρμενείας (0037 ⟦p7⟧ ⟦s11⟧), read on w2 at 600 dpi: grave on the iota, acute on -εί-, the breathing worn; agrees with the TEI
  and stint 1's read (Migne's spelling, kept). The English keeps the Greek as the Latin uses it.
- No *placitum* (grep of 0037–0039: 0).
- Band letters agree with the TEI on every page. Reader's ink on ours (p139 line 1 underline and dash before *Distat*; p141 margin brackets) is not
  type: w2 has neither.
- Plate reads: `data/briefs/7769-PLATE-READS-o.json`, one `"depth": "full"` entry per page (6; p138 and p143 partial).
- **Owed to stint 16: p143 col. 280 from *In affirmatione, inquit* (280B) to the foot** (chunk 0040).

**Figure f04 (0037 ⟦p8⟧ ⟦s1⟧, 273B).** Read label by label on ours (p140, 300 dpi) against `data/plate-figures/7769.tsv`: three small arcs at the top
each marked *1*, two middle arcs each *2*, the great arc *3*; w2 p140 and w3 p143 print the same woodcut with the same numerals. The caption `1 · 1 · 1
· 2 · 2 · 3` is right; the English carries it unchanged (numerals only, nothing to translate). No caption patch. The figure is the count of 0037 ⟦p7⟧
⟦s20⟧–⟦s31⟧: four species joined pairwise, three differences at one step, two at two, one at three, six in all.

The TEI matches the plate except P35–P38 (§2). Kept as printed, no marker:
- **Press variants** (first printing = TEI; w2 differs; both construe): 271A w2 *privati* / *privari* (0037 ⟦p1⟧ ⟦s12⟧); 273B lemma w2 *nec alio
  nullo modo* / *ullo* (0037 ⟦p9⟧ ⟦s1⟧: w2 doubles the negative; the first printing's *ullo* is the text, "nor … in any other way"); 277A w2 *inseriri*
  / *inseri*; 277D lemma w2 *isti* / *istis*. Crux only.
- **Worn marks** (first printing a point with lower case after; w2 and TEI a comma; worn-mark rule, TEI kept): 274D *tepidum. sed* (0038 ⟦p2⟧ ⟦s7⟧);
  274D *includunt. et* (0038 ⟦p2⟧ ⟦s8⟧).
- **277D** *et dat signum.proprium* (0039 ⟦p3⟧ ⟦s1⟧): a point mid-phrase in the first printing (ours, w3); none in w2 or the TEI. It does not construe
  (*proprium* is the adjective of *signum*): E11, TEI kept, crux only (181D class).
- Specks: 270B *facit· Videre*; 272C *sex : nam*; 273B lemma *sïc*; 277A *libid nem* (TEI *libidinem*), 277D *scilic t* (TEI *scilicet*); 280A
  *dicitur·non*.

**Markers (in 0037–0039): 1 `[cj:]`, 1 `[fig:]`.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]`. Outside the range: 1 `[cj:]`
added at 0036 ⟦p1⟧ ⟦s24⟧ by ruling (above).
- **`[cj:]` 277D, 0039 ⟦p2⟧ ⟦s4⟧ (lemma) — POLARITY.** *Omnino autem eorum quae secundum complexionem ullam dicuntur, nihil neque verum, neque falsum
  est*, printed so in all three copies (ours p142 at 600 dpi, w2 p142, w3 p145). As printed it says that of things said according to ANY complexion
  nothing is true or false. That reverses the claim the lemma exists to make and contradicts itself and the work: the same sentence goes on *porro
  autem quae dicta sunt, sine complexione dicuntur* (the reason given only works for things said without complexion); Boethius's paraphrase 0039 ⟦p3⟧
  ⟦s9⟧ (*omnia … in quibus aut falsitas aut veritas invenitur, secundum aliquam complexionem dicuntur*), ⟦s10⟧, ⟦s14⟧–⟦s16⟧ (*quoniam sine complexione
  dicuntur … ubi autem complexio non est, illic nec falsitas neque veritas est*); and the work's own formula *secundum nullam complexionem* (§0,
  162B). The class is a negative printed dropped (*nullam* → *ullam*) against the work's own argument (the 182B/225B/243B/247C/267D precedents).
  The English keeps "any" for *ullam*; the bracket follows: `[cj: *ullam*; read *nullam*, "no"]`. **For the blind read.**
- **`[fig: f04 | …]`** 0037 ⟦p8⟧ ⟦s1⟧, above.

**Sense, as printed** (crux only):
- **0037 ⟦p1⟧ ⟦s1⟧** *perspicaciter intuentibus aliud quoddam est habere aliquid quod habetur*: no *quam*; "to those looking perspicaciously, to have
  something is a certain other thing than what is had" ("than" carries *aliud … quod*; no word supplied beyond it).
- **0037 ⟦p1⟧ ⟦s2⟧** *et hoc ipsum quod ex utrisque, fit ex eo scilicet qui videt et visu, quod est videre*: the plate's comma after *utrisque* kept;
  "and this very thing which is from both, comes about, namely, from him who sees and from the sight, which is to see".
- **0037 ⟦p1⟧ ⟦s5⟧** *videns* "the one seeing" (kept participial, against *is qui videt* "he who sees"). ⟦s6⟧ *geritur* "is carried on".
- **0037 ⟦p1⟧ ⟦s8⟧** *et quid est sub habitu* (all copies *quid*): "and what is under the habit".
- **0037 ⟦p1⟧ ⟦s11⟧** a printed fragment (a *Quod si* protasis closed by a point; its apodosis is ⟦s12⟧). Kept, with the point.
- **0037 ⟦p2⟧ ⟦s2⟧** (lemma) *caecitas vero nullo modo homo dicitur*: taken with *homo* as subject, parallel to *caecus dicitur homo* and as Boethius's
  own paraphrase reads it (⟦p3⟧ ⟦s1⟧ *caecitatem vero ipsum hominem nullus dicit*): "but a man is in no way called blindness".
- **0037 ⟦p3⟧ ⟦s1⟧** *aequali tamen oppositionis vice funguntur* "yet they discharge an equal office of opposition" (*vice fungi*; 0036's *contrarietatis
  vice* "by way of contrariety" is a different construction).
- **0037 ⟦p5⟧ ⟦s2⟧** *Cur enim si … opponantur.* a question closed by a point in both printings: kept with the point (Pattern 8).
- **0037 ⟦p6⟧ ⟦s3⟧** (lemma) *ut quae sedet ei quae non sedet*: "as the one, "he sits", to the one, "he does not sit"" (cited forms in quotation
  marks, §1.3; no verb supplied).
- **0037 ⟦p7⟧ ⟦s3⟧–⟦s4⟧** the example *Omnis homo est animal* (an affirmation) is printed after the definition of negation, and the negation's own
  example (*homo lapis non est*) follows in ⟦s4⟧. Order as printed; no marker.
- **0037 ⟦p7⟧ ⟦s10⟧** *Idcirco quod si quis nescit …* a sentence hanging on ⟦s9⟧; kept. *nesciturus est* "will … not know".
- **0037 ⟦p7⟧ ⟦s14⟧** *id est hoc quod sub affirmatione dicit facere*: *facere* governs *hoc quod … dicit* (parallel to ⟦s15⟧ *non facere id quod negatio
  submovet*): "that is, to do this which it says under the affirmation". Both sentences are verbless as printed.
- **0037 ⟦p7⟧ ⟦s26⟧** *Nam primae ad secundam atque tertiam demonstrata est discrepantia …*: the reason for "there remains the third to the fourth"
  would want the third's distance from the first and second; as printed it is the first's. It construes; crux only.
- **0037 ⟦p7⟧ ⟦s28⟧–⟦s31⟧** the order of the six differences: relatives against the other three (3), privation-habit against contraries and
  affirmation-negation (2), contraries against affirmation-negation (1). ⟦s31⟧'s colon and commas as printed.
- **0037 ⟦p9⟧ ⟦s1⟧** (lemma) *neque enim dicitur hoc ipsum quod est oppositi* "for it is not said to be this very thing which it is of the opposite".
  ⟦s2⟧ *caecitas vero visus non dicitur* "but blindness is not said to be of sight". ⟦s3⟧ *Amplius ad aliquid omnia, reciproce dicuntur* (comma as
  printed). *dici ad* "to be said towards" (the relative formula, §0).
- **0037 ⟦p10⟧ ⟦s1⟧** *Et caetera quidem quae sunt differentia perspicue superius in contrariorum differentia relativa oppositione ante praemissa sunt*:
  *differentia* taken as the neuter plural participle ("which are differing"); *relativa oppositione* an ablative with no preposition, rendered
  "with relative opposition" (the sense is the difference of contraries FROM relative opposition, 0021–0022). *praemittere* "to put first" (0000).
  Crux only. **For the blind read.**
- **0037 ⟦p10⟧ ⟦s7⟧–⟦s8⟧** ⟦s7⟧ is a *Quocirca si … quoniam …* protasis closed by a point (both printings); its apodosis (*recte privatio atque habitus …
  numerata sunt*) ends ⟦s8⟧ after a comma. Kept as printed.
- **0038 ⟦p1⟧ ⟦s3⟧** (lemma) *horum etiam erat aliquid medium …* runs on after a comma (no stop); kept. *ut igni calidum esse, et nivi candidum* "as
  for fire to be hot, and for snow to be fair" (*candidus* "fair", §0 stint 6; *albus* "white").
- **0038 ⟦p1⟧ ⟦s4⟧–⟦s5⟧; ⟦p3⟧ ⟦s4⟧–⟦s5⟧** *determinate* "determinately" kept apart from *diffinite* "definitely" (0034) and *indiffinite* "indefinitely";
  *alterutrum* "one or the other" (0036), *utrumlibet* "whichever you please", *quod contingit* "whichever falls" (*contingere* "to fall (to)", stint 5).
- **0038 ⟦p2⟧ ⟦s1⟧** *nec longior ordo possit aliquod creare fastidium*: "nor might a longer order create some distaste" (the *nec* clause continues the
  *quod* of reason). *sejungere* "to sever".
- **0038 ⟦p3⟧ ⟦s3⟧** (lemma) *sed neque quorum est medium, necessarium enim est omni susceptibili alterum istorum inesse*: no *aliquando* ("at some time");
  as printed the reason is unrestricted, and the lemma's ⟦s1⟧ says it is not ALWAYS necessary. ⟦s4⟧ (*Quando enim jam natum fuerit …*) supplies the
  restriction. No negative is in question; it construes; crux only. **For the blind read.**
- **0038 ⟦p4⟧ ⟦s4⟧** *quando utrumque non habeat* "when it does not have either" (the *non* kept with the verb; sense: it has neither).
- **0038 ⟦p4⟧ ⟦s13⟧** *Neque enim necesse est aut caecum esse, aut habentem visum diffinite subaudiendum est*: Boethius says "definitely" is to be
  understood beneath the lemma's *necessarium*; no mark on the plate before *diffinite*. Rendered with the cited word in quotation marks and no mark
  supplied: "For neither is it necessary either to be blind, or having sight "definitely" is to be understood beneath, …".
- **0038 ⟦p4⟧ ⟦s17⟧** *Possunt enim utraque non esse in corporibus* "For both can be not in bodies" (the possibility of not-being; not "cannot").
- **0038 ⟦p4⟧ ⟦s18⟧** *In privatione vero id et habitu non est*: *id* stands between the two nouns in all copies; "But in privation this, and in habit,
  is not the case".
- **0038 ⟦p4⟧ ⟦s19⟧** singular *poterit*, plural *possunt*, as printed. ⟦s22⟧ *fieri non potest nisi eorum habeat alterum* "it cannot come about unless it
  has one of them" (positive requirement; checked).
- **0038 ⟦p5⟧ ⟦s2⟧** (lemma) a verbless fragment (*Pravus enim … ut melior sit.*), kept. ⟦s3⟧ *vel modicum* "even a little"; *satis multum incrementum*
  "a quite great increment". ⟦s4⟧ *vel quodcunque crementum sumpserit a principio* "or whatever growth he has taken from the beginning", as printed.
  ⟦s5⟧ *nisi forte tempore suspensum sit* (neuter) "unless perhaps it be suspended by time".
- **0039 ⟦p1⟧ ⟦s2⟧** *possunt in alterna variatis vicibus permutari* "can be changed into the alternate, by varied turns".
- **0039 ⟦p1⟧ ⟦s5⟧** the Terence line *A labore proclivem ad libidinem* (roman after a colon, as printed): "From toil prone to lust", translated as
  printed, no English Terence. *probitas* "uprightness" (kin to *probus* "upright"), *malitia* "malice".
- **0039 ⟦p1⟧ ⟦s8⟧** *sapientium consuetudine confabulationeque comatur*: *comatur* in all copies ("be adorned", *comere*); *comitatur* is a possible
  reading but *comatur* construes. Crux only. *consuetudo* "custom" here and at ⟦s10⟧ and 0038 ⟦p5⟧ (one English; the sense here is familiarity).
- **0039 ⟦p1⟧ ⟦s9⟧** *deinde jam jamque aliquantulum bonus* "then now, and now, somewhat good".
- **0039 ⟦p1⟧ ⟦s10⟧** *nec parvitate temporis praeveniatur, aut ei terminus mortis offecerit*: the *nec* carries over *aut* ("nor be forestalled …,
  or the boundary of death have hindered him"); the English "nor … or" keeps the same scope. Polarity checked.
- **0039 ⟦p1⟧ ⟦s12⟧** Boethius's quotation of the lemma (*Ab habitu ad privationem permutatio, a privatione vero ad habitum impossibile est*) has no
  verb in its first member; kept. ⟦s14⟧ *crinitus* "long-haired", kept apart from the lemma's *comatus* "hairy".
- **0039 ⟦p2⟧ ⟦s2⟧** (lemma) *et neutrum neque verum neque falsum est*: the doubled negative stays literal as "neither is either true or false" (§1.5:
  the English keeps the sense; no flip). ⟦s3⟧ *et non est eorum alterum, neque verum, neque falsum* "and there is not one of them, either true, or
  false".
- **0039 ⟦p3⟧ ⟦s2⟧** *fieri non potest, ut si affirmatio vera sit, statim falsa negatio non sit; si negatio vera, affirmatio mendacii nota carere
  possit*: both members under *fieri non potest*; "the mark of a lie". The English renders the plate at P36.
- **0039 ⟦p3⟧ ⟦s5⟧** *nulla omnino neque veritas, neque falsitas* "no truth at all, nor falsity"; ⟦s7⟧ *nulla … neque falsitas, neque veritas est* "there is
  … none, neither falsity, nor truth" (doubled negatives literal, sense kept).
- **0039 ⟦p3⟧ ⟦s8⟧** *Eodem quoque se modo habet* "It is disposed in the same way" (*se habere* "be disposed", stint 4).
- **0039 ⟦p3⟧ ⟦s11⟧** *Si quidem* (two words, all copies) is *siquidem* (attested spelling, Pattern 9): "Since indeed this is manifest by example too."
- **0039 ⟦p3⟧ ⟦s16⟧–⟦s17⟧** the parenthesis contains a full stop on the plate (*… veritas est. In affirmationibus … reperitur)*); the stamper split it
  across two stamps; kept.
- **0039 ⟦p5⟧ ⟦s5⟧** *Quod igitur haec distant …, hoc scilicet quod …*: a printed fragment, kept. *utrumlibet eorum verum est* "whichever you please of
  them is true" (the sense is "one or the other", as ⟦s5⟧'s end says *unam veram, unam falsam*); construes; crux only.
- **0039 ⟦p5⟧ ⟦s11⟧** *et nondum sit genitus in lucem quidem editus non est*: no mark between *genitus* and *in lucem* on the plate; none supplied.
- **0039 ⟦p5⟧ ⟦s14⟧** *Ille enim videt atque caecus est qui vivit atque subsistit*: *atque* (not *aut*) in all copies; "For he sees and is blind who lives
  and subsists" (the living subject is the bearer of both predicates). Crux only. **For the blind read.**
- ***non omnino* sweep (RUN.md ruling):** 0039 ⟦p4⟧ ⟦s2⟧ *cum non sit ipse Socrates omnino* "when Socrates himself is not at all"; ⟦p4⟧ ⟦s5⟧, ⟦p5⟧ ⟦s10⟧,
  ⟦s13⟧, ⟦s14⟧, ⟦s16⟧ *omnino non sit / sint / est* "is / are not at all"; ⟦p5⟧ ⟦s6⟧ *neque omnino sit* "nor is at all"; ⟦s7⟧ *omnino non est, neque
  omnino poterit* "is not at all, neither will he at all be able": all total (non-existence). ⟦p3⟧ ⟦s5⟧ *nulla omnino* "no … at all". 0039 ⟦p2⟧ ⟦s4⟧
  *Omnino autem* and ⟦p5⟧ ⟦s13⟧ *omnino … necesse est* have no negative: "altogether". 0037 ⟦p1⟧ ⟦s1⟧ *an minime* "or not at all", ⟦p3⟧ ⟦s1⟧ no
  *omnino*.
- *hoc esse A quod B*: no instance in 0037–0039 (*idem … quod* "the same as" at 0037 ⟦p1⟧ ⟦s1⟧, ⟦p3⟧ ⟦s1⟧, ⟦p7⟧ ⟦s12⟧ is not the idiom).

**Glossary additions** (from 270C; one English each):
| Latin | English | first | note |
|---|---|---|---|
| *caecus; caecitas; caecum esse* | blind; blindness; to be blind | 270C | *visus* "sight" (stint 12) |
| *privari; habitum habere* | to be deprived; to have a habit | 270C | *privatus* "deprived" |
| *videns; videre* | the one seeing / seeing; to see | 270C | *is qui videt* "he who sees" |
| *operari; geri; efficere* | to work; to be carried on; to bring about | 270C / 270D | |
| *vice fungi* | to discharge the office | 271B | |
| *affirmativus; negativus* | affirmative; negative | 271C lemma | |
| *participatio; separatio* | participation; separation | 271D | *disjungere* "to disjoin" |
| *instituere; incuriose; examinatius; indulgentius* | to instruct; carelessly; more searchingly; more indulgently | 271D / 272A | |
| *submovere* | to remove | 272B | |
| *reciproce* | reciprocally | 273B lemma | |
| *praemittere* | to put first | 273C | as 0000 |
| *malitia; bonitas* | malice; goodness | 273C | |
| *mediatus; immediatus* | mediate; immediate | 274D / 275B | |
| *determinate* | determinately | 274B lemma | kept apart from *diffinite* "definitely" |
| *utrumlibet* | whichever you please | 274D | *alterutrum* "one or the other" |
| *contrahere; sejungere* | to contract; to sever | 274B | |
| *succendere* | to kindle | 274D | |
| *corvus* | crow | 275C | |
| *languere* | to languish | 276C lemma | *languor* "languor" |
| *consuetudo; doctrina; proficere* | custom; teaching; to make progress | 276C lemma | |
| *mobilior; suspendere* | more mobile; to suspend | 276C lemma | *mobilis* "mobile" (stint 8) |
| *calvus; comatus; crinitus* | bald; hairy; long-haired | 276D lemma / 277C | kept apart |
| *alternus; vicis* | alternate; turn | 276D | |
| *proclivis; semita; probitas* | prone / downhill; path; uprightness | 277A | |
| *Terentianus* | Terentian | 277A | |
| *transitus* | passage | 271D / 277A | |
| *discibilis; inserere* | learnable; to plant in | 277A | |
| *obnoxius; illecebra; exuere; comere* | liable; enticement; to strip; to adorn | 277A–B | |
| *confabulatio* | conversation | 277B | |
| *intensio; parvitas; praevenire* | intension; smallness; to forestall | 277B | *intensio* stint 9 |
| *procreare* | to produce | 277C | |
| *mendacium* | lie | 278A | |
| *gignere; edocere* | to beget; to teach thoroughly | 278C | |
| *genitus; in lucem edere; alvus* | begotten; to bring forth into the light; womb | 279D | |
| *subsistere* | to subsist | 279B | stint 8 |

**Polarity read (own).** Every *non / neque / nec / nullus / nihil / nisi / nunquam / nondum / minime / quin* in 0037–0039 (0037: 31 *non*, 11 *neque*,
2 *nec*, 4 *nullus*, 1 *nunquam*, 1 *minime*, 1 *quin*; 0038: 34 *non*, 12 *neque*, 8 *nec*, 1 *nullus*, 4 *nihil*, 3 *nisi*, 2 *nunquam*, 3 *nondum*;
0039: 42 *non*, 33 *neque*, 3 *nec*, 6 *nullus*, 3 *nihil*, 4 *nondum*, 1 *minime*) reread against the English with the lemma in view. **One fired
(277D *ullam*, above); no flip of ours.** Checked closely:
- **0037:** ⟦p1⟧ s1 (*an minime*), s8 (*Non est … idem*), s13 (*neque … neque*), s14 (*non esse* ×2); ⟦p2⟧ lemma (*nullo modo*); ⟦p3⟧ s1 (*nullus dicit*, *non de
  eo*, *dici non potest*, *non est dubium quin*: the *quin* is right, the claim positive); ⟦p5⟧ s2 (*non etiam … opponantur*); ⟦p6⟧ lemma (*Non est … neque*,
  *nullum est*, *non sedet*, *non sedere*); ⟦p7⟧ s4 (*non est*), s8 (*non diffiniret*), s9 (*nihilo magis*), s10 (*nescit … nesciturus*), s12 (*non est idem …
  non idem est*), s13–s17 (*non sedet*, *non sedere*, *non facere*, *non sunt*), s19, s30 (*non est … dubium*); ⟦p9⟧ lemma (*non sic*, *neque enim*, *non est*,
  *nec … ullo*, *neque caecitas*, *non dicitur*, *non convertitur, neque*); ⟦p10⟧ s2–s3 (*non ita*, *Neque … neque*), s5 (*non eodem modo*), s6 (*Nullus …
  nec*), s7 (*non dicitur*), s8 (*Neque enim*, *nunquam*, *neque convertitur*, *neque enim*, *non in eadem*).
- **0038:** ⟦p1⟧ lemma (*nihil est medium* ×2, *nunquam necessitas*, *neque … neque … neque*, *nihil prohibet*, *non erat necessarium*, *non alterutrum*, *non
  enim possibile … neque*, *non est necessarium*, *non alterutrum*); ⟦p2⟧ s1 (*nec longior*), s4 (*non necesse est* ×2), s5 (*non carent*), s6 (*non aliam,
  nec utrumlibet*), s7 (*non venit*, *nec … nec … nec ullis*); ⟦p3⟧ lemma (*neutrum*, *neque enim semper*, *nondum*, *neque … neque*, *non erunt*, *nihil … sed
  neque*, *non determinate*, *non enim necessarium*, *nunquam necessarium*, *sed non*, *secundum neutrum*); ⟦p4⟧ s2 (*non habent*), s3, s4 (*Non … semper*,
  *utrumque non habeat*, *nondum*), s5 (*nec … non vident, nec … non possunt*), s6 (*non semper*), s10–s13 (*nullo modo*, *Non enim … sed*, *non aut … sed*,
  *non potest*, *non diffinite*, *Neque enim*, *nondum*, *non diffinite*), s16–s19 (*non semper*, *non est*, *non esse*, *non est*, *non possunt*), s22 (*non
  carent*, *non sint*, *non potest nisi*); ⟦p5⟧ lemma (*nisi alterum*, *nisi forte*, *neque … neque … nec*).
- **0039:** ⟦p1⟧ s4 (*non potest*, *non per naturam*), s7 (*non esse*, *neque*), s9 (*non malus*), s10 (*nec … aut*, *non est dubium*), s12 (*non fit*, *nulla
  ratione*), s15 (*non fit*); ⟦p2⟧ lemma (*nullo*, *neque enim*, *neque … neque*, *neutrum neque … neque*, *non est … neque … neque*, *sed neque*, *ullam*:
  FIRED, *nihil neque … neque*); ⟦p3⟧ s1 (*minime*), s2 (*non potest … non sit … carere*), s4 (*nullus unquam*), s5 (*non solum non … nulla omnino neque … neque*),
  s6–s7 (*neque … neque*, *nulla … neque … neque*), s9 (*nihil neque … neque*), s10 (*nulla affirmatione*, *non posse*), s13 (*nihil … neque … neque*), s15
  (*sine ulla*), s16 (*non est … nec … neque*); ⟦p4⟧ lemma (*neque … necessarium*, *non sit*, *neque … neque*, *non sit … omnino*, *non sit, neutrum*, *non
  semper*, *non est*, *nondum*, *non sit omnino*); ⟦p5⟧ s1 (*neque … neque*), s6 (*non subsistat neque omnino*), s7 (*non est, neque … nec*), s9–s13 (*Non
  subsistente*, *non necesse*, *non sit*, *nondum* ×2, *non est* ×2, *non dicitur*, *non poterat*, *non sit*, *non est*), s14–s17 (*non sit*, *neque … neque*,
  *nondum*, *non sint*, *non ita*); ⟦p6⟧ lemma (*non sit*, *non languere* ×2, *non sit* ×2).

**placitum sites:** none in 0037–0039 (grep confirmed).

**Apparatus fired in 0037–0039:** 1 `[cj:]` (277D, polarity), 1 `[fig:]` (f04). 4 pending patches (P35, P36 digitization; P37, P38 E11). Outside the
range: 1 `[cj:]` (0036, by ruling).

**verify-english 7769:** fails only on the missing chunks 0040–0044 (no other line).

**For the blind read:** 0039 ⟦p2⟧ ⟦s4⟧ 277D `[cj: *ullam*; read *nullam*]` (polarity); 0036 ⟦p1⟧ ⟦s24⟧ `[cj: *negotiatione*]` (added by ruling); 0037 ⟦p10⟧
⟦s1⟧ *quae sunt differentia … relativa oppositione*; 0037 ⟦p7⟧ ⟦s26⟧ *primae ad secundam atque tertiam*; 0037 ⟦p7⟧ ⟦s3⟧ affirmation example after the
negation; 0037 ⟦p2⟧ ⟦s2⟧ construal of *caecitas … homo dicitur*; 0037 ⟦p9⟧ ⟦s1⟧ *hoc ipsum quod est oppositi*; 0037 ⟦p7⟧ ⟦s14⟧ *dicit facere*; 0038 ⟦p3⟧
⟦s3⟧ lemma without *aliquando*; 0038 ⟦p4⟧ ⟦s13⟧ *diffinite subaudiendum*; 0038 ⟦p4⟧ ⟦s17⟧ *Possunt … non esse*; 0038 ⟦p4⟧ ⟦s18⟧ *id* placement; 0039 ⟦p1⟧ ⟦s8⟧
*comatur*; 0039 ⟦p5⟧ ⟦s5⟧ *utrumlibet eorum verum est*; 0039 ⟦p5⟧ ⟦s14⟧ *videt atque caecus est*; 0039 ⟦p2⟧ ⟦s2⟧–⟦s3⟧ doubled negatives; *non omnino* sites
listed above; 273B press variant w2 *nullo* / *ullo*.

## Stint 16 (chunks 0040–0042; 280B *In affirmatione, inquit*–289B; 4,068 Latin words)

**Read first:** `data/briefs/BOETHIUS-C13-BRIEF.md` and the briefs it names (Tier C, C8–C10, C1, C12), `translate/boethius-c12/RUN.md` and
`translate/boethius-c13/RUN.md`, `translation-style.md` (the plate rule, E11, Pattern 18), §0–§2 and stints 1–15 above, and 0039 as the style anchor.
0042 was taken as well (room to spare). 0043 (f05) and 0044 are left for stint 17.

**Collation.** Every page collated word by word at 300 dpi (600 dpi at 282D, 283C, 285A, 286D, 287A on ours; w3 at 600 dpi at 282D and 287A),
corners first:
- **p143** (279/280) col. 280 from *In affirmatione, inquit* (280B, owed by stint 15) to the foot; **p144** (281/282); **p145** (283/284); **p146**
  (285/286); **p147** (287/288); **p148** (289/290) col. 289 from the top to the end of 0042, *…et sex numero esse pronuntiat.* (289B).
- Corners: ours (col+7)/2 holds (p143–p148). w2 (col+7)/2 holds (p144 = 281/282 … p147 = 287/288). w3 (col+13)/2 holds (p147 = 281/282, p150 =
  287/288).
- **Foot notes: a checked zero** under col. 280 and on p144–p147 (no number, asterisk or letter; each foot viewed whole). p148's foot not read (owed).
- **Greek:** none in 0040–0042. No figure.
- No *placitum* (grep of 0040–0042: 0).
- Band letters agree with the TEI on every page (280C at *dicere [0280C] caecum*, 280D at *neque [0280D] subsistit*, 282A at *inductione [0282A]
  firmavit*, 286C inside 0041 ⟦p10⟧ ⟦s13⟧ before *Quod Aristoteles*: each inside the printed band).
- Plate reads: `data/briefs/7769-PLATE-READS-p.json`, one `"depth": "full"` entry per page (6; p143 and p148 partial).
- **Owed to stint 17: p148 from the head *DE SPECIEBUS MOTUS* (289B) to the foot, col. 290 whole, and both feet** (chunk 0043).

The TEI matches the plate except P39–P42 (§2). Kept as printed, no marker:
- **282D lemma *justitia vero*** (0040 ⟦p6⟧ ⟦s1⟧): the first printing prints *vere* at the line end (ours p144 at 600 dpi; w3 p147 the same). The
  same three consecutive line ends are worn in that copy (*et* prints as *er*, *albed[a/e]* = P40, *vere*); w2 p144 and the TEI have *vero*. Read
  as a worn sort of *vero*, crux only; the English has "but". **Question to the orchestrator** (C12: patch toward the first printing where it is a
  real reading). *vere* is a word ("truly") but construes only awkwardly (*justitia vere in anima hominis et injustitia*), and the lemma's
  *autem … vero* run is the parallel. My read: worn type, no patch.
- **286D lemma *Simul itaque*** (0042 ⟦p1⟧ ⟦s2⟧): the first printing prints *itaqua* (ours p146 at 600 dpi), a non-word, as at P37 *rursusqua*;
  w2 p146 and the TEI *itaque*. E11, TEI already right: no patch, crux only.
- **Press variants** (first printing = TEI; w2 differs): 282A lemma, w2 prints *cum enim hoc alterum contrarium sit, et reliquum esse;* twice
  (dittography; 0040 ⟦p4⟧ ⟦s4⟧); 285A lemma w2 *elementa priore sunt* / *priora* (0041 ⟦p5⟧ ⟦s2⟧). Crux only.
- **283B *vestigari*** (0040 ⟦p9⟧ ⟦s1⟧) printed so (for *vestigare*, deponent use): "be tracked".
- **282A *mali esse contrarium*** (0040 ⟦p3⟧ ⟦s14⟧): genitive in all copies; "the contrary of an evil".
- Specks and worn sorts (TEI right): 280C *videre : qui* (colon = TEI); 287A *auferunt, simul* (a stray mark on ours; w3 600 dpi clean, *auferunt
  simul,*); 287B *Ascan us*, 287C *pr.dicatio*, 288A *si.ul*, 289A *non ,est*, 289B *divi ionem*.

**Markers (in 0040–0042): none.** 0 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]` · 0 `[fig:]`.

**Sense, as printed** (crux only):
- **0040 ⟦p1⟧ ⟦s15⟧** *Quocirca quoniam in contrariis … falsa sunt utraque quae praedicantur.* The printed point closes it (p143), so it is a
  fragment (a *quoniam* clause with no main verb of its own; ⟦s16⟧ *Cum hoc idem … dissentiunt* is the apodosis). Kept as a fragment: "Wherefore,
  since in contraries … both which are predicated are false."
- **0040 ⟦p1⟧ ⟦s17⟧** *Monstratae sunt … oppositiones quatuor et sex differentiae*: the six are the pairs of the four (C(4,2)); the list is printed in
  that order.
- **0040 ⟦p2⟧ ⟦s3⟧** (lemma) *mediocritas … contraria utrique cum sit, bonum est*: "the mean too, since it is contrary to each, is a good".
- **0040 ⟦p3⟧ ⟦s12⟧** *Illud quoque addidit mala posse malis esse contraria, in paucissimis inveniri*: two infinitive clauses in asyndeton, kept
  ("that evils can be contrary to evils, to be found in very few").
- **0040 ⟦p5⟧ ⟦s1⟧** *ut cum sit filius, pater est, cum vero sit pater, sine filio esse non posse*: indicative then infinitive (mixed construction),
  kept: "as when there is a son, there is a father, but when there is a father, that he cannot be without a son".
- **0040 ⟦p5⟧ ⟦s8⟧** *Nam quod duo contraria …*: a *quod* clause followed by *ut … et … non esse poterit*; construed as printed ("For since …").
- **0040 ⟦p9⟧ ⟦s7⟧** *Sed particularium bonorum et malorum non esse alia genera*: accusative-infinitive hanging on ⟦s6⟧'s *dicitur*; "But that of
  particular goods and evils there are no other genera …".
- **0041 ⟦p2⟧ ⟦s3⟧** *antiquius* "older" (inanimate) / *senius* "more aged" (animate), Porphyry's distinction; kept apart throughout.
- **0041 ⟦p4⟧ ⟦s2⟧** *si una sit, necesse sit esse aliam, et si alia sit, non necesse sit esse aliam*: *alia … aliam* "the other … the other",
  as printed; the sense (unity prior to the binary) is ⟦s4⟧–⟦s9⟧'s.
- **0041 ⟦p8⟧ ⟦s1⟧** *ut sol, luna prior est*: "as the sun is prior to the moon" (*luna* ablative of comparison, unmarked).
- **0041 ⟦p10⟧ ⟦s11⟧** *Idcirco quoniam quamvis convertantur, tamen una … causa est*: "For this reason, since, although they convert, yet one …";
  the *idcirco* has no main clause of its own. Kept.
- **0041 ⟦p10⟧ ⟦s16⟧** *secundum tempus, scilicet secundum id quod non convertitur …*: the *scilicet* is printed (all copies) where the list
  wants a plain comma; five modes as listed (time; non-conversion; order; reverence; conversion with cause). Kept, "according to time, namely
  according to …". **For the blind read.**
- **0041 ⟦p10⟧ ⟦s17⟧** *Sed quoniam de priori dictum est.* A fragment as printed (point after *est*, p146): "But since it has been said about the
  prior."
- **0042 ⟦p2⟧ ⟦s2⟧** *cur quoque non simul editam naturam tempus efficiet?*: "why shall time not also make a nature brought forth together?"
- **0042 ⟦p2⟧ ⟦s4⟧** *duplum et medium*: "the double and the half" (stint 8 ruling, §0 row). ⟦p3⟧ lemma *duplo et dimidio* the same.
- **0042 ⟦p2⟧ ⟦s13⟧** *quin pater atque filius, quae utraeque praedicationes …, neutra neutri causa sit*: nominative anacoluthon, kept.
- **0042 ⟦p8⟧ ⟦s2⟧** *Nam si quaecunque sub genere sunt, simul sunt.* A protasis closed by a point (all copies); kept as a fragment. ⟦s4⟧ *quia
  illud est, quod …* "since that is what it is, that …".
- **0042 ⟦p8⟧ ⟦s22⟧** *tres esse species … secundum tempus, secundum naturam cum utraque ita convertuntur …*: the third species is ⟦s23⟧; the
  English sets "according to time; according to nature, when …" with a semicolon for the printed comma (the list, not a change of sense).

**Glossary additions (stint 16).**

| Latin | English | First at | Note |
|---|---|---|---|
| *timiditas; temeritas; fortitudo* | timidity; rashness; fortitude | 281A lemma / 281C | |
| *nequitia* | wickedness | 283B lemma | kept apart from *malitia* "malice" |
| *mediocritas* | the mean | 281B lemma | kept apart from *medium/medietas* "middle" |
| *egestas; superabundantia* | want; superabundance | 281B lemma | |
| *felicitas; infelicitas* | happiness; unhappiness | 281C | |
| *aegritudo; aegrotare; aeger* | sickness; to be sick; sick | 280B | *languor* "languor" (stint 15) |
| *cygnus* | swan | 282C | |
| *vestigare* | to track | 283B | |
| *antiquius; senius* | older; more aged | 283D lemma / 284A | Porphyry's inanimate / animate split |
| *praecessio; praecedere* | precedence; to precede | 284A | |
| *dominatio; consul; magistratus* | dominion; consul; magistrate | 284A | |
| *unitas; binarius* | unity; the binary | 284C | *binarius* as stint 6 |
| *disciplina demonstrativa* | demonstrative discipline | 285A lemma | |
| *problema* | problem | 285A | *theorema* "theorem" (§0) |
| *prooemium; exordium; narratio* | proem; exordium; narration | 285A lemma / 285B | |
| *rhetor; causas agere* | rhetor; to plead causes | 285B | |
| *nexus* | nexus | 285B | |
| *honorabilis; venerabilis; pretiosus; reverentia* | honourable; venerable; precious; reverence | 285B lemma / 285C / 286C | |
| *abusio; proprietas* | abuse; propriety | 285D | *proprietas* "propriety" in the sense of correct usage (as 162A), not "property" |
| *essentiae consequentia* | consequence of essence | 285D lemma | beside *subsistendi consequentia* |
| *dictum* | saying | 286B | |
| *e diverso dividi* | to be divided by opposition | 287D lemma | |
| *Aeneas; Ascanius; Thebani; Troja* | Aeneas; Ascanius; Thebans; Troy | 287B / 284A | |
| *Diomedes; Tydeus; Sthenelus; Capaneus* | the same | 284A | TEI *Tydaei*, *Stenelus*, as printed; English in the established form |

**Polarity read (own).** Every negative in 0040–0042 (0040: 58 *non*, 2 *neque*, 1 *nec*, 2 *null-*, 1 *nihil*, 2 *nisi*; 0041: 19 *non*, 3 *neque*, 2
*nec*, 2 *null-*, 1 *nihil*, 1 *nondum*, 1 *nequaquam*, 1 *quin*; 0042: 27 *non*, 6 *neque*, 2 *nec*, 3 *null-*, 1 *nihil*, 3 *nisi*, 8 *neutr-*, 2
*nequaquam*, 1 *quin*) reread against the English with the lemma in view. **None fired; no flip of ours.** Checked closely:
- **0040:** ⟦p1⟧ s2 (*Non esse … idem … quod non esse sanum, nec idem*), s4–s7, s11–s13 (the negation true of a non-subsistent: consistent with the
  lemma 0039 ⟦p6⟧); ⟦p3⟧ s1 (*non autem omni malo semper bonum*: right, the lemma's *aliquando … aliquando*), s14 (*non necesse … alii vero malo
  contraria non est*); ⟦p4⟧ lemma (*non necessarium*, *non erit* ×3, *non sit possibile*); ⟦p5⟧ s3–s12 (the contraries need not be together: *non
  necesse*, *non erit*, *non esse poterit*, *Non est … necesse*, *aliud non sit*: consistent throughout); ⟦p9⟧ s6 (*non hoc nunc dicitur quod … nulli
  alii generi subduntur*: right, they ARE under quality), s7.
- **0041:** ⟦p3⟧ lemma and ⟦p4⟧ s1–s11 (*non convertitur*, *non est necessarium duo esse*, *non est aliam esse necesse*, *nondum necesse*, *non indiget*,
  *non omne animal homo*: all coherent; unity is prior); ⟦p7⟧–⟦p8⟧ (*neque … neque … nec*); ⟦p9⟧ lemma (*nequaquam causa*, *vel non est*); ⟦p10⟧ s6
  (*nulla … dubitatio … quin*: positive, right), s8–s9 (*sed non idcirco*, *sed non ut res subsistat*), s13 (*nullo modo causa*), s15 (*Neque enim*).
- **0042:** ⟦p2⟧ s3 (*non aequali*, *non praecedunt*), s4 (*neque … neque*), s7 (*pater non est*), s8 (*penitus non sit*, *neque … nec*), **s9** (*non
  dicimus, quoniam non fuit Aeneas causa …, sed non fuit pater causa …*: printed so in all three copies; coherent as a double negative, "we do not
  say that Aeneas was not the cause …, but that the father was not the cause …", and ⟦s11⟧ states it positively; no flip. **For the blind read.**),
  s11 (*sed non est causa pater*), s13 (*non sunt*, *neutra neutri*), s17 (*non ita est*); ⟦p3⟧ lemma (*nequaquam*, *neutrum*); ⟦p4⟧ s2 (*neutra
  neutri*); ⟦p5⟧ lemma (*nihil horum prius vel posterius*); ⟦p7⟧ lemma (*neque enim convertuntur*, *non est necesse ut sit aquatile*, *nequaquam*);
  ⟦p8⟧ s1–s4 (a genus cannot have one species: *non potest*, *nisi plura*, *non potest* ×2: consistent), s6–s8, s11–s14, s15 (*illata non inferunt*),
  s16, s18 (*sublata non auferunt*), s20, s22 (*neutra neutri*).

***non omnino* / *omnino* sites:** 0040 has 10 *omnino*, all with a negative and all total in sense: ⟦p1⟧ s1, s4, s5, s6, s7, s11, s13 ("not at all",
of the non-subsistent); ⟦p3⟧ s5 *nihil timet omnino* "fears nothing at all"; ⟦p5⟧ s4 *alia omnino non erit* "the other will not be at all"; s6 *omnino
nigredo non erit* "blackness will not be at all". None is "not altogether". 0041–0042: none.

**placitum sites:** none in 0040–0042 (grep confirmed).

**Apparatus fired in 0040–0042:** none. 4 pending patches (P39 point, P42 ligature: digitization; P40, P41: E11).

**verify-english 7769:** fails only on the missing chunks 0043–0044 (no other line).

**For the blind read:** 0042 ⟦p2⟧ ⟦s9⟧ Aeneas/Ascanius double negative; 282D lemma *vere*/*vero* (rendered "but"); 0041 ⟦p10⟧ ⟦s16⟧ *scilicet* in the
list of five modes; 0040 ⟦p1⟧ ⟦s15⟧ and 0041 ⟦p10⟧ ⟦s17⟧, 0042 ⟦p8⟧ ⟦s2⟧ fragments; 0040 ⟦p5⟧ ⟦s1⟧ mixed construction; 0040 ⟦p2⟧ ⟦s3⟧ *mediocritas* "the
mean"; 0041 ⟦p4⟧ ⟦s2⟧ *alia … aliam*.

## Stint 17 (chunks 0043–0044; 289B *DE SPECIEBUS MOTUS*–294C, the end of the work; 1,860 Latin words)

**Read first:** `data/briefs/BOETHIUS-C13-BRIEF.md` and the briefs it names (Tier C, C8–C10, C1, C12), `translate/boethius-c12/RUN.md` and
`translate/boethius-c13/RUN.md` (rulings), `translation-style.md` (register, the plate rule, E11, Pattern 18), `CLAUDE.md`, §0–§2 and stints 1–16
above, and 0042 as the style anchor. The last translating stint.

**Collation.** Every page collated word by word at 300 dpi (figure f05 at 600 dpi on all three copies), corners first:
- **p148** (289/290) from the head *DE SPECIEBUS MOTUS* (289B, owed by stint 16) to the foot of col. 289, and col. 290 whole; **p149** (291/292);
  **p150** (293/294) to 294C *…quod sub se aliquas partes speciesque contineat.*, the double rule, 7771's title block and the foot.
- Corners: ours (col+7)/2 holds (p150's 293 worn on ours, clear on w2). w2 (col+7)/2 holds (p148–p150). w3 (col+13)/2 holds (p151 = 289/290,
  p152 = 291/292).
- **Foot notes: a checked zero** on p148 (both feet), p149 and p150 (read whole, under 7769 and 7771 alike).
- **Greek:** none in 0043–0044 (7771's Περὶ ἑρμενείας on p150 is 7771's).
- **Band letters** agree with the TEI on every page (each anchor inside its printed band; col. 291's C falls beside the figure, the TEI's
  `[0291C]` after *diversi sunt.*).
- **Where it ends.** 294C *contineat.* closes the right column of p150 over a double rule; 7771's title block follows (as §"Titles"). The TEI's
  last words are the plate's.
- Plate reads: `data/briefs/7769-PLATE-READS-q.json`, one `"depth": "full"` entry per page (3; p148 from 289B).

The TEI matches the plate except P43 (§2). Kept as printed, no marker unless stated:
- **290C *sed nec loci translatio nulla est*** (0043 ⟦p4⟧ ⟦s3⟧): printed so in all three copies (ours p148, w2 p148, w3 p151). POLARITY: see below,
  `[cj:]` fired.
- **290D *quatuor latera a c, a b, b d, a c*** (0043 ⟦p6⟧ ⟦s3⟧): *a c* twice in all three copies, where the square *a b c d* wants *c d* for the fourth
  side. A label slip, not a reading that fails to construe and not a negative: crux only, the English carries the letters as printed. **For the blind
  read.** Likewise the gnomon's labels (⟦s4⟧ *e g, f g, e h, h f* then *e g, g f, f h*; *m n*; *a b e h*) are carried as printed; they do not
  match f05's printed letters (stint 1's note), nor need to.
- **289D *ut intus in longitudinem … et intus quidem in longitudinem*** (0043 ⟦p2⟧ ⟦s11⟧): *intus* printed twice in both printings. It construes as
  an adverb ("inward into length"), set against *in curvaturam flexus*; whatever word the source may have had (straight motion) is not
  conjectured. Crux only. **For the blind read.**
- **w2-only press variants** (first printing = TEI): 290B *differe*; 290D *ducantur g h, f, e*; 292C *commutat est*; 293A–B lemma *ut manu*,
  *langena*, *modios*; 294A *annulos Circa* (no point), *dolio;haec*. Crux only.
- Specks (TEI right): 291D *motus.contrarii*; 292A *non moveri,'/et est*.

**Figure f05** (0043 ⟦p7⟧ ⟦s1⟧): `[fig: f05 | Gn · Square · aun · o · m · o]`, the same id at the same point, label by label against the plate in the
Latin's order: *Gn* kept (a fragment, letters unchanged); *Quadra* translated "Square" (a word, *quadra* "a square", or the head of *quadratum*
"square": the English is the same either way); *aun* kept; *o*, *m*, *o* kept. **The word stint 1 left unread:** re-read at 600 dpi on ours (p149),
w2 (p149) and w3 (p152), it is **aun, upright, in all three copies** (detail in P44). It is not inverted, so the reading is now secure; the "[?]"
recorded the doubt of the READING, which is gone, so P44 proposes the caption *aun*. What *aun* means is not settled (not a Latin word; perhaps
part of a label scheme with *Gn* … *o m o* = *Gnomo*; not guessed). The English follows the plate ("aun"); the Latin `[fig:]` line still carries
`aun (?)` until the fold. ⚑ *Gn*: w2 at 600 dpi reads more like *Cn* (italic C, no spur); ours sets the label sideways and the glyph allows G
or C. Stint 1's *Gn* stands (the gnomon reading); noted for the orchestrator, no patch.

**Markers (in 0043–0044): 1 `[cj:]`, 1 `[fig:]`.** 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]` · 0 `[cn:]`.
- **`[cj: *nulla*; read *ulla*, …]`** 0043 ⟦p4⟧ ⟦s3⟧, 290C, POLARITY. *Sed quoniam quod commutatur non omnino neque generatur, neque corrumpitur:
  ut qui in sole diutius stetit … commutatus quidem secundum colorem dicitur, non tamen generatus est aut corruptus, nec vero illi aliquod vel
  crementum factum est vel diminutio, sed nec loci translatio nulla est, potest enim aliquis uno eodemque loco consistens … permutari.* The
  sentence lists the motions the sunburnt man has NOT undergone (not generated, not corrupted, no growth, no diminution) and its own *enim*
  clause gives the reason for the last item: he can be changed "standing in one and the same place". As printed, *nec … nulla* is a doubled
  negative, and the literal English ("neither is there no transference of place") asserts that he HAS changed place, which contradicts the
  *enim* clause and the lemma's point that alteration needs no other motion (⟦p3⟧ ⟦s2⟧ *nulla aliarum motionum communicante*). Printed so in all
  three copies. Late Latin can pile negatives for emphasis, but the tier rulings (doubled negatives literal + `[cj:]` where the English flips; the
  construe test does not govern a doubled negative, 2026-12-20) make this a `[cj:]`, Pattern 18 form, printed word first. **For the blind read.**
- **`[fig: f05 | …]`** above.

**Sense, as printed** (crux only):
- **0043 ⟦p1⟧ ⟦s2⟧** (lemma) *Alii itaque motus palam est quia alii ab invicem sunt*: *quia* = "that" after *palam est*; "It is plain therefore that
  the motions are other from one another".
- **0043 ⟦p2⟧ ⟦s4⟧** *noluit nimis divisionis attenuare rationem*: *ratio* "account" (§0), "to thin down the account of the division".
- **0043 ⟦p2⟧ ⟦s9⟧** *vel aucta crevisse, vel detracta diminuta esse dicuntur*: participles rendered as such ("being augmented, to have grown").
- **0043 ⟦p2⟧ ⟦s14⟧** *quod non videatur a superioribus discrepare*: "in that it may seem not to differ".
- **0043 ⟦p4⟧ ⟦s3⟧** *Sed quoniam …*: a *quoniam* clause that never reaches a main verb of its own before *quod ipse Aristoteles ita pronuntiat*;
  kept as printed (cf. 0040 ⟦p1⟧ ⟦s15⟧). *praeter qualitatis commutationem* "apart from the commutation of quality".
- **0043 ⟦p6⟧ ⟦s4⟧** *Divisus igitur quadratus a d … si demantur, figura ipsa gnomo vocatur*: the nominative participle phrase has no verb of its
  own (anacoluthon); rendered as an absolute ("The square *a d* therefore having been divided …").
- **0043 ⟦p9⟧ ⟦s3⟧** *diverso modo … quam genus dudum habere monstravimus*: *diverso … quam* "in another manner than".
- **0043 ⟦p11⟧ ⟦s4⟧** two sentences under one stamp (*… secundum qualitatem. [0292D] Quod si …*), as the plate and TEI; kept in ⟦s4⟧.
- **0043 ⟦p13⟧ ⟦s1⟧** *apertissimo vulgatur exemplo* "is published by a most open example".
- **0044 ⟦p1⟧ ⟦s9⟧** (lemma) *alienissimus … esse in eo quod est habere*: "most alien in that which is to have".
- **0044 ⟦p2⟧ ⟦s7⟧** *quae, scilicet significatio nulli supradictae communis est*: the relative with its noun repeated, kept ("which, namely,
  signification"). *habere enim habitare dicimus, ut est Socratem habent*: cited words quoted ("to have" for "to dwell"), the example
  proposition unquoted (§1.3). *colunt* "cherish".
- **0044 ⟦p2⟧ ⟦s8⟧** *per quos … alios possit habere praedicari*: *alios* (modes) as object of *per quos* sense: "through which others … 'to have'
  can be predicated".
- **0044 ⟦p2⟧ ⟦s14⟧** *Quod si et habet … dicitur autem et ipsum nomen multipliciter*: "both … and yet"; the work's last sentence.
- **Heads:** *DE SPECIEBUS MOTUS.* "ON THE SPECIES OF MOTION."; *DE MODIS HABERE.* "ON THE MODES OF HAVING." (§1.6). The category word
  *habere* unquoted where it is the verb or the predicament ("to have is said in many modes", as 0034 "Having"); quoted where it is cited as a
  word (0044 ⟦p2⟧ ⟦s7⟧, ⟦s8⟧, ⟦s10⟧).

**Glossary additions (stint 17).**

| Latin | English | First at | Note |
|---|---|---|---|
| *commutatio; commutare* | commutation; to commute | 289D | NEW. Boethius's word for qualitative change in this section, kept apart from *mutatio*/*permutatio* "change" (§0, both "change") and *alteratio* "alteration" (the lemma's word; ⟦p11⟧ ⟦s4⟧ defines *commutatio* as *translatio secundum qualitatem*) |
| *translatio* (local motion) | transference | 290A | §0 "transference" kept (the metaphor sense); here *secundum locum translatio* "transference according to place". Not "translation", which stint 7 holds for Boethius's own translating |
| *motio* | motion | 290A lemma | the lemma's word beside *motus*; one English (the two are not contrasted) |
| *augmentatio* | augmentation | 291C lemma | beside *augmentum* "increase", *crementum* "growth" (stint 13), *incrementum* "increment" (stint 11) |
| *quies; quietus; quiescere* | rest; at rest; to rest | 291C lemma | §0 *quies* |
| *permutatio* (Physics: change vs motion) | change | 289C | §0; ⟦p2⟧ ⟦s2⟧ *aliud esse permutationem, aliud motum* "change is one thing, motion another" |
| *ingressus; egressus* | entrance; exit | 290A | |
| *flexus; curvatura; longitudo* | bending; curvature; length | 289D | |
| *gnomo / gnomon* | gnomon | 290D lemma | |
| *quadratus / quadratum; tetragonus* | square; tetragon | 290D lemma / 291A | kept apart (stint 12 *quadratum* "square") |
| *angularis* (line) | angular line | 290D | stint 10 |
| *tepere; tepor; frigor; frigidus* | to grow tepid; tepidity; cold; cold | 292C | stint 14 *tepor* |
| *assignare* | to assign | 292B lemma | |
| *vulgare* | to publish | 293A | |
| *affectus* (noun) | affect | 293A lemma | stint 8 |
| *tricubitus; quadricubitus* | three-cubit; four-cubit | 293A lemma | stint 6 |
| *vestimentum; tunica; annulus* | garment; tunic; ring | 293A–B lemma | |
| *modius; lagena; dolium; granum tritici* | peck; flagon; cask; grain of wheat | 293B lemma / 294A | *modius* as stint 7 |
| *possessio; domus; ager* | possession; house; field | 293B lemma | *possessio* stint 10 |
| *cohabitare; habitare; colere* | to cohabit; to dwell; to cherish | 293B lemma / 294A | |
| *alienissimus* | most alien | 293B lemma | |
| *hortari; inquisitio* | to exhort; inquiry | 294B | |
| *univoce; aequivoce; multipliciter* | univocally; equivocally; in many ways | 294B | §0 |
| *incongruus* | incongruous | 294C | |

**Polarity read (own).** Every negative in 0043–0044 (0043: 23 *non*, 7 *neque*, 4 *nec*, 4 *null-*, 3 *nihil*, 2 *nisi*, 3 *ne*, 1 *quin*; 0044: 3
*non*, 2 *nec non/necnon*, 2 *nihil*, 1 *nisi*, 1 *nulli*) reread against the English with the lemma in view. **One fired (290C, above); no flip of
ours.** Checked closely:
- **0043:** ⟦p1⟧ s3 (*Non est … neque … neque*); ⟦p2⟧ s12 (*nullo … nisi solo*, *neque … idem*), s13 (*Nec … nec*), s14 (*quod non videatur …
  discrepare*: the doubt is that commutation may NOT differ; right, ⟦p4⟧ s2 states it); ⟦p3⟧ lemma (*ne forte … hoc autem non est verum*; *nulla
  aliarum motionum communicante*; *Neque … neque*; *sed non est necesse*: consistent: alteration needs no other motion); ⟦p4⟧ s1 (*ne forte*), s2
  (*dubium non est nihil … differre*: "there is no doubt that … differs in nothing", the conditional's consequent, which Aristotle rejects:
  right), s3 (*non omnino neque … neque*, *non tamen*, *nec vero … vel … vel*, **nec … nulla** = the `[cj:]`); ⟦p5⟧ lemma (*quae non alterantur*,
  *alteratum vero nihil*); ⟦p6⟧ s1, s2, s5, s6 (*non tamen commutatur*, *sed non commutatur*, *non tamen formam … commutavit*, *sed non commutatus
  est*: all the gnomon cases deny commutation, as the lemma), s8 (*ut non omnino … separaretur, nulla esset dubitatio quin … oporteret*:
  counterfactual, right), s10 (*Quod quoniam non est*); ⟦p9⟧ s4 (*non quies tantum, sed alii motus*), s5 (*non moveri* ×2); ⟦p10⟧ lemma (*non facile*,
  *nihil … nisi*); ⟦p11⟧ s3 (*omnino contrarium non habere … cur non quoque*), s4 (*non solum … sed etiam*, *non solum … sed maxime*).
- **0044:** ⟦p1⟧ s9 (*nihil … aliud … nisi*); ⟦p2⟧ s4, s6 (*Nec non*, *Necnon* = "moreover", affirmative), s7 (*nulli supradictae communis*, *non enim
  proprie*), s11 (*Non absurdum*), s14 (*nihil est incongruum*).

***non omnino* / *omnino* sites (ruling 2026-12-20, each by sense):**
- 0043 ⟦p4⟧ ⟦s3⟧ *quod commutatur non omnino neque generatur, neque corrumpitur*: **"not altogether"**. The sentence answers a NECESSITY (⟦s1⟧ *ne
  forte necesse sit*), which one counter-case refutes; "not at all" would overstate it into a universal denial.
- 0043 ⟦p6⟧ ⟦s8⟧ *ut non omnino a superioribus separaretur*: **"not altogether"** (not wholly separated).
- 0043 ⟦p11⟧ ⟦s3⟧ *omnino contrarium non habere*: **"to have no contrary at all"** (total, the lemma's *nihil ei contrarium esse*).
- 0044: none.

**placitum sites:** none in 0043–0044 (grep: 0). The work's list closes at one site, 198D.

**Apparatus fired in 0043–0044:** 1 `[cj:]` (290C, polarity), 1 `[fig:]` (f05). 2 pending patches (P43 *tranferri* E11; P44 f05 caption).

**verify-english 7769:** `verify OK: 45 chunks, columns/notes/sections aligned, no duplicate paragraphs`.

**plate-gate 7769** (plate reads not yet merged; reported as is, not fixed): `plate gate 7769 — 1 [sic:]/[var:] marker(s), 0 recorded plate
read(s)` / `⛔ GATE FAILED` / `⛔ 0255A 0031.md [sic: *quaerunque*]` (exit 1). 255A is read in stint 12's `7769-PLATE-READS-l.json` (p131, 600 dpi);
the gate clears when the stint files are merged into `data/plate-reads.json`.

**For the blind read:** 0043 ⟦p4⟧ ⟦s3⟧ 290C *nec … nulla* POLARITY `[cj:]`; ⟦p4⟧ ⟦s3⟧ and ⟦p6⟧ ⟦s8⟧ *non omnino* "not altogether"; ⟦p6⟧ ⟦s3⟧ *a c* twice;
⟦p2⟧ ⟦s11⟧ *intus*; ⟦p6⟧ ⟦s4⟧ anacoluthon; ⟦p4⟧ ⟦s2⟧ *dubium non est nihil … differre*; f05 caption *aun* (P44) and *Gn*/*Cn*; 0044 ⟦p2⟧ ⟦s8⟧ *alios*.

## Fold (post-stint)
Fold pass, 2026-12-20 (standing ruling: every pending TEI patch folded after the stints, in place, stamps unchanged). No re-chunk, no
re-run of `mark-sentences`. `data/tei-patches/7769.json` now holds **47 patches** (the 6 applied before chunking + 41 folded here),
sorted by column; `node scripts/patch-audit.mjs 7769`: 47 patches, 0 failed, 1 warning (P19, band differs by design: the edit is the
band letter itself). Each patch was built from the PENDING list by `scripts/patch-build.mjs` (40 reported, 40 resolved, 0 refused;
P19 written by hand), and the Latin chunk edited at the same words. **Identity check:** `chunk-work.mjs 7769 --out` (scratch) with the
patches, compared with the edited chunks stamp-stripped: bodies identical in all 45 chunks; the only differences are seven frontmatter
`words:` counts, 1–2 lower in the regeneration where a split word was joined or an intruded word removed (0003 2615/2613, 0009
1566/1565, 0010 1360/1358, 0011 1066/1065, 0017 1151/1150, 0030 932/931, 0039 1553/1552), kept to match the English twins (C11/C12
precedent). `data/plate-notes/coverage.json` restored after each scratch run.

**Folded, text (TEI patch + Latin chunk; the English already rendered the plate, unchanged):**
- P1 168D *Eorum* (0002) · P2 170B *universalis* · P3 170C *Aristotelis* · P5 173C *accidens* (0003) · P7 175C *alterum de* (0004, body
  AND the `incipit:` line, Latin and English frontmatter together) · P9 183C *omnibus* (0007) · P10 189B *grammaticum* · P11 190B
  *invenerit* (0009) · P12 192D *substantia* · P13 194B *sensibile* (0010) · P15 196A *substantias* · P16 196A *vel* (0011) · P23 210B
  *definitis* (0017, body AND `incipit:`, Latin and English) · P25 211C *Eadem* (0017) · P27 227A *omni* (0022) · P29 238D *gravabimur*
  (0026) · P30 252B *nondum* (0030) · P31 255A *vel* (0031) · P32 262A *pati* (0033) · P35 273B *opponuntur* (0037) · P36 278A *negatio*
  removed · P37 276D *rursusque* · P38 276D *frigidum* (0039) · P40 282D *albedo* · P41 283C *igitur* (0040) · P42 285A *prooemium*
  (0041) · P43 290B *transferri* (0043). **27.**

**Folded, punctuation (TEI patch + Latin chunk; English unchanged, it already had the mark or the stop):**
- P4 170D comma (0003) · P8 178D colon (0005) · P14 194D point · P17 196B comma (0011) · P18 200A point (0012) · P20 207D comma · P21
  208C semicolon · P22 209C comma (0016) · P24 210B comma (0017) · P28 227D point (0022) · P33 264B point · P34 264B semicolon (0034) ·
  P39 282D point (0040). **13.** No stamp moved: each new stop falls inside the existing ⟦s⟧ (P14 ⟦s4⟧, P18 ⟦s6⟧, P28 ⟦s15⟧, P33/P34
  ⟦s13⟧, P39 ⟦s13⟧), as the stints recorded.

**Folded, anchor (TEI patch + Latin AND English chunk):**
- P19 202C: the second `[0202B]` in 0014 ⟦p2⟧ ⟦s5⟧ (*dimensionibus [0202C] quam esse album* / "three dimensions [0202C] than to be
  white") → `[0202C]`. The first `[0202B]` (⟦s3⟧) stays. 0014 `colFirst`/`colLast` unaffected. **1.**

**Folded, figure captions (our plate transcription, not TEI: `data/plate-figures/7769.tsv` row + Latin `[fig:]` line together; no
tei-patches entry):**
- P6 f01 (0003 ⟦p2⟧ ⟦s1⟧): *non in subiecto est* → *neque in subiecto est*. English already "nor is in a subject": unchanged.
- P44 f05 (0043 ⟦p7⟧ ⟦s1⟧): `aun [?]` (Latin `aun (?)`) → `aun`, and the tsv note's "printed upside down on ours … recorded as 'aun
  [?]'" → italic, upright in all three copies (600 dpi), sense unknown, not guessed. English already plain "aun": unchanged. The
  regenerated Latin `[fig:]` lines match the edited chunks. Figure ids unchanged, so preflight 6b (id present + trace) is unaffected. **2.**

**NOT folded:**
- **P26 216D *DE RELATIVIS.* head.** Tested both TEI forms against the chunker (scratch, `--out`). (a) As a new `<div1><head>`, the form
  the TEI gives every other section head, the one that puts it in the `heads:` lists and the "(cont.)" headings: **the chunker re-cuts
  the work, 45 → 46 chunks** (0019 becomes 216C–216D, 220 words, and every later chunk number shifts), i.e. a re-chunk and re-stamp of
  0019–0044. (b) As a `<head>` inside the *DE QUANTITATE* division: boundaries hold, but the chunker emits it only as a body `## ` line,
  so the `heads:` lists and the 0019–0026 "DE QUANTITATE. (cont.)" headings stay as they are, and the line would lose its ⟦p2⟧ ⟦s1⟧ stamp
  (heads carry no id), leaving 0019 ⟦p1⟧ ⟦p3⟧. Form (a) needs a re-stamp, which the ruling's proviso excludes; form (b) does not
  deliver the ruling's heads list or headings and still changes a stamp. **So, per the ruling: left as the italic paragraph (0019 ⟦p2⟧
  ⟦s1⟧ *DE RELATIVIS.* / *ON RELATIVES.*), and the head is recorded here and under "Titles, bounds, layout".** The 0019–0026 headings
  still read "DE QUANTITATE. (cont.)" / "ON QUANTITY. (cont.)"; they change only if the work is ever re-chunked, at which point the
  div1 patch above is the one to file. **1.**

**Reconciliation edit (ruling: *studiosus* "zealous" work-wide):** 0012 ⟦p2⟧ had three "virtuous" for *studiosa/studiosus/studiosum*
(⟦s1⟧ "depraved and virtuous", ⟦s3⟧ "depraved and virtuous", ⟦s6⟧ "virtuous from depraved"), not one: all three → "zealous". Stint-6
glossary row updated. Grep of the whole English: no other "virtuous"; every other *studios-* site (0026 ⟦p1⟧ ⟦s9⟧, 0030 ⟦p4⟧ ×2, 0035
×4, 0038 ×2) already "zealous".

**Gates after the fold:** `verify-english 7769`: OK, 45 chunks. `plate-gate 7769`: FAILED on 0255A 0031 `[sic: *quaerunque*]` only
(0 recorded plate reads: the stint plate-read files are not merged yet; the merge clears it).

## Blind read (A, B, C): findings and fixes
Fixer pass, 2026-12-20. Reports `data/briefs/7769-BLIND-READ-{A,B,C}.md` (A 0000–0014, B 0015–0028, C 0029–0044); orchestrator rulings
in `translate/boethius-c13/RUN.md` ("Rulings for the fixer"). Each finding re-read Latin twin against English; edits minimal, inside the
stamped sentence; no ⟦p⟧/⟦s⟧ stamp, column anchor or existing marker moved (checked by diff of stamps and anchors on every edited chunk).
No Latin chunk edited. Totals: **34 findings: 18 fixed** (13 ours, 5 register), **4 new `[cj:]`** (5 markers), **10 crux only**, **2 rejected**.
Our negation defects fixed: A1 (doubled), C1 and C9 (scope), C2 (*non omnino* value); register fixes touching a negative: A3, B9, B12.

### Fixed (before → after)
- **A1 0000 ⟦p1⟧⟦s18⟧ 160A** *cujus non nimium ingredientium mentes capaces esse potuissent* (one *non*, rendered twice): "of which the minds
  of those entering not very far could not have been capable" → "of which the minds of those entering could not have been very capable".
- **A2 0000 ⟦p1⟧⟦s12⟧ 159C** *id quod dicitur homo, nomen est hominis*: *hominis* had been folded into the apposition. "of that which is said,
  "man", "name" is the name, which is" → "that which is said, "man", "name" is the name of "man", which is".
- **A3 0000 ⟦p1⟧⟦s34⟧ 161C** *Nec illud fere dubium est* (*fere* under a negative = "hardly"): "Nor is that almost doubtful" → "And that is hardly
  doubtful".
- **A8 0013 ⟦p3⟧⟦s3⟧ 201B** *ne hoc quidem ipsum consulis vacat officio*: "is free of the office of a consul" → "lies outside the office of a
  consul" (removes the reversed reading "is exempt from").
- **B1 0023 ⟦p10⟧⟦s1⟧ 232C** (lemma) *simul cum sensato*: the sense-endowed animal (the lemma's own *simul enim et animal fit et sensus*); "the
  sensed" made the lemma contradict ⟦s2⟧ *Sensile autem ante est*. "together with the sensed" → "together with the sentient". **Every *sensat-*
  site in the work checked: this is the only one** (grep of all 45 Latin chunks); the English "sensed" elsewhere renders *sentiri* (verb),
  untouched. Glossary row (*sensile; sensatum*) updated.
- **B2 0024 ⟦p1⟧⟦s12⟧ 233A–B** *cum quaelibet res una earum prior sit, et altera prior erit* (*una*, *altera* ablatives of comparison): "when any
  one of them is prior, the other too will be prior" → "when any thing whatever is prior to one of them, it will be prior to the other too".
- **B6 0019 ⟦p6⟧⟦s25⟧ 219C** *jam diximus nunc quid sit; quod ait …, requirendum est*: "we have already said now what it is; what he says, …, must
  be inquired into" → "we have already said; now what it is, what he says, …, must be inquired into" (the plate's point after *sit* is not moved
  in the Latin; the English construes *nunc quid sit* with *requirendum est*).
- **B7 0021 ⟦p4⟧⟦s7⟧ 225D** *statim reddit ex more conversio* (intransitive; cf. ⟦s3⟧ *mox redit consueta conversio*): "renders" → "returns".
  *reddit* stands in the Latin; no `[sic:]`.
- **B9 0020 ⟦p2⟧⟦s7⟧ 220B** *Omnis autem denominatio non est id quod …* (none is): "But every denomination is not that which" → "But no
  denomination is that which".
- **B11 0025 ⟦p3⟧⟦s2⟧ 237B** *duplus est fieri; enim nullo modo potest, ut …* (*enim* cannot open its clause; the sense is *… duplus est; fieri
  enim nullo modo potest, ut …*): "towards which the quaternary is double to come about; for in no way is it possible that" → "towards which the
  quaternary is double; for it can in no way come about that". The printed point stays in the Latin (Pattern 8); the English follows the
  construal.
- **B12 0027 ⟦p5⟧⟦s32⟧ 242C** *hoc tantum excepto, ut non eas vis aliqua major … impellat et destruat*: "this alone excepted, that some greater
  force of some change does not drive them and destroy them" → "this alone excepted: that no greater force of some change drive them and
  destroy them".
- **B13 0026 ⟦p1⟧⟦s2⟧ 238B** *manum foras exerat*: "should put a hand out of doors" → "should put a hand out".
- **C1 0031 ⟦p1⟧⟦s34⟧ 254D** *vel posito nomine non secundum nomen quae sunt, qualia denominative dicuntur*: the *non* governs *dicuntur*; the
  English asserted they ARE said denominatively, against the sentence's own *neutra … denominative fit*. "those which are not according to the
  name are said denominatively of what quality" → "the things which are of what quality are not said denominatively according to the name".
- **C2 0043 ⟦p4⟧⟦s3⟧ 290C** *quod commutatur non omnino neque generatur, neque corrumpitur* (ruled: "not in every case"): "is not altogether
  either generated or corrupted" → "is not in every case either generated or corrupted".
- **C6 0042 ⟦p4⟧⟦s1⟧ 288A** *ea quidem cujus causa erat*: "that one, namely, of which it was the cause." → "that one, namely, on account of which
  the other was." (judged; reasoning below).
- **C8 0031 ⟦p1⟧⟦s23⟧ 254A–B** *nam cum virtus qualitas sit …, ergo quicunque …*: *ergo* had been smoothed to "yet". "for although virtue is a
  quality … yet whoever" → "for when virtue is a quality … then whoever".
- **C9 0032 ⟦p2⟧⟦s22⟧ 257D** *quibus indubitate comparatio inveniri non possit*: the adverb had gone under the negation. "comparison cannot
  undoubtedly be found" → "comparison undoubtedly cannot be found".
- **C10 0038 ⟦p5⟧⟦s4⟧ 276C** (lemma) *vel quodcunque crementum sumpserit* (*vel* "even", as ⟦s3⟧ *vel modicum* "even a little"): "or whatever
  growth he has taken" → "even whatever growth he has taken".

### New `[cj:]` (Pattern 18: the printed word's English stays, the reading in the bracket)
- **B5 0018 ⟦p4⟧⟦s1⟧ and ⟦s5⟧ 215D–216B** (lemma, both sites) *maximae quantitatis*: Boethius's own adjacent paraphrase reads the adverb on both
  sides (0018 ⟦p3⟧⟦s8⟧ *ad maxime propria … regressus est*; 0019 ⟦p1⟧⟦s1⟧ *Quantitatis proprium apertissime designat*). "the greatest quantity"
  → "the greatest* [cj: *maximae*; read *maxime*, "most of all"] *quantity" at each site (marker outside the lemma's italic, as 0021). 0011
  ⟦p1⟧⟦s1⟧ *a maximae proprio substantiae* stays crux (ruled).
- **C5 0035 ⟦p2⟧⟦s2⟧ 264D** *aut ut aliquid* (the lemma two lines above, ⟦p1⟧⟦s2⟧, *aut ut ad aliquid*): "or as something" → "or as something
  [cj: *ut aliquid*; read *ut ad aliquid*, "as towards something"]".
- **B4 0026 ⟦p1⟧⟦s5⟧ 238C** *quod omnino verum est* (judged): "which is altogether true" → "which is altogether true [cj: *omnino verum est*;
  read *non omnino verum est*, "not altogether true"]".
- **0036 ⟦p1⟧⟦s12⟧ 267C** *interea* (judged; C13 of reader C): "which could meanwhile be" → "which could meanwhile [cj: *interea*; read *inter
  ea*, "between them"] be".
- `[cj:]` is not gated by `plate-gate.mjs`; all four sites stand on pages collated against both printings (stints 7, 11, 14; cruces above).

### Judged at the text (reasoning)
- **B4 0026 *omnino verum*: `[cj:]`.** Test: dropped *non* only if the printed sense contradicts the adjacent argument (class 2). It does, on
  three counts within the paragraph. ⟦s6⟧ *Multa enim sunt quae aliter … diffiniuntur, et aliter accipiuntur* gives, with *enim*, a reason
  against the rule just called altogether true; ⟦s7⟧ then frames the definition *Album est quod … color nigro contrarium*, which takes the
  defined thing into its definition; and ⟦s8⟧ says so outright (*Atque ita rem ipsam in sua diffinitione sumimus*) and files the rule among
  Aristotle's *verisimilia topicorum … argumenta*, merely likely arguments, which is the opposite of *omnino verum*. *tamen* in ⟦s5⟧ also wants
  a concession, which only the negated reading supplies. Read as printed, the paragraph asserts a rule and in the same breath breaks it and
  demotes it; with *non* it is a single argument. This is a dropped negative, so the tier polarity ruling governs, not the construe test. Both
  printings agree (stint 11). The stint-11 crux above ("no negative is at fault: *non oportere* stands") is superseded: the *non* missing is the
  one before *omnino*, not the one with *oportere*.
- **C6 0042 *cujus causa erat*: English fixed.** Test: fix the English if it misconstrues; crux if the Latin itself says the effect. The doctrine
  is fixed by the lemma's gloss at 0041 ⟦p9⟧⟦s2⟧ and ⟦p10⟧⟦s12⟧: of convertibles, *id quod alterius … causa est* is prior. The printed *ea quidem
  cujus causa erat* has no expressed subject for *erat*, so it admits two construals of equal ellipsis: (a) *causa* nominative, "that one of
  which [the other] was the cause", which names the effect; (b) *causa* the ablative with the genitive ("on account of which"), with *erat*
  "was, existed": "that one on account of which [the other] was", which names the cause and agrees with the same sentence's *alia res alii
  causa atque principium est* and with 0041. Since the words themselves do not force the effect and one construal gives Boethius's doctrine, the
  Latin does not say the effect; the English had chosen the construal that reverses it. Fixed to (b), supplying "the other" for the unexpressed
  subject. Crux note: (a) remains grammatically possible; if it were meant, it would be an author's slip, not Migne's.
- **0036 ⟦s12⟧ *interea*: `[cj:]`.** Test: if it does not construe as "meanwhile", `[cj:]` reading *inter ea*. "no middle which could meanwhile
  be in the subject substance": the sentence has no time frame for "meanwhile" to refer to (it states a standing condition of number and of
  health/sickness), so the adverb does no work and the sentence does not construe as "meanwhile". The sense wanted is spatial, the middle that
  lies between the contraries, and the work prints exactly *inter ea* two sentences earlier (⟦s10⟧ *nulla inter ea medietas clauditur*) and the
  same idea at ⟦s13⟧ (*inter se medietatem*). One word in all copies (stint 14), so a fused-division reading, kept as printed with the
  bracket beside it.
- ***propterea*/*praeterea* (0036 ⟦p1⟧⟦s12⟧, reader C7): crux only.** *nec est quod propterea numero inesse possit* "nor is there anything which
  on that account could be in number". *propterea* is odd (it points back to the even/odd disjunction as a reason) but the clause construes,
  and its claim, that nothing further can be in number, is true and is the argument; it reverses nothing and has no witness in the work for
  *praeterea*. That is a merely odd reading, which the class-3 ruling does not license. Crux stands as stint 14 logged it.

### Crux only (no change to the English)
- **A4 0007 ⟦p2⟧⟦s1⟧ 182A** *aut subjecto non est* (no *in*): Boethius's ellipsis (three copies agree; reader withdrew the Migne claim). Logged.
- **A5 0007 ⟦p2⟧⟦s20⟧ 183B** *Non omnia genera neque omnes substantias dico, sed eas tantum species*: the contrast wants *species*; *substantias*
  is probably an anticipation. It construes; crux only (ruled). New to this file.
- **A6 0010 ⟦p4⟧⟦s4⟧ 193A** *partes accidentium* (sense "to be accidents", ⟦p4⟧⟦s1⟧): construes; crux only (ruled). Logged.
- **A7 0007 ⟦p2⟧⟦s32⟧ 184A *in hoc opera*; 0014 ⟦p2⟧⟦s12⟧ 202D *alia modo***: case-ending slips rendered by sense; no polarity effect. Logged;
  reader: no action.
- **B8 0022 ⟦p4⟧⟦s1⟧–⟦s2⟧ 228B** (lemma) *In aliquibus autem verum non est*: the *enim* examples support "true in most"; Migne's/the lemma's
  sequence, English faithful. Logged; crux only.
- **B10 0021 ⟦p4⟧⟦s10⟧ 225D** *quoniam prius ad avem non dicitur*: a possibly intrusive *non*; read as "not [fittingly] said" the text survives.
  Crux only (ruled). New to this file.
- **C4 0029 ⟦p4⟧⟦s7⟧ 247C** *eodem infectum calore* (*colore*?): construes; crux only. Logged.
- **C7 0036 ⟦p1⟧⟦s12⟧ 267C** *propterea* (*praeterea*?): judged above; crux only.
- **C11 0035 ⟦p6⟧⟦s15⟧ 266C** *oppositi sui non boni* "of its opposite, not the good of it": the genitive reads as apposition ("the not-good").
  Not listed in the fixer rulings; the English gives the sense and asserts nothing false, so no change; crux only, for the orchestrator.
- **C12 0043 ⟦p6⟧⟦s3⟧ 290D** *a c, a b, b d, a c* (*c d* wanted): figure letters as printed; crux only. Logged.
- Reader B's minor list (0025 ⟦p2⟧⟦s2⟧ lemma without *ad*; 0028 ⟦p5⟧⟦s5⟧ *secundum qualitatis*; 0028 ⟦p3⟧⟦s11⟧ *Pugilis*; *Herminius*
  "Herminus", ruled; 0018 ⟦p1⟧⟦s24⟧ comma run): all logged; no change.

### Rejected
- **B3 0018 ⟦p1⟧⟦s6⟧ 213A–B** *nec quantitates et contraria videantur*: the stint's construal (*nec quantitates [sint], et contraria videantur*)
  is grammatical and is the argument (0017 ⟦p2⟧⟦s3⟧ *dicens non esse quantitates*); withdrawn by the reader. No change.
- **C3 0029 ⟦p4⟧⟦s4⟧ 247C** *lecturus* (w2 *tecturus*): the first printing construes; base text stands (ruled). Crux as logged.

### Gates
`node scripts/verify-english.mjs 7769` → `verify OK: 45 chunks, columns/notes/sections aligned, no duplicate paragraphs`.
`node scripts/plate-gate.mjs 7769` → `gate OK — every marker stands on a column that was read.` (1 `[sic:]`/`[var:]`, 148 reads).
