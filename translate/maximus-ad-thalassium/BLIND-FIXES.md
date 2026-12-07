# BLIND FIXES — Maximus *Quaestiones ad Thalassium* (coordinator rulings on the nine blind reads, 2026-12-06)

Reports: `data/briefs/MAXIMUS-AD-THALASSIUM-BLIND-READ-B{1..9}.md`. Applied to `tq-NNN.en.md` (the build source), then rebuild. Each ruling: ACCEPT (apply the proposed English) / ACCEPT-MOD / KEEP (no change) / WILSON (left, listed for his reading).

## B3 (0017–0024)
- F1 Q35 schol. 1 ὁ ὑπεράγνωστος «he who is beyond unknowing» → **WILSON RULED 2026-12-06: keep «beyond unknowing» + gloss in T note [^3] (tq-018); applied.** (term ruled in SWEEP § 1, as in the *Capita theologica* II.39; the reader argues it reads as the opposite and proposes «beyond knowing»). Keep for now.
- F2 Q42 «ἣν οὐ γέγονε μὲν … ἔχων ὁ ἄνθρωπος, ἐποίησε δὲ καὶ ἔγνω, τὴν προαιρετικὴν … ἁμαρτίαν» → **ACCEPT**: drop «having created»; ἐποίησε καὶ ἔγνω take the elective sin as object («but he committed and knew the elective sin through disobedience»).
- F3 Q47 «μήτε … παραιτούμενος» → **ACCEPT**: «nor refusing, …».
- Rejected candidate for Wilson: Q42 «τοῦ ὑπὲρ ἐμέ» (Latin *propter me*).
- Mechanical: 0018 ⟦s5+6+7+8+9⟧ on two paragraphs; stray «Fr.» tokens in 0018/0019 Greek (bare sigla: apparatus, no English, correct); 0021 orphan «[0404]» paragraph before QUESTION 41 → the rebuild checks the alignment.

