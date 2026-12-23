// PL "pieces": a sub-range of a parent TEI shipped as its own work (data/pl-pieces.json).
// Idnos >= 90000 are reserved for pieces. Shared by build-works.mjs (registry record),
// chunk-work.mjs (slice + chunk) and chunk-scan.mjs (skips pieces: no sources/pl/tei/<idno>.xml).
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.join(import.meta.dirname, '..', '..');
const FILE = path.join(ROOT, 'data/pl-pieces.json');

export const PIECE_MIN_IDNO = 90000;
export const loadPieces = () => (fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, 'utf8')).pieces ?? [] : []);
export const getPiece = idno => loadPieces().find(p => String(p.idno) === String(idno)) ?? null;
export const isPieceIdno = idno => getPiece(idno) !== null;

const count = (s, f) => s.split(f).length - 1;
const once = (xml, find, what) => {
  const n = count(xml, find);
  if (n !== 1) throw new Error(`piece ${what}: ${JSON.stringify(find.slice(0, 60))} matched ${n} times, expected exactly 1 - the parent TEI has moved under the piece record`);
};

// Parent TEI -> a self-contained TEI body holding only the piece.
// Order: (1) patches on the WHOLE parent (each find exactly once), (2) cut from the `from` pb through
// `endWords` (the text of the `to` band's last words; pieces end mid-<p>, so the end must be explicit),
// (3) drop the listed stray bare <pb/>s (they would sit AFTER endWords in the parent, so inside the cut
// only if the cut is widened), (4) wrap in <body><div1><head>..</head><p>..</p></div1></body>.
export function buildPieceXml(piece, parentXml, slicePatches = []) {
  if (piece.cut === 'div') return buildDivPiece(piece, parentXml, slicePatches);
  const w = piece.idno;
  let xml = parentXml;
  for (const p of piece.patches ?? []) {
    once(xml, p.find, `${w} patch ${p.col}`);
    xml = xml.replace(p.find, p.replace);
  }
  const fromTag = `<pb n="${piece.from}"/>`;
  once(xml, fromTag, `${w} from`);
  const a = xml.indexOf(fromTag);
  once(xml, piece.endWords, `${w} endWords`);
  const e = xml.indexOf(piece.endWords, a);
  if (e < 0) throw new Error(`piece ${w}: endWords not found after the from anchor`);
  let body = xml.slice(a, e + piece.endWords.length);
  if (!body.includes(`<pb n="${piece.to}"/>`)) throw new Error(`piece ${w}: the 'to' band ${piece.to} is not inside the slice`);
  for (const pb of piece.dropPb ?? []) {
    const tag = `<pb n="${pb}"/>`;
    // a stray bare marker normally falls just past the end; drop it from the slice if present, else
    // from the text immediately following the slice (kept honest: it must exist once in the parent)
    once(parentXml, tag, `${w} dropPb ${pb}`);
    body = body.split(tag).join('');
  }
  return `<TEI><text><body>\n<div1>\n<head>${piece.head}</head>\n<p>\n${body}\n</p>\n</div1>\n</body></text></TEI>\n`;
}

// cut: 'div' -- a whole Book (or other run of <div1>s) of the parent, taken VERBATIM with its own heads, sections and pbs
// (Eriugena E9, the five Books of 9177). The slice runs from `startAt` (or the first <body>) up to, not including, `endBefore`
// (or </body>); both strings must occur exactly once in the parent. Corrections live in data/tei-patches/<piece idno>.json and are
// applied to the SLICE, each find exactly once there. `speakers`: every turn that the parent leaves inside a paragraph gets a
// paragraph of its own (layout only: no word, column mark or note is touched, and that is checked).
function buildDivPiece(piece, parentXml, slicePatches) {
  const w = piece.idno;
  let a = parentXml.indexOf('<body>') + '<body>'.length, e = parentXml.lastIndexOf('</body>');
  if (piece.startAt) { once(parentXml, piece.startAt, `${w} startAt`); a = parentXml.indexOf(piece.startAt); }
  if (piece.endBefore) { once(parentXml, piece.endBefore, `${w} endBefore`); e = parentXml.indexOf(piece.endBefore); }
  if (!(a < e)) throw new Error(`piece ${w}: empty slice`);
  let body = parentXml.slice(a, e);
  for (const p of slicePatches) {
    once(body, p.find, `${w} patch ${p.col}`);
    body = body.replace(p.find, () => p.replace);
  }
  if (piece.speakers?.length) {
    const flat = s => s.replace(/<\/?p\b[^>]*>/g, '').replace(/\s+/g, ' ');
    const before = flat(body);
    const re = new RegExp(`((?:<pb n="[^"]*"/>\\s*)*)(?<![\\p{L}])(?=(?:${piece.speakers.join('|')})(?![\\p{L}]))`, 'gu');
    let turns = 0;
    body = body.replace(/<p\b[^>]*>[\s\S]*?<\/p>/g, para => {
      const open = para.match(/^<p\b[^>]*>/)[0];
      const inner = para.slice(open.length, -4);
      const out = inner.replace(re, (m, pbs, off) => {
        if (!inner.slice(0, off).replace(/<pb[^>]*>/g, '').trim()) return m; // the paragraph already opens here
        const head = inner.slice(0, off), depth = (head.match(/<(hi|foreign|note)\b/g) ?? []).length - (head.match(/<\/(hi|foreign|note)>/g) ?? []).length;
        if (depth) throw new Error(`piece ${w}: a speaker name inside inline markup near ${JSON.stringify(inner.slice(off, off + 60))}`);
        turns++;
        return `</p>\n<p>${pbs}`;
      });
      return open + out + '</p>';
    });
    if (flat(body).replace(/ /g, '') !== before.replace(/ /g, '')) throw new Error(`piece ${w}: splitting the speaker turns changed the text`);
    console.log(`piece ${w}: ${turns} speaker turn(s) given their own paragraph`);
  }
  return `<TEI><text><body>\n${body}\n</body></text></TEI>\n`;
}
