#!/usr/bin/env node
// Render a translated work as a static parallel Latin|English page in the
// approved migne.app design (sketch/, commit 0c149a4).
// Usage: node scripts/build-work-page.mjs <textIdno> [--latin-dir <dir>] [--english-dir <dir>] [--site-dir <dir>]
//   (scratch tests only: read the chunks from, and write the page + siblings + styles.css under, other dirs)
// Emits site/pl/<vol>/<slug>/index.html (+ site/styles.css copied from sketch).
//
// Sections = `## ` blocks; Latin and English chunks carry identical section
// structure (verify-english.mjs enforces), so sections pair by index.
// Column anchors [0473A] become gilt margin links; ids follow the citation
// scheme (migne.app/pl/139/473a → id "c473a").

import fs from 'node:fs';
import path from 'node:path';
import { nav } from './lib/chrome.mjs';
import { isFirstEnglishPL, loadPlStatusByIdno, badgeHtml } from './lib/first-english.mjs';
import { canonicalTag, jsonLdScript, workJsonLd, writeWorkSiblings } from './lib/reading-layer.mjs';
import { stripMarkers } from './lib/sentence-markers.mjs';
import { plVerse } from './lib/pl-verse.mjs';

const idno = process.argv[2];
if (!idno) { console.error('usage: node scripts/build-work-page.mjs <textIdno>'); process.exit(1); }
const ROOT = path.join(import.meta.dirname, '..');
const argVal = flag => { const i = process.argv.indexOf(flag); return i > 0 ? process.argv[i + 1] : null; };
const latDir = argVal('--latin-dir') ? path.resolve(argVal('--latin-dir')) : path.join(ROOT, 'src/latin', String(idno));
const engDir = argVal('--english-dir') ? path.resolve(argVal('--english-dir')) : path.join(ROOT, 'src/english', String(idno));
const SITE = argVal('--site-dir') ? path.resolve(argVal('--site-dir')) : path.join(ROOT, 'site');
const manifest = JSON.parse(fs.readFileSync(path.join(latDir, 'manifest.json'), 'utf8'));

// PL verse mode (data/pl-verse.json; translation-style.md LV6, LV10, LV11). Off for every work not
// listed, and then this builder's output is unchanged. On: a line break inside a block is a printed
// verse line and renders as <br>; the lines the TEI indents (recorded by the chunker in the
// manifest as `verseIndent`, body-line indexes of the Latin chunk) are keyed by their ⟦p⟧ id, and
// the English line with the same id takes the same indent. The English never carries the indent.
const VERSE = plVerse(idno);
const verseIndentIds = new Set();
if (VERSE) for (const c of manifest.chunks) {
  if (!c.verseIndent?.length) continue;
  const lines = fs.readFileSync(path.join(latDir, `${String(c.chunk).padStart(4, '0')}.md`), 'utf8').split('\n---\n').slice(1).join('\n---\n').split('\n');
  for (const i of c.verseIndent) {
    const m = (lines[i] ?? '').match(/^⟦p(\d+[a-z]?)⟧/);
    if (!m) { console.error(`verse indent: chunk ${c.chunk} line ${i} has no ⟦p⟧ id ("${(lines[i] ?? '').slice(0, 50)}") — re-chunk and re-stamp`); process.exit(1); }
    verseIndentIds.add(`${c.chunk}.${m[1]}`);
  }
}
// LS11 (A7, 11514): a second indent level (`verseIndent2`, from a TEI `rend="indent2"`) and the plate's marginal
// numerals (`verseNum`, { bodyLineIndex: "n" }, verse works with `lineNumbers` only). Keyed by ⟦p⟧ id like the indent.
// The numeral is printed once, on the LATIN row (ruling C3); the English row beside it carries none. A work whose
// manifest has neither key takes none of these paths.
const verseIndent2Ids = new Set(), verseNumById = new Map();
if (VERSE) for (const c of manifest.chunks) {
  if (!c.verseIndent2?.length && !(c.verseNum && Object.keys(c.verseNum).length)) continue;
  const lines = fs.readFileSync(path.join(latDir, `${String(c.chunk).padStart(4, '0')}.md`), 'utf8').split('\n---\n').slice(1).join('\n---\n').split('\n');
  const pidAt = i => {
    const m = (lines[i] ?? '').match(/^⟦p(\d+[a-z]?)⟧/);
    if (!m) { console.error(`verse indent/numeral: chunk ${c.chunk} line ${i} has no ⟦p⟧ id ("${(lines[i] ?? '').slice(0, 50)}") — re-chunk and re-stamp`); process.exit(1); }
    return `${c.chunk}.${m[1]}`;
  };
  for (const i of c.verseIndent2 ?? []) verseIndent2Ids.add(pidAt(i));
  for (const [i, n] of Object.entries(c.verseNum ?? {})) verseNumById.set(pidAt(Number(i)), n);
}

// [cl: <prosa>:<key> | …] — CLICHTOVE'S commentary under each prosa (A7, 11514; ruling C1, LS9), recovered from the
// plate by inject-plate-notes.mjs at the end of the verse line it keys. Latin-only; the English carries a translated
// [nt: …] at the same position. The note text excludes the key, and the builder prints it: Latin `Vers. 58. —`,
// English `Verse 58. —` (a range `Verses 11-12. —`; `<prosa>:end`, the unkeyed close, has no label). To label the
// English twin the [nt:] at each [cl:] position is rewritten [ntcl: <key> | …] for rendering (HTML only; the chunk
// and the export are untouched). Positional exactly as verify-english.mjs pairs them, which has already proved the
// two sequences match.
const clKeyNum = k => (k.split(':')[1] === 'end' ? null : k.split(':')[1]);
const clLabel = (k, lang) => {
  const n = clKeyNum(k);
  if (!n) return '';
  return `<span class="cl-label">${lang === 'la' ? 'Vers.' : /-/.test(n) ? 'Verses' : 'Verse'} ${n}. \u2014</span> `;
};
const NOTE_SEQ = /\[(n|nt|cn|fn|vl|cl): ([^\]]*)\]/g;
const inNoteSeq = (k, t) => k === 'vl' ? /^(?:[0-9]+\*?|[a-z]|†)\+\s*\|/.test(t) : (k !== 'cn' || /^(?:\*{1,3}|[a-z])\s*\|/.test(t));
function labelClTwins(engRaw, latRaw) {
  if (!latRaw.includes('[cl: ')) return engRaw;
  const lat = [...latRaw.matchAll(NOTE_SEQ)].filter(m => inNoteSeq(m[1], m[2]));
  let i = 0;
  return engRaw.replace(/\[(n|nt|cn|fn|vl): ([^\]]*)\]/g, (m0, k, t) => {
    if (k === 'vl') return m0;
    const l = lat[i++];
    return l && l[1] === 'cl' && k === 'nt' ? `[ntcl: ${l[2].split(' | ')[0]} | ${t}]` : m0;
  });
}

// Phase 0/B ⟦pN⟧/⟦sN⟧ markers: kept (with the chunk number folded into the paragraph id,
// ⟦p1.4⟧ = chunk 1 paragraph 4) only for the parallel reading view, where inlineHtml turns
// them into empty .sm boundary spans for sentence highlighting. Every other use (the
// export, word counts) gets them stripped.
const body = (f, chunk, keep) => {
  let raw = fs.readFileSync(f, 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '');
  if (keep && f.startsWith(engDir + path.sep)) raw = labelClTwins(raw, fs.readFileSync(path.join(latDir, path.basename(f)), 'utf8'));
  return keep ? raw.replace(/⟦p(\d+[a-z]?)⟧/g, `⟦p${chunk}.$1⟧`) : stripMarkers(raw);
};
const joined = (dir, keep = false) => manifest.chunks
  .map(c => body(path.join(dir, `${String(c.chunk).padStart(4, '0')}.md`), c.chunk, keep))
  .join('\n\n');

// "(cont.)" is the chunker's marker and must pass through translation untouched,
// but 7383 shipped with an agent having helpfully rendered it "(continued)" — which
// slipped every scan keyed to the literal string. Both spellings are accepted here
// so a stray translation degrades to a cosmetic issue, never a mispaired head.
const CONT_HEAD = /\((?:cont\.|continued)\)$/;