## B1 (0001–0008)
- F1 Q11 col 292 «σαφῶς [Fr. σοφῆς] προνοίας» → **ACCEPT**: the English drops «wise» (follows the printed σαφῶς; σοφῆς is the bracket, T note). Greek: the lost «[» … «]» restored (GREEK-PATCHES p-0149.43–44).
- F2 Q10 col 288 προσκόπτοντας (Migne's misprint for προκόπτοντας): English «progressing» stands → **ACCEPT**: add T note «Migne prints προσκόπτοντας "stumbling", a misprint for προκόπτοντας "progressing"» (and add the row to PRINT-ERRORS if absent).
- Greek: Q16 col 300 «[al. νενόηται]» siglum restored (GREEK-PATCHES p-0153.49).

## B2 (0009–0016)
- F1 Q25 col 333 «μηδὲν … ποιῶν κατὰ πρόσκλισιν ἐπικαλύπτων τὴν κεφαλήν» → **ACCEPT**: «doing nothing with partiality so as to cover its head, placing something else above it» (the covering falls under μηδέν; Latin *caput obvelando*).
- F2 Q25 col 332 «ταῖς ἀνάρχοις καὶ ὑπὲρ νόησιν … δογμάτων ἐπιβολαῖς» → **ACCEPT**: the adjectives go with the approaches («the approaches, without beginning and above intellection, to the ineffable and unknown doctrines»).
- F3 Q23 col 325 «ἐφ᾿ ὃν … καταστήσειν αὐτόν» «into which … to establish him» → **WILSON RULED 2026-12-06: «over which … to set him» + T [^7] rewritten (tq-011); applied.** (deliberate, noted in the cruces: follows the verse quoted next; the reader proposes «over which … to set him»).

## Greek repairs found through B1/B2 (coordinator, all in GREEK-PATCHES.base.tsv)
- p0149.43–44 «[Fr. σοφῆς]», p0153.49 «[al. νενόηται]», p0160.19 «[Fr. καὶ τὴν]», p0152.23 «[Fr. … προαίρ.]»: brackets / sigla restored per the plate verdicts.
- «Εr.» (Greek Ε + Latin r) → «Fr.» at six scholion heads; three of them (p0267.24, p0334.08, p0348.06) and p0257.30 («Εν.») had been DELETED by the build's table rows (translator «stray» readings, never plate-checked): restored as printed.
- p0273.23 scholion numeral θʹ deleted by a table row: restored (plate read). p0189.31 «ιʹ» = band letter C (plate read): its deletion stands.
- Five table rows had written the translator's gloss INTO the Greek («κησιν (κατοί-κησιν)», «έκεινα (ἐπ-έκεινα)», «ἐν (band letter)», «θος (πά-θος)», «νους (διακό-νους)»): undone.
- p0170.54–55: a FOOT NOTE («* Fr. τὴν γνῶσιν … Nempe scientiam …», apparatus result-5) had leaked into the running Greek: dropped (plate read). The English never rendered it.
- Screened: all 165 table rows that change letters; the rest are band letters, margin debris and Latin leaks (correct); 17 orthographic «ocr» rows on blotted columns stand as the cruces say.

## B4 (0025–0032)
- F4 Q52 col 493 «ὡς ἂν μὴ παντελῶς … ἀκαθαίρετον … ἔχειν συγχωρηθέντες τὴν οἴησιν … κατολισθήσωμεν» → **ACCEPT** (plate-read; one μή, governing the purpose clause): «so that we may not, being permitted by Providence to hold a wholly unremovable conceit over the better things, slide down into …».
- F1 Q51 col 485 recapitulation → **ACCEPT**: «crush … general … like a general» → «wipe out … captain … like a captain» (ἐκτρίβω / στρατηγός as in Q50).
- F3 Q49 col 453 «τοῖς αὐτὴν παραδεχομένοις» → **ACCEPT**: «those who admit it» (the activity).
- F2 Q49 col 449 «the images and images of sensibles» (εἰκόνας τε καὶ φαντασίας, both ruled «image») → **WILSON** → **RULED 2026-12-06: «images and mental images» (here only; T [^2] rewritten, tq-027); applied.** (deliberate, in the cruces; reads like a typo).

## B5 (0033–0040)
- 0 findings; all 8 chunks clean. Noted: two of the editor's locators at cols 548–549 look wrong («II Cor. v, 15» for 5:13; «Deut. xv, 12, 17, 28»): printed as Migne prints them (apparatus), no change.

## B7 (0049–0055)
- F1 Q63 head col 664 «Τί σὺ βλέπεις;» → **ACCEPT**: «What seest thou?» (singular → thou).
- F2 Q61 cols 640–641, four English «?» where Migne prints a full stop (s11 «…deprived of this grace?», s12 «…place and time?» (plate-read), s15 «…well-being in God?», s16 «…in the present life?») → **ACCEPT-MOD** (rule for every such case): where the Greek sentence is LEXICALLY a question (τί, διὰ τί, τίς, πῶς, πόθεν, ἆρα, πότερον …), the question is in the words and the English «?» stands despite Migne's stop; where it is not, follow Migne's stop (Pattern 8): end with «.», and recast word order only if the English makes a direct question, changing no other word. Read each of the four against the Greek.

## B8 (0056–0062)
- 0 findings; all 7 chunks clean. Q65 head s10–11 («Διὰ τί …», «Τίς … καὶ πῶς …») printed with stops: lexical questions → «?» stands (rule under B7). Noted for a later consistency pass only: scholion 30 παρά «contrary to» vs the main text's «beside»; 0056 SCHOLIA heading + scholia 1–2 tagged one paragraph off (alignment: the rebuild checks).

## B6 (0041–0048)
- F2 Q56 scholion 7 col 588A: ἀρετῆς dropped → **ACCEPT**: «the comeliness of virtue in fabrication, not in fact» (fit to the sentence as it stands).
- F5 Q58 col 597D καθαροῖς with λόγοις (plate-read; Latin *puris … rationibus*) → **ACCEPT**: «delighting in the principles in the spirit that are pure of every sensible thing».
- F7 Q59 col 605C–D, singular σε/σοι/σου in Gen 15:7, Ps 118:18, Ps 118:105 → **ACCEPT**: thou/thee/thy (verb forms to match).
- F6 Q58 scholion 15 col 601 ἀνεχομένης παραμυθεῖσθαι (logged in the cruces; Latin *neque … levare sustineat*) → **WILSON** → **RULED 2026-12-06: keep the printed construal; T [^2] extended (tq-046).**.
- Greek, plate-read by the coordinator: p0302.05 «(18)· εἰκότως» restored; p0291.09 Migne's lacuna dots «.....» restored (GREEK-PATCHES).

## B9 (0063–0068)
- Q65 col 757C «μὴ δεχομένη πέρας» (feminine: nature receives no bound) → **ACCEPT**: «…in God, who is one by nature, and will receive no bound, in him in whom there is no interval at all» (fit to the sentence).
- Q65 col 760C/D «κίνησιν [κένωσιν]» rendered «emptying» = the English follows Migne's bracket (no siglum, plate-read; deliberate in the cruces; Latin *evacuamus*) → **WILSON** → **RULED 2026-12-06: keep «emptying». RULE: an UNSIGNED bracket is the editor's own correction, not a manuscript variant; where the printed word does not construe and the Latin agrees with the bracket, the English may follow the bracket, with a T note.** (exception to the bracket rule, or «motion» + T note).
