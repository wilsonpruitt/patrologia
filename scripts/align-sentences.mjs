#!/usr/bin/env node
// Phase B retrofit (V2-PLAN.md): align each already-aligned PARAGRAPH sentence by sentence
// and stamp matching ⟦sN⟧ markers into the English, for a work whose Latin was stamped by
// mark-sentences.mjs. Machine-only; the English WORDS are never touched.
// Usage: node scripts/align-sentences.mjs <textIdno> [--write]
//
// Method: Gale–Church length alignment over beads 1:1, 1:2, 2:1, 2:2 (every sentence on
// both sides is used), plus a question-mark parity penalty. A paragraph whose best path
// contains a doubtful bead (|z| > Z_MAX, or a ?-parity break) is LOW CONFIDENCE and falls
// back to paragraph level: one merged marker ⟦s1+…+sn⟧ over the whole English paragraph.
// "A wrong sentence pairing is worse than none" — V2-PLAN.md Phase B.
// Where a chunk's Latin and English disagree on paragraph breaks (counts differ), paragraphs are
// first paired by a second Gale–Church pass (beads 1:1, 1:2, 2:1, 1:3, 3:1, 2:2; a bead whose
// [col] anchors differ is penalised) and each bead is then aligned as one group. A ⟦pN⟧ may
// therefore sit mid-line in the English (one English paragraph rendering two Latin ones), and
// an English paragraph break inside a Latin paragraph just carries ⟦sN⟧ markers on its new line.
// English-only editorial lines ([ed: …] alone) are skipped.
// Report: data/sentence-align/<idno>.tsv (one row per Latin paragraph; `group` shows the pairing).

import fs from 'node:fs';
import path from 'node:path';
import { segment } from './lib/segment.mjs';
import { stripMarkers, isEditorialOnly } from './lib/sentence-markers.mjs';

const idno = process.argv[2];
if (!idno) { console.error('usage: node scripts/align-sentences.mjs <textIdno> [--write]'); process.exit(1); }
const WRITE = process.argv.includes('--write');
const Z_MAX = Number(process.env.Z_MAX ?? 2.2);
const ROOT = path.join(import.meta.dirname, '..');
// <idno> (numeric) = a PL work; anything else = a PG work key (Greek source in src/greek/<key>)
const IS_PG = !/^\d+$/.test(idno);
const latDir = path.join(ROOT, IS_PG ? 'src/greek' : 'src/latin', idno), engDir = path.join(ROOT, 'src/english', idno);
const manifest = JSON.parse(fs.readFileSync(path.join(latDir, 'manifest.json'), 'utf8'));

const split = raw => { const m = raw.match(/^(---\n[\s\S]*?\n---\n)([\s\S]*)$/); return { fm: m[1], body: m[2] }; };
// `cl` = Clichtove's commentary (A7, 11514), a plate-notes layer like cn/fn/vl: masked from the sentence text.
const plain = s => s.replace(/\[(?:n|nt|cn|fn|vl|cl|f|b|bid|sic|ed|d|var|lat|cj|gr): [^\]]*\]|\[\d{3,5}[A-D]?\]/g, ' ').replace(/\s+/g, ' ').trim();
const len = s => plain(s).length;
const qmarks = s => (plain(s).match(/\?/g) || []).length;
let LATIN_CHUNK = false;   // set per chunk: a Latin-only PG chunk (language: "la") uses ? only (; is not a question mark in Latin)
const qmarksSrc = s => (plain(s).match(IS_PG && !LATIN_CHUNK ? /[?;]/g : /\?/g) || []).length; // Greek ; IS the question mark (English ; is not)

