# VICA7 blind read: reader B

Reader R-B. Scope: 11328/0000, then 11514 chunks 0017 down to 0000. Every line of every layer was read: verse, Clichtove's introductions, and `[cl:]` ↔ `[nt:]`. No sampling. No chunk was edited. All findings were formed blind.

**Logged or new.** After the findings were formed, the cruces could be checked only by a file-name grep on a key term (`grep -l` over `src/english/{11514,11328}/cruces-S*.md`). A later attempt to read the matching crux lines was refused by the session's permission classifier. So "term in cruces-Sn" below means only that the key Latin word appears in that crux file. It does **not** confirm that the crux addresses the same point. "New" means the term matched no crux file. The orchestrator should confirm each "term in" entry.

Classes: **neg** (a negation dropped, added or moved) · **err** (an error of sense or of who-does-what) · **migne** (a defect in Migne's printing) · **register** (a breach of LS1–LS12 or of a Pattern).

## Findings

### Higher priority (medium confidence or above)

| # | Where | Latin | English | Class | Fix | Conf. | Cruces |
|---|---|---|---|---|---|---|---|
| 1 | 0011 XXIV vv.180–182 `[1499B]` | *Nescit sancti nox obscurum: / Ut in poenis quid impurum / Fide tractet dubia.* | "The night of the saint knows no darkness: / So that in pains anything impure / He should handle with doubtful faith." | neg (scope) | The *ut* clause sits under *nescit*'s negation, but the English result clause reads as affirmative, as if the saint does handle the impure with doubtful faith. The next stanza's "Neque … daret" / "Nor …" presupposes a negative here (the 7a tell). Render it as "knows no darkness, such that … he should handle …", or make the negation carry over explicitly. | medium | term in S2/S3 |
| 2 | 0012 XXVI vv.154–158 `[1506A]` | *Non Astaroth illudere / Genti permisit miserae; // Nec fallere, nec laedere, / Nec laesis potest parcere.* | v.157 "Neither to deceive, nor to harm," | err / LS1 | The English hangs v.157's infinitives on *permisit* in the previous stanza. In the Latin they belong with *potest* in their own stanza. Fix: "He can neither deceive nor harm, / Nor spare the harmed." | medium | new |
| 3 | 0016 note XXXIII:9 | *cautelam bene **videndi*** | "the caution of **living** well" | err / Pattern 7a (silent repair to *vivendi*) | Render "of seeing well" and add a crux, unless the corrected printing governs under LS10. | medium | term in S4 |
| 4 | 0014 note XXX:45 (Ezek.) | *apparuit **nota** una* | "one **wheel**" | Pattern 7 (Scripture not as printed) | Carry *nota* and add a `[sic:]`/`[cj:]` crux for *rota*. | medium | term in S4 |
| 5 | 0009 note XX:82 (Zeph. 1) | ***Nox** Diei Domini amara* | "The **voice** of the Day of the Lord" | Pattern 7 (Scripture not as printed) | Same treatment as #4. | medium | term in S1/S3 |
| 6 | 0013 note XXVIII:11 | *non solum **facta** est* | "not only **false**" | Pattern 7 (silent repair to *falsa*) | Mark it with a crux. | medium | term in S3 |
| 7 | 0009 XIX vv.79–83 `[1483B]` | *Cujus preces, vitia, / Cujus nomen tristia, / Cujus odor, lilia, / Cujus vincunt labia* | "conquer(s)" is supplied on vv.79, 80 and 81 as well as v.82 | register (LS1/LS2/LS6) | Keep the gapping: "Whose prayers, vices, / Whose name, sorrows, / Whose odour, lilies, / Whose lips conquer". | medium | term in S2 |
| 8 | 0014 XXX intro | *quatuor animalia, hominem, leonem, bovem et **vitulum*** | carried literally | migne | An ox and a calf are listed where an eagle is required. Report only, with a crux. | medium | term in S4 |
| 9 | 0011 note XXIV:15 (Martial) | *pustula **surat*** | the Latin the English carries reads *surgat* | Pattern 7 (quoted Latin silently corrected) | Keep the printed form and add a `[sic:]`/crux. | medium | term in S3 |
| 10 | 0006 note XV:58 (end) | *Quamvis enim qui pronomen tantae significantiae est oratio, neque adeo accommodata …* | adds "could be referred to the antecedent *Domino*, yet the sentence is **not** of such great significance" | neg added / clause added | This is probably the ruled corrected-printing eye-skip. Confirm that s262 carries the missing clause and its *non*; if not, it is an added clause plus a negation. | medium (as a check) | term in S2 |
| 11 | 0000 note II:34 | *quod loco sepulturæ ejus postea sunt inventa* | "that **no** relics or traces of that sacred body were afterwards found" | neg added / clause added | The same class as #10: it fills a plate eye-skip. As printed, the Latin says the opposite (things *were* found). Confirm that the corrected printing carries it. | medium (as a check) | term in S1 |

### Lower priority (low or low–medium confidence)

| # | Where | Latin | English | Class | Fix | Conf. | Cruces |
|---|---|---|---|---|---|---|---|
| 12 | 0017 XXXVI vv.177–179 `[1533A]–[1534A]` | *Et futura praebeat, / Quae dedit praesentia.* | "And may she bestow the future, / Which she gave as present." | err | Clichtove's note XXXVI:67 reads "quae praesentia indulsit", that is, *she* who gave the present joys. Fix: "She who gave the present." The same note's English "as she has granted" softens *quae*. | low–med | term in S3/S4 |
| 13 | 0012 XXVI vv.163–164 | *Quanta fit ejus tortio, / Berith patet indicio* | "Berith makes plain by his disclosure" | err | *Patet* is intransitive. Fix: "Is plain by Berith's disclosure." | low–med | new |
| 14 | 0015 note XXXII:13 | *tanquam **Filius** … direxit* | "directed them as a son" | migne | Probably a misprint for *filios*. It contradicts *paterno affectu … eorum Pater*. Report and crux. | low–med | term in S2/S4 |
| 15 | 0014 note XXIX:12-13 | *sollicito **solvens** animo* | "turning over" | Pattern 7 (silent repair to *volvens*) | Crux. | low–med | term in S4 |
| 16 | 0011 note XXIV:31 | *Nemo **ascendit** lucernam* | "No man **lights**" | Pattern 7 (Scripture silently repaired to *accendit*) | Crux. | low–med | term in S3 |
| 17 | 0010 note XXII:1 (Virgil) | *rerum **dommos*** | the carried Latin reads *dominos* | Pattern 7 | Crux. | low–med | term in S3 |
| 18 | 0010 note XXII:1 (John 10) | ***Ergo** sum pastor bonus* | "I am the good shepherd" | Pattern 7 | Crux. | low–med | term in S3 |
| 19 | 0004 note XI:20-21 (John 10) | *» **Ergo** et Pater, unum sumus* | "I and the Father, we are one" | Pattern 7 (*Ergo*→*Ego*) | The same class as #18. Crux. | low–med | term in S2 |
| 20 | 0004 note XI:16 | *virtus et **pœnitentia*** | "virtue and **power**" | Pattern 7 (a real word silently repaired to *potentia*) | Crux. | low–med | term in S2/S3 |
| 21 | 0002 note V:25 | *prohibuit Abrahæ **ne** immolaret filium suum* | "forbade Abraham that he should **not** sacrifice his son" | neg (doubled) | In English, "forbade … not" can read as a command to sacrifice. Fix: "forbade Abraham to sacrifice his son". | low–med | term in S1 |
| 22 | 0001 IV vv.154–157 | *Viam praebet facilem / Cherubim, versatilem / (Ut Deus promiserat) / Amovendo gladium.* | "He offers an easy way / The cherub, by removing / (As God had promised) / The turning sword." | err (who-does-what, ambiguous) | Clichtove (IV:35) takes it as "the cherub's turning sword". The English "The cherub, by removing" reads as if the cherub is the one removing. Fix: "By removing the cherub's / … turning sword". | low–med | new |
| 23 | 0014 v.164 | *Quatuor fluminibus* (an appositional ablative to *his*) | "The four rivers." | err | Restore the ablative ("By the four rivers"). | low | new |
| 24 | 0012 note XXV:58-59 | *Cur igitur … non habitavit Spiritus sanctus* | "why … should not the Holy Spirit also have dwelt" | err (mood) | The indicative becomes modal. Defensible as rhetoric. | low | term in S2 |
| 25 | 0010 XXI v.59 | *aetate **praematura*** | "at an age past its time" | err (possible opposite) | Classical *praematurus* means "premature". An intensive *prae-* reading is possible. | low | new |
| 26 | 0003 IX vv.193–195 | *Cordis lustret tenebras, / Et carnis illecebras / Lux emissa coelitus.* | "May the darkness …, / … Be lightened by the light sent forth from heaven." | register (active→passive) | "May the light sent from heaven / Illumine the darkness of the heart …". | low | term in S1 |
| 27 | 0002 VI vv.185–186 | *Carnis delet opprobria / Caro peccati nescia.* | Lines swapped: "The flesh unknowing of sin / Blots out …". The `[nt:]` with lemma "Blots out the reproaches of the flesh" stands on the line "The flesh unknowing of sin". | register (LS1) | Harmless to the sense, but the note's lemma is detached from its line. | low | new |
| 28 | 0013 note XXVII:41 | *candida, **quoque** … sit index* | "so that" | silent repair to *quo* | Crux. | low | term in S2/S3 |
| 29 | 0012 note XXV:8 | *Area virga* (in a quoted gloss) | "the golden rod" | silent repair to *aurea* | Crux. | low | term in S1/S3/S4 |
| 30 | 0011 note XXIII:10 | lemma ***Itidem** saga* | lemma "The same" (the verse's *Iidem*) | register (LS9: the lemma's own words) | Render the lemma as printed. | low | term in S3 |
| 31 | 0008 XVIII vv.188–190 | *Mundi vincit sapientes / Dei sapientia* | "The wise of the world overcomes / The wisdom of God" | err (ambiguity) | "The wisdom of God / Overcomes the wise of the world". | low | new |
| 32 | 0009 XX:71, XVII:58; 0001 III:5; 0002 VI:5 | quoted Latin verse (hymns, Claudian) | rendered into English | register (consistency) | Elsewhere quoted Latin verse is kept in Latin with a gloss. Choose one convention. | low | new |
| 33 | 0008 / 0012 | *pigmentum* | "balm" (0008) / "spice" (0012) | register (LS12 consistency) | Harmonise. | low | term in S2/S3 |
| 34 | 0017 v.140 | *Muta …* | "Mute renders and silent" | register (LS2 word order) | Use plain order. | low | term in S2/S4 |
| 35 | 0013 vv.170–172 | — | "The cross presignifies that exalted / Is Christ" | register (LS2) | Use plain order. | low | term in S3/S4 |
| 36 | 0017 note XXXVI:8-9 | lemma prints *non femina*; verse *feminina* | the English lemma follows the verse | migne | Report only. | low | term in S4 |
| 37 | 11328/0000 note p9 | *enerabili abbati* | "venerable" (no marker) | Pattern 7 (non-word) | Possibly a corrected-printing case. | low | term in 11328 S1 |

**Silent repairs of non-words** (Pattern 7, low confidence; each wants at most a crux):

| Chunk | Note | Printed | Rendered as | Cruces |
|---|---|---|---|---|
| 0016 | XXXIII:9 | *scripsis* | "writings" | term in S4 |
| 0016 | XXXIII:49 | *protecto* | "indeed" | term in S4 |
| 0016 | XXXIV:32 | *ei* | "and" | — |
| 0012 | XXVI:25 | *victute*, *iberatus* | silent | term in S3 |
| 0011 | — | *superstionum* | silent | term in S3 |
| 0009 | XX:71 | *deceptam* | "plucked" | term in S3 |
| 0009 | — | *agui*, *irrationem*, *pariem* | silent | — |
| 0007 | — | *tumultum* | "tomb" | term in S2 |
| 0004 | XI:38-39 | *affectus* | "effects" | term in S2 |
| 0003 | VII:16 | *contendens* | "crushing" | term in S1 |
| 0003 | VII:24 | *tota sunt nigra* | "all his black" | term in S1 |
| 0003 | VII:27 | *apte conceptum* | "before his conception" | term in S1 |
| 0003 | VII:30 | *peuetral* | — | — |
| 0002 | VI:33 | *conformavit* | "strengthened" | term in S1 |
| 0001 | III:28 | *in arca* | "threshing-floor" | term in S1/S3/S4 |

## Clean chunks

| Chunk | Contents | Verdict |
|---|---|---|
| **0007** | XVI Agnes | Clean. One minor silent repair: *tumultum*. |
| **0005** | XII–XIII Dedication | Clean. LS7 is honoured in XII:1, "To the daughters". |
| **0008** | XVII Vincent, XVIII Conversion of Paul | Clean except low items #31 and #33. |
| **0000** | I Stephen, II John | Clean apart from the eye-skip check (#11). |
| **11328/0000** | *Epitaphium* | Clean apart from the non-word #37. |

Chunks 0003 and 0004 are clean apart from low items and silent repairs. No negation or sense defect was found in either.

## Rejected candidates

- **0015 v.208** *Consummatur gladio*, against note 64's "not with the sword". This is the author's or annotator's own inconsistency, not ours.
- **0012 note XXV:37** *in quo ipse **regum** sedere* → "the King of kings". This is the ruled corrected-printing eye-skip.
- **0001 intro** *laeta* → "glad" `[cj: laesa]`. It is handled by its marker, and the sense of the marker is right.
- **0001 III vv.73–77** *virgo … Sicca* `[cj: virga]`. Handled.
- **0003 VIII v.121** *aestiva* `[cj: festiva]`. Handled.
- **0002 note VI:33.** The English supplies "by the glory of the consummated resurrection. The very flesh of Christ also". This is the ruled corrected-printing eye-skip, and no negation is involved.
- **0004 note XI:40**, *Nihilo secius*. "None the less" is correct; it is not a negation.
- **0004 note X:31**, *Nullum … quod non* → "no … which is not". Correct.
- **0003 note VIII:41**, *deliget* → "choose". This reads *deligo*, which is correct, not *diligo*.
- **0000 vv.174–176**, *Invitatur ab amico / Convivari*. The English reorders the lines; the sense is intact.
- **0003 VIII vv.130–131**, *Sub una … Fide*. "Faith" moves up a line; the sense is intact.
- Markers, the ⟦s⟧ sentence stamps and `[cj:]`/`[sic:]` placement are not this reader's subject. None makes the English say what the Latin does not.

## Negation table

The counts are per chunk and per layer, Latin / English: verse; intro = lines over 150 characters; notes = text after `[cl:`/`[nt:`. Every mismatch was inspected line by line with `negl.py`.

| Chunk | Verse | Intro | Notes | Explanation of mismatches |
|---|---|---|---|---|
| 0017 | 8/8 | 0/0 | 15/15 | — |
| 0016 | 8/7 | 2/2 | 17/17 | *nescius* → "ignorant" |
| 0015 | 4/5 | 0/0 | 10/10 | "not beaten back" (*irreverberata*) |
| 0014 | 1/0 | 1/1 | 3/4 | *ne* → "lest"; *annihilat* → "brings to nothing" |
| 0013 | 13/13 | 4/5 | 38/40 | *haud dubie* → "without doubt"; *imo* → "nay" |
| 0012 | 16/15 | 0/0 | 24/23 | *nisi* → "except"; *nonnulli* → "some" |
| 0011 | 17/18 | 1/1 | 23/19 | *Nescit* → "knows no" (but see finding #1); *ne* → "lest"; *nisi* → "but"; Latin quotations kept in Latin |
| 0010 | 8/9 | 2/1 | 17/16 | *nihilosecius* → "nevertheless"; *nisi* → "unless" |
| 0009 | 21/20 | 0/0 | 30/32 | *quinimo*/*imo* → "nay"; *ne* → "lest" |
| 0008 | 10/10 | 3/3 | 13/10 | Latin verse quoted and kept in Latin; *ne* → "lest" |
| 0007 | 3/4 | 1/1 | 5/7 | *nescit* → "knows not"; "nay" |
| 0006 | 3/3 | 2/2 | 9/9 | Equal counts, but XV:58's added "not" is offset (finding #10) |
| 0005 | 2/2 | 4/4 | 32/32 | — |
| 0004 | 21/20 | 4/4 | 32/34 | *nequitiam* is not a negation; XI:34 *exors* → "without part"; XI:40 *Nihilo secius* |
| 0003 | 19/19 | 0/1 | 36/33 | intro *indubitato* → "without doubt"; VII:42 *nequando* → "lest"; VIII:57 *Ne* → "Lest"; *nequitiarum* is not a negation |
| 0002 | 3/2 | 1/0 | 11/14 | v.186 *nescia* → "unknowing"; intro *Nonnunquam* → "Sometimes"; V:25 *ne* → "not" (finding #21); *imo* → "nay"; VI:29 *expers* → "without" |
| 0001 | 5/5 | 2/2 | 19/23 | III:13 *absque* ×2 → "without"; III:34 *quinimo* → "nay"; IV:1 *interminabilem* → "without end" |
| 0000 | 6/9 | 4/3 | 20/21 | *Imo* → "Nay"; *nesciam* → "knew no man"; *nonnunquam* → "now and then"; *nonnullis* → "some"; *quinimo* → "nay"; *sine* → "without"; II:34's added "no" (finding #11) |
| 11328/0000 | 1/1 | 0/0 | 0/0 | — |

Every mismatch is explained. The only negation defects of substance are findings **#1** (scope, 0011), **#10** and **#11** (a negation supplied with an eye-skip clause; confirm against the corrected printing), and **#21** (a doubled negation in the English).
