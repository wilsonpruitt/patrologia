#!/usr/bin/env node
// A7 (11514 Adam of St Victor, Sequentiae): merge the transcription agents' commentary files into ONE plate-notes TSV.
// Usage: node scripts/a7-merge-transcription.mjs <out.tsv> [--dir translate/victorine-a7/transcription] [--only T1,T2,…]
//   --only  merge only these agents' files (default: every T<n>.tsv in the dir)
//
// Reads every <dir>/T<n>.tsv (not the -stanzas files), orders the files by the first page they carry (page order;
// rows keep their order inside a file, which is printed order), and writes them under one header in the 9185 shape
// (page col note_no note_text anchor_words anchor_in_our_latin layer). Part 2 of the prep writes the result to
// data/plate-notes/11514.tsv; this script writes only the path it is given.
//
// The one transformation (RUN.md ruling T2-5): French spacing is normalised in note_text ONLY. Migne sets a space
// before : ; ? ! and the transcribers carried it; the note is prose we print, so the space goes. Verse and
// introductions keep the TEI's spacing, and anchor_words is a matching string whose WORDS are left exactly as read.
// Its separator alone is made one form: the plan named no separator between the lemma and the line's last words,
// and the agents wrote three (T1 ` / `, T2 and T6 ` … `, T3-T5 ` | `). The injector reads `lemma | tail`, with ` / `
// inside the tail between two lines, so ` … ` and T1's lone ` / ` become ` | ` (counted in the output). An anchor
// with none of the three, or with an ambiguous mix, is an error.
//
// Checks. ERRORS (exit 1): header, 7 columns per row, layer `cl`, key syntax `<roman>:<key>` (XVII:58, XI:38-39,
// XIII:end), `<prosa>:<key>` unique across the work, no `[` or `]` anywhere (a bracket ends the [cl:] marker early),
// note_text that opens with the VERS. key (T2-5: the key is note_no, the builder prints it), empty note_text.
// REPORTS (no exit): keys that do not rise within a prosa (the printed slips XII:35, XVII:57, III:45, XV:60-61 are
// expected and named as such), prosae out of order across files, pages out of order or shared between files.
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.join(import.meta.dirname, '..');
const out = process.argv[2];
if (!out || out.startsWith('--')) { console.error('usage: node scripts/a7-merge-transcription.mjs <out.tsv> [--dir <transcription dir>]'); process.exit(1); }
const di = process.argv.indexOf('--dir');
const dir = di > 0 ? path.resolve(process.argv[di + 1]) : path.join(ROOT, 'translate/victorine-a7/transcription');

const HEADER = ['page', 'col', 'note_no', 'note_text', 'anchor_words', 'anchor_in_our_latin', 'layer'];
const KEY = /^([IVXL]+):(?:([0-9]+)(?:-([0-9]+))?|end)$/;
const KNOWN_SLIPS = new Set(['XII:35', 'XVII:57', 'III:45', 'XV:60-61']);
const ROMAN = { I: 1, V: 5, X: 10, L: 50 };
const roman = s => [...s].reduce((acc, ch, i, a) => acc + (ROMAN[a[i + 1]] > ROMAN[ch] ? -ROMAN[ch] : ROMAN[ch]), 0);

const oi = process.argv.indexOf('--only');
const only = oi > 0 ? new Set(process.argv[oi + 1].split(',').map(s => `${s.trim()}.tsv`)) : null;
const files = fs.readdirSync(dir).filter(f => /^T[0-9]+\.tsv$/.test(f) && (!only || only.has(f)));
if (!files.length) { console.error(`no T<n>.tsv in ${dir}`); process.exit(1); }
const errs = [], reports = [];
const sets = [];
for (const f of files) {
  const lines = fs.readFileSync(path.join(dir, f), 'utf8').split('\n').filter(l => l.trim());
  const head = lines[0].split('\t');
  if (head.join('\t') !== HEADER.join('\t')) { errs.push(`${f}: header is "${head.join(' / ')}", expected ${HEADER.join(' / ')}`); continue; }
  const rows = lines.slice(1).map((l, i) => ({ f, line: i + 2, cells: l.split('\t') }));
  const firstPage = Math.min(...rows.map(r => parseInt(r.cells[0], 10)).filter(Number.isFinite));
  sets.push({ f, rows, firstPage, lastPage: Math.max(...rows.map(r => parseInt(r.cells[0], 10)).filter(Number.isFinite)) });
}
sets.sort((a, b) => a.firstPage - b.firstPage || a.f.localeCompare(b.f, undefined, { numeric: true }));
for (let i = 1; i < sets.length; i++)
  if (sets[i].firstPage <= sets[i - 1].lastPage) reports.push(`${sets[i].f} starts on p${sets[i].firstPage}, inside ${sets[i - 1].f} (to p${sets[i - 1].lastPage}): shared page, check the tails`);

