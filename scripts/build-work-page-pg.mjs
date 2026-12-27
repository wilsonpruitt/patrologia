#!/usr/bin/env node
// Render a translated PG work as a static parallel Greek|English page in the
// approved migne.app design. PG variant of build-work-page.mjs.
// Usage: node scripts/build-work-page-pg.mjs <workKey>
// Emits site/pg/<vol>/<slug>/index.html.
//
// PG works from Calfa carry no section heads; alignment unit is the COLUMN.
// Both sides carry identical anchor sequences (verify-english-pg.mjs
// enforces), so the page pairs column blocks by anchor. Greek body is set in
// GFS Didot — the face Migne's own Greek type descends from.

import fs from 'node:fs';
import path from 'node:path';
import { nav } from './lib/chrome.mjs';
import { isFirstEnglishPG } from './lib/first-english.mjs';
import { canonicalTag, jsonLdScript, workJsonLd, writeWorkSiblings } from './lib/reading-layer.mjs';
import { stripMarkers } from './lib/sentence-markers.mjs';
import { figNameFor, FIG_DIR, FIG_LINE, PLATE_FIG_CSS } from './lib/pg-figures.mjs';

const key = process.argv[2];
if (!key) { console.error('usage: node scripts/build-work-page-pg.mjs <workKey>'); process.exit(1); }
const ROOT = path.join(import.meta.dirname, '..');
const grcDir = path.join(ROOT, 'src/greek', key);
const engDir = path.join(ROOT, 'src/english', key);
const manifest = JSON.parse(fs.readFileSync(path.join(grcDir, 'manifest.json'), 'utf8'));
const reg = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/pg-works.json'), 'utf8'));
const work = reg.works.find(w => w.key === key);
if (!work) { console.error(`no pg-works.json entry for ${key}`); process.exit(1); }
const bios = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/author-bios.json'), 'utf8'));
const workAbout = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/work-about.json'), 'utf8'));

// Phase 0/B ⟦pN⟧/⟦sN⟧ markers. A page is cut into per-column-anchor ROWS, so a sentence marker
// can land in a row that never saw its ⟦pN⟧. Qualify them first: ⟦pN⟧ is consumed, and every
// ⟦sK⟧ becomes ⟦q<chunk>.<N>|<K>⟧, which names its own paragraph. With keep=false (anything
// that is not the parallel view) all markers are stripped.
const qualifyMarkers = (text, chunk) => {
  let cur = null;
  return text.replace(/⟦p(\d+[a-z]?)⟧ ?|⟦s(\d+(?:\+s?\d+)*)⟧/g, (m, pid, sid) => {
    if (pid !== undefined) { cur = `${chunk}.${pid}`; return ''; }
    return cur ? `⟦q${cur}|${sid.replace(/s/g, '')}⟧` : '';
  });
};
const body = (f, chunk, keep) => {
  const raw = fs.readFileSync(f, 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '');
  return (keep ? qualifyMarkers(raw, chunk) : stripMarkers(raw)).trim();
};
const joined = (dir, keep = false, chunks = manifest.chunks) => chunks
  .map(c => body(path.join(dir, `${String(c.chunk).padStart(4, '0')}.md`), c.chunk, keep))
  .join('\n\n');

// Rows pair Greek|English per column anchor, but CUT at the sentence end
// nearest BEFORE each anchor, not at the raw column break — Migne's columns
// break mid-sentence, and a row ending on a dangling article reads badly
// (Wilson, 2026-07-03). The anchor itself renders inline at its exact plate
// position, hanging into the margin (the Abbo treatment); no words move.
const anchorRe = /\[(\d{4})\]/g;

// ⛔ A CUT MUST NEVER LAND INSIDE A MARKER. An inline marker can run to several
// sentences, and the terminal-finder below is looking for exactly that shape —
// so a multi-sentence marker sitting just before a column anchor gets TORN, and
// the halves fail in different ways: the head keeps a literal "[ed: …" that no
// transform matches (the regexes need the closing bracket), and the tail renders
// as bare prose in the author's own voice, ending on a stray "]".
// This was live on migne.app on `sermo-iii-in-annuntiationem`: an editorial note
// explaining that a section head is LOST from our source read as Glabas's text.
// No words are dropped by the tear, which is why it survived every gate — the
// word counts, the ratios and the parity all check out on a torn marker.
// PG-only in practice: build-work-page.mjs (PL) never calls sentenceRows.
const MARKER_SPAN = /\[(?:n|nt|f|sic|ed|var|lat|b|fig):(?:[^\][]|\[\d{3,5}[A-D]?\])*\]/g;
const markerSpans = text => [...text.matchAll(MARKER_SPAN)]
  .map(m => [m.index, m.index + m[0].length]);

