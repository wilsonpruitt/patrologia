# Boethius, *Speculatio de rhetoricae cognatione* (PL 64.1217C–1222C), cruces

Two chunks, translated 2026-12-02 in a single Opus stint together with 7790. `verify-english.mjs 7792`: OK.

**Apparatus fired: 11 `[nt:]` (Migne's lettered foot notes: 10 in 0000, 1 in 0001) · 1 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]`.**

**Plate: every page read this stint, word by word.** Our copy `raw/scans/pl064/pl064.pdf`, PDF page = (column + 15)/2, corners
first: p616 (1217/1218), p617 (1219/1220), p618 (1221 lost to the clip / 1222). ⚠ On p618 our copy shows col 1221 blank above its
last five lines and clips the line openings of col 1222; both columns were collated word by word on the second witness
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p604 (corners 1221/1222; PDF page = (column − 13)/2, downloaded whole once).
**Our TEI agrees with the plate at every word on all three pages.** No TEI patch is proposed. Reads in
`data/briefs/7790-7792-PLATE-READS-tr.json`.

## §0 · GLOSSARY: one English rendering per term (shared by 7790 and 7792)

Set before translating and held in both works (Boethius queue A1 + A2, one stint, 2026-12-02).

| Latin | English | note |
|---|---|---|
| *ars rhetorica*, *rhetorica* | the art of rhetoric, rhetoric | |
| *facultas* (genus of rhetoric; the parts as faculties) | faculty | |
| *facultas* (Cicero's circumstance, = *quibus auxiliis*) | means | a different referent, kept apart on purpose: "faculty" here would read as the genus of rhetoric |
| *genus* / *species* / *pars* | genus / species / part | *genera causarum* "genera of cases" |
| *materia* | matter | |
| *forma*, *informo*, *informis* | form, to form, formless | the play is Boethius's; "inform" was avoided as misleading |
| *instrumentum* | instrument | |
| *oratio* | speech | |
| *opus* / *opera* | work / labour | 7792 §13 *operam* "its labour" kept apart from *opus* "work" |
| *officium* | office | |
| *finis* | end | |
| *auctor* / *effector* / *actor* | author / effector / agent | three printed words, three renderings |
| *causa* | case | |
| *negotium* | business | in both works, including *civile negotium* "civil business" and Cicero's *attributa negotio* "attributes of the business" |
| *quaestio*, *civilis quaestio* | question, civil question | |
| *controversia* | controversy | |
| *constitutio* / *status* | constitution / status (pl. statuses) | kept apart because the author keeps both words; "constitution" preserves *constitutio … constituere causam* (7792 1220D) |
| *conjectura*, *conjecturalis* | conjecture, conjectural | |
| *finitiva*, *definitio* | definitive, definition | |
| *qualitas*, *translatio* | quality, translation | the technical "translative" status |
| *judiciale/-is*, *demonstrativum/-a*, *deliberativum/-a* | judicial, demonstrative, deliberative | |
| *inventio*, *dispositio*, *elocutio*, *memoria*, *pronuntiatio* | invention, arrangement, style, memory, delivery | 7792 §11 *actio* "action", kept distinct from *pronuntiatio* |
| *prooemium*, *exordium*, *narratio*, *partitio*, *confirmatio*, *reprehensio*, *peroratio* | proem, exordium, narration, partition, confirmation, refutation, peroration | |
| *docere et movere* | to teach and to move | |
| *dicere apposite ad persuasionem* | to speak suitably for persuasion | |
| *consequor* (of the end) | ensue | intransitive in 7792 §8, both occurrences |
| *persona* | person | |
| *attributa personae / negotio* | attributes of the person / of the business | |
| *circumstantia* | circumstance | the seven named as "who", "what", "why", "when", "where", "how", "by what aids" in our own straight quotes |
| *continentia cum ipso negotio* | coherent with the business itself | Cicero's phrase |
| *gestio negotii* | the performance of the business | |
| *adjuncta negotio* | adjoined to the business | |
| *consecutio* | consequence | |
| *fidem facere* | to lend credence | |
| *comparatio* | comparison | |
| *contrarietas* / *contrarium*; *similitudo* / *simile* | contrariety / the contrary; similitude / the like | 7790 §5 turns on the pair |
| *locus* (rhetorical) | topic | title "The Distinction of the Rhetorical Topics" |
| *cognatio* | kinship | title "Speculation on the Kinship of Rhetoric" |

Greek ὑποθέσεις / θέσεις (7792 1220A) are carried in Greek, as printed.

### Migne's lettered foot notes `[cn: a | …]` and what the verifier demanded

`verify-english.mjs` puts every LETTER-keyed `[cn:]` in the note sequence and requires a
NON-EMPTY `[nt: …]` at the same index in the English, whatever the note says. So the bare codex
readings (*Cod., illa.*) got a translated `[nt:]` too: "The manuscript has *illa*." The reading
itself stays in italics, untranslated, because it is a reading. 7790's *Confer Cic. Rhet. II, 9
sqq.* is a citation by content, but the verifier rejects an `[n:]` or nothing opposite a letter
`[cn:]`, so it is `[nt: Compare Cic. *Rhet.* II, 9 sqq.]`: "Confer" translated, the locator left
as printed. Migne's raised key letters are not carried into the English (style 19).

---

## §1 · Cruces

- **Head.** The plate prints `SPECULATIO DE RHETHORICÆ COGNATIONE.` (sic, *RHETHORICÆ*, p616 at 300 dpi); our TEI head is the
  normalized *rhetoricae*. A head label, normalized in English under Pattern 9; no marker. The closing rubric (1222C) spells it
  *RHETORICÆ*.
- **1219B** *quomodo sunt genera causarum, ita sunt ut omnium negotiorum quae in civili negotio constituta sunt informata.* Does not
  construe cleanly (*ut … informata* has no verb of its own). Rendered "in the way that they are genera of cases, so they are
  [genera] of all the businesses which are set in civil business, [once] formed", the brackets ours, following the next two
  sentences (*A fine justo judiciale sit genus. Omnium vero quae … deliberativum sit genus*). Printed thus on both witnesses.
- **1219B** the demonstrative is given *finem honesti, justi, bonive* where §3 (1219A) gave it *bonum* only and gave *honestum* to the
  deliberative. The author's text; rendered as printed.
- **1220A notes a, b** (*haec … haec*, codex *illa … illa*). With the codex reading both members would say *illa*, which leaves no
  contrast between rhetoric and dialectic. **English follows the printed *haec***: "that one … this one".
- **1220A note c** *dialectica vero eodem judice quo adversario nititur*; Migne asks *Num pro utitur?*. *nititur* + abl. ("leans on")
  construes; rendered "leans on the same person as judge as adversary", the note translated beside it.
- **1220A note d** *eisdem*, "Ita cod. At infra, *hisdem*". Both forms rendered "the same".
- **1220A** *nec potius inerunt, quam hisdem quae peragunt administrabunt*: rendered "nor will they rather be in them than administer
  for the same the things which they carry out". Obscure but construes; literal.
- **1220A note e** *atque caeterorum, quae in demonstrativo*; codex *et* for *quae*. English follows the printed *quae*.
- **1220B note f (sense-bearing).** Migne prints *Nam nisi adsint praedictae rhetoricae partes … nil agat orator*; the codex reads *nam
  in exordiis sint*. The codex gives "for [the parts of rhetoric] are in the exordia", which would close the argument of §7 (the parts
  of rhetoric use the parts of the speech, *eisdem inerunt*); the printed text gives the conditional "unless they are present, the
  orator would do nothing", which also construes and leads into *Eodemque modo … nisi habeant … frustra sunt*. **English follows the
  printed text**, the codex reading in the `[nt:]` beside it. The negation *nisi* and the *nil* both carried.
- **1220B note g** *Eodemque modo eae quae fere partes instrumenti, nisi habeant omnes orationis partes, frustra sunt*; codex *earum*.
  Neither construes smoothly (*eae quae fere partes instrumenti* lacks a verb; the sense wanted is the parts of rhetoric, which use
  the parts of the instrument). Rendered literally: "those which are roughly parts of the instrument", *sunt* supplied in the
  relative.
- **1220C** *Neque enim si qua impediant … facto officio, finis non est consecutus*: double negative, both carried: "For it is not so
  that, if some things hinder the orator from persuading, once his office has been done, the end has not ensued." The next sentence
  (*is qui officio … contiguus … consequitur*) confirms the positive sense.
- **1220C** *Neque tamen rhetoricam suo fine contentam honore vacuabit*: no expressed subject; rendered "it".
- **1220C note h** *species vero insint rhetoricae*; codex lacks *rhetoricae*. English follows the printed text.
- **1220C** *si ita partes ut species?* The plate may set *ita* in italic (p617 R, 300 dpi, uncertain); our TEI has roman. Not
  sense-bearing; nothing done.
- **1220D note i** *At in causa constitutio una idonea est constituere causam*; codex *causam* for *causa*. English follows the
  printed *in causa*.
- **1221A** *si in lupanari concubitum non dicat posse adulterium putari*: Latin *non dicat* ("does not say", idiomatically "denies")
  rendered "if he says that intercourse in a brothel cannot be thought adultery", the negation kept in the English.
- **1221B `[cj:]` *sine*.** *partim conjectura, partim sine, partim qualitate, partim translatione* lists the four statuses
  (conjecture, definition, quality, translation) but prints *sine* "without" where the second should be the definitional status.
  Conjecture *fine*, "by definition" (Cicero's *finis* for the definitional issue; the *finitiva* case of 1221A). Both witnesses print
  *sine*, so not our digitization. Rendered "partly without" with `[cj: *sine*; read *fine*, "by definition"]`.
- **1221C (0001) note a** "Fit epilogus. Recole autem §. 2.": translated; its key is in the blank area of our copy and was placed from
  the second witness (confirmed on p604, *species tres (a), judicialis*).
- **1221C** *Actor, orator*, and 1220B *effector orator est*: two printed words, kept apart as "agent" and "effector".
- **1222A** *Officium hujus, bene dicere* … *Finis, tum bene dixisse tum persuadere est*: plate (both witnesses) agrees; note the
  present *persuadere* here against the perfect *persuasisse* at 1220C, rendered as printed ("to persuade" / "to have persuaded").

## §2 · Polarity read (own range)

Read pair against pair: every negation carried (1217D *non facile*, *nihil de communi*; 1219B *non potest operari*; 1219C *nihil
absurdum*; 1219D *partim minime*, *non est in civilibus*; 1220A *nec potius*; 1220B *nisi adsint … nil agat*, *nisi habeant*; 1220C
*Neque … non est consecutus*, *saepe non consequitur*, *Neque tamen*; 1220D *non sunt igitur*, *nulla species*, *Nec vero*, *Nullum*;
1221A *Neque enim*, *non sit principalis*, *non dicat*; 1221B *neque … neque*, *non generaliter*, *nec alius*, *non esset*, *non ejus*
×2; 1222B *non poterunt, nisi*). No self-contradiction found on the plate's side other than the codex variants noted above. Chunks 0000
and 0001 clean.
