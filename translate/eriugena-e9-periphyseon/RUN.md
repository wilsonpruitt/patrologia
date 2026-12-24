# RUN: Eriugena queue E9, *De divisione naturae* / *Periphyseon* (text 9177, work 4153), PL 122.441–1022D, 213,674 words
Opened 2026-12-23 (Opus coordinator). Wilson: "Let's do Periphyseon as well" = go for the SETUP on Opus, ≈1M tokens. **The translation run has NO go yet:**
it needs the setup's price and "which model, and go". Last work of the Eriugena web queue.
E9 is Eriugena's own Latin (class A, as E3/E5/E7). English exists (Sheldon-Williams rev. O'Meara; Uhlfelder in part), copyrighted:
never consulted, quoted or echoed. Badge "New English translation".
## Setup: Opus agent, brief `data/briefs/E9-SETUP-BRIEF.md`
## Setup DONE 2026-12-23 (Opus, 0.53M measured) — `SETUP.md`, GLOSSARY, CENSUS, PAGE-MAP (⚠ leaf offset shifts from col 473; 6 leaves missing from the archive scan, read on Google Princeton), CHUNKS, STINTS; stint brief `data/briefs/E9-STINT-BRIEF.md`
Price (estimate): 27M expected, 20–38M; Books I 3.9 · II 4.3 · III 5.8 · IV 5.6 · V 7.6M. ≈6,000 Floss notes to recover.
### Coordinator rulings (2026-12-23)
- GLOSSARY § F: 1, 2, 4, 5, 6, 7 as proposed. F3 *rationabilis/rationalis*: E7's pair provisionally; coordinator reads five sites before round 1 harmonise.
- Gale's text at 917–918, 931–933: translate the printed text; alternatives of a sentence or more = `vl-prose` with English `[nt:]`; say so in the About.
- Before Book I: make `chunk-work.mjs` break at Book heads (chunks 0030, 0152), re-chunk, regenerate CHUNKS/STINTS; every speaker turn its own paragraph if Wilson agrees.
- The six leaves seen only on the Google copy: no single-letter claims there.
### ✅ Wilson 2026-12-23, "Yes approve all": GO Opus Book I (≈3.9M), ends at a LOCAL build (deploy = own OK). One page per Book, shipped as done; every speaker
turn its own paragraph; "Master" / "Disciple"; title *Periphyseon: On the Division of Nature*; thou; "theophany"; the four divisions as plain clauses.
Books II–V: re-price from Book I's measured burn, then their own go.

## Scripts DONE (coordinator, 2026-12-23): the five Books are pieces 90011–90015 (`data/pl-pieces.json`, new `cut: "div"`; verbatim Book slice, `speakers` splits every turn; patches in `data/tei-patches/9001N.json`)
Book I = **90011** (31 chunks, 330 marks). ⚠ 9177 itself is no longer chunked (`src/latin/9177` removed); setup's CHUNKS/STINTS are superseded for chunk numbers. 90012–90015 chunk when their Book opens.
Turn counts equal the setup's (Book I 183 / 185, with M. 0494A, 0512B and D. 0494A). Title block in chunk 0000 is a PLACEHOLDER until the sweep reads n256.
## Book I letter sweep (Sonnet), brief `data/briefs/E9-SWEEP-BRIEF.md`: ✅ DONE (0.30M + readers not metered): 29 letter/punctuation patches + title block, all applied (33 in `90011.json`); 170 `?` rows (40 never looked at) go to the stints as `SETTLE-S0N.tsv`
## Book I round 1: stints S01–S03 (Opus) RUNNING; then harmonise, S04–S05, harmonise, merge, blind read, build
- **S01 DONE** (0.45M measured; 189 note rows, 188 place; 6 `[var:]`, 1 `[cj:]`) · **S02 DONE** (0.40M; 205 rows, all place; 1 `[var:]`, 1 `[cj:]`). Coordinator read 0459C, 0461C, 0462B, 0470C against the Latin: negations right.
### Coordinator rulings after S01/S02 (bind the harmoniser and S04–S05)
1. Sweep patches **withdrawn** (S02, E11 / worn type): 0472B *vocatur. numeros*, 0462B *arbitror.*, 0471B *solum modo*. Remove from `90011.json` once S03 is in (no re-chunk while a stint reads the Latin).
2. 0439 *differant*: `[cj:]` stands (the bull forbids delay; as printed it orders it). 3. n260 key 10: `vl-prose` with `[nt:]` stands (a whole added question). 4. 0443B: as printed, crux.
5. 0470C *nisi ut … perveniat, appetit*: does not construe on either copy → `[cj: *nisi*; read *nihil nisi*, "nothing except"]`, English "seeks nothing except that it may arrive …".
6. *sermo* "speech" (E23), Ps 147 included. *nihil aliud nisi* "nothing other than" everywhere; *nihil aliud praeter* "nothing other besides". *ac per hoc* "and through this".
7. *appetere*: "seek" (place, quantity: beside *desiderare* "desire"). *novissimus* "last" in Scripture and for order, never "newest". *cognoscere* "know", *cognitio* "knowledge" unless a sentence sets it against *scire / scientia*:
   harmoniser checks E3/E7 first and reports if they bind otherwise. *suadere* "urge", *censere* "be of opinion", *superare* "surpass", *exuperare* "exceed", *intentio* "intention": as S01.
8. Greek in the English = Greek in the (patched) Latin, accent for accent; the harmoniser checks by script.
- **S03 DONE** (213 rows, all anchor; no markers). ⚑ **Lyon `LN69JIR37F8C` is ANOTHER PRINTING of PL 122** (line breaks differ at 0477A, 0480B–C), clean to both edges, and has readings our TEI has and the
  archive / Michigan / Princeton printing lacks (0472B *vocatur, et numeros*; 0481D *comprehensum.*). Working hypothesis (A5/D1 precedent): **our TEI transcribes the Lyon printing**, so Lyon is the BASE for letter questions and the other is the witness (E11).
  Every sweep patch is being re-tested on Lyon before it stands (`reports/LYON-CHECK-I.md`).
