#!/usr/bin/env node
// Inject MIGNE'S OWN foot-of-page conjecture notes into the Latin chunks as [cn: …].
//
// Usage: node scripts/inject-plate-notes.mjs <textIdno> [--dry-run] [--quiet]
//
// Migne prints numbered textual notes at the foot of every page — editorial
// conjectures, set `Forte *word*.` — and Corpus Corporum's TEI contains NONE of them
// (measured 2026-08-18: zero across all 5,276 PL files / 498,774 <note> elements).
// They are recovered from the plate at chunking time into data/plate-notes/<idno>.tsv
// (CLAUDE.md, "Migne's conjecture notes"). This script is what puts them back where
// Migne put them: beside the word he queried.
//
// The marker is [cn: <n> | <note text>] and it lives in the LATIN chunk ONLY
// (Wilson, 2026-08-18). That is the opposite rule from [d:] / [sic:] / [var:] / [cj:],
// which are English-only — and for the same reason those are: the Latin chunk carries
// what MIGNE printed and nothing of ours. His foot-of-page note is his. Our conjecture
// beside a printed word is [cj: …] and stays English-side.
//
// NEVER adopted into the text: the printed reading stands, the conjecture sits beside
// it. A translator meets the note where Migne's reader met it and may follow it, but
// the Latin body is never emended (translation-style.md Pattern 7).
//
// Matching is deliberately strict — a note placed against the wrong word would enter
// the apparatus wearing Migne's voice. A row whose anchor is missing, or found more
// than once, is REPORTED AND SKIPPED, never guessed at.
//
// Idempotent: existing [cn: …] markers are stripped before injection, so re-running
// after a re-chunk (which rewrites the chunks from TEI) restores exactly the same state.

import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.join(import.meta.dirname, '..');
const idno = process.argv[2];
const DRY = process.argv.includes('--dry-run');
const QUIET = process.argv.includes('--quiet');
if (!idno) { console.error('usage: node scripts/inject-plate-notes.mjs <textIdno> [--dry-run]'); process.exit(1); }

const tsvPath = path.join(ROOT, 'data/plate-notes', `${idno}.tsv`);
const latDir = path.join(ROOT, 'src/latin', String(idno));
if (!fs.existsSync(tsvPath)) { console.error(`no plate notes for ${idno} (${path.relative(ROOT, tsvPath)})`); process.exit(1); }
if (!fs.existsSync(latDir)) { console.error(`no Latin chunks for ${idno} — chunk the work first`); process.exit(1); }

// ── the note number as Migne prints it: 46 · 12-13 (one note serving two markers) ·
// 62* (a second note on a page whose sequence had already run out). All three are
// attested in the first work read (11613); a number outside this shape is a
// transcription fault, not a new Migne convention, so it is an error.
// ⭐ '*' is a key in its own right (Wilson, 2026-08-24). Beside the numbered conjecture
// sequence Migne prints a SECOND foot-of-page layer keyed by an asterisk: editorial
// cross-references rather than textual conjectures — PL 114 p. 37, in the Baruch preface
// itself, keys "in Vulgata editione*" to "* Vulgata editio, de qua fit mentio in prologo
// super Baruch, exponitur in prologo super Ezechielem. Caetera plana sunt." Our source
// carries neither layer. An asterisk row takes no part in the numeric sequence check
// below, because it belongs to no sequence.
// ⭐ A LETTER is a key in its own right too (8950 Liber Genesis, read 2026-09-05). Migne
// keys this book's foot notes with a raised letter — `(a) Revocantur lector ad tomos
// Patrologiae nostrae. EDIT.` at the foot of col 67/68, and `a In Hebraeo est gahon, quod
// ventrem et pectus significat.` at the foot of col 93/94. The sequence RESTARTS on each
// page, so like the asterisk layer it takes no part in the numeric run check below.
// ⚑ And unlike either other layer, OUR TEI CARRIES THE ANCHOR: Corpus Corporum keeps the
// raised letter (`col. 13 ª`, `« pectus ª »`) while dropping the note it points to — so on
// this book the anchors are findable mechanically and the layer need not be sampled for.
const NOTE_NO = /^(?:[0-9]+(?:-[0-9]+)?\*?|\*{1,3}|[a-z])$/;
const MARKER_IN_ANCHOR = /\s*\(([0-9]+(?:-[0-9]+)?\*?)\)/;
// The asterisk layer is not parenthesised: Migne sets a raised * directly against the
// word. Kept as a separate pattern rather than an alternation so that the numeric path
// is byte-for-byte what it was before this class existed.
const MARKER_ASTERISK = /\s*(\*{1,3})(?![\w*])/;
// The letter layer as our TEI spells it: Migne's raised `a` arrives as the ordinal
// indicator ª or as a true superscript letter, depending on the transcription. Both are
// mapped to the plain letter before the key is compared, so the TSV always records the
// letter Migne printed rather than whichever glyph the digitization happened to choose.
const MARKER_LETTER = /\s*([\u00aa\u1d43\u1d47\u1d9c\u1d48\u1d49])(?![\w])/;
const LETTER_OF = { '\u00aa': 'a', '\u1d43': 'a', '\u1d47': 'b', '\u1d9c': 'c', '\u1d48': 'd', '\u1d49': 'e' };

