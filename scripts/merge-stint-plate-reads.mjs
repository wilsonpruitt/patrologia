#!/usr/bin/env node
// Merge stint-scoped plate-read files into data/plate-reads.json.
//
// ⛔ WHY THIS EXISTS. Launch-brief §1 forbids a translating stint from writing
// data/plate-reads.json — peers run concurrently and would race each other. So each stint writes
// data/briefs/<idno>-PLATE-READS-<firstChunk>.json and the orchestrator merges. Doing that by hand
// went wrong the first time: the stints agree on the CONTENT of a read and not on its SHAPE.
// 0000-0005 wrote {from, to}; 0006-0011 wrote {cols: "0079A-0080D"}. Both are perfectly good
// records and neither is wrong — the brief never specified the key, and it should not have to.
//
// ⚑ The failure mode this guards is silent: an unmerged read leaves plate-gate.mjs red over
// markers that ARE licensed, which reads exactly like a stint that fired on an unread column.
// Normalizing here rather than dictating a schema to eight agents is the cheaper half.
import { readFileSync, writeFileSync } from 'node:fs';

const idno = process.argv[2];
const files = process.argv.slice(3);
if (!idno || !files.length) {
  console.error('usage: merge-stint-plate-reads.mjs <idno> <stint-file.json ...>');
  process.exit(2);
}

const MASTER = 'data/plate-reads.json';
const masterText = readFileSync(MASTER, 'utf8');
const master = JSON.parse(masterText);
// ⛔ NEVER RE-SERIALIZE data/plate-reads.json (project rule). This script writes the whole file back with
// JSON.stringify, which is only safe if that reproduces the file byte for byte. It does not: JS moves
// integer-like keys ("7782") ahead of the rest and the file keeps insertion order ("8382" first), and parts
// of the file were spliced by hand with other indentation. Measured 2026-12-02: one merge rewrote 29,725
// lines (reverted). So refuse, and print the work's merged block for a TEXT splice instead.
const roundTripSafe = JSON.stringify(master, null, 1) + '\n' === masterText;
const work = master.works[idno];
if (!work) { console.error(`no work ${idno} in ${MASTER} — create its header first`); process.exit(2); }

// Accept {from,to} or {cols:"AAAA-BBBB"} or {cols:"AAAA"}; keep everything else verbatim.
const normalize = (r, date) => {
  let { from, to } = r;
  if (!from && typeof r.cols === 'string') {
    const [a, b] = r.cols.split(/\s*[-–]\s*/);
    from = a; to = b || a;
  }
  // Third shape seen in the wild (0027–0031): columns: ["0137","0138"] — a PAGE read, listed as the
  // bare column numbers the corners print, with no band letter. Expand to the full page: 0137A–0138D.
  // ⚑ That expansion is the faithful record, not a convenience: the stint read the whole page, both
  // columns, all four bands of each. Leaving it as bare "0137" would let plate-gate fail to match a
  // marker at 0137C and report an unread column over a page that was read end to end — the exact
  // silent failure this file exists to prevent, arriving from the opposite direction.
  if (!from && Array.isArray(r.columns) && r.columns.length) {
    const bare = c => /^\d+$/.test(String(c));
    const a = String(r.columns[0]), b = String(r.columns[r.columns.length - 1]);
    from = bare(a) ? a + 'A' : a;
    to = bare(b) ? b + 'D' : b;
  }
  if (!from) return null;
  const { cols, ...rest } = r;
  // `depth` is what plate-gate PRINTS beside a licensed marker, so a stint that omitted the key
  // makes the gate report "read: undefined" over a read that is perfectly good. Default it to
  // "read" — the weaker of the two values, and the one the gate's own definition of a read means:
  // the page on screen with the corner numbers checked first, found or not found. Never default it
  // to "full": that would claim a word-by-word collation nobody performed.
  return { from, to: to || from, depth: r.depth || 'read', date: r.date || date, ...rest };
};

