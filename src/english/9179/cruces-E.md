# Cruces — 9179, stint E: chunks 0020–0025 (cols 0405B–0423A)

*De divina praedestinatione* (work 4155), Eriugena queue E7, stint E (Opus), 2026-12-09. End of Cap. XII (§ VI,
Augustine to Prosper and Hilary, *De correptione et gratia* 7 and 9), Cap. XIII, Cap. XIV (the Augustine florilegium),
Cap. XV (the tropes: ὑπαλλαγή, καταντίφρασις, enthymeme; sin and punishment as nothing), Cap. XVI §§ I–V (no nature
punishes a nature; Augustine *De vera religione* 11, 12, 20). Governed by `translation-style.md` (Patterns 7/7a, 8,
14, 17; E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`, `data/briefs/E7-STINT-BRIEF.md` and
`translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R1 (binding). Brennan's translation was not consulted, nor any
other. Augustine's quotations are rendered as Eriugena quotes them, from the printed Latin.

**Plate.** Every column of the range was read at the archive plate, leaves n239–n248 (corners read on every leaf;
`leaf = (odd column + 73)/2` held throughout), with Google Princeton `YkVOAAAAYAAJ` PA405–PA423 as second witness on
every leaf, for every line end and column the archive clips (n242, n244 and n246 lose up to a third of the right
column on the archive) and for every foot. Foot OCR (tesseract `lat`) diffed against each transcription. Reads:
`data/briefs/9179-PLATE-READS-E.json`. Floss rows: `data/briefs/9179-PLATE-NOTES-E.tsv` (149: 76 `vl`, 14 `vl-prose`,
59 `fn`); a scratch-tree dry run of the injector placed 148/149, the one skip being n239 VL 1 (unplaced, below). TEI
divergences: `data/briefs/9179-PENDING-TEI-PATCHES-E.md` (3 filed, 5 recorded as not filed).

**Expected verifier result until the merge** ("note markers — Latin 0, English k"): 0020 k=12, 0021 k=6, 0022 k=11,
0023 k=8, 0024 k=21, 0025 k=15 (73 `[nt:]` = 59 `fn` + 14 `vl-prose`). Against the scratch-injected Latin,
`verify-english` reports nothing for 0020–0025 except one warning, "0024 question marks 11 EN vs 10 LA", which is the
plate's *essentiae? Quid* at 0417A (patch filed; it clears at merge). Ratio (words, notes stripped): 0020 1.47, 0021
1.42, 0022 1.47, 0023 1.41, 0024 1.43, 0025 1.39.

**Markers fired.** `[var:]` ×1 (0418C, below). No `[sic:]`, `[cj:]` or `[d:]`.

## Standing decisions for this range

- **Floss's printed brackets** are on the plate and kept in the English: *[ergo elegit]* 0405B "[therefore he
  elected]", *[et non in eis, de quibus dictum est]* 0405C, *[ita]* 0406A "[so]", *[debemus]* 0409C "[ought]", *[ut
  vocantem sequatur]* 0410D, *[esse]* 0421C "[to have been]", *[in quantum moritur]* 0422B. Each has its VL entry.
- **The later hand's marginal sentences** (n246 VL 5–12, n247 VL 1 and 7) are `vl-prose`, each a translated `[nt:]`
  in F's wording (0026): "In the margin another hand, perhaps of the thirteenth century, has written: …" for the first
  (*Ad marg. alia man. forte sec.* XIII *scripsit*), then "The same other hand has written in the margin: …" (*Eadem
  alia man. / Ead. al. m. ad marg. adscr.*).
