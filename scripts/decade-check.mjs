#!/usr/bin/env node
// Decade blocker — run after every 10 shipped works, before translating more.
// Usage: node scripts/decade-check.mjs
//
// The Bonaventure/Christian-Library convention: translation cadence pauses at each
// decade so accumulated small debts get collected instead of scrolling past in agent
// reports. This script COLLECTS mechanically — it does not fix. Everything it finds
// is a decision or a small edit; the point is that nothing stays invisible.
//
// Exit non-zero if any BLOCKING category is non-empty (things that corrupt the data
// layer). Advisory categories report but never block.

import fs from 'node:fs';
import path from 'node:path';
import { stripMarkers } from './lib/sentence-markers.mjs';
import { englishStateOf } from './lib/text-state.mjs';

const ROOT = path.join(import.meta.dirname, '..');
const p = (...a) => path.join(ROOT, ...a);
const read = f => stripMarkers(fs.readFileSync(f, 'utf8'));
const jread = f => JSON.parse(read(f));

const shipped = fs.readdirSync(p('src/english'))
  .filter(id => fs.existsSync(p('src/latin', id, 'manifest.json')));

const blocking = [], advisory = [];
const section = (arr, title, items, hint) => {
  if (items.length) arr.push({ title, items, hint });
};

// ─── 1. Scripture Migne prints inline, never wrapped in [n: ] ──────────────────
// The indexer only harvests [n: ] notes, so these are invisible to the scripture
// index. One occurrence is noise; a cluster means the harvester needs extending.
{
  const re = /\((?:I{1,3}V?\s+)?[A-Z][a-z]{1,7}\.\s+[IVXLCDM]+,\s*[0-9][^)]*\)/g;
  const hits = [];
  for (const id of shipped) {
    for (const f of fs.readdirSync(p('src/latin', id)).filter(x => /^\d+\.md$/.test(x))) {
      const body = read(p('src/latin', id, f)).replace(/\[n: [^\]]*\]/g, '');
      for (const m of body.match(re) || []) hits.push(`${id}/${f}: ${m}`);
    }
  }
  section(advisory, 'Scripture printed inline, not in [n: ] — invisible to the index', hits,
    'One or two: leave. A cluster: extend the harvester the way [f: ] was extended.');
}