// split a full text into sections at ## heads
//
// "(cont.)" heads are REJOINED, not rendered (2026-07-28). The chunker re-emits a
// section's head with a "(cont.)" suffix on every chunk that section spans, so the
// chunk files stay independently readable. Chunk boundaries are OUR division and
// are invisible on the assembled work page — leaving those heads in made the page
// print "CHAPTER ONE." and then "CHAPTER ONE. (cont.)" a few paragraphs later, an
// artifact Migne prints nowhere (293 such heads were live site-wide when this was
// found). Merging restores the section to one head with continuous text.
// Latin and English chunk at identical boundaries, so both sides merge in step and
// the parallel columns stay aligned.
// ⭐ `.slice(1)` below DISCARDS everything before the first `## ` head, and until 2026-09-06
// nothing ever stood there. Migne's book-title banner does — `Hebraice VAIEDABBER (וידבר), id
// est : ET LOCUTUS EST.` — restored by TEI patch as <head type="book-title"> and emitted by the
// chunker ABOVE the first head, which is where the plate sets it. Dropping it here would have
// carried the line all the way through patching, chunking, translation and verify and then
// silently binned it at the last step, with every check green. It is returned as `preamble`.
function sections(text) {
  const out = [];
  const parts = ('\n' + text).split(/\n## /);
  out.preamble = parts[0].trim();
  for (const part of parts.slice(1)) {
    const nl = part.indexOf('\n');
    const head = part.slice(0, nl).trim();
    const body = part.slice(nl).trim();
    const prev = out[out.length - 1];
    if (CONT_HEAD.test(head) && prev) { prev.text += '\n\n' + body; continue; }
    out.push({ head, text: body });
  }
  return out;
}

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const colParts = c => c.match(/^0*([0-9]+)([A-D]?)$/) ?? [c, c, ''];
const colId = c => { const [, n, b] = colParts(c); return 'c' + n + b.toLowerCase(); };
const colDisp = c => { const [, n, b] = colParts(c); return n + b; };

// Citation corrections (data/citation-corrections.json), keyed idno + column.
// Policy (Wilson, 2026-07-18): the TEXT keeps what Migne prints and refDisplay
// stays verbatim, while refKey resolves to the TRUE reference. Until 2026-07-28
// that resolution was written to data/index/ and read by nothing but a QA script,
// so a reader saw only Migne's wrong number and our correct one was unreachable.
// The printed form is still what appears on the page — the correction is attached
// to it, never substituted for it.
const corrections = (() => {
  const p = path.join(ROOT, 'data/citation-corrections.json');
  if (!fs.existsSync(p)) return new Map();
  const all = JSON.parse(fs.readFileSync(p, 'utf8')).corrections ?? [];
  const m = new Map(); // "column" -> [entry]
  for (const c of all) {
    if (String(c.idno) !== String(idno)) continue;
    const k = String(c.column).toLowerCase();
    if (!m.has(k)) m.set(k, []);
    m.get(k).push(c);
  }
  return m;
})();
// "Isa.11.1" -> "Isa 11:1"; "Eccl.7" -> "Eccl 7"
const prettyKey = k => {
  const [book, ch, v] = String(k).split('.');
  return v ? `${book} ${ch}:${v}` : `${book} ${ch}`;
};
const correctionFor = (noteContent, col) => {
  for (const c of corrections.get(String(col).toLowerCase()) ?? []) {
    // whole reference only: "I Cor. VI" must not match "I Cor. VII", nor "I Cor. I" match "II Cor. I" (11082, col. 592B)
    const i = noteContent.indexOf(c.refDisplay);
    if (i < 0) continue;
    const before = noteContent[i - 1] ?? '', after = noteContent[i + c.refDisplay.length] ?? '';
    if (/[A-Za-z0-9]/.test(before) || /[A-Za-z0-9]/.test(after)) continue;
    return c;
  }
  return null;
};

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

// Marker CONTENT is italicised HERE, at emission — never left to the global
// asterisk pass at the foot of inlineHtml(). That pass pairs asterisks
// left-to-right across the whole string, so an italic run INSIDE a marker that
// itself sits inside an italic lemma gets cross-paired with the LEMMA's
// asterisks: `*… to his brethren [sic: *fratibus*] [n: (Gen. IX)]*` emitted
// `<span class="sic"></i>fratibus<i></span>` — an unbalanced `</i>` that leaks
// into the rest of the paragraph. Live on 9006 prophetia-jeremiae until
// 2026-08-30, and the crux file is where that placement was copied from, so it
// would have propagated. ⚑ scan-raw-markers.mjs CANNOT see this class: nothing
// reaches the reader as literal bracket text and the markup only LOOKS
// well-formed — which is why the page is tag-balance checked before it is
// written (see assertWellNested below).
// Consuming a marker's own asterisks before the global pass runs leaves the
// lemma's pair adjacent, so it closes where it opened. Nesting <i> inside <i> is
// balanced and renders italic either way; the alternative — stripping the inner
// run — would silently drop the source's own emphasis.
const ital = s => String(s).replace(/\*([^*]+)\*/g, '<i>$1</i>');

// The cheap detector the bug above asks for. Counted on the FINAL html, per page,
// because that is the only place the cross-pairing shows up.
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

// `state` carries the current column while rendering ONE side of the parallel
// page. Latin and English are rendered in interleaved order (lat sec 0, eng sec 0,
// lat sec 1 …), so a single shared tracker would drift across the seam — each side
// gets its own, seeded from the work's first column.
function inlineHtml(s, { anchorIds, state }) {
  // Inside a [vl:]/[fn:]/[nt:] marker, a codex siglum with a star (A*, B*, B**: a later hand) is NOT an italic
  // marker. Left as `*` it pairs with the next real italic run (`[vl: 3 | A* *convertitur*.]`) and crosses the span.
  // Shown as the asterisk operator, as the vl label already shows its numerals' stars. Bare text is left alone.
  s = String(s).replace(/\[(?:vl|fn|nt): [^\]]*\]/g, mk => mk.replace(/(?<=\s|\|)([A-H])(\*{1,2})(?=[\s,.;:)])/g, (_, l, st) => l + st.replace(/\*/g, '\u2217')));
  return assertWellNested(esc(s)
    // Phase B boundaries: empty spans, so nothing nests badly. ⟦p1.4⟧ opens a paragraph,
    // ⟦s2+s3⟧ opens a sentence covering source sentences 2 and 3.
    .replace(/⟦p([0-9.]+[a-z]?)⟧ ?/g, '<span class="sm" data-p="$1"></span>')
    .replace(/⟦s([0-9+s]+)⟧ ?/g, (_, ids) => `<span class="sm" data-s="${ids.replace(/s/g, '').split('+').join(',')}"></span>`)
    // anchors and notes are matched in ONE alternation so they are replaced in
    // document order; two sequential .replace passes would finish every anchor
    // before the first note and leave the column tracker useless.
    .replace(/\[([0-9]{3,5}[A-D]?)\]\s*|\[nt: ([^\]]*)\]|\[n: ([^\]]*)\]/g, (m0, c, nt, n) => {
      if (c !== undefined) {
        if (state) state.col = colDisp(c).toLowerCase();
        return `<a class="anchor" href="#${colId(c)}"${anchorIds ? ` id="${colId(c)}"` : ''}>${colDisp(c)}</a>`;
      }
      // [nt: …] — a note that is editorial PROSE rather than a locator, translated
      // per Wilson's 2026-07-28 ruling. It is Migne's note either way, so it takes
      // the same .notecite treatment; it just never carries a citation correction,
      // because there is no reference in it to correct.
      if (nt !== undefined) return `<span class="${noteCls(nt, 'prose')}">${ital(nt)}</span>`;
      const fix = state ? correctionFor(n, state.col) : null;
      if (!fix) return `<span class="${noteCls(n)}">${ital(n)}</span>`;
      const why = fix.note ? ` — ${fix.note}` : '';
      return `<span class="${noteCls(n, 'corrected')}" title="${esc(`The source prints ${fix.refDisplay}; the reference is ${prettyKey(fix.refKey)}${why}`)}">${ital(n)}</span>`;
    })
    // [gr: …] — E19 (Eriugena E6, 9183), ENGLISH-ONLY, the mirror of Pattern 16 [lat:]: "Migne's Greek
    // ‹Greek words›, "gloss"" at the point where his Latin and his Greek part company. Migne's apparatus
    // in effect (it reports what HIS Greek column says), so it rides the .notecite family — which also keeps
    // click-a-word lookup off it, as it is off every note — with a visible label and the Greek words in the
    // Greek face (.gk, GFS Didot, the PG pages' face). The ‹ › guillemets are source syntax and are dropped;
    // no raw brackets reach the page.
    .replace(/\[gr: ([^\]]*)\]/g, (_, g) =>
      `<span class="${noteCls(g, 'prose grnote')}" title="Migne's Greek column, where it parts company with his Latin"><span class="gr-label">Greek</span> ${(/\u2039/.test(g) ? ital(g).replace(/\u2039([^\u203a]*)\u203a/g, '<span class="gk" lang="grc">$1</span>')
        // the stints wrote the Greek bare (no ‹ ›): set each run of Greek-script words in the Greek face
        : ital(g).replace(/[\u0370-\u03FF\u1F00-\u1FFF]+(?:[ ,.;\u00B7\u0387\u037E'\u2019-]+[\u0370-\u03FF\u1F00-\u1FFF]+)*/g, '<span class="gk" lang="grc">$&</span>'))}</span>`)
    // pattern-4 inline locators: strip the wrapper, render the content as printed
    // (the tag is an index handle, not display markup — translation-style.md rule 1)
    .replace(/\[f: ([^\]]*)\]/g, (_, f) => `<span class="fonscite">${ital(f)}</span>`)
    // pattern-11 dittography: the repeated run is REAL TEXT (Pattern 7 — we render
    // what the plate prints), so it renders normally and is only marked, never
    // hidden or deduplicated. The marker exists so the repetition reads as the source
    // text's and not as ours. Whether the doubling is Migne's compositor or the
    // transcription of him, our files cannot say; the marker no longer claims to.
    .replace(/\[d: ([^\]]*)\]/g, (_, d) =>
      `<span class="dittog" title="Repeated thus in the source text">${ital(d)}</span>`)
    // pattern-12 [sic: …]: type carried through as the source text prints it. Without it
    // italic Latin in the English is ambiguous — *precaria* (a technical term we
    // deliberately leave in Latin) and *bonorem* (broken type in the source) look identical,
    // so a reader cannot tell our editorial choice from a defect we inherited. This marks
    // the second kind only. The words render exactly as printed; only their PROVENANCE
    // is annotated, same principle as .dittog.
    .replace(/\[sic: ([^\]]*)\]/g, (_, s) =>
      `<span class="sic" title="Printed thus in the source text — see the notes on this work">${ital(s)}</span>`)
    // pattern-13 [ed: …]: the EDITION speaking in its own voice, not the author and
    // not Migne — used where the digitized source has lost text that the plate has,
    // so the page would otherwise show a hole that reads as our error. Unlike every
    // other marker this content is OURS, so it is set apart visually rather than
    // woven into the text: a reader must never mistake it for something Migne printed.
    .replace(/\[ed: ([^\]]*)\]/g, (_, e) =>
      `<span class="ednote">[${ital(e)}]</span>`)
    // pattern-14 [var: …]: the source text's scripture citation diverges from the received
    // text. Neither a defect in the type ([sic:]) nor a hole in our source ([ed:]) — the
    // reading is legible and complete, the quotation just does not agree with the Vulgate. Ours,
    // so it is set apart; but quieter than .ednote, because it annotates the text rather
    // than confessing a gap in it.
    .replace(/\[var: ([^\]]*)\]/g, (_, v) =>
      `<span class="varnote" title="The source text diverges from the received text here">[${ital(v)}]</span>`)
    // pattern-18 [cj: …]: Migne prints a REAL word, so Pattern 7 renders it and nothing
    // is marked — but the English then asserts something the author did not (*munde*,
    // "purely", where the sense is *mundo*, "to the world"). Ruled by Wilson 2026-08-15.
    // ADDITIVE: the printed word keeps its English, and our conjecture stands beside it.
    // Same family as .varnote by design — both are scholarly asides about a divergence,
    // and this one must never be mistaken for the edition confessing a hole ([ed:]) or
    // for broken type ([sic:]), because the type here is not broken at all.
    .replace(/\[cj: ([^\]]*)\]/g, (_, c) =>
      `<span class="cjnote" title="Migne's word stands in the text; the reading beside it is our conjecture">[${ital(c)}]</span>`)
    // [cn: n | …]: MIGNE'S OWN foot-of-page note, recovered from the plate and put back
    // beside the word he queried (CLAUDE.md, "Migne's conjecture notes"; Corpus Corporum's
    // TEI carries none of them). It is HIS apparatus, so it renders in the .notecite
    // family with his inline citations rather than among our markers — but a reader must
    // be able to tell a conjecture from a reference, hence the class of its own and the
    // number, which is what makes the note findable at the foot of the plate.
    // The printed reading stands in the text; the note never replaces it.
    // ⭐ The key may be an ASTERISK (Wilson, 2026-08-24): beside the numbered conjecture
    // sequence Migne prints a second foot-of-page layer keyed by *, editorial
    // cross-references rather than conjectures. Same provenance, same column, different
    // thing — so the hover text must not call it a conjecture, and the English column
    // carries a translated [nt: …] of it at the same point.
    // ⭐ And the key may be a LETTER (8950 Liber Genesis, 2026-09-05). Migne keys that book's
    // foot notes (a), restarting the sequence on every page, and they are sentences that say
    // something — `In Hebraeo est gahon, quod ventrem et pectus significat.` — so they belong
    // with the asterisk layer, not with the numbered conjectures. ⛔ This renderer knew only
    // the first two shapes, so the note SHIPPED AS A RAW BRACKET onto the built page and was
    // caught by preflight's raw-marker scan, which is exactly the check that exists for it:
    // teaching one script a new marker shape does not teach the others.
    .replace(/\[cn: ([0-9]+(?:-[0-9]+)?\*?|\*{1,3}|[a-z]) \| ([^\]]*)\]/g, (_, n, note) =>
      `<span class="${noteCls(note, 'conj')}" title="${esc(/^[0-9]/.test(n)
        ? `Migne's own note (${n}) at the foot of this page — a conjecture; his printed reading stands in the text`
        : `Migne's own note at the foot of this page, keyed to this word by ${n === '*' ? 'an asterisk' : n === '**' ? 'a double asterisk' : n === '***' ? 'a triple asterisk' : `the letter (${n})`} — his editorial cross-reference, not a conjecture`)}">${ital(note)}</span>`)
    // [vl: n | …] / [fn: a | …]: FLOSS'S apparatus in PL 122 (his 1853 edition, which Migne
    // reprints). Not Migne's voice, so NOT .conj: a class of its own and a visible label,
    // "Floss, var. lect." / "Floss, notae", so no reader takes it for Migne's (ruling 2026-09-16).
    .replace(/\[vl: ([0-9]+\*?)\+? \| ([^\]]*)\]/g, (_, n, note) =>
      `<span class="${noteCls(note, 'floss')}" title="${esc(`Floss's variant reading (${n.replace(/\*/g, '\u2217')}) at the foot of this page — the codex's reading; his printed text stands`)}"><span class="floss-label">Floss, var. lect.</span> ${ital(note)}</span>`)
    // [vl: a | …], letter or dagger key: the marginal readings of GLAREANUS's edition, which Migne sets at the foot (7748 De musica, 2026-12-23)
    .replace(/\[vl: ([a-z]|†)\+? \| ([^\]]*)\]/g, (_, n, note) =>
      `<span class="${noteCls(note, 'floss')}" title="${esc(`A note (${n}) from the margin of Glareanus's edition, set by Migne at the foot of this page; his printed text stands`)}"><span class="floss-label">Glareanus</span> ${ital(note)}</span>`)
    // [sg: sNN]: a musical sign Migne prints in the sentence, as a tracing of his type (data/plate-figures/<idno>/sNN.svg)
    .replace(/\[sg: (s\d{2,3})\]/g, (_, id) => signHtml(id))
    .replace(/\[fn: ([a-z]+|\*) \| ([^\]]*)\]/g, (_, n, note) =>
      `<span class="${noteCls(note, 'floss')}" title="${esc(`Floss's note (${n.replace(/\*/g, '\u2217')}) at the foot of this page — the editor's, not Migne's`)}"><span class="floss-label">Floss, notae</span> ${ital(note)}</span>`)
    // [fn: 28 | …]: a NUMBERED editor's note at the foot of the page (Victorine tier A, 2026-12-14: notes Migne reprints
    // from his source editions, Martène / d'Achery). Not Floss's, and not Migne's own Forte conjectures ([cn:]).
    .replace(/\[fn: ([0-9]+\*?) \| ([^\]]*)\]/g, (_, n, note) =>
      `<span class="${noteCls(note, 'floss')}" title="${esc(`Editor's note (${n.replace('*', '\u2217')}) at the foot of this page, reprinted from the source edition, not Migne's own`)}"><span class="floss-label">(${n.replace('*', '\u2217')}) Ed. note</span> ${ital(note)}</span>`)
    // [cl: XVII:58 | …] (Latin) and its labelled English twin [ntcl: XVII:58 | …]: Clichtove's commentary (A7). A
    // block under the verse line it keys; see clLabel above. Not Migne's voice: the hover says whose.
    .replace(/\[(cl|ntcl): ([IVXL]+:[0-9a-z-]+) \| ([^\]]*)\]/g, (_, k, key, note) =>
      `<span class="notecite prose clnote" title="${esc(`Clichtove's commentary (Elucidatorium, Basel 1517), printed by Migne under the prosa${clKeyNum(key) ? `, keyed to verse ${clKeyNum(key)}` : ''}`)}">${clLabel(key, k === 'cl' ? 'la' : 'en')}${ital(note)}</span>`)
    // LV10: the reprinted edition's bold page numerals (verse-mode works with boldNumerals only)
    .replace(/\*\*([0-9]+)\*\*/g, (m, n) => VERSE?.boldNumerals ? `<b class="edpage">${n}</b>` : m)
    .replace(/\*([^*]+)\*/g, '<i>$1</i>')
    // wrap runs of Hebrew (incl. maqaf/niqqud, U+0590–U+05FF) for correct RTL shaping
    .replace(/[֐-׿]+(?:\s+[֐-׿]+)*/g, m => `<span class="hebrew" dir="rtl" lang="he">${m}</span>`), s);
}