- **Floss's *al.* readings given as whole clauses** (n240 VL 6, n242 VL 1, n248 VL 1) are `vl-prose`, translated, with
  the siglum *al.* kept in Latin inside the `[nt:]` (the brief: undefined sigla stay Latin). *cod.* is "the codex", as
  C. ⚑ The line is mine: n242 VL 8 *al. Multa inversa* and VL 9 *al. ut faciant ea quae non conveniunt* were left
  `vl` (a word-order note, and a one-clause reading opposed to the text's own words). The coordinator may move either.
- **Floss's locators** in English book names: *de Corrept. et Grat.* *On Rebuke and Grace*; *de Dono perseverantiae*
  *On the Gift of Perseverance*; *de Praedest. sanct.* *On the Predestination of the Saints*; *de vera Relig.* *On True
  Religion*; *de Civit. Dei* *The City of God*; *de Genes.* *On Genesis*; *De peccat. meritis* *On the Merits of Sins*;
  *Hypognosticon* kept; *in psal.* (F's). *ibid.* "the same", *l. l.* "the book cited", *cap. ultimo* "the last
  chapter". Scripture as "John 6:71". Floss's missing final points (n244 d *Matth. XXVI, 50*, n247 b *Matth. XII, 35*)
  are mirrored. *PRUD.* (n247 a) is kept as printed.
- **Greek kept in Greek** (E3): ὑπαλλαγή, καταντίφρασις (0415B–C). *Parcae* and *lucus* kept in Latin with the
  verb glossed in parentheses (*parcant*, *luceat*), since the trope lives in the Latin words. ⟶ **Blind fix C F14:**
  our glosses now in square brackets: "spare [*parcant*]", "*lucus* [a grove]", "give light [*luceat*]".
- ***Gotescalcus*** "Gottschalk" (0408D).

## Cruces

1. **0410A *a praedestinatis*.** Eriugena re-quotes Augustine (*Qui praedestinatos a praedestinatis discernere non
   valemus*) without the *non* he printed at 0409D (*a non praedestinatis*). The plate has no *non* on either copy.
   Rendered as printed (7a): "who are not able to discern the predestined from the predestined". No `[cj:]`: the
   sentence construes, and the slip may be Eriugena's own.
2. **0411B *inquam*.** Inside the Augustine quotation (*« Nullum est » , inquam, « illustrius …*): printed *inquam*, "I
   say", on both copies, where the sense wants *inquit*. Rendered "I say", as printed.
3. **0413A *perfidiae [0413A] fidiae*.** Our twin doubles the syllable across the column break; the plate sets
   *per-|fidiae* once. Our artefact (patch filed). "faithlessness" once, with `[0413A]` after it.
4. **0416D–0417A, the doubled clause.** *Quid significant tenebrae, vel silentium, nisi notionem cogitantis, defectum
   essentiae? Quid significant tenebrae vel silentium, nisi notionem cogitantis …* is ON THE PLATE (both copies), and
   n245 VL 1 explains it: the words *defectum essentiae — cogitantis* are omitted by M and written in the codex's lower
   margin by the same hand, so the doubling is Floss setting both. Rendered twice, no `[d:]`, the VL 1 `[nt:]` at the
   second *cogitantis*. The doubled words look lighter-set on both copies. The plate's "?" after the first *essentiae*
   (absent in the TEI) is in the English and patched.
5. **0416D *defectum essentiae?*** (letter-sweep `?` row): Princeton a point with a faint speck, archive clipped. TEI
   "?" kept.
6. **0413B *electorum*** has no full point on the plate (paragraph end, both copies). The English ends the sentence.
7. **0417B *miseraque esse.*** Archive no point, Princeton faint. TEI kept.
8. **0419A *Juste igitur punita misera*.** Elliptical; n246 VL 3 records M.'s *sit*. Rendered "Justly therefore,
   punished, it is wretched" (the subject is the will of the preceding sentence).
9. **0421B *sensibil  a bono*.** Both copies drop the *e* and the comma (blank sorts). The TEI's *sensibile,* construes
   and stands (E11); no `[sic:]` (E12).
10. **0422A *eum ipsum factum jure vituperetur*.** Printed *eum* on both copies; Augustine's sentence wants *cum*.
    Rendered "though that very deed would rightly be blamed" (the *cum* sense; *eum* gives no construction). No
    `[cj:]`: the sense is not reversed.
11. **0418C `[var:]`.** *Hoc est initium figmenti Domini, quod fecit, ut illudatur ab angelis ejus*, which Floss's
    NOTA e locates at *Psalm CIII, 26*. The Clementine there reads *draco iste quem formasti ad illudendum ei*: a
    different sentence, so the `[var:]` gives the Vulgate. (The Clementine's Job 40:14 does not carry the quoted words
    either.) The locator is Floss's and stays as printed. ⟶ **WITHDRAWN (blind fix C F10, coordinator ruling 5):**
    the words are the Old Latin of Job 40:14 (LXX 40:19; Greek not quoted, unchecked against an edition), as Augustine quotes it in *De Gen. ad litt.* XI; not Ps 103:26. A `[var:]` against a verse
    the text does not quote is withdrawn; `[nt: Psalm 103:26.]` stays as Floss prints it.
12. **0407B *sicut nunquam reprobus non fuit*.** The double negative is printed (Floss's correction, n240 VL 2, against
    the codex's *nunquam non reprobus non fuit* and M.'s *nunquam non reprobus fuit*). Rendered "as he never was not
    reprobate", both negations kept.
13. **0409D *quia ipse praescivit*.** Printed *quia* (n241 VL 4: M. *quos*). Rendered "because he himself foreknew and
    predestined them", the "them" supplied for the object *quia* leaves without.
14. **0410A *si verum est. omnis*.** The point is on the plate (both copies). Kept: "if it is true. every unjust man …".
15. **0407A *Sicut autem nullus ambigit, e contrario vocari filios praeter eos …; ita e contrario vocari electos, nisi
    quia …*.** Hard sentence. Rendered "as no one doubts that sons are so called from the contrary besides those to whom
    the paternal inheritance is destined, so too that men are called elect from the contrary, save inasmuch as they are
    set apart …". *nisi quia* is the knot.
16. **0420A n246 VL 8** *motum mentis voluntarium dicit ad Deo non ....cari*: Floss's four leader dots mark letters he
    could not read in the margin. Only the readable head is translated; the rest stays Latin, "so printed, the rest
    illegible". Not guessed. ⟶ **Blind fix C F16a (ruling 4):** the parenthesis "(so printed, the rest illegible)" is
    ours and has left the `[nt:]`; the note now ends *ad Deo non ....cari.* with Floss's four dots. The record is here.
17. **n246 NOTA d *[p?]unitam*.** The first letters are broken on both copies (archive *vuuitam*). The English has
    "punished", which the sense requires; the TSV records the breakage and does not guess the type.
18. **n246 NOTA b, printed twice** (0419A after *fecit*, 0419B after *fuit*, both copies): one note, two keys, two TSV
    rows, two `[nt:]`.
19. **n245 NOTA b, on the Cap. XVI head.** Floss quotes the head as *Nihil aliud esse poenas peccatorum nisi poenas
    eorum*, where the head reads *nisi peccata eorum*. Translated as he prints it ("their punishments").
20. **n248 NOTA a** is printed after the closing guillemet (*peccati » a.*); the anchor and the English follow the plate
    (`» [nt:] .`).
21. **n239 VL 1, unplaced.** *al. autem.* The key is not visible on either copy (a faint grave mark between *vocati,*
    and *qui etiam* on the archive, a speck over *ubi* on Princeton). Left out of the English; recorded in the TSV with
    an empty anchor. It may lie in D's lines.
22. **0418A *Sicut autem nullus extra se veritatis habet notionem, ita et ejus scientiam*.** Rendered "so too its
    knowledge", the negation carried by the *sicut … ita* frame, not added.

## Seams

- **n239 (with D).** NOTA a (*Id veritati non congruit …*, keyed at *non est (a)*, 0405A) is in D's lines and left to
  D. VL 2–14 and NOTAE b–l are in mine. VL 1's key is unseen.
- **n248 (with F).** Mine: the six lines of 0423A that close chunk 0025 (to *creare voluit.*), carrying VL 1
  (`vl-prose`), VL 2 and NOTA a. Left to F: VL 3–13, NOTAE b–d.

## Negations (7a), by script, notes stripped (Latin tokens / English)

0020 52/55, 0021 47/40, 0022 58/57, 0023 54/51, 0024 67/68, 0025 41/40. Every paragraph with a difference was checked
token by token: the differences are lexical only (*nonne* "have not I", *nondum* "not yet", *nolentem* "unwilling"
count on one side; "cannot" and "lest" (*ne*) do not count on the other). One added "no" ("So, no doubt," for
*nimirum*, 0416C) was found and removed.

## TERMS

| Latin | English | Note |
|---|---|---|
| *electus* · *eligere* · *electio* | elect · elect (verb) · election | ⚑ Scripture too: *Nonne ego vos duodecim elegi* "Have not I elected you twelve" (0405B, 0406C), because the argument turns on *electus* |
| *reprobus* · *reprobatio* | reprobate · reprobation | |
| *filiolitas* | sonship | ⚑ new (0407B, 0408A) |
| *abdicatio* · *abdicatus* | disinheritance · disinherited | ⚑ new (0407B, 0413A) |
| *aequamen justitiae* | the balance of justice | ⚑ new (0406C) |
| *a contrario* · *e contrario* | from the contrary | ⚑ GLOSSARY seed proposed "by contrast"; R1 has no row. C's 0014 has "from the contrary" for the enthymeme, and the dialectical *locus* wants it. *contrarietas* "contrariety" |
| *interitus* · *perditio* | destruction · perdition | ⚑ *interitus* new; *massa perditionis* "mass of perdition", *filius perditionis* "son of perdition", Wis 1:13 *perditione vivorum* "perdition of the living" |
| *massa damnabilis* · *massa damnata* · *massa irae* · *massa damnationis* (Prud.) | damnable mass · damned mass · mass of wrath · mass of damnation | R1 |
| *proditor* · *traditor* | betrayer · betrayer / "who handed over" | ⚑ *traditor* 0407C "who handed over" (with *interemptorem* "slew him"), 0412D "betrayer"; *tradidit* 0413A "handed over" |
| *perfidia* · *perfidus* | faithlessness · faithless | |
| *plectere* | smite | ⚑ new (0408C, 0418C) |
| *auctoritas* | authority; **authorship** at 0420B | ⚑ *nullius peccati auctoritas … ad Deum refertur* is the same sense as C's 0378A exception (responsibility for sin); "authority" elsewhere (0408C, 0416C, 0418B) |
| *auctor* | author | |
| *poena* · *supplicium* · *tormentum* · *cruciari* · *torqueri* | punishment · torment · torture · be tortured · be tortured | R1; ⚑ *torqueri* (not ruled) goes with *cruciari*. *poenalis* "penal", *punitor* "punisher" |
| *donum* · *munus* | gift · boon | R1 (*munus intelligentiae* "boon of intelligence", *naturalia munera* "natural boons") |
| *diligere* · *dilectus* · *amare* · *amor* · *dilectio* · *caritas* | cherish · beloved · love · love · dilection · charity | R1 |
| *ingenium* · *intelligentia* · *mens* · *animus* · *anima* | wit · intelligence · mind · mind · soul | R1 |
| *notio* · *scientia* | notion · knowledge | no *notitia* in range |
| *beatitudo* · *beatus* · *felicitas* | beatitude · blessed · felicity | R1 (*beata felicitas* "blessed felicity") |
| *Creator* · *creatrix* · *condere* · *opifex* · *opificium* | Creator · creatrix · found · craftsman · craftsmanship | R1; ⚑ *opificium* new |
| *substituere* | establish | R1 (0419B) |
| *conficitur* · *colligitur* · *conclusum* | is made out · is gathered · it is concluded | R1 |
| *bipertitus* · *duplus* | bipartite · double | R1 |
| *praescius* · *praedestinator* (*praeque destinator*) | foreknowing · fore-destiner | ⚑ *prae-que destinatorem* split by *-que* on the plate (0414B); "fore-destiner" keeps the split visible |
| *compensative* | compensatively | ⚑ new (0413B) |
| ὑπαλλαγή · *subalternatio* · καταντίφρασις · *enthymema* | ὑπαλλαγή · subalternation · καταντίφρασις · enthymeme | Greek kept (E3) |
| *vitium* | vice | ⚑ every site, as F (0027 "the vice of the soul"); including the logical *vitium non recipit* "admits no vice" (0407D–0408A) and *vitium boni* "vice of the good" (0420C–0421A). *culpabilis* "culpable" |
| *libido* · *nequitia* · *superbia* | lust · wickedness · pride | ⚑ *libido* new |
| *delictum* · *delinquere* | offence · offend | ⚑ Ps 18:13 *Delicta* "offences", kept apart from *peccatum* "sin" |
| *defectus* · *essentia* · *substantia* · *species* · *forma* | defect · essence · substance · species · form | R1 |
| *proprie* · *abusive* | properly · abusively | R1 |
| *Filii Dei* | Sons of God | ⚑ capital where the plate capitalises (*Filii*), "sons" where it prints *filii* |
| *Exemeron* (Augustine, 0418B) | *Hexaemeron* | ⚑ the *De Genesi ad litteram* (Floss: *de Genes.* XI) |
| *Gotescalcus* | Gottschalk | |
| *sanctus Augustinus* · *pater Augustinus* | saint Augustine · father Augustine | lower case |

## Harmonisation R2

Round-2 harmoniser, 2026-12-09. Rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R2; full method and counts in `HARMONISE-R2.md`. Targeted replacements only; Latin untouched; negations unchanged except where noted.

| chunk | site | ruling | was | now |
|---|---|---|---|---|
| 0020 | 0407C | traditor | who handed over our Lord Jesus Christ, and hence slew him, | the betrayer of our Lord Jesus Christ, and hence his slayer, |
| 0024 | 0417B | torquere | nor would he be tortured with love | nor would he be racked with love |
| 0024 | 0417C | torquere | so that he is tortured most by this | so that he is racked most by this |
| 0024 | 0419A | torquere | the human substance to be tortured in men | the human substance to be racked in men |
| 0025 | 0422A | eum-cj | made the stylus evil, though that very deed | made the stylus evil, him [cj: *eum*; read *cum*, "though"] that very deed |
| 0024 | 0418B | Exemeron | book of the *Hexaemeron* | book of the *Exemeron* |
| 0022 | 0411D | n242 VL 9 | do not do the things which are fitting, we rightly | do not do the things which are fitting [nt: al. *that they may do the things which are not fitting*.], we rightly |
| 0024 | 0418B | praecedere | with no merit going before, | with no merit preceding, |
| 0025 | 0420B | praecedere | did not go before the torture | did not precede the torture |
| 0025 | 0420B | praecedere | with no merit going before, | with no merit preceding, |

- **0422A *eum*** (crux 10 above): no longer silent. The English now renders the printed *eum* and carries Pattern 18's marker: "him [cj: *eum*; read *cum*, "though"] that very deed would rightly be blamed". Reason: *eum* cannot construe (the subjunctive *vituperetur* has no subject but *factum*; the concessive needs a conjunction), and "him" alone garbles Augustine's claim. Internal grammatical control, as B's 0371A; rule 18a does not reach a new site.
- **n242 VL 9** reclassed `vl-prose` (an *al.* clause): `[nt: al. *that they may do the things which are not fitting*.]` at 0411D. The *non* is Floss's: 0022 English negations 58 → 59. **n242 VL 8** (*al. Multa inversa*) stays `vl`: two words, no verb, set as a reading ⚑. 0022 k 11 → 12.
- **0420B *auctoritas* "authorship"** kept (responsibility for sin; GLOSSARY § R2).
- *Exemeron* (0418B) printed form restored in italic (was *Hexaemeron*); F's 0430A already so.
- *traditor* 0407C "betrayer" (with *interemptorem* "his slayer"); *proditor* also "betrayer" ⚑ (§ R2).
- *torqueri* "be tortured" → "be racked" (0417B, 0417C, 0419A), F's word.

## Blind fixes (E7 blind fixer, 2026-12-09; record `translate/eriugena-e7-praedestinatione/BLIND-FIXES.md`)
Reader C. Negation counts unchanged in every chunk; `[var:]` in 0024 1 → 0.
- **0406B (0020) C F13** (Augustine, *De corr. et gr.* 9) *Cum ergo filii Dei dicuntur de his, qui perseverantiam non habuerunt, ex nobis exierunt …*: the English had made *filii Dei* part of a relative clause and supplied "it is said:". Now carried as printed: "When therefore sons of God are said of these who did not have perseverance, *they went out from us …*". The construction is strained; Augustine's text has *dicant … addunt … dicunt* (Floss records M.'s *addunt*, *dicunt* at VL 13–14, nothing at *dicuntur*). Pattern 7: rendered, not rebuilt.
- **0407D (0020) C F7** *non esse Filios Dei*: "sons" → "Sons" (the plate capitalises; § R2).
- **0409A (0021) C F1** *Nam si expelleretur numero praedestinatorum, qui stando vivunt, …*: *vivunt* is plural and qualifies *praedestinatorum*, in parallel with *qui cadendo pereunt*. Now "For if anyone were expelled from the number of the predestined who live by standing, he would be received into the number of those predestined who by falling perish." ("anyone" supplies the unexpressed subject, carried on from s5 *nullus … hominum*.)
- **0413A (0022) C F9** *Ac si sapienti inter sapientes*: "Even as" → "As if" (E2's form for *ac si*; the paragraph's irony, s8 *e contrario*).
- **0415C (0023) C F14** square brackets for our glosses (see the "Greek kept in Greek" line above).
- **0416A (0023) C F3** *Diximus autem, omnia peccata non esse a Deo*: "that all sins are not from God" → "that sins, all of them, are not from God" (no sin is from God: 0416C; "all … are not" read as "not all"). The syllogistic E-propositions (0410A, 0420D–0421A) left literal, as reader C.
- **0418B–C (0024) C F2** *Nullo modo in eo naturam … sed malam propriam voluntatem … plectendam esse credendum est; nec ejus naturam esse significatam …*: *nullo modo … sed* is "not X but Y" inside the accusative-infinitive and *credendum est* is positive. Now "It is to be believed that in him in no way the nature which God created, but his own evil will, is to be smitten with the punishment of eternal fire; and that his nature is not signified in what was said: …". Two negations before (In no way, nor), two after (in no way, not), as the Latin's *nullo*, *nec*.
- **0418C (0024) C F10** `[var:]` withdrawn (ruling 5; item 11 above).
- **0420A (0024) C F16a** the `[nt:]` loses our "(so printed, the rest illegible)" (item 16 above).
- **0422D–0423A (0025) C F5** *quam male utendo anima corruptionibus noxiavit*: "has made liable to corruptions" → "has harmed with corruptions". Floss prints *noxiavit* (late Latin "to harm"), which construes; "made liable" was the *al.* reading of n248 VL 1+ (*corruptioni fecit obnoxiam*), and E9 forbids it. Augustine's text (*De vera rel.*) reads *obnoxiavit*.