const frenchSpacing = s => s.replace(/[    ]+([:;?!])/g, '$1');
const merged = [], seen = new Map();
let respaced = 0;
const sepFixed = {};
let prevProse = 0, prevPage = 0;
const lastKeyOf = new Map();
for (const set of sets) for (const r of set.rows) {
  const at = `${r.f}:${r.line}`;
  if (r.cells.length !== 7) { errs.push(`${at}: ${r.cells.length} columns, expected 7`); continue; }
  let [page, col, key, text, anchor, found, layer] = r.cells;
  if (layer !== 'cl') errs.push(`${at}: layer "${layer}", expected cl`);
  const km = key.match(KEY);
  if (!km) { errs.push(`${at}: key "${key}" is not <roman>:<VERS. key> (XVII:58, XI:38-39, XIII:end)`); continue; }
  if (seen.has(key)) errs.push(`${at}: key ${key} already at ${seen.get(key)} — <prosa>:<key> must be unique`);
  else seen.set(key, at);
  if (r.cells.some(c => /[[\]]/.test(c))) errs.push(`${at}: ${key} carries a [ or ] — it would end the [cl:] marker early`);
  if (!text.trim()) errs.push(`${at}: ${key} has no note_text`);
  if (/^\s*\*?VERS\b/i.test(text)) errs.push(`${at}: ${key} note_text opens with the VERS. key (T2-5: the key is note_no only)`);
  const sep = anchor.includes(' | ') ? null : (anchor.split(' … ').length === 2 ? ' … ' : anchor.split(' / ').length === 2 ? ' / ' : undefined);
  if (sep === undefined) errs.push(`${at}: ${key} anchor_words "${anchor}" has no single lemma/tail separator ( | , … or a lone / )`);
  else if (sep) { anchor = anchor.replace(sep, ' | '); sepFixed[sep] = (sepFixed[sep] || 0) + 1; }
  const p = parseInt(page, 10);
  if (p < prevPage) reports.push(`${at}: ${key} on p${p} after p${prevPage}: rows out of page order`);
  prevPage = Math.max(prevPage, p);
  const pr = roman(km[1]);
  if (pr < prevProse) reports.push(`${at}: ${key} — prosa ${km[1]} after a later prosa: out of order`);
  prevProse = Math.max(prevProse, pr);
  const n = km[2] ? Number(km[2]) : Infinity;
  const last = lastKeyOf.get(km[1]);
  if (last && n <= last.n) reports.push(`${at}: ${key} does not rise after ${last.key}${KNOWN_SLIPS.has(key) || KNOWN_SLIPS.has(last.key) ? ' (a known printed slip, carried as printed)' : ' — NOT a known slip: check the plate'}`);
  else if (KNOWN_SLIPS.has(key)) reports.push(`${at}: ${key} is a known printed slip (rises here; placed by lemma, never by number)`);
  lastKeyOf.set(km[1], { n, key });
  const t2 = frenchSpacing(text);
  if (t2 !== text) respaced++;
  merged.push([page, col, key, t2, anchor, found, layer].join('\t'));
}

console.log(`files in page order: ${sets.map(s => `${s.f} (pp ${s.firstPage}-${s.lastPage}, ${s.rows.length})`).join(', ')}`);
console.log(`${merged.length} rows, ${seen.size} unique keys, ${new Set([...seen.keys()].map(k => k.split(':')[0])).size} prosae; French spacing normalised in ${respaced} note_text cell(s)`);
if (Object.keys(sepFixed).length) console.log(`lemma/tail separator made " | ": ${Object.entries(sepFixed).map(([k, n]) => `"${k.trim()}" ×${n}`).join(', ')}`);
for (const r of reports) console.log(`  · ${r}`);
if (errs.length) { console.error('MERGE FAILED (nothing written):'); errs.forEach(e => console.error('  ⛔ ' + e)); process.exit(1); }
fs.writeFileSync(out, HEADER.join('\t') + '\n' + merged.join('\n') + '\n');
console.log(`wrote ${out}`);