// ⭐ FLOSS'S TWO LAYERS (PL 122, Wilson 2026-09-16; data/briefs/PL122-VARIAE-LECTIONES-RULING.md,
// translation-style.md E10). PL 122 reprints Floss's 1853 edition, whose apparatus is HIS, not
// Migne's, so it must not wear [cn:]. An optional 7th TSV column `layer` says which:
//   cn (default) — Migne's own note, exactly as before this column existed
//   vl — Floss's VARIAE LECTIONES, keyed by a raised NUMBER restarting per page → [vl: 1 | …], Latin-only
//   fn — Floss's NOTAE, keyed by a raised LETTER restarting per page → [fn: a | …], paired with an English [nt:]
// Both keys are ABSENT from our TEI, so the anchor carries them parenthesised, `(1)` / `(a)`, and they
// are cut out and the halves searched as one phrase, like Migne's numbers. Neither layer runs a
// sequence: the numbering restarts on every page.
// vl-prose (Wilson, 2026-09-17): a VARIAE LECTIONES note that is a SENTENCE, not a bare reading, takes the key
// suffix `+` → [vl: 5+ | …] and a translated English [nt:], by the same content test as the asterisk layer.
const LAYERS = new Set(['cn', 'vl', 'fn', 'vl-prose']);
const MARKER_FN = /\s*\(([a-z])\)/;
// ⭐ Multi-letter NOTAE keys (9184 Dionysius, 2026-12-09): Floss runs his raised letters past z as
// aa…zz, aaa…qqq (and prints the double w as vvvv), so a key may be several letters. For such a key the
// anchor's marker is looked up by that exact key; single-letter and '*' keys keep MARKER_FN, so every
// earlier work takes the identical path. Two rows may share a key on one page (n597 prints vv twice):
// placement is by anchor phrase, not by key, so they do not collide.
const markerFnFor = key => /^(?:[a-z]{2,}|[0-9]+)$/.test(key) ? new RegExp('\\s*\\((' + key + ')\\)') : MARKER_FN;

// ── normalisation for MATCHING ONLY. The plate reader transcribes Migne's ligatures
// (præsentiæ); the TEI spells them out (praesentiae). Neither is wrong and neither is
// rewritten — we only need them to compare equal while we look for the anchor.
const fold = s => s
  .replace(/æ/g, 'ae').replace(/Æ/g, 'Ae')
  .replace(/œ/g, 'oe').replace(/Œ/g, 'Oe')
  .replace(/[‘’]/g, "'").replace(/[“”]/g, '"')
  .toLowerCase();