function sentenceRows(text, terminalRe) {
  const anchors = [...text.matchAll(anchorRe)];
  const spans = markerSpans(text);
  const insideMarker = i => spans.some(([a, b]) => i > a && i < b);
  // a plate figure (data/briefs/PG-FIGURES.md) is a block of its own, so the end of one is a boundary as good as a sentence end
  const figEnds = [...text.matchAll(/\[fig: [^\]]*\]\s*/g)].map(m => m.index + m[0].length);
  const cuts = anchors.map((m, i) => {
    if (i === 0) return 0;
    // VERSE (work.verse, hy-to-site.py): a column's anchor sits on the same printed line in the Greek and the English, so the row is cut AT the
    // anchor's line (backing over the line's own ⟦q…⟧ marker), never at a "sentence end" — in verse every line begins with a capital, and a numeral
    // like "I." in a hymn's heading would pass for one, cutting Greek and English at different places.
    if (work.verse) { let at = m.index; const pre = text.slice(0, at).match(/(?:⟦q[^⟧]*⟧ ?)+$/); return pre ? at - pre[0].length : at; }
    // work.paraCut (Pandect, 2026-12-27): an anchor that opens a paragraph cuts AT the paragraph, so that the "Amen." of the piece before is not
    // carried over into the next column's row
    if (work.paraCut) { const pre = text.slice(0, m.index).match(/\n\s*\n((?:⟦[psq][^⟧]*⟧ ?)*)$/); if (pre && m.index - pre[1].length > anchors[i - 1].index) return m.index - pre[1].length; }
    let last = m.index, mm;
    terminalRe.lastIndex = 0;
    while ((mm = terminalRe.exec(text.slice(0, m.index)))) {
      const at = mm.index + mm[0].length;
      if (!insideMarker(at)) last = at; // a terminal inside a marker is not a sentence end
    }
    // a sentence that spans TWO anchors (Maximus Opuscula mo-015: Opusc. 12's last sentence runs over cols 0145-0146): the cut would
    // fall before the previous anchor and leave that column's row without its anchor; cut at the anchor itself instead
    for (const e of figEnds) if (e <= m.index && e > last) last = e;
    // paraCut again: "24. ON WRATH" is one heading; its numeral's point is no sentence end, so the row begins at the heading
    if (work.paraCut) { const p0 = text.lastIndexOf('\n\n', last) + 2, p1 = text.indexOf('\n\n', last); if (p1 > 0 && p1 < m.index && p0 > anchors[i - 1].index && text.slice(p0, p1).replace(/⟦[^⟧]*⟧|\[[^\]]*\]/g, '').trim().length < 120) last = p0; }
    if (i > 0 && last <= anchors[i - 1].index) last = m.index;
    // the anchor's own fallback position can sit inside a marker too — back the
    // cut out to the marker's start rather than through its middle
    const span = spans.find(([a, b]) => last > a && last < b);
    return span ? span[0] : last;
  });
  return anchors.map((m, i) => ({
    col: m[1],
    text: text.slice(cuts[i], i + 1 < cuts.length ? cuts[i + 1] : text.length).trim(),
  }));
}
// sentence terminal + space, followed by a capital or a column anchor.
// Greek: '.' and ';' (erotimatiko) end sentences — the ano teleia does NOT.
const GRC_TERM = /[.;][)\]»]*\s+(?=(?:⟦q[^⟧]*⟧ ?)*(?:[A-ZΑ-ΩἈ-ᾯὉ-Ὗ«]|\[\d{4}\]))/g;
const ENG_TERM = /[.!?][)\]»”"']*\s+(?=(?:⟦q[^⟧]*⟧ ?)*(?:[A-ZΑ-Ω«“"]|\[\d{4}\]))/g;
// Latin-only chunks (language: "la": Or. I, III, VI of Sophronius, which Migne prints in Latin only): '.', '!' and '?' end a sentence.
const LAT_TERM = /[.!?][)\]»]*\s+(?=(?:⟦q[^⟧]*⟧ ?)*(?:[A-ZÆŒ«]|\[\d{4}\]))/g;

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const colId = c => 'c' + String(parseInt(c, 10));
const colDisp = c => String(parseInt(c, 10));

// `.notecite` is nowrap so a locator never splits across a line — right for
// "Prov. v, 22", wrong for anything sentence-length, which cannot share a line
// and so drops to one of its own AND stretches the justified line above it into
// a row of isolated words. CSS cannot branch on content length; the builder can,
// because it holds the text. Real locators are tiny (site-wide: median 12 chars,
// p95 18, p99 37) and the tail past ~35 is compound reference lists and Migne's
// editorial prose — 41 of them were live, up to 592 chars, the longest on the
// Becket vita. 32 sits in that gap. Being wrong toward wrapping costs a rare
// long locator an ugly break; being wrong the other way breaks the column.
const NOWRAP_MAX = 32;
const noteCls = (s, extra = '') =>
  `notecite${extra ? ' ' + extra : ''}${String(s).replace(/<[^>]*>/g, '').trim().length > NOWRAP_MAX ? ' wraps' : ''}`;

