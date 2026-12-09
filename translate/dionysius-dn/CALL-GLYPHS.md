# Call-mark glyphs in the DN and EH Greek (2026-12-09)

Migne prints each variant call as a small superscript numeral after a word. Kraken read them as `»`, `ʃ`, `«`, a Latin `v`, or a coronis glued to the word, and read the gutter band letters (A, B, C, D) and a stray Latin `q` the same way. None of it is Greek. Same repair as the Letters (`scripts/ep-tables.py`, `translate/dionysius-ep/BUILD.md` item (e)): **build-level patch rows**, `verify/GREEK-PATCHES.tsv`, written by `scripts/dn-tables.py` (the `CALLGLYPH` table) and `scripts/eh-tables.py` (2 rows). `checked/` and `ruled/` were not touched; kt-apply was not run.

## Counts

| work | glyphs in the built Greek before | stripped | kept (printed quotation marks) |
|---|---|---|---|
| DN `dionysius-de-divinis-nominibus` | 8 ʃ + 28 » + 5 « = 41 | 39 | 2 (p0365.1 `«` and p0365.2 `»`, one pair) |
| DN extras (not »/ʃ/«) | 7 (`v` x2, `A`, `q,Β`, coronis x3) | 7 | 0 |
| EH `dionysius-de-ecclesiastica-hierarchia` | 2 » | 2 | 0 |
| MT, CH | 0 | 0 | 0 |

DN total 46 rows. Letters: no new glyph rows (their 23 existing EP-TABLES rows stand; built Greek has `«Ἔξιθι,»` only, p0544.25).

## Classification and evidence

"APP" = `translate/dionysius-dn/notes/APPARATUS.json` has a call on that word/line. Rows without APP were read at the plate (`raw/kraken/dionysius-dn/pages/`, 600 dpi upsampled from ~150, crop at the glyph's Kraken coordinates, 2x). The classes: **call** (a): superscript variant numeral; **band blob** (a): the gutter band letter read as a glyph (its `[b: X]` marker is already carried by GREEK-BANDS, so no band is lost); **stray** (a).

| page.line | from | class | evidence |
|---|---|---|---|
| p0294.6 | `ἀγνωσία»` | call | APP c1 ἀγνωσία (γρ. ἀγνωσίας); plate: raised numeral after the word |
| p0294.22 | `ἀοριστίαʃ` | call | APP ἀοριστία |
| p0294.29 | `αὐτὴ»` | call | APP αὐτή |
| p0295.26 | `παρακινουμένωνʃ` | band blob C | no APP; plate: no numeral, the gutter C (GREEK-BANDS row, y=3486) read as ʃ |
| p0298.39 | `ἀρχηγικὴ»` | call | APP |
| p0318.33 | `ἀνατίθεσθαι».` | call | APP |
| p0319.8 | `βιάσαιντο«η,` | call | APP (περιγράψαιντο, D.); plate: raised «67» before the comma |
| p0321.10 | `οὐδενὶ»` | call | APP |
| p0321.12 | `πολλὰ»` | call | APP |
| p0321.20 | `ἑκάστῳ»` | call | APP |
| p0325.15 | `δὲ᾿` | call | APP δὲ᾿ (anchor carries the glyph); plate: raised «31» |
| p0325.23 | `προσαγωγῇ»,` | call | APP |
| p0325.44 | `,)»` | stray | no APP; plate: «πολλοὶ,) ἀλλ᾿» prints no mark between the ) and ἀλλ᾿; the » is not on the plate |
| p0340.23 | `«τῆς` | band blob C | no APP; plate: gutter C (band row y=3676) before τῆς, read as « |
| p0342.17 | `συνησθήμεθαʃ,` | call | APP |
| p0342.19 | `ῥητὰ»` | call | APP |
| p0347.11 | `εἶναι»` | call | APP |
| p0348.11 | `ἀναγωγικαὶ»` | call | APP; plate: raised «78»; a band B row also sits on the line |
| p0350.25 | `ὄνταv,` | call | APP (ὄνταv); plate: raised «94» after ὄντα |
| p0351.4 | `αὐτὰς»` | call | APP |
| p0351.11 | `περιέχουσαʃ` | call | APP |
| p0351.25 | `θεολόγωνʃ` | band blob C | no APP; plate: gutter C (band row y=3650) after θεολόγων |
| p0353.32 | `ἓν»,` | call | APP |
| p0353.47 | `τελικὴ»,` | call | APP |
| p0354.9 | `ὁμοταγῶν»,` | call | APP |
| p0358.22 | `τἀγαθοῦ»,` | call | APP |
| p0360.31 | `δὲ»` | call | APP; plate: raised numeral after δὲ; band C row on the line is separate |
| p0360.51 | `ἐπὶ»` | call | APP |
| p0363.46 | `συγγίνονται»` | call | APP |
| p0410.30 | `ʃἄλλων` | band blob C | no APP; plate: gutter C (band row y=3719) before ἄλλων; [b: C] is already emitted |
| p0410.45 | `προῦφέστηκεʃ,` | call | APP |
| p0413.5 | `ἕνωσινv,` | call | APP (ἕνωσινv); plate: raised «91» after ἕνωσιν (only the v goes; the ν is Greek) |
| p0429.6 | `ροῦ»,` | call | APP (χωρίου, M. Sc.) |
| p0429.18 | `γὰρ᾿` | call | APP γὰρ᾿; plate: raised «1» |
| p0434.10 | `ἡ᾿` | call | no APP; plate: a raised mark between ἡ and ὑπέρσοφος (the coronis is not Greek here: ἡ is not elided) |
| p0435.1 | `ἀναί-A` | band blob A | no APP; plate: gutter A (band row y=302) after the hyphen; stripping it lets the word join (ἀναί-|σθητον -> ἀναίσθητον) |
| p0435.44 | `τοῦ-«` | band blob D | APP αὐτοῦ is the previous word; plate: gutter D after the hyphen, read as «; stripping lets τοῦ-|το join (τοῦτο) |
| p0446.24 | `ἀπειραγάθου»` | call | APP |
| p0446.44 | `φυλάττειʃ·` | call | APP |
| p0456.11 | `q,Βἁπάντων` | Latin letter + band blob B | no APP; plate: the line opens with the Latin «quæ sunt,» of the facing column and the gutter B (band row y=1634) |
| p0469.9 | `ἐπιβάλλουσα»` | call | APP |
| p0469.11 | `ἀλύτου»` | call | APP |
| p0470.12 | `αἰῶνός»` | call | APP |
| p0475.29 | `ἐπισκοπήσωμεν».` | call | APP |
| p0477.14 | `εργήσωμεν»,` | call | APP |
| p0491.37 | `«προσυπακούειν` | call | no APP row on this line, but the note «r. posterius non habet.» of μεθόδους stands immediately before it; plate: raised «66» at the line start |