// Build a searchable view of a chunk body with an index map back to the original.
// Everything in brackets is apparatus that can fall in the MIDDLE of an anchor phrase
// ([1148A] column marks, [n: …] citations, an earlier [cn: …]) — invisible to the plate
// reader, so it must be invisible to the search too.
const APPARATUS = /\[(?:[0-9]{3,5}[A-D]?|n: [^\]]*|nt: [^\]]*|f: [^\]]*|cn: [^\]]*|vl: [^\]]*|fn: [^\]]*)\]/g;
// Whitespace is dropped from the view entirely, not merely collapsed: Migne sets French
// spacing before ; : ? » and the TEI does not, and an anchor read off the plate carries
// his spacing. Matching on letters alone removes a whole class of false misses that have
// nothing to do with the reading.
function searchView(body, noStars = false) {
  const skip = new Uint8Array(body.length);
  for (const m of body.matchAll(APPARATUS)) skip.fill(1, m.index, m.index + m[0].length);
  // The frontmatter repeats heads[] and the incipit, so a note keyed inside a head or a
  // title banner matched twice and was skipped as ambiguous (8382, 2026-09-19). Search the body.
  if (body.startsWith('---\n')) { const end = body.indexOf('\n---\n', 4); if (end > 0) skip.fill(1, 0, end + 5); }
  let view = '', map = [];
  for (let i = 0; i < body.length; i++) {
    if (skip[i] || /\s/.test(body[i]) || (noStars && body[i] === '*')) continue;
    view += body[i]; map.push(i);
  }
  return { view: fold(view), map };
}

const rows = [];
const lines = fs.readFileSync(tsvPath, 'utf8').split('\n').filter(l => l.trim());
const header = lines[0].split('\t');
const want = ['page', 'col', 'note_no', 'note_text', 'anchor_words', 'anchor_in_our_latin'];
const hasLayer = header[6] === 'layer';
if (want.some((w, i) => header[i] !== w) || (header.length > 6 && !hasLayer)) {
  console.error(`${path.relative(ROOT, tsvPath)}: header must be ${want.join(' / ')} [/ layer]`);
  process.exit(1);
}
const layerErrors = [];
for (const [i, line] of lines.slice(1).entries()) {
  const [page, col, note_no, note_text, anchor_words, anchor_in_our_latin, layerCell] = line.split('\t');
  const layer = (hasLayer && (layerCell || '').trim()) || 'cn';
  if (!LAYERS.has(layer)) layerErrors.push(`line ${i + 2}: layer "${layer}" is not cn / vl / fn`);
  else if ((layer === 'vl' || layer === 'vl-prose') && !/^[0-9]+\*?$/.test(note_no)) layerErrors.push(`line ${i + 2}: a [vl:] key is Floss's raised number (optionally starred, e.g. 14*: outside any sequence), not "${note_no}"`);
  else if (layer === 'fn' && !/^(?:[a-z]+|[0-9]+|\*)$/.test(note_no)) layerErrors.push(`line ${i + 2}: an [fn:] key is Floss's raised letter(s) (or a lone * outside any sequence), not "${note_no}"`);
  rows.push({ line: i + 2, page, col, note_no, note_text, anchor: anchor_words || '', found: (anchor_in_our_latin || '').trim(), layer });
}
if (layerErrors.length) { for (const e of layerErrors) console.error(`  ⛔ ${e}`); process.exit(1); }