// ─── 2. Unparsed citations, split by cause ────────────────────────────────────
// Alias gaps are a one-line fix. Structural forms (chapter-only, compound refs,
// "et" connectors) need a parser decision — don't conflate them.
{
  const aliasGap = [], structural = [], anaphoric = [];
  for (const series of fs.readdirSync(p('data/index')).filter(d => fs.statSync(p('data/index', d)).isDirectory())) {
    for (const f of fs.readdirSync(p('data/index', series)).filter(x => x.endsWith('.json'))) {
      const j = jread(p('data/index', series, f));
      for (const u of j.unparsed || []) {
        const line = `${j.textIdno} @ ${u.column}: ${u.raw}`;
        // Anaphoric refs (Id./Ibid.) have no book name by nature — they are neither an
        // alias gap nor a parser-shape problem, so classifying them as either sends
        // you looking for a fix that does not exist. They need chain resolution.
        if (/^\(?\s*(Id|Ibid|Idem)\b/i.test(u.raw)) { anaphoric.push(line); continue; }
        // index-work records WHY it failed; trust that over re-guessing from the string
        (u.reason === 'unknown-book' ? aliasGap : structural).push(line);
      }
    }
  }
  section(blocking, 'Unparsed citations — ALIAS GAP (one-line fix in BOOKS)', aliasGap,
    'Add the abbreviation to BOOKS in scripts/index-work.mjs, re-index.');
  section(advisory, 'Unparsed citations — STRUCTURAL (parser decision)', structural,
    'Chapter-only refs, compound refs, "et" connectors. Logged not dropped; decide as a batch.');
  section(blocking, 'Unparsed citations — ANAPHORIC (Id./Ibid.) not resolved', anaphoric,
    'Both the [n: ] and [f: ] paths resolve these at index time now. Anything landing here ' +
    'escaped isAnaphoric() in scripts/index-work.mjs — widen that test, do not hand-patch.');

  // Anaphora that reached the resolver but had nothing to point at (an Ibid. as the
  // first citation in a work). Rule 9's guarantee cannot hold for these.
  {
    const rows = [];
    for (const series of fs.readdirSync(p('data/index')).filter(d => fs.statSync(p('data/index', d)).isDirectory()))
      for (const f of fs.readdirSync(p('data/index', series)).filter(x => x.endsWith('.json'))) {
        const j = jread(p('data/index', series, f));
        for (const x of [...(j.scripture || []), ...(j.fontes || [])])
          if (x.unresolvedAnaphor) rows.push(`${j.textIdno} @ ${x.column}: ${x.raw ?? x.refDisplay} (no preceding citation)`);
      }
    section(blocking, 'Anaphoric refs with NO antecedent — resolution impossible', rows,
      'An Ibid. with nothing before it usually means the work starts mid-text, or a preceding ' +
      'note was dropped upstream. Check the plate before accepting it.');
  }
}

// ─── 3. Pattern-4 conformance (translation-style.md rule 4) ───────────────────
// "A florilegium whose index reports 0 fontes is a pipeline failure."
{
  const bad = [];
  // Italics must be PAIRED, not pattern-matched. A regex like /\*[^*]{2,60}\*/ has no
  // way to know whether it started on an opening or a closing asterisk, so it happily
  // returns the GAP between two italic runs — which is how "CAP. II." and "Num. 3."
  // (both plain running text between two italicized titles) were read as locator tails
  // and produced a 4/4 false-positive rate. Split per line and take odd segments.
  const italics = text => text.split('\n').flatMap(line => {
    const parts = line.split('*');
    return parts.length % 2 === 1 ? parts.filter((_, i) => i % 2 === 1) : []; // unbalanced line: skip
  }).filter(s => s.length >= 2 && s.length <= 60);
  // Tightened 2026-07-19 after a 4/4 false-positive rate. The old test allowed bare
  // `c.` and `n.`, which match inside [n: (...)] markers and inside ordinary words,
  // so every lemma-and-gloss commentary looked like a florilegium. Require a
  // multi-letter locator abbreviation followed by a numeral; `n./c.` only count when
  // preceded by a work-title abbreviation (e.g. "De consid., c. 3").
  const locatorish = /\b(lib|cap|num|serm|epist|tract|hom|tom)\.\s*[0-9IVXLCDM]|\b[a-z]{3,}\.,?\s+[nc]\.\s*[0-9]|\bibid\b/i;
  for (const id of shipped) {
    const latin = fs.readdirSync(p('src/latin', id)).filter(x => /^\d+\.md$/.test(x))
      // strip [n: ...] notes: a citation already IN the note pipeline is not an
      // untagged inline tail, and counting it is what produced the false positives.
      .map(f => read(p('src/latin', id, f))
        .replace(/^---\n[\s\S]*?\n---\n/, '')   // frontmatter: heads[] holds Latin titles
        .replace(/\[n: [^\]]*\]/g, '')).join('\n');
    const tails = italics(latin).filter(s => locatorish.test(s));
    if (tails.length < 5) continue; // below this it isn't a florilegium
    const idxPath = p('data/index/pl', `${id}.json`);
    if (!fs.existsSync(idxPath)) continue;
    const j = jread(idxPath);
    const inline = (j.fontes || []).filter(x => x.inline).length;
    if (!inline) bad.push(`${id}: ${tails.length} locator-shaped italic runs in the Latin, 0 inline fontes indexed`);
  }
  section(blocking, 'Pattern-4 gate — locator tails present but untagged', bad,
    'Tag with [f: ] per translation-style.md pattern 4, then re-index.');
}

