# HARMONISE H4: C5 = 11082, Hugh, *De sacramentis*, chunks 0118-0172 and 0000-0002, 0074-0076 (2026-12-26, Opus)
Read whole, Latin beside English, in order: 0477C-0618B (Book II, parts 10 to 18), the preface, the prologue of Book II, all lists and tables. Read also: § R16, H1's report, WORK-NOTES, the cruces of S109-S119. Each of these eleven cruces files has a closing section HARMONISE R16 with the columns. Rows added to § R16 under "H4". H2 and H3 had not reported when I finished.

## 1. H1's list for H4, carried out
| change | places |
|---|---|
| *remunerare* recompense | 16 (13 of them in 561D-562A) |
| *mereri* | 527B, 560A merit; 575D deserve |
| "wish" for "will to" that only wishes | 27, more than H1 listed: also 492A, 492D, 501D, 522B, 528B, 532D, 533D, 534B, 576C, 603C |
| *mirabilia* wonderful things · "mayest" · *praedestinati* predestined | 2 · 4 · 9 |
| *existimare* suppose | 594D, 597A, 602D (614D was right) |
| *praecipere* command · *potestas* power | 537D, and 548A · 486D |
| "we will" for "we shall" (also "I shall", "I should") | 14, less Scripture and questions |
| verses: Matt. 19:12, Exod. 20:17, Rom. 5:5 | 501C, 546C, 547D. Ecclus. 31:9 is counted above; 612B was right |

## 2. Sense mended
- **587A** was "the same Paul is shown to have called darknesses", is "that same thing Paul is shown to have called darknesses" (*idem* is the object).
- 508C was "he has lost his own debt in him", is "he has lost in him what was due to himself".
- 546A was "because he cherishes that he does well, and because this man cherishes he does ill" (no sense), is "that because that man cherishes he does well, and because this man ...".
- 564B was "The evil God willed to be judged", is "Evil works God willed to be judged".
**No sentence was found that said the reverse of the Latin.** No negative lost.
Reordered or reworded, sense unchanged: 480C, 486B, 487A (two), 488B, 489C, 497A, 507A, 509C (two), 509D, 515B, 545A, 549B, 555D, 567D. Stops changed for a semicolon where a clause hung: 493A, 502C, 506B.

## 3. Markers
Before 133 (76 `[cj:]`, 46 `[sic:]`, 11 `[var:]`), now 86 (75, 0, 11); the lists have 3 `[cj:]` besides, unchanged.
**Out, 47: every `[sic:]`, and `[cj:]` 550B *erat*.** Non-words, parted words, turned letters, bare endings, and six true words that cannot be construed where they stand (481C *aut*, 546D *perfecto*, 549A *ego*, 573B *his*, 594B *ipsis*, 596A *coelo*). H1 asked for a second look at *aut* and *ego*: neither gives another sense, both clauses fail. **In: none.**
Glosses reworded, or the marker moved to its own words, so that the gloss can stand in the sentence: 530B, 538D, 563A, 588C, 589C, 597A, 611A, 615C.
Weakest left: 504B, 508D (*se infideli*), 524D, 563A, 568A, 598B, 602C, 606A, 606D, 618B.

## 4. Tables
`tables.py`: 505 items, 505 heads, 402 agree, 103 known differences, **0 to look at**. While I worked H3 changed two heads, II.1.VI ("of what kind that soul was") and II.8.IX ("What kind of change"): the table (0075) follows, and `tables-exceptions.json` has the new II.1.VI. No head of mine changed its words (0124 and 0129 lost a marker in a heading). To be run again after H2 and H3.

## 5. Checks (script, before and after)
Frontmatter, paragraphs, column anchors, `[n:]`: the same in all 61 files. Question marks: the same but 0141, one more (539C). Negatives: the same but 0121, one more (487A "nor the exorcism"). Italics: 0129 and 0170, one pair fewer each, where a marker had cut an italic. Printed words of every `[cj:]` stand in the Latin. `node scripts/verify-english.mjs 11082` **OK, 173 chunks**.

## 6. Wrong locators in this range, as printed
481C (I Cor. I: 11:7) · 481C (Gen. II: 1:28) · 487D (I Cor. XI: II Cor.) · 516D (Matth. I: XIX) · 527D (Joan. XI: XIV) · 535C (I Cor. XI: XII) · 541D (Rom. VIII: not in Scripture) · 547D (Matth. I: XII) · 551B, 551D (Matth. XIX: IX) · 556D (Hebr. X, the first: VI) · 566B (Ezech. XXXI: Eccli.) · 567B (ibid.: points to nothing) · 568C (I Cor. II: XI) · 579D (Psalm. CXXVIII: CXXXVIII) · 592B (I Cor. VI: VII) · 599A (Joan. IV: XIV) · 604B (Sap. XV: IX) · 614B (Apoc. XX: I). From the stints' lists, not tested again.

## 7. For the coordinator
1. **Heads, *modis*:** nine have "manners"; I.5.XXVIII (178D-179C) and II.2.VIII have "ways" for the same *quot modis, quatuor modis*. Outside my range. I would write "manners" in both, head and table. (P.IV and I.2.XXII have adverbs, *tripliciter, dupliciter*: "ways" is right there.)
2. **Heads, *supradictorum*:** "the things said above" (I.1.XIX, I.3.XXX, II.17.XVI); I.10.VIII "what has been said above" and II.5.III "the aforesaid things" are H2's and H3's. If they change, the tables must follow.
3. The last sentence of the book has "we will" by § R16 E; S118 had "we shall". Yes or no?
4. 503A *quae manifeste falsa sunt*: S110's question, still a crux only. I agree.
5. 508D, 562A, 562B: Migne's own brackets, to be looked at on the built page.

## 8. Not done
The plate was not opened: no new marker was set · shared matter with the live works was not compared again; the stints did it · the wrong locators were not tested again · `ABOUT-RAW.md` rests on heads, lists and cruces for 0039-0073 and 0077-0117, and says what H2 and H3 should add.
