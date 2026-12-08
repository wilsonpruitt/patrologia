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
export function buildPieceXml(piece, parentXml) {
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