## Kept (b): genuine printed quotation marks

- **p0365.1 `«Ἐν ὕλῃ …` and p0365.2 `… ὕλη·»`**: the plate prints a small « after the raised stop and a » after `ὕλη·` (full-line crop, both lines): a paired quotation of the Manichaean claim. The gutter A at the end of p0365.1 is the band (row exists), not this mark.
- EH: none. Letters: `«Ἔξιθι,»` (p0544.25), unchanged.

## EH (2, both calls)

- p0189.9 `δότως»` (θεοπαραδότως), APP c1 `θεοπαραδότων, Ch.`; plate: raised numeral after the word.
- p0268.39 `θεώσεως»`, APP `θέσεως, M. S.`; plate: raised numeral after the word.
(The other 33 EH glyph lines in `checked/` were already patched by the IMAGE-CHECK R rows; they do not reach the built page.)

## In `checked/` but not in the built Greek (no row added)

DN p0309.11, 332.1, 338.41, 386.30, 389.25, 421.19, 423.30, 450.6, 467.45, 473.29, 483.43: the build never reaches them (outside the chunk text, or already removed by a band strip row). Plate reads for the record: 309.11 call «58»; 423.30 and 467.45 are gutter blobs (C, D) with **no GREEK-BANDS row** (a band the table lacks: not added here, it would change band spans); 473.29 gutter C; 483.43 is a section sign read as ʃ.

## Side effects and flags

- Two glued blobs sat after a hyphen (435.1 `ἀναί-A`, 435.44 `τοῦ-«`); with them gone the builder closes the word: `ἀναὶσθητον`, `τοῦτο,` (previously `ἀναὶ-A σθητον`, `τοῦ-« … το,`). The band markers are unchanged.
- p0449.16 `καθ´` (U+00B4, left by an existing band strip) still shows a modifier-acute instead of the coronis `᾿`: noted, not changed (outside this task).
- 4 DN `src/english` files and the manifests change only in the frontmatter `words:` count (the stray glyph tokens no longer count as words); EH likewise (2 files).
- Apparatus anchors that carried the glyph (e.g. `ῥητὰ»`, `ὄνταv`, `δὲ᾿`) still place: the builder's letter-only fallback matches the clean word (DN 574, EH, Ep 160 notes placed; 0 unplaced).

## Two hand repairs after the first build (coordinator, 2026-12-09)

- `checked/` and `ruled/` p0435.1 `ἀναὶ-` → `ἀναί-`: the join now gives `ἀναίσθητον` (grave → acute).
- `checked/` and `ruled/` p0449.16 `καθ´` → `καθ᾿` (coronis). Knock-on: GREEK-BANDS row p-0449:16 keyed its `strip_from`/`strip_to` on the old `καθ´Β`, so the band strip stopped matching and the glued `Β` would have returned; the row's two strings were changed to `καθ᾿` (verify/ table only). The `-A` patch row at p0435.1 is unchanged.
- DN rebuilt through the full chain; the page differs from the previous build only at these two words.
- ⚠ DN hand repairs 2026-12-09 (from E8 S5's PG 3 plate checks) in checked/+ruled/: p0342.8 ἔργου → έργου (plate παρ-|έργου, join gave παρἔργου), p0323.12 (648A) Θεολογικὰς → θεολογικὰς. **Not yet rebuilt/deployed**: rebuild DN chain (as CALL-GLYPHS.md) before the next migne.app deploy.
