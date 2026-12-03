# Boethius, *De persona et naturis duabus* / *Contra Eutychen* (Opuscula sacra V; PL 64.1338C–1354D), cruces

Seven chunks. **Stint 1 (B-3, Opus, 2026-12-02):** plate read of the whole work (pp. 686–694, corners first) for foot notes, note
keys and Greek; TEI patches; chunk; sentence anchors (stamped once: 12 paragraphs, 202 sentences); chunks **0000–0002** (the
Prologue to John the Deacon and Chapters I–IV, cols 1338C–1347C, 2,810 of 5,913 Latin words) translated and collated word by word
at the plate (pp. 686–691). Stint 2 (B-4) translates 0003–0006 (Chapters V–VIII, cols 1347C–1354D) and appends below under its own
heading, KEEPING §0 and the Conventions. It may not re-chunk or re-stamp: a TEI fault found now goes in its crux and in
`data/briefs/7785-PENDING-TEI-PATCHES.md`.

`verify-english.mjs 7785` after stint 1: fails only on the four missing chunks (0003–0006); 0000–0002 raise no error.

**Apparatus fired in stint 1: 3 `[nt:]` (Migne's three foot notes, all letter-keyed) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]`.**

## §0 · GLOSSARY

**The master glossary is B-2's, in `src/english/7780/cruces.md` §0, and is adopted here whole** (it was on disk when this stint
began translating). The rows that matter most in this work, as applied:

| Latin | English | Greek, as Boethius equates it (1344C–D) |
|---|---|---|
| *essentia* | essence | *οὐσία* |
| *subsistentia* / *subsistere* | subsistence / to subsist | *οὐσίωσις* / *οὐσιῶσθαι* |
| *substantia* | substance (never "hypostasis") | *ὑπόστασις* |
| *substare* | to stand under (*substant* "stand under", *substantes* "standing under") | *ὑφίστασθαι* |
| *persona* | person | *πρόσωπον* |
| *natura* | nature | |
| *esse* | being; "to be" where infinitival | *εἶναι* |
| *divinitas* / *deitas* | divinity / deity | |
| *homo* / *humanitas* | man / humanity | |
| *assumptio*, *assumere* | assumption, to assume | |
| *copulatio* | coupling | |
| *conjunctio*, *conjungere* | conjunction, to join | |
| *individuus* | individual | |
| *praedicari* | to be predicated | |
| *intellectus*, *intelligere* | understanding, to understand | |
| *secundum se* | in respect of itself | |

**Additions for this work (not in the master; proposed to the orchestrator for reconciliation):**

| Latin | English | note |
|---|---|---|
| *rationalis* / *rationabilis* | rational / rationable | Boethius uses both in his definitions of person (1343C–D *naturae rationalis individua substantia*; 1345C, 1345D *rationabilis naturae*); kept apart. *irrationalis* / *irrationabilis* "irrational" / "irrationable" likewise |
| *subesse* | to be under | kept apart from *substare* "to stand under" |
| *supponere*, *suppositus* | to put under, put under | |
| *subjicere*, *subjectus*, *subjectum* | to subject, subject (to), subject | as master |
| *subministrare* / *ministrare* | to furnish / to minister | |
| *jungere* | to link | kept apart from *conjungere* "to join" (1345D, 1347A) |
| *adjungere* | to attach | (note to 1338C) |
| *adunare*, *adunatio* | to unite, union | *unio* does not occur |
| *disjungere* / *discretus*, *discretio* / *separare* / *sejungere* / *segregare* | to disjoin / distinct, distinction / to separate / to sever / to set apart | five Latin words, five renderings |
| *diversus*, *diversitas* | diverse, diversity | as master |
| *facere* / *pati* | to act / to be acted upon | 1341C (nature as *quod facere vel quod pati possit*) |
| *per se* / *per accidens* | through itself / by accident | 1342A–B; *secundum se* stays "in respect of itself" |
| *specifica differentia*, *specificatus* | specific difference, specified | 1342B, 1345C |
| *informare* | to inform | 1342B, 1344C |
| *proprietas* | property | as master |
| *nomen* / *vocabulum* / *appellatio* / *nuncupatio*, *nuncupare* / *appellare*, *vocare* | name / word / appellation / naming, to name / to call | |
| *conventus* / *concilium* | meeting / council | 1338C and the first note |
| *ratio* | reason (1343B); "the reason is" (1344D); "by reason" (1345D); "reckoning" (1347A *diversa ratione*) | polysemous; rendered by sense, not fixed |
| *Christus* (pl. *Christi*) | Christ, Christs | 1346A–1347A |

