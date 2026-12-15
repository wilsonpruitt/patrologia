# VICA7 blind read: reader C

Scope: 11514 chunks 0009 to 0017, then 0000 to 0008, then 11328/0000. Every layer was read line by line against its Latin twin: the verse, Clichtove's introductions, and the notes (`[cl:]` against `[nt:]`). Nothing was sampled. I formed the findings before opening any cruces file. Afterwards I checked each finding against `src/english/11514/cruces-S1..S4.md` and `src/english/11328/cruces-S1.md`, and marked it **logged** or **new**. No chunk was edited.

Citations: ⟦pN⟧ is the paragraph id in the chunk. "XXIV 31" is the line of the prose, and "XXVI:29" is a note key.

## A. Our defects

### A1. Negation scope moved (neg, MEDIUM) — 0011 ⟦p120–122⟧, XXIV 31–33
- **Latin:** *Nescit sancti nox obscurum: / Ut in poenis quid impurum / Fide tractet dubia.*
- **English:** "The night of the saint knows no darkness: / So that in pains anything impure / He should handle with doubtful faith."
- **Problem:** The *ut*-clause is a result clause governed by *nescit*: the night knows no darkness *such that* he should handle anything impure with doubtful faith. With the colon and "So that", the English reads the result as positive: he does handle impure things with doubtful faith. That is the opposite of the sense. Clichtove's source responsory (*Mea nox obscurum non habet*) confirms the negative.
- **Fix:** "The night of the saint knows no darkness, / Such that in pains anything impure / He should handle with doubtful faith." Alternatively, keep the plate's colon and write "Nor in pains does he anything impure / Handle with doubtful faith". The first is closer.
- **Status:** the rendering is recorded in cruces-S3 l.110 without comment. The scope problem is **new**.

### A2. Agency lost (err, MEDIUM-LOW) — 0010 ⟦p139–140⟧, XXII 67–68
- **Latin:** *Crucifigi se testatur / In hoc Christus iterum.*
- **English:** "He bears witness that crucified / In him is Christ again."
- **Problem:** The subject of *testatur* is *Christus*: Christ declares that he himself is crucified again in Peter (the *Quo vadis* scene of note XXII:67). The English moves Christ into the subordinate clause and leaves "He" in front. The stanza is about Peter, so the reader takes Peter to be the one bearing witness.
- **Fix:** "Christ bears witness that crucified / In him he is again." The words stay inside the stanza (LS1).
- **Status:** **new**.

### A3. Referent changed (err, MEDIUM) — 0012, note XXVI:29 (lemma *Permissus ab apostolo*)
- **Latin:** *… Deum suum quem hactenus coluerant cernere possent.*
- **English:** "… the God whom they had hitherto worshipped."
- **Problem:** The note's story is that the apostle lets the idol-worshippers see the demon they had served. *suum* is dropped and the capital G makes it the true God, so the sense is reversed.
- **Fix:** "their god whom they had hitherto worshipped".
- **Status:** **new**. Cruces-S3 l.212 covers other matters in XXVI:29.

### A4. Reference re-bound by a passive (err, LOW-MEDIUM) — 0008 ⟦p39–40⟧, XVII 37–38
- **Latin:** *Sic pro posse nocuit: / Nec pro voto potuit: / Quia suos aluit / Christi providentia.*
- **English:** "… Because his own were nourished by / The providence of Christ."
- **Problem:** The passive leaves "his" bound to the persecutor, who is the subject of the two lines before. In the Latin, *suos* belongs to Christ's providence: his own, meaning the saints.
- **Fix:** "Because Christ's providence / Nourished his own." The two rows swap inside the stanza, which LS1 allows. Alternatively: "Because Christ's own were nourished by / The providence of Christ." That second version repeats a word.
- **Status:** the passive is logged in cruces-S2 l.215 as a choice made "to keep the subject at the row's end". The reference problem is **new**.

