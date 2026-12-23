#!/usr/bin/env node
// Inject the plate's FIGURES into the Latin chunks as [fig: fNN | caption] (Stage 0 of
// data/briefs/BOETHIUS-A8-BRIEF.md). Figures are a plate layer our TEI does not carry, exactly like Migne's
// foot-of-page notes, so this is built on the same pattern as inject-plate-notes.mjs.
//
// Usage: node scripts/inject-plate-figures.mjs <textIdno> [--dir <chunk dir>] [--dry-run] [--quiet]
//        <textIdno> → src/latin/<idno> unless --dir says otherwise (chunk-work.mjs passes its --out).
//
// Rows: data/plate-figures/<idno>.tsv   id  page  col  bbox  kind  anchor_words  caption_la  note
//   · anchor_words = words of OUR Latin that the figure FOLLOWS. The marker goes on its OWN line, as its own
//     block, right after the paragraph that contains those words (a figure interrupts a column; the page
//     shows it between paragraphs, and a block in the middle of a paragraph would split the sentence stamps).
//     Two figures after one paragraph keep the order of the rows.
//   · caption_la = every letter, numeral and word printed INSIDE the figure, as printed ("A, B, C, D").
//   · the picture is data/plate-figures/<idno>/<id>.svg (scripts/trace-figure.py); a `table` row also has <id>.html.
//
// The marker lives in the Latin; the English chunk carries `[fig: fNN | the English caption]` at the same point
// (verify-english.mjs checks the id sequence and that a caption is translated, never dropped).
//
// ⛔ Run BEFORE mark-sentences. A figure line becomes its own ⟦pN⟧ when stamped, so injecting into stamped
//    chunks would shift every id after it: this script REFUSES stamped chunks. chunk-work.mjs calls it, and
//    mark-sentences runs after it, which is the order that keeps ids stable.
// Strict, like the notes: an anchor that is missing or occurs more than once is REPORTED AND SKIPPED, never
// guessed at. preflight.mjs then fails any work whose tsv names a figure that is not in its chunks.
// Idempotent on unstamped chunks: existing [fig:] lines are removed before injection.
//
// PG MODE (data/briefs/PG-FIGURES.md): a non-numeric <name> (or --pg) is a PG figure set. <name> is the kt work name
// (`maximus-computus`) or the source key; the rows are data/plate-figures/<name>.tsv, the chunks src/greek/<srcKey>/ (the
// GREEK carries the marker; the English twin mirrors it by hand). kt-to-site.py calls this after it writes a work. The
// matching view also skips the PG markers ([b:] bands, [sic:] [ed:] [var:] [lat:] [cj:]), folds ς→σ and NFC-normalises.
// A PL run (numeric idno) takes none of these paths.

import fs from 'node:fs';
import path from 'node:path';
import { srcKeyFor } from './lib/pg-figures.mjs';

const ROOT = path.join(import.meta.dirname, '..');
const args = process.argv.slice(2);
const idno = args.find(a => !a.startsWith('--') && args[args.indexOf(a) - 1] !== '--dir');
const flag = f => args.includes(f);
const DRY = flag('--dry-run'), QUIET = flag('--quiet');
const dirArg = flag('--dir') ? args[args.indexOf('--dir') + 1] : null;
if (!idno) { console.error('usage: node scripts/inject-plate-figures.mjs <textIdno> [--dir <chunk dir>] [--dry-run]'); process.exit(1); }

const PG = flag('--pg') || !/^[0-9]+$/.test(idno);
const srcKey = PG ? srcKeyFor(idno) : null;
if (PG && !dirArg && !srcKey) { console.error(`${idno}: names no PG work (no src/greek/${idno}, and not in the CONF table of scripts/kt-to-site.py)`); process.exit(1); }
const tsvPath = path.join(ROOT, 'data/plate-figures', `${idno}.tsv`);
const latDir = dirArg ? path.resolve(dirArg) : PG ? path.join(ROOT, 'src/greek', srcKey) : path.join(ROOT, 'src/latin', String(idno));
const figDir = path.join(ROOT, 'data/plate-figures', String(idno));
if (!fs.existsSync(tsvPath)) { console.error(`no plate figures for ${idno} (${path.relative(ROOT, tsvPath)})`); process.exit(1); }
if (!fs.existsSync(latDir)) { console.error(`no Latin chunks at ${latDir} — chunk the work first`); process.exit(1); }

