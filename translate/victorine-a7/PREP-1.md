# PREP-1: A7 mechanism (scripts), 2026-12-15

Prep part 1 (Opus agent), per `PREP-BRIEF-1.md`. No translation, commit, deploy, API call or sub-agent. Nothing was chunked
into `src/`, and nothing was written to `data/tei-patches/`, `data/plate-notes/11514.tsv`, `plate-reads.json`,
`coverage.json` or `data/pl-verse.json` (md5 of pl-verse.json, coverage.json, volumes.json and works.json unchanged;
`src/latin/11514` does not exist). Every test ran in `/private/tmp/claude-501/s/143311969742/scratchpad/a7-prep1/`.
T7 and T8 files appeared during the run. They were not read: the test runs use `--only T1,…,T6`.

## What changed, per file

| file | change |
|---|---|
| `scripts/lib/pl-verse.mjs` | Returns `lineNumbers` alongside `boldNumerals`. `PL_VERSE_FILE` env points the loader at another list (scratch tests only). |
| `scripts/lib/chunk-core.mjs` | (c) `IND2` = `\x07` for `<l rend="indent2">` → manifest `verseIndent2` (the spec's `\x05` is already BTITLE). (d) With `lineNumbers`, `<l n="…">` → `NUM` sentinel → manifest `verseNum` `{bodyLineIndex: "n"}`, lifted out of the text. `words()` and the incipit ignore both. `verseIndent2` is written only where it exists and `verseNum` only with `lineNumbers`, so 7783 and 9185 manifests are unchanged. |
| `scripts/inject-plate-notes.mjs` | (b) New layer **`cl`**: key `<roman>:<key>` / `<roman>:end` checked; anchor `lemma \| tail` (` / ` between the lines of a tail); placement by `placeCl()` (below). Idempotence strip, `APPARATUS` and errors learn `cl`. `byLayer` keeps its four-layer shape unless a `cl` row exists. New `--tsv <file>` and `--chunks-dir <dir>` options. With `--chunks-dir` it does a scratch run and does **not** write `coverage.json`. The numeric sequence check is still `cn`-only, so `cl` stays outside it (confirmed: 210 rows, `sequenceOk: true`). |
| `scripts/verify-english.mjs` | (b)6 `cl` joins the positional note sequence. Every `[cl:]` requires an `[nt:]` twin. The Latin `[cl:]` is stripped from the ratio, and its `[nt:]` twin is stripped by position (`cnPositions`). New checks: `[cl:]` form, and `[cl:]` is Latin-only. New `--latin-dir` / `--english-dir` options. |
| `scripts/build-work-page.mjs` | `[cl:]` renders as a block `.clnote` under its verse line, labelled `Vers. 58. —` in the Latin. Its English `[nt:]` twin, paired by position, is labelled `Verse 58. —`, or `Verses 11-12. —` for a range. `:end` gets no label. A line ending in a note takes no `<br>`. `.vin2` (3em) for `verseIndent2`. `.ln` marginal numeral, **Latin row only** (C3), floated to the outer edge of the Latin verse column. A one-line block renders as verse if it carries indent2 or a numeral. CSS gains 5 rules. New `--latin-dir` / `--english-dir` / `--site-dir` options. |
| `scripts/scan-raw-markers.mjs` | Knows `cl` and `ntcl` (the builder's internal label form). New `--site-dir`. |
| ⚠ `scripts/lib/segment.mjs` | **Outside the brief's list.** One token: `cl` added to the masked-marker alternation. Without it, `mark-sentences` put 14 `⟦s⟧` stamps INSIDE a 400-word `[cl:]` (tested). The segmenter is the only place that can fix this. |
| `scripts/a7-merge-transcription.mjs` (new) | Deliverable 2. |
| `scripts/a7-stanza-patches.mjs` (new) | Deliverable 3. |
| `translate/victorine-a7/pl-verse-entries.json` (new) | (a) The two entries for `data/pl-verse.json`: 11514 with `lineNumbers: true`, and 11328. The brief does not list that file as editable, so **part 2 merges them**. |

`preflight.mjs` was not changed. Its raw-marker check calls `scan-raw-markers.mjs`, which now knows `cl`.

## `cl` placement (`placeCl`), as built

Matching is on letters only (case, æ/œ, accents, points and spaces folded), within the prosa's own `## <roman>`
section. The rules, in order:
1. Lemma + tail. Take each occurrence of the lemma. The tail must end a line, searching from the lemma's **first**
   line through its last line + 3. That is the keyed line. A lemma can run on past it (XV:16 is placed at 16, as keyed).
2. If several occurrences survive, prefer those that open a line. If several still survive, the row is skipped.
3. The tail ends no line (a plate-vs-TEI reading in the tail: *Jordana*, *imtepuit*). The row is placed after the
   lemma's own last line only if the lemma is unique and the key is a single line, and it is reported `CHECK`.
4. The lemma is not found (Clichtove's lemma misprints: *seplucro*, *noslri*, *prœit*, *dictilibus*, *Itidem*). The row
   is placed by the tail alone only where the tail ends exactly one line of the prosa, and it is reported `CHECK`.
5. `:end` goes after the prosa's last line. The tail is used as confirmation.

A row the reader marked `no — …` is still placed by these rules, and the reader's remark is printed beside it. Rows are
never placed by number (T3-3).

## Tests and results

All tests ran against a scratch chunking of 11514:
`node scripts/chunk-work.mjs 11514 --target 900 --max 1600 --out <scratch>/chunks`, with `PL_VERSE_FILE` = pl-verse.json
plus the two entries. The result: 18 chunks at prosa boundaries, the same grouping as CHUNKS.tsv. Validation OK: 253
columns, 1 note, 12,556 words conserved. `verseIndent` is present on every chunk.

1. **Ratio (b)6, tested first.** Stub English: the running text is copied and every `[cl:]` becomes an `[nt:]` of 1.2×
   its words. With `cl`/`nt` stripped, the ratio is 1.00 in every chunk. If the `[nt:]` twin were not stripped, chunks
   0003/0004/0005 would read 2.54 / 3.06 / 4.00 and fail. `verify-english` passes. Negative control: drop one `[nt:]` →
   `0003.md: note markers — Latin 5, English 4` (FAIL, as it should).
2. **400-word row.** T3.tsv with IX:7's text replaced by a 400-word note (15 sentence breaks, italics, «», refs). It
   injects (33/33). Before the segment.mjs fix, `mark-sentences` put 14 stamps inside it. After the fix it puts 0
   (403-word marker, one `⟦p⟧` line). `verify-english` pairs it, and the ratio passes. The builder renders it in the
   Latin and the English. `scan-raw-markers` is clean.
3. **Placement, T3.tsv alone:** 33/33 placed, all at the TEI line the reader named (XII:35 → line 33, XII:37 by lemma).
   **Merged T1–T6 (210 rows):** 209 placed and 1 skipped. Of the 209, 204 land on the reader's named line. The other 5
   (XXVI) are a counting artefact of my checker (XXVI's introduction is two lines); I inspected them by hand and they
   are correct. Reported `CHECK`: IV:21, XII:37 (tail reading differs); II:34, V:25, XXIII:10, XXIII:42, XXIV:9
   (placed by tail, lemma misprinted); XIII:end (tail *halelu ia* ≠ TEI *Haleulia*). **Skipped: VII:42** (*deletur*:
   a TEI error, patched at part 2, after which it will place).
4. **indent2 + numerals (c)(d).** IV: `verseNum` has 30 on the 31st line and 35 on the 36th (the printed slips, carried).
   The page shows 459 `.ln` (raw TEI `n=`), Latin only. After the stanza patches (T1–T6), XII has lines 4/8/12/… at
   `verseIndent2`. The page shows `.vin2` on 18 lines × 2 columns and 453 numerals.
5. **(e) Stanza patches on the TEI**, from T1–T6, applied to a scratch copy. 2,373 `<l>` before and after, every line's
   inner text byte-identical, the word sequence and the `<pb>` sequence identical. After chunking, the non-empty lines
   are 2,457 = 2,457 with **0 differing lines**. Only block breaks and the manifest's indent/numeral entries move.
6. **Full pipeline on the patched TEI:** stanza patches + a banner test patch (two `book-title` heads, P1). Then chunk →
   inject merged T1–T6 → `mark-sentences` (2,423 ⟦p⟧) → stub English → `verify-english` OK → build → `scan-raw-markers`
   clean. The banner renders as the two-line preamble in both columns.
7. **Regressions** (HEAD scripts vs new scripts, each in its own scratch tree with copied `src/latin` and `plate-notes`):
   - `chunk-work.mjs` (with injection) for **7783, 9185** (listed) and **11613, 8950** (unlisted prose, `cn` numbered
     and letter layers): src/latin trees byte-identical, coverage.json identical, logs identical. 7783, 9185, 8950:
     the rechunk also equals the committed chunks with stamps removed, manifests equal.
   - `build-work-page.mjs` for the same four: every index.html and sibling byte-identical. `styles.css` differs only by
     the 5 added rules.
   - `chunkWork` in-process, old vs new, over **every PL TEI with `<l>`**: 4,509 runs (verse off / on / on+bold), 0 differ.
   - `verify-english` old vs new over **all 210 englished PL works**: 0 output differs.
   - `segment()` old vs new over every line of `src/latin` + `src/english` (278,431 lines): 0 differ.
   - `scan-raw-markers` over the live `site/`: 247 pages clean.

## Deliverable 2: `scripts/a7-merge-transcription.mjs <out.tsv> [--dir …] [--only T1,…]`

Merges the files in page order into the 9185 columns, and normalises French spacing in `note_text` only (T2-5).
**Errors** (nothing is written): header, 7 columns, layer `cl`, key syntax, a duplicate `prosa:key`, `[`/`]`, a
note_text that opens with `VERS.`, an empty note, a lemma/tail separator that is missing or ambiguous. **Reports:**
non-rising keys (known slips named), pages and prosae out of order, a page shared between files.
⚑ **One normalisation beyond the brief.** The plan never named the lemma/tail separator, and the agents wrote three:
T1 ` / `, T2 and T6 ` … `, T3–T5 ` | `. The merge rewrites the separator alone to ` | `; the words are untouched.
On T1–T6 the result is 210 rows, 210 unique keys and 26 prosae, with French spacing fixed in 16 cells and the separator
rewritten in 107 anchors (38 `/` + 69 `…`). Reported: III:45, XII:35 and XV:60-61 as known slips, and XVII:57 not
rising after 58 (known). Negative control: a bracket, a duplicate key, a wrong layer and a `VERS.`-led text each fail
and nothing is written.

## Deliverable 3: `scripts/a7-stanza-patches.mjs <out.json> [--only …] [--base-patches …] [--apply-to …]`

Writes one patch per prosa in the `data/tei-patches` shape. Each patch replaces the run from the `<p>` that holds the
first `<l>` to the `</p>` after the last `</l>`:
- every plate stanza becomes one `<p>`;
- each `<l>` gets the plate's level (`rend="indent"` / `rend="indent2"`, replacing `indent="1"` and `rend="indent(1)"`);
- `n=` is set to the printed numeral, and removed where none is printed;
- a folded introduction becomes its own `<p>`, and a `<pb/>` at the end of an introduction moves into line 1;
- line text is never touched.

A stanza starts at line 1 and at every indent-1 line not preceded by an indent-1 line (the stray indent, T3-4). A
prosa is generated only when the files cover all its TEI lines. The script also cross-checks each row's `first_words`
against the TEI line it names.

**Run on T1–T6:** 25 prosae (I–XXV), 1,705 lines, 525 stanza `<p>`, 15 introductions split, 519 indent-1 lines,
18 indent-2 lines (all XII), 325 numerals (`n=` changed on 10 lines). Stray indents: IX 2, XII 2, XVIII 50. XXVI was
left alone (lines 47–60 are in T7). `first_words` disagrees on 16 lines. Every one is a known plate-vs-TEI reading
(*Penetra*, *Fondis*, *Dætis*, *Germinaus*, …), and none is a misnumbered row.

## Open problems / for part 2 and the coordinator

1. **segment.mjs** was edited outside the listed files (one token, required). Please ratify it.
2. **`data/pl-verse.json`**: merge `translate/victorine-a7/pl-verse-entries.json` BEFORE chunking 11514 (LV11).
3. **Patch order.** The stanza patches' finds are taken from the TEI they were generated against. Part 2 should write
   the text patches first, then run `a7-stanza-patches.mjs --base-patches <text patches>` and **append** its output
   after them. A text patch must stay inside a line's text: never across `<l>` tags, and never touching `n=`/`rend`.
4. **Downstream readers that do not know `cl` yet** (not in my list; needed before 11514 is indexed or shipped):
   - `index-work.mjs` l.155–156: its positional prose-note map omits `cl`, so `[nt:]` twins can shift its `[n:]`
     ordinals. Its bare-parenthesis inline-citation scan would also harvest Clichtove's `(*I Cor.* XII)` from inside
     `[cl:]`.
   - `align-sentences.mjs` l.36 `plain()`.
   - `lemma-inventory.mjs` l.35 / l.236.
   Each needs `cl` added the way `cn|fn|vl` are. BUILDER-SPEC "Other items" 4 ("nothing to build") is not right on the
   first point.
5. **Banner (Other item 1).** The mechanism is tested with two `<head type="book-title">` lines. I did not read the
   plate, so part 2 writes the patch row from the plate. Known cosmetic quirk, pre-existing and shared with 9185's
   stacked banner: chunk 0000's manifest `incipit` begins with the banner text. Fixing it would change 9185's manifest,
   so it was left alone.
6. **Label wording** is the builder's choice and needs a ruling if wanted otherwise: `Vers. N. —` (Latin), `Verse N. —`
   / `Verses N-M. —` (English), small capitals, and no label on `:end`. XI:38-39 prints `VERS. 38, 39.` and is labelled
   from its key (`38-39`).
7. The live `site/` pages of 11613 and 8950 predate the `shelves.js` script tag (HEAD rebuilds them differently from
   live). This is pre-existing and not touched. Committed 11613 chunk differs from a HEAD rechunk in one file (HEAD and
   new agree), also pre-existing.