// ── sequence check. The numbers run consecutively down the volume, so a GAP means a
// page was cropped short or a note was missed — this is the detector that caught a
// narrow-crop losing 3 of the first 10 on PL 202. It reports; it never fixes.
const seqErrors = [];
const nums = rows.filter(r => r.layer === 'cn').map(r => r.note_no).filter(Boolean);
for (const n of nums) if (!NOTE_NO.test(n)) seqErrors.push(`note_no "${n}" is not a Migne note number`);
const plain = nums.filter(n => /^[0-9]+$/.test(n)).map(Number);
const spans = nums.filter(n => /^[0-9]+-[0-9]+$/.test(n));
const covered = new Set(plain);
for (const s of spans) { const [a, b] = s.split('-').map(Number); for (let k = a; k <= b; k++) covered.add(k); }
// Migne's own sequence skips numbers now and then — 11613 never prints (59) — so a gap
// can be HIS. Those are declared per work in coverage.json (`sequence_gaps_documented`),
// one number at a time, and only after the plate has been looked at. Everything else is
// ours to answer for.
const covPathEarly = path.join(ROOT, 'data/plate-notes/coverage.json');
const covEarly = fs.existsSync(covPathEarly) ? JSON.parse(fs.readFileSync(covPathEarly, 'utf8')) : { works: [] };
const covEntry = (covEarly.works || []).find(w => String(w.idno) === String(idno));
const documentedGaps = new Set((covEntry && covEntry.sequence_gaps_documented) || []);
if (covered.size) {
  const lo = Math.min(...covered), hi = Math.max(...covered);
  const missing = [];
  for (let k = lo; k <= hi; k++) if (!covered.has(k) && !documentedGaps.has(k)) missing.push(k);
  if (missing.length) seqErrors.push(`sequence gap: ${missing.join(', ')} missing between ${lo} and ${hi} — a page may have been cropped short. Read the plate; if the gap is Migne's own, record the number in coverage.json under sequence_gaps_documented.`);
}

// ── load chunks, strip any previous injection (idempotence)
const files = fs.readdirSync(latDir).filter(f => /^\d{4}\.md$/.test(f)).sort();
const bodies = new Map();
for (const f of files) {
  const raw = fs.readFileSync(path.join(latDir, f), 'utf8');
  bodies.set(f, raw.replace(/ ?\[(?:cn|vl|fn): [^\]]*\]/g, ''));
}