// Marker CONTENT is italicised HERE, at emission, not by the global asterisk pass
// at the foot of paras(). Kept byte-identical to build-work-page.mjs, which carries
// the full account: that pass pairs asterisks left-to-right across the whole
// paragraph, so an italic run inside a marker that sits inside an italic lemma
// cross-pairs with the lemma and emits an unbalanced `</i>`. The two builders must
// not drift on the same pattern — that is the mistake that put 47 raw markers on
// live PG pages in 2026-08-01.
const ital = s => String(s).replace(/\*([^*]+)\*/g, '<i>$1</i>');

// ⛔ THE OBVIOUS DETECTORS BOTH FAIL HERE, and both were tried before this one.
// The cross-pairing emits
//   `<span class="sic"></i>fratibus<i></span>`
// (1) A COUNT of <i> against </i> balances — one of each.
// (2) A DEPTH WALK over <i>/</i> alone also passes — they still alternate
//     open, close, open, close across the line.
// What is actually broken is that the italic run CROSSES the <span> boundary: the
// `</i>` closes an italic opened outside the span, and the `<i>` reopens one that
// closes outside it. So the only check that sees it is a stack over BOTH tags,
// which is what this is. Scoped to one rendered string, so the label can quote the
// source line rather than just naming the page.
const INLINE_TAG = /<(\/?)(i|span|a|em|strong|b)\b[^>]*>/g;
function assertWellNested(html, src) {
  const stack = [];
  for (const m of html.matchAll(INLINE_TAG)) {
    if (!m[1]) { stack.push(m[2]); continue; }
    const top = stack.pop();
    if (top !== m[2]) {
      console.error(`crossed inline tags: </${m[2]}> closes while <${top || 'nothing'}> is open\n`
        + `  in: ${String(src).slice(0, 200)}\n`
        + `  a marker's italic run has cross-paired with its lemma's asterisks — `
        + `italicise marker CONTENT at emission (ital()), never in the global pass`);
      process.exit(1);
    }
  }
  if (stack.length) {
    console.error(`unclosed inline tag <${stack[stack.length - 1]}> in: ${String(src).slice(0, 200)}`);
    process.exit(1);
  }
  return html;
}

// Band letters (CLAUDE.md "Band letters in PG"). Migne's marginal A/B/C/D. PG
// citation addresses stay COLUMN-level by ruling, so a band is not a link and is
// not displayed — but the id is emitted anyway, on an empty span, so `#c1425c`
// already resolves and switching PG to band-level addressing later is a rebuild
// rather than a re-read of the plates.
// Qualification has to happen BEFORE the paragraph split, because the running
// column crosses paragraph boundaries: `[b: C]` -> `[bid:1425c]`.
function qualifyBands(text) {
  let col = null;
  return text.replace(/\[(\d{4})\]|\[b: *([A-D])\]\s*/g, (m, c, band) => {
    if (c) { col = c; return m; }
    if (!col) throw new Error(`[b: ${band}] before any column anchor — a band cannot be addressed`);
    return `[bid:${colId(col)}${band.toLowerCase()}]`;
  });
}

// A column printed twice in one page (a shared column: the Greek of one oration ends in it, a Latin-only oration begins in it)
// carries its id only at the first occurrence: ids must be unique, and `#c3288` lands on the column's head.
const seenIds = new Set();
// ONLY on a page with Latin-only runs (`dedupeIds`, set below): the shipped PG pages (Moschus, Procopius) already carry a repeated band id
// (e.g. id="c2825a" twice) and the spec requires them to rebuild byte-identical, so their ids are left exactly as they were.
let dedupeIds = false;
const idOnce = id => { if (!dedupeIds) return true; if (seenIds.has(id)) return false; seenIds.add(id); return true; };

// PLATE FIGURES (data/plate-figures/<name>.tsv; data/briefs/PG-FIGURES.md; the PL twin is build-work-page.mjs's figureHtml). A line
// `[fig: fNN | caption]` (behind its ⟦q…⟧ stamps) is a figure block in the Greek AND the English column. The picture is the plate's own
// lines, traced: <id>.svg as an <img>; a `table` figure also has <id>.html, inlined as a real table with the trace one click away.
// The caption (every letter, numeral and word printed in the figure) sits in a <p class="figcap"> so the sentence-highlight script
// pairs it across the columns. A work with no [fig:] line takes none of these paths: its page is byte-for-byte what it was.
const figName = figNameFor(key);
const figSrcDir = path.join(FIG_DIR, figName ?? key);
const usedFigs = new Set();
function figureHtml(m, anchorIds) {
  const [, stamps, id, cap] = m;
  const svg = path.join(figSrcDir, `${id}.svg`), tbl = path.join(figSrcDir, `${id}.html`);
  const hasSvg = fs.existsSync(svg), hasTbl = fs.existsSync(tbl);
  if (!hasSvg && !hasTbl) {
    console.error(`figure ${id}: neither data/plate-figures/${figName ?? key}/${id}.svg nor ${id}.html exists (is there a data/plate-figures/${figName ?? key}.tsv? — python3 scripts/trace-figure.py <name> ${id} --scan <pdf>)`);
    process.exit(1);
  }
  if (hasSvg) usedFigs.add(id);
  const n = id.replace(/^f0*/, '') || '0';
  const body = hasTbl
    ? fs.readFileSync(tbl, 'utf8').trim() + (hasSvg ? ` <a class="plate-link" href="fig/${id}.svg" title="The plate's own lines, traced">plate</a>` : '')
    : `<img src="fig/${id}.svg" alt="Figure ${n}" loading="lazy">`;
  const capHtml = inlineHtml(`${stamps}${cap.trim()}`, anchorIds);
  return `<figure class="plate-fig" style="overflow-x:auto"${anchorIds ? ` id="fig-${id}"` : ''}>${body}<figcaption><p class="figcap">${capHtml}</p></figcaption></figure>`;
}

