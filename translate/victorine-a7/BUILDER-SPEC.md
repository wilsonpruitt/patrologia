# BUILDER-SPEC — what the five scripts need for A7 (11514 Sequentiae, 11328 Epitaphium)

Setup (Sonnet), 2026-12-15. **No script was edited.** Read: `scripts/chunk-work.mjs` (128 lines), `scripts/lib/pl-verse.mjs`
(15), `scripts/lib/chunk-core.mjs` (verse paths), `scripts/inject-plate-notes.mjs` (324), `scripts/verify-english.mjs` (465),
`scripts/build-work-page.mjs` (1003). Each change below has its test. Items marked **RULING** need the coordinator.

## (a) Listing 11514 and 11328 in `data/pl-verse.json`

- Add two entries shaped like 7783/9185: `{ "plate": "...", "boldNumerals": false }`. `plVerse(idno)` returns only
  `{boldNumerals}` today, so any new option (below: `lineNumbers`, `indentLevels`) must be read there too.
- Effect in `chunk-core.mjs`: every `<l>` opens and closes a break (`NL`); a `rend="indent"` / `indent="1"` line gets `IND`,
  which is lifted into the manifest as `verseIndent` (0-based body-line indexes); `build-work-page.mjs` turns those ids into a
  `<span class="vin">` (1.5 em).
- ⚠ **The TEI's `<p>` blocks are not the plate's stanzas** (IV is one `<p>` of 28 lines; VI one `<p>` of 40; XXVI, XXIX,
  XXXIV have 6, 6, 10 `<p>`). Verse mode breaks lines but the BLOCK (paragraph) is what `⟦p⟧` and the sentence marks key on.
  See (e).
- Chunk boundaries: `chunkWork` splits at every `<div1>` (one per prose) and then greedily groups divs until
  `curW + u.words > target`. So `node scripts/chunk-work.mjs 11514 --target 900 --max 1600` should reproduce the plan in
  CHUNKS.tsv (18 chunks, boundaries at prose starts). It must be dry-run with `--out <scratch dir>` first; my word counts are
  TEI words by hand and the script counts `colM.strip(text)` words, so a prose may shift a chunk. No prose exceeds 900 words
  (largest III 333 intro + verse), so no division is ever split (`splitPart` never fires).
- **Test:** (1) with the new entries, chunk to a scratch `--out`; `manifest.json` has `verseIndent` on every chunk and word
  conservation passes; (2) re-chunk 7783 (listed) and one unlisted work: byte-identical to the committed chunks (the regression
  the file comment promises); (3) `--out` must never be left in `src/latin/11514` before TEI patches are applied.

## (b) Plate-notes layer `cl` with a translated `[nt:]` (ruling C1)

