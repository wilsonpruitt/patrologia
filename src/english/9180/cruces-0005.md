# Cruces — 9180, stint B: chunks 0005–0009 (cols 0142B–0159D)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint B, 2026-12-08.
This range is governed by `translation-style.md` (Pattern 7, E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` and
`data/briefs/E3-STINT-BRIEF.md`. The lemmata are rendered as Eriugena's Latin version prints them, italic as
printed, and never conformed to the Greek; there is no `[gr:]`. Where Eriugena himself cites Greek, it is carried in Greek script (E3).

**Plate.** Every column of the range was read at the archive plate, on leaves n107–n116. The corners were read on every
leaf, and `leaf = (odd column + 73)/2` held throughout. The second witness, Google Books Princeton `YkVOAAAAYAAJ`,
was consulted on every leaf (PA141–PA159). Reads are in `data/briefs/9180-PLATE-READS-0005.json`; the Floss rows (259)
are in `data/briefs/9180-PLATE-NOTES-0005.tsv`; the TEI divergences are in `data/briefs/9180-PENDING-TEI-PATCHES-0005.md`.

**Seams.** n107 (141/142) is shared with stint A, and this stint took VL keys 26–33 only. Key 26 is printed in band
142A, but its lemma (*deificat*) lies inside chunk 0005. Keys 1–25 and NOTA (a) are left to stint A. n116 (159/160) is shared
with stint C. This stint took col 159 only, keys 1–23; keys 24–31 (col 160) are left to stint C.

## Standing decisions for this range

- **Floss's VL layer** (A Vat., B Mon. with the later hand B∗, C Brug.): bare readings, omissions, corrections,
  collation formulae (*Sic C*, *Sic vers. et text. graec.*, *Ex vers.*, *Conj.*, *Emend.*) are `vl`, Latin-only,
  nothing in the English.
- ⚑ **`vl-prose`, flagged for the coordinator.** Two classes get an English `[nt:]` twin at the key:
  (1) notes in which Floss's own verb is spelled out (*addidi ex conj.*, *supplevi ex vers.*, *supple aiunt*,
  a sentence describing the corrector's erasures or marks); (2) **the corrector's marginal sentences or questions**
  (*B∗ marg. adscr. Notat hic distinctionem triplicis visionis*; *utrum angeli habeant corpora*). Class (2)
  was first ruled `vl` here and then **flipped to agree with stint C's ruling** (`cruces-0010.md`), so that the work
  reads one way. Word-level glosses (*i. e. thearchiae*, *i. e. ymnologia*) stay `vl`. That gives 20 twins:
  0005 ×1, 0006 ×9, 0007 ×7, 0008 ×0, 0009 ×3. Verify reports the note-marker counts as Latin 0 against English
  1/9/7/0/3. That is expected: there is one `[nt:]` per vl-prose row.
- **Starred sigla** are written B∗ (U+2217) throughout the TSV and the twins, because a literal `*` would be paired by the
  builder's italic regex. Uncertain letters are flagged in parentheses, e.g. *(u? a?)*, never brackets.
- **Floss's bracketed supplements** (*[quas]* 0143A, *[arbitrentur]* 0147B, *[videri]* 0156A, *[dicere]* 0159B)
  are carried as brackets around the English word: "[which]", "[think]", "[seen]", "[says]". At 0149B Floss
  supplies *est* without brackets (VL ⁹), so there is no bracket in the English either.
- *Ac si diceret* is rendered "As if he said:", *Veluti / Velut diceret* "As though he said:", and *Ac si aperte diceret*
  "As if he said openly:". None of them takes quotation marks.
- *velut expressius transfertur / transferri potest* is rendered "as it is (can be) translated more expressly". These are Eriugena's
  notes on his own version and are rendered as his.
- The rhetorical questions at 0149A (*Quae enim major injuria est …*) and 0155C (*quid mirum, si …*) are printed with a
  full point in the Latin and take a question mark in the English. The verify warnings on 0007 and 0009 (question marks EN
  against LA) come from these two and from the *(u? a?)* letter flags inside the 0150C twin.

## 0005 (cols 0142B–0143A)

- **0142C *evangelicas parabolas, omnesque*.** Both copies print a comma; the twin has a full point. The TEI patch is filed and
  the English follows the plate.
- 0142B θέωσις and τελεταρχία are carried in Greek with Eriugena's glosses (*deificatio*, *exordium*).
- 0142C *virtutes, quas Dominus in carne peregit* is rendered "the powers which the Lord performed", keeping *virtus*
  as "power" (the mighty works). The earlier *manifestat virtutes* means the heavenly powers.
- 0142B *Nullus … ordo, cujus ratio non praecedat in ipsa, et ab ipsa non procedat …, vel in ipsam non revocetur*:
  all three negatives are kept (Pattern 7a).
- **Clean** apart from the 0142C point.

## 0006 (cols 0143B–0146C)

- **0143C *suasque speciales definitiones ab laudatoribus*.** The clause has no verb on the plate or in the twin. It is rendered as
  printed: "and their own special definitions from the praisers". Floss's VL ¹¹ at the following lemma records
  his conjecture *veniamus* against the codices' *humanus*; that is `vl` with no English.
- 0144A *subaudis a superioribus: oportet* is rendered "understand from above: it is needful".
- 0144C lemma *ad boum pecudalitatem* is rendered "to the cattle-nature of oxen".
- 0145A the six wings, *una quidem in duas … altera in duas … tertia in duas*, are rendered "the first pair … the second
  pair … the third pair". The Latin *in duas* ("into two") is carried by "pair".
- 0145C Ἀρχιστρατηγός / ἀρχῶν τοῦ στρατοῦ ἡγεμών are carried in Greek. *archistrategos* in the lemma is rendered
  "archistrategi", since Eriugena goes on to etymologise it.
- **0146A lemma *valde artificialiter*.** Floss's VL ²¹ notes that the Greek has ἀτεχνῶς ("artlessly") against
  Eriugena's "very artfully". The English renders his Latin, so this is a crux only, with no `[gr:]`.
- 0146B *poetria* is rendered "a kind of poetry"; *grandaevitas* "ripe old age"; *relevans* "relieving", with Eriugena's own gloss
  *consulens* "taking counsel for".
- **Clean**: there is no word divergence between plate and twin in 0143A–0146C.

## 0007 (cols 0146D–0151C)

- **0147A *sacras descriptiones. Postquam*.** Both copies print no stop after the lemma. The twin's full point
  construes, so the English follows it (E11) and no patch is filed toward the printing.
- 0147B *nec sic in spiritibus eorum apparere debere* is an accusative and infinitive with no governing verb. Floss's VL ⁵
  says "supply *aiunt*". The English renders it "nor ought they so to appear", and the `[nt:]` twin carries his instruction.
- 0147B *non sanctos … intellectus accipiendos, verum etiam …* is rendered "not holy intellects are to be understood, but also
  …". The negation is kept as printed, although the sense is "not only".
- 0147C *multos in uno conformans* is rendered "conforming many in one" (speaking of the many as one objector).
- **0148A *Et si ille, inquit, qui … existimat, theologos … debuisse … formare*.** The period has no main verb. It is rendered
  as printed, with the accusative and infinitive introduced by a colon ("And if he … : that the theologians … ought to have formed
  them …").
- **0148B *divinis videlicet scriptis ad nostrum animum erudiendum mundare*.** The plate prints *mundare* ("to
  cleanse") on both copies, and *mandare* ("to commit") would read more easily. A single letter is not grounds for `[sic:]` (E12), so
  the word is rendered literally, "to cleanse", and left for a human.
- 0148C *quomodo et supereminentibus essentiis* is rendered "as also supereminent essences", which follows Eriugena's own gloss
  (*eo scilicet modo, quo supereminentium essentiarum imagines fieri oportet*).
- 0148C lemma *Hoc quidem et nostrum sublimius futurum esset* is rendered "This indeed would also have been more sublime for ours". The
  lemma is elliptical, and Eriugena's gloss supplies *animum*.
- 0149C ὑμνολογίας / ὕμνων λογία are carried in Greek. *laudum oratione* is rendered "oration of praises", which is Eriugena's
  translation of the word, as he says.
- **0149D comma after *deformes*.** The archive copy may set one and Princeton does not settle it. It does not affect the English,
  so this is a crux only.
- 0150B *prophetizas*: Floss's VL ²¹ reports ABC *propheticas*. The English renders Floss's text ("prophesy").
- 0150C *grano sinapeos* is rendered "a grain of mustard" (Mt 13:31 by allusion, not quoted, so there is no `[var:]`).
- 0151A *cogitationibusque gravatarum* is rendered "and … thought-burdened". *gravatarum* is Floss's conjecture (VL ⁷,
  twinned). Both the conjecture and *cogitationibus* (B∗ corr. *cognitionibus*) are rendered as printed.
- 0151B *gnostica summae contemplationis virtute* is rendered "by the gnostic power of the highest contemplation".
- 0151B VL ¹⁰ twin: B∗'s margin names "this gloss of J° Scotus and J° Sarracenus". The abbreviation J° is kept as printed.
- **Clean**: apart from the 0147A stop, there is no word divergence in 0146D–0151C.

## 0008 (cols 0151D–0154A)

- **0152A Sap 1:4 `[var:]` fired.** The page reads *in malivolam animam non intrat sapientia* (present tense), and the Clementine reads
  *in malevolam animam non introibit sapientia* (future). It is rendered "wisdom does not enter …".
- **0152A 1 Cor 13:12 `[var:]` fired.** The page reads *nunc videmus per speculum et aenigmate, tunc autem videbimus facie ad
  faciem*, and the Clementine reads *Videmus nunc per speculum in aenigmate: tunc autem facie ad faciem*. The page has *et* for *in* and
  adds *videbimus*. Floss's VL ¹⁹ reports C *in aenigmate*. It is rendered "through a mirror and an enigma".
- 0153A Is 6:1 (*Vidi Dominum sedentem super solium*) and Apc 12:1 (*Mulier amicta sole, et luna sub pedibus ejus*)
  agree with the Clementine and are truncated quotations, so there is no `[var:]`. *Iratus est Dominus* is verbatim in several places
  (Zach 1:2, 3 Rg 11:9). *exarsit furor ejus* is a stock phrase (*ut saepissime legitur*) with no single source verse in the
  Clementine, so there is no `[var:]`.
- 0151C lemma *Est enim non omnis sacer, neque omnium … scientia* (1 Cor 8:7 behind the Dionysius) is rendered as
  Eriugena's Latin, "For not every one is sacred, nor … is knowledge of all". It is a lemma, so there is no `[var:]`.
- **0152B lemma *dehonestari dicens referri sit turpes formationes deiformibus et sanctissimis dispositionibus*.**
  It is garbled as printed: *referri sit* does not construe. It is rendered by the sense of Eriugena's own paraphrase two lines on
  (*dehonestari dicit deiformes et sanctissimos angelorum ordines, si eis turpes … formationes … referantur*): "saying that
  the deiform and most holy dispositions are dishonoured when foul formations are referred to them". Flagged for a human.
- 0152C *quasi consequens* is Floss's text "ex textu versionis" (VL ³⁰). It is rendered "as it were consequent".
- 0153B lemma θεαρχίας is carried in Greek and later rendered by Eriugena's gloss (*summae Deitatis*). *thearchica* (0153D) is
  rendered "thearchic".
- 0153D lemma *deficientibus et sic thearchica ad veritatem similitudine* is rendered "and failing even so in thearchic likeness
  to the truth". This follows his gloss (*deficiunt tamen … divina similitudine … dum veritas consulitur*).
- 0154A *caracterizante* is rendered "characterizing", with his gloss "figuring or forming".
- 0153C a possible faint comma after *laudatur* (archive copy only) does not affect the English and is not filed.
- **Clean**: there is no word divergence in 0151D–0154A.

## 0009 (cols 0154B–0159D)

- 0154C *invia, et investigabilis* is rendered "impassable, and unsearchable": *investigabilis* in the negative series means
  "not to be tracked out" (as Rom 11:33 *investigabiles viae*).
- 0155B *depulsiones* / *intentiones* are rendered "depulsions" / "intentions", and kept apart from Eriugena's glosses *negationes* /
  *affirmationes* ("negations" / "affirmations") and the Greek ἀποφάσεις / καταφάσεις (carried in Greek).
- 0155B *non autem intentiones … compactae et convenientes sunt* is rendered "and not the intentions … are compact and
  fitting". The negation stays where the Latin puts it, and the full stop before *Vere enim* is kept, so the protasis
  (*Si … verae sunt …*) finds its apodosis only at *Profecto … aptior est*. Rendered as printed.
- **0157B *decora indulos vestimenta*.** The twin has *indulos*. The plate (n115) and Princeton PA157 print *indutos*. The TEI patch is filed and the
  English renders it "clothed in comely garments".
- 0156C lemma *Et nunc itaque non turpes, velut expresse transfertur postremae*: Eriugena offers *postremae*
  ("last") as the more literal rendering of the word he printed as *turpes*. It is rendered "not foul, as 'last' is expressly
  translated", which keeps his note.
- 0157C *intelligibiles naturaliter substitutiones* is rendered "the naturally intelligible substitutions"; *substitutio* is his word.
- 0158C προσύλον ἡμῶν and 0158D ἀνωφερὲς τῆς ψυχῆς are carried in Greek (E3). *sursum versus animam* is rendered "the
  upward-turned soul" in both the lemma and his comment on his own translation.
- 0158C lemma *tanquam neque justo neque vero probante esse, neque valde materialibus* is rendered "as though neither the just
  nor the true approved it to be so, nor the very material things". This follows his gloss at 0159A–B.
- **0159B *neque valde res ipsae materiales fiunt incircumscriptibilium spirituum, similes sibi esse supercaelestes
  essentias approbant*.** The two finite verbs have no connective, and *similes* is Floss's conjecture (VL ¹⁰; ABC *similia*).
  It is rendered as printed without supplying a "nor": "nor very much do the material things themselves of the uncircumscribable spirits
  become, approve that …". Flagged for a human.
- 0159A Rom 7:25 *mente servio legi Dei, carne autem legi peccati* agrees with the Clementine (*Igitur ego ipse*
  dropped by the quotation), so there is no `[var:]`.
- 0159A *subpungens seu substimulans* is rendered "pricking from beneath, or goading from beneath".
- 0159C *ut Abraham et Tobiae* is rendered "as to Abraham and Tobias" (the angels of Gn 18 and Tb 5, by allusion).
- **Clean** apart from the 0157B word.

## TERMS

| Latin | English as used |
|---|---|
| *ierarchia* | hierarchy |
| *theophania* | theophany (not in this range) |
| *symbolum* | symbol |
| *superessentialis* / *superessentialitas* | superessential / superessentiality |
| *anagogicus* | anagogic |
| *theologia* | theology |
| *theologi* | theologians |
| *formatio* / *reformatio* | formation / re-formation |
| *reformare* | re-form |
| *descriptio* | description |
| *figmentum* | figment |
| *figuratio* | figuration |
| *imaginatio* | imagination |
| *compositio* | composition |
| *deiformis* | deiform |
| *intellectus* | intellect (pl. the heavenly intellects); "understanding" only for *intellectus aperitur* (0145C) |
| *animus* | mind (*animi caelestes / divini* "heavenly / divine minds") |
| *anima* | soul |
| *virtus* | power (heavenly powers; the Lord's mighty works, 0142C); virtue (of mustard, 0150C) |
| *essentia* / *substantia* / *subsistentia* | essence / substance / subsistence |
| θεαρχία, *thearchicus* | θεαρχία in Greek; thearchic |
| *Deitas* / *Divinitas* | Deity / Divinity |
| *depulsio* / *intentio* | depulsion / intention |
| *negatio* / *affirmatio* | negation / affirmation |
| *eloquia* | oracles |
| *dissimilis similitudo* | dissimilar similitude |
| *speculatio* | speculation |
| *contemplatio* | contemplation |
| *contuitus* | gaze |
| *phantasia* / *phantasma* / *phantastice* | phantasy / phantasm / phantastically |
| *absolutus* | absolute (bare predicate); "loosed" with ablative of separation (0145A) |
| *passibilis* / *passibiliter* | passible / passibly |
| *reductio* | reduction |
| *manuductio* | manuduction |
| *proportio* / *analogia* | proportion / analogy |
| *gnosticus* | gnostic |
| *supermundanus* / *supermundalis* | supermundane |
| *supercaelestis* | supercelestial |
| *archistrategus* | archistrategus (pl. archistrategi) |
| *poetria* | poetry |
| *substitutio* | substitution |
| *aenigma* | enigma |
| *figura* / *forma* / *species* / *effigies* | figure / form / species / effigy |

> **Superseded (2026-12-08):** this TERMS table and the VL/vl-prose call above are harmonised in `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds D–G. The changes made to this range are listed in that folder's `RUN.md` § Harmonisation.