function inlineHtml(p, anchorIds) {
    // work.verse (hy-to-site.py): a sentence's printed lines stay lines — a newline inside a paragraph becomes <br>, everywhere else it is a space
    const inline = assertWellNested(esc(p.replace(/\n/g, work.verse ? '\u0001' : ' ')).replace(/\u0001/g, '<br>')
      // Phase B sentence boundaries (empty spans; see qualifyMarkers): data-p = paragraph, data-s = source sentences
      .replace(/⟦q([0-9.]+[a-z]?)\|([0-9+]+)⟧ ?/g, (_, pid, ids) => `<span class="sm" data-p="${pid}" data-s="${ids.split('+').join(',')}"></span>`)
      .replace(/\[(\d{4})\]\s*/g, (_, c) =>
        `<a class="anchor" href="#${colId(c)}"${anchorIds && idOnce(colId(c)) ? ` id="${colId(c)}"` : ''}>${colDisp(c)}</a>`)
      // Inline markers. These MUST be transformed here or they reach the reader as
      // raw bracket text: this builder shipped the PG pilot without them, and 47
      // markers across the four PG works (17 [ed:], 17 [lat:], 13 [var:]) rendered
      // literally on migne.app until 2026-08-01. Kept byte-identical in behaviour to
      // build-work-page.mjs so the two builders cannot drift on the same pattern.
      // [n: …] / [nt: …] — Migne's own note apparatus. These were absent from this
      // builder because every earlier PG work came from Calfa, whose transcriptions
      // carry NO note layer (index-work-pg.mjs says so in as many words). The first
      // PG work sourced from our OWN OCR of the plate carries the apparatus, because
      // we transcribe Migne's footnotes — and both markers rendered as raw bracket
      // text until 2026-08-04. Behaviour kept identical to build-work-page.mjs.
      .replace(/\[nt: ([^\]]*)\]/g, (_, nt) =>
        `<span class="${noteCls(nt, 'prose')}">${ital(nt)}</span>`)
      .replace(/\[n: ([^\]]*)\]/g, (_, n) =>
        `<span class="${noteCls(n)}">${ital(n)}</span>`)
      .replace(/\[sic: ([^\]]*)\]/g, (_, s) =>
        `<span class="sic" title="Printed thus in the source text — see the notes on this work">${ital(s)}</span>`)
      .replace(/\[ed: ([^\]]*)\]/g, (_, e) =>
        `<span class="ednote">[${ital(e)}]</span>`)
      .replace(/\[var: ([^\]]*)\]/g, (_, v) =>
        `<span class="varnote" title="The source text diverges from the received text here">[${ital(v)}]</span>`)
      // pattern-18 [cj: …]: a REAL printed word whose faithful English asserts what the
      // author did not; our conjecture stands beside it, additively. Kept identical to
      // build-work-page.mjs — the two builders must not drift on the same marker, which
      // is the mistake that put 47 raw markers on live PG pages in 2026-08-01.
      .replace(/\[cj: ([^\]]*)\]/g, (_, c) =>
        `<span class="cjnote" title="Migne's word stands in the text; the reading beside it is our conjecture">[${ital(c)}]</span>`)
      // pattern-16 [lat: …], PG only: the parallel Latin column asserts a different
      // fact than the Greek. English follows the Greek; this records what Migne's
      // Latin says instead.
      .replace(/\[lat: ([^\]]*)\]/g, (_, l) =>
        `<span class="latnote" title="Migne's parallel Latin column diverges from his Greek text">[${ital(l)}]</span>`)
      // Band letters, pre-qualified by qualifyBands(). Empty by design: the band
      // carries an addressable id but is not shown, because PG URLs are
      // column-level and a lone marginal letter on the one work that has the data
      // would read as a defect rather than as Migne's apparatus.
      .replace(/\[bid:([a-z0-9]+)\]/g, (_, id) =>
        anchorIds ? (idOnce(id) ? `<span class="band" id="${id}"></span>` : '<span class="band"></span>') : '')
      .replace(/\*([^*]+)\*/g, '<i>$1</i>')
      .replace(/[֐-׿]+(?:\s+[֐-׿]+)*/g, m => `<span class="hebrew" dir="rtl" lang="he">${m}</span>`), p);
    return inline;
}

