// PL verse mode, opt-in per work (translation-style.md LV6, LV10, LV11; data/briefs/PL-VERSE-MODE-BRIEF.md).
// data/pl-verse.json lists the text idnos whose <l> lines are verse the PLATE lineates, with the
// plate evidence. A work not listed chunks and builds exactly as it did before verse mode existed:
// TEI <l> also tags lemma lines and quoted verse Migne prints run-in, and the completed corpus is
// not retrofitted. Read by chunk-work.mjs, chunk-scan.mjs and build-work-page.mjs.
//
// Options per entry (all default false):
//   boldNumerals — an <emph> holding only digits is the reprint's page numeral (LV10), rendered bold.
//   lineNumbers  — the TEI's <l n="…"> is the plate's MARGINAL line numeral (LS11, A7 Adam of St Victor):
//                  the chunker lifts it into the manifest (`verseNum`), the builder prints it beside the
//                  Latin line. Off, `n=` is dropped as before (LV6).
// A second indent level (`rend="indent2"`, LS11) needs no option: only a TEI patch writes it.
//
// ⚑ PL_VERSE_FILE (env) points the loader at another list. For SCRATCH tests only (the A7 prep tested
// 11514 before it was listed); a real listing goes into data/pl-verse.json.
import fs from 'node:fs';
import path from 'node:path';

const FILE = process.env.PL_VERSE_FILE || path.join(import.meta.dirname, '..', '..', 'data', 'pl-verse.json');
let cache = null;
export function plVerse(idno) {
  if (!cache) cache = fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, 'utf8')) : {};
  const rec = cache[String(idno)];
  return rec ? { boldNumerals: !!rec.boldNumerals, lineNumbers: !!rec.lineNumbers } : null;
}
