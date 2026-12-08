# Cruces — 9180, stint D: chunks 0015–0018 (cols 0178C–0198A)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint D, 2026-12-08.
Governed by `translation-style.md` (Pattern 7, E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`,
`data/briefs/E3-STINT-BRIEF.md` (with "Added after round 1") and `translate/eriugena-e3-ierarchia/GLOSSARY.md`.
Lemmata are rendered as Eriugena's Latin version prints them, never conformed to the Greek; no `[gr:]`.
Where Eriugena himself cites the Greek, it is carried in Greek script (E3).

**Plate.** Every column of the range was read at the archive plate (leaves n125–n135, corners read first on
every leaf; `leaf = (odd column + 73)/2` held throughout) AND on the second witness, Google Books Princeton
`YkVOAAAAYAAJ` (`pg=PA<odd col>`, signed `jscmd=click3` fetch, fresh cookie jar per page; every fetch
succeeded, no refusal; corners read on each). Each leaf: columns read by eye in strips, foot cropped full width,
and a tesseract `-l lat` OCR of each column diffed word by word against the twin, every hit checked at the
plate. Reads: `data/briefs/9180-PLATE-READS-0015.json`. Floss rows: `data/briefs/9180-PLATE-NOTES-0015.tsv`.
TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0015.md`.

## Standing decisions for this range

- Floss's VL layer: vl / vl-prose by the GLOSSARY preamble ruling. Two vl-prose rows in this range so far
  (n129 ¹¹ *in textu graeco legis …*, n129 ¹⁷ *forte leg. dici*), each with an English `[nt:]`. No NOTAE
  (lettered) layer on any leaf of the range: checked zero on every leaf.
- Floss's apparatus letters are flagged where neither copy settles them (`[s?]`, `[c?]`, `[u/e?]`), never
  supplied. Greek accents inside Floss's notes are left off where the 1-bit archive scan and the 575-px Google
  render do not settle them (said per row in column 6).
- *aestimare* "esteem", *existimare* "deem", *arbitrari* "reckon" (GLOSSARY), *judicare* "judge", *ducere* "hold":
  kept apart because Eriugena glosses one by another (*Aestimandum est, judicandum plane*; *aestimandum vel
  ducendum*; *existimandum, vel sicut planius transfertur, dicendum*).
- *A superioribus subauditur* "From the preceding it is to be understood:"; *suppletur* "it is supplied".
- *thearchia* in Latin letters "thearchy"; *kyriarchia*, *exusiarchia*, *theletarchia* likewise anglicised
  ("kyriarchy", "exusiarchy", "theletarchy"); Greek-script τελεταρχία, ἐξουσιαρχία kept in Greek (E3). ⚑ new terms.

## 0015 (cols 0178C–0186A)

- **Seam with stint C at n125:** this stint took VL 15–21 (178B–D; ¹⁵ and ¹⁶ stand in band B, below C's ¹⁴);
  C took 1–14. Col 178 from § 2 read and collated: clean.
- 0178B–C lemma *Omnis … speculationem … dependentem inflexibiliter esse*: rendered "That the speculation of every
  hierarchy … is inflexibly dependent", and Eriugena's gloss, which takes the words one by one (*Omnis, inquit,
  hoc est, universalis ierarchiae speculationem, definitionem plane, … inflexibiliter esse*), is rendered word
  for word in his order ("Of every, he says, … the speculation, plainly the definition, … to be inflexible").
- 0178D *negotiationem* "business": his plainer rendering of the lemma's *actionem*.
- 0179B lemma *collocatae* [sunt] *et veluti in, vestibulis*: Floss's square-bracketed supplement *[sunt]* is in
  his text (VL ⁶: *sunt* om. AB, extat in versione) and is carried "[are]". The comma after *in* is in the twin, and
  the archive plate (n126) shows a low mark after *in* consistent with it (Princeton's 575-px render does not
  settle a point); carried (Pattern 8): "as it were in, its vestibules ordered".
- 0179B *substantificam* "substance-making"; *superexcellentes* "superexcelling"; *supereminent* "are supereminent over".
- **0179D *vanisque imaginationibus*:** both copies print *vanisque*; our twin has *vanique*. The plate construes
  (*falsis … vanisque imaginationibus*, "the false and vain imaginations"), the twin does not. English follows
  the plate; TEI patch filed. The archive copy's *viveus* two lines below is worn type on that copy only
  (Princeton prints *vivens*, = twin): no patch, nothing in the English.
- 0179C–0180B *superfirmato templo … supercollocatas* "superplaced above every superfirmed temple". Eriugena's
  gloss (0180B) has the superlative *deiformosissimis virtutibus* where the lemma has *deiformibus*: plate and
  Princeton both print *deiformosissimis*; rendered "the most deiform-beautiful powers" (a *deiformis* +
  *formosus* compound, his, not a misprint).
- 0179D–0180A *Neque sicut nos, materialibus phantasiis … recipimur, ipsae recipiuntur*: "Nor, as we are
  received by material phantasies …, are they received": the lemma's *materialibus receptas phantasiis* taken
  as he takes it, literally.
- 0180B *flecti enim non potest*: no expressed subject; rendered "for it cannot be bent", as printed.
- 0180C *motus stabilis et status mobilis* "a stable motion and a mobile state" (again 0191A).
- 0181A *omne quod a superiori se creatura non movetur … a nullo moveri non immerito dicitur*: both negations
  carried ("not moved by a creature higher than itself", "not undeservedly said to be moved by none").
- 0181A–B αὐτοκινητοί / αὐτοκινητός carried in Greek (E3) with his gloss *per se moti* "moved through themselves".
- **0181C *constitutaesint*:** our twin fuses two words; plate and Princeton set *constitutae | sint* across a line
  break. Our digitisation's fusion at the break (the class CLAUDE.md warns of); TEI patch filed; English
  "are constituted".
- 0181C lemma *incasualem ut et intransmutabilem … collocationem* "unfalling as also untransmutable … placing";
  *specialitas* "speciality" (calque; ⚑ new term). Eriugena glosses *incasualem* by *quod nunquam ruit*.
- 0181C–D *Propria plane deiformis specialitas, quam omnis appetit creatura, …, omnino casu et transmutabilitate
  caret, nulli creaturae … infert*: two finite verbs with no connective (asyndeton, or a lost *et* / *quae*). Clean
  on both copies; rendered as printed, "… altogether lacks fall and transmutability, brings neglect …".
- 0182A lemma *Contemplativasque iterum sensibilium symbolorum, aut intellectualium speculationis*: Eriugena then
  offers two construals (0182A *sensibilium … aut intelligibilium … speculationis*; 0182C *contemplativas
  sensibilium symbolorum … aut contemplativas speculationis … intellectualium*). The English keeps the Latin order
  ("contemplative, of sensible symbols or of intellectual ones, of speculation") so that both construals stay open.
- ⚑ 0182B *intimos divinos intellectus perspiciant* (what the angels see IN the theophanies, "the intellectual
  symbols"): by GLOSSARY *intellectus* test (2) this is the sense a symbol carries, so "the inmost divine
  understandings", although the phrase *divini intellectus* is otherwise listed under test (1). Likewise 0178D
  *divinorum intellectuum scientia* and 0183A *divinos deseruit intellectus* ("understandings"). 0179A
  *excelsissimos (divinos) intellectus* (the orders) = "intellects". Coordinator to confirm.
- 0182D *Elisaeus Naaman Syrum se in Jordane lavantem spirituali oculo vidit*: name as printed; an allusion to
  2 Kgs 5, not a quotation: no `[var:]`.
- 0183A: a second raised mark stands after *lucentis* at the line-end of the lemma (*et ² superessentialis et ter
  lucentis ·*), on BOTH copies. Floss's notes on the page run 1–29 with every key placed elsewhere; no note answers
  this mark. Not placed, not guessed (it may be a displaced key ² or a printer's mark).
- 0183A–B lemma *formificae et principalis pulchritudinis et superessentialis et ter lucentis contemplationis*:
  rendered in the Latin order; Eriugena's own gloss refers *superessentialis* and *ter lucens* both to the
  contemplation and to the hierarchy (0183B), and the English does not decide between them.
- 0183B *triluce* (italic, his rendering) and *triluca* carried as Latin coinages, italic.
- 0183C *in Verbo, per quod omnia* "in the Word, through which are all things" (neuter relative as printed).
  *in dono* "in the gift", lower case as printed.
- 0183C κάλλους (*formae* / *pulchritudinis*) carried; Floss's VL ¹² (*Emend., AB καλλου, C καλλοι*) is vl.
- 0184A *Non siquidem adhuc veluti parvuli … in nobis formamur, sed ut vere … approximantes … sunt*: the printed
  *Non* governs the comparison, not *formamur*; rendered "For it is not as we, still like little children, are
  formed … ; but as truly … they are …", keeping the negative.
- 0184A *qua nunc in fide deificamur, et in specie deificabimur*: *species* (1), "in sight" (GLOSSARY).
- 0184B *subjectissime* "most subjectly"; *praeoperatrix virtus* "pre-operating power" (as C 0176C).
- 0184C–0185A ἐπιστήμην, ἀναλυτική, διαιρετική, ἀναλυτικῇ carried in Greek (E3); *diaeretica vis* "diaeretic force".
  *reductiva seu reditiva* "reductive or returning".
- 0185A *Creatoris sui gratia praeventa* "anticipated … by the grace of its Creator" (prevenient grace).
- 0185C–0186A Eriugena's notes on his own version (ἀῤῥεπές, εὐπρέπεια, θεμιτόν, μυοῦμαι / μυοῦνται, τελεταρχὶα)
  rendered as his; the Greek carried as the twin prints it (accents not adjudicated at the plate).
- 0185C VL ¹¹ (vl-prose, `[nt:]`): AB *ἀρεπης* with π set above, C *panarepes*, and Floss's *in textu graeco legis
  παναῤῥεπής*. 0185D VL ¹⁷ (vl-prose, `[nt:]`): *forte leg. dici*; the `[nt:]` stands where the key does, after
  "can be translated", i.e. before the word Floss's codices garble (*transferri*: ABC *fieri*).
- **0186A *nuic loco*:** our twin's non-word; plate and Princeton print *huic loco*. TEI patch filed; English "this place".
- Expected verify mismatch: `note markers — Latin 0, English 2` (the two vl-prose twins) until merge.

## 0016 (cols 0186B–0190B)

- Leaves n129 (rest of col 186), n130, and n131 down to 0190B. Collation: CHECKED ZERO word divergences in
  cols 187–190B on both copies.
- **0187B–C `[var:]` Is 63:1:** *Ego … disputo justitiam et judicium Salutaris* (Dionysius' text in Eriugena's version)
  against Vulg. *Ego qui loquor justitiam, et propugnator sum ad salvandum*.
- **0188A `[var:]` Is 63:2, fired twice:** *quare tui rubra vestimenta?* and then *quare tui coccinea vestimenta?*
  against Vulg. *Quare ergo rubrum est indumentum tuum*. There is one marker for each quotation.
- 0187C Ps 100:1 *Misericordiam et judicium cantabo tibi, Domine* matches the Vulgate, so no marker.
- ⚑ **0188A `[cj:]` *ipse* → *ipsae* (human check welcome).** *Miror … quia ipse, dum … supereminent …,
  quaestiones reverenter appetunt*. The plate prints *ipse* on both copies, and no VL answers it. With *ipse*
  the English would say that Jesus "seeks questions reverently as mediately". The lemma, and the verbs
  *supereminent* and *appetunt*, have the first essences as subject. Under Pattern 18 the faithful English asserts
  something false, so I wrote `[cj: *ipse*; read *ipsae*, "they themselves"]`. *quia* is rendered "that"
  (complement of *Miror*).
- ⚑ **0188D `[cj:]` *Non* → *Nonne* (human check welcome).** In the lemma *Non ergo prima … ierarchia … purgatur,
  et illuminatur, et perficitur*, the printed *Non* makes the English deny exactly what the whole of §3 asserts.
  Eriugena's own *Ordo verborum* opens *Nonne*, and Floss's VL ²⁹ records *B\* corr. Nonne*. A negation, so it
  is within the Pattern 18 bar. The commentary's "Is not … ?" follows his *Nonne*.
- 0188D VL ³¹ (vl-prose, `[nt:]`): *extenditur om. AB, addidi ex vers. et text. graec.*
- 0189A VL ² (vl-prose, `[nt:]`): ABC *quod*, where B\* put points under *quod* and wrote *et* in the margin. 0189B VL ⁷ (vl-prose,
  `[nt:]`): *et om. AB, add. ex vers. et text. graec.*
- ⚑ **0190A `[cj:]` *Discis* → *Discit* (human check welcome).** Both copies print *Discis quippe semper ab ipsa Deitate
  divina mysteria, quae eam latent*, and the next words (*eam latent*) show the subject is the first hierarchy.
  A second-person "thou learnest" asserts something of the reader that the passage does not say. A verb
  substitution, which is the ✅ class "Oro for Pro". It is the weakest of the three. If the human reader prefers
  to read *Discis* as an apostrophe, delete the marker.
- 0186C *rex gloriae* / *Dominus virtutum*: an allusion to Ps 23:10, no marker. 0186D–0187A *in domo Patris mei
  mansiones multae* is an allusion (Jn 14:2), no marker.
- 0189A ἀπλέτου, 0189C οὐκ ἀπεικότως, 0188A εὐλαβῶς / Εὐλαβεία are carried in Greek (E3).
- 0189A *pontificata* "pontificated" (Eriugena calls the rendering *inusitatius* himself). *theletarchia*
  "theletarchy" ⚑.
- Expected verify mismatch: `note markers — Latin 0, English 3`.

## 0017 (cols 0190C–0194B)

- Leaves n131 (from 0190B §4), n132, and n133 to 0194B. Collation: CHECKED ZERO word divergences.
- **0190D `[var:]` 1 Cor 2:10:** *spiritus enim scrutatur etiam profunda Dei*, where the Vulgate has *omnia*.
- **0192A `[var:]` Ez 3:12:** *ex loco suo*, Vulg. *de loco suo*.
- **0192A `[var:]` Is 6:3:** *Dominus Deus Sabaoth, plena est omnis terra gloriae ejus*, Vulg. *Deus exercituum …
  gloria ejus*.
- 0190C VL ¹⁸ (vl-prose, `[nt:]`): Floss's sentence on B's correcting habit (*circumitu* / *circuitu*).
- 0192A VL ¹⁶ (vl-prose, `[nt:]`): the omitted lemma words *in quibus mirabiliter — eminentia*, which B's margin
  wrongly marks for insertion here. VL ¹⁷ (vl-prose, `[nt:]`): *in Graeco Θεός deest*.
- 0193A VL ¹ and 0193B VL ⁶ (vl-prose, `[nt:]`): *add. ex vers. et text. graec.*
- 0191C VL ⁸: *Conj., AB et*, so the printed *est justum* is Floss's conjecture. It is rendered as printed ("as is just").
- 0193A–B *theodochis*, "theodoch" ⚑, kept as a loanword because Eriugena glosses it himself (θεοῦ δοχός,
  *Dei receptor*). 0193B–C *monas* / *enas* are italic as words where he discusses the words. Where they are
  predicated ("is a monad … a henad") they are rendered "monad" / "henad" ⚑.
- 0193D *intendit bonitatem suam* is printed (plate = twin), against the lemma's *extendens*. It is rendered "directs".
- 0194A *διειμι* is carried as printed (unaccented, as on the plate).
- 0194B *Finit capitulum septimum. Incipit octavum.* is italic as printed: "Here ends … Here begins …".
- Expected verify mismatch: `note markers — Latin 0, English 5`.

## 0018 (cols 0194C–0198A)

- Leaves n133 (from the chapter VIII head), n134, and n135 to 0198A. **Seam with stint E at n135:** only col 197 and 198A
  (keys 1–24) are taken. **Keys 25 onward (198B on, the §2 lemma *auditum* …) are left to stint E.**
- **Floss NOTA (a)** at the chapter VIII head (0194B), on the red-letter titles of A and B and B\*'s foot-of-leaf
  title. It is an fn row, with the English `[nt:]` in the head line (precedent 0174A, stint C).
- **0196B *reliquentem* → *relinquentem*:** our twin has lost a letter, and both copies print *relinquentem*. TEI patch filed;
  the English renders "not abandoning".
- ⚑ **0195A *Non assimilat … ullo modo,* hoc est, *se tingit vel colorat illarum altitudo, unam esse tyrannicarum
  dissimilitudinum*: `[cj:]` DECLINED, human check welcome.** Read alone, the gloss affirms what the lemma
  denies. Both copies print it so, and no VL answers it. I read it as a gloss of the VERB *assimilat* ("assimilate,
  that is, tinge or colour itself …"), with the lemma's *Non* governing it, which is the ordinary shape of
  Eriugena's *hoc est*. No word has gone wrong. It is not a lost negation, so it is under the Pattern 18 bar and
  the English stays literal. A reader who takes *non se tingit* as Eriugena's sense would put `[cj: *se tingit*;
  read *non se tingit*, "does not tinge itself"]` after "colours itself".
- 0194C VL ²⁰ (vl-prose, `[nt:]`): Floss compares the version (*cognominatio Dei imitatorias earum significat
  deiformes proprietates*) with the Greek.
- 0195A VL ⁶ (vl-prose, `[nt:]`): *ut legas irrepressibilem*. 0196C VL ³⁹ (vl-prose, `[nt:]`): B\* sets points under
  *quae* and writes *per* above. 0197A VL ² (vl-prose, `[nt:]`): the codices write δυναμοειδῆ so that it reads as
  δυναμοσίαν.
- 0195A VL ⁵ (*B minuti. B\* supra adscr. -ve*): the added syllable is faint on both copies (*-ve*, perhaps *-re*).
- 0195B–C κυρία (a Greek word) and *kyrian* (Eriugena's Latin accusative) are kept: *kyria* italic. Also *kyriarchia* "kyriarchy",
  *exusiarchia* "exusiarchy" ⚑, ἐξουσιοποιός / ἐξουσιαρχία carried in Greek.
- 0195D ὊΝ (capitals as printed in the lemma), and ὂν / ὄν / ὦν, carried.
- 0196A δόκομαι carried as printed (the verb is δοκέω; Eriugena's form). *videntium* "of the seeming" / *visorum* "of the seen".
- 0196B–0197A, the Virtues passage: *virtus* is "virtue" throughout, because Eriugena's argument turns on *Virtutes* /
  *virtus* / *virtuti similem* / *virtutis datricem* / *virtutiformem*. *potentificam* is "power-making" ⚑. Under
  "Powers", *potestas* is "power" and *potestativa virtus* is "potestative power".
- 0197C *quae … in ficta similitudine … praecipitatur*: *in ficta* as printed, where Floss's VL ¹⁴ has AB *inficta*.
- Expected verify mismatch: `note markers — Latin 0, English 5`.

## Chunks found clean

No chunk is wholly clean of divergence. The CLEAN COLUMNS (collation zero on both copies, at every word) are
178, 180, 182–185, 187–195, 197 and 198A. The divergences are 0179D, 0181C, 0186A and 0196B, all
filed as TEI patches.

## TERMS (stint D choices; ⚑ = may clash with a peer stint)

| Latin | English | note |
|---|---|---|
| aestimare / existimare / arbitrari / judicare / ducere | esteem / deem / reckon / judge / hold | |
| a superioribus subauditur | from the preceding it is to be understood: | |
| thearchia / kyriarchia / exusiarchia / theletarchia | thearchy / kyriarchy / exusiarchy / theletarchy | ⚑ |
| collocatio | placing | |
| incasualis / intransmutabilis | unfalling / untransmutable | |
| specialitas | speciality | ⚑ |
| supercollocare / superfirmatus | superplace / superfirmed | ⚑ |
| substantificus / deificus | substance-making / deific | ⚑ |
| negotiatio | business | ⚑ |
| formositas / decor | shapeliness / comeliness | ⚑ |
| deiformosissimus | most deiform-beautiful | ⚑ |
| theodochus | theodoch | ⚑ |
| ornatus | adornment | |
| praeventa | anticipated | |
| triluce / triluca | italic Latin | |
| similitudo / dissimilitudo | likeness / dissimilitude | GLOSSARY "likeness"; stint C's TERMS has "similitude" ⚑ |
| monas / enas | *monas* / *enas* (words); monad / henad (predicated) | ⚑ |
| potentificus | power-making | ⚑ |
| potestativus | potestative | |
| virtutiformis | virtutiform | |
| pontificata | pontificated | |
| εὐλάβεια | Greek kept; "timidity or bashfulness with love" (his gloss) | |
| fusio | outpouring | |
| unificus | unific | |
| anagoge | anagoge | |
