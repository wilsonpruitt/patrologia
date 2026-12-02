// PL verse mode, opt-in per work (translation-style.md LV6, LV10, LV11; data/briefs/PL-VERSE-MODE-BRIEF.md).
// data/pl-verse.json lists the text idnos whose <l> lines are verse the PLATE lineates, with the
// plate evidence. A work not listed chunks and builds exactly as it did before verse mode existed:
// TEI <l> also tags lemma lines and quoted verse Migne prints run-in, and the completed corpus is
// not retrofitted. Read by chunk-work.mjs, chunk-scan.mjs and build-work-page.mjs.
import fs from 'node:fs';
import path from 'node:path';

const FILE = path.join(import.meta.dirname, '..', '..', 'data', 'pl-verse.json');
let cache = null;
export function plVerse(idno) {
  if (!cache) cache = fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, 'utf8')) : {};
  const rec = cache[String(idno)];
  return rec ? { boldNumerals: !!rec.boldNumerals } : null;
}
