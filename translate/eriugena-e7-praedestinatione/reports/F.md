# E7 stint F report: chunks 0026–0030 (PL 122.423B–440A, leaves n248–n256)

**Chunks written:** `src/english/9179/0026.md`–`0030.md` (end of Cap. XVI, XVII, XVIII, XIX, Epilogue to *Explicit*).
Frontmatter verbatim. Cruces: `src/english/9179/cruces-F.md` (with TERMS ⚑).

**Leaves read (corners):** n248 423/424 · n249 425/426 · n250 427/428 · n251 429/430 (Princeton, archive smeared) ·
n252 431/432 · n253 433/434 (Princeton, archive smeared) · n254 435/436 · n255 437/438 (Princeton, archive left edge
clipped) · n256 439/440. Map `leaf = (odd col + 73)/2` held. Archive leaf + Google Princeton PA<odd> on every leaf;
OCR diff of every column. Images deleted.
Reads: `data/briefs/9179-PLATE-READS-F.json` (9 entries).

**`[var:]` fired (2, both on plate-read columns):** 0428C *Omnis ordo a Deo est* (Rom 13:1); 0431A *destinati filii
Dei in virtute* (Rom 1:4). No `[sic:]`, `[cj:]`, `[d:]`.

**VL/NOTAE per leaf vs inventory** (`data/briefs/9179-PLATE-NOTES-F.tsv`, 130 rows: 80 vl, 4 vl-prose, 46 fn):

| leaf | placed | vs inventory |
|---|---|---|
| n248 | VL 3–13 (3, 6, 7, 9 vl-prose), NOTAE b–d | VL 1–2, NOTA a left to E (seam) |
| n249 | VL 1–14, NOTAE a–i | = (d–i faded, read on Princeton) |
| n250 | VL 1–13, NOTAE a–e | = |
| n251 | VL 1–5, NOTAE a–h | = (h runs onto n252) |
| n252 | VL 1–14 + 5*, NOTAE a–j | = (Greek in 9 VL transcribed; 3 letters flagged) |
| n253 | VL 1–10, NOTAE a, **b** | **+1: NOTA b (faded second item, *August. in Enchirid. c. 10[9?]*) not in inventory** |
| n254 | VL 1–5, NOTAE a–d | = |
| n255 | VL 1–10, NOTAE a–e | = |
| n256 | VL 1 | = (rest of page is 9177, none taken) |

Dry run on a scratch copy (F rows only): 130/130 injected, 0 skipped; `verify-english` then clean on 0026–0030.
One anchor (n255 NOTA c) had to be widened because 0001 (Floss's summary) repeats the phrase.

**Seam leaves:** n248 (E above 0423B), n256 (9177 below the rule).

**Negations (Latin / English):** 0026 42/42 · 0027 53/54 (mapped) · 0028 70/70 · 0029 48/47 (two *nisi* "other than",
*excepto* "except") · 0030 38/38. All carried.

**TEI/plate differences:** none filed (`data/briefs/9179-PENDING-TEI-PATCHES-F.md` lists the sites looked at:
*liis*, *deferit*, ἀγάπῃ subscript, πρόθεσινΘεοῦ spacing, 0437A comma).

**Cruces needing a human:**
1. 0423B text "seventh psalm" vs Floss NOTA b "Ps. VI".
2. 0425C *Recludit* "shuts up".
3. n249 NOTA d chapter 5[4]; n253 NOTA b chapter 10[9 or 0] (n252 d cites the same as c. 110).
4. n252 VL 4, 5, 8 Greek letters; VL 5* "Conc.".
5. 0431B ἀγάπῃ subscript undecidable.
6. n256 VL 1 (*Explicit* added by a later hand): classed `vl`; reclass to `vl-prose`?
7. 0436C *aethereum spiritum* sense.

**Chunks found clean:** all five (text = twin at word level).

**Expected verifier k (Latin 0 / English k until merge):** 0026 16 · 0027 7 · 0028 15 · 0029 5 · 0030 7.

**TERMS ⚑:** rack (*torquere*), comeliness/comelily (*honestas*), seemly (*decorus*), prevision/predefinition/destination
parallel set, well-willing (*benevolus*).

Constraints kept: no sub-agents, commits, API calls; no shared file written; injector/chunk-work not run in the real
tree; Brennan not consulted.