// ─── 3b. Column-band continuity ───────────────────────────────────────────────
// RESOLVED 2026-07-19 — band "gaps" are NOT text loss, and this check no longer
// claims they are. Evidence: all 49 of the 3+ band gaps were same-letter (D->D,
// C->C, B->B) with ZERO changing letter, which is not what random loss looks like;
// the Latin reads continuously across every junction sampled ("Sacramentis ‖
// baptismi", "ad evidentiam ‖ elicitur"); and a per-column band census showed 784
// columns recording all four quarter-marks but exactly 49 recording only one — the
// same 49. Migne's A–D marks are positional quarter-guides transcribed where they
// appear, not a guaranteed four-per-column, so arithmetic over them manufactures
// phantom gaps. What IS worth watching is a junction where the text breaks mid-word,
// which would indicate a genuinely dropped line (cf. Joel/Calfa line-dropping).
{
  const B = 'ABCD';
  const key = c => { const m = c.match(/^0*(\d+)([A-D])?$/); return m ? [+m[1], m[2] ? B.indexOf(m[2]) : -1] : null; };
  const midSentence = [], benign = [];
  for (const id of shipped) {
    const files = fs.readdirSync(p('src/latin', id)).filter(x => /^\d+\.md$/.test(x)).sort();
    const body = files.map(f => read(p('src/latin', id, f)).replace(/^---\n[\s\S]*?\n---\n/, '')).join('\n');
    const marks = [...body.matchAll(/\[(\d{3,5}[A-D]?)\]/g)];
    for (let i = 1; i < marks.length; i++) {
      const a = key(marks[i - 1][1]), b = key(marks[i][1]);
      if (!a || !b || a[1] < 0 || b[1] < 0) continue;
      const an = a[0] * 4 + a[1], bn = b[0] * 4 + b[1];
      if (bn <= an + 1) continue;
      // The signal is TEXT CONTINUITY, not band arithmetic. A junction where the
      // preceding text ends mid-word means a line was dropped upstream; a junction
      // that resumes cleanly is just an untranscribed quarter-mark.
      const before = body.slice(0, marks[i].index).trimEnd();
      const line = `${id}: ${marks[i - 1][1]} -> ${marks[i][1]} (${bn - an - 1} band(s))`;
      // ends mid-word: last token is a bare word fragment with no closing punctuation
      // AND the resuming text starts lowercase without a space-separated boundary
      const after = body.slice(marks[i].index).replace(/^\[\d{3,5}[A-D]?\]/, '');
      if (/[a-z]-$/.test(before) || (/[a-zA-Z]$/.test(before) && /^[a-z]/.test(after) && !/\s$/.test(before) && !/^\s/.test(after)))
        midSentence.push(line);
      else benign.push(line);
    }
  }
  section(blocking, 'Column junction breaks MID-WORD — a line was dropped upstream', midSentence,
    'This is the real text-loss signature. Check the plate (archive.org scan) and patch with ' +
    'provenance like data/calfa-patches/.');
  section(advisory, 'Column-band gaps (untranscribed quarter-marks, text continuous)', benign,
    'Migne\'s A-D marks are positional guides transcribed where they appear, NOT four per column ' +
    '— see the note above. Tracked only so a sudden jump in the count is visible.');
}