## CONVENTIONS (this work)

1. **Title.** The plate (p686, mid-page, under the tail of *Confessio fidei* 7779 and a rule) prints the title block
   **AN. MANL. SEV. BOETII / LIBER DE PERSONA ET DUABUS NATURIS / CONTRA EUTYCHEN ET NESTORIUM, / AD JOANNEM DIACONUM ECCLESIÆ
   ROMANÆ.**, then the head **PROŒMIUM.** Our TEI has no title block, only the head *PROOEMIUM.* (rendered "PROLOGUE.", as B-2
   rendered it in 7780); works.json title *De persona et naturis duabus*. Nothing was retitled and no title restored (the 7779/7780
   precedent); Wilson decides. Running heads seen: p686 *LIBER DE PERSONA ET NATURIS DUABUS.* (per A4), p688 *LIBER DE PERSONA ET
   DUABUS NATURIS.*, p689 *AN. MANL. SEV. BOETII*, p690 *LIBER DE PERSONA ET DUABUS NATURIS.*, p691 *AN. MANL. SEV. BOETII*, p692
   *LIBER DE PERSONA ET DUABUS NATURIS.*, p693 *AN. MANL. SEV. BOETII LIB. DE PERSON. ET DUAB. NATURIS.*, p694 (Gilbert's)
   *IN LIB. DE DUAB. NATUR. ET UNA PERSONA CHRISTI COMMENT.*
2. **Bounds.** The work is printed whole, not as lemmata: from 1338C (p686) to 1354D *… omnium bonorum causa perscribit.* (p694).
   On p694, under a rule, begins *GILBERTI PORRETÆ COMMENTARIA / IN LIBRUM DE DUABUS NATURIS ET UNA PERSONA CHRISTI.*, which is not
   ours. Chapter heads are the TEI's (*CAPUT I.*–*CAPUT VIII.* with an italic title), and the plate sets them so.
3. **Migne's foot notes: three, all keyed by a raised letter *a* (the letters restart on each page; the second printing keys them
   *(a)*).** None of the three keys is in our TEI; each is recovered whole to `data/plate-notes/7785.tsv` with the key written
   *(a)* in the anchor, injected as `[cn: a | …]`, and given a translated `[nt:]` at the same point (the letter layer's content
   test: each note is prose). `inject-plate-notes.mjs 7785 --dry-run` (on the dry chunks): **3 injected, 0 skipped**; the real
   chunk run: **3 injected, 0 skipped**.
   - **p686, 1338C, after *legeretur*** (0000 ⟦s3⟧): *Næ quod non est somniat Martianus Rota …* to *… hoc est nimirum anno 544.*
     The longest note in the work (≈620 words): on the council at which the letter was read (not Chalcedon, not a council of
     the Acephali: a Roman meeting under pope Symmachus, c. 512), the Easterners' letter to Symmachus quoted at length, and the
     subscription of Arator's poem (544) as evidence for such Roman readings. It fills the foot of p686 and the whole foot of p687.
   - **p687, 1339A, before *Assederam*** (0000, after ⟦s5⟧'s first sentence): *Symmacho nimirum socero suo …*: the man whom Boethius
     *maxime intueri cupiebam* is Symmachus, his father-in-law; Ennodius's eulogy quoted.
   - **p688, 1341B, before *Deus et materia*** (0000 ⟦s6⟧ of ⟦p3⟧): *Ita omnes libri vett. mss., non Deus et natura.* A reading
     note followed by a prose defence of it, with Greek from John 1:18, 1 Cor 13:12, Rom 1:20, Plato, Zeno, the *Timaeus*,
     Aristotle, and Augustine *Conf.* XII. (So the plate attests that some editions read *Deus et natura*; Migne's text and ours
     read *Deus et materia*.)
   - In the English `[nt:]`s the Greek stays Greek (not italic, as Migne sets it in roman Greek type inside the note), and each
     Greek phrase is followed by the English of Migne's own italic Latin version; Greek that the note does not put into Latin
     (*σῶμα*, *σωματική*, *ἀΐδιος*, *οὔτε πλείων…* glossed only by *neque crescat…*) is left untranslated (E3). Scripture in the
     notes is rendered from Migne's Latin version (*Deum nemo vidit unquam*, *per speculum in ænigmate*, *Invisibilia enim
     ipsius…*), echoing the familiar English where the Latin matches. *D.* (*Divus*) before Paul and Augustine is "St".