// PLATE FIGURES (data/plate-figures/<idno>/; scripts/inject-plate-figures.mjs; data/briefs/BOETHIUS-A8-BRIEF.md).
// A line `[fig: fNN | caption]` (optionally behind its ⟦pN⟧ ⟦sN⟧ stamps) is a figure block, in the Latin AND the English
// column. The picture is the plate's own lines, traced (never redrawn): <id>.svg, shown as an <img>; a `table` figure
// also has <id>.html, which is inlined as a real table with the trace one click away. The caption holds every letter,
// numeral and word printed in the figure, as text. It sits in a <p> so the sentence-highlight script (which walks
// `p, li`) pairs a figure's caption across the two columns like any other paragraph. A work with no [fig:] line
// takes none of these paths: its page is byte-for-byte what it was before figures existed.
const FIG_LINE = /^((?:⟦[^⟧]*⟧ ?)*)\[fig: ([a-z0-9]+) \| ?([^\]]*)\]\s*$/;
const figSrcDir = path.join(ROOT, 'data/plate-figures', String(idno));
const usedFigs = new Set();
// signs: id → what the text calls it (caption_la of <idno>.signs.tsv), used as the tooltip and for screen readers
const signTsv = path.join(ROOT, 'data/plate-figures', `${idno}.signs.tsv`);
const SIGNS = new Map(!fs.existsSync(signTsv) ? [] : fs.readFileSync(signTsv, 'utf8').split('\n').filter(l => l.trim() && !l.startsWith('#')).slice(1)
  .map(l => l.split('\t')).map(c => [c[0].trim(), (c[6] || '').trim()]));