// ── matching view: same idea as inject-plate-notes.mjs. Apparatus can fall in the middle of an anchor phrase
// and is invisible to the plate reader, so it is invisible to the search; whitespace is dropped (Migne's French
// spacing before ; : ? is not in the TEI); ligatures fold.
const fold = s => (PG ? s.normalize('NFC').replace(/ς/g, 'σ') : s).replace(/æ/g, 'ae').replace(/Æ/g, 'Ae').replace(/œ/g, 'oe').replace(/Œ/g, 'Oe')
  .replace(/[‘’]/g, "'").replace(/[“”]/g, '"').toLowerCase();
const APPARATUS = PG
  ? /\[(?:[0-9]{3,5}[A-D]?|n: [^\]]*|nt: [^\]]*|f: [^\]]*|cn: [^\]]*|vl: [^\]]*|fn: [^\]]*|fig: [^\]]*|b: *[A-D]|bid:[a-z0-9]+|sic: [^\]]*|ed: [^\]]*|var: [^\]]*|lat: [^\]]*|cj: [^\]]*|d: [^\]]*)\]/g
  : /\[(?:[0-9]{3,5}[A-D]?|n: [^\]]*|nt: [^\]]*|f: [^\]]*|cn: [^\]]*|vl: [^\]]*|fn: [^\]]*|fig: [^\]]*|sg: [^\]]*)\]/g;
function searchView(body) {
  const skip = new Uint8Array(body.length);
  for (const m of body.matchAll(APPARATUS)) skip.fill(1, m.index, m.index + m[0].length);
  if (body.startsWith('---\n')) { const end = body.indexOf('\n---\n', 4); if (end > 0) skip.fill(1, 0, end + 5); }
  let view = '', map = [];
  for (let i = 0; i < body.length; i++) {
    if (skip[i] || /\s/.test(body[i])) continue;
    view += body[i]; map.push(i);
  }
  return { view: fold(view), map };
}

// ── rows
const want = ['id', 'page', 'col', 'bbox', 'kind', 'anchor_words', 'caption_la', 'note'];
const lines = fs.readFileSync(tsvPath, 'utf8').split('\n').filter(l => l.trim() && !l.startsWith('#'));
const header = lines[0].split('\t');
if (want.some((w, i) => header[i] !== w)) { console.error(`${path.relative(ROOT, tsvPath)}: header must be ${want.join(' / ')}`); process.exit(1); }
const rows = [], rowErrors = [];
const seenIds = new Set();
for (const [i, line] of lines.slice(1).entries()) {
  const c = line.split('\t');
  const r = { line: i + 2, id: (c[0] || '').trim(), page: c[1], col: c[2], bbox: c[3], kind: (c[4] || '').trim(), anchor: (c[5] || '').trim(), caption: (c[6] || '').trim() };
  if (!/^f[0-9]{2,3}$/.test(r.id)) rowErrors.push(`line ${r.line}: id "${r.id}" must be f01, f02 …`);
  else if (seenIds.has(r.id)) rowErrors.push(`line ${r.line}: duplicate id ${r.id}`);
  seenIds.add(r.id);
  if (!/^[0-9]+$/.test(r.page || '')) rowErrors.push(`line ${r.line} (${r.id}): page must be a PDF page number`);
  if (!/^[0-9]+,[0-9]+,[0-9]+,[0-9]+$/.test(r.bbox || '')) rowErrors.push(`line ${r.line} (${r.id}): bbox must be x0,y0,x1,y1 (pixels at 400 dpi)`);
  if (r.kind !== 'figure' && r.kind !== 'table') rowErrors.push(`line ${r.line} (${r.id}): kind must be figure or table`);
  if (!r.anchor) rowErrors.push(`line ${r.line} (${r.id}): anchor_words is empty — a figure needs the words it follows`);
  rows.push(r);
}
if (rowErrors.length) { for (const e of rowErrors) console.error(`  ⛔ ${e}`); process.exit(1); }