// ---- Gale–Church ----
const erf = x => { const t = 1 / (1 + 0.3275911 * Math.abs(x)); const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y; };
const Phi = z => 0.5 * (1 + erf(z / Math.SQRT2));
const BEADS = [[1, 1, 0.12], [1, 2, 3.1], [2, 1, 3.1], [2, 2, 4.6]];
// WIDE_PARA=1 (Moschus): the Greek is paragraphed by CHAPTER, the English by story, so one Greek paragraph meets up to a dozen English
// ones; Gale–Church length still prices each wide bead, and the anchor/notes penalty in `extra` still applies. Off by default so
// a shipped work's alignment cannot change.
const PBEADS_NARROW = [[1, 1, 0.12], [1, 2, 3.5], [2, 1, 3.5], [1, 3, 5], [3, 1, 5], [2, 2, 5]];
const PBEADS_WIDE = [...PBEADS_NARROW,
  ...(process.env.WIDE_PARA === '1' ? [[1, 4, 6], [1, 5, 7], [1, 6, 8], [1, 7, 9], [1, 8, 10], [1, 9, 11], [1, 10, 12], [1, 12, 14], [1, 14, 16], [2, 4, 8], [2, 6, 9], [2, 8, 11]] : []),
  // Maximus ad Thalassium only (0056: 11 English paragraphs meet 1 Greek paragraph; without this bead the SCHOLIA heading is swallowed into it). Guarded so no other work's alignment changes.
  ...(process.env.WIDE_PARA === '1' && idno === 'maximus-confessor-quaestiones-ad-thalassium' ? [[1, 11, 13]] : [])];   // WIDE_PARA applies to the Greek chunks only: a Latin-only chunk is paragraphed like its English (spec: WIDE_PARA stays off)
function beadCost(lSents, eSents, c) {
  const lL = lSents.reduce((n, s) => n + len(s), 0), lE = eSents.reduce((n, s) => n + len(s), 0);
  const mean = c * Math.max(lL, 1), z = (lE - mean) / Math.sqrt(mean * 6.8);
  const p = Math.max(2 * (1 - Phi(Math.abs(z))), 1e-6);
  const qL = lSents.reduce((n, s) => n + qmarksSrc(s), 0), qE = eSents.reduce((n, s) => n + qmarks(s), 0);
  const qBreak = (qL > 0) !== (qE > 0);
  return { cost: -Math.log(p) + (qBreak ? 2.5 : 0), z, qBreak };
}
function align(L, E, c, bounds = null, beadSet = BEADS, extra = null) {
  const n = L.length, m = E.length, INF = 1e9;
  const D = Array.from({ length: n + 1 }, () => Array(m + 1).fill(INF)), B = Array.from({ length: n + 1 }, () => Array(m + 1).fill(null));
  D[0][0] = 0;
  for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) {
    if (D[i][j] >= INF) continue;
    for (const [a, b, prior] of beadSet) {
      if (i + a > n || j + b > m) continue;
      if (bounds && a > 1 && bounds[i] !== bounds[i + a - 1]) continue; // a sentence bead never straddles two Latin paragraphs
      const bc = beadCost(L.slice(i, i + a), E.slice(j, j + b), c), t = D[i][j] + bc.cost + prior + (extra ? extra(i, a, j, b) : 0);
      if (t < D[i + a][j + b]) { D[i + a][j + b] = t; B[i + a][j + b] = [i, j, a, b, bc]; }
    }
  }
  if (D[n][m] >= INF) return null;
  const beads = [];
  for (let i = n, j = m; i > 0 || j > 0;) { const [pi, pj, a, b, bc] = B[i][j]; beads.unshift({ l: [pi, pi + a], e: [pj, pj + b], ...bc }); i = pi; j = pj; }
  return beads;
}