// ⛔⛔ SECOND FAILURE, 2026-09-06 ON 8963, AND IT IS THIS FILE'S OWN LESSON ONE LEVEL UP.
// The code above normalizes the shape of a READ and assumed the shape of the FILE: it did
// `for (const raw of s.reads || [])`, so a stint file that was a bare ARRAY, or wrapped its reads
// under `works`, or keyed them by idno, yielded NOTHING — and the run reported "0 unusable".
// Six stints wrote FOUR different file shapes on one work. Four of the six were dropped in silence
// and the summary line said the merge had succeeded.
// ⚑ The harm is the same silent one the header describes: plate-gate then goes red over markers
// that ARE licensed, which reads exactly like a stint firing on an unread column — and the
// tempting repair is to widen a recorded range, i.e. to claim a read nobody performed.
// ⭐ THE FIX IS NOT ONLY THE UNWRAPPER. It is that a file yielding zero reads is now an ERROR.
// "I could not understand this file" and "this file records nothing" must never again print the
// same line, because only the second is a legitimate result and it never actually happens: a
// stint that read nothing does not write a plate-reads file at all.
const extractReads = (s, f) => {
  if (Array.isArray(s)) return s;                                  // bare array
  if (Array.isArray(s.reads)) return s.reads;                      // {reads:[...]}
  if (Array.isArray(s.pages)) return s.pages;                      // {pages:[...]}
  const out = [];
  for (const [k, v] of Object.entries(s)) {                        // {works:{...}} / {"<idno>":{...}}
    if (!v || typeof v !== 'object' || k.startsWith('_') || k === 'note') continue;
    if (Array.isArray(v)) { out.push(...v); continue; }
    if (Array.isArray(v.reads)) { out.push(...v.reads); continue; }
    for (const vv of Object.values(v)) {
      if (vv && typeof vv === 'object' && Array.isArray(vv.reads)) out.push(...vv.reads);
    }
  }
  return out;
};

let added = 0, skipped = 0, bad = 0, empty = [];
for (const f of files) {
  const s = JSON.parse(readFileSync(f, 'utf8'));
  const found = extractReads(s, f);
  if (!found.length) { empty.push(f); continue; }
  for (const raw of found) {
    const r = normalize(raw, s.date);
    if (!r) { bad++; console.error(`  ⚠ ${f}: read with no column range, skipped: ${JSON.stringify(raw).slice(0, 120)}`); continue; }
    // ⛔ Dedup on range AND depth (2026-12-19). Keyed on range alone, a later stint's word-by-word
    // "full" collation of a page was dropped behind stint 1's whole-work "read" survey of the same
    // page: 7771 lost 38 full reads and 7778 lost 49, and plate-gate stayed green (a "read" licenses
    // a marker), so nothing showed it. Two depths of one page are two different facts.
    if (work.reads.some(x => x.from === r.from && x.to === r.to && (x.depth || '') === (r.depth || ''))) { skipped++; continue; }
    work.reads.push(r); added++;
  }
}
work.reads.sort((a, b) => String(a.from).localeCompare(String(b.from)));
if (roundTripSafe) writeFileSync(MASTER, JSON.stringify(master, null, 1) + '\n');
else {
  const out = `data/briefs/${idno}-PLATE-READS-merged.json`;
  writeFileSync(out, JSON.stringify({ [idno]: work }, null, 1) + '\n');
  console.error(`⛔ ${MASTER} does not survive a JSON round trip (key order / hand-spliced indentation), so it was NOT written.`
    + `\n   The merged block for ${idno} is in ${out}: splice it into ${MASTER} as TEXT (e.g. before an existing work's key), then check`
    + `\n   that \`git diff --stat ${MASTER}\` shows insertions only.`);
}
console.log(`merged ${added} reads into ${idno} (${skipped} already present, ${bad} unusable) — ${work.reads.length} total`);
for (const f of empty) console.error(`  ⛔ ${f}: NO READS FOUND. A stint that read nothing writes no file, so this is an unrecognized file shape, not an empty result. Merge NOT complete.`);
if (bad || empty.length) process.exit(1);