function paras(text, { anchorIds }) {
  return text.split(/\n\n+/).map(p => {
    if (p.includes('[fig: ')) {
      // a block that mixes figure lines with text lines: each figure line is its own element
      const out = []; let cur = [];
      const flush = () => { if (cur.length) { out.push(`<p>${inlineHtml(cur.join(' '), anchorIds)}</p>`); cur = []; } };
      for (const l of p.split('\n')) { const fm = l.match(FIG_LINE); if (fm) { flush(); out.push(figureHtml(fm, anchorIds)); } else cur.push(l); }
      flush();
      return out.join('\n');
    }
    return `<p>${inlineHtml(p, anchorIds)}</p>`;
  }).join('\n');
}

// Qualify bands before the text is split into sentence rows or paragraphs — the
// running column that resolves `[b: C]` into an id crosses both boundaries.
// A work with Latin-only chunks is cut into maximal RUNS of one `language`; each run goes through exactly the pipeline an
// all-Greek work always had (joined -> qualifyBands -> sentenceRows -> row/word/anchor checks), and the runs are rendered
// one after another in column order. An all-Greek work is one run, so its page is byte-identical to what it always was.
const runs = [];
for (const c of manifest.chunks) {
  const lang = c.language ?? 'grc';
  if (runs.length && runs[runs.length - 1].lang === lang) runs[runs.length - 1].chunks.push(c); else runs.push({ lang, chunks: [c] });
}
const hasLatinOnly = runs.some(r => r.lang === 'la');
dedupeIds = hasLatinOnly;
// Phase C: click-a-word reads the GREEK lookup layer (site/lexg/, scripts/build-lookup-grc.py)
const hasWords = fs.existsSync(path.join(ROOT, 'site/lexg/manifest.json'));
const words = s => s.replace(anchorRe, '').split(/\s+/).filter(Boolean).length;
let passages = '', nBlocks = 0;
for (const run of runs) {
  run.grcText = qualifyBands(joined(grcDir, true, run.chunks));
  run.engText = qualifyBands(joined(engDir, true, run.chunks));
  const term = run.lang === 'la' ? LAT_TERM : GRC_TERM;
  const grcBlocks = sentenceRows(run.grcText, term);
  const engBlocks = sentenceRows(run.engText, ENG_TERM);
  if (grcBlocks.length !== engBlocks.length || grcBlocks.some((b, i) => b.col !== engBlocks[i].col)) {
    console.error('row mismatch — run verify-english-pg.mjs first');
    process.exit(1);
  }
  // no words lost or duplicated by the row cuts
  for (const [blocks, full, name] of [[grcBlocks, run.grcText, run.lang === 'la' ? 'lat' : 'grc'], [engBlocks, run.engText, 'eng']]) {
    const rowWords = blocks.reduce((a, b) => a + words(b.text), 0);
    if (rowWords !== words(full)) { console.error(`${name}: row cut lost/duplicated words (${rowWords} vs ${words(full)})`); process.exit(1); }
    for (const b of blocks) {
      const inRow = [...b.text.matchAll(anchorRe)].map(m => m[1]);
      if (inRow.length !== 1 || inRow[0] !== b.col) { console.error(`${name}: row ${b.col} carries anchors [${inRow}]`); process.exit(1); }
    }
  }
  const cls = run.lang === 'la' ? 'latin' : 'greek';
  passages += (passages ? '\n' : '') + grcBlocks.map((gb, i) => `
<div class="col-rules passage colpair">
  <div>
    <div class="coltext ${cls}" lang="${run.lang}">
${paras(gb.text, { anchorIds: true })}
    </div>
  </div>
  <div>
    <div class="coltext english" lang="en">
${paras(engBlocks[i].text, { anchorIds: false })}
    </div>
  </div>
</div>`).join('\n');
  nBlocks += grcBlocks.length;
}
const grcText = runs.map(r => r.grcText).join('\n\n');
const engText = runs.map(r => r.engText).join('\n\n');
const hasSentences = engText.includes('⟦q');

const vol = manifest.volume;
const slug = work.slug ?? work.titleEn.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const colFirst = colDisp(manifest.colFirst), colLast = colDisp(manifest.colLast);

