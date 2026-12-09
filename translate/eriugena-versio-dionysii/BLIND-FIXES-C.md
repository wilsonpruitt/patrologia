# BLIND FIXES C — E8, Eriugena *Versio operum S. Dionysii* (9184), chunks 0030–0048, 2026-12-09

Report: `data/briefs/E8-BLIND-READ-C.md` (28 findings). Applied to `src/english/9184/0030–0048.md` and the matching `cruces-S6/S7/S8/S9.md` lines. Each finding was checked against `src/latin/9184/` and, where E16/E19 was at stake, `src/greek/dionysius-*`. Binding: `RUN.md` «Blind reads DONE … coordinator rulings» items 1–8, `CARD.md`, `GLOSSARY.md` §§ R1–R7-c, `translation-style.md` E14–E28. Decisions: APPLY / APPLY-MOD / REJECT. The Latin was not touched; no stamp was moved (one stray duplicate removed, F28); mark-sentences and the injectors were not run.

## Negation findings (first, ruling 2)

- **F4** 1141D *Non igitur neque in angelis est malum*; 1143B *Non igitur neque in daemonibus, neque in nobis malum* → **APPLY**: "Not, then, in the angels either is evil"; "Not, then, either in demons or in us [is] evil as ὂν evil". *non … neque* is one denial (the Graecism for οὐκ ἄρα οὐδέ: Migne's Greek ἄρα οὐδὲ ἐν ἀγγέλοις ἐστὶ τὸ κακόν), and English "Not … neither" reads as a cancelling double negative, which asserts the opposite. The sentence stays negative; *neque* is carried as "either" (and at 1143B the *neque … neque* pair as "either … or" under the one "Not"). Word count of English negations in 0032: −3 (1141D "neither" → "either"; 1143B "neither … nor" → "either … or"); polarity unchanged, as the Latin.
- **F7** 1146A *Non omnino enim malum, vacat malum* → **APPLY**: "For evil [is] not at all; evil is void, …". *non … omnino* bears "not wholly" and "not at all" (E6 F11); Migne's Οὐδαμοῦ γὰρ τὸ κακόν chooses "not at all" (E16). *malum* is the subject; the supplied "[it is]" falls. Negation count unchanged; the standing 1146A polarity `[gr:]` (on *secundum virtutem*) is unchanged and still true.
- **F16** 1166C *secundum quam non discimus adhuc pugnare* → **APPLY**: "according to which we no longer learn to fight". The Latin negates *discimus*; "learn no longer to fight" was the scope of μεμαθήκαμεν μηκέτι πολεμεῖν. Negation count unchanged.
- **F27** 1194C *Tempore jam longo Roma misella fores* → **APPLY-MOD**: "Long since, Rome, thou wouldst be a poor wretch." The bracketed "[no more]" supplied a negation the Latin does not have (E15); *misella* is the predicate. "a poor wretch" keeps the diminutive's pity in one noun (reader: "a poor wretched thing"). Negation count in 0048: −1, the Latin line having none.

## Errors

- **F10** 1159C *et hoc passione et inertia et privatione redimit* → **APPLY**: "it redeems this too from passion and inertia and privation". Ablative of separation, as the English's own *casu redimentem* "from the fall" one sentence earlier; "by passion" made passion the instrument.
- **F20** 1188B *in chasmate et cum serpentibus mansionem commutare ejus, quae est cum Deo* → **APPLY**: "to take a dwelling in the *chasma* and with serpents in exchange for that which is with God and the best and humane angels". The genitive *ejus quae …* is the thing given up (ἀνταλλάξασθαι τὴν … μονὴν τῆς μετὰ Θεοῦ agrees); English "exchange X for Y" reversed the rebuke (= E6 F22).
- **F26** 1194B *Subdita nunc servis heu! male Roma ruis* → **APPLY**: "Subject now to slaves, alas! wretchedly, Rome, thou fallest." "fallest ill" is the English idiom for sickness; *male ruis* is ruin.

## `[gr:]`

- **F2** 1131C *quia Deus est sol et Creator … proprie procurat* → **APPLY-MOD** (ruling 5): `[gr:]` withdrawn; "that the sun is God and Creator of this totality, [and] properly takes care of [1131C] the manifest world". *Deus est sol* construes either way and θεὸς ὢν ὁ ἥλιος chooses the sun as subject (E16), so neither E19 test fires. "[and]" supplied for the asyndeton *est … procurat* (reader: "and" unbracketed). Cruces S6 row 1131C marked "considered, not fired".
- **F5** 1141A *ex alio principio et causa erit et bonum malum* → **APPLY** (ruling 5): `[gr:]` withdrawn; "from another principle and cause will be both the good [and] evil." Asyndetic *et bonum malum* is honest Latin; καὶ τὸ ἀγαθὸν καὶ τὸ κακόν chooses it. Cruces S6 row 1141A marked "considered, not fired".
- **F11** 1160C *Nusquam enim invenies parvi formam non participans* → **APPLY** (the `[gr:]` option, ruling 5, which cites it as "C F12 *participans*"): English kept ("For nowhere wilt thou find the form of the small not partaking."), new `[gr: Migne's Greek οὐδαμῇ γὰρ εὑρήσεις τὴν τοῦ σμικροῦ ἰδέαν ἀμέθεκτον, "for nowhere wilt thou find the small's aspect unpartakable": *participans*, "partaking", is nominative and agrees with nothing in the clause, so that it does not construe; the Greek has the aspect itself not partaken of]`. E17 (does not construe). Greek checked verbatim in `src/greek/dionysius-de-divinis-nominibus/` (PG 912A); gloss after our Dionysius English ("the aspect of the small unpartakable") without copying the sentence. New cruces row in S7.
- **F15** 0039–0048 ‹ › round the Greek → **APPLY** (ruling 5): Greek bare in every `[gr:]`. 174 pairs removed by script (0039 8, 0040 18, 0041 4, 0042 15, 0043 25, 0044 18, 0045 12, 0046 39, 0047 25, 0048 10), all inside `[gr:]` (one at 0046 is "Migne's Greek prints ‹…›"); none remain in 0030–0048. The cruces rows of S8/S9 keep their ‹ › as a record (noted in each file).

## Glossary

- **F1** *status* → **APPLY** (R7 "standing"): 0030 1133B "all standings and motions", 1133D "For it is standing to all things and motion, above every standing and every motion", "above every standing and motion", 1134A "every standing and motion"; 0039 1164A–B "the standing of time" and in the 1164A `[gr:]` gloss (*statum*, "standing"); 0045 1179C "irreprehensible standing", 1180A "power and standing". Left: 0030 1133C "granting its unerring [state]" — a supplied word for *inerrabile suum*, not *status*.
- **F17** *supercollocare* → **APPLY** (R1 "superplace"): 1168D "is he superplaced above"; 1177A "superplaced above mind and essence". No "supercollocat-" remains in E8.

## Note

- **F25** 1193C/1194A NOTA a (Otloh colophon) → **APPLY-MOD** (ruling 6): "You (qu·que), who read, pardon for me (posc· pe·at·s)." Floss's note translated as printed: our remarks "a letter broken" and "letters broken in both copies" leave the `[nt:]` for cruces S9 (line 133 amended); the broken Latin words stay; the ellipsis, which stood for nothing in the Latin, goes. No reading supplied (*posc[ite]*, *pe[cc]at[i]s* not guessed into the note).

## Weak

- **F3** 1136B *redeuntem semetipso* → **APPLY**: "returning in itself" (ablative; ἀνεκφοίτητον ἑαυτοῦ supports).
- **F6** 1142C *et salvante eis perfectionem virtute infirmitas* → **APPLY-MOD**: "and infirmity in the power saving perfection for them". Ablative of respect, chosen by τῆς σωζούσης … δυνάμεως ἀσθένεια; "for them" keeps *eis* (reader: "their perfection").
- **F8** 1145A *numquid unde virtutes?* → **REJECT**. s8's "[Is it] also made …?" does not render *numquid* by a word either: the bracket supplies the missing *est*, and the particle is carried in both sentences by the question form. The two are consistent; the standing `[gr:]` already names *numquid* for each μή.
- **F9** 1156A *et ab omnibus est super omnia, secundum superessentiale absoluta* → **APPLY-MOD**: "and is above all [things], absolved from all according to the superessential". The bracketed "[things]" kept.
- **F12** 1160C *inacceptibilis magnitudinis* → **APPLY**: "the unreceivable magnitude" (single site; modern "unacceptable" misleads).
- **F13** 1164B *eloquia inconversibilia sequentes* → **APPLY**: "following the most precious, inconvertible oracles" (adjective; "inconvertible" as elsewhere).
- **F14** 1163D *in semper movendo manentem* → **APPLY**: "abiding of himself in ever moving" (active gerund; E14).
- **F18** 1174A *per id quod melius est intellectus, et nihil cognoscendum super animum sic cognoscentium* → **APPLY-MOD**: "and [through] cognising nothing, above the mind of those so cognising." *per* + gerund continued from *per id quod melius est*; τῷ μηδὲν γινώσκειν, ὑπὲρ νοῦν γινώσκων chooses it. "[through]" bracketed since *per* is printed once. "nothing" kept; no negation change.
- **F19** 1178C (Ep. V) → **APPLY**: "…in which God is said to dwell, it being invisible on account of supereminent clarity, and the same inaccessible through the superexcellence of the superessential manation of lights. In this comes to be everyone worthy …". The ablative absolutes close the Latin's s1; *In hoc* opens s2.
- **F21** 1187A *et non relinquere admonitum* → **APPLY**: "and not to leave off admonition" (*admonitus*, noun; μὴ διαλιπεῖν νουθετοῦντα chooses). Negation unchanged.
- **F22** 1190A *sic cognata hujusmodi genuit velamina* → **APPLY**: "so [it] begot such kindred veils" (active; E14).
- **F23** 1191C *quibus … tradit* → **APPLY**: "to which the most wise Paul, receiving from wisdom, hands on" (dative; οἷς … μεταδίδωσι).
- **F24** 1192A *et non deficientibus epulis affluentia largiente et supermanante* → **APPLY-MOD**: "copiously to those coming forward, and, the affluence bestowing and super-flowing, with unfailing feasts." Ablative absolute, the affluence the agent; the Latin's *et*, dropped before, restored. "unfailing" for *non deficientibus* unchanged.
- **F28** 1194B second ⟦s1⟧ mid-line → **APPLY**: removed. With F26 the line no longer has a capital after "alas!", so the splitter's second sentence is gone too; the Latin twin has one marker.

## Sentence-end sites (ruling 7)

- **1132C (0030)** *ibi autem non. tanquam* → "nor there [good], but there not. As ὂν good to some, but not good to others: but as itself …". Cruces S6 line 112 (which recorded the comma) marked superseded.
- **1148D (0034)** *per seipsam ordinationem. et aliorum* → "ordering through itself. And of others, whatever …" (was ";"). Noted in cruces S7.

## Checks (script, `scratchpad/e8-bfixC/`; backups in `bak/`)

| chunk | neg text (before → after) | neg incl. notes | `[gr:]` | `[nt:]` | anchors | frontmatter |
|---|---|---|---|---|---|---|
| 0030 | 63 → 63 | 75 → 75 | 27 → 26 (F2) | 9 | same | same |
| 0032 | 105 → 102 (F4: −1 at 1141D, −2 at 1143B; polarity unchanged) | 134 → 131 | 17 → 16 (F5) | 2 | same | same |
| 0038 | 36 → 36 | 64 → 68 (the new F11 `[gr:]`: "nowhere", "not", "nothing", "not") | 13 → 14 (F11) | 2 | same | same |
| 0048 | 7 → 6 (F27: "[no more]" removed; the Latin line has no negation) | 14 → 13 | 10 | 2 | same | same |
| all other chunks 0031, 0033–0037, 0039–0047 | unchanged | unchanged | unchanged | unchanged | same | same |

Totals in range: `[gr:]` 274 → 273 (−2 withdrawn, +1 added); `[nt:]` 70 unchanged. Stamps: ⟦p⟧ unchanged everywhere; ⟦s⟧ 0048 18 → 17 (F28 only). `node scripts/verify-english.mjs 9184`: **verify OK, 49 chunks** (48 em-dashes noted only).

## Counts

28 findings: **APPLY 20, APPLY-MOD 7, REJECT 1.**
err 3: APPLY 3 (F10, F20, F26) · neg 4: APPLY 3 (F4, F7, F16), MOD 1 (F27) · gr 4: APPLY 3 (F5, F11, F15), MOD 1 (F2) · gloss 2: APPLY 2 (F1, F17) · note 1: MOD 1 (F25) · weak 14: APPLY 9 (F3, F12, F13, F14, F19, F21, F22, F23, F28), MOD 4 (F6, F9, F18, F24), REJECT 1 (F8).

## For the coordinator

- Ruling 5 cites "C F12 *participans*"; in the report it is F11 (F12 is *inacceptibilis*). Both applied.
- Sentence boundaries changed for alignment: 0030 (1132C), 0034 (1148D) and 0044 (1178C, F19) gain an English full stop; 0048 verse 2 loses its stray inner mark. All sit inside paragraph-level stamps or one-line verses; `align-sentences --write` will see them.
- S6's `[gr:]` header count (64) and S8/S9 rows keep their old form; each file now ends with an "E8 blind fix C" section that supersedes.