9. S03's flags: *certus* "fixed", *incorporalis* "incorporal" / *incorporeus* "incorporeal", *conditio* "founding", *Num* "Can it be that …?", *concludere* enclose/conclude: accepted unless E3/E7 bind otherwise.
   *verbi gratia* AND *exempli gratia* "for example". *perspicere* "see clearly"; *percipere* "perceive". *putare* "suppose". 0486C, 0481C, 0480C as printed, cruces.
- **Harmonise R1 DONE** (`HARMONISE-R1.md`, GLOSSARY § R1: 181 replacements in 18 chunks). Coordinator: 0459C `[cj: non reperiatur; read reperiatur]` applied (the double *non* reverses the argument; both printings);
  *cognitio* "cognition" (E3 + 9179 bind; replaces ruling 7); *conditio* "founding" for the act, "condition" for a state; "last", "seek", "exceed", "other than", *universitas* "totality": as applied.
- **Round 2 opened:** S04, S05 (Opus), bound by GLOSSARY § R1 and H; Lyon `LN69JIR37F8C` = default second copy.
- **LYON CHECK DONE** (0.23M, `reports/LYON-CHECK-I.md`): NOT another typesetting (S03's guess corrected): **Lyon is an earlier state of the same 1853 plates; the archive scan, Michigan and Princeton are a later state with plate
  corrections, some of them wrong** (*Anglus* → *Angelus*; *suprema* → *supra*). (Order of states = inference.) Our TEI follows Lyon at 21 of 21 differing spots. Lyon has all six leaves the archive lacks.
  E11 applied: 18 sweep patches withdrawn, 22 stand (6 of S02's and S01's layout row included). English corrected at 0444B ("in the highest negation upward"), 0467C, 0439. ⬜ RE-CHUNK 90011 when S04 and S05 are both in.
  ⚑ **Books II–V: sweep against LYON first** (base), the archive scan second, for letters; 575 px does not decide Greek accents, ξ/ζ, m/n or l/t.
- **S04 DONE** (0.40M; 167 rows, all anchor; 1 `[var:]`). Coordinator: 0491D `[cj:]` CONFIRMED (the major contradicts its conclusion; the same syllogism is right eight lines up). 0498B *contuitum*: marker REMOVED (all codices), crux only.
  0495A *Innormes*: join the Latin (S04 patches § C). 0506C *potestas* "might" stands. *ousia* in italics when he Latinises it: stands.
  ⚑ `[cj:]` form (Pattern 18): **the English renders the PRINTED words, the marker follows them** and says what to read. 0459C and 0470C corrected to that form.
- **S05 DONE** (0.39M; 200 rows, all placed; 1 `[var:]`). **Book I translated: 31 chunks, 974 note rows.** Coordinator read 0518A and 0519B: both as chosen (*Deum* carries on as subject; love = END and station of the motion, "beyond which no motion goes"), alternatives in the cruces.
  Shared quotations of Dionysius / Maximus: GLOSSARY § R1 decides the words he argues from. *passio* "passion"; S04's "suffering" at 0504A: harmoniser decides by sense, one word where he argues from it.
- **Harmonise R2** (Opus) opened: 0019–0030, and the whole Book against § R1.
- **Harmonise R2 DONE** (0.32M; 46 replacements; GLOSSARY § R2 = the list for Books II–V). Coordinator accepts all four of its decisions (*passio* "passion", *insinuare* "intimate", *certus* as is, 0518B–D to the About).
- **INTEGRATED (coordinator):** `data/plate-notes/90011.tsv` 974 rows, **973 placed** (n259 key 1 has no visible key); plate-reads spliced (46 reads); 23 TEI patches; re-chunked, verify OK, plate-gate OK; stamped 429 paragraphs / 2,010 sentences,
  100 % sentence-aligned. ⛔ **THE LATIN IS STAMPED: do not re-chunk or re-inject 90011.**
- **Blind reads A (0000–0010), B (0011–0020), C (0021–0030)** (Opus), brief `data/briefs/E9-BLIND-READ-BRIEF.md`: ✅ DONE (A 0.21M, C 0.20M, B not yet metered): A 9, B 19, C 12 findings
- **Blind-read fixes APPLIED (coordinator, by script, all 40 taken but C-12, a known misprint).** Worst: 0459D (*cui opponitur nihil*: essence's opposite IS nothing; ours said it had none), 0501D (*non mireris* governs all three clauses), 0488B (air, water, earth "will not be [the body's] place"; ours had
  them cease to exist), 0482B (God above *being in some way*), 0494/0495A *Non ut opinor*. Coordinator had read past 0459D while checking 0459C. Rulings REVERSED on two independent readings each: 0443B and 0498B now `[cj:]`; 0470C needs none (one question, mark misplaced); 0439 stop moved.
  `[cj:]` now: 0439, 0443B, 0459C, 0471B, 0491D, 0498B. `[ed:]` at 0467B and 0518B (lost speakers).
  ⚠ OWED on the live 9183 (*Versio Ambiguorum*) and 9184 (0519C's source): same renderings of "rational beings … subsist", "ecstasy" for *excessum*, "conversion of the better": weigh at their next rebuild.
  ⚑ For Books II–V, tell the stints: *cui opponitur nihil*; *non mireris … vero*; *num* neutral when the answer is yes; *Quid enim? …* may be one question; *atqui* "now" before a minor premise.

## BOOK I BUILT LOCALLY 2026-12-23 — `site/pl/122/de-divisione-naturae-liber-i/`, preflight 13/13; DRAFT About `data/work-about.json` 90011; polarity record; RECENT line. Coordinator viewed the head and §§ 1–3.
**MEASURED COST, Book I (30.9K words): 3.93M** = sweep 0.30 (+ readers unmetered) · stints 2.11 (0.45 / 0.40 / 0.46 / 0.40 / 0.39) · harmonise 0.64 · Lyon check 0.23 (one-off) · blind reads 0.64. ≈ 127K per 1,000 words, ≈ 120K without the one-off. Coordinator's own tokens not counted.
**Books II–V re-priced at 120K/1,000: II 4.1M · III 5.5M · IV 5.3M · V 7.2M = ≈ 22M.** Each needs its own go.
- ⬜ Wilson: read the DRAFT About → strip DRAFT → `englishState: "ours"` on the PIECE entry 90011 in `data/pl-pieces.json` + `node scripts/build-works.mjs --pieces-only` (NOT in works.json) → rebuild → ONE deploy → push. The same deploy can carry 9175's flag.
- ✅ **About APPROVED (Wilson 2026-12-23), DRAFT stripped, rebuilt.** ⬜ Still his to OK: ours on 90011, the deploy, the push, Book II.

## ✅ BOOK I LIVE 2026-12-23 (Wilson: "Book 1 looks good. Keep going", in answer to the question naming ours + deploy + push + Book II)
90011 ours; 9175 `untranslated` → ours (work 4151); preflight 13/13; dpl_1EZnT1S6x2fUhqNJ1ia1FH6fxDkE; live = local for both pages, 13 links OK; pushed cea05599.
## BOOK II (90012) OPENED, Opus, est. 4.1M. 36 chunks, 34,139 words, stints S06–S11 (`STINTS-II.tsv`). Ends at a LOCAL build; deploy = own OK.
- Letter sweep (Sonnet) RUNNING → coordinator applies patches, re-chunks → S06–S08 → harmonise R3 → S09–S11 → harmonise R4 → integrate → 3 blind reads → build.
- **Letter sweep II DONE** (Sonnet 0.32M + **readers 2.03M, metered for the first time**; Book I's readers were never counted, so its 3.93M was low). 14 of 16 patches applied (`data/tei-patches/90012.json`), re-chunked. Worst: **a whole line missing at 0607C** (*non aliter intelligeremus, nisi trium substantiarum*), 0572C *motus*, 0606A *effectuum*, *assereres*. Refused: 0610D *posse*.
  ⚑ Books III–V: the plate tier flagged 1,606 words to find 16. Cut it before Book III: readers only where OCR of Lyon AND a later copy both disagree with our file, strips at three to a view. State readers' cost in the price.
- **Round 3: S06–S08 (Opus) opened.** 0528 *diverhumanus* (so on all copies: words lost before the plate) = S06's crux.
- **S06 DONE** (0.56M; 155 rows, 153 placed; 4 `[cj:]`, 1 `[var:]`). Coordinator read 0528D, 0530A, 0534B, 0536A–B against the Latin: all four `[cj:]` CONFIRMED (0528D = a stray line inside *diversasque*, not a loss). 0534B *secundum … differentiam*: as printed, crux.
  Harmonise R3: S06's TERMS (orb of the earth, mediacy, extremity, gathering / regathering, outset, starting point, *vir* "male") against S07 across 0541B and against shipped 9183 for Maximus.
- **S07 DONE** (0.36M; 277 rows, all placed; 7 `[var:]`). Coordinator read 0542B, 0552C, 0553C–0554A, 0556C–0557B: right. Rulings for R3:
  (a) *ab* and *ex* both "from": stands; if he ARGUES from the preposition itself (S09–S11), say so in the cruces and keep "from … / out of …" there only. (b) `[ed:]` at 0552C and 0554C as Book I's 0467B: APPLY.
  (c) 0554A *quae intelligitur esse ex his quae sunt*: ours reads as if the Trinity came from the things which are → "which from the things which are is understood to be, and from the things which are wise is known to be wise, and from …". (d) *principium* "beginning" for the Son in 0556B–0557B (Gen 1:1, Ps 109): stands.
  (e) 0557B subject = the beginning: stands. 0542B "out of that, which is not": stands (creation out of nothing).
- **S08 DONE** (0.39M; 210 rows, all placed; 1 `[cj:]`, 8 `[var:]`). **Round 3: 1.31M for 17.9K words.** Coordinator read 0562B, 0564D–0565A, 0569A, 0572A, 0573D–0574B. Rulings for R3:
  (f) 0562B *incommutabiliter* CONFIRMED. (g) 0572A *desuper adjectis*: the print has split *de superadjectis* (cf. *superaddita* two lines up) → `[cj:]`, English of the printed words literal, "out of the things superadded" in the marker.
  (h) 0565A *ex quo* / *a quo et per quem*: he says *a Patre* and *ex Patre* alike, so "from" for both; crux only. (i) 0574A *a se distributis* and the subject of *procedere*: keep, crux; hand it to the blind reader. (j) *animus vel mens* italic at 0574B: stands.
- **Harmonise R3** (Opus) opened: 0000–0019.
- **Harmonise R3 DONE** (0.33M; 83 replacements, 6 errors of sense; GLOSSARY § R3). Coordinator: all five decisions accepted; *incognite* → "in an uncognised way" (0564B, 0570B–C), ⚠ OWED at 9183's rebuild.
- **Round 4: S09–S11 (Opus) opened.** S10–S11 hold the discussion of the procession (*a Patre per Filium*, 0601–0612).
- **S09 DONE** (0.33M; 147 rows, all placed; 3 `vl-prose`; 2 `[var:]`; patches 0585A *illius*, 0584A περιζώματα ⚠ the anchor of n330 8 changes with it). Coordinator read 0578D, 0581B, 0587A, 0589B–C, 0590C–D: negatives right. 0581B: printed text construes, NO `[cj:]`, A's order in the `[nt:]` is enough.
  For R4: *supereminere* one word (0553C "stands supereminent", 0589B "stands out above"); *caliginosus* 0590C "gloomy" against *caligo* elsewhere.
- **S10 DONE** (0.35M; 149 rows, all placed; 2 `[cj:]`, 3 `[var:]`; patches 0595D *in*, 0595C *eum principem*, 0595A σοφῷ). Coordinator read 0592A, 0594C–D, 0601A, 0602A, 0604A–B: both `[cj:]` CONFIRMED (0592A *non rectum est dubitare*; 0601A *non secundum naturam*, with A).
  Rulings for R4: (k) 0601A end, *non secundum naturam de Filio dicitur Filius, aut causa genita*: ours "is he called, of the Son, Son" cannot be read → "as it is not according to nature that he is called Son, or begotten cause, but …". (l) *probabiliter videas* 0604B "as probable" → "credibly" or the like, one word for the Book. (m) 0602A, 0604B statements with a question mark: stand.
- **S11 DONE** (0.39M; 157 rows, all placed; 3 `[var:]`; patch 0615B *infecundum*). **All 36 chunks of Book II translated; round 4 = 1.08M.** Coordinator read 0606D–0607D, 0610C–D, 0611C–0612A, 0615B–C, 0619–0620.
  0607A–B: semicolon division right (the examples forbid saying "from two"). 0610D "is ignorant that it knows itself" right. 0615B–C *et non in eis subsistens*: for the blind reader. *de Spiritu sancto*: "of" for the conception (creed), "from" elsewhere unless he weighs *de*.
- **Harmonise R4** (Opus) opened: 0020–0035, then the whole Book against § R3.
- **Harmonise R4 DONE** (0.36M; 71 replacements, 3 errors of sense: 0598A *se nescit … comprehendi*, 0597A, 0589C; GLOSSARY § R4). All five decisions accepted; *probabiliter* "credibly" for Books II–V, Book I (0–) at its next rebuild. ⚠ OWED Book I: "as probable" → "credibly".
- **INTEGRATED (coordinator):** 22 TEI patches; `data/plate-notes/90012.tsv` 1,095 rows, **1,093 placed** (n306 key 2 and NOTA a: no visible key); reads spliced (54); verify OK, plate-gate OK; stamped. ⛔ **THE LATIN IS STAMPED: do not re-chunk or re-inject 90012.**
- **Blind reads A (0000–0012), B (0013–0024), C (0025–0035)** (Opus): RUNNING. Nobody tells them who translated.
- **Blind read C DONE** (0.19M; 9 findings, none in the cruces, all taken; both `[cj:]` confirmed). Worst: 0596B *ignorare alia praeter ea* read as its opposite. 0618B *signum* = the geometers' point: "the point". ⚠ OWED on live 9184 (chunk 0034): "the sign has in itself" → "the point has in itself".
- **Blind read B DONE** (0.19M; 9 findings; 8 taken). 0569A *anima* → `[cj: animae]` (S08 and the reader independently); 0574A *a se* = God, subject of *procedere* = *quodcunque percipit*. NOT taken: 0556C *non omnino concesserim*, "not altogether" kept as at 0561C–0562A.
- **Blind read A DONE** (0.21M; 8 findings, all taken; 4 `[cj:]` + `[ed:]` confirmed). 0541C "did not make into one thing"; 0539C relative on the wrong noun; past contrary-to-fact mood (0532D, 0537C, 0538B, 0540A). Ruling: 0545A *est omnium intellectus* "the intellect of all things" (E4); 0559A "the understanding of all things in God" stays.

## BOOK II BUILT LOCALLY 2026-12-23 — `site/pl/122/de-divisione-naturae-liber-ii/`, preflight 13/13; DRAFT About `data/work-about.json` 90012; polarity record; RECENT line. Coordinator viewed the head and § 1.
⚠ Preflight does NOT catch a page that was never built while `englishState` is null (first build had stopped on a starred key in a note text, "34—34*"): check that the page exists. ⚠ Use ∗, not *, inside note texts.
`[cj:]` 0528D, 0530A, 0536A, 0536B, 0562B, 0569A, 0572A, 0592A, 0601A · `[ed:]` 0552C, 0554C.
**MEASURED COST, Book II (34.1K words): 6.0M** = Opus 3.66 (stints 2.39 · harmonise 0.69 · blind reads 0.59) + Sonnet sweep 2.35 (0.32 + readers 2.03). Opus = 107K per 1,000 words.
- ⬜ Wilson: DRAFT About → strip → `englishState: "ours"` on 90012 in `data/pl-pieces.json` + `--pieces-only` → also Book I's About, last sentence "Books II to V are to follow" → "Books III to V …" with a link → rebuild both → ONE deploy → push.
- ⬜ Book III (90013): own go, after the sweep is redesigned (see ⚑ above).

## ✅ BOOK II LIVE 2026-12-24 (Wilson: "Yes" to About, ours, both pages, deploy, push) — dpl_DSCY7x7Mn8d8bpa9k2NwMBBGQ9JW; live = local for I, II and the cruces page. Book I's About now links to Book II.
- ⬜ NEXT: redesign the letter sweep, price Book III (90013) in full, then ask "which model, and go".
- **SWEEP REDESIGNED 2026-12-24** (Wilson "yes"): `sweep/`, method in the sweep brief's last section. Tested on Book II: 239 flags for 1,578, nothing sense-changing lost, three more found. Sonnet per Book ≈ 0.3–0.5M (estimate, from 2.4K tokens an item) instead of 2.35M.
**PRICES (estimates: Opus 107K per 1,000 words, Book II measured; + Sonnet check):** III 45.7K words = **4.9 + 0.4 = 5.3M** · IV 43.9K = 4.7 + 0.4 = 5.1M · V 60.3K = 6.5 + 0.5 = 7.0M. ⬜ Wilson's go for III (model: Opus, Sonnet for the check).
- **After Book III (Wilson 2026-12-24):** the missing Maximus passages, then rebuild Maximus Vol. I (see `translate/MAXIMUS-CANON.md` §§ 9, 10a). Comes BEFORE Book IV.
- **Wilson 2026-12-24: missing Maximus passages = Letters B (Epifanovich 1917), C (CCSG 39: rights first), E (Gitlbauer 1878); D unedited.** After Book III.
## BOOK III (90013) OPENED 2026-12-24: GO (Wilson: "Let's get started on book 3"), Opus ≈4.9M + Sonnet ≈0.4M. Ends at a LOCAL build.
- **Sweep III DONE by the new method** (Sonnet 0.27M; 152 items → 26 P). 20 patches + 1 layout in `data/tei-patches/90013.json`. Worst: **0682 *et non ipse esse*** (our file had lost the negative), **0725 *quinquies quinque quinquies*** (two words lost), *elementis*, *horum*, *earum*. Kept: 0655 *primo* (plate *prime*), 0677 *Ipsa* (plate *psa*), xii/xxiv. 212 unconfirmed words in `SETTLE-S12..S19.tsv`.
  For S12: 0627 *et ecce valde sunt* (Gen 1:31 without *bona*): is the word on the plate?
- **Round 5: S12–S14 (Opus) opened.**
- **S12 DONE** (0.36M; 148 rows, 147 placed: n349 key 5 has no visible key, only a gap after *condita* 0623A: leave unplaced; 2 `[cj:]`, 1 `[var:]`; patches 0632A *descendens*, 0634A *hoc est*). Coordinator read 0621A–C, 0627D–0628A, 0629C–D, 0631B–0632A: both `[cj:]` CONFIRMED (0621B without *conditor*, 0629D without the second *non*, both with codex A).
  0628A *ecce valde sunt*: he leaves *bona* out on purpose, nothing missing. 0631B–0632B *virtus* "virtue" stands there (he counts three senses of one word), triad included; "power" elsewhere.
- **S14 DONE** (0.44M; 155 rows, all placed; `[ed:]` 0652B, 3 `[var:]`; 5 small patches, 0654A's changes the anchor of n364 key 22). Coordinator read 0652A–B, 0654B, 0660B–C, 0664A–0665A: negatives right. Rulings for R5:
  (n) *erat / non erat, quando non erant*: "there was / was not, when they were not", one formula in the whole Book; but 0664B *sicut illud Verbum … non erat, quando non erant* has *Verbum* as subject: "just as that Word, in which they were, was not, when they were not".
  (o) 0660B *siquidem … atque in formis … originem ducit*: "draws, and in the forms, its origin" cannot be read → "since through itself it is invisible, and in the forms draws its origin from …". (p) *binarius …* "the number two …" of numbers; *ternarius* "the ternary" only where Books I–II have it of a triad. (q) 0665A *nullam* governing both halves: stands.
- **S13 DONE** (0.41M; 171 rows, all placed; 4 `[cj:]`, 7 `[var:]`; patch 0636B *quis dicat*). **Round 5 = 1.21M for 17.4K words.** Coordinator read 0634B–0635B, 0640A–B, 0643C, 0645C–D, 0646D–0647C: all four `[cj:]` CONFIRMED (*unigenito, secula, Haec enim, mensura*). Rulings for R5:
  (r) 0634D *vocabulum est absentia totius essentiae*: `[cj: read *absentiae*, "the word for the absence"]` (parallel *privationis nomen*). (s) Wis 11:18 "out of formless matter" here (beside *de nihilo*): stands. (t) no em dashes in the English: parentheses, as Books I–II (0647B).
- **Harmonise R5** (Opus) opened: 0000–0015.
- **Harmonise R5 DONE** (64 replacements, 7 errors of sense; GLOSSARY § R5). Decisions: 1. ruling (n) for 0664B WITHDRAWN, S14's wording back ("just as for that Word, in which they were, there was not, when they were not": ours could be read as Arian); 2, 3, 5 as applied; 4 to the blind reader.
- **Round 6: S15–S17 (Opus) opened.**
- **S15 DONE** (0.38M; 185 rows, all placed; 2 `[cj:]`, 6 `[var:]`; patch 0674C dashes, changes the anchor of n374 key 25). Coordinator read 0666D–0667B, 0672A–B, 0674B–D, 0676A–C, 0677D–0678C: both `[cj:]` CONFIRMED (0674C *non caruisse*, 0672B *incorporalibus*). Rulings for R6:
  (u) 0676C *factor et factura*: "both maker and thing made" (not "maker and making"); *factura* "making" only for the act. (v) *Verbum*: "it / in which" in his own prose, "whom" in Scripture and where he names the Son: one rule for the Book, and say it in § R6. (w) 0667A *perire*: as printed, crux.
- **S16 DONE** (0.41M; 177 rows, all placed; 2 `[cj:]`, `[ed:]` 0688A–B, 8 `[var:]`; two dash patches). Coordinator read 0679D–0681D (the turn of *nihil*), 0682C–D, 0683D–0684A, 0686D–0688A: right; both `[cj:]` CONFIRMED (*eum*, *praehabens*), `[ed:]` as written. Rulings for R6:
  (x) 0680C, opening of § 19, *Quid autem eo nomine, quod est nihilum … explanari a te peto*: the Disciple's words with no speaker, then MAG.: find who speaks before; if the Master, `[ed:]` in the usual form. (y) 0684A *prius lapsam, quam … revocaret*: *prius … quam* is one word → "receiving it, fallen, before he recalled it to its pristine standing" unless you see against it.
- **S17 DONE** (0.40M; 248 rows, all placed; 3 `[cj:]`, 3 `[var:]`; patch 0695C, changes the anchor of n384 key 18). **Round 6 = 1.19M for 16.9K words.** Coordinator read 0700C, 0702D–0703A, 0705A–C, 0707B–0708A: 0700C *infimae*, 0705C *non inveniet* CONFIRMED. Rulings for R6:
  (z) **0707C: read *infirmissimo omnium sablone*.** Basil, *Hexaemeron* 4.3 (NPNF, public domain, read 2026-12-24): "A grain of sand, the weakest thing possible, curbs the violence of the ocean." So the print has split *infirmissimo* as *in firmissimo*, and *sabulo, ne* is Floss's (C *sablone*). Marker:
  `[cj: *in firmissimo omnium sabulo, ne*; read *infirmissimo omnium sablone*, "by the weakest of all things, by sand, the violences of the sea borne in are curbed", as Basil has it; *sablone* is codex C's]`, one marker replacing S17's, English of the printed words as it stands.
  (aa) *jubere* "bid", *praeceptum* "command" in the whole Book.
- **Harmonise R6** (Opus) opened: 0016–0032.
- **Harmonise R6 DONE** (42 replacements; GLOSSARY § R6). All four decisions accepted: 0703A "all in one"; 0682D/0683A "neither is he this, while he is not that" (⚠ OWED on live 9184 chunk 0034, with its "nor indeed is he there, but there is not"); 0707C: codex A itself has *infirmissimo* (Floss n390 note 9), C *sablone*; 0692D "that it was good". (x): the Disciple speaks from the head of § 18, no lost name at 0680C.
- **Round 7: S18, S19 (Opus) opened.**
- **S19 DONE** (0.40M; 106 rows, all placed; 2 `[cj:]`, 3 `[var:]`; patches 0736C *pulchre*, 0742B κητέα). Coordinator read 0728D–0729C, 0732C, 0736C–0738A, the close: both `[cj:]` CONFIRMED (*et*, *Generalissimae*); 0737A Greek genitive of comparison right. Every section's negatives right.
- **S18 DONE** (0.36M; 152 rows, all placed; 5 `[cj:]`, 1 `[var:]`; patches 0714C εἶδος, 0715D *terminos*). **All 44 chunks of Book III translated; stints 3.15M in all.** Coordinator read 0711B–C, 0718B–D, 0719C–0720A, 0722D–0724A, 0724D–0725D and redid the sums: all five CONFIRMED (0718D *totum*, *decem et octo*; 0723A 1,638 and 3,276). Rulings for R7:
  (bb) 0719D *cubitos C … ulnas CCCC*: the two numbers have changed places. 600 feet = 6 jugera (100 ft) = 240 steps (2½ ft) = **400 cubits** (1½ ft) = **100 ells** (6 ft). `[cj: *cubitos C … ulnas CCCC*; read *cubitos CCCC … ulnas C*, "400 cubits … 100 ells", as the 600 feet require]`, once, after "400 ells". 125 paces: crux only.
  (cc) 0723D–0724A *prohibemur inquirere? Et quomodo, et quibus rationibus contextum sit, non satis video*: `[cj: *inquirere? Et*; read *inquirere, et*]`, the sentence running on: "but why … we are forbidden to inquire into the other, both how and by what reasons it has been woven, I do not see enough". English of the print stays, marker follows.
- **Harmonise R7** (Opus) opened: 0033–0043, then the whole Book.
- **Harmonise R7 DONE** (0.31M; 55 replacements; GLOSSARY § R7). Decisions: 1, 2 confirmed; 3 the alternative ("how much more, and not undeservedly, ought that soul … not to have been signified"); 4 "Twofold food" stays; 5 fine.
- **INTEGRATED (coordinator):** 31 TEI patches; `data/plate-notes/90013.tsv` 1,342 rows, **1,341 placed**; reads spliced (69); verify OK, plate-gate OK; stamped. ⛔ **THE LATIN IS STAMPED: do not re-chunk or re-inject 90013.**
- **Blind reads A (0000–0014), B (0015–0028), C (0029–0043)** (Opus): RUNNING.
- **Blind read C DONE** (4 findings, all taken; every sum right; all `[cj:]` confirmed). 0703A "one in all, and whole in one"; 0708A new `[cj: plena]`; 0730D *prius … quam* "sooner than"; 0729A *ministrans* with the accusative.
- **Blind read B DONE** (6 findings, all taken; 0695C as a `[cj: extremitati]`). No polarity, speaker or lost clause. ⬜ Reader's point for the About: "there was, when they were not" = "there was a time when".
- **Blind read A DONE** (8 findings, all taken; two new `[cj:]`: 0640B *nec tamen* (parallel 0559A), 0658A *in seipso eos*).

## BOOK III BUILT LOCALLY 2026-12-24 — `site/pl/122/de-divisione-naturae-liber-iii/`, preflight 13/13; DRAFT About `data/work-about.json` 90013; polarity record; RECENT line. 27 `[cj:]`, 32 `[var:]`, 2 `[ed:]` (0652B, 0688A). Coordinator viewed the head and part of § 32.
**MEASURED COST, Book III (45.7K words): 4.97M** = Opus 4.70 (stints 3.15 · harmonise 0.90 · blind reads 0.65) + Sonnet 0.27. Opus = 103K per 1,000 words. IV ≈ 4.8M, V ≈ 6.6M all in.
- ⬜ Wilson: DRAFT About → strip → `englishState: "ours"` on 90013 in `data/pl-pieces.json` + `--pieces-only` → last lines of Books I and II's Abouts ("Book III is here too; Books IV and V are to follow", with links) → rebuild all three → ONE deploy → push.
- NEXT after that (Wilson's order): Maximus Letters B, C (rights), E → rebuild Maximus Vol. I → then Book IV, own go.

## ✅ BOOK III LIVE 2026-12-24 (Wilson: "Yes") — dpl_A3bgPqgSVyhaCV3vsj8CJ5Ji9aqU; live = local for I, II, III and the cruces page.
- NEXT: Maximus Letters B, C, E + Vol. I rebuild (price first). Book IV (90014) after that, own go.

## BOOK IV (90014) OPENED 2026-12-24: GO (Wilson "Ok on both", ≈5.1M: Opus ≈4.7M + Sonnet ≈0.4M). 42 chunks, 43,861 words, 166 turns (83 / 83, no double names), stints S20–S27 (`STINTS-IV.tsv`). Ends at a LOCAL build.

## Book IV letter check (2026-12-24)
- Free sweep of 42 chunks, then ONE Sonnet reader on 174 disputed words (0.10M). 23 broken type, 20 differences; **15 patches** in `data/tei-patches/90014.json` (0767A *fateri*, 0777 *deserere*, 0783 *instabilitas*, 0792 *secundam*, 0798 *sine nuptiis*, 0806A *certa*, 0818 *Origenem*, 0858 *captivitate* …); re-chunked.
- Left as our file has them, plate misprints in every copy (E12): 0751 *moretur* for *movetur*, *qni*, 0775 *vei*, 0791 *hobet*, 0841 *noc*. Stops left alone: 0805D *eam.*, 0840D *passionibus.*
- ⬜ S24: 0812D/0813A *bono-|ram*? read the second half on the plate (*bonorum* expected).
- **S20 DONE** (0.47M; 182 rows, all placed; `[cj:]` 0748C, 9 `[var:]`; no text patch). Coordinator read 0746A, 0747D-0748C, 0754B-0755A, 0756D-0757B, 0758C-D: right; `[cj:]` 0748C *in homine* CONFIRMED. For R8: *vir* "man" at 0743B/0747C against § R6 "male"; "is an animal / is animal" (0755A); *abnuere* "refuse"; *notio/conceptio* both "conception".
- **S21 DONE** (0.37M; 103 rows; 4 `[var:]`; 2 small patches, both accepted, 0766B's stop included). Coordinator read 0761A, 0763D-0764A, 0766A, 0768A-B, 0769D: right. `[cj:]` 0764A *sentiat, vivat, incorporetur* FIRED. For R8: *notio* "conception" / *notitia* "notion"; Ps 48:13 *insipiens* "unwise" / Book II "senseless"; 0762C *certas*.
- **S22 DONE** (0.41M; 140 rows, all placed; `[cj:]` 0777B, 2 `[var:]`; patches 0770D *producta*, 0778D *eorum* (anchor of n425 key 16 changed in the row)). **Round 8 = 1.25M for 16.7K words.** Coordinator read 0770C, 0771C, 0772D-0773B, 0776B-C, 0777B, 0778C, 0780B-C, 0783A, 0784B: right; `[cj:]` 0777B *pateretur* CONFIRMED. For R8: 0776B *non nescirem ignorare* clearer; *signum* "mark" at 0775A against § "point"; *labi* slip/fall; *quid* "a what" / "what it is"; *solertia / peritia* both "skill".
- **R8 HARMONISED** (`HARMONISE-R8.md`, GLOSSARY § R8). Coordinator accepts all six: 0768C "denies that it is a what"; 0756B "is accidental to him"; 0771D "a notion which does not know even itself" (blind reader to test); *abnuere* "reject"; Ps 48:13 "unwise", and **owed: Book II 0575B "senseless" -> "unwise" at its next rebuild**; 0009 words count. Round 9 = S23-S25.
- **S24 DONE** (0.45M; 141 rows, all placed; 6 `[cj:]`, 4 `[var:]`; patch 0810C *intervallo*). 0812D/0813A *bonoram* IS the plate's on three copies: left (E12), English "goods". Coordinator read 0800A-B, 0801A-C, 0802A-C, 0804B, 0805C-0806A, 0808B-D, 0810A-B, 0812B-0813A: right; **all six `[cj:]` CONFIRMED** (0804B *satietatem*, 0805C *adipisceretur*, 0805D *admitterent*, 0806A *peccaturum neminem*, 0810A *si*, 0813A *passibilem*). Fixed: 0812B *nullis temporum morulis* "for no delays of times, however small". For R9: *vivebat* "was living" everywhere he argues from it (S25 has "lived" at 0814B); *geminus, aetas, concupiscere, nativitas*.
- **S23 DONE** (0.38M; 189 rows; 2 `[cj:]`, 1 `[var:]`; patches 0788D *nostram* (anchor of n430 key 28 changed in the row), 0793A *inintelligibilem*, 0793C *aut ex pluribus* once). Coordinator read 0788B, 0788D, 0789C, 0790C, 0795D, 0796B-0797A, 0798A: right; both `[cj:]` CONFIRMED (0788D *Nonne*, 0797A *irrationabiliori adhaeret naturae*). For R9: *excogitatio* one word at 0798C = 0812B; *supermachinari*; *numeri animales*; *resultare*.
- **S25 DONE** (0.46M; 157 rows, all placed; 2 `[cj:]`, 7 `[var:]`; patches 0814C *coluber*, 0824B comma, 0826B *malitiam*). **Round 9 = 1.30M for 15.9K words.** Coordinator read 0817B, 0819B-0820C, 0821B, 0822B, 0824B-C, 0828C-D: right. Rulings for R9:
  - 0819D, 0820C `[cj:]` *Igitur*: **KEEP both** (A has it; the print makes Gregory deny what Eriugena argues from him).
  - **Pattern:** *Non ergo* / *Non* opening a sentence in his Latin of Greek Fathers four times where the sense wants "therefore": 0742C (Epiphanius), 0788D, 0819D, 0820C (Gregory); very likely Greek οὐκοῦν read as οὔκουν. Cross-refer the four cruces. 0742C stays without a marker (no witness), with the crux naming the pattern. Look for more at 0797A *Non igitur* (makes sense as printed) and in S26-S27.
  - 0821B *solummodo non aperte* = "all but openly" (*tantum non*): FIXED.
  - 0824C *Si primum … intimanda fuerit*: make it readable, still literal.
- **R9 HARMONISED** (`HARMONISE-R9.md`, GLOSSARY § R9). Coordinator accepts all: 0813A reordered; *imaginatur* "is imaged"; 0824C; words counts; the *Non ergo* sentences may be questions that lost their mark (0794C, 0796A are printed as questions): keep the three markers. 0795B *in humana comparatione* -> "in the human make-up" (coordinator). Round 10 = S26, S27, the last.
- **S27 DONE** (0.41M; 110 rows; `[cj:]` 0856D, 4 `[var:]`; patch 0854C *calcaneum*, a DROPPED WORD; SETTLE-S27 row 853.569 pointed at the spot (*mulieris,* unconfirmed), the reader on the plate found it: the settle list works). Coordinator read 0845B, 0846B, 0848C, 0851C-0852D, 0853B, 0854C, 0855C, 0856D, 0857B-D, 0859B-0860A: right; `[cj:]` 0856D *es* CONFIRMED. Rulings for R10:
  - *vir ejus / vir tuus* in Scripture (Gen 3:6, 3:16): "her husband", "thy husband", with one crux line that the word is *vir*, "male" in his argument; never "thy male".
  - *figmentum*: one English through the Book as Books I-III have it ("figment"), unless the sentence cannot be understood; "fashioning" only where *figmentum Dei* is expounded with *formatio* (0852B), crux.
- **S26 DONE** (0.53M; 161 rows, all placed; 2 `[cj:]`, 10 `[var:]`; no patch). **All 42 chunks of Book IV translated; stints 3.49M in all.** Coordinator read 0831C-D, 0834D-0835C, 0836D-0837A, 0838D, 0842D-0843C, 0844B, 0845A: right. `[cj:]` 0837A *intelligeretur* and 0838D *diligeret* CONFIRMED. Rulings for R10:
  - *removere in* "shift onto", *remotio* (criminis, culpae) "shifting": as S27 at 0846B, so at 0845A-B too ("removed the crime onto the woman" reads wrongly).
  - *virum suum* 0839A "her husband" where Scripture is quoted; "the male, that is, the mind" where he argues.
  - 0835B-C, 0842D (*innocui* / *innocue*): crux only. *culpa* one word: with S27 ("fault" 0848C / "guilt" 0845A).
- **R10 HARMONISED** (`HARMONISE-R10.md`, GLOSSARY § R10); coordinator accepts 2–6; on 1, "fashioning of God" at 0812D too.
- **INTEGRATED (coordinator):** 27 TEI patches; `data/plate-notes/90014.tsv` 1,183 rows, **1,183 placed** (column marks inside anchors had to come out: the injector hides them in the text, not in the anchor); reads spliced (67); verify OK, plate-gate OK; stamped (185 paragraphs, 1,828 sentences). 16 `[cj:]`, 41 `[var:]`, 14 `[nt:]`. ⛔ **THE LATIN IS STAMPED: do not re-chunk or re-inject 90014.**
- **Blind reads A (0000–0013), B (0014–0027), C (0028–0041)** (Opus): RUNNING.
- **Blind read C DONE** (6 findings, 5 taken): 0827D-0828A "so far as it is evil itself, encompassed …"; 0856D new `[cj: Hoc]` *Hos*, CONFIRMED in Migne's own Augustine (7302); 0824C "all evil men"; 0827C "the tree above"; 0858D "earth of promise", "earth of the living" (proof texts for *terra*). Rejected: 0857B, *contra* governs all three (Greek κατά τε λόγον καὶ θυμὸν καὶ ἐπιθυμίαν, our Quaest. ad Thal. 5). 0838A double stamp s29: the Latin lacks a stop there; harmless.
- **Blind read B DONE** (6 findings, all taken): 0808B comma ("perpetrated in the order of times, their consequences"); 0787D *dum* "while"; **0797A-B new `[cj: Non]` *Igitur***, fifth of the *Non ergo* pattern (codex A; Gregory goes on to argue it); 0818C *historialiter* with "were made"; 0805D marker cites A; 0786A italics round the `[var:]`.
- **Blind read A DONE** (9 findings, all taken): 0772C "it is not undeservedly to be asked" (read as a prohibition); 0746A *ipse sanctus Deus Verbum* is the subject; 0770B *Numquid* neutral; 0779A *effectiva* "effected"; 0781A `[var:]` Gen 1:1 as in Book III; 0763A "too"; 0759A comma; 0744A; 0756C *Hic* "Here". 0764A: second construction logged. **All three reads: 21 findings, 20 taken.** No lost, added or reversed negation; one negation-scope phrase (0772C).

## BOOK IV BUILT LOCALLY 2026-12-24 — `site/pl/122/de-divisione-naturae-liber-iv/`, preflight 13/13; DRAFT About `data/work-about.json` 90014; polarity record; RECENT line. 18 `[cj:]`, 42 `[var:]`. Coordinator viewed the head and 0796B–0797B.
**MEASURED COST, Book IV (43.9K words): 5.16M** = Opus 5.06 (stints 3.49 · harmonise 0.88 · blind reads 0.69) + Sonnet 0.10, against 5.1M estimated. Opus = 115K per 1,000 words. V: use that rate.
- ⬜ Wilson: DRAFT About → strip → `englishState: "ours"` on 90014 + `--pieces-only` → last lines of Books I–III's Abouts link to IV → rebuild all four → ONE deploy → push.

## ✅ BOOK IV LIVE 2026-12-24 (Wilson: "Yea") — dpl_8KScUaigUzNX2gs46AZCQR6YZ5J2; ours; Abouts of I–III link to it; Book II 0575B "unwise". Live = local for I–IV.
- NEXT: Book V (90015, 60.3K words, ≈7M), own go.

## BOOK V (90015) OPENED 2026-12-24: GO (Wilson "Yes", ≈7M: Opus ≈6.9M + Sonnet ≈0.1M). 49 chunks, 60,277 words, 115 MAG. / 114 DISC. turns (0911D DISC. twice; 0870B *DISC* run in, given its paragraph), stints S28–S38 (`STINTS-V.tsv`), rounds 11–14. Ends at a LOCAL build.
- Free scan sweep DONE: 4 copies, no page missing, 199 disputed words (23 batches), 215 SETTLE rows for S28–S38. Sonnet reader RUNNING.
- **Sonnet reader DONE** (0.35M; 199 items, 23 batches): 155 ok, 19 broken type, 4 states. **11 patches** in `data/tei-patches/90015.json` (0873 *mutatam*, 0877 *sentiant*, 0879 *intellexisse*, 0908C *praelatus*, 0916A *sinit*, 0935D *penitusque*, 0943 *voluntatum*, 0945 *contemplationibus*, **0981 *omnes homines*, a dropped word**, 1003B stop, 1015 *aequaliter*); re-chunked, 60,278 words.
- Refused: 0947 *solem* (coordinator saw the plate: a broken u; *solum* stands). Left: 0937 *a me*, 0885 *illa*, 0863 *his* (broken type); 0975 *occurit* is Lyon's own (E12). 1013 dash is already in our file.
- ⬜ For the stints: 0883 stop after *igneum*, 0905 *se*, 0933 stop after *transmutatio*, 0949/0950 *est.* / *est,*, 0963 *praeter*.
- Round 11 = S28, S29, S30: RUNNING (Opus).
- **S28 DONE** (0.45M; 141 rows, all anchors placed; `[cj:]` 0863D, 2 `[var:]`; no text patch, but the stop of *DISC.* 0870B added to the layout patch: takes effect at the re-chunk before integration). Coordinator read 0861A, 0862B-0863A, 0863D, 0866B-0868C, 0870D-0871A, 0872B, 0873B-0874B: right, no negative lost. `[cj:]` 0863D *proprie* CONFIRMED (his own commentary on Dionysius, 9180 0234A). For R11: *adunatio* "unification" (S29, 0874B) against "making one"; *recursus / recursio* "running back"; *refundere* "pour back"; *perditio*; *ne* "May he not perhaps" (0862D) for the About.
- **S29 DONE** (0.44M; 85 rows, all anchors placed; `[cj:]` 0874D; no patch). Coordinator read 0874D, 0877D, 0879C-0880B, 0882A, 0884B, 0884D, 0885B-0886A, 0887D, 0888C-D, 0889C-0890B: right, no negative lost. `[cj:]` 0874D *deprehendatur* CONFIRMED (the second *non* only resumes the first; 0875A-B say every bestial motion is found in fallen man). 0890A crux only. For R11: *transire* at Luke 21:33 "pass over" against Book III "pass away"; *absorbere* "swallow up"; *exaggeratio* "heaping up"; *perire / interire*.