const injected = [], skipped = [], trimmed = [], headPlaced = [];
for (const r of rows) {
  if (!/^yes/i.test(r.found)) { skipped.push({ ...r, why: 'anchor not in our Latin (per the plate reader)' }); continue; }
  // isLetterKey is MIGNE'S letter layer only, whose glyph our TEI keeps; Floss's fn letters are not in it.
  // ⚑ But not every TEI keeps it (8382 Egbert, PL 89, 2026-09-19: six letter notes, no glyph in
  // our Latin). Where the plate reader writes the key parenthesised, `(a)`, the key is ABSENT from
  // our text and is cut out like Floss's letters; a bare glyph in the anchor means the TEI has it.
  const letterAbsent = r.layer === 'cn' && /^[a-z]$/.test(r.note_no) && !MARKER_LETTER.test(r.anchor) && MARKER_FN.test(r.anchor);
  const isLetterKey = r.layer === 'cn' && /^[a-z]$/.test(r.note_no) && !letterAbsent;
  // ⭐ fn '*' (2026-12-08, 9174 0096A): a Floss NOTA keyed by an asterisk, outside any sequence; the anchor shows a bare raised *.
  const m = r.layer === 'fn' && r.note_no === '*' ? r.anchor.match(MARKER_ASTERISK)
          : r.layer === 'fn' || letterAbsent ? r.anchor.match(r.layer === 'fn' ? markerFnFor(r.note_no) : MARKER_FN)
          : /^\*{1,3}$/.test(r.note_no) ? r.anchor.match(MARKER_ASTERISK)
          : isLetterKey ? r.anchor.match(MARKER_LETTER)
          : r.anchor.match(MARKER_IN_ANCHOR);
  if (!m) { skipped.push({ ...r, why: 'anchor does not show Migne\'s (n) marker, so the note has no place to attach' }); continue; }
  const key = isLetterKey ? LETTER_OF[m[1]] : m[1];
  if (key !== r.note_no) { skipped.push({ ...r, why: `anchor marker (${key}) disagrees with note_no ${r.note_no}` }); continue; }
  if (!r.note_text) { skipped.push({ ...r, why: 'no note text' }); continue; }

  // ⚑ THE LETTER LAYER IS THE ONE CASE WHERE OUR TEXT ALREADY CARRIES MIGNE'S KEY. His
  // numbers are absent from the TEI entirely, so for those the marker is cut out of the
  // anchor and the two halves are searched as one phrase. Do that to a letter row and the
  // search asks our Latin for `« pectus » tantum` while the file reads `« pectus ª »
  // tantum`, and the row is reported as a divergence between plate and text that does not
  // exist. So the glyph stays INSIDE the left window: the phrase then matches as printed,
  // and the [cn:] lands immediately after the raised letter — where Migne's key stands.
  const markerEnd = m.index + m[0].length;
  const prefix = r.anchor.slice(0, isLetterKey ? markerEnd : m.index);
  const suffix = r.anchor.slice(markerEnd);
  const norm = s => fold(s).replace(/\s+/g, '');
  const wordsOf = s => s.split(/\s+/).filter(Boolean);

  // The anchor is a phrase read off the plate, and its OUTER words are the ones most
  // likely to disagree with our TEI — a divergent reading two clauses away has nothing
  // to do with where this note attaches. So: try the whole phrase, then walk the window
  // in toward the marker, and take the first width that lands on EXACTLY ONE site.
  // The words immediately flanking the marker are never trimmed; if they are the ones
  // that disagree, the note is skipped for adjudication rather than placed by guess.
  //
  // ⚠ One anchor shape has NO left context at all: the plate reader's excerpt begins at
  // the marker itself ("(32) Defiguntur hic tempora…", note "f. *Designantur*."). The
  // conjecture there plainly addresses the word that FOLLOWS, so the marker goes after
  // that first word and the row is reported separately. That is an inference about
  // PLACEMENT from the excerpt, not about the reading — and it is checkable on the page.
  const pw = wordsOf(prefix), sw = wordsOf(suffix);
  const headAnchored = pw.length === 0;
  const windows = [];
  for (const k of [Infinity, 6, 4, 3, 2]) {
    const p = k === Infinity ? pw : pw.slice(-k);
    const s = k === Infinity ? sw : sw.slice(0, k);
    if (!p.length && !headAnchored) continue;
    if (headAnchored && s.length < 2) continue; // a single word is not an anchor
    const key = p.join(' ') + ' ' + s.join(' ');
    if (!windows.some(w => w.key === key)) windows.push({ key, p, s, k });
  }

  // ⭐ Italics (2026-12-08): the chunker now carries <i> as *…*, so a work chunked before that fix
  // and read against its italic-less Latin (21405) has anchors with no asterisks where the chunk
  // has them. Pass 1 is the exact search, unchanged; ONLY if it finds no unique site does pass 2
  // retry with `*` ignored on both sides. The marker then goes after any closing `*` that follows.
  let hits = [], used = null, starPass = false;
  for (const pass of [false, true]) {
   if (used) break;
   starPass = pass;
   for (const w of windows) {
    const target = norm(w.p.join(' ') + w.s.join(' ')).replace(pass ? /\*/g : /(?!)/g, '');
    // where the marker belongs inside `target`: after the left window, or — with no left
    // window at all — after the first word of the right one (the word the note names).
    const cut = (headAnchored ? norm(w.s[0]) : norm(w.p.join(' '))).replace(pass ? /\*/g : /(?!)/g, '').length;
    hits = [];
    for (const [f, body] of bodies) {
      const { view, map } = searchView(body, pass);
      let at = view.indexOf(target);
      while (at !== -1) { hits.push({ f, orig: map[at + cut - 1] + 1 }); at = view.indexOf(target, at + 1); }
    }
    if (hits.length === 1) { used = w; break; }
   }
  }
  if (!used) {
    skipped.push({ ...r, why: hits.length === 0 ? 'anchor phrase not found in the Latin chunks (our text and the plate reading may differ — adjudicate, do not guess)' : `anchor phrase occurs ${hits.length}× — ambiguous` });
    continue;
  }
  if (headAnchored) headPlaced.push({ ...r, word: used.s[0] });
  else if (used.k !== Infinity) trimmed.push({ ...r, k: used.k });
  const { f } = hits[0];
  let { orig } = hits[0];
  const body = bodies.get(f);
  if (starPass) while (body[orig] === '*') orig++;
  // Marker syntax across this corpus is [x: …] with NO nested brackets — every reader of
  // it, here and in the builders, stops at the first ]. Some plate rows carry a bracketed
  // aside from the reader ("F. *spr*  [TRUNCATED ON THE PLATE …]"), which would truncate
  // the marker and strand a ] in the Latin — and it did, silently, until a re-run placed
  // one note fewer than the run before it. The TSV keeps the reader's words verbatim; the
  // marker carries them in parentheses.
  const noteText = r.note_text.trim().replace(/\[/g, '(').replace(/\]/g, ')').replace(/\s+/g, ' ');
  const marker = r.layer === 'vl-prose' ? ` [vl: ${r.note_no}+ | ${noteText}]` : ` [${r.layer}: ${r.note_no} | ${noteText}]`;
  bodies.set(f, body.slice(0, orig) + marker + body.slice(orig));
  injected.push({ ...r, file: f });
}