4. **Greek in the text.** Every Greek word of the work stands in cols 1343D–1345D (CAPUT III and the opening of IV) and every one
   was read at 600 dpi on both printings. Letters, accents and breathings agree with the TEI throughout, except: (a) two stops,
   patched (below); (b) 1345B *οὐσίῶσθαι*, printed with a stray acute on the iota in OUR printing exactly as in the TEI, while the
   second printing (p666) prints *οὐσιῶσθαι*: a printing difference that does not touch construal, NOT patched (E11 as extended to
   PL 64), carried in the English as the Latin twin prints it. Following the master glossary (7780 §0), **the Greek is set in
   italics in the English**, in the case the Latin prints (*ὑπόστασιν*, *ὑποστάσεως*, *οὐσίας*), with no English for it beyond the
   Latin Boethius himself sets beside it (E3). The Latin twin carries the Greek in roman (the chunker drops the TEI's `<foreign>`).
   The Greek sentence at 1344A (*Αἱ οὐσίαι … ὑφίστανται*) and the etymology at 1343D (*παρὰ τοῦ πρὸς τοὺς ὦπας τίθεσθαι*) are left
   in Greek: Boethius translates the first himself (*id est, Essentiae …*), and the second only paraphrases the Latin clause before it.
5. **TEI patches (2), applied before the one chunk run** (`data/tei-patches/7785.json`): 1344A *ὑφίστανται·* → *ὑφίστανται :* and
   1345A *οὐσιώσεις·* → *οὐσιώσεις :*. In both places the TEI has a Greek ano teleia where both printings set a spaced Latin colon.
   (The chunk word count rose 5,911 → 5,913 because the detached colons now count as tokens.) No other TEI fault in cols
   1338C–1347C: our TEI agrees with the plate word for word on pp. 686–691.
6. **The addressee** (John the Deacon) is singular throughout the Prologue (*te*, *tu*, *meministi*, *recorderis*, *pronuntiaveris*;
   1341C *Habes*): "thou" (Pattern 17). *reperias* in the second note is the generalizing singular: "thou mayest find".
7. **Segmenter.** `mark-sentences` made a paragraph holding only the column mark (0000 `⟦p2⟧ ⟦s1⟧ [1341B]`, from the TEI's `<pb/>`
   before CAPUT I's `<p>`), reproduced as it stands; and it did not break after *inventus est.* (0000, before the second note and
   *Assederam*) nor after *discretio?* (0002, before *[1347B] Non est igitur*): the English repeats `⟦s5⟧` and `⟦s31⟧`.
8. **Etymologies at 1343D.** *persona* stays "person" (master glossary) even where it means the actor's mask, because Boethius's
   argument is that the name was carried over from the mask; the Latin words of the etymology stay Latin in italics (*persona*,
   *personando*) with our gloss in square brackets; *a sono* is rendered "from sound" because the next sentence repeats it as an
   ordinary word.

## Cruces (stint 1, chunks 0000–0002)

- **1338C (note a, p686).** *Deinde qui hic agi …* and *Postremo qui …* are relative clauses with no main verb, continuing the opening
  *somniat Martianus Rota, qui …*; rendered as printed ("Next, he who thinks …"; "Lastly, he who believes …"), as fragments.
- **1338C (note a).** In the Easterners' letter, *in quibus visus, visus est et palpatus*: *visus* is printed twice (on both
  printings). Inside an `[nt:]` no `[d:]` can nest, so it is rendered "in which, seen, he was seen and handled", literally.
- **1338C (note a).** *in duabus autem subsistentibus naturis cum unitate non pati confiteri*: an infinitive still governed by
  *dicunt*; rendered "but in two subsisting natures with unity not to bear to confess him". The repetition days list *Prima …
  secunda … quarta*, with no *tertia*: as printed.