### A5. Speaker changed (err, LOW) — 0015, note XXXII:32 (lemma *Fallacis Mercurii*)
- **Latin:** *propemodum vera dixerunt, nempe Mercurii nomine, dæmon intelligitur, …*
- **English:** "said what was almost true, namely that by the name of Mercury a demon is understood, …"
- **Problem:** "that" makes Clichtove's own gloss (*nempe … intelligitur*) the content of what the pagan poets said.
- **Fix:** "said what was almost true: by the name of Mercury, namely, a demon is understood, …"
- **Status:** **new**.

### A6. Clause added (err, LOW) — 0016, note XXXIII:46 (lemma *His quadrigis deportatur*)
- **Latin:** *equos varios*
- **English:** "horses of various colours"
- **Problem:** "of colours" is added. It is the Vulgate sense of Zech 6:3 *varii*, but it is not in Clichtove's text.
- **Fix:** "various horses", or "dappled horses" if the Zechariah sense is wanted. Either way, no added noun.
- **Status:** **new**. Cruces-S4 l.253 records only the source.

### A7. Gerundive read as a participle (err, LOW) — 0011 ⟦p174⟧
- **Latin:** *Contemplanda bona Christi:*
- **English:** "Contemplating the good things of Christ:"
- **Fix:** "The good things of Christ to be contemplated:" or "Good things of Christ, to be contemplated:".
- **Status:** **new**.

### A8. Noun read as a participle (err, LOW) — 0001 ⟦p10⟧ (III)
- **Latin:** *Eva luctum: vitae fructum*
- **English:** "Eve mourning: the fruit of life"
- **Problem:** *luctum* is the noun "grief" and the object of the gapped verb: Eve brought forth grief.
- **Fix:** "Eve grief: the fruit of life".
- **Status:** **new**.

## B. Migne's defects (report, don't fix)

| # | Place | Latin | What | Status |
|---|---|---|---|---|
| B1 | 0014 XXX intro | *hominem, leonem, bovem et vitulum* | The eagle is missing and ox and calf are counted as two, against notes XXX:3/5/25/50. English is faithful ("man, lion, ox and calf"). HIGH | logged S4 l.119 |
| B2 | 0004 XI 3 ⟦p82⟧ | *Patri reverentia* | Received text *Pari* ("with equal reverence"). English renders the plate: "With reverence to the Father". MEDIUM | logged S2 l.52 |
| B3 | 0012 XXV:8 | *Area virga* | for *Aurea*; `[cj:]` owed | logged S3 l.208–225 |
| B4 | 0003 VII:27 / VIII:59 | *(Isa. VI)*, *(Luc. II)* | locators, should be IX and XI | logged S1 l.310, 327 |
| B5 | 0005 XIII:40 | *(Exod. I)*, *(II Reg. II)* | locators, should be XIV and XI | logged S2 l.342 |
| B6 | 0008 XVIII:37 | *(Rom. II)* | Rom I | logged S2 l.417 |
| B7 | 0008 XVII:57 | key *Vers. 57* on line 67 | key slip (s262 prints 67) | logged S2 l.404 |
| B8 | 0008 XVII:17 | *orationis studium atque electionis* | *lectionis* likelier. "of choice" as printed | logged S2 l.394 |
| B9 | 0016 XXXIV:41 | *in vicesimo primo versu: Nos ad sanctorum gloriam* | That row is line 49 (couplet 25, quatrain 13). Clichtove's "21st verse" fits no division I can find. Rendered literally. LOW | **new** |
| B10 | 0006 XV:27 vs XV:58 | *decimo septimo* (oil from the tomb), *vicesimo primo/secundo* | On a single stanza division the 17th and the 21st/22nd can't all fit; one count is off by one. Carried as numbers. LOW | carried in S2 l.370; the inconsistency is **new** |

Checked and fitting: Clichtove's verse and syllable counts in I intro and I:19; III:34 and III:45; VI:5 and VI:10; XIII:19 (10th verse, 3rd clause); XVIII intro; XVIII:31 (14th, 16th). In XVII intro, 9/10 and 13/14 fit by tercets. 19/20 and 24 fit only if the four-row stanzas ⟦p47–50⟧ and ⟦p51–54⟧ count as two verses each, which is Clichtove's division, not a defect.

