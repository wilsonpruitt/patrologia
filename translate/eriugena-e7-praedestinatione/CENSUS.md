# CENSUS: E7, Eriugena's *De divina praedestinatione* (idno 9179), setup 2026-12-09

**MECHANICAL CENSUS.** Regex counts over `src/latin/9179/*.md` (31 chunks, cols 347-440A), case-folded, no lemmatiser. A stem hit is an occurrence of a form, not proof of a sense; some stems over-collect (*grati-* also hits *gratis*, *natur-* hits *naturalis*, *pecc-* hits *peccatum, peccare, peccator*). **Every row is "to confirm at the stint".** Two count columns: **body** = Praefatio, Capitula I-XIX and Epilogus (Eriugena's own text, about 28.5K alphabetic words) and **Monitum** = the editor's *Monitum ad lectorem* (2,755 w, not Eriugena; it quotes Prudentius, Florus and the councils, so its counts for the controversy words are inflated). Headings, anchors and Floss's apparatus (which is not in the chunks) are excluded.

**Class A, so no Greek layer, no E14-E28 and no `[gr:]`.** Authority order: `translation-style.md` E1-E13 (+ E4 fixed vocabulary, E23 *logos*), then `translate/eriugena-e3-ierarchia/GLOSSARY.md` (**the nearest precedent: Eriugena's own Latin with Floss's apparatus; it governs wherever it already rules a word**), then `translate/eriugena-e1-mystica/BLIND-FIXES.md`. This text has none of the Dionysian vocabulary (no *hierarchia*, *thearchia*, *theophania*), so the E3 GLOSSARY applies only to the shared general words (section 2).

## 1. The controversy vocabulary (the seed `GLOSSARY.md` draws on this table)

| Latin term (stem) | body | Monitum | note |
|---|---|---|---|

| praedestin* | 467 | 8 | *praedestinatio* 231 (noun), the rest verb or participle; the topic word; 0 in Cap. VI, VII and XIX, 2 each in Cap. I and XVI; densest in XI-XII, XIV-XV, XVIII (47-59 each) and III (45) |
| praescien* / praescire / praescius | 168 | 3 | Cap. II, V, IX-XII, XIV-XV carry it |
| gratia | 101 | 10 | over-collects slightly (*gratis*); 0 in Cap. VI, VII, IX and the Epilogus; Cap. IV (37) is the grace chapter |
| liberum arbitrium / liber arbitrium | 73 | 0 | counts the stem *arbitri-*; Cap. IV (32), V (15), VIII (13) |
| voluntas / voluntarius | 222 | 5 | Cap. VIII 58, II 29, IV 29, V 24, VI 19, XVI 17 |
| poena | 120 | 4 |  |
| supplicium | 32 | 2 |  |
| peccatum / peccare / peccator | 258 | 8 | Cap. V 67, XVI 49, XV 27, VIII 20 |
| natura | 208 | 12 | Cap. XVI 46, VIII 38, II 19, V 11 |
| substantia / substantialiter | 85 | 1 | Cap. VIII 20, XVI 16, II 10 (*substantialiter* 13 in all) |
| essentia / essentialiter | 33 | 0 | Cap. III 9, II 5, XV 5 |
| unitas / una / unum (unit*) | 17 | 1 |  |
| mors / mortem / mortis | 76 | 1 |  |
| malum / mala | 84 | 4 |  |
| bonum / bona | 143 | 2 |  |
| electi / electio | 88 | 2 | Cap. XI-XIV |
| reprobi / reprobatio | 18 | 0 |  |
| damnatio / damnare | 24 | 2 |  |
| justitia / justus | 128 | 5 |  |
| misericordia | 16 | 0 |  |
| necessitas / necesse | 106 | 3 |  |
| ignis (aeternus) | 24 | 5 | Cap. XIX; recount at the stint |
| aeternus / aeternitas | 88 | 6 |  |
| duplex / dupla / gemina / bipertita | 65 | 2 | the polemic terms (Gottschalk's *gemina*, *bipertita*, *dupla*, *triplam*): *gemin-* 24, *biperti-* 15, *dupl-* 24 |
| ratio / ratiocinatio | 145 | 7 |  |
| auctoritas | 21 | 8 |  |
| definitio / definire / diffinire | 40 | 1 | both spellings occur; the plate's VL prints *diffinio*, *diffinitur* (n237) |
| praeparatio / praeparare | 48 | 1 | the Augustinian *gratiae praeparatio* (Cap. XII); 48 in all |
| praedicari / praedicatio (of God) | 39 | 1 |  |
| translatio / metaphora / tropus | 19 | 2 | stem *tropu-* only 2; *locution-* carries the rest |
| intellectus / intelligere | 99 | 8 |  |
| scientia / sapientia | 165 | 5 |  |
| veritas | 83 | 9 |  |
| creator / creare / creatura | 89 | 0 |  |
| beatitudo / felicitas | 43 | 1 |  |
| miseria | 64 | 1 |  |
| libertas / liberare / liberator | 42 | 1 |  |
| dialectica / philosophia / quadrivium | 10 | 12 | *quadrivi-* 2, *dialectic-* 2, *philosoph-* 6 in the body |
| haereticus / haeresis | 22 | 1 |  |
| anathema | 1 | 3 |  |
| Gotescalcus (haereticus) | 4 | 1 | named 4 times (once as *G[otescalcum]*); the opponent is otherwise *haereticus* |
| Prudentius / Florus (named opponents) | 17 | 13 | the 17 in the body are *flor-* (flos, florem) false hits; the Monitum's 13 are real. Prudentius is the voice of the NOTAE, not of the text |
| Augustinus / Augustin* | 51 | 3 |  |

## 2. Words the E3 GLOSSARY already rules (shared general vocabulary), with their E7 counts

| Latin | E7 body / Monitum | E3 GLOSSARY ruling that governs | note |
|---|---|---|---|
| *ratio* (reason) / *ratiocinatio* | 145 / 7; *ratiocin-* 13 / 0 | **reason**; "account" only in *rationem reddere*; never "principle" (E23) | E7 uses *ratio* for the argument itself (*ratio non sinit*, *ratio negat*). *ratiocinatio* is not ruled in E3 (OWED). |
| *essentia* / *substantia* / *subsistentia* | 33 / 85 / 0 | **essence / substance / subsistence** (E4; E3 B, C) | here *essentia* is the divine unity; *substantia* is the divine nature AND a creature's being (*substantialiter fiunt*): do not harmonise. |
| *ordo* / *ordinare* | 43 / 3 | **order** | *ordinatissime disponuntur* (Cap. XVI): "disposed in order" |
| *similitudo* | 19 / 0 | **likeness**, never "similitude" (E3 round-1 ruling) | Cap. IX *rerum temporalium similitudine* |
| *virtus* | 31 / 1 | **power(s)** (a being, an efficacy), **virtue(s)** (moral, native potency), **Virtues** only as the name of the order | E7 is almost wholly moral or philosophical (*virtus et prudentia*, Cap. II): expect "virtue"; confirm at the stint that the "power" sense is nearly absent |
| *intellectus* / *intelligere* | 99 / 8 | **intellect** (faculty, minds); **understanding** (sense of a text) | Cap. IV and XVI use *intellectus* of God's own knowledge: E3's first sense |
| *eloquia* | 0 / 2 | **oracles** | only in the Monitum's quotation of Prudentius |
| *theologia* | 0 / 1 | **theology** | only in the Monitum |
| *conditus* / *conditor* | *condit-* 19 / 0; *conditor* 12 | **founded / founder**; *creare* "create" | E3's D/G ruling was for Dionysian cosmology; E7's *conditor universitatis* will want a ruling: OPEN |
| *dissimilitudo* | 0 | dissimilitude | n/a |

## 3. Eriugena's technical terms (dialectic and rhetoric) and the Greek words in the Latin

Greek in the Latin: **35 tokens, 27 distinct**, all marked `<foreign xml:lang="greek">` in the TEI: Monitum 0001-0002 (*thêta*, *pseudônymou gnôseôs*, I Tim. VI 20); Cap. I 0003 (*diairetikê, horistikê, apodeiktikê, analytikê*); Cap. III 0005 (*êchô*); Cap. IV 0008 (*apodeiktikê*); Cap. X 0016 (*katantiphrasis*); Cap. XV 0023 (*hypallagê, katantiphrasis*); Cap. XVIII 0028 (22 tokens: *horô, prooroô, horasis, proorasis*, and Rom. I 4, Eph. I 5, 11 in Greek: *tou horisthentos huiou Theou en dynamei*, *prooorisas hêmas*, *prooristhentes kata prothesin Theou*, *proôrisen*). **The Greek is Eriugena's own text here: translate it, keep the Greek as printed** (E3 brief: "Where Eriugena himself discusses the Greek, that is his text"). Floss's VL on n252 prints more Greek (the codex's spellings of the same Ephesians quotations): carried by E21's logic (Greek verbatim, never corrected toward the Greek Bible). No `[gr:]`.

| term | where | note |
|---|---|---|
| *quadrivium*, the four rules (*divisio, definitio, demonstratio, resolutio*) | Cap. I | the fourfold method, with the four Greek names beside them; *dialectica* only twice in the body |
| *argumentum a contrario* / *a contrario intelligendum* | Cap. X, XV (*contrario* 34 in all) | the trope; *katantiphrasis* |
| *translative* / *transferri* (words moved from creatures to God) | Cap. IX, X, XV | *per similitudinem*, *a contrario*, *a differentia*: the three transfers |
| *praedestinatio gemina / bipertita / dupla / triplex* | Cap. II-IV, XVIII, Epilogus | Gottschalk's *gemina praedestinatio* and Isidore's *Gemina est praedestinatio* (Cap. III, *Sent.* II 6); the Latin keeps *gemina, bipertita, dupla* as three words (24 / 15 / 24) |
| *praedestinatio ad poenam / ad gratiam / ad aeternam felicitatem* | Cap. XI-XII, XVII | the Augustinian definition *praedestinatio Dei est gratiae praeparatio* (Cap. XII) |
| *praescientia* (God foreknows evil, causes only good) | Cap. V, X, XV | contrast with *praedestinare*; the Greek *prooriz-* link is Cap. XVIII |

## 4. Where the text is dense (stints will meet it)

Words per chapter (alphabetic): Cap. XVI 2,814 (the longest: *nulla natura naturam punit*); XVIII 2,030; V 1,984; III 1,958; IV 1,928; VIII 1,914; XV 1,804; XII 1,677; Cap. XIX 446 and the Epilogus 337 are the shortest. Augustine is quoted at length in Cap. XI-XIV (the *testimonia*) and again in XVI-XVIII. *inquit/ait* occurs 62 times in the body (introductions to quotations, mostly Augustine and Prudentius's targets).

## 5. Scripture and Augustine

Floss's NOTAE carry the locators (about 155 of the 199 notes are bare locators: *Joan. X, 29*, *Augustin. de Dono persever. c. 17*); the text itself prints very few. The scripture index (rule 9) reads `[n:]` only; see SETUP RULING 4.
