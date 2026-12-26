// writes the patched slice of piece 90031 (what chunk-work.mjs chunks) to raw/scans/victorine-d3/sweep-data/patched.xml
import fs from 'node:fs'; import path from 'node:path';
import { getPiece, buildPieceXml } from '../../../scripts/lib/pl-pieces.mjs';
const ROOT = '/Users/wilsonpruitt/patrologia';
const piece = getPiece('90031');
const pp = path.join(ROOT, 'data/tei-patches/90031.json');
const patches = fs.existsSync(pp) && !process.argv.includes('--raw') ? JSON.parse(fs.readFileSync(pp, 'utf8')).patches : [];
const xml = buildPieceXml(piece, fs.readFileSync(path.join(ROOT, 'sources/pl/tei/11093.xml'), 'utf8'), patches);
fs.writeFileSync(path.join(ROOT, 'raw/scans/victorine-d3/sweep-data', process.argv.includes('--raw') ? 'raw.xml' : 'patched.xml'), xml);
console.log(xml.length, patches.length);
