// PG plate figures: where a PG work's figure rows live, and how a figure block reads.
// Spec + status: data/briefs/PG-FIGURES.md (the PL original: data/briefs/BOETHIUS-A8-BRIEF.md).
//
// A PL figure set is named by the work's numeric idno (data/plate-figures/7764.tsv). A PG work has no idno, and
// two names: the kt WORK name its translation is run under (`maximus-computus`: translate/<name>/, the first
// argument of kt-to-site.py) and the SOURCE KEY of its chunks (`maximus-confessor-computus`: src/greek/<key>/,
// data/pg-works.json). The figure set may be named by EITHER (the kt name is the one the people who write the
// rows know); the link between the two is the CONF table in scripts/kt-to-site.py, read here, so nothing is
// declared twice.
import fs from 'node:fs';
import path from 'node:path';

export const ROOT = path.join(import.meta.dirname, '../..');
export const FIG_DIR = path.join(ROOT, 'data/plate-figures');

// kt work name -> source key, from the CONF table of kt-to-site.py
export function ktMap() {
  const f = path.join(ROOT, 'scripts/kt-to-site.py');
  const m = new Map();
  if (!fs.existsSync(f)) return m;
  for (const x of fs.readFileSync(f, 'utf8').matchAll(/^\s*'([a-z0-9-]+)':\s*dict\([^\n]*?\bkey='([^']+)'/gm)) m.set(x[1], x[2]);
  return m;
}

// the source key that a figure-set name stands for (null: it names no PG work, yet)
export function srcKeyFor(name) {
  if (fs.existsSync(path.join(ROOT, 'src/greek', name))) return name;
  return ktMap().get(name) ?? null;
}

// the figure-set name (the tsv's stem) of a PG source key, or null if the work has no figure rows
export function figNameFor(srcKey) {
  if (fs.existsSync(path.join(FIG_DIR, `${srcKey}.tsv`))) return srcKey;
  for (const [name, key] of ktMap()) if (key === srcKey && fs.existsSync(path.join(FIG_DIR, `${name}.tsv`))) return name;
  return null;
}

// a figure line, optionally behind its ⟦…⟧ stamps (same grammar as build-work-page.mjs's FIG_LINE)
export const FIG_LINE = /^((?:⟦[^⟧]*⟧ ?)*)\[fig: ([a-z0-9]+) \| ?([^\]]*)\]\s*$/;

// the same rules build-work-page.mjs emits for PL pages (kept byte-identical: it rewrites the whole stylesheet,
// this is appended only when a PG build finds them missing)
export const PLATE_FIG_CSS = `/* plate figures (data/briefs/BOETHIUS-A8-BRIEF.md): the plate's traced lines, with the letters and numerals as a text caption */
.plate-fig { margin: 1.1rem auto; text-align: center; }
.plate-fig img { max-width: 100%; height: auto; }
.plate-fig figcaption { font-size: .85rem; color: var(--encre-douce); margin-top: .3rem; }
.plate-fig .figcap { margin: 0; text-align: center; hyphens: none; }
.plate-fig table { margin: 0 auto; border-collapse: collapse; font-size: .8rem; line-height: 1.15; }
.plate-fig td { border: 1px solid var(--encre); padding: 1px 4px; text-align: center; vertical-align: top; }
.plate-fig .plate-link { font-size: .75rem; }
.col-rules:has(.plate-fig) > div { min-width: 0; } /* a wide table scrolls inside its own column instead of widening the grid */
`;