function signHtml(id) {
  if (!SIGNS.has(id) || !fs.existsSync(path.join(figSrcDir, `${id}.svg`))) {
    console.error(`sign ${id}: no row in ${idno}.signs.tsv or no trace (python3 scripts/trace-figure.py ${idno} ${id} --signs)`);
    process.exit(1);
  }
  usedFigs.add(id);
  const what = esc(`Musical sign: ${SIGNS.get(id)}`);
  return `<img class="plate-sign" src="fig/${id}.svg" alt="${what}" title="${what}">`;
}
function figureHtml(m, opts) {
  const [, stamps, id, cap] = m;
  const svg = path.join(figSrcDir, `${id}.svg`), twin = path.join(figSrcDir, `${id}.en.html`);
  // a table with Latin labels may have an English twin (<id>.en.html: same cells, labels translated), shown in the English column
  const tbl = opts.lang !== 'la' && fs.existsSync(twin) ? twin : path.join(figSrcDir, `${id}.html`);
  const hasSvg = fs.existsSync(svg), hasTbl = fs.existsSync(tbl);
  if (!hasSvg && !hasTbl) {
    console.error(`figure ${id}: neither data/plate-figures/${idno}/${id}.svg nor ${id}.html exists — run scripts/trace-figure.py ${idno} ${id}`);
    process.exit(1);
  }
  if (hasSvg) usedFigs.add(id);
  const n = id.replace(/^f0*/, '') || '0';
  const body = hasTbl
    ? fs.readFileSync(tbl, 'utf8').trim() + (hasSvg ? ` <a class="plate-link" href="fig/${id}.svg" title="The plate's own lines, traced">plate</a>` : '')
    : `<img src="fig/${id}.svg" alt="Figure ${n}" loading="lazy">`;
  const capHtml = inlineHtml(`${stamps}${cap.trim()}`, opts);
  return `<figure class="plate-fig"${opts.anchorIds ? ` id="fig-${id}"` : ''}>${body}<figcaption><p class="figcap">${capHtml}</p></figcaption></figure>`;
}

// a one-line block still renders as verse if its line carries a deeper indent or a numeral (never true for a work
// without verseIndent2/verseNum, so 7783/9185 keep their single-line blocks as before)
const verseLineMarked = l => { const pid = l.match(/^⟦p([0-9.]+[a-z]?)⟧/)?.[1]; return !!pid && (verseIndent2Ids.has(pid) || verseNumById.has(pid)); };
function blockHtml(text, opts) {
  const blocks = text.split(/\n\n+/);
  const html = [];
  for (const b of blocks) {
    const lines = b.split('\n');
    if (b.includes('[fig: ')) {
      // split a block that mixes figure lines with text lines; each figure line is its own element
      let cur = [];
      const flush = () => { if (cur.length) { html.push(`<p>${inlineHtml(cur.join(' '), opts)}</p>`); cur = []; } };
      for (const l of lines) {
        const fm = l.match(FIG_LINE);
        if (fm) { flush(); html.push(figureHtml(fm, opts)); } else cur.push(l);
      }
      flush();
      continue;
    }
    // A bare column mark inside a list may carry its sentence stamps (7747 0864C, 0865D): still a list.
    if (lines.every(l => l.startsWith('- ') || /^(?:⟦[ps][0-9.]+[a-z]?⟧ ?)*\[[0-9]{3,5}[A-D]?\]$/.test(l.trim()))) {
      html.push('<ul>' + lines.map(l =>
        l.startsWith('- ') ? `<li>${inlineHtml(l.slice(2), opts)}</li>` : `<li class="colmark">${inlineHtml(l.trim(), opts)}</li>`
      ).join('') + '</ul>');
    } else if (VERSE && (lines.length > 1 || verseLineMarked(lines[0]))) {
      // A verse block: one printed line per row. A prose line in the same block (the sentence before
      // the verse) is still justified, because a line ending in a forced break is never stretched.
      const rows = lines.map(l => {
        const pid = l.match(/^⟦p([0-9.]+[a-z]?)⟧/)?.[1];
        const num = pid && opts.lang === 'la' && verseNumById.get(pid);
        return (num ? `<span class="ln" aria-hidden="true">${esc(num)}</span>` : '')
          + (pid && verseIndentIds.has(pid) ? '<span class="vin"></span>' : '')
          + (pid && verseIndent2Ids.has(pid) ? '<span class="vin2"></span>' : '')
          + inlineHtml(l, opts);
      });
      // a line ending in Clichtove's note (a block) needs no <br>: the block already ends the row
      html.push(`<p class="verse">${rows.map((r, i) => i === rows.length - 1 ? r
        : r + (/\[(?:cl|ntcl): [^\]]*\]\s*$/.test(lines[i]) ? '\n' : '<br>\n')).join('')}</p>`);
    } else {
      html.push(`<p>${inlineHtml(b.replace(/\n/g, ' '), opts)}</p>`);
    }
  }
  return html.join('\n');
}

const latSecs = sections(joined(latDir, true));
const engSecs = sections(joined(engDir, true));
const hasSentences = joined(engDir, true).includes('⟦s');
if (latSecs.length !== engSecs.length) {
  console.error(`section mismatch: Latin ${latSecs.length}, English ${engSecs.length} — run verify-english.mjs first`);
  process.exit(1);
}

// one column-tracker per side (see inlineHtml): both sides carry the same [n: ]
// markers, so a correction surfaces in the Latin and the English alike.
const latState = { col: String(manifest.colFirst ?? '').toLowerCase() };
const engState = { col: String(manifest.colFirst ?? '').toLowerCase() };

// The banner is one line of display type standing above the first section, in both columns.
const bookTitle = (latSecs.preamble || engSecs.preamble) ? `
<div class="col-rules passage book-title">
  <div><div class="coltext latin" lang="la">${blockHtml(latSecs.preamble, { anchorIds: false, state: { col: latState.col }, lang: 'la' })}</div></div>
  <div><div class="coltext english" lang="en">${blockHtml(engSecs.preamble, { anchorIds: false, state: { col: engState.col } })}</div></div>
</div>` : '';

