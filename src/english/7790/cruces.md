# Boethius, *Distinctio locorum rhetoricorum* (PL 64.1221D–1224C), cruces

One chunk, translated 2026-12-02 in a single Opus stint together with 7792. `verify-english.mjs 7790`: OK.

**Apparatus fired: 3 `[nt:]` (Migne's lettered foot notes) · 2 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]`.**

**Plate: every page read this stint, word by word.** Our copy `raw/scans/pl064/pl064.pdf`, PDF page = (column + 15)/2,
corners first: p618 (1221D, 1222D: the title block and opening are intact on our copy) and p619 (1223/122[4]). Second witness
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, PDF page = (column − 13)/2 (p604 = 1221/1222, p605 = 1223/1224), downloaded
whole once. **Our TEI agrees with the plate at every word.** No TEI patch is proposed. Reads in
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

- **Head (title).** The plate sets `AN. MANL. SEV. BOETII ª / INCIPIT / LOCORUM RHETORICORUM DISTINCTIO.`; our TEI has no author
  line and a normalized head *Distinctio locorum rhetoricorum*. Migne's note (a), keyed to the author line, is set at the head
  (precedent 7090) and translated as `[nt:]`: it is about the spelling of the NAMES *Mallius*/*Boecius* in the codex, which our
  English page does not print. Head order follows the TEI, not the plate; no marker.
- **1221D** *et negotium suggerere argumenta non possunt; de ipsis enim quaestio est.* Plural *possunt* and *de ipsis* with a
  singular expressed subject. Read as "person and business" (both just defined); rendered "and [person and] business cannot supply
  arguments; for the question is about these very things", the bracket ours. Printed on both witnesses.
- **1223A** *consilium; ut imo age, care pater, cervici imponere nostrae* is Aeneid II.707, where Virgil has *Ergo age*. Migne prints
  *imo* on both witnesses; rendered "nay, come, dear father, be set upon our neck" (*imponere* as the passive imperative). Not
  scripture, so no `[var:]`; the semicolon after *consilium* (every other item takes a comma) is the plate's and is kept.
- **1223B** *non sunt ea facta quae in attributis personae pertinent, vel numerata sunt*: *pertinent in* + abl. is odd beside
  *numerata sunt* (probably the sense "which are placed among … or numbered there"). Rendered "which pertain among the attributes of
  the person, or have been numbered [there]".
- **1224A (note a, sense-bearing).** Migne prints *Illa vero sine his esse non possunt* and notes **"Deest *sine* in cod."** Without
  *sine* the codex says "those cannot be with these", the reverse in effect of the printed text. The printed reading construes and fits
  the argument (the things in the performance of the business can exist without the things coherent with it, *Amplius … sine his …
  esse possunt*; the coherent things cannot exist without them). **English follows the printed text**, "But those cannot exist
  without these", the note translated beside it.
- **1224B / 1224C `[cj:]`: *revelationem*, *revelatione*.** *quasi in revelationem venire* and *ex revelatione sumi argumenta* print
  "revelation" where the argument is about things entering into COMPARISON with others (*cum aliis coeperint comparari*; *ex
  comparatione*; *cum in comparationem venerint*). The sense requires *relationem*/*relatione*, "relation". Both witnesses print
  *revelation-* twice, so this is not our digitization. A real word, so Pattern 7 renders "revelation"; Pattern 18 `[cj:]` gives
  the conjecture beside it. No `[sic:]`: the type is sound.
- **1224B, OUR COPY only.** p619 prints *Hæc cum a iis* (at 600 dpi, a gap where the *l* stands: a lost or unprinted sort). The second
  witness p605 prints *aliis* cleanly, and so does our TEI. Not Migne's text and not a defect of our Latin: no marker, no patch.
- **1224C** *Sed ex contra io* on our copy is a worn *contrario* (clean on p605 and in the TEI).
- **1224C** *Explicit.*: rendered "Here it ends."

## §2 · Polarity read (own range)

Read pair against pair for negations and their neighbours: every *non*/*neque*/*nisi* carried (1221D *non possunt*, *Nisi … non
stabit*; 1223B *non sunt ea facta*; 1224A *non sunt facta*, *non possunt*; 1224B *non possent*, *non omittunt*, *non inhaerent*;
1224C *non ex … sed ex*, *neque … neque*). No self-contradiction found other than the codex variant at 1224A, which is the
manuscript's, not the plate's. Chunk 0000 clean.

## §3 · Blind polarity read (Opus, 2026-12-02): one construction crux, no negation defect

- **1224C, *sed rem gestam vel antecedentia consequuntur vel comitantia*.** Rendered as printed, with *antecedentia* and
  *comitantia* as subjects: "either antecedent or accompanying things follow upon the thing done." Read so, *antecedentia
  consequuntur* says that things which come BEFORE the deed follow it, which sits uneasily beside the sentence's own
  category (*consecutio*, "consequence"). The likely sense is that consequence is looked for in what precedes, accompanies
  or follows the deed, which would mean a word has dropped out or the clause is compressed, in Migne's text or the
  manuscript's. Not settled; the English keeps the printed words and the printed construal. No marker (the plate was read
  here and the words are as printed).
- **Blind reader's tally:** 48 negation sites across the three chunks, every one carried in the English, no sense reversal
  found in either direction.