Today `inject-plate-notes.mjs` knows `LAYERS = cn, vl, fn, vl-prose`. A row with `layer=cl` is an error ("layer ... is not cn /
vl / fn"). What a Clichtove commentary note needs that no existing layer provides:

1. **No marker in the text.** Every layer so far finds its anchor by a printed raised key in the TEI
   (`(14)`, `*`, `ª`, `(a)`); the anchor phrase carries that key and the injector cuts it out. Clichtove's note is keyed
   by a *line number* and a *lemma* (`VERS. 24. — Quod Samson praecinuit.`) and nothing marks the verse line in the text.
   The injector must accept a `cl` row whose anchor is the **lemma as a phrase** and place the marker **after the end of the
   verse line that carries the lemma** (a lemma is the first words of a line, sometimes a phrase of two lines or a range
   `VERS. 11-12`). New rule: `anchor_words` = the lemma exactly as printed plus the last 2–3 words of the line it opens;
   the match target is the whole run; the marker goes after the line's last word. Re-use the existing windowing/unique-site code.
2. **Uniqueness across a work, not a page.** Many refrain lines recur (`Amen`, `Alleluia`, `Gaude`, `Haec est dies`…): a lemma
   found twice is skipped by the injector ("occurs N times") and would leave the note unplaced. For `cl` the row needs a
   prose number: add a column or put it in the key, e.g. `note_no = XVII:58`. The injector then restricts the search to
   chunks whose `heads[]` contain that prose. Proposed key syntax: `<prose roman>:<key as printed>` (ranges `XXIX:12-13`,
   misprints as printed `XVII:57`). **RULING C1a:** key syntax.
3. **Sequence check must not run on `cl`.** The numeric run check is over `r.layer === 'cn'` only, so `cl` rows are already
   outside it; confirm in the test. Keys restart in every prose and are not unique.
4. **A layer name vs reuse of `fn`.** Victorine A already puts numbered editors' notes in `fn` with `[nt:]` English, and
   `fn` keys may be numeric. Reusing `fn` costs nothing in the injector and verifier but renders the label "Floss, notae"
   (per `translate/victorine-a/RUN.md`, still owed a per-work label). A new `cl` layer needs: `LAYERS`, the layer error
   message, `markerFnFor` neighbours, the strip regex `/ ?\[(?:cn|vl|fn): [^\]]*\]/g` (idempotence), the `APPARATUS`
   regex (apparatus invisible to the search), `byLayer` in the manifest, and the same list in `verify-english.mjs` and
   `build-work-page.mjs` (below). **RULING C1b:** new `cl` (matches the brief; a fourth place that must learn a marker) or `fn`
   with a work-level label. I recommend `cl`; `scan-raw-markers.mjs` and preflight must learn it in the same change.
5. **Length.** 260 notes, ≈30,500 words, so ≈117 words per note and **notes of 300+ words occur** (several lemmas on p742,
   p744, p764: the notes there run past 400 words). The marker is `[cl: XVII:58 | …]` with no `]` inside; the injector
   already replaces `[`/`]` in note text by parentheses, but also **italic asterisks** inside a marker are a hazard:
   build-work-page has a special case for codex sigla with `*` in `[vl:]/[fn:]/[nt:]` (line ~201). A 400-word marker in the
   Latin chunk is one line, so `mark-sentences` must not split inside it. **Test:** one 400-word synthetic row injects,
   `mark-sentences` stamps unchanged, the page builder renders it, and `verify-english` pairs it.
6. **Latin note beside an English `[nt:]`.** The `[nt:]` stands at the same position in the English chunk; the existing
   positional pairing code (`verify-english.mjs` ~lines 86–140) pairs `kind` `cn` asterisk/letter, `fn`, `vl+` with an
   `[nt:]`. `cl` must be added to that list so each `[cl:]` demands an `[nt:]` twin. **Ratio:** the Latin `cl` text is stripped
   from the word count and its English `[nt:]` must be stripped from the English count by position
   (`cnPositions` takes kinds `cn`, `fn`, `vl`). **If `cl` is not added there, 30K words of English notes against 12.4K
   Latin give a ratio of ≈3.4 and every chunk fails 0.85–1.75.** This is the most dangerous omission; test it first.
7. **Lemmas covering two lines** (and keys that are ranges): the lemma is printed once but the key says `VERS. 11-12`.
   Placement is after the last line of the range; the anchor is the lemma plus the last words of the second line; if our TEI
   has the lines in two `<l>` the match runs across the line break (the `searchView` drops whitespace, so this works).
8. **Notes that span a column or page** (`[plate]`-wise: `…tail` continues on the next page): one row per note, `page col`
   of the **key**, continuation transcribed into the same `note_text`. The transcription plan carries this.
9. **Unkeyed commentary** (XIII end, "Caeterum hujus auctor prosae…", p755): a `cl` row with `note_no = XIII:end` anchored at
   the last verse line of XIII. **RULING C1c.**
10. Coverage: the script writes `data/plate-notes/coverage.json` (writes to a shared file; the transcription phase, not
    setup, will run it). Expected `coverage: "full"` only if the per-prose key sequences have no gaps that Migne/Clichtove did
    not make; gaps are normal here (notes are sparse: ≈ 1 per 9 lines) so the sequence detector is a poor guide — see
    PROSE-TABLE.tsv, where the detectors are rising order, range, and out-of-range keys, and not gaps.

## (c) A second indent level (LS11)

One level exists: `IND` in chunk-core → `verseIndent` → `.vin` 1.5 em. The deeper-set short close of XII, XXXV
(`4th line deeper`), and the alternating-indent proses (VI, XXVI, XXIX, XXXIV: couplets with alternating indents) need
two. Proposal: `IND2 = '\x05'` for a line the plate sets one step deeper than the stanza's indent; manifest
`verseIndent2: [...]`; builder `.vin2 { width: 3em }`. TEI marks only one level, so the second comes from a **TEI patch**
(e.g. `rend="indent2"`; see PENDING-TEI-PATCHES.md). **Test:** XII chunk shows lines 1–3 / 4 deeper; unlisted work unchanged.
**RULING C2:** do the indents on the plate form three levels (stanza start flush, body indent, close deeper)? On p739
and p785 I saw only two levels besides flush; the plan below assumes `rend="indent"` (level 1) and `rend="indent2"` (level 2).

## (d) Marginal numerals shown as printed

Today `chunk-core` drops `n=` (only `boldNumerals`, an `<emph>` of digits, is kept). The TEI carries `n=` on 459 of 2,373 lines
(expected 474). Needed: an option in `pl-verse.json` `lineNumbers: true`; chunker writes `verseNum: {bodyLineIndex: n}` in the
manifest (like `verseIndent`, lifted out of the text so the Latin stays clean); builder prints
`<span class="ln">n</span>` in the margin of the Latin and English lines (same index, English mirrors line for line).
- Numerals are Migne's and **slip**: IV 30 beside the 31st line, 35 beside the 36th; V numerals one ahead from line 34 on;
  XIV one ahead from line 29; XVII 60 beside the 50th; XVI lacks 5; XXXV lacks 30; XXX `n=10` on line 40 in the TEI; XI
  `n=43` on line 45; XXXVI 64/65, 71/70; I 44/45. They are printed as the plate has them (never recounted); the
  discrepancy table is in PROSE-TABLE.tsv. A TEI `n=` that disagrees with the plate is patched (PENDING).
- Commentary keys follow the printed numerals (V 35 / IV 35 "Amovendo gladium"), not the line count; `cl` placement is by
  lemma, never by number.
- **Test:** chunk IV: manifest lists numerals at body lines 31 and 36 with values 30 and 35; page shows them in the margin
  at those lines; `verify-english` requires the English twin to carry no numerals (they are page apparatus) or to mirror them:
  **RULING C3:** English shows the same numerals at the same lines (so the commentary's `VERS. 35` is checkable). I recommend yes.

## (e) The TEI's three kinds of stanza-start marking, normalised

TEI marks a stanza start by `rend="indent"` on `<l>`, `indent="1"` on a numbered `<l n="…">`, or a leading space
(`<l rend="indent"> Fremunt ergo…`), and sometimes not at all (VI one `<p>`, IV one `<p>`). In verse mode both attribute
forms give `IND`; the leading space is collapsed. What is missing is the **stanza unit**: the chunker emits one block per TEI `<p>`.
Normalisation (by patch, PENDING-TEI-PATCHES.md): every stanza = one `<p>`, its first line flush, following lines carrying
`rend="indent"`/`indent2`; `indent="1"` on numbered lines becomes `rend="indent"` plus `n=`. A **validator** the setup
recommends writing with the patches: for each prose, count `<p>` units against the plate stanza count in PROSE-TABLE.tsv
(filled at transcription) and fail on mismatch.
- **Test:** after patching, per prose: `<p>` count = plate stanzas; lines unchanged (2,373); every `<p>` first line flush;
  chunk, then diff the Latin line-by-line against the committed pre-patch chunk: only IND positions change.

## Other items the scripts need that the brief did not list

1. **Banner on col. 1423** and prose heads: the page builder prints `## head` lines from the TEI; the plate banner
   `ADAMI A SANCTO VICTORE SEQUENTIAE (Clichtoveus, Elucidarium ecclesiasticum, Basileae 1517, fol.)` is absent from the TEI;
   patch as `<head type="book-title">` (9215 precedent).
2. **Intro and verse in the same chunk block:** 19 of 36 introductions are folded into the first verse `<p>` (see
   PROSE-TABLE.tsv); in verse mode that prose line is glued to verse line 1 only by the block, so splitting intro from
   verse is part of the patch.
3. **A `cl` note is itself prose with Scripture refs, Greek words and quoted authors.** The `[f:]`/`[n:]` inline marker
   grammar inside the note must not be used (a marker inside a marker truncates at the first `]`); use plain italics
   `*…*` for lemmas and `(Dan. III)` in parentheses as printed, exactly like the Latin plate. See TRANSCRIPTION-PLAN.md.
4. **Index:** `index-work.mjs` harvests `[n:]`/`[f:]`; the `cl` notes have neither. Nothing to build; say so in the log.