// ─── 3c. Frontmatter noteCount vs the actual notes in the chunk ───────────────
// Translation agents are told "your frontmatter noteCount tells you what to expect"
// and count markers against it, so a wrong count actively misleads them. Cheap to
// verify, and a mismatch means either a stale chunk or a live chunker bug.
{
  const bad = [];
  for (const id of shipped) {
    for (const f of fs.readdirSync(p('src/latin', id)).filter(x => /^\d+\.md$/.test(x))) {
      const raw = read(p('src/latin', id, f));
      const declared = raw.match(/^noteCount: (\d+)$/m);
      if (!declared) continue;
      const actual = (raw.replace(/^---\n[\s\S]*?\n---\n/, '').match(/\[n: /g) || []).length;
      if (Number(declared[1]) !== actual) bad.push(`${id}/${f}: declared ${declared[1]}, actual ${actual}`);
    }
  }
  section(advisory, 'Frontmatter noteCount disagrees with the chunk body', bad,
    'Agents are told to count markers against this. Re-chunking fixes it, but re-chunking a ' +
    'TRANSLATED work changes its Latin frontmatter and breaks the English twin\'s verify — ' +
    'so fix the chunker for future works and leave shipped pairs internally consistent.');
}

// ─── 4. Shipped works missing an author bio ───────────────────────────────────
// Without one the byline falls back to the Latin form — fine at stage, not at deploy.
{
  const bios = jread(p('data/author-bios.json'));
  const missing = [];
  for (const id of shipped) {
    const m = jread(p('src/latin', id, 'manifest.json'));
    for (const a of m.authors || []) if (!bios[a]) missing.push(`${id}: ${a}`);
  }
  section(blocking, 'Shipped works whose author has no bio (byline falls back to Latin)', missing,
    'Add to data/author-bios.json before this batch deploys.');
}

// ─── 5. works.json status not updated for works we shipped ────────────────────
// The 2026-07-10 gotcha: triage snapshots go stale the moment we ship a work
// ourselves, and a stale "none" puts an already-translated work back in the queue.
{
  const { works } = jread(p('data/works.json'));
  const byText = new Map();
  for (const w of works) for (const t of w.texts || []) byText.set(String(t.idno), [w, t]);
  const stale = [];
  for (const id of shipped) {
    const hit = byText.get(String(id));
    if (!hit) continue;
    const st = englishStateOf(hit[0], hit[1]);   // text-level override wins (scripts/lib/text-state.mjs)
    if (st !== 'ours')
      stale.push(`${id}: englishState=${st ?? 'null'} (we translated this)`);
  }
  section(blocking, 'works.json not marked ours — stale triage will re-queue these', stale,
    'Set translation.englishState = "ours". This is the 2026-07-10 recurrence guard.');
}

// ─── 6. Cruces awaiting Wilson's read-through ─────────────────────────────────
{
  const rows = [];
  for (const id of shipped) {
    const f = p('src/english', id, 'cruces.md');
    if (!fs.existsSync(f)) continue;
    const n = (read(f).match(/^[-*] |^#### /gm) || []).length;
    if (n) rows.push(`${id}: ~${n} logged`);
  }
  section(advisory, 'Cruces logged, awaiting read-through', rows,
    'Wilson reads on the live pages (standing call: publish ahead of read-through).');
}

// ─── 7. Corrected citations — the audit trail, surfaced deliberately ──────────
{
  const rows = [];
  for (const series of fs.readdirSync(p('data/index')).filter(d => fs.statSync(p('data/index', d)).isDirectory())) {
    for (const f of fs.readdirSync(p('data/index', series)).filter(x => x.endsWith('.json'))) {
      const j = jread(p('data/index', series, f));
      for (const s of j.scripture || []) if (s.corrected)
        rows.push(`${j.textIdno} @ ${s.column}: "${s.refDisplay}" -> ${s.refKey} (printed ${s.refKeyPrinted})`);
    }
  }
  section(advisory, 'Scripture refs corrected away from Migne\'s printed numbers', rows,
    'Every one is a judgment call. Skim to confirm none is wrong.');
}

// ─── report ───────────────────────────────────────────────────────────────────
const show = (arr, label) => {
  if (!arr.length) return;
  console.log(`\n${label}`);
  for (const s of arr) {
    console.log(`\n  ${s.title} (${s.items.length})`);
    for (const i of s.items.slice(0, 12)) console.log(`    - ${i}`);
    if (s.items.length > 12) console.log(`    … ${s.items.length - 12} more`);
    console.log(`    → ${s.hint}`);
  }
};

console.log(`DECADE CHECK — ${shipped.length} works shipped`);
show(blocking, 'BLOCKING — data-layer debt, clear before translating more:');
show(advisory, 'ADVISORY — collect, decide, or carry forward:');
if (!blocking.length && !advisory.length) console.log('\nClean. Nothing accumulated this decade.');
else if (!blocking.length) console.log('\nNothing blocking.');
process.exit(blocking.length ? 1 : 0);
