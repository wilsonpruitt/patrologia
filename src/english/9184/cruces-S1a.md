# Cruces, stint S1a: 9184 Eriugena, *Versio operum S. Dionysii*, chunks 0000–0003 (PL 122.1025–1039B)

Stint S1a, 2026-12-09. Leaves n550 (sigla page, read for the setup question) and n551–n558 read at the plate, corners first. Second witness Google Princeton `YkVOAAAAYAAJ` (PA1025, PA1027, PA1035, PA1037, PA1039) at every one-letter or clipped site. Apparatus rows: `translate/eriugena-versio-dionysii/reports/S1a-PLATE-NOTES.tsv`; TEI proposals: `reports/S1a-PENDING-TEI-PATCHES.md`.

## A. Plate against our TEI (one-letter and punctuation sites; E11, E12)

| col | our TEI | plate (archive + Princeton) | English | action |
|---|---|---|---|---|
| 1025 (Test. II) | *udicio* | *sudicio*, both copies (a wrong or broken sort where *j* belongs) | "judgement" | E12: no `[sic:]`; patch **udicio → sudicio** proposed (digitization to plate); the coordinator may instead leave it |
| 1025 (Test. III head) | *Operam S. Dionysii* | *Operum*, both copies | "Works" | patch proposed |
| 1025/1026 | *quailtate* | *quailtate*, both copies (Floss's VL 2: PU *quantitate*) | "quality" | E12, the plate's own; no patch, no marker |
| 1027 | *ab nominibus* | *ab nominibus*, both copies | "from men" | E12 (one letter, *h*); no patch, no marker |
| 1027 | *qul hunc* | *qui hunc*, both copies | "who" | patch proposed |
| 1028 | *apposni* | *apposui*, both copies | "set" | patch proposed |
| 1028 | *in calce sni siguum* | *in calce sui signum*, both copies | "at their foot the sign" | patch proposed |
| 1035–1036 | capitula I–XV scrambled into fragments with eleven residual `[1035]` anchors | printed in order, I–IX col 1035, X–XV col 1036 | English in plate order; every anchor kept, in the Latin's sequence, at the fragment joins | coordinator: a re-ordering patch of the capitula block, or leave (see report) |
| 1035 (cap. III) | *III.* | the numeral prints *II.* (a broken *III*) | "III." | none |
| 1036 (cap. XV) | *ora* | *o a* on both copies (the *r* dropped) | "mouths" | E12; no patch (the TEI already construes) |
| 1039A | *lerarchiarum* | *Ierarchiarum* (the face's capital I; read *I* everywhere else in the TEI) | "hierarchies" | patch proposed |
| 1039A | *materiali, manuductione* | no comma, both copies | "the material manuduction" | patch proposed (punctuation) |
| 1035A | *quid distet inter causas; et causativas malum nihil esse* | not separately checked for the stop | "what difference there is between causes; and causatives; that evil is nothing" | the TEI's semicolon strands *et causativas*; English keeps it as printed. Harmoniser: if the plate shows no stop after *causas*, read "between causes and causatives" |

## B. Floss's apparatus: sites that need a human call

1. **n553 holds TWO VL blocks** (22 under the end of Anastasius, 24 under the verses; numbering restarts). The inventory counted 24. All 46 recovered and placed.
2. **n553 VL 10** *decollaverint.*: no siglum prints. Carried as printed.
3. **n553 VL 16** (*Sic PUJ.*): numeral blurred; placed by sequence.
4. **n555 VL 9** *Male E aliosque.* Floss's *Male* judges a reading but has no finite verb: kept `vl` (Latin only). Harmoniser to rule.
5. **n555 VL 27** *E et Usser insinuent.*: the reading is the text's own word. Carried as printed.
6. **n555 NOTA a** (1033A, *contemplatus*): D's note ends *alii sancti fratre convenerunt* with no stop. Translated as printed, "other holy brother came together".
7. **n557 VL 2**: key printed after *de caelesti Ierarchia* (the Compresbytero line), but the gloss *i. e. sapiens* answers σοφός a line below, which has no key. Placed where printed.
8. **n557 VL 6** *E, Usser., et Angelo Mai nt.*: *nt* (for *ut*?) on both copies. Carried as printed.
9. **n557 VL 26**: the first siglum is worn on both copies (b/h). Recorded as `[B?]F`, not supplied.
10. **n557 VL 42** (*A dispositio*, at *positio*): it exists. The inventory read 41 from the clipped archive; Princeton prints 42 clearly.
11. **n557 NOTA d** *Ephes. V.*: on both copies, against the words (Eph 2:18). English `[nt: Ephesians 5.]` carried as printed.
12. **n558 VL 5** (*A discursas*): the apparatus prints no numeral. The text key 5 stands at *pervias*; placed by key and sequence.
13. **n558 VL 1** *B quoniam} impossibile*: a closing brace after *quoniam*. Carried as printed.
14. **Classification**:
    - `vl-prose`, with a translated `[nt:]`:
      - n553 VL 22 (*legi … videtur*)
      - n554 VL 13 (*Sic restitui*)
      - n555 VL 17 (*desunt*)
      - n556 VL 6 (*desideratur*)
      - n557 VL 11 (*Conj.*, Floss's own proposal)
      - n557 VL 23 (*restituendus est … omisit … Male*)
    - `vl`: everything else, including the rubric readings n556 VL 5 and 8 (E in red letters) and every *glossa i. e.*

## C. `[gr:]` (E19): three, all chunk 0003, CH 1

Greek verbatim from `src/greek/dionysius-de-caelesti-hierarchia/0001.md` (`greekSource: ours-kraken`). **Not yet checked at the PG 3 plate: owed before ship.**

1. **1037D** *in sacratissimorum eloquiorum Patre traditas illuminationes*. "handed down by the Father" `[gr: Migne's Greek πατροπαραδότους, "handed down by the fathers"]`.
   - PG 3.0121A.
   - Test 1: the Latin names the Father where Migne's Greek says the fathers.
2. **1037D/1038C** *quantum potentates sumus*. "as far as we are potentates" `[gr: Migne's Greek ὡς οἷόν τέ ἐσμεν, "as far as we are able"]`.
   - PG 3.0121A.
   - Test 2: *potentates* prints on both copies and does not give the sense. It is rendered as it stands (E17), with no `[sic:]`.
3. **1039B** *similitudine deiformis suae sanctificationis*. "of its deiform sanctification" `[gr: Migne's Greek τῆς θεοειδοῦς αὐτῶν ἱερώσεως, "their deiform consecration"]`.
   - PG 3.0124A.
   - Test 1: *suae* refers the sanctification to the principle of perfection; Migne's Greek has *their*, meaning the heavenly hierarchies'.
   - Floss's VL 7 (A *earum*) gives a reading, not the Greek, so E19's exception does not apply.

Considered and **not** fired, as habitual equivalents or mood:
- 1037C *restituens* (ἀνατατικῶς);
- 1038C *restituimur* (ἀναταθῶμεν: indicative for subjunctive, as with his futures *respiciemus*, *considerabimus*);
- ~~*unitate* (his Greek ἑνότητος; PG's own apparatus records that Memmius's copy has it and *Scotus* followed it);~~ **fired by the harmoniser (§ R1 apparatus rule):** Migne prints ἐνδότητος "inwardness", which differs in sense from the recorded ἐνότητος; see §E;
- *munite* (ἀραρότως);
- *suavitates* (εὐωδίας).

## D. Rendering choices worth a harmoniser's eye

- **Pattern 17 shifts kept.**
  - Anastasius addresses Charles as singular *tu* ("thou … thy") throughout, except *vestraeque gloriosae sapientiae* ("your glorious wisdom").
  - The dedicatory verses are singular at line 4 (*tibi … tui*, "thee … thy") and plural from line 5 (*Vos*, *vestri*, *vestro*: "you/your").
  - The Praefatio's *vos/vester* is lower-case in PL, so it is rendered "you/your" (E28).
  - Nicholas's *vestro/vestrae* is rendered "your".
- **Negations checked.**
  - 1032B *neque potuisse neque debuisse non obedire*: "neither could nor ought to not obey".
  - 1033C *nullamque … nominari, ex qua … non introducat*: both negatives kept.
  - 1034C *non cessat*.
  - 1037C *neque … usquam unquam … deseritur*.
- **1033A** *Christum post resurrectionem corporaliter est contemplatus*: rendered as Eriugena says it. D's note (n555 a) disputes it; the English does not soften it.
- **1031C Ἑλλήνας**, Greek in the Latin: kept Greek (E24), with Floss's *Sic restitui* note.
- **Verse Greek kept in Greek.** σπένδω, τέχνας, σταθμῷ, σοφός, σταυρῷ, Ἀτθιδα, Κεκροπίδας, ἀρχιερεύς, τάξις, and the whole line Ἀρχῶν … τηλαυγῶν. The Latin-letter Greek is in italics: *selena*, *Pneuma*, *symmachus*, *uranian*.
- **Line structure (0003).** The TEI runs the epigram's italic line, the Compresbytero line and verse 1 together in one line, and the English keeps that line structure. The plate sets them as three lines; both files can be split together.
- **Head note (0003).** The `[nt:]` for n556 VL 6 (IERUGENA) sits inside the `## ` banner head. The injector searches the body, and the `## ` line is body, so the Latin twin will land there too. Check that the builder renders a note inside a head.
- **Hyphen at a line break (1035A, chunk 0002).** *coar-tior* at a line break on the plate: one word, as the TEI.

## E. Round-1 harmonisation (2026-12-09; `GLOSSARY.md` § R1/§ R2, `translate/eriugena-versio-dionysii/HARMONISE-R1.md`)

`[gr:]` in 0003: 3 → **8**. None removed (none rested only on a standing equivalent). Added:

| col (PL 122) | PG 3 | kind | what |
|---|---|---|---|
| 1037C | 120B | T note (§ R1 standing equivalent) | *Omne datum optimum*: *optimus* "best" renders ἀγαθός, *bonus* "good" καλός, throughout the work |
| 1037C | 120B | T note | *ad … unitatem*: *unitas* "unity" renders ἑνότης and ἕνωσις alike |
| 1038C | 121B | asserts other (§ R1 apparatus rule) | *propria singulari unitate*: Migne prints ἐνδότητος "inwardness"; his apparatus records ἐνότητος (Memmius's copy, followed by Scotus and Sarracenus), which the Latin renders |
| 1039A | 121D | T note | *invisibilis distributionis*: *invisibilis* "invisible" renders νοητός throughout |
| 1039B | 124A | T note (§ R1 *theosin*) | *conrationabilem theosin* now "co-reasonable deification" (was "co-rational *theosis*"); the note gives *theosin* |

English changes in S1a's range (no negation touched): 0000 *dilectioni vestrae* "your love" → "your dilection" (§ R1); 0003 *conrationabilem* "co-rational" → "co-reasonable" (E3 row 162); 0003 *theosin* → "deification". Frontmatter of 0000/0001 re-copied from the re-chunked Latin twins (coordinator's instruction), and 0000 gains the banner line "JOHN SCOTTUS'S VERSION OF THE WORKS OF SAINT DIONYSIUS THE AREOPAGITE." (as 9180 0000).

**Held for the integrator (`vl-prose`, § R1 apparatus classes).** The Latin carries these as plain `vl`; their English `[nt:]` goes in when the TSV rows are reclassed `+` and the Latin re-injected (adding it now breaks note parity): n556 VL 5 (E's red-letter rubric, 1035 banner), n556 VL 8 (E's capitula rubric), n555 VL 9 (*Male E aliosque*). Wording in `HARMONISE-R1.md`.

## Harmonisation R2 (2026-12-09)
No `[gr:]` added, removed or reworded in S1a's range. Text changes (no negation touched): 0002 1033A *ut aestimatur* "as is reckoned" → "as is esteemed" (§ R3 *aestimo*); 0002 1032B *ut arbitror* "as I judge" → "as I reckon" (*arbitror* "reckon", § R4); 0002 1031B *diligitis* "love [them]" → "cherish [them]" (§ R3 *diligere*). Detail: `translate/eriugena-versio-dionysii/HARMONISE-R2.md`.

## Harmonisation R3 (2026-12-09)

Final harmoniser; GLOSSARY § R7 governs; every site is logged in `translate/eriugena-versio-dionysii/HARMONISE-R3.md`. No negation, anchor, Latin or frontmatter touched (frontmatter re-copied from the Latin twin where the coordinator asked). Lines above that this section contradicts are superseded by it.

- *sophia* roman (§ R6): 1030A, 1031A, 1038A ("wisdom" → "sophia").
- Heads: CH book head without comma; capitula IV "cognomination", VI "Which … which … which", XI "heavenly powers", XII "Why according to men high priests are called angels", XIII "purged".
- Standing notes reworded to say only what holds in CH: *optimus/bonus* (1037C; adds the εὐ- of εὐταξία, εὐκοσμία), *unitas* (1037C; once ἑνάς, 1053B), *invisibilis* (1039A; "often" νοητός, also ἀόρατος, ἀφανής, ἀθεώρητος, κρυφίως). Rows 95–98 above are superseded on wording.
- **Added** the CH *adunare* note at 1039B (*adunati* = ἐναρμονίου): in CH *adunare* renders only words of fitting and harmony (ἐναρμονίου, 1067D ἁρμόσαι, 1069A ἐφηρμόσαμεν), never ἑνόω. It replaces the note S2 placed at 1067D.

## Blind fixes A (2026-12-09; `data/briefs/E8-BLIND-READ-A.md`, record `translate/eriugena-versio-dionysii/BLIND-FIXES-A.md`)
- 0000 Testimonia: *scientia* "learning" → "knowledge" ×2 (ruling 3, E3 row: *scientia* knowledge).
- 0001: sigla *Hlut.* as printed (F3); *probabilia*/*probabilium* one English, "approvable" (F4); *conversans* "living" (ruling 3); 1026–1028 *nunquam … quaecunque … traditio prodit*: the negation back on the verb, "whatever tradition … [there is] discloses … that he never published" (F2; scope only, count unchanged). 1027 *ab nominibus* "from men" stands (E12, F1).
- 0002: *intuitus* "look" (F5, E3 row 148); *addidicistis* "learned besides" (F6); Floss note a *vitae inchoantis et Deum recipientis corporis* "the body beginning life and receiving God" (F7). Not changed: *alii sancti fratre* (F8, Floss as printed, ruling 6); 1035A semicolon (F9, confirmed at both witnesses).
- 0003: *datum* "thing given" (F11, E3); *aquilae species* "species of the eagle" ×2 (F12); two `[gr:]` Greek made byte-identical to `src/greek` (ἀγαθὴ, οἷκείας; F13; both also so in `raw/kraken/dionysius-ch/checked/`); comma after "provided for" (F14); *Propter hanc … theosin* "On account of this our … deification, then" (F15).
- **New `[gr:]` 1038C** *in incommutabili similitudine*: Migne's Greek ἐν ἀκινήτῳ ταυτότητι, "sameness" where the Latin has "likeness" (F16, E19 test 1).
