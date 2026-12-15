#!/usr/bin/env node
// A7 (11514 Adam of St Victor, Sequentiae): generate the TEI patches that give the verse the PLATE'S structure, from
// the transcription agents' per-line reads (`<T>-stanzas.tsv`: page col prose line_no_tei marginal_numeral
// indent_level first_words) and the TEI. Output is the data/tei-patches/<idno>.json shape ({ note, patches: [{ work,
// col, find, replace, why }] }); it is written ONLY to the path given. Part 2 of the prep appends these patches to
// data/tei-patches/11514.json AFTER the text patches (see --base-patches).
//
// Usage: node scripts/a7-stanza-patches.mjs <out.json> [--dir translate/victorine-a7/transcription]
//          [--tei sources/pl/tei/11514.xml] [--base-patches <patches.json>] [--apply-to <patched.xml>] [--only T1,T2,…]
//   --only          read only these agents' stanzas files (default: every T<n>-stanzas.tsv in the dir)
//   --base-patches  apply these patches first (each find exactly once, as chunk-work.mjs does) and generate against
//                   the result: the generated finds then only match AFTER them, so they must follow them in the file.
//   --apply-to      also write the TEI with base + generated patches applied (for a scratch chunk test).
//
// What one patch does (one per prosa, replacing the run from the <p> that holds its first <l> to the </p> after its
// last </l>), the rulings it follows (translation-style.md LS11; RUN.md C2, C3, P3, T3-4, T5-4, T6-5):
//   · every PLATE stanza is one <p>. A stanza starts at the prosa's first line and at every indent-1 line whose
//     previous line is not itself indent 1 (IX 1-2 and XII 1-2 are both set at the stanza indent on the plate:
//     the second is a stray indent, carried, not a stanza: T3-4). A flush line after an indent-2 close also
//     starts a stanza (XXXV: 3 flush lines + a level-2 close, no indent-1 line).
//   · each <l> carries the plate's level: 0 nothing, 1 rend="indent", 2 rend="indent2" (C2; the TEI's
//     `indent="1"` and `rend="indent(1)"` are replaced).
//   · n= is the plate's marginal numeral where one is printed, and nothing where none is (P3: the plate beats the TEI).
//   · an introduction folded into the first verse <p> (text before the first <l>) becomes its own <p>.
//   · a <pb/> standing BETWEEN two lines moves inside the following <l>, at its head (where the plate's new column
//     begins), so a column mark never becomes a verse line of its own; one after the last line stays outside.
//   Line text is never touched: the inner of every <l> is carried byte for byte.
// A prosa is generated only when the stanzas files cover EVERY one of its TEI lines; otherwise it is reported and
// left alone (a prosa that runs past the last file in, or a count that disagrees with the TEI).
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.join(import.meta.dirname, '..');
const out = process.argv[2];
if (!out || out.startsWith('--')) { console.error('usage: node scripts/a7-stanza-patches.mjs <out.json> [--dir …] [--tei …] [--base-patches …] [--apply-to …]'); process.exit(1); }
const argVal = (flag, d = null) => { const i = process.argv.indexOf(flag); return i > 0 ? process.argv[i + 1] : d; };
const dir = path.resolve(argVal('--dir', path.join(ROOT, 'translate/victorine-a7/transcription')));
const teiPath = path.resolve(argVal('--tei', path.join(ROOT, 'sources/pl/tei/11514.xml')));

let xml = fs.readFileSync(teiPath, 'utf8');
const base = argVal('--base-patches');
if (base) {
  for (const p of JSON.parse(fs.readFileSync(base, 'utf8')).patches) {
    const n = xml.split(p.find).length - 1;
    if (n !== 1) { console.error(`base patch (${p.col}) matched ${n} times`); process.exit(1); }
    xml = xml.replace(p.find, p.replace);
  }
}

// ── the plate's reads
const plate = new Map(); // prose -> Map(line -> { level, num, page, col, words })
const errs = [], reports = [];
const only = argVal('--only') ? new Set(argVal('--only').split(',').map(s => `${s.trim()}-stanzas.tsv`)) : null;
for (const f of fs.readdirSync(dir).filter(f => /^T[0-9]+-stanzas\.tsv$/.test(f) && (!only || only.has(f))).sort((a, b) => a.localeCompare(b, undefined, { numeric: true }))) {
  const lines = fs.readFileSync(path.join(dir, f), 'utf8').split('\n').filter(l => l.trim());
  if (lines[0] !== 'page\tcol\tprose\tline_no_tei\tmarginal_numeral\tindent_level\tfirst_words') { errs.push(`${f}: unexpected header`); continue; }
  for (const [i, l] of lines.slice(1).entries()) {
    const c = l.split('\t');
    const [page, col, prose, ln, num, level, words] = c;
    if (c.length !== 7 || !/^[IVXL]+$/.test(prose) || !/^[0-9]+$/.test(ln) || !/^[012]$/.test(level) || (num && !/^[0-9]+$/.test(num))) { errs.push(`${f}:${i + 2}: malformed row "${l.slice(0, 80)}"`); continue; }
    if (!plate.has(prose)) plate.set(prose, new Map());
    const m = plate.get(prose);
    if (m.has(Number(ln))) { errs.push(`${f}:${i + 2}: ${prose} line ${ln} already read in ${m.get(Number(ln)).f}`); continue; }
    m.set(Number(ln), { level: Number(level), num, page, col, words, f });
  }
}
if (errs.length) { errs.forEach(e => console.error('⛔ ' + e)); process.exit(1); }