const passages = bookTitle + latSecs.map((ls, i) => `
<div class="col-rules passage">
  <div>
    <h2 class="canon-head" lang="la">${inlineHtml(ls.head, { anchorIds: false, state: latState })}</h2>
    <div class="coltext latin" lang="la">
${blockHtml(ls.text, { anchorIds: true, state: latState, lang: 'la' })}
    </div>
  </div>
  <div>
    <h2 class="canon-head">${inlineHtml(engSecs[i].head, { anchorIds: false, state: engState })}</h2>
    <div class="coltext english" lang="en">
${blockHtml(engSecs[i].text, { anchorIds: false, state: engState })}
    </div>
  </div>
</div>`).join('\n');

const vol = manifest.volume;
const title = manifest.title;
const slug = title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
// Phase C: click-a-word reads the GLOBAL sharded lookup layer (site/lex/, scripts/build-lookup.py)
const hasWords = fs.existsSync(path.join(ROOT, 'site/lex/manifest.json'));
const colFirstDisp = colDisp(manifest.colFirst), colLastDisp = colDisp(manifest.colLast);
// Author display: English-first byline from data/author-bios.json, with the
// Latin form carried into the popup (and the index) to disambiguate. Dedicatees
// (royal/patron names Corpus Corporum lists in the author array but who did not
// write the work) are filtered out of author credit.
const bios = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/author-bios.json'), 'utf8'));
// ── The priority claim ────────────────────────────────────────────────────────
// The priority claim is imported, never re-implemented here — see
// scripts/lib/first-english.mjs for the two ways this exact line has already
// failed (hardcoded 2026-08-17, then mirrored-and-drifted the same day).
const claimHtml = badgeHtml(isFirstEnglishPL(idno, loadPlStatusByIdno(ROOT), m => console.warn(`  (${m})`)));

// The Glossa ordinaria is 58 separate works that are really one book, so its pages
// carry a link to the collection at /glossa/. That page is deliberately NOT in the nav
// (Wilson, 2026-08-18) — this is how a reader reaches it: they arrive at one book of
// the gloss and want the rest. Keyed by AUTHOR, so it appears on exactly that set and
// never has to be maintained per work.
const collectionLine = (manifest.authors ?? []).includes('Anselmus Laudunensis et schola')
  ? `<p class="w-collection">One book of the <a href="/glossa/"><i>Glossa ordinaria</i></a> &mdash; the whole gloss, book by book.</p>`
  : '';

// Curated "On this text" paragraphs (data/work-about.json, keyed by textIdno).
// Curated prose must live in data, never only in generated HTML — a rebuild
// with no entry falls back to the generic paragraph.
const workAbout = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/work-about.json'), 'utf8'));
const bioOf = a => bios[a];
const credited = (manifest.authors ?? []).filter(a => !bioOf(a)?.dedicatee);
const displayName = a => bioOf(a)?.displayName ?? a;
const authorNames = credited.length ? credited.map(displayName).join(' and ') : 'Anonymous';

// each credited author with a bio becomes a native-popover trigger (no JS);
// authors without a bio render as plain text and fall back to the Latin form.
const authorCards = [];
const authorNode = (a, i) => {
  const b = bioOf(a), name = esc(displayName(a));
  // A card is warranted by a bio OR an attribution caveat. Previously only `bio`
  // opened one, which meant every `attributionFlag` in author-bios.json was dead
  // data — recorded for three shared "Auctor incertus (X?)" keys and rendered
  // nowhere, so no reader ever saw that Migne's ascription was the edition's own
  // conjecture. Those keys deliberately carry no bio (they are shared across many
  // works), so keying the card on `bio` alone hid exactly the entries that most
  // needed saying out loud.
  if (!b?.bio && !b?.attributionFlag) return name;
  const pid = `author-${i}`;
  const latinLine = b.latin && b.latin !== displayName(a)
    ? `\n  <p class="latin-name" lang="la">${esc(b.latin)}</p>` : '';
  const datesLine = b.dates ? `\n  <p class="dates">${esc(b.dates)}</p>` : '';
  const bioLine = b.bio ? `\n  <p class="bio">${esc(b.bio)}</p>` : '';
  const flagLine = b.attributionFlag
    ? `\n  <p class="attrib-flag">${esc(b.attributionFlag)}</p>` : '';
  authorCards.push(`<div id="${pid}" popover class="author-card">
  <h3>${name}</h3>${latinLine}${datesLine}${bioLine}${flagLine}
</div>`);
  return `<button type="button" class="author-pop" popovertarget="${pid}">${name}</button>`;
};
const authorNodes = credited.length ? credited.map(authorNode) : ['Anonymous'];
const authorLinks = authorNodes.join(' &amp; ');
const authorByline = authorNodes.join(' and ');

// /method promises the cruces are published WITH the work; this is the link
// that makes that literally true. Emitted only where the file actually exists,
// so the page can never advertise an apparatus that is not there.
const crucesDir = path.join(ROOT, 'src/english', String(idno));
// Match build-cruces.mjs's publish test exactly — ANY cruces*.md, not just a
// merged cruces.md. Two works (11058, 11553) carry only per-batch files, and a
// narrower test here published their apparatus while linking nothing to it.
const hasCruces = fs.existsSync(crucesDir) &&
  fs.readdirSync(crucesDir).some(f => /^cruces.*\.md$/.test(f));
const crucesLink = hasCruces
  ? `    <p class="cruces-link"><a href="/cruces/pl/${vol}/${slug}/">Cruces for this work &mdash; where the plate is defective or the reading uncertain &rarr;</a></p>`
  : '';

const canonical = `https://migne.app/pl/${vol}/${slug}/`;
const sourceEdition = `Migne, Patrologia Latina, vol. ${vol}, coll. ${colFirstDisp}–${colLastDisp}`;
const jsonLd = workJsonLd({
  canonical, title, author: authorNames, sourceEdition, sourceLang: 'la',
  isPartOf: 'https://migne.app/latina/',
});

const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- The page's own identity, so build-landing can look this work up by IDNO
     instead of by volume-plus-title, a key that collides on 176 pairs. -->
<meta name="migne-idno" content="${esc(String(idno))}">
<title>${esc(authorNames)}, ${title} — PL ${vol}, ${parseInt(manifest.colFirst, 10)}–${parseInt(manifest.colLast, 10)} · Migne</title>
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
${nav('latina')}
</header>

<div class="work-head">
  <div class="vol-badge" aria-hidden="true">
    <span class="series-abbr">P·L</span>
    <span class="label">${esc(title.toUpperCase())}</span>
    <span class="num">${vol}</span>
  </div>
  <div class="work-id">
    <p class="crumbs"><a href="/#shelf-pl-sec">Patrologia Latina</a> · <span>Vol. ${vol}</span> · ${authorLinks}</p>
    <h1>${esc(title.toUpperCase())}</h1>
    <p class="byline">${authorByline}</p>
    ${collectionLine}
    <p class="meta">PL ${vol}, coll. ${parseInt(manifest.colFirst, 10)}–${parseInt(manifest.colLast, 10)} &nbsp;·&nbsp; Latin from the Migne printing &nbsp;·&nbsp; ${claimHtml} &nbsp;·&nbsp; column numbers follow the original plates, not the Garnier reprint</p>
  </div>
</div>
${authorCards.join('\n')}

<main class="columns">
${passages}
</main>

<section class="apparatus">
  <div class="apparatus-inner">
    <h2>On this text</h2>
${crucesLink}
    <p>${workAbout[String(idno)] ?? `The Latin is Migne's printing of <i>${esc(title)}</i> (PL ${vol}, coll. ${colFirstDisp}–${colLastDisp}), by ${esc(authorNames)}, from the Corpus Corporum transcription. Parenthetical references in small type stand on Migne's page — editorial identifications inherited from the edition he reprinted or supplied by his shop, not necessarily the author's own; the author's own citations run in the prose itself. Every gilt column mark is an address: <b>migne.app/pl/${vol}/${colId(manifest.colFirst).slice(1)}</b> resolves to the first.`}</p>
  </div>
</section>

<footer class="colophon">
  <p class="motto">Du bon, à bon marché — carried to its limit: <span class="free">the good, free.</span></p>
  <p class="fine">A WROOT PRESS WORK · THE TEXTS ARE THE CHURCH'S · THE SITE IS YOURS</p>
  <p class="fine rights">The Latin and Greek are public domain. The English translations, notes, and structured text are &copy; 2026 Wilson Pruitt, licensed <a href="/rights/">CC BY&#8209;NC&nbsp;4.0</a> &mdash; free to share and build on, not to sell. <a href="/rights/">Commercial use, ask.</a>${hasWords ? ' Word lookup draws on <a href="/rights/#lookup">Collatinus, Lewis &amp; Short, and Du Cange</a>; see there for their terms.' : ''}</p>
