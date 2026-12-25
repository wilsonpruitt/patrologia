# Victorine tier B, fourth run: stint brief (2026-12-25). Binds S13, S14, S15 (Opus). 11544, Richard, *De statu interioris hominis*
Wilson's go: 2026-12-25. Work folder `translate/victorine-b4/`.
**First read `data/briefs/VICB1-STINT-BRIEF.md`: all of it binds** (the part "By work" and the lists of S1-S6 excepted), with these changes:

- **Read:** `translate/victorine-b4/RUN.md`, `SETUP.md`, your row in `STINTS.tsv`, your `FLAGS-S<N>.tsv`, `CENSUS.md` (c wrong locators, e Isaiah, f terms), `PAGE-MAP.tsv` · `translate/victorine-b1/GLOSSARY.md` §§ A, R1, R2, R3, R4 (the later over the earlier) · for Richard's voice as harmonised `src/english/11541/0000.md`, `src/english/11540/0001.md` (*culpa, reatus, poena*), and two chunks of `src/english/11535/` · the rest of 11544's Latin outside your stint, once, quickly: the argument is one.
- **Files:** `src/english/11544/NNNN.md`, `cruces-S<N>.md`, `data/briefs/11544-PLATE-READS-S<N>.json`, `11544-PENDING-TEI-PATCHES-S<N>.md`, `translate/victorine-b4/reports/S<N>.md`. The Latin is not stamped: no ⟦s⟧ or ⟦p⟧ ids; paragraphs and heads one for one.
- **Images** `raw/scans/victorine-b4/<copy>/c<odd>.png`: `s262` (1855; our file follows it) first and whole, `u0196` (1880, the cleanest) beside it. Setup compared words and letters with s262, not punctuation: a comma that changes the sense is yours to catch. The V rows of FLAGS are nearly all halves of hyphenated words; look only at those where the other reading is a real word that would change the sense, and list those.
- Migne's own non-words (*corrutionis, modom, laborovi, eleo*): `[sic:]` after you have seen them. Real words that mislead (*nominis* for *hominis*, *novam* for *nonam*, *in poenitenti* for *in praesenti*, *ambigui caliginem*): `[cj: *printed*; read *better*, "gloss"]`, if the sense needs it, reason in the crux. The form must be exactly that, with "; read *...*".

## The argument, and the words that carry it
The verse is Isa. 1:5-6; the whole book divides it. Head = free choice, heart = counsel, foot = carnal desire; three vices, three sins, three remedies; three oils. Every term must stay one word from first chapter to last, or the scheme is lost. **Provisional; keep them unless a sentence cannot bear it, ⚑ under TERMS if so; a word already ruled in the GLOSSARY wins over this list, and say so:**

| Latin | English |
|---|---|
| *Omne caput languidum, et omne cor moerens* | "Every head is languid, and every heart mourning" |
| *a planta pedis usque ad verticem non est in eo sanitas* | "from the sole of the foot to the crown there is no soundness in him" |
| *Vulnus, et livor, et plaga tumens, non est circumligata, nec curata medicamine, neque fota oleo* | "Wound and bruise and swelling sore, it is not bound up, nor treated with medicine, nor soothed with oil" |
| *vulnus · livor · plaga (tumens)* | wound · bruise · (swelling) sore; *plaga* "blow" only where he means the stroke itself |
| *languor, languidus · dolor · moeror, moerens · morbus · aegritudo* | languor, languid · pain (of body), sorrow (of mind) · mourning · disease · sickness |
| *sanitas · sanare · curare · fovere · circumligare · ligamentum · medicamen(tum) · oleum* | soundness · heal · treat · soothe · bind up · bandage · medicine · oil |
| *impotentia · infirmitas · ignorantia · error · concupiscentia · malitia, malignitas* | powerlessness · weakness · ignorance · error · concupiscence · malice, malignity |
| *liberum arbitrium · arbitrium · consilium · deliberatio · discretio · judicium* | free choice · choice · counsel · deliberation · discernment (GLOSSARY) · judgment |
| *desiderium carnale · appetitus · affectus · voluntas · consensus · intentio* | carnal desire · appetite · affection · will · consent · intention |
| *vitium · peccatum · culpa · reatus · poena* | vice · sin · fault · guilt · punishment (GLOSSARY R2) |
| *institutio · comminatio · promissio* | instruction? precept? (S15 settles; S13 uses it for the prologue) · threat · promise |
| *integritas · corruptio · status* | wholeness · corruption · state |
| *spiritus animalis · naturalis · vitalis* | animal · natural · vital spirit |

The Isaiah verse stands about 35 times, whole and in pieces: word it alike each time, following the printed Latin where a word varies (*nec / neque*). **S13 owns the wording of the verse and of the prologue's terms, S15 owns the remedies;** if the other's file is on disk, follow it; if not, use the table.
- Richard argues in linked questions with *quaeso* ("I pray thee"), rhymed clauses, and *ergo* after *ergo*: keep the links, the rhythm, the pairs. The friend and the reader are *tu*: "thou".
- His chapter rubrics are translated in the `## ` heads: "CHAPTER V. *On the weakness of carnal desire.*" (*De* = "On"); TRACTATUS PRIMUS "FIRST TRACTATE", SECUNDUS "SECOND TRACTATE", III "THIRD TRACTATE"; check how 11540 and 11535 render CAPUT and follow them if they differ. Title: DE STATU INTERIORIS HOMINIS "ON THE STATE OF THE INNER MAN" (*interior homo* "inner man" everywhere).
- Distinctions of negatives are the argument here (*non posse, posse non, non posse non; nec velle nec posse*): 500 negatives in the work; count both sides per chunk and read each again against the Latin alone.
- Wrong printed locators: keep as printed, and list the right one in the crux with its column (CENSUS c has eight; find any others).
- ⛔ A modern English translation is in print (2013) and a French one exists: never consult, recall or quote either.

## At the end
As in the VICB1 brief: `## TERMS`, report, final reply at most 40 lines. Run `node scripts/verify-english.mjs 11544` for your own chunks' errors (missing chunks of the others are expected). Finish the whole range.
