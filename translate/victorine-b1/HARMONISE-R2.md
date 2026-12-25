# Harmonise R2: 11538 (B6), 11533 (B1), 11540 (B7), 11060 (B5), 11074 (B2), then all nine, 2026-12-24, Opus
All 17 chunks of round 2 read, Latin beside English. Then the § R1 rows and the new rows run by script over the nine works, with the hits read. 75 replacements: 64 in round 2, 11 in round 1's works. Word list: GLOSSARY § R2. Rulings (q) to (aa) applied. Nothing in `src/latin/`, `data/` or `scripts/` touched.

## 1. Sense corrected
| place | was | now | why |
|---|---|---|---|
| B6 1201C | "This heaven and earth, sea and air, this the circuit of the seasons ... does not cease to fulfill" | "This it is that heaven and earth, sea and air, and this circuit of the seasons ... do not cease to fulfill" | *hoc* is the object of *implere* |
| B6 1203B | "For neither is he, leaping ... taken without a wound" | "For he who leaps ... is not taken without a wound" | the negation could not be followed |
| B6 1203D | "is seen by those who love him with either eye, but with the one he is wounded" | "is seen by those who love him, and with both eyes, but with the one he is wounded" | *oculo utroque*; "with either eye" fell to "love" |
| B6 1202D | "to think of nothing of punishment" | "to think of no pain" | what the lover suffers; crux |
| B6 1202D | "which he has conferred ... that he has kept back" | "that lover has conferred ... that the lover has kept back" | two men called "he" |
| B6 1204C | "whom [cujus] neither ... divided in spirit" | "whose [cujus] spirits neither ... divided" | *animos* is the object |
| B6 1206A | "except when they cannot" | "except when he cannot" | one man; the bracket's *potest* |
| B6 1208B | "held together by love ... held by no other" | "held together" three times | one verb, *contineri*, and he argues from it |
| B7 1160C | "that obligation of it" | "that obligation of his" | *ejus* is the man's |
| B7 1162B | "yet he works this" | "yet he works this loosing" | it read as if God worked the obligation |
| B7 1163A-B | "the injury of the Creator" (twice) | "the injury done to the Creator" | it sounded like an injury that he does |
| B7 1167A | "in what way, and whose, sins they are able" | "in what way, and of whom, they are able ... the sins" | could not be read |
| B5 0413A | "the danger is foreseen, which has punishment" | "the fear, when the danger is foreseen, the fear that has punishment" | *qui* is the fear |
| B5 0407B | "it is dashed ... and she who" | "... and that which" | one subject, *conscientia* |
| B5 0410C | "gifts to your children" | "to your sons" | he argues from *filiis* |
| B5 0408D | "prick it" | "move it to compunction" | his next words are *per compunctionem* |

No error of polarity and no missing word was found in the five works.

## 2. Words settled (all nine)
- **Penitence** (rulings u, z): *poenitentia* "penitence", *poenitens* "penitent", *poenitere* "be penitent". One rule, so "repent" is gone: B1 (6 places), B3 0989A-B (4).
- **B3 0989A-B** is a small tract on sin and remission: *indulgentia* "pardon" (was "indulgence"), *mulctare* "penalize" (was "mulct"), as B7 and B1.
- *cruciare* torment, *torquere* torture (B6, B5) · *tristitia* sadness, *moeror* sorrow (B6, B8) · *omnipotens* omnipotent (B6, B7) · *mores* conduct (B6, B8, B9) · *sententia* "saying" of a prophet (B7, 3) · *voluntarius* voluntary (B7, 5) · *munus* present (B7, 3) · *salubris* wholesome (B6) · *flagitium* outrage, *luxuria* lust (B7) · *astringere* tie (B6, B8) · *mors turpissima* "most shameful" (B6, Wis 2:20) · *ad inferna* "to hell" (B7 1171D, as B1) · Matt 3:9 "raise up sons to Abraham" (B8, as B7).
- **(q)** *poena* in B5: kept as ruled; the crux says that it is one word. **(r)** *salus* 0412A: "wholeness", with a crux.
- **B8 and B6** share: Ps 76:3-4, Ps 115:3, Ps 118:20, Hos 11:4, Rom 8:35, Luke 24:32, Cant 5:6, Rev 2:17, Eccl 4:12, and the four heads (insuperable, insatiable, inseparable; B6 has *incessabiliter* "unceasingly" for *singularis*). Alike.
- Voices: Richard's piled clauses, Hugh's short sentences and the letter-writer's puns are left as the stints made them.

