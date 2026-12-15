# A8 harmonisation: 11577, Walter of St Victor, *Contra IV labyrinthos Franciae* (Bulaeus's excerpts), harmoniser H2 (Opus), 2026-12-14

**Scope.** This pass makes the English of S4 (0000–0004), S5 (0005–0009) and S6 (0010–0013) one hand.
- Every `[sic:]` and `[cj:]` was tested at the plate in both PL 199 copies, and against the sources on disk.
- S4's Vulgate list was re-checked on disk.
- Rulings are in **`GLOSSARY.md` § A8**. It was appended; § LETTERS was not touched.
- The English was changed by targeted string replacement only: **19 replacements (20 sites) in 12 chunks**, each asserted to match exactly once. The script and site log are in scratch.
- Unchanged in every chunk (checked by script against the pre-pass backup): anchors, ⟦p⟧/⟦s⟧ ids, frontmatter, `[n:]`, `## ` heads and the per-chunk negation count.
- Not touched: `src/latin`, `data/plate-reads.json`, `data/tei-patches`, any other work.
- Each `cruces-SX.md` got an appended «Harmonisation A8» section only.

Backup of the pre-pass English, `apply.py`, `log.json`, the page renders and the crops are in `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-H2/`.

**Plates read** (300 dpi, corners first, word located by OCR and then cropped and read by eye):
- **a** `patrologiaecurs145unkngoog`: pp 584, 586–589, 593–595, 598–602, 604.
- **b** `patrologiaecurs10unkngoog`: pp 582, 584–587, 591–593, 596–600, 602.

Both maps were confirmed: a = (odd col+39)/2, b = (odd col+35)/2.

## 1. Replacements by term (with counts)