## C. Clean chunks
Clean means no finding of ours. Migne-only items are noted.
- **11514:**
  - 0000
  - 0002
  - 0003 (B4 only)
  - 0004 (B2 only)
  - 0005 (B5 only)
  - 0006 (B10 only)
  - 0007
  - 0009
  - 0013
  - 0014 (B1 only)
  - 0017
- **11328:** 0000 (*enerabili* → "venerable" is a silent dropped initial; *par sine morte pari* rendered rightly).

Chunks with findings:
- 0001 (A8)
- 0008 (A4)
- 0010 (A2)
- 0011 (A1, A7)
- 0012 (A3)
- 0015 (A5)
- 0016 (A6)

## D. Rejected candidates (with reason)

**Plate misprints that s262 corrects, so the English is right (LS10), or items already ruled or logged:**
- **0009, XX:82:** *Nox Diei* → "The voice". The plate has *Nox* for *Vox* and s262 corrects it (S3 l.173). This is not Scripture from memory.
- **0010, XXII:1:** *Ergo sum pastor bonus* → "I am". The plate has *Ergo* for *Ego* (S3 l.177). The same slip appears at XI:20-21 (S2 l.299).
- **0009 silent repairs (S3 table):**
  - XX:52 *pariem*
  - XIX:15 *nomeu*
  - *gemine*
  - *deceptam*
- **0011:**
  - *surat* and *ascendit* are LS10 class.
  - Lemma *Itidem* against verse *Iidem* falls under LS9.
- **0012, XXV:37:** *ipse regum* → "the King of kings". s262 reads *rex regum* (S3 l.200).
- **0013:**
  - XXVIII:11 *facta* → "false" follows RULING T7-4 (s262 *falsa*).
  - XXVIII:43 *accommodari* → "more fitted" is logged (S3 l.214).
- **0014:**
  - XXX:45 *nota una* is logged.
  - *jungebuntur* is logged.
  - XXIX:12-13 *solvens* is logged.
  - The XXIX:24 lemma *forma* against verse *figura* is as printed.
- **0016, XXXIII:9:** *videndi* → "living". `[cj:]` owed (S4 l.166, 183).
- **0001, III:28:** *in arca* → "threshing-floor". s262 reads *area* (S1 l.218).
- **0003:** these are logged (S1 l.231–232):
  - VII:16 *contendens*
  - VII:24 *sunt*
  - VII:27 *apte*
- **0004, notes:** these are logged in S2:
  - XI:16 *pœnitentia* → "power"
  - XI:38-39 *affectus*
- **0005, XII:57:** *induitu* is logged.
- **0007:**
  - XVI:65 *tumultum* and *sanitis* are logged.
  - XVI:19 *patentibus* → "more openly", and XVI:48 *aecrevit*: silent and harmless.
- **Eye-skips, all ruled** (the English follows the corrected printing):
  - 0000 II:34
  - 0002 VI:33
  - 0006 XV:58 (S2 l.371)

**Renderings that hold:**
- **0009:**
  - XIX 44–48: "conquer" is supplied for the gapped *vincunt* (LS4, logged S3 l.40).
  - XX 112–113: subject and object exchange rows inside the stanza (logged S3 l.65).
- **0010, XXI ⟦p28⟧:** *aetate praematura* → "past its time". The context (the aged parents of the Baptist) needs "over-ripe" rather than "premature".
- **0002:**
  - VI ⟦p121–122⟧: whole rows swap inside the stanza (LS1).
  - V:25: "forbade … that he should not sacrifice" keeps the *ne* (S1 l.222).
- **0003, IX ⟦p134⟧:** "Before the Gospel light" repeats the gapped *praecessit*.
- **0003, IX ⟦p129–131⟧:** the passive keeps row order.
- **0008, XVIII 35:** "And unconquered his constancy" is verbless as printed (S2 l.241).
- **0013 ⟦p27⟧:** "neither" is added, but *nec … valet* governs both clauses.
- **0010:** *hic ei hæc* and *dommos* are normalised inside Latin quotations. This is typographic only and does not change the sense.
- **English chunks one line longer than the Latin (0006, 0007, 0008, 0010):** the extra line is a blank after the `##` header. It is not content.