// ---- per chunk ----
const paraOf = line => { const lead = line.startsWith('- ') ? '- ' : ''; return { lead, text: line.slice(lead.length) }; };
// A plate-figure block (`[fig: fNN | caption]` alone on its line; data/briefs/PG-FIGURES.md) is NOT a paragraph to align: it has no sentences
// to pair, so it is left out of both sides (no bead, no row in the report) and the English figure line is stamped afterwards with the
// ⟦pN⟧ ⟦s1⟧ of the Greek figure line in the same position. A work without a figure never meets this.
const isFig = l => /^\s*(?:⟦[^⟧\n]*⟧ ?)*\[fig: [^\]]*\]\s*$/.test(l);
const isLatPara = l => l.trim() && !/^##\s/.test(l) && !isFig(l);
const isEngPara = l => isLatPara(l) && !isEditorialOnly(l);
const anchorsOf = s => (s.match(/\[\d{3,5}[A-D]?\]/g) || []).join(',');
const notesOf = s => (s.match(/\[(?:n|nt): /g) || []).length;
const isEngHead = s => /^LETTER \d+\b/.test(plain(s));                                           // Maximus letter heads (see `extra`)
const isGrcHead = s => /^[ΑΒΓΔΕϚΖΗΘΙΚΛΜΝ]{1,3}[΄ʹ'´′]\.?\s*—/.test(plain(s));
const sums = { la: [0, 0], grc: [0, 0] };   // per-language length constant: the EN/LA ratio (~1.33) is not the EN/GRC one
const chunks = manifest.chunks.map(c => {
  const name = `${String(c.chunk).padStart(4, '0')}.md`;
  const lat = split(fs.readFileSync(path.join(latDir, name), 'utf8')), eng = split(fs.readFileSync(path.join(engDir, name), 'utf8'));
  if (!lat.body.includes('⟦p')) { console.error(`${name}: Latin is not stamped — run mark-sentences.mjs first`); process.exit(1); }
  eng.body = stripMarkers(eng.body);
  const lp = lat.body.split('\n').filter(isLatPara), ep = eng.body.split('\n').filter(isEngPara);
  const la = /^language: "la"/m.test(lat.fm), sm = sums[la ? 'la' : 'grc'];
  lp.forEach(l => { sm[0] += len(stripMarkers(l)); }); ep.forEach(l => { sm[1] += len(l); });
  return { name, c, lat, eng, la };
});
const WORK_LETTERS = chunks.some(ch => ch.eng.body.split('\n').some(l => isEngPara(l) && isEngHead(l)));   // Maximus: the heading rules below apply
// an English "opener": a LETTER line, or a whole-italic subheading paragraph that is not the address right after a LETTER line
const openers = paras => paras.map((p, k) => isEngHead(p.text) || (/^\*[^*].*\*$/.test(plain(p.text)) && !(k > 0 && isEngHead(paras[k - 1].text))));
const Cof = la => { const [a, b] = sums[la ? 'la' : 'grc']; return b / a; };
const C = Cof(false), CLA = Cof(true);
const stat = { la: [0, 0], grc: [0, 0] };   // [paragraphs, sentence-level] per language

const PARA_MAP_FILE = path.join(ROOT, 'data/sentence-align/PARA-MAP.json');   // optional hand pairings, see step 1 (absent file or work = no change)
const PARA_MAP = fs.existsSync(PARA_MAP_FILE) ? JSON.parse(fs.readFileSync(PARA_MAP_FILE, 'utf8')) : {};
const rows = [];
let nFallback = 0, nRagged = 0, wideBeads = 0;
// DEDUP_LABELS=1 (Maximus Computus, 2026-12-06): one label per bead per English paragraph (a 1:n / n:m bead stamped its tag before EVERY English
// sentence: ⟦s2⟧ A. ⟦s2⟧ B.), and the paragraph-level fallback in the same short form as the beads (⟦s1+2+3⟧, not ⟦s1+s2+s3⟧). Off by default so a shipped work cannot change.
const DEDUP = process.env.DEDUP_LABELS === '1';
const fb = (ids, first) => DEDUP ? `⟦s${ids.join('+')}⟧` : `⟦s${ids.map((x, i) => (i === 0 ? x : `s${x}`)).join('+')}⟧`;
for (const ch of chunks) {
  LATIN_CHUNK = ch.la; const Cc = ch.la ? CLA : C;
  const outLines = ch.eng.body.split('\n');
  const engIdx = outLines.map((l, i) => (isEngPara(l) ? i : -1)).filter(i => i >= 0);
  const latParas = ch.lat.body.split('\n').filter(isLatPara).map(line => {
    const pid = line.match(/⟦p(\d+[a-z]?)⟧/)[1];
    const sents = line.replace(/^(?:- )?⟦p\d+[a-z]?⟧ /, '').split(/⟦s\d+⟧ /).slice(1).map(x => x.trim());
    return { pid, sents };
  });
  const engParas = engIdx.map(i => { const { lead, text } = paraOf(outLines[i]); return { i, lead, text, sents: segment(text) }; });
  const CH_LETTERS = engParas.some(p => isEngHead(p.text));   // Maximus letter heads (see `extra` below)
  const OPEN = WORK_LETTERS ? openers(engParas) : engParas.map(() => false);

  // 1. pair paragraphs into groups [latStart, latEnd, engStart, engEnd)
  let groups;
  // PARA_MAP (Maximus ad Thalassium 0044, 2026-12-07): a hand-written pairing for ONE chunk, read from data/sentence-align/PARA-MAP.json
  // = { "<work key>": { "<chunk NNNN>": [[latStart, latEnd, engStart, engEnd], …] } }. Why: the plate prints the Q.57 title once, and
  // with the doubled «τὸ τὸ ἐνεργουμένη. ἐνεργουμένη.» mended the Greek question paragraph is too short for the length-based pairing
  // below (Greek 26 ¶ vs English 30 ¶), which merged Greek ¶18–22 into one bead and put «QUESTION 57» against the wrong Greek ¶.
  // The groups must cover every Greek and English paragraph exactly once, in order, else we stop. A work/chunk not in the file takes
  // the pairing below, byte-identical to before.
  const mapped = PARA_MAP[idno]?.[ch.name.slice(0, 4)];
  if (mapped) {
    let l = 0, e = 0;
    for (const g of mapped) {
      if (!Array.isArray(g) || g.length !== 4 || g[0] !== l || g[2] !== e || g[1] <= g[0] || g[3] <= g[2]) { console.error(`${ch.name}: PARA-MAP group ${JSON.stringify(g)} does not continue at Greek/Latin ¶${l}, English ¶${e}`); process.exit(1); }
      l = g[1]; e = g[3];
    }
    if (l !== latParas.length || e !== engParas.length) { console.error(`${ch.name}: PARA-MAP covers ${l} source and ${e} English paragraphs; the chunk has ${latParas.length} and ${engParas.length}`); process.exit(1); }
    groups = mapped.map(g => [...g]);
    nRagged += groups.filter(g => g[1] - g[0] !== 1 || g[3] - g[2] !== 1).length;
  }
  else if (latParas.length === engParas.length) groups = latParas.map((_, k) => [k, k + 1, k, k + 1]);
  // a source chunk with ONE paragraph (PG: Calfa's Greek has no paragraphing) against an English
  // that is paragraphed: the whole chunk is one group, English paragraphs are continuation lines
  else if (latParas.length === 1) groups = [[0, 1, 0, engParas.length]];
  else {
    const pl = latParas.map(p => p.sents.join(' ')), pe = engParas.map(p => p.text);
    const extra = (i, a, j, b) => {
      const la = pl.slice(i, i + a).map(anchorsOf).filter(Boolean).join(','), ea = pe.slice(j, j + b).map(anchorsOf).filter(Boolean).join(',');
      return (la !== ea ? 5 : 0) + (pl.slice(i, i + a).reduce((n, x) => n + notesOf(x), 0) !== pe.slice(j, j + b).reduce((n, x) => n + notesOf(x), 0) ? 2 : 0)
        + (LETTERS ? 10 * Math.abs(pl.slice(i, i + a).filter(isGrcHead).length - pe.slice(j, j + b).filter(isEngHead).length) + (pe.slice(j + 1, j + b).some(isEngHead) && !pl.slice(i, i + a).slice(1).some(isGrcHead) ? 10 : 0) : 0)
        + (WORK_LETTERS && OPEN.slice(j + 1, j + b).filter(Boolean).length > a - 1 ? 10 : 0);   // 0011: Letter 12's italic subheads
    };
    // Maximus (2026-11-06): one Greek paragraph per LETTER, heading inside it, against an English that sets "LETTER 30" and the
    // italic address as paragraphs of their own. Without this a bead could take the next letter's heading lines into the previous
    // letter's group (0026: Letter 30's heading carried Letter 28's markers and a stray ⟦p2⟧ line). Only where the English has
    // LETTER lines; elsewhere the term is 0 for every path.
    const LETTERS = pe.some(isEngHead);
    const beads = align(pl, pe, Cc, null, ch.la && IS_PG ? PBEADS_NARROW : PBEADS_WIDE, extra);
    if (!beads) { console.error(`${ch.name}: cannot pair ${latParas.length} Latin and ${engParas.length} English paragraphs`); process.exit(1); }
    groups = beads.map(b => [b.l[0], b.l[1], b.e[0], b.e[1]]);
    nRagged += groups.filter(g => g[1] - g[0] !== 1 || g[3] - g[2] !== 1).length;
  }

  // 1b. Maximus: a group holding several LETTERS is split at the English LETTER lines when they match the Greek heads one for one,
  // so each letter is aligned (or falls back) on its own and no letter's heading lines carry the previous letter's markers
  // (and at Letter 12/13/15's italic subheads, which open Greek paragraphs too: every Greek paragraph of the group must have its opener)
  if (WORK_LETTERS) groups = groups.flatMap(([l0, l1, e0, e1]) => {
    if (l1 - l0 < 2) return [[l0, l1, e0, e1]];
    const eh = []; for (let k = e0; k < e1; k++) if (OPEN[k]) eh.push(k);
    if (eh.length !== l1 - l0 || eh[0] !== e0) return [[l0, l1, e0, e1]];
    return eh.map((k, x) => [l0 + x, l0 + x + 1, k, x + 1 < eh.length ? eh[x + 1] : e1]);
  });

  // 2. align each group's sentences and write the markers
  for (const [l0, l1, e0, e1] of groups) {
    const LP = latParas.slice(l0, l1), EP = engParas.slice(e0, e1);
    const L = [], bounds = [], lmap = [];
    LP.forEach((p, pi) => p.sents.forEach((x, si) => { L.push(x); bounds.push(pi); lmap.push([pi, si + 1]); }));
    const E = [], emap = [];
    EP.forEach((p, pj) => p.sents.forEach(x => { E.push(x); emap.push(pj); }));
    // the same letter-heading parity inside a group (Maximus): a "LETTER 29" sentence goes with the Greek heading sentence, not the end of Letter 28
    const hx = CH_LETTERS ? (i, a, j, b) => 10 * Math.abs(L.slice(i, i + a).filter(isGrcHead).length - E.slice(j, j + b).filter(isEngHead).length)
      + (E.slice(j + 1, j + b).some(isEngHead) ? 10 : 0) : null;   // and a LETTER line opens its bead (not "Amen." + "LETTER 34")
    const beads = L.length && E.length ? align(L, E, Cc, bounds, BEADS, hx) : null;
    const doubtful = b => Math.abs(b.z) > Z_MAX || b.qBreak;
    let conf = !!beads && beads.every(b => !doubtful(b));
    // PG only: a long group (a whole Greek chunk is one paragraph) must not fall back wholesale
    // because of one doubtful bead. Collapse each doubtful bead WITH ITS NEIGHBOURS into one wide
    // many:many bead (the true pair lies inside it), unless that would straddle a Latin paragraph.
    if (IS_PG && beads && !conf) {
      const bad = new Set(); beads.forEach((b, k) => { if (doubtful(b)) { bad.add(k - 1); bad.add(k); bad.add(k + 1); } });
      const merged = []; let ok = true;
      for (let k = 0; k < beads.length; k++) {
        if (!bad.has(k)) { merged.push(beads[k]); continue; }
        let k2 = k; while (bad.has(k2 + 1) && k2 + 1 < beads.length) k2++;
        const m = { l: [beads[k].l[0], beads[k2].l[1]], e: [beads[k].e[0], beads[k2].e[1]], z: 0, qBreak: false, wide: true };
        if (bounds[m.l[0]] !== bounds[m.l[1] - 1]) { ok = false; break; }
        merged.push(m); k = k2;
      }
      if (ok) { beads.length = 0; beads.push(...merged); conf = true; wideBeads += merged.filter(m => m.wide).length; }
    }
    let shape = beads ? beads.map(b => `${b.l[1] - b.l[0]}:${b.e[1] - b.e[0]}`).join(' ') : 'none';
    const worstZ = beads ? Math.max(...beads.map(b => Math.abs(b.z))).toFixed(2) : '';
    const ragged = l1 - l0 !== 1 || e1 - e0 !== 1;
    const outE = EP.map(() => []); // per English paragraph: marked pieces
    const lastTag = EP.map(() => null);
    if (conf) {
      let cur = -1; // Latin paragraph (within the group) currently open
      for (const b of beads) {
        const pi = lmap[b.l[0]][0];
        const ids = []; for (let x = b.l[0]; x < b.l[1]; x++) ids.push(lmap[x][1]);
        const tag = ids.length > 1 ? `⟦s${ids.join('+')}⟧` : `⟦s${ids[0]}⟧`;
        for (let x = b.e[0]; x < b.e[1]; x++) {
          let pre = '';
          if (pi !== cur) { pre = `⟦p${LP[pi].pid}⟧ `; cur = pi; }
          const same = DEDUP && !pre && lastTag[emap[x]] === tag;
          lastTag[emap[x]] = tag;
          outE[emap[x]].push(same ? E[x] : `${pre}${tag} ${E[x]}`);
        }
      }
    } else {
      nFallback += LP.length;
      const all = LP.map(p => p.sents.map((_, x) => x + 1));
      EP.forEach((p, pj) => outE[pj].push(`${pj === 0 ? `⟦p${LP[0].pid}⟧ ` : ''}${fb(all[0])} ${p.text}`));
      // further Latin paragraphs of an English paragraph that spans them: marked at the end, no text of their own
      for (let k = 1; k < LP.length; k++) outE[outE.length - 1].push(`⟦p${LP[k].pid}⟧ ${fb(all[k])}`);
    }
    EP.forEach((p, pj) => { outLines[p.i] = p.lead + outE[pj].join(' ').replace(/ +$/, ''); });
    LP.forEach(() => { stat[ch.la ? 'la' : 'grc'][0]++; if (conf) stat[ch.la ? 'la' : 'grc'][1]++; });
    LP.forEach((p, pi) => rows.push([`${idno}.${ch.c.chunk}.${p.pid}`, p.sents.length, E.length, shape, worstZ, conf ? 'sentence' : 'paragraph', ragged ? `${l1 - l0}:${e1 - e0}` : ''].join('\t')));
  }
  // figure lines: the English one takes the Greek one's ⟦pN⟧ ⟦s1⟧, in order (verify-english-pg checks the ids match)
  const gFig = ch.lat.body.split('\n').filter(isFig), eFigIdx = outLines.map((l, i) => (isFig(l) ? i : -1)).filter(i => i >= 0);
  const figId = l => (l.match(/\[fig: ([^\]|]*?) ?\|/) || [])[1];
  if (gFig.length !== eFigIdx.length || gFig.some((l, k) => figId(l) !== figId(outLines[eFigIdx[k]]))) {
    console.error(`${ch.name}: figure blocks differ — Greek [${gFig.map(figId)}], English [${eFigIdx.map(i => figId(outLines[i]))}]`); process.exit(1);
  }
  gFig.forEach((l, k) => {
    const pid = l.match(/⟦p(\d+[a-z]?)⟧/)?.[1];
    if (!pid) { console.error(`${ch.name}: figure ${figId(l)} is not stamped in the Greek — run mark-sentences.mjs first`); process.exit(1); }
    outLines[eFigIdx[k]] = `⟦p${pid}⟧ ⟦s1⟧ ${outLines[eFigIdx[k]].trim()}`;
  });
  ch.out = ch.eng.fm + outLines.join('\n');
}
const dir = path.join(ROOT, 'data/sentence-align');
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, `${idno}.tsv`), 'paraId\tlatSents\tengSents\tbeads\tworstZ\tlevel\tgroup\n' + rows.join('\n') + '\n');
const nP = rows.length, nSentLvl = nP - nFallback;
console.log(`${idno}: ${nP} paragraphs, ${nSentLvl} sentence-level (${(100 * nSentLvl / nP).toFixed(1)}%), ${nFallback} fall back to paragraph level; ${nRagged} ragged paragraph group(s)${IS_PG ? `; ${wideBeads} wide (merged) bead(s)` : ''}; ratio ${(sums.grc[0] ? C : CLA).toFixed(2)}${sums.grc[0] && sums.la[0] ? ` (la ${CLA.toFixed(2)})` : ''}; Z_MAX ${Z_MAX}`);
for (const k of ['la', 'grc']) if (stat[k][0]) console.log(`  ${k}: ${stat[k][1]}/${stat[k][0]} paragraphs sentence-level (${(100 * stat[k][1] / stat[k][0]).toFixed(1)}%), ratio ${Cof(k === 'la').toFixed(2)}`);
if (WRITE) { for (const ch of chunks) fs.writeFileSync(path.join(engDir, ch.name), ch.out); console.log('written to src/english'); }
else console.log('(dry run; --write to stamp src/english)');