// ── chunks: refuse stamped ones, strip any earlier injection
const files = fs.readdirSync(latDir).filter(f => /^\d{4}\.md$/.test(f)).sort();
const bodies = new Map();
for (const f of files) {
  const raw = fs.readFileSync(path.join(latDir, f), 'utf8');
  if (/⟦[ps]\d/.test(raw)) {
    console.error(`⛔ ${path.join(latDir, f)} carries ⟦p⟧/⟦s⟧ stamps. A figure becomes its own ⟦p⟧, so injecting now would shift every id after it.`
      + `\n   ${PG ? `Regenerate (python3 scripts/kt-to-site.py ${idno}; it injects figures itself)` : `Re-chunk (node scripts/chunk-work.mjs ${idno}; it injects figures itself)`} and stamp afterwards.`);
    process.exit(1);
  }
  bodies.set(f, raw.replace(/\n\n\[fig: [^\]]*\](?=\n|$)/g, ''));
}

const cleanCaption = s => s.replace(/\[/g, '(').replace(/\]/g, ')').replace(/\|/g, '/').replace(/\s+/g, ' ').trim();
const injected = [], skipped = [];
for (const r of rows) {
  const target = fold(r.anchor).replace(/\s+/g, '');
  let hits = [];
  for (const [f, body] of bodies) {
    const { view, map } = searchView(body);
    let at = view.indexOf(target);
    while (at !== -1) { hits.push({ f, last: map[at + target.length - 1] }); at = view.indexOf(target, at + 1); }
  }
  if (hits.length !== 1) {
    skipped.push({ ...r, why: hits.length === 0
      ? 'anchor phrase not found in the Latin chunks (our text and the plate reading may differ — adjudicate, do not guess)'
      : `anchor phrase occurs ${hits.length} times — lengthen anchor_words until it is unique` });
    continue;
  }
  const { f, last } = hits[0];
  const body = bodies.get(f);
  let end = body.indexOf('\n', last);
  if (end === -1) end = body.length;
  // keep the rows' order when several figures follow one paragraph
  for (;;) {
    const m = /^\n\n\[fig: [^\]]*\]/.exec(body.slice(end));
    if (!m) break;
    end += m[0].length;
  }
  const marker = `\n\n[fig: ${r.id} | ${cleanCaption(r.caption)}]`;
  bodies.set(f, body.slice(0, end) + marker + body.slice(end));
  injected.push({ ...r, file: f });
}

const missingFiles = rows.filter(r => !fs.existsSync(path.join(figDir, `${r.id}.svg`)) && !fs.existsSync(path.join(figDir, `${r.id}.html`)));

if (!DRY) {
  for (const [f, body] of bodies) fs.writeFileSync(path.join(latDir, f), body);
  const mfPath = path.join(latDir, 'manifest.json');
  if (fs.existsSync(mfPath)) {
    const mf = JSON.parse(fs.readFileSync(mfPath, 'utf8'));
    mf.plateFigures = { ...(PG ? { name: idno } : {}), source: `data/plate-figures/${idno}.tsv`, rows: rows.length, injected: injected.length, skipped: skipped.length };
    fs.writeFileSync(mfPath, JSON.stringify(mf, null, 2));
  }
}

console.log(`${DRY ? '(dry run) ' : ''}${idno}: ${rows.length} plate figures — ${injected.length} injected, ${skipped.length} skipped`);
if (!QUIET) for (const s of skipped) console.log(`  ⚠ ${s.id} (col ${s.col}): ${s.why}`);
if (!QUIET) for (const r of missingFiles) console.log(`  ⚠ ${r.id}: no data/plate-figures/${idno}/${r.id}.svg yet — run python3 scripts/trace-figure.py ${idno} ${r.id}${PG ? ' --scan <pdf>' : ''}`);
if (skipped.length) process.exit(2);