</footer>

<script>\n${fs.readFileSync(path.join(ROOT, 'scripts/lib/share-link.js'), 'utf8')}</script>\n${hasSentences ? `<script>\n${fs.readFileSync(path.join(ROOT, 'scripts/lib/sentence-highlight.js'), 'utf8')}</script>\n` : ''}${hasWords ? `<script>window.__WORDS=${JSON.stringify({ base: '/lex' })};\n${fs.readFileSync(path.join(ROOT, 'scripts/lib/word-lookup.js'), 'utf8')}</script>\n` : ''}<script>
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

const outDir = path.join(SITE, 'pl', String(vol), slug);
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'index.html'), html);
// plate figures: copy exactly the traces this page uses beside it (site/pl/<vol>/<slug>/fig/); a page with none touches nothing
if (usedFigs.size) {
  const figOut = path.join(outDir, 'fig');
  fs.rmSync(figOut, { recursive: true, force: true });
  fs.mkdirSync(figOut, { recursive: true });
  for (const id of [...usedFigs].sort()) fs.copyFileSync(path.join(figSrcDir, `${id}.svg`), path.join(figOut, `${id}.svg`));
}

writeWorkSiblings({
  outParentDir: path.join(SITE, 'pl', String(vol)),
  slug, canonical, title, author: authorNames, sourceEdition, sourceLang: 'la',
  sourceText: joined(latDir),
  englishText: joined(engDir),
  extra: { idno: String(idno), volume: vol },
});