if (!DRY) {
  for (const [f, body] of bodies) fs.writeFileSync(path.join(latDir, f), body);
  const mfPath = path.join(latDir, 'manifest.json');
  const mf = JSON.parse(fs.readFileSync(mfPath, 'utf8'));
  mf.plateNotes = {
    source: `data/plate-notes/${idno}.tsv`,
    rows: rows.length,
    injected: injected.length,
    ...(rows.some(r => r.layer !== 'cn') && { byLayer: Object.fromEntries([...LAYERS].map(l => [l, injected.filter(r => r.layer === l).length])) }),
    trimmedAnchor: trimmed.length,
    headAnchored: headPlaced.length,
    skipped: skipped.length,
    sequenceOk: seqErrors.length === 0,
  };
  fs.writeFileSync(mfPath, JSON.stringify(mf, null, 2));

  // Per-work capture status. Tier 3 = Migne's own notes recovered; "full" is claimed
  // ONLY when the numbered sequence is unbroken, because an unbroken sequence is the
  // one piece of evidence that nothing was cropped away. Anything else is "partial",
  // and under the file's own definition absence of a note there means nothing.
  const covPath = path.join(ROOT, 'data/plate-notes/coverage.json');
  const cov = JSON.parse(fs.readFileSync(covPath, 'utf8'));
  const series = (JSON.parse(fs.readFileSync(path.join(latDir, 'manifest.json'), 'utf8')).series || 'pl');
  const volume = mf.volume;
  const entry = cov.works.find(w => String(w.idno) === String(idno));
  const next = {
    idno: String(idno), series, volume,
    tier: 3,
    coverage: seqErrors.length === 0 ? (entry ? entry.coverage || 'full' : 'full') : 'partial',
    notes_recovered: rows.length,
    notes_placed: injected.length,
  };
  if (entry) Object.assign(entry, next); else cov.works.push(next);
  fs.writeFileSync(covPath, JSON.stringify(cov, null, 1));
}

const tag = DRY ? '(dry run) ' : '';
console.log(`${tag}${idno}: ${rows.length} plate notes — ${injected.length} injected, ${skipped.length} skipped`);
if (!QUIET) for (const h of headPlaced) console.log(`  · note ${h.note_no} (col ${h.col}): excerpt began at the marker — placed after *${h.word}*`);
if (!QUIET) for (const t of trimmed) console.log(`  · note ${t.note_no} (col ${t.col}): placed on a ${t.k}-word window — the wider anchor disagrees with our text`);
if (!QUIET) for (const s of skipped) console.log(`  ⚠ note ${s.note_no} (col ${s.col}): ${s.why}`);
for (const e of seqErrors) console.error(`  ⛔ ${e}`);
if (seqErrors.length) process.exit(2);