// Author byline + popover card (PL builder pattern). Bio looked up by the
// registry's `author` string; a missing bio falls back to plain text —
// acceptable at stage time, not for deploy (runbook step 5). A card is
// warranted by a bio OR an attributionFlag — the flag must reach the reader
// (a byline naming the wrong author is its own defect, CLAUDE.md rule 8).
const bio = bios[work.author];
const datesDisp = bio?.dates ? ` <span style="font-style:normal">(${esc(bio.dates)})</span>` : '';
let authorNode = esc(work.author), authorCard = '';
// work.toc (Pandect, 2026-12-27): a closed list of the numbered pieces ("12. ON USURY"), each to the column it begins in; read from the English
const small = t => { const x = t.toLowerCase(); return x.charAt(0).toUpperCase() + x.slice(1).replace(/\b(god|lord|christ|holy scripture|scripture)\b/g, w => w.replace(/(^|\s)\S/g, q => q.toUpperCase())); };
const tocHtml = !work.toc ? '' : (() => {
  const dir = path.join(ROOT, 'src/english', key); let col = ''; const li = [];
  for (const f of fs.readdirSync(dir).filter(f => /^\d+\.md$/.test(f)).sort()) for (const l of fs.readFileSync(path.join(dir, f), 'utf8').split(/^---$/m).slice(2).join('---').split('\n')) {
    const first = l.replace(/⟦[^⟧]*⟧/g, '').trim(); const own = first.match(/^\[(\d+)\]/);
    const h = first.replace(/\[[^\]]*\]/g, '').replace(/\s+/g, ' ').trim().match(/^(\d+)\. ([A-Z][^a-z]*)$/) || (work.tocExtra ?? []).map(([re, t]) => new RegExp(re).test(first.replace(/\[[^\]]*\]/g, '').trim()) ? [0, '', t] : null).find(Boolean);
    if (h) li.push([h[1], h[1] ? small(h[2]) : h[2], own ? own[1] : col]);
    const cs = [...l.matchAll(/\[(\d{4})\]/g)]; if (cs.length) col = cs[cs.length - 1][1];
  }
  return `<details class="work-toc"><summary>${esc(work.toc)}</summary><ol>${li.map(([n, t, c]) => `<li><a href="#c${c}">${n ? `<span>${n}</span> ` : ''}${esc(t)}</a></li>`).join('')}</ol></details>
<style>.work-toc{max-width:72rem;margin:.9rem auto 1.6rem;padding:0 2rem}.work-toc summary{cursor:pointer;font-size:1.05rem;color:var(--vert-texte,#1E3B2C)}.work-toc ol{list-style:none;padding:0;margin:1rem 0 0;columns:17rem;column-gap:2rem;font-size:.98rem;line-height:1.35}.work-toc li{break-inside:avoid;padding:.12rem 0}.work-toc a{text-decoration:none;color:inherit}.work-toc a:hover{text-decoration:underline}.work-toc li span{display:inline-block;min-width:2.1em;color:var(--dorure,#C3A343)}</style>`;
})();
if (bio?.bio || bio?.attributionFlag) {
  const dispName = bio.displayName ?? work.author;
  const latinLine = bio.latin && bio.latin !== dispName ? `\n  <p class="latin-name" lang="la">${esc(bio.latin)}</p>` : '';
  const datesLine = bio.dates ? `\n  <p class="dates">${esc(bio.dates)}</p>` : '';
  const bioLine = bio.bio ? `\n  <p class="bio">${esc(bio.bio)}</p>` : '';
  const flagLine = bio.attributionFlag ? `\n  <p class="attrib-flag">${esc(bio.attributionFlag)}</p>` : '';
  authorCard = `<div id="author-0" popover class="author-card">
  <h3>${esc(dispName)}</h3>${latinLine}${datesLine}${bioLine}${flagLine}
</div>`;
  authorNode = `<button type="button" class="author-pop" popovertarget="author-0">${esc(dispName)}</button>`;
}
else if (work.author === 'Auctor incertus' && bio?.displayName) authorNode = esc(bio.displayName); // anonymous work: plain byline, no popover (PL precedent; only the Vita uses this key in PG)

// Badge per CLAUDE.md rule 8, same test as build-landing's PG_FIRSTS: the
// strong claim only on an explicit verified none; everything else fails safe.
const badge = isFirstEnglishPG(work) ? 'First English translation' : 'New English translation';

// "On this text": curated prose from data/work-about.json under `pg:<workKey>`
// (curated prose lives in data, never only in generated HTML); generic fallback.
// ⛔ The default below asserts the text 'rests on the Calfa-GREgORI optical
// transcription'. That is FALSE for any volume outside Calfa's 33, and it shipped
// live on Antiochus (PG 89) on 2026-08-04 before being caught. Ratified ladder
// amendment 4b makes text-provenance disclosure a shipping requirement, so a work
// whose registry says the Greek is ours MUST carry a curated about entry and may
// not fall through to this default.
if (!workAbout[`pg:${key}`] && work.greekSource && work.greekSource !== 'calfa') {
  console.error(`REFUSING TO BUILD ${key}: greekSource is "${work.greekSource}", not calfa, `
    + `but there is no data/work-about.json entry for pg:${key}. The default about-text `
    + `would falsely claim a Calfa transcription. See pg-paired-pilot.md 4b.`);
  process.exit(1);
}
const aboutHtml = workAbout[`pg:${key}`] ?? `The Greek is Migne's printing of <i>${esc(work.title)}</i> (PG ${vol}, coll. ${colFirst}–${colLast}), by ${esc(work.author)}; our text rests on the Calfa–GRE<i>g</i>ORI optical transcription of the volume, read at translation time against Migne's parallel Latin column and the scan of the plates, with every restoration logged. The translation renders what Migne prints. Each gilt column number is an address: <b>migne.app/pg/${vol}/${colId(manifest.colFirst).slice(1)}</b> resolves to the first.`;