## 3. Checks, before / after (script; all nine)
- Frontmatter, paragraphs, `[n:]` (222), column anchors (376, order as the Latin), 34 speaker turns: unchanged.
- Markers: `[cj:]` 44 / 44 · `[var:]` 24 / 24 · `[sic:]` 13 / 13 · `[nt:]` 1 / 1. `[var:]` stands after the closing `*` in all nine.
- Negatives, English: 1365 / 1364. The one fewer is B6 1203A, *non potest non videre*, "cannot not see" to "cannot but see", as B5 0411A.
- Love words: counted column by column in all nine; every difference is an anchor inside a sentence, a word supplied for a pronoun, or *amarus*, *Amen*. No breach of § A.
- Vulgate lists of the five works run again on `clementine-flat.txt`: sound. Added: B6 1200B, Is 64:4 omits *Deus*. Corrected: B2's crux gave Rom 10:2 with *zelum*; our Vulgate file has *aemulationem*. No marker changed.
- `verify-english`: OK on all nine (B7 0004 ratio 1.63, a warning seen before).

## 4. For the coordinator
1. `data/citation-corrections.json`: B5 0408A, two locators (ruling t); not done, `data/` is not mine.
2. Abouts: B1, *veniale* is from *venia*, "pardon" · B5, kinship with 11063 · B6, PL 184.583-597, Peter Chrysologus quoted as Augustine (1199C, 1203A), Dumeige.
3. B6 1202D *poena* "pain" is my reading, a second exception beside ruling (q).
4. "Pardon" now stands for *venia*, *indulgere* and *ignoscere*. None of the nine sets two of them against each other, but the *De Trinitate* and Ark stints should watch for it.

## 5. Twelve passages to test on a blind reader
1. **B7 1171B**, "in both the obligation of punishment follows [cj:]": the print turns his proof round; does the reader get the argument with the marker?
2. **B7 1165B-D**, God looses conditionally, the priest entirely: who looses what, and on what condition.
3. **B7 1171C-1173A**, the patriarchs had charity and were still held: "not because it was eternal for them, but because it would have been".
4. **B7 1176B-D**, remit against forgive: does the distinction hold in English with "pardon" and "release" beside it?
5. **B1 1193A-D**, "by itself alone", "never due", "always due": the definitions must prove the difference; one word carries it.
6. **B6 1197A and 1200D-1201B**: three places where a *non* is wrong in the print; is each marker needed and right?
7. **B6 1200A**, "coveted to desire nothing [cj: *nonnisi*]": our conjecture against PL 184's *non visa*.
8. **B6 1203B-D**, the two eyes, the wound of God: newly reworded, and *neque enim* must keep its force.
9. **B5 0411D-0414A**, pain, then punishment, for one word; and "wholeness" for *salus*: is the argument whole?
10. **B2 0994D-0995A**, affections right and sincere, then "ignorance according to knowledge [cj:]": terse, and the conjecture moves a comma.
11. **B8 1213D-1215A**, the four degrees in human and in divine love: which is best and which worst, and "jealousy" at 1214A.
12. **B9 0967B-0968A**, rich and poor, wise and simple, "the latter ... the former", then the patched sentence at 0968A: who is who, and MAN and SOUL.
