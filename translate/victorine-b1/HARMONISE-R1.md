# Harmonise R1: 11077 (B4), 11071 (B3), 11090 (B9), 11541 (B8), 2026-12-24, Opus
All 17 chunks read, Latin beside English. 224 replacements. Binding word list: GLOSSARY § R1. Rulings (a) to (p) applied. Nothing in `src/latin/`, `data/` or `scripts/` touched.

## 1. Sense corrected (all in the English; Latin as printed)
| place | was | now | why |
|---|---|---|---|
| B9 0967C | "The one … to despise himself, the other … to recognize" | "The latter … the former" | *iste* is the simple man, *ille* the wise; the English had them the wrong way round |
| B9 0953C | "does not cherish that which is" | "that which he is" | *id quod est*; probable, crux |
| B8 1219D | "In this degree of contemplation souls are borne up on its wings" | "In this degree souls are borne up on the wings of their contemplation" | *contemplationis suae alis* |
| B8 1217C | "not even in spiritual things, the spirit leaves anything of its own choice" | "the spirit leaves nothing, … not even in spiritual things, to its own choice" | the negation could not be followed |
| B8 1224B-C | "that he presumes … that he acts … that he lives" | "what he presumes … what he does … what he lives" | *quod* is relative |
| B8 1221A | "such as believe not that the Lord God dwelleth" | "those who do not believe, that the Lord God may dwell" | Ps 67:19; probable, crux |
| B8 1216A | "to which … by no means affected" | "for which … by no means an affection" | *minime affectamus* |
| B8 1211A | "One it loves … it rests … he is refreshed" | "he" throughout | the subject changed in mid-sentence |
| B8 1224B | "Did not man attempt … a man threw himself" | "Did not a man … the man" | one man, Aaron |
| B8 1222B | "the soul in this being" (twice) | "in this state of being" | *in hoc esse* |
| B8 1208C | infinitive with no verb | "you are to strain" + `[cj: *toti intendere*; read *toti intendite* …]` | ruling (h) |
| B4 0976C | "there can still be said of charity" | "more can still be said" | unfinished in English |
| B3 0991C | "Its, of what; of the anathema itself" | "Its, that is, whose; that of the anathema itself" | not clear |
| B9 0953B | anchor half a sentence late | at its place | |

Also eased: B8 1209D ("this, waking,"), 1210B, 1215C, 1218C, 1218D, 1219A.

## 2. Words settled (counts by script, Latin / English)
*jucund-* 16 / 16 joyous, joyousness · *suav-* 18 / 18 pleasant · *exstinguere* 10 / 10 quench · *vincere* 10 / 10 conquer · *satiare* 14 / 14 sate · *turp-* 16 / 16 ugly (*turpiter* "shamefully") · *aemulatio* 8: jealousy 3, zeal 5 · *praecordia* 5 / 5 inmost heart · *nuptiae* 8 / 8 wedding · *macula* 10 / 10 spot · *libenter* willingly · *studium* endeavor · *sustinere* endure · *conferre* confer · *retribuere* render · *pius* of God "tender".
Kept by reason: *Redemptor unicus* "only" (B4) · *contempsit recipere* "despised to receive" (B9 0964D) · *species* "fairness" beside *speciosus* (B3) · *superare* "surpass" of beauty (B9) · "fail" for iron, food, love, strength (*deficere*).
B8: 30 British spellings to American; 27 *-eth / hath* to modern forms; "he that" to "he who"; `[var:]` moved before the stop (11).
Shared passage B3 0988B / B9 0967B: S1's wording in both.

## 3. Checks, before / after
- Frontmatter, `[n:]` locators, column anchors (order), paragraphs, 34 speaker labels (17 MAN., 17 SOUL.): unchanged, script.
- Markers: `[sic:]` 10 / 10 · `[var:]` 17 / 17 · `[cj:]` 18 / 19. The one more is B8 1208C, ruling (h).
- Negatives, English: 731 / 732. The one more is "nothing" at B8 1217C (above; "not … anything" became "nothing … not even"). No other chunk changes.
- Love words: *amor* 163 / 163 "love", *dilectio* 76 / 76 "dilection", *charitas* 149 / 150 "charity" (the extra one is supplied for *illam*, B8 1208C), *diligere* 183 = "cherish" 169 + "beloved" 14 (*dilectus*).
- Vulgate lists of the four works checked again on `clementine-flat.txt`: sound; no marker added.
- `verify-english`: OK on all four.

## 4. Markers tested by R5 (ruling (m))
*quidam*, *suppletu*, *ab mensam* (B9) stay `[sic:]`: none can be construed, and the letters are clear in our file and in the three copies. Reason in `cruces-S2.md`.

## 5. For the coordinator
1. B8 1208C: I read *intendite*, not *debetis*. He goes on in imperatives, and *intendite* occurs in his *De Emmanuele* (TEI 11529); I found no *debetis* or *debemus* with *intendere* in his works on disk.
2. `[cj:]` at 1208C needs its plate read in `data/briefs/11541-PLATE-READS-S3.json` if the gate asks for one (I do not write in `data/`).
3. `data/briefs/11090-PENDING-TEI-PATCHES-S2.md` still marks row 8 as waiting; ruling (k) accepts it.
4. B8: "zeal" at 1214A and "jealousy" at 1215A are one Latin word in one argument (*supereminentia aemulationis* proved by Cant 8:6). Ruling (f) is followed and the crux says so, but the English reader cannot hear it.
