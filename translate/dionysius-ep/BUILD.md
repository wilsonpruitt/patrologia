# BUILD record — Pseudo-Dionysius, *Epistulae* I–X (local build, 2026-12-09)

Page `/pg/3/epistulae/` (site/pg/3/epistulae/index.html); cruces `/cruces/pg/3/epistulae/`. Local only: nothing committed, pushed or deployed. Model: `translate/dionysius-dn/BUILD.md` (and EH's). ⚠ kt-apply was NOT run (checked/ is final, hand-repaired); checked/ and ruled/ were not touched.

## Chain, in order
1. `notes/place.py` -> 160 placed, 0 unplaced, 0 missing, 0 in no chunk.
2. `scripts/ep-tables.py` (new; adapted from dn-tables.py; run AFTER place.py, idempotent; place.py regenerates APPARATUS.json, so the order matters):
   - **CHUNKS / ep-00N.md ranges unchanged** (ep-001 already starts at p0533:3, the title line).
   - GREEK-DROPS 25 (the 24 Step-0 rows, + p0533.4-5, the Latin «EPISTOLAE» title lines inside the chunk, − p0537.4, the Latin «EPISTOLA V.» line, which now hosts the restored Ep. V address).
   - GREEK-BREAKS 33, rewritten as plain line numbers (the Step-0 rows had «7-9», «4-8», «3 (restored…)»): work title, then head / address / (subtitle) / body of each of the ten letters.
   - GREEK-PATCHES +23 `EP-TABLES` rows: (a) title block on p0533.3 = «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ ΕΠΙΣΤΟΛΑΙ.» (lines 1-2 from RESTORED-LINES, line 3 = p0533.3), with a `¶` so it is TWO Greek paragraphs (ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΕΠΙΣΤΟΛΑΙ.): the English sets «THE LETTERS» and an italic line, and the aligner's italic-subhead rule needs one Greek paragraph per English one (with one Greek title paragraph, 2 paragraphs fell back, 94.3 %; with the split, 100 %); (b) the **Ep. V address** «ΔΩΡΟΘΕῼ ΛΕΙΤΟΥΡΓῼ.» hosted on p0537.4; (c) **Ep. III head stays «ΕΠΙΣΤΟΛΗ Γ.»** as printed (no patch); (d) italic `*…*` on the ten addresses (Ep. X's three lines open/close), the plate's italic caps (Ep. VIII/IX subtitles were italic already); (e) **call marks off the Greek**: p0546.40 «»» glued to ἀφορίζεσθαι (= variant call 92, as ruled) and the same defect at p0543.47 αὐτῷ», p0548.4 πάντα» (plate: superscript «99»), p0548.6 σώζοντοςʃ (plate: «1»), p0548.26 ʃ Ἄπαγε, p0549.15 δικαιωτοῦ», p0554.29 γράμμασιʃ, p0556.43 ἀνακλινεῖʃ, p0556.49 πλησμέναʃ, p0559.28 ἀγαθότητιv: each stands on a word with a placed variant. The real printed quotation marks «Ἔξιθι,» (p0544.25, read at the plate) stay.
   - APPARATUS: c2.4 (p0548 l.16) re-anchored αὐτόν -> αὐτὸν (the word as the plate prints it; the acute matched a later αὐτόν beyond the next column anchor and the note was dropped, 159 of 160, as EH's p0278 μέν). Now 160 of 160.
3. `kt-to-site.py dionysius-ep` -> mark-sentences (36 ¶, 198 s) -> `DEDUP_LABELS=1 WIDE_PARA=1` align-sentences: **36/36 paragraphs sentence-level = 100.0 %**, 3 ragged groups, 5 wide beads, ratio 1.17 -> verify-english-pg OK -> plate-gate OK (0 markers, 26 reads) -> build-site (build-work-page-pg 26 column blocks, index-work-pg, cruces, landing, …) -> build-lookup-grc -> scan-raw-markers clean (238 pages) -> preflight 13/13, exit 0.
4. Data (all by targeted insertion, JSON validated): `data/pg-works.json` entry `dionysius-epistulae` (slug `epistulae`, citRange "PG 3, 1065–1120", no englishState, translationStatus "exists"; Parker 1897 = Works Part I and Luibheid–Rorem 1987; **Rolt 1920 did not translate the Letters**: our record SCOPE-FACTS says Rolt = DN + MT only), `data/plate-reads.json` (26 Greek pages; p551 and p558 are Latin only and carry no read), `data/work-about.json` `pg:dionysius-epistulae` (DRAFT), RECENT line in `scripts/build-landing.mjs` (DRAFT), `data/polarity/dionysius-epistulae.json` (A 101 + B 69 particles + 78 α-privatives, 0 polarity flips, 2 scope blurs fixed). `data/volumes.json` backed up before build-site, restored after (build-site rewrites it); coverage.json untouched.

## Shared-script changes
- `scripts/kt-to-site.py`: **`CONF['dionysius-ep']` only** (+4 lines: prefix ep, cmap pg003, `editor='Corderius'` as RUN.md said (the key is not read anywhere), xml None, `multinote=True`; no read_order, no nth, no twins). No logic touched, so MT/CH/EH/DN outputs cannot change (the diff is one added dict entry; their builds were not re-run). No other shared script was changed (`kt-scaffold.py` WORKS got its entry in Step 0). New: `scripts/ep-tables.py`.

## Checks of the built page
- Column anchors (26, in order, 1065…1120): 1065 1068 1069 1072 1073 1076 1077 1080 1081 1084 1085 1088 1089 1092 1093 1096 1097 1100 1104 1105 1108 1109 1112 1113 1117 1120. 1101/1102 (p551) and 1115/1116 (p558) are Latin only (Ep. XI, Cordier's notes): no Greek anchor, resolver goes to the nearest preceding one.
- 160 `notecite` spans on the page (each of the 160 APPARATUS rows is in the Greek source, «Placed in the text: 160 of 160»).
- Alignment 100 %; 81 band spans (= GREEK-BANDS 81 rows); 197 English notes (23+24+58+39+24+19+10 per chunk) all in the cruces page; `DRAFT` occurs once on the page, in the About; badge «New English translation»; the Greek column has no `»`/`ʃ`/digit calls left (one printed «…» pair, p0544.25).
- Greek defects seen, NOT fixed (checked/ is final): combining-mark forms «Ἀ̔́για» (p0544.26 Ἅγια) and «ἰ̔δρυμένη» (p0553 ἱδρυμένη) are decomposed breathings; otherwise as PLATE-FIXES.

## Open / not done
- Greek paragraphs are by letter part (title ×2, head, address, subtitle, body); inside a body the English paragraphs pair at sentence level (3 ragged groups).
- No Latin-companion link: Eriugena wrote no commentary on the Letters and there is no live page.
- Owed to Wilson: About read, `englishState: "ours"`, deploy.