## E. Negation table

The counts are regex-based, Latin/English, per layer. Every mismatch was read and is explained.

| chunk | verse | intro | notes | explanation of every mismatch |
|---|---|---|---|---|
| 0000 | 6/9 | 3/3 | 19/21 | "without" for *absque/foris*; "nay" for *imo*; II:34 English has a negation the Latin lacks (the ruled eye-skip) |
| 0001 | 5/5 | 2/2 | 19/23 | "without" for *absque/citra*; "nay" for *quinimo*; "beyond doubt" for *haud dubie* |
| 0002 | 3/2 | 0/0 | 11/14 | verse ⟦p122⟧ *nescia* → "unknowing" (not matched); V:25 "that he should not" keeps *ne*; "nay"/"without" idioms |
| 0003 | 19/19 | 0/1 | 36/35 | intro *indubitato* → "without doubt"; VII:27 *nequitiarum* is a regex artefact |
| 0004 | 21/20 | 4/4 | 33/34 | ⟦p38⟧ *nequitiam* is a regex artefact; XI:34 *exors* → "without part in" |
| 0005 | 1/1 | 5/5 | 33/32 | XII:7 *nequam* artefact; XII:29 *nequitias* artefact; XIII:67 *quinimo* → "nay rather" |
| 0006 | 3/3 | 2/2 | 8/9 | XV:58 eye-skip: English follows s262's *non tamen* (ruled) |
| 0007 | 3/4 | 1/1 | 5/6 | ⟦p45⟧ *indiscrete* → "without discernment"; XVI:4 *haub* (misprint) not matched |
| 0008 | 10/10 | 2/3 | 13/10 | intro *quinimo* → "Nay more"; XVII:57 *prohibuit ne* → "forbade it to be touched"; XVII:72 *Nescio quis* → "Some … or other"; XVIII:13 *nemo … nisi* → "no one … except" ("no one" counts once) |
| 0009 | 21/21 | 0/0 | 30/33 | "nay" for *imo/quinimo*; "without" for *foris/absque*; *nisi* → "but/except" |
| 0010 | 9/9 | 1/1 | 17/16 | *nonnulli/nonnunquam* → "some/sometimes" |
| 0011 | 17/18 | 1/1 | 23/21 | verse: "without" for *absque*. Notes: *nesciunt* → "cannot" (counted); *nonnulli* → "some". ⚑ A1 has matching counts but moved scope |
| 0012 | 16/16 | 0/0 | 24/24 | — |
| 0013 | 13/13 | 4/5 | 38/39 | intro "without" for *citra*; ⟦p27⟧ "neither" (*nec* governs both); *annihilat* → "brings to nothing" |
| 0014 | 1/1 | 0/1 | 3/4 | "without" for *absque*; "beyond doubt" for *haud dubie* |
| 0015 | 4/5 | 0/0 | 10/10 | verse "without" for *absque/foris* |
| 0016 | 8/7 | 2/2 | 16/17 | verse ⟦p80⟧ *nescia* → "ignorant of" (not matched); notes ⟦p65⟧ (2/3): *non … nulla* → "not … no", plus "without" for a non-negative preposition, which is regex only |
| 0017 | 8/8 | 0/0 | 13/15 | XXXV:19 *nee* (= *nec*) not matched; "without" for *absque* |
| 11328 | 1/1 | 0/0 | 0/0 | — |

No dropped or added negation was found in any layer. The one negation defect is a moved scope (A1), and its counts match.

## F. Counts
- Our defects: 8 (neg 1, err 7). One is medium (A1); two are medium or medium-low (A2, A3); one is low-medium (A4); four are low (A5–A8). All are **new**, though the renderings behind A1 and A4 are recorded in the cruces without a flag.
- Migne/Clichtove: 10 (B1–B10). Eight are logged; B9 and the B10 inconsistency are new.
- Register/LS breaches: none beyond A7 and A8, which are grammatical readings.