// /method promises the cruces are published WITH the work; this is the link
// that makes that literally true. Emitted only where the file actually exists,
// so the page can never advertise an apparatus that is not there.
const crucesDir = path.join(ROOT, 'src/english', key);
// Match build-cruces.mjs's publish test exactly — ANY cruces*.md, not just a
// merged cruces.md. Two works (11058, 11553) carry only per-batch files, and a
// narrower test here published their apparatus while linking nothing to it.
const hasCruces = fs.existsSync(crucesDir) &&
  fs.readdirSync(crucesDir).some(f => /^cruces.*\.md$/.test(f));
const crucesLink = hasCruces
  ? `    <p class="cruces-link"><a href="/cruces/pg/${vol}/${slug}/">Cruces for this work &mdash; where the plate is defective or the reading uncertain &rarr;</a></p>`
  : '';

const canonical = `https://migne.app/pg/${vol}/${slug}/`;
const sourceEdition = `Migne, Patrologia Graeca, vol. ${vol}, coll. ${colFirst}–${colLast}`;
const jsonLd = workJsonLd({
  canonical, title: work.title, author: work.author, sourceEdition, sourceLang: 'grc',
  isPartOf: 'https://migne.app/graeca/',
});

const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="migne-pg-key" content="${esc(String(work.key))}">
<title>${work.author === 'Auctor incertus' ? esc(work.title) : esc(work.author) + ', ' + esc(work.title)} — PG ${vol}, ${colFirst}–${colLast} · Migne</title>
${canonicalTag(canonical)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=GFS+Didot&family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=Frank+Ruhl+Libre:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
${jsonLdScript(jsonLd)}
<script defer src="/_vercel/insights/script.js"></script><script defer src="https://wrootpress.com/shelves.js"></script>
</head>
<body>

<header class="bar">
  <a class="wordmark" href="/">MIGNE<span class="tld">.APP</span></a>
${nav('graeca')}
</header>

<div class="work-head">
  <div class="vol-badge" aria-hidden="true">
    <span class="series-abbr">P·G</span>
    <span class="label">${esc((work.spineTitle ?? work.titleEn).toUpperCase())}</span>
    <span class="num">${vol}</span>
  </div>
  <div class="work-id">
    <p class="crumbs"><a href="/#shelf-pg-sec">Patrologia Græca</a> · <span>Vol. ${vol}</span> · ${authorNode}</p>
    <h1>${esc(work.title.toUpperCase())}</h1>
    <p class="byline">${authorNode}${datesDisp} · ${esc(work.titleEn)}</p>
    <p class="meta">PG ${vol}, coll. ${colFirst}–${colLast} &nbsp;·&nbsp; ${hasLatinOnly ? 'Greek from the Migne printing; Orations I, III and VI survive in Migne only in Latin, which faces the English there' : 'Greek from the Migne printing'} &nbsp;·&nbsp; <span class="first">${badge}</span> &nbsp;·&nbsp; column numbers follow the original plates; Greek and Latin swap sides page by page, so the Greek runs in the columns marked</p>
  </div>
</div>
${authorCard}

${tocHtml}<main class="columns">
${passages}
</main>

<section class="apparatus">
  <div class="apparatus-inner">
    <h2>On this text</h2>
    <p>${aboutHtml}</p>
${crucesLink}
  </div>
</section>

<footer class="colophon">
  <p class="motto">Du bon, à bon marché — carried to its limit: <span class="free">the good, free.</span></p>
  <p class="fine">A WROOT PRESS WORK · THE TEXTS ARE THE CHURCH'S · THE SITE IS YOURS</p>
  <p class="fine rights">The Latin and Greek are public domain. The English translations, notes, and structured text are &copy; 2026 Wilson Pruitt, licensed <a href="/rights/">CC BY&#8209;NC&nbsp;4.0</a> &mdash; free to share and build on, not to sell. <a href="/rights/">Commercial use, ask.</a>${hasWords ? ' Word lookup draws on <a href="/rights/#lookup">Morpheus and Liddell&ndash;Scott&ndash;Jones</a>; see there for their terms.' : ''}</p>
</footer>

<script>\n${fs.readFileSync(path.join(ROOT, 'scripts/lib/share-link.js'), 'utf8')}</script>\n${hasSentences ? `<script>\n${fs.readFileSync(path.join(ROOT, 'scripts/lib/sentence-highlight.js'), 'utf8')}</script>\n` : ''}${hasWords ? `<script>window.__WORDS=${JSON.stringify({ lang: 'grc', base: '/lexg' })};\n${fs.readFileSync(path.join(ROOT, 'scripts/lib/word-lookup.js'), 'utf8')}</script>\n` : ''}
<script>
/* nearest-anchor fallback: a deep link to a column mark this page doesn't
   carry lands on the nearest preceding one instead of the page top */
document.addEventListener('DOMContentLoaded', function () {
  var m = location.hash.match(/^#c(\\d{1,4})([a-d])?$/);
  if (!m || document.getElementById(location.hash.slice(1))) return;
  for (var col = parseInt(m[1], 10); col >= ${parseInt(manifest.colFirst, 10)}; col--) {
    var tries = ['', 'd', 'c', 'b', 'a'];
    for (var i = 0; i < tries.length; i++) {
      var el = document.getElementById('c' + col + tries[i]);
      if (el) { el.scrollIntoView(); return; }
    }
  }
});
</script>

</body>
</html>
`;

const outDir = path.join(ROOT, 'site/pg', String(vol), slug);
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'index.html'), html);
// plate figures: copy exactly the traces this page uses beside it (site/pg/<vol>/<slug>/fig/); a page with none touches nothing
if (usedFigs.size) {
  const figOut = path.join(outDir, 'fig');
  fs.rmSync(figOut, { recursive: true, force: true });
  fs.mkdirSync(figOut, { recursive: true });
  for (const id of [...usedFigs].sort()) fs.copyFileSync(path.join(figSrcDir, `${id}.svg`), path.join(figOut, `${id}.svg`));
}

writeWorkSiblings({
  outParentDir: path.join(ROOT, 'site/pg', String(vol)),
  slug, canonical, title: work.title, author: work.author, sourceEdition, sourceLang: 'grc',
  sourceText: grcText,
  englishText: engText,
  extra: { key, volume: vol },
});

// append PG-specific styles to site/styles.css once
const cssPath = path.join(ROOT, 'site/styles.css');
let css = fs.readFileSync(cssPath, 'utf8');
// strip any previous PG block, then append the current one (idempotent rebuild).
// ⛔ The strip must end at the block's OWN last rule (both copies end on `.columns .colpair:first-child`).
// It used to run to the next `/* ----------` header or END OF FILE, and the PL builder appends rules after
// its copy of this block under other comment forms (the Phase C word-lookup dock, the PL verse mode), so a
// PG build run after a PL build silently deleted them site-wide. Caught 2026-12-02 in a git diff of
// site/styles.css after a mixed PL+PG build-site run, before it was deployed.
const PG_BLOCK = `
/* ---------- PG work page ---------- */
/* Greek body in GFS Didot — the face Migne's Greek type descends from.
   Rows cut at sentence ends near each column anchor; anchors inline,
   hanging into the outer margins per the base .anchor rules.
   Emitted from BOTH builders, byte-identical: a PL rebuild fully rewrites
   site/styles.css and would otherwise drop the rules a live PG page depends
   on, while the PG builder strips+re-adds this block by the header line above,
   so there is never a duplicate. Keep the two copies in sync or every rebuild
   flips the file back and forth. */
.coltext.greek { font-family: var(--didot); font-size: .9rem; line-height: 1.6; }
.col-rules:has(.coltext.greek) { grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr); } /* Greek runs wider than Latin: its own split */
.col-rules:has(.coltext.greek)::before { left: calc((100% - 3rem) / 2.2 + 1.5rem); }
@media (max-width: 760px) { .col-rules:has(.coltext.greek) { grid-template-columns: minmax(0, 1fr); } }
/* a long word in a title (TESTAMENTUM) must not run off a phone */
.work-id { min-width: 0; }
@media (max-width: 600px) { .work-id h1 { font-size: clamp(1.35rem, 7vw, 2.6rem); letter-spacing: .02em; overflow-wrap: anywhere; } }
.colpair { border-top: 0; padding-top: .4rem; }
.columns .colpair:first-child { border-top: 2px solid var(--encre); padding-top: 1.4rem; }
`;
// Replace the block IN PLACE when present (so a rebuild never moves or grows the file); append it otherwise.
const PG_RE = /\n\/\* ---------- PG work page ---------- \*\/[\s\S]*?\.columns \.colpair:first-child \{[^}]*\}\n?/;
css = PG_RE.test(css) ? css.replace(PG_RE, PG_BLOCK) : css + PG_BLOCK;
// the figure rules live in build-work-page.mjs's stylesheet (a PL build rewrites the whole file); a page with figures ensures they are there
if (html.includes('class="plate-fig"') && !css.includes('.plate-fig {')) css += PLATE_FIG_CSS;
fs.writeFileSync(cssPath, css);

console.log(`built site/pg/${vol}/${slug}/index.html (${nBlocks} column blocks)`);