- **1338C (note a).** *quam integram ex veteri nostro codice descripsimus*: "we" is the earlier editor whose note Migne reprints (the
  7779 precedent). *ad Ennodium publicaverat* is rendered "had published with Ennodius" (Sirmond's edition of Ennodius).
- **1338D *quominus venires, occupatione distractus es*.** "distracted by occupation, wast kept from coming".
- **1340A *minus vero quam caeteri afferebam, falsae scilicet scientiae praesumptionem*.** The accusative names what Boethius brought
  LESS of than the others (he lacked their presumption). Rendered "but I brought less than the rest, to wit, the presumption of a
  false knowledge", which keeps the Latin's construction; the sense is the preceding *nihil caeteris amplius … imo vero aliquid
  etiam minus*.
- **1340B *quasi deterior fiat inscientiae causa dum tegitur*.** "as though the cause of ignorance became worse while it is covered":
  irony (covering it does make it worse); rendered literally.
- **1341A *tum demum ejus cujus soleo judicio censenda transmittam*.** Elliptical; "[judgment]" and "[to seek]" supplied. The second
  note shows the editor taking *ejus* of Symmachus too.
- **1341A *Christianae medietatem fidei temperabo*.** "I will temper the mean of the Christian faith" (the middle way between the two
  extremes just named).
- **1341B *Natura, est earum rerum quae …*.** The plate (and TEI) prints a comma after *Natura*; carried ("Nature, belongs to those
  things …"), Pattern 8.
- **1341B *Additum vero est quoquomodo*.** *quoquomodo* is quoted from the definition, unmarked on the plate; our quotation marks
  ("in some way"), Pattern 6. Likewise *quae cum sint* (1341C) "since they are" and *motus principium* (1342A).
- **1342A *Quod si naturae nomen … ad corporales usque*.** No verb is printed; "[is brought down]" supplied; and "[define it]" in
  *ut hi etiam qui …*.
- **1342B *sed non deorsum per accidens fertur*.** Checked for polarity: the wooden bed is borne down, but not by accident (it falls
  as wood, which is earth); the next sentence agrees. Rendered as printed.
- **1343A *nisi impassibilis gratia substantiae … permutetur*.** *impassibilis* taken with *substantiae* ("by the grace of the
  impassible substance"); the other construal (*impassibilis* as predicate of the creature) is possible and gives the same
  doctrine. "[the substance]" supplied before *of angels*.
- **1343C–D, the definition and its variants.** The plate prints the definition three ways in our range and each is rendered as
  printed: 1343C–D *Persona est naturae rationalis individua substantia*; 1345C *rationabilis naturae individua substantia*;
  1345D *naturae rationabilis individua subsistentia* ("subsistence", printed so on both printings, in a sentence that says *ut
  dictum est*). Not harmonized.
- **1344D–1345A *tametsi non descriptione naturae et secundum id quod subsistere, ὑφίστασθαι, atque substare est*.** Here
  *ὑφίστασθαι* stands beside *subsistere*, though 1344B–C makes it the Greek of *substare*; printed so on both printings, rendered as
  printed ("according to that which to subsist, *ὑφίστασθαι*, and to stand under is").
- **1344D *ut aliqua, id quod est excellentius, … discerneretur*.** *aliqua* taken adverbially ("in some way").
- **1345D *nec tam insipiens quisquam, ut utramlibet earum ratione sejungat*.** "as to sever either of them by reason": *ratione* may
  mean "from the account" (i.e. deny either nature); rendered closely.
- **1346A *esse enim atque unum convertitur*.** Singular verb with two subjects, idiomatic; "are convertible".
- **1346B *utrisque (ut ipse dicit) Christis*.** The parenthesis kept where printed ("to both (as he himself says) Christs").
- **1346B–C *ut ejus, qui solus est natura Deus, cum humana … conveniret*.** No noun for *ejus*; "[the nature]" supplied. The
  sentence opens as an exclamation (*Quam enim magnum est …*) and the plate closes it with a full stop; carried (Pattern 8).
- **1346C *nulla est ei, excellentissimae substantiae, conjuncta divinitas*.** The commas set *excellentissimae substantiae* in
  apposition (dative with *ei*) or as a genitive of quality with *divinitas*; rendered "no divinity is joined to him, of the most
  excellent substance", which keeps the ambiguity.
- **1346C *Esto vero*.** "But be it so:".
- **1347A *Deo vero atque homini quid non erit diversa ratione disjunctum*.** "what will not be disjoined by a diverse reckoning for
  God and man".
- **Scripture.** None quoted in the text of 0000–0002 (the Scriptures named at 1346B and 1347B are not quoted); none diverges.

## Polarity read (stint 1, my own chunks 0000–0002, pair against pair after verify)

Read for a sentence that contradicts its neighbour, and for every negation carried. Negations checked, by chunk:
**0000** *nec puto* / *noluisset* (1339A); *nec quidquam*, *nec ullus* (1339A); *ne si … quidem … poteram* (1339B: "not even if … could
I"); *nihil caeteris amplius*, *aeque nihil* (1340A); *nec deglutiebam* (1340A); *non modo … ignorent*, *ne id quidem* (1340A–B);
*non possunt* (1341B); *sed non naturam*, *Neque enim quod sit aliquid* (1341C); *non nisi in corporibus* (1342A); *non per
accidens* ×2, *sed non deorsum per accidens* (1342A–B); *non enim quia lectus est* (1342B); *neque enim … convenire* (1342C).
**0001** *si non aequatur*, *nec praeter naturam* (1342C); *non potest esse*, *non posse constitui* (1343A); *minime* ×2, *nisi* (1343A);
*neque in non viventibus*, *nullus*, *neque … neque enim*, *neque vero*, *nulla* (1343B); *minime praedicantur* (1343C); *nusquam*,
*nulla persona* (1343C); *nec in universalibus* (1343C); *Neque enim … idem videbitur* (1344B); *non indiget* (1344B); *neque enim
accidentia* (1344C); *non modo*, *neque ipsa indigent* (1344C); *Neque … inops* (1344C); *non dicat*, *tametsi non* (1344D);
*in nullo subjecto*, *non sunt* (1345A); *nullo indigens* (1345A); *Nisi … excluderet*, *non quod* (1345B).
**0002** *non est Christi una persona* (1345C); *nec tam insipiens* (1345D); *nihil in alterum* (1345D); *nihil horum*, *nihil est
Christus* (1345D); *nihil potuit*, *nihil unquam* (1345D–1346A); *Nihil … unum*, *omnino nihil*, *non est unum, nec esse* (1346A); *non
posset*, *nihil est aliud, nisi* (1346A); *nihil simile, nihil* (1346B); *non possit* (1346B); *nec … unam creditur*, *nulla … definitione*
(1346B); *nec ullo alio saeculo* (1346B); *non fuit*, *non erit* (1346C); *nulla … conjunctio*, *nulla … divinitas* (1346C); *cur vero
non* (1346C); *non possunt* (1346D); *Nonne* (1346D); *Nihil … intererit cur non*, *non est una* (1346D); *nulla ex homine*, *nulla
quippe* (1346D); *sicut nec* (1347A); *nullo modo* (1347A); *nec magis* (1347A); *quid non erit* (1347A); *Non est … salvatum*, *nulla
in nos salus* (1347B); *Non autem provenisse*, *nulla … assumptio* (1347B); *non potuit*, *non videbitur* (1347B); *Non est igitur …
salvata*, *nefas* (1347B).
Result: every negation is carried; no sentence of the plate contradicts its neighbour in this range, and none of ours does.
Candidates considered and rejected: 1342B *sed non deorsum per accidens fertur* (consistent with what follows, see the crux);
1347B *Non autem provenisse manifestum est* (the "it" is the salvation just denied; consistent). Clean chunks: 0000, 0001, 0002.

## Stint 2 (chunks 0003–0006)

**Stint 2 (B-4, Opus, 2026-12-02):** chunks **0003–0006** (Chapters V–VIII, cols 1347C–1354D, 3,112 Latin words) translated and
collated word by word at the plate, pp. 691 (1347C–1348D), 692 (1349–1350), 693 (1351–1352), 694 (1353–1354D), corners read first
on each page; second printing pp. 667 and 668 consulted at the sites below. No re-chunk, no re-stamp. `verify-english.mjs 7785`:
`verify OK: 7 chunks, columns/notes/sections aligned, no duplicate paragraphs`.

**Apparatus fired in stint 2: 2 `[cj:]` (1347D, 1350D) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]` · 0 `[nt:]`** (no foot apparatus
on pp. 691–694, as stint 1 found; confirmed this stint on every page).

### Glossary additions, stint 2 (PROPOSED, for the orchestrator's reconciliation)

The master glossary and the stint-1 rows above are applied unchanged (*vocabulum* does not occur in 0003–0006; *nomen* "name"). New rows:

| Latin | English | note |
|---|---|---|
| *sententia* | opinion | as stint 1 at 1346C; 1348A, 1348B, 1349A, 1351A, 1352D, 1354C–D |
| *adunatio*, *adunare* | union, to unite | as stint 1 |
| *sumere* / *assumere* / *suscipere* / *excipere* / *trahere* | to take / to assume / to receive / to take up / to draw | kept apart (1348A–1349B, 1349C, 1352B) |
| *vertere* / *convertere* / *transferre* | to turn / to convert / to transfer | head of Ch. VI *translata* "transferred" |
| *mutare* / *permutare* / *transmutare* / *immutare*, *immutatio* / *commutare* / *transformare* / *transfigurare* | to change / to change over / to transmute / to alter, alteration / to commute / to transform / to transfigure | seven Latin verbs, seven renderings |
| *miscere*, *mistus* / *commiscere*, *commistio* / *permiscere*, *permixtus* / *immistus* / *confundere* / *temperare* / *transfundere* | to mix, mixed / to commingle, commingling / to intermingle, intermingled / immixed / to confound / to temper / to pour over | *confundere* "confound" in its root sense (pour together), honey into water |
| *consistere* / *constare* / *componere* | to consist / to be composed / to compound | Ch. VI–VII turn on *ex utrisque* / *in utrisque consistere* and *constare*; kept apart |
| *corporeus* / *corporalis*; *incorporeus* / *incorporalis*, *incorporalitas* | corporeal; incorporeal / incorporal, incorporality | Boethius alternates; kept apart |
| *aequivocus*, *aequivocatio* / *amphibolus* / *ambiguitas* | equivocal, equivocation / amphibolous / ambiguity | 1351D–1352A |
| *quaternitas* | quaternity | 1352A |
| *medietas* / *medium* | the mean / the mean (*medium tenent* "hold the mean") | as stint 1 *medietatem* 1341A |
| *status* | state | Ch. VIII |
| *praevaricatio* / *peccatum*, *peccare* / *delictum*, *delinquere* | transgression / sin, to sin / offence, to offend | |
| *indigentia* / *egere*, *indigere* | need / to need | |
| *passio* / *pati* / *passibilis* | passion / to be acted upon (stint 1); to suffer where Christ or God is subject (1352A *passa sit*, *passus esse*) / passible | |
| *incommutabilis* | unchangeable | kept apart from *immutabilis* "immutable" |

### Cruces (stint 2)

- **1347D *Nestorius recte tenens duplicem in Christo esse naturam, sacrilege confitetur duas esse naturas* → `[cj:]`.** Printed so
  on BOTH printings (p691, our copy; p667, second printing) and in the TEI. Rendered literally ("sacrilegiously confesses that there
  are two natures") with `[cj: *naturas*; read *personas*, "persons"]`: the printed word makes the sentence condemn as sacrilege the
  very doctrine the same clause calls right (*recte tenens duplicem … naturam*) and that the whole work defends; the parallel member
  (*Eutyches … recte credens unam esse personam, impie credit unam quoque esse naturam*) and 1347C–D (*duplicem credidit esse
  personam*) give *personas*. Pattern 18 bar (the English asserts what the author argues against). Not a printing difference
  (both printings agree), so no TEI patch.
- **1350D *Ex utrisque vero hujusmodi constare non poterit* → `[cj:]`.** Printed *Ex* on both printings (p692; p668) and in the TEI.
  The sentence before says *Ex utrisque enim constare potest*, and the argument (honey and water: composed OF both, not IN both) needs
  *In*. Rendered literally with `[cj: *Ex*; read *In*, "in"]`: the printed word makes the sentence deny what its neighbour asserts,
  the correlative pair *ex … in* on which Chapters VI–VII turn.
- **1350B *sed cum alia res materiae fundamento nititur*: TEI fault.** Both printings (p692 our copy, read at 300 dpi enlarged; p668)
  print *materiæ*; the TEI has *materia*. The English renders the plate ("rests on the foundation of matter"; cf. *nullo materiae
  nititur fundamento* five lines above). Filed in `data/briefs/7785-PENDING-TEI-PATCHES.md`; not applied (no re-chunk in this stint).
- **1348C *Si eo de cujus semine ductus est homo, quem vestita divinitas est?*** *quem* (both printings, TEI) with passive *vestita
  est*: accusative of the thing put on; rendered "with whom was divinity clothed?". The second printing (p667) prints *caro illo
  qua* where ours and the TEI print *caro illa qua* (1348C); ours construes, nothing changes (E11).
- **1348D *per Mariam tamen est procreatum, quod fuerat praevaricatione corruptum*.** "[a body]" supplied for the relative.
- **1349A *Ego quippe, ne in homine quidem, non stulte fieri puto, quod inutiliter factum est*.** The double negative is carried: "I think
  that not even in a man is that done not foolishly which has been done uselessly" (i.e. a useless act is foolish even in a man, much
  more in God). Checked for polarity: consistent with the next sentence.
- **1349B, John 3:13.** Printed *non ascendit in coelum, nisi qui de coelo descendit* (Vulg. *nemo ascendit in caelum nisi qui descendit
  de caelo*). Rendered as printed, *non* with no expressed subject: "There ascended not into heaven any, save he who descended from heaven"; *non* for *nemo* and the word order
  do not change the sense: no `[var:]`. Boethius introduces it as *exemplum*. ⚑ Orchestrator fix after the blind read (2026-12-02): stint 2 had supplied the subject "He", which bound the negation to Christ and made the verse deny the ascension the same sentence asserts (style 7a, mechanism 5). Ours; fixed.
- **1349C *et quod passibile atque mutabile naturaliter existeret, id immutabile permaneret*.** Checked: the humanity would remain
  unchanged while the divinity was changed; as printed.
- **1350A *non dicuntur immista*.** *immistus* is ambiguous in Latin (*in-* privative "unmixed", or from *immisceo* "mixed in"); the
  sense needs "mixed". Rendered "immixed", which keeps the same ambiguity in English. Both printings *immista*.
- **1351B `[1351B]Restat`.** The Latin twin has no space after the anchor; reproduced.
- **1351D *talem significationem conjunctionis ex utraque natura*.** *utraque* singular: "out of each nature".
- **1352B *Et cum haec ita intelligentia discernantur permisceanturque*.** Printed so (p693); "distinguished and intermingled by the
  understanding", as printed.
- **1352C *Quocirca si quatuor haec neque ultra esse possunt, ut in Christo; aut …*.** A protasis with no apodosis, the four cases listed
  after the semicolon; rendered as printed.
- **1352D *Nunc quaerendum est quomodo fieri potuerit ut duae naturae in unam substantiam miscerentur*.** As printed; the question is
  not taken up in Chapter VIII, which opens another (*alia quaestio*).
- **1354A–B, the three states.** Boethius counts the states twice in different orders (1353C–D: Adam before the offence; the state into
  which he could have been changed; after the offence; then 1354A–B: penal, prelapsarian-could-have-been, *tertius … id est medius*).
  Printed so; not harmonized.
- **1354A *hisque non mori*.** "and by these not have died".
- **1354C, the Lord's Prayer.** Paraphrased in indirect speech (*ut fiat voluntas ejus sicut in coelo et in terra, ut adveniat ejus regnum
  et nos liberet a malo*), in that order; rendered as printed, not as the Prayer; not a quotation, no `[var:]`.
- **1354C *Haec enim omnia illa beatissima humani generis fideliter credentium immutatio deprecatur*.** Literal: "For all these things that
  most blessed alteration of the human race of those faithfully believing entreats."
- **1354D, the closing address.** *ad te* "to thee" (Pattern 17, John the Deacon, as stint 1).
- **Bounds.** The work ends at 1354D *… omnium bonorum causa perscribit.* (p694, right column), under which a rule and
  *GILBERTI PORRETÆ COMMENTARIA / IN LIBRUM DE DUABUS NATURIS ET UNA PERSONA CHRISTI.* begin (not ours). Text printed whole, no lemmata.

### Polarity read (stint 2, my own chunks 0003–0006, pair against pair after verify)

Negations checked, by chunk:
**0003** *ne … quidem* (1347C); *non posse … quin*, *non putavit … sine*, *non confiteretur* (1347D); *non aperte* (1348A); *non a Maria
sumptam*, *sumpta non esset*, *non est* (1348A); *non putat generatione*, *non assumente*, *aut minime*, *Si non confitetur* (1348B);
*non fuit caro*, *non ab alio … nisi* (1348C); *non est sumptum*, *non eo homine*, *ex nullius hominis*, *Ex nullo*, *non esset humanum*,
*nulli originali*, *nec poenae*, *non fuit* (1348C–D); *non esset* (1349A); *non ex homine*; *ne in homine quidem, non stulte*; *salvatus
non est*, *negatur*; *non sit salvatum*, *non is qui aeger*; *non fuisse*; *non ascendit … nisi* (1349A–B).
**0004** *non credatur*, *neque permansit*, *neutra* (1349B); *non immutabili … permanente*, *nulla ratione*, *Non enim omnis*, *neque …
neque* (1349C); *Nec vero*, *neque haec omnia*, *neque … nec vero … nec … nisi* (1349D); *non dicuntur immista*, *non mistum*, *nihil
passa* (1350A); *neque his omnibus*, *non omne* (1350A); *nulla ratione*, *nulla communi*, *nullo materiae*, *nullum … cui non*, *ne ea
quidem … nisi*, *non permutabuntur*, *non modo … non est*, *non egeat* (1350B); *Non igitur*, *nec vero*, *nulla … nec*, *Nulla … non
poterunt*, *non est … permutata*, *neque … neque … nullo modo*, *neque … neque*, *nulla his* (1350B–C); *minime*, *non maneant*,
*neutrum*, *negatur*, *non enim poterit*, *non permanet*, *non poterit* (1350D); *non manent, ac non sunt*, *nullum horum* (1351A).
**0005** *nullo tamen modo*, *nec … vertantur* (1351B); *neque … neque … nec*, *non est mel* (1351C); *nec alteram*, *Non autem … tenet*,
*non confiteatur … neque* (1351C–D); *non manere* (1351D); *nihil … quin*, *nec quaternitatem*, *non quod* (1352A); *non substantia*
(1352A); *neque ultra*, *non posse*, *neque tam amens* (1352C–D); *minime sumeretur* (1352D).
**0006** *non credunt* (1353A); *non solum … verum etiam*, *neque … neque* (1353A); *non egebat*, *ne … quidem*, *non debuerit*, *si non
peccasset*, *nulla ratione* (1353B); *non peccaverit*, *non defuisse*, *non sincera* (1353C); *nec adhuc*, *non modo non peccaret …
sed nec posset* (1353C–D); *noluit*, *nec … nec … nec*, *nec quidquam* (1354A); *non fuit*, *nisi*, *nec mors* (1354A–B); *non
defuerunt*, *nullam*, *dubium non est*, *Neque enim*, *nisi … non potuisset*, *non mori*, *nullus ignorat*, *non necessitate* (1354B–C);
*non ita*, *nihil … nihil* (1354C–D).
Result: every negation is carried, none added. Plate sentences that contradict their neighbour: two, both glossed `[cj:]` above
(1347D *naturas*, 1350D *Ex*). Candidates considered and rejected: 1349A *ne … quidem … non stulte* (a double negative that
agrees with its context); 1349C *id immutabile permaneret* (said of the humanity, consistent); 1354B *Restat igitur tertius status, id
est medius* (a second count of the states, not a contradiction). Clean chunks: 0005, 0006 (0003 and 0004 clean apart from the two
glossed sites).

## Blind read (orchestrator, 2026-12-02)
A blind Opus polarity read of all seven chunks: 4 sites, 1 ours (1349B, John 3:13, fixed above). Migne's: 1347D *naturas* and 1350D *Ex* (both `[cj:]`), 1345D *subsistentia* after *ut dictum est* (logged, rendered as printed). Also noted, not polarity: 1351C–D *coronam gemmis auroque consistere* and *quibus corona consistat* print bare ablatives, rendered "in gems and gold" / "in which" from the sentence's own *in his constare dicimus*; Migne prints no *in*. The English repeats ⟦s4⟧ in 0003 (1348A, before "This opinion does not speak out openly") where the Latin sentence runs on: structural, as item 7.