| Latin | ruled English | replaced | sites |
|---|---|---|---|
| *aliquid* (+ adj. *aliquod*) | **something**, under negation too (so it stays apart from *quidquam* "anything" and *nihil* "nothing") | **10** | 1129C cap. "anything composite"; 1133C "to do anything"; 1138C Lombard *nec aliquid assumptum* "nor is anything assumed" → "nor something assumed"; 1163D; 1164C (first only; the second is *quidquam*); 1165A; 1165A ×2; 1166A (second only; the first is *quidquam*); 1167D *aliud aliquid* "some other thing" → "something other" |
| *secundum quod (totum)* | **as** | 1 | 0013 ⟦p2⟧⟦s3⟧ "according as he is the whole" → "as he is the whole" |
| bare *Pictavinus* (frame) | **the Poitevin** (literal; S6's choice at 1172A) | 1 | 0000 ⟦p6⟧⟦s2⟧ (1129A) "Peter of Poitiers" → "the Poitevin" |
| *suscipere* | **take up** (≠ *accipere* receive) | 1 | 0008 ⟦p1⟧⟦s10⟧ (1155B, Bernard) "receiving it" → "taking it up" |
| *sententiae* (book title) | **Sentences** | 1 | 0001 ⟦p11⟧⟦s1⟧ (1132D) *Incipiunt sententiae divinitatis* |
| *tu / tibi* (generic singular) | **thou / thee** (Pattern 17) | 1 (2 words) | 0005 ⟦p30⟧⟦s3⟧ (1147A, Augustine to Consentius) |
| *phantasia* | **phantasy** (≠ *phantasma* phantasm) | 1 | 0011 ⟦p2⟧⟦s4⟧ (1164C) |
| *unitas* | **unity** (≠ *unio* union) | 1 | 0007 ⟦p4⟧⟦s7⟧ (1153A) "after the union" → "after the unity" |
| markers (§ 2) | | 3 | 1138A, 1148C, 1158C |

**Checked and found already one-handed (no change):**
- *homo assumptus* = the assumed man. Two predicative participles were left as they are: the abl. abs. at 1130A, and *assumptus … in Filium Dei* at 1138A.
- *suscipere* = take up (20 of 21 sites). *accipere* = receive. *assumere* = assume.
- *divinitas / humanitas / deitas* = divinity / humanity / deity. There is no Godhead or manhood anywhere.
- *habitus* = habit. *indumentum / vestis* = garment. *tunica* = tunic.
- *unio / unitas*, *conjunctio / connexio / copulatio*: consistent apart from the one site in the table.
- *secundum quod homo / Deus* = as man / as God (38 sites).
- Labels HERESY: / CATHOLIC: / CATHOLIC EXPOSITION / LOMBARD: / PETER: / PETER OF POITIERS:.
- *scholasticus* = schoolman. *dialecticus* = dialectician. *haereticus* = heretic. *quaternitas* = quaternity.
- Heads (R3): 1:1, with plate punctuation, in all 14 chunks.
- *sententia* has four senses, each fixed by context: Sentences / opinion / meanings / sentence. Criteria and sites: GLOSSARY § A8-2.
- Second person: every other *tu* is thou and every *vos* is you.

## 2. Every `[sic:]` (11 → 8 kept, 3 withdrawn)

Test: does the type print in **both** copies? Is it at a line or column break? Does it construe? Is it the transmitted reading of the Father quoted (TEI on disk)?

| col | marker | a / b | break? | verdict | evidence |
|---|---|---|---|---|---|
| 1136A | *tractatui* | a587R / b585R, both mid-line, clean | no | **KEPT** | No slot (noun dative where a verb is needed). Walter re-quotes the same sentence at **1148B, where the plate prints *tractavi***. Lombard 11468 and the *Eulogium* 11579 read *tractavimus*. Sense "I have treated" kept. |
| 1138A | *connivit* | a588R / b586R, both mid-line, clean | no | **WITHDRAWN → `[cj:]`** | The Father's own PL text (ps.-Jerome, TEI **7258**, PL 30.134D–135A) prints *hancque sibi [Al. tacet sibi] unione naturali … connivit*: the transmitted reading, not Migne's type. Literal "connived at" misleads (Pattern 18), so: `connived at [cj: *connivit*; read *univit*, "united"]`. Control: the Cyrilline formula *sibi secundum subsistentiam unisse* (TEI 7912; *unitum … secundum subsistentiam*, 7526). |
| 1147B | *erga* | a593L / b591L, mid-line, clean | no | **KEPT** | A preposition with no object, before *potuit*. No source variant on disk (the passage is not in Peter of Poitiers, 11777). ⚑ This is the real-word class: kept on "does it render in place?" (Pattern 12, test 1). |
| 1148C | *hominis* | a593R / b591R: **set *ho-\|minis* across a line end in both** | yes, but the break does not account for the *-s* | **WITHDRAWN → literal** | The printed form construes. *quidquid injuriae … **uni hominis** vel uni personae intuleris … totum **toti homini** … exhibueris* is a part→whole argument: neuter dative *uni* means "to one [thing] of the man", set against "to the whole man". Now "upon one [thing] of the man". Crux only. |
| 1149A | *desineret* | a594L / b592L, mid-line, clean | no | **KEPT** | *desinere* cannot govern the acc. + inf. *aut personam aut nihil esse*. No slot. Sense "define" kept. |
| 1151D | *ipse* | a595L sets *eo* at a line end and *ipse* at the start of the next (two words, no hyphen); b593L mid-line | no fusion or split | **KEPT** | *eo ipse* has no slot. Augustine's text on disk reads *eo ipso* (Eugippius 7727, Rabanus 8887). No variant. |
| 1158C | *caret* | a598R / b596R, mid-line, clean | no | **WITHDRAWN → literal + crux** (task 3) | See § 3. |
| 1160A | *penserunt* | a599R / b597R, mid-line, clean | no | **KEPT** | Not a Latin form. Augustine ep. 82 reads *senserunt* (7864, 7132, 10722). |
| 1161D | *libri* | a600L / b598L, mid-line (*in libri. Prædicam.*) | no | **KEPT** ⚑ | No slot after *in*. Peter of Poitiers (11777, PL 211.1180C) reads *in libro Praedicamentorum*. ⚑ The point after *libri* leaves an abbreviation reading (*libri[s]*) open. I kept the marker because the type is a whole word in the wrong case in both printings, but the coordinator may withdraw it on that ground. |
| 1164A | *Humanitatis* | a601R / b599R, mid-line | no | **KEPT** | A genitive subject with no slot. Peter's own sentence (11777): *non enim **humanitas** facit eum quid, nisi quasi per violentiam*. |
| 1166C | *Abae lardosanctus* | a602R / b600R | **tested: no.** The run sits mid-line on the FIRST line of its paragraph (*« De Petro Abæ lardosanctus Bernardus ad papam*) in both printings. | **KEPT** | A displaced word space (*Abælardo sanctus*) set identically in two printings. The break hypothesis fails; Pattern 10 carries the whole run. |

Kept: 8 (S4 1, S5 4, S6 3). Withdrawn: 3 (S4 *connivit*, S5 *hominis* and *caret*).

## 3. 1158C *caret* (coordinator ⚑, task 3)

**Was:** "just as Ambrose, in a certain sermon, is careful [sic: *caret*] to say *blood.*" "Is careful" is a silent *curat*.

**Now:** "just as Ambrose, in a certain sermon, does without saying *blood.*" *Careo* means "be without, do without, abstain from". The English says what the printed word means. The crux carries the conjecture openly. There is no marker, because the literal English asserts nothing false, so Pattern 18 does not fire.

⚑ **The conjecture is *cavet*, not *curat*.** S5 rejected *cavet* on the ground that the Ambrose quotation "does say *sanguine*". It does, but of **John**: *Joannes … senis mulierculae frigido sanguine nascitur*. Of the Lord it says *Dominus ferventis juvenculae **flore** progreditur*. Ambrose therefore avoids "blood" for the Lord, which is exactly the parallel to the preceding *vitasse* ("they are proved to have avoided the barbarous word *de sanguinibus*").
- *cavet* is one letter from *caret* (r/v).
- *curat* is two letters away, and it inverts the point.

The plate was read clean in both copies (a598R, b596R). Recorded in cruces-S5 § Harmonisation A8.

## 4. Every `[cj:]` (5 → all kept, + 1 new from the *connivit* withdrawal = 6)

| col | marker | source evidence on disk | negation visibility |
|---|---|---|---|
| 1130B–C | *non est homo*; read *est homo* | internal: *Nec … nec filius hominis, nec filius Virginis, nec aliquid*, a series of denials, so the second *non* inverts the claim. Lombard (11468) does not carry the sentence. **Kept on internal control.** | printed *non* is visible ("is the assumed man not man [cj: …]") ✓ |
| 1133A | *Personae et personales, sicuti humanitas*; read *Personae et non personales* | internal: the thesis is *Quaedam sunt personae tantum et non personales*, and the very next sentence gives *Personae et personales* its own example (Socrateity). No source on disk. **Kept.** | adds *non* inside the bracket only; the English outside it stays printed ✓ |
| 1139B | *non*; read *naturae* | **Leo's Tome, TEI 7630 (PL 54.763B): *natura inviolabilis naturae est unita passibili*** (also 9324, 7626, 9234). **Kept, confirmed.** | printed "not" visible ✓ |
| 1157D | *factum ipsum*; read *factum non ipsum* | **Cyril anath. 10, TEI 7526 (PL 48.841A) *factum, non ipsum Dei Verbum*; 8222 (PL 84) the same.** **Kept, confirmed.** | no printed negation to lose; *non* only inside the bracket ✓ |
| 1170A | *voluerint*; read *noluerint* | **Jerome *In Isaiam*, TEI 7170: *quare LXX tam perspicuam de Christo prophetiam in Graecum noluerint vertere*.** **Kept, confirmed.** | printed "were willing" kept ✓ |
| 1138A | *connivit*; read *univit* (new, see § 2) | transmitted in ps.-Jerome (7258); control 7912 / 7526 | n/a |

Also checked, no marker:
- **1130A–B *vel est*.** Lombard 11468 reads *vel aliquid dicatur esse Deus*; Walter himself re-quotes the title as *vel esse aliquid vel non* (1136A, 1145B). S4's withdrawn *vel non* guess is half-supported, but the literal "or is" asserts nothing false. Left as is; noted in cruces-S4.

## 5. Vulgate

**S4 (collated from memory): every item re-checked on `sources/vulgate/clementine-flat.txt`, and all are confirmed as S4 stated them.**
- John 20:17, Isa 55:1 + Cant 5:1, 1 Tim 6:20, John 16:13, John 5:19, Tit 3:4, Gen 1:26–27, Ps 86:5, Matt 4:4, Col 2:8–9, Matt 28:19, Acts 17:21, Ps 80:10, Jer 31:22, Eph 1:3–4, Eph 3:9, John 8:58, 1 Tim 1:7, John 20:13, Matt 13:33, Gal 1:6–8, 1 John 4:3.
- **Missed by S4, now listed** (all = Vulg.): John 1:14 ×2 (1131–1132A); John 14:28 ×2 (1131; 1135A, locator printed *IV*).
- **Both S4 `[var:]` stand:**
  - **Col 2:8** *hominum mente corruptorum* for *secundum traditionem hominum*.
  - **Jer 31:22** *creabit* for *creavit*. It is one letter, but it is not betacism: Walter pairs it with *Faciet sive « creabit »*, two futures. Jerome's lemma (7171) reads *creavit*.
- No `[var:]` withdrawn.

**Whole-word divergences not fired** (no sense change; function words, conflation, or abridgement): Gen 1:27 *+ et similitudinem*; Ps 86:5 *− et homo*. They stay listed.

**S5/S6 spot-check for consistency:**
- Spot-checked on disk: Isa 5:20, Matt 1:1, Isa 7:14, John 14:6, Mark 1:24.
- **S5's four `[var:]` stand:**
  - Jer 31:22 ×2: *faciet*, a whole word.
  - Isa 5:20: order and *et*, a reversal of sense.
  - Matt 1:1: *+ Filii Dei* inside the italics.
- **S6's zero is consistent with the same threshold.** John 14:6 *− via* does not touch the argument; Mark 1:24 is a conflation; *o phantastici* and *licet Petrus* are Walter's own.
- The threshold is written into GLOSSARY § A8-6.
- **Net: 6 `[var:]`, unchanged.**

## 6. 1160D

S6 confirmed at the plate that the TEI's **second `[1160C]`** (in *Et Christus et Petrus est [1160C] homo*, chunk 0010) is **1160D**:
- a sets the marginal D beside *homo; vel, Christus et Petrus sunt homines. Alii*;
- b sets it one line lower.

**Not edited.** It is recorded for the integrator, who patches Latin and English together (the patch is in `data/briefs/11577-PENDING-TEI-PATCHES-S6.md`).

## 7. Negation-bearing sentences touched (every one; no negation added or dropped)

Lexical counts below are per sentence (Latin non/nec/neque/nisi/nunquam/null-/nihil/nemo/ne… vs English not/no/nor/neither/never/nothing/none/cannot/unless/except). The chunk totals are unchanged in all 14 chunks: 47, 66, 60, 60, 38, 55, 85, 50, 46, 21, 68, 170, 38, 37.

| chunk ⟦p.s⟧ | col | edit | LA neg | EN before → after |
|---|---|---|---|---|
| 0002 7.8 | 1138A | *connivit* `[sic:]`→`[cj:]` (*et non caro* untouched) | 1 | 1 → 1 |
| 0006 1.6 | 1148C | *hominis* literal (*nulli dubium* "doubtful to no one" untouched) | 3 | 3 → 3 |
| 0001 13.14 | 1133C | *aliquid* (*non est naturae*) | 2 | 2 → 2 |
| 0002 9.1 | 1138C | *aliquid* (*nihil … non … nec … nec*) | 4 | 4 → 4 |
| 0011 1.13 | 1163D | *aliquid* (*nullatenus … nec*) | 2 | 2 → 2 |
| 0011 2.4 | 1164C | *aliquid* + *phantasia* (*non Filius … non natura … nunquam … nec … nunquam … nec*; **the *Christus est non Filius* of S6's ⚑ is untouched**) | 7 | 7 → 7 |
| 0011 2.14 | 1165A | *aliquid* (*nulli … nec ×3*) | 4 | 4 → 4 |
| 0011 2.15 | 1165A | *aliquid* ×2 (*nulli … non … nec ×4*) | 6 | 6 → 6 |
| 0011 4.7 | 1166A | *aliquid* (*nec ×3 … non … nec*) | 6 | 6 → 6 |
| 0012 3.12 | 1167D | *aliquid* (*non tamen … nec … nec*) | 3 | 3 → 3 |
| 0008 1.10 | 1155B | *suscipiens* (*nec fallitur*) | 1 | 1 → 1 |
| 0005 30.3 | 1147A | thou/thee (*Nec solum … nisi … non possunt*) | 3 | 3 → 3 |
| 0007 4.7 | 1153A | *unitatem* (*ac non potius*) | 1 | 1 → 1 |

The rest have no negation: 0009 1.4 (*caret*), 0000 17.2 (cap. *qui negat*: a verb of denying, untouched), 0000 6.2, 0001 11.1 and 0013 2.3.

Column references for 0001 13.14, 0002 9.1, 0011 1.13/2.14/2.15 and 0012 3.12 are the nearest preceding anchor.

## 8. verify

`node scripts/verify-english.mjs 11577` → **exit 0**:
```
note: 2 supplied em-dashes (0.1/chunk; corpus median 5.3). Migne prints none — see data/emdash/labels.tsv before sweeping any.
warn: 0010.md: question marks 4 EN vs 5 LA — check for a dropped or added clause
verify OK: 14 chunks, columns/notes/sections aligned, no duplicate paragraphs
```
- **The warning** predates this pass. It is the TEI's stray `*?` at 1161A, which neither plate prints (S6 pending patch).
- **The note:** the 2 dashes are Migne's own, at 1163C (S6).

Marker inventory after the pass: `[sic:]` 8 · `[cj:]` 6 · `[var:]` 6 · `[d:]` 1.

`plate-gate.mjs 11577` still names unread columns, for example 1164A and 1166C. All of them are read in the stints' `data/briefs/11577-PLATE-READS-S{4,5,6}.json`, which the integrator merges into `data/plate-reads.json`. This pass re-read every marker column in both copies (pages above), and those reads can be added at the same merge.

## 9. For the coordinator
1. **1161D `[sic: *libri*]`:** kept, but the abbreviation reading (*libri.*) is a live reason to withdraw it. Your call.
2. **1138A:** the new `[cj: *connivit*; read *univit*]` replaces a `[sic:]`. The form is transmitted in the Father's own PL text (7258), so the type is not Migne's fault, but the literal English misleads.
3. **1158C:** the conjecture to record is *cavet* (S5's *curat* misreads the Ambrose quotation). It is in the crux, not in the text.
4. 1160D anchor patch: integrator, as S6 filed it.