// styles: sketch base + reading-page additions
let css = fs.readFileSync(path.join(ROOT, 'sketch/styles.css'), 'utf8');
css += `
/* ---------- work page: volume badge as a true spine ---------- */
/* one volume off the landing shelf: spine proportions, gilt head bands,
   morocco label running down the spine, volume number gilt at the tail */
.vol-badge {
  flex: none; width: 40px; height: 178px;
  display: flex; flex-direction: column; align-items: center;
  padding: 9px 0 10px;
  background: linear-gradient(90deg, #26543C 0%, var(--vert) 45%, #16301F 100%);
  border-top: 3px solid var(--dorure); border-bottom: 5px solid #0B140E;
  border-radius: 2px 2px 0 0;
  box-shadow: 3px 4px 8px rgba(20, 37, 25, .3);
  color: var(--dorure-pale); font-family: var(--didot);
}
.vol-badge .series-abbr {
  font-size: .58rem; letter-spacing: .14em; color: var(--dorure);
  padding-bottom: .3rem; border-bottom: 1px solid var(--dorure);
  margin-top: 0;
}
.vol-badge .label {
  flex: 1; display: flex; align-items: center; justify-content: center;
  writing-mode: vertical-rl;
  background: var(--maroquin); color: var(--dorure-pale);
  font-size: .58rem; letter-spacing: .26em;
  width: 28px; margin: .55rem 0 .5rem; padding: .4rem 0;
  overflow: hidden;
}
.vol-badge .num {
  display: block; font-size: .92rem; color: var(--dorure);
  letter-spacing: .04em; margin-top: 0; background: none; padding: 0;
}

/* ---------- work page: sections + note citations ---------- */
/* modern u everywhere Latin appears (locked convention, commit 0c149a4) —
   the sketch rule only covered .coltext.latin; heads are lang="la" too */
[lang="la"] { font-feature-settings: "locl" 0; }
.passage { border-top: 0; margin-bottom: .5rem; }
.columns .passage:first-child { border-top: 2px solid var(--encre); }
.book-title .coltext { text-align: center; font-variant: small-caps; letter-spacing: .02em; }
.book-title { border-bottom: 1px solid var(--rule, #d9cdb4); padding-bottom: .6rem; margin-bottom: 1rem; }
.canon-head {
  font-family: var(--didot); font-weight: 400; font-size: 1.05rem;
  letter-spacing: .04em; margin: 1.6rem 0 .8rem;
}
.canon-head i { font-style: italic; }
.notecite {
  font-size: .78em; color: var(--encre-douce); letter-spacing: .02em;
  white-space: nowrap;
}
/* Apparatus too long to sit on one line. The nowrap above is right for
   "Prov. v, 22" and wrong for anything sentence-length: an unbreakable span the
   width of a clause cannot share a line, so it drops to one of its own AND
   stretches the justified line above it into a row of isolated words. That is
   what shipped on the Antiochus letter (PG 89), whose [nt:] gloss on *laura* is
   the corpus's first long one — and the site-wide scan then found 41 more, all
   plain [n:] notes where Migne writes prose or stacks a dozen references, up to
   592 chars on the Becket vita. The builders add .wraps above NOWRAP_MAX chars;
   see the note there for the threshold. Long apparatus sits inside the sentence
   flow and must wrap, exactly as .fonscite does below.
   Run scripts/scan-nowrap-apparatus.mjs to check the class is clear. */
.notecite.wraps { white-space: normal; }
/* Floss's apparatus in PL 122 ([vl:] variae lectiones, [fn:] notae): the EDITOR's, not
   Migne's, so it is labelled in words and kept off the maroquin that marks Migne's own notes. */
.notecite.floss { border-bottom: 1px dotted var(--encre-douce); cursor: help; }
.notecite.floss .floss-label { font-variant: small-caps; letter-spacing: .03em; }
/* [gr: …] (E19, English-only): Migne's Greek column where it parts from his Latin. A plain .notecite.prose with a small-caps
   label, like Floss's; the Greek words themselves are set in the Greek face the PG pages use. */
.notecite.grnote { border-bottom: 1px dotted var(--encre-douce); cursor: help; }
.notecite.grnote .gr-label { font-variant: small-caps; letter-spacing: .03em; }
.gk { font-family: var(--didot); font-style: normal; }
/* Migne's foot-of-page conjecture notes ([cn: …]), recovered from the plate: his
   apparatus, so it sits in the .notecite family — but his CONJECTURES must not read
   like his CITATIONS, so this one carries the maroquin and a dotted rule. It appears
   on the Latin side only, and only in works whose plate has been read (tier 3 in
   data/plate-notes/coverage.json). */
.notecite.conj {
  color: var(--maroquin-texte);
  border-bottom: 1px dotted var(--maroquin);
  cursor: help;
}
/* pattern-4 inline locator tails: apparatus, so quieter than body text, but they
   sit INSIDE the sentence flow (unlike .notecite) and must be able to wrap. */
.fonscite {
  font-size: .82em; color: var(--encre-douce); letter-spacing: .02em;
}
/* pattern-11 dittography: Migne prints the run twice and we print it twice. The
   text is NOT dimmed or shrunk — it is the author's words, not apparatus — but a
   dotted underline plus the title attribute tell a reader the repetition is on the
   plate. Without this the page reads as though WE duplicated the words. */
.dittog {
  border-bottom: 1px dotted var(--encre-douce);
  cursor: help;
}
/* pattern-12 [sic: …]: type carried verbatim from a defective plate. Distinguished
   from .dittog by a wavy rule — both say "this oddity is Migne's, not ours", but a
   reader should be able to tell a doubled run from broken type without hovering.
   Deliberately NOT dimmed or shrunk: it is the author's text, printed as it stands. */
.sic {
  border-bottom: 1px wavy var(--dorure);
  text-decoration-skip-ink: none;
  cursor: help;
}
/* pattern-13 [ed: …]: the edition's own voice. Deliberately the ONLY thing on the
   page that does not look like the text — smaller, spaced, in the gilt, so it reads
   as a label rather than as something Migne printed. */
.ednote {
  display: inline-block;
  font-family: var(--didot);
  font-size: .82rem;
  letter-spacing: .03em;
  color: var(--dorure);
  font-style: normal;
  margin: .15em 0;
}
/* pattern-14 [var: …]: the plate's scripture reading against the received text. In the
   maroquin rather than the gilt, and unspaced — it is a scholarly aside about the
   quotation, not the edition confessing a hole, and the two must not read alike. */
/* pattern-16 [lat: …] (PG only): Migne's parallel LATIN column asserting a
   different fact than his Greek. Same family as .varnote and deliberately so —
   both are scholarly asides about a divergence between witnesses, not the
   edition confessing a hole ([ed:]) nor broken type ([sic:]).
   NB this rule must live HERE, not in site/styles.css: that file is GENERATED
   (sketch/styles.css + this block), so anything written into it directly is
   silently clobbered by the next work-page build. */
.varnote,
.latnote,
/* pattern-18 [cj: …]: our conjecture standing beside a REAL printed word whose
   faithful English misleads. Same family as .varnote and .latnote deliberately —
   all three are asides about a divergence between what is printed and what is
   meant, and none of them is the edition confessing a hole. */
.cjnote {
  font-family: var(--didot);
  font-size: .8rem;
  color: var(--maroquin-texte);
  font-style: normal;
  cursor: help;
}

/* ---- /cruces/ — the published apparatus (build-cruces.mjs) ----
   These pages reuse the .essay chrome and inherit its measure; only the
   constructs the cruces themselves use need adding. */
.cruces-note {
  border-left: 2px solid var(--dorure);
  padding: .1rem 0 .1rem 1.1rem;
  margin: 1.6rem 0 2.2rem;
  color: var(--encre-douce);
  font-size: .95rem;
  line-height: 1.55;
}
.cruces-note p { margin: .55rem 0; }
.cruces-note strong { color: var(--encre); }
.essay-body ul li,
.essay-body ol li { margin-bottom: .45rem; }
.tablewrap { overflow-x: auto; margin: 1.2rem 0; }
.tablewrap table { border-collapse: collapse; font-size: .92rem; min-width: 100%; }
.tablewrap th,
.tablewrap td {
  border-bottom: 1px solid var(--rule);
  padding: .38rem .7rem .38rem 0;
  text-align: left;
  vertical-align: top;
}
.tablewrap th {
  font-family: var(--didot);
  font-weight: normal;
  color: var(--encre-douce);
  border-bottom-color: var(--encre-douce);
  white-space: nowrap;
}
.essay-body blockquote {
  margin: 1.1rem 0 1.1rem 1rem;
  padding-left: 1rem;
  border-left: 1px solid var(--rule);
  color: var(--encre-douce);
}
.essay-body blockquote p { margin: .4rem 0; }
.essay-body hr { border: 0; border-top: 1px solid var(--rule); margin: 2.2rem 0; opacity: .6; }
.volgroup { margin: 1.6rem 0; }
.volgroup h3 {
  font-family: var(--didot);
  font-size: .82rem;
  letter-spacing: .12em;
  text-transform: uppercase;
  color: var(--dorure);
  margin: 0 0 .4rem;
}
.volgroup ul { list-style: none; padding-left: 0; margin: 0; }
.volgroup li { margin-bottom: .3rem; }
.cruces-link {
  font-family: var(--didot);
  font-size: .9rem;
  color: var(--encre-douce);
  margin: 0 0 .9rem;
}
.coltext ul { list-style: none; margin-bottom: 1em; }
.coltext li { margin-bottom: .2em; }
.coltext li.colmark { list-style: none; }

/* English column: anchors hang into the RIGHT page margin (outer edge),
   mirroring the Latin side — never into the center gutter where the rule runs */
.coltext.english .anchor {
  float: right; margin: .1em -3.4rem 0 .5em;
  border-right: 0; border-left: 2px solid var(--dorure);
  padding-right: 0; padding-left: .35rem; text-align: left;
}
/* below ~1080px the right margin is too tight for a hanging anchor —
   fall back to the inline treatment early (Latin's left hang just clips) */
@media (max-width: 1080px) {
  .coltext.english .anchor {
    float: none; display: inline-block; margin: 0 .5em 0 0;
    border-left: 0; border-bottom: 2px solid var(--dorure);
    width: auto; padding: 0 .1rem;
  }
}

/* ---------- author popover (native Popover API, no JS) ---------- */
/* the byline / crumbs author name is a button that opens a modest bio card;
   authors without a bio render as plain text (no button) */
.author-pop {
  font: inherit; color: inherit; background: none; border: 0; padding: 0;
  cursor: pointer; text-decoration: underline; text-decoration-color: var(--dorure);
  text-underline-offset: .18em; text-decoration-thickness: 1px;
}
.author-pop:hover { color: var(--maroquin-texte); text-decoration-color: var(--maroquin-texte); }
.crumbs .author-pop { text-decoration: none; }
.crumbs .author-pop:hover { text-decoration: underline; }
.author-card {
  max-width: 26rem; padding: 1.2rem 1.4rem; border: 0;
  background: var(--papier); color: var(--encre);
  border-top: 3px solid var(--dorure);
  box-shadow: 0 8px 30px rgba(20, 37, 25, .28);
}
.author-card h3 { font-family: var(--didot); font-weight: 400; font-size: 1.2rem; margin: 0 0 .1rem; }
.author-card .latin-name { font-style: italic; color: var(--encre-douce); font-size: .92rem; margin: 0 0 .1rem; }
.author-card .dates { font-size: .82rem; letter-spacing: .04em; color: var(--dorure); margin: 0 0 .7rem; text-transform: uppercase; }
.author-card .bio { font-size: .92rem; line-height: 1.6; margin: 0; }
/* Attribution caveat: set apart from the bio by a rule and the maroquin accent,
   because it says something ABOUT the ascription rather than about the person —
   a reader must not mistake it for biography. */
.author-card .attrib-flag {
  font-size: .88rem; line-height: 1.55; margin: .8rem 0 0; padding-top: .7rem;
  border-top: 1px solid rgba(126, 45, 38, .35);
  color: var(--encre-douce);
}
/* A citation Migne misprints. The printed form still reads exactly as he set it —
   only a maroquin dotted rule marks it, with the resolved reference on hover. The
   correction is ATTACHED to the printed number, never substituted for it. */
.notecite.corrected {
  border-bottom: 1px dotted var(--maroquin-texte);
  cursor: help;
}
.author-card::backdrop { background: rgba(20, 37, 25, .35); }

/* ---------- scripture index (/scripture/) ---------- */
.jump {
  display: block; margin: 1.4rem 0 2.4rem; line-height: 2;
  font-size: .88rem; color: var(--encre-douce);
}
.jump a { color: var(--encre-douce); text-decoration: none; border-bottom: 1px solid transparent; }
.jump a:hover { border-bottom-color: var(--dorure); }
.idx-note { font-size: .9rem; color: var(--encre-douce); max-width: 42rem; }
.idx-sibling { border-left: 2px solid var(--dorure); padding-left: .8rem; }

/* ---------- commentary map: /scripture/commentaries/ ---------- */
/* Emitted here because this file fully rewrites site/styles.css; kept next to the
   scripture-index rules its page is a sibling of. */
.commentaries .lede { max-width: 44rem; }
.commentaries .note { font-size: .9rem; color: var(--encre-douce); max-width: 44rem; }
.cm-toc { margin: 1.6rem 0 2.4rem; line-height: 2.1; font-size: .88rem; }
.cm-toc a {
  color: var(--encre-douce); text-decoration: none; white-space: nowrap;
  border-bottom: 1px solid transparent; margin-right: .9rem;
}
.cm-toc a:hover { border-bottom-color: var(--dorure); }
.cm-toc a span { color: var(--dorure); font-size: .8rem; }
.cm-book { margin: 2.4rem 0 0; scroll-margin-top: 5rem; }
.cm-book > h2 {
  font-family: var(--didot); font-weight: 400; font-size: 1.5rem;
  border-bottom: 1px solid var(--dorure); padding-bottom: .3rem;
  margin-bottom: .5rem; display: flex; justify-content: space-between;
  align-items: baseline; gap: 1rem; flex-wrap: wrap;
}
.cm-count { font-family: var(--body); font-size: .78rem; color: var(--encre-douce); letter-spacing: .03em; }
/* A collection heads its part of Scripture (Wilson, 2026-07-30): it sits just before
   its first member, so it needs to read as the head of an area and not as one more
   book. Italic title + a gilt rule down the side, no extra chrome. */
.cm-group > h2 { font-style: italic; border-bottom-style: dotted; }
.cm-group { border-left: 2px solid var(--dorure); padding-left: 1rem; margin-left: -1rem; }
.cm-list { list-style: none; padding: 0; margin: 0; }
.cm-list li {
  display: grid; grid-template-columns: 5.6rem 1fr; gap: .1rem .8rem;
  padding: .5rem 0; border-bottom: 1px solid rgba(0,0,0,.06); align-items: baseline;
}
.cm-en, .cm-no, .cm-app {
  font-size: .68rem; letter-spacing: .06em; text-transform: uppercase;
  text-align: center; padding: .12rem .3rem; border-radius: 2px; align-self: start;
}
.cm-en { background: var(--vert); color: var(--papier); }
.cm-no { color: var(--encre-douce); border: 1px solid rgba(0,0,0,.18); }
.cm-app { grid-column: 1; font-size: .6rem; color: var(--maroquin-texte); border: 0; }
.cm-t { font-size: 1rem; }
.cm-t a { color: var(--encre); text-decoration: none; border-bottom: 1px solid var(--dorure); }
.cm-t a:hover { background: rgba(195,163,67,.16); }
.cm-a, .cm-c { grid-column: 2; font-size: .82rem; color: var(--encre-douce); }
.cm-c { font-size: .76rem; }
@media (max-width: 34rem) {
  .cm-list li { grid-template-columns: 1fr; }
  .cm-a, .cm-c { grid-column: 1; }
}

.book { margin: 2.6rem 0 0; scroll-margin-top: 5rem; }
.book > h2 {
  font-family: var(--didot); font-weight: 400; font-size: 1.5rem;
  border-bottom: 1px solid var(--dorure); padding-bottom: .3rem; margin-bottom: .2rem;
}
.chapter { margin: 1.1rem 0; }
.chapter h3 {
  font-family: var(--didot); font-weight: 400; font-size: 1.05rem;
  color: var(--encre-douce); margin: 0 0 .3rem; letter-spacing: .03em;
}
.chapter ul { list-style: none; margin: 0; padding: 0; }
.chapter li { margin: .2rem 0; line-height: 1.5; }
.chapter li .cite { font-size: .82em; color: var(--encre-douce); letter-spacing: .02em; }
/* Migne's printed form beside a corrected reference — the index files the citation
   under its TRUE place, but never hides what he actually set. */
.chapter li .printed {
  font-size: .78em; color: var(--maroquin-texte);
  border-bottom: 1px dotted currentColor; cursor: help;
}
/* a citation Migne sets in the chapter head governs its whole section */
.chapter li .inhead {
  font-size: .7em; text-transform: uppercase; letter-spacing: .08em;
  color: var(--dorure); cursor: help;
}

/* ---------- resolver: shared-column disambiguation ---------- */
.choices { list-style: none; margin: 1rem 0; padding: 0; }
.choices li { margin: .5rem 0; line-height: 1.5; }
.choices .cite-range { font-size: .8em; color: var(--encre-douce); letter-spacing: .02em; }

/* ---------- sources page (/sources/) ---------- */
.src { margin: 1.4rem 0; padding-left: .9rem; border-left: 2px solid var(--dorure); }
.src h3 { font-family: var(--didot); font-weight: 400; font-size: 1.05rem; margin: 0 0 .2rem; }
.src .origin { font-size: .86rem; margin: .1rem 0; word-break: break-all; }
.src .meta, .src .sha { font-size: .8rem; color: var(--encre-douce); margin: .1rem 0; letter-spacing: .02em; }
.src .sha { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; cursor: help; }
.src .note { font-size: .88rem; color: var(--encre-douce); margin: .3rem 0 0; }
.src .lbl {
  font-size: .72rem; text-transform: uppercase; letter-spacing: .09em;
  color: var(--dorure); margin-right: .4rem;
}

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

/* Phase C: word lookup dock (bottom of the window; never covers the text being read) */
.wl-card { position: fixed; z-index: 50; left: 0; right: 0; bottom: 0; max-height: 38vh; overflow: auto;
  background: var(--papier); color: var(--encre); border-top: 2px solid var(--dorure); box-shadow: 0 -4px 16px rgba(0,0,0,.15);
  padding: .5rem max(.8rem, calc((100vw - 64rem) / 2)); font-size: .9rem; line-height: 1.4;
  display: flex; flex-wrap: wrap; gap: .2rem 1.6rem; align-items: flex-start; }
.wl-head { flex: 0 0 100%; display: flex; justify-content: space-between; align-items: baseline; }
.wl-x { background: none; border: 0; font-size: 1.3rem; line-height: 1; cursor: pointer; color: inherit; }
.wl-lemma { flex: 1 1 18rem; max-width: 30rem; padding: .1rem 0; }
.wl-lemma:has(details[open]) { flex: 1 1 100%; max-width: none; }
.wl-lemma-name { font-weight: 600; }
.wl-parse { font-size: .82rem; opacity: .8; }
.wl-entry { margin-top: .25rem; } .wl-entry summary { cursor: pointer; }
.wl-note, .wl-foot { font-size: .78rem; opacity: .75; margin: .2rem 0 0; }
.wl-src { flex: 0 0 100%; font-size: .78rem; } .wl-src summary { cursor: pointer; opacity: .75; }
::highlight(lookup) { background-color: rgba(30,59,44,.22); }
.hl-nudge { background-color: rgba(0,0,0,.004); }
.hl-toggle { margin: .4rem 0 0; background: none; border: 1px solid var(--dorure); color: inherit; font: inherit; font-size: .78rem;
  padding: .1rem .5rem; cursor: pointer; }
.hl-toggle[aria-pressed="false"] { opacity: .6; }
.coltext.latin { cursor: text; }
/* plate figures (data/briefs/BOETHIUS-A8-BRIEF.md): the plate's traced lines, with the letters and numerals as a text caption */
.plate-fig { margin: 1.1rem auto; text-align: center; }
.plate-fig img { max-width: 100%; height: auto; }
.plate-fig figcaption { font-size: .85rem; color: var(--encre-douce); margin-top: .3rem; }
.plate-fig .figcap { margin: 0; text-align: center; hyphens: none; }
.plate-fig table { margin: 0 auto; border-collapse: collapse; font-size: .8rem; line-height: 1.15; }
.plate-fig td { border: 1px solid var(--encre); padding: 1px 4px; text-align: center; vertical-align: top; }
.plate-fig .plate-link { font-size: .75rem; }
.plate-sign { vertical-align: middle; margin: 0 .1em; }
.plate-fig .fig-read { font-size: .85em; color: var(--maroquin-texte); white-space: nowrap; }
.col-rules:has(.plate-fig) > div { min-width: 0; } /* a wide table scrolls inside its own column instead of widening the grid */
/* PL verse mode (translation-style.md LV6): one printed line per row; the TEI's indent */
.coltext p.verse .vin { display: inline-block; width: 1.5em; }
.coltext b.edpage { font-weight: 700; }
/* LS11 (A7, Adam of St Victor): a second, deeper indent (XII's short closes) and the plate's marginal numerals,
   printed as Migne prints them, every fifth line, on the Latin side only, at the outer edge of the verse row. */
.coltext p.verse .vin2 { display: inline-block; width: 3em; }
.coltext p.verse .ln { float: right; margin-left: .6em; font-family: var(--didot); font-size: .72rem; color: var(--encre-douce); }
/* Clichtove's commentary ([cl:], LS9): a block of small type under the verse line it keys, label in small capitals. */
.coltext p.verse .clnote { display: block; white-space: normal; margin: .25em 0 .55em 1.5em; font-size: .82em; line-height: 1.45; text-align: justify; hyphens: auto; }
.clnote .cl-label { font-variant: small-caps; letter-spacing: .04em; }

/* ---------- dark mode: follows the reader's system setting ----------
   The volume read by lamplight: paper goes to a dark board, ink to toned paper.
   The bindings (spines, badges, buttons: --vert, --maroquin, --dorure as BACKGROUNDS)
   keep their cloth; only green and red used AS TEXT lighten (--vert-texte, --maroquin-texte).
   Last in the file so it wins over every rule above. */
@media (prefers-color-scheme: dark) {
  :root {
    color-scheme: dark;
    --papier: #17140F;
    --papier-ombre: #0C0A07;
    --encre: #E8DFCB;
    --encre-douce: #A89B82;
    --rule: #4B4335;
    --vert-texte: #9CC4A8;
    --maroquin-texte: #E0907F;
  }
  body { background: radial-gradient(ellipse 120% 70% at 50% -10%, rgba(255,240,200,.04), transparent 60%), var(--papier); }
  :focus-visible { outline-color: var(--maroquin-texte); }
  .resolver form, .support-tiers a, .br-controls input[type=search] { background: #211D17; }
  .recent .work .first, .work-id .meta .first, .cm-en { color: #F2EAD8; }
  .colophon { color: #E7DCC2; }
  .g-honest { background: rgba(255,255,255,.02); }
  .cm-list li { border-bottom-color: rgba(255,255,255,.08); }
  .cm-no { border-color: rgba(255,255,255,.2); }
  ::highlight(sentence) { background-color: rgba(195,163,67,.30); }
  ::highlight(lookup) { background-color: rgba(156,196,168,.26); }
  /* plate figures are black potrace lines on transparent: turn them to toned-paper lines */
  .plate-fig img, .plate-sign { filter: invert(.88) sepia(.25); }
}
`;
fs.writeFileSync(path.join(SITE, 'styles.css'), css);

console.log(`built ${path.relative(ROOT, SITE) || 'site'}/pl/${vol}/${slug}/index.html (${latSecs.length} sections) + site/styles.css`);