// ── the TEI's prosae: <head>ROMAN…</head> to the next <head> or the end of the body
const heads = [...xml.matchAll(/<head>([IVXL]+)[.\s][^<]*<\/head>/g)];
const bodyEnd = xml.indexOf('</body>');
const patches = [];
const stats = { prosae: 0, lines: 0, stanzas: 0, intros: 0, indent1: 0, indent2: 0, nums: 0, numChanged: 0, pbMoved: 0, strays: [] };
for (const [hi, h] of heads.entries()) {
  const prose = h[1];
  const segStart = h.index + h[0].length, segEnd = hi + 1 < heads.length ? heads[hi + 1].index : bodyEnd;
  const seg = xml.slice(segStart, segEnd);
  const ls = [...seg.matchAll(/<l(\s[^>]*)?>([\s\S]*?)<\/l>/g)];
  const rd = plate.get(prose);
  if (!rd) { reports.push(`${prose}: not in the stanzas files yet (${ls.length} TEI lines): left alone`); continue; }
  const missing = ls.map((_, i) => i + 1).filter(n => !rd.has(n));
  const extra = [...rd.keys()].filter(n => n > ls.length);
  if (missing.length || extra.length) {
    reports.push(`${prose}: TEI has ${ls.length} lines, the stanzas files ${rd.size}${missing.length ? `; unread: ${missing.length > 8 ? `${missing.slice(0, 8).join(',')}… (${missing.length})` : missing.join(',')}` : ''}${extra.length ? `; beyond the TEI: ${extra.join(',')}` : ''}: left alone`);
    continue;
  }
  // cross-check: the agent's first_words must open the TEI line it names (a line_no_tei off by one would move every
  // indent and numeral one line). Compared on the first word's letters (ligatures, case, points folded); reported.
  const lt = s => s.replace(/<[^>]+>/g, ' ').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/Æ/g, 'Ae').replace(/Œ/g, 'Oe').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z\s]/g, '').trim().split(/\s+/)[0] || '';
  const off = ls.map((m, i) => [i + 1, lt(m[2]), lt(rd.get(i + 1).words)]).filter(([, a, b]) => a !== b);
  if (off.length) reports.push(`${prose}: first_words disagree with the TEI line on ${off.length} line(s): ${off.slice(0, 6).map(([n, a, b]) => `${n} TEI "${a}" / read "${b}"`).join('; ')}${off.length > 6 ? ' …' : ''} (a plate-vs-TEI reading, or a misnumbered row: check)`);
  // region: from the <p> holding the first <l> to the </p> after the last </l>
  const firstL = ls[0].index, lastL = ls.at(-1).index + ls.at(-1)[0].length;
  const pOpens = [...seg.slice(0, firstL).matchAll(/<p(?:\s[^>]*)?>/g)];
  const pOpen = pOpens.length ? pOpens.at(-1).index : -1;
  const pm = pOpens.at(-1);
  const pClose = seg.indexOf('</p>', lastL);
  if (pOpen < 0 || pClose < 0 || seg.slice(pOpen, firstL).includes('</p>')) { reports.push(`${prose}: no enclosing <p> around the verse: left alone`); continue; }
  const between = seg.slice(lastL, pClose);
  if (between.replace(/<pb [^>]*\/>/g, '').trim()) { reports.push(`${prose}: text after the last line inside its <p> ("${between.trim().slice(0, 40)}"): left alone`); continue; }
  const intro = seg.slice(pOpen + pm[0].length, firstL);
  // gaps between lines: only whitespace, </p>, <p>, <pb/> may stand there
  const gaps = [];
  let bad = null;
  for (let i = 1; i < ls.length; i++) {
    const g = seg.slice(ls[i - 1].index + ls[i - 1][0].length, ls[i].index);
    const rest = g.replace(/<\/?p(?:\s[^>]*)?>/g, '').replace(/<pb [^>]*\/>/g, '');
    if (rest.trim()) { bad = `text between lines ${i} and ${i + 1}: "${rest.trim().slice(0, 40)}"`; break; }
    gaps.push([...g.matchAll(/<pb [^>]*\/>/g)].map(m => m[0]));
  }
  if (bad) { reports.push(`${prose}: ${bad}: left alone`); continue; }
  const trailingPbs = [...between.matchAll(/<pb [^>]*\/>/g)].map(m => m[0]);

  // build
  const level = n => rd.get(n).level;
  const starts = new Set([1]);
  for (let n = 2; n <= ls.length; n++) {
    // A deeper-set close (indent 2) also ENDS its stanza: XXXV has no indent-1 line at all, its 12 stanzas are
    // 3 flush lines + a level-2 close (T8). In XII the next line is indent 1 anyway, in VII/X the close is the
    // last line, so this changes XXXV only (prep part 2, 2026-12-15).
    if (level(n - 1) === 2 && level(n) === 0) { starts.add(n); continue; }
    if (level(n) !== 1) continue;
    if (level(n - 1) === 1) { stats.strays.push(`${prose} ${n}`); continue; }
    starts.add(n);
  }
  let outXml = '';
  const introHasText = intro.replace(/<pb [^>]*\/>/g, '').trim().length > 0;
  if (introHasText) {
    // a <pb/> at the very end of the introduction marks the column the VERSE opens: it goes into line 1
    const tailPb = intro.match(/(?:\s*<pb [^>]*\/>)+\s*$/);
    outXml += `${pm[0]}${(tailPb ? intro.slice(0, tailPb.index) : intro).replace(/\s+$/, '')}</p>\n`; stats.intros++;
    gaps.unshift(tailPb ? [...tailPb[0].matchAll(/<pb [^>]*\/>/g)].map(m => m[0]) : []);
  }
  else if (intro.trim()) gaps.unshift([...intro.matchAll(/<pb [^>]*\/>/g)].map(m => m[0])); // a lone <pb/> before line 1
  else gaps.unshift([]);
  if (gaps.length === ls.length - 1) gaps.unshift([]);
  ls.forEach((m, i) => {
    const n = i + 1, r = rd.get(n);
    const teiN = (m[1] || '').match(/\sn="([^"]*)"/)?.[1] ?? '';
    if (r.num) stats.nums++;
    if (teiN !== (r.num || '')) stats.numChanged++;
    if (r.level === 1) stats.indent1++;
    if (r.level === 2) stats.indent2++;
    if (starts.has(n)) { if (n > 1) outXml += '</p>\n'; outXml += '<p>\n'; stats.stanzas++; }
    const pbs = gaps[i] || [];
    stats.pbMoved += pbs.length;
    outXml += `<l${r.num ? ` n="${r.num}"` : ''}${r.level === 1 ? ' rend="indent"' : r.level === 2 ? ' rend="indent2"' : ''}>${pbs.length ? '\n' + pbs.join('\n') : ''}${m[2]}</l>\n`;
  });
  outXml += '</p>' + (trailingPbs.length ? '\n' + trailingPbs.join('\n') : '');
  const find = seg.slice(pOpen, pClose + 4);
  if (xml.split(find).length - 1 !== 1) { reports.push(`${prose}: region is not unique in the TEI: left alone`); continue; }
  stats.prosae++; stats.lines += ls.length;
  patches.push({
    work: '11514 Adam of St Victor, Sequentiae (PL 196)',
    col: `${rd.get(1).col} (prosa ${prose})`,
    find, replace: outXml,
    why: `A7 stanza structure from the plate (translate/victorine-a7/transcription/*-stanzas.tsv, ${[...new Set([...rd.values()].map(v => v.f))].join(', ')}; LS11, C2, C3/P3): ${ls.length} lines in ${starts.size} stanza <p>; indents as printed (level 1 rend="indent", level 2 rend="indent2"); n= as printed in the margin${introHasText ? '; the introduction folded into the first verse <p> split into its own <p>' : ''}. Line text unchanged. Generated by scripts/a7-stanza-patches.mjs.`,
  });
}

fs.writeFileSync(out, JSON.stringify({ note: `A7 stanza/indent/numeral patches for 11514, generated ${new Date().toISOString().slice(0, 10)} by scripts/a7-stanza-patches.mjs from translate/victorine-a7/transcription/*-stanzas.tsv. Append AFTER the text patches.`, patches }, null, 2) + '\n');
console.log(`${patches.length} prosa patch(es) → ${out}`);
console.log(`  prosae ${stats.prosae}, lines ${stats.lines}, stanza <p> ${stats.stanzas}, introductions split ${stats.intros}, indent-1 lines ${stats.indent1}, indent-2 lines ${stats.indent2}, numerals ${stats.nums} (n= changed on ${stats.numChanged} lines), <pb/> moved into a line ${stats.pbMoved}`);
if (stats.strays.length) console.log(`  stray indents (indent-1 after indent-1: carried, not a stanza): ${stats.strays.join('; ')}`);
for (const r of reports) console.log(`  · ${r}`);
const apply = argVal('--apply-to');
if (apply) {
  let x = xml;
  for (const p of patches) x = x.replace(p.find, p.replace);
  fs.writeFileSync(apply, x);
  console.log(`patched TEI → ${apply}`);
}
