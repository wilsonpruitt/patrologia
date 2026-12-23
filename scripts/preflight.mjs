#!/usr/bin/env node
// PREFLIGHT — the one command that must exit 0 before `cd site && npx vercel --prod`.
//
// Usage:
//   node scripts/preflight.mjs            # every standing gate
//   node scripts/preflight.mjs 9004 9001  # the same, plus verify-english on those works
//
// ⭐ WHY THIS EXISTS, AND WHY IT IS A SCRIPT AND NOT A CHECKLIST ITEM.
//
// Every gate below already existed. The deploy checklist in translation-runbook.md
// named them all. And the checklist still failed, twice, in the way checklists fail:
//
//   2026-08-05  build-cruces.mjs was simply MISSING from the list. A work page links
//               to /cruces/<series>/<vol>/<slug>/ whenever a cruces file exists, so
//               Glabas Sermon III went live with its apparatus link 404ing. The work
//               page was 200 and the landing page looked right. Nothing had a
//               non-zero exit code to give.
//   2026-09-02  the ship flags were written to the TEXT record instead of the WORK
//               record, where first-english.mjs actually reads them. Nothing failed:
//               /glossa asserts "Englished" from the built page and RECENT is an
//               explicit list, so the site looked correct over a wrong record.
//
// The lesson both times is the same one the badge bugs taught (see
// scripts/lib/first-english.mjs): **a step that is remembered is a step that is
// eventually forgotten, and a silent success is worse than a loud failure.** So the
// checklist collapses to one command, and every check below either exits non-zero or
// does not count.
//
// ⛔ This does NOT build. Run the builders first; preflight then checks their output.
// A check that quietly rebuilds what it is auditing cannot fail.

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { isOurs } from './lib/text-state.mjs';

const ROOT = path.join(import.meta.dirname, '..');
const argv = process.argv.slice(2);
const read = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));

const results = [];
const run = (name, fn) => {
  try { const note = fn(); results.push({ name, ok: true, note }); }
  catch (e) { results.push({ name, ok: false, note: String(e.message || e).trim() }); }
};
const sub = (script, args = []) => {
  try {
    execFileSync('node', [path.join(ROOT, 'scripts', script), ...args], { cwd: ROOT, stdio: 'pipe' });
    return true;
  } catch (e) {
    const out = [e.stdout?.toString(), e.stderr?.toString()].filter(Boolean).join('\n').trim();
    throw new Error(out.split('\n').filter(l => l.trim()).slice(-6).join('\n'));
  }
};

// 1. THE RATCHET. The backlog of markers standing on unread plates may fall, never
//    rise. A new work must ship already read. (Wilson, 2026-09-02.)
run('plate ratchet — no new work adds to the unread backlog', () => {
  sub('plate-gate.mjs', ['--ratchet']);
  const b = read('data/plate-backlog-baseline.json');
  return `ceiling ${b.total} across ${Object.keys(b.works).length} works, not exceeded`;
});

// 2. Every englished work has had the blind polarity read (runbook 4a). `sites: 0`
//    is a real result; never having looked is not.
run('polarity — every englished work read for the mechanism-5/negation class', () => {
  sub('polarity-record.mjs', ['--gate']);
  return 'all englished works have a record';
});

// 3. No marker reached a reader as literal bracket text. This script has earned its
//    place three times (PG pages 2026-08-01 and 2026-08-04, the asterisk [cn:] 2026-08-24).
run('rendered markers — nothing shipped as raw [brackets]', () => {
  sub('scan-raw-markers.mjs');
  return 'clean across the built pages';
});

// 3a. Every index page is at least as new as the newest work page. ⛔ THIS CHECK EXISTS
//     BECAUSE PREFLIGHT PASSED 6 OF 6 OVER A HALF-BUILT SITE. Shipping 8950 on 2026-09-05
//     meant remembering nine builders; three were run, the deploy went out, and the work was
//     live and correct at its own URL while being absent from /glossa. Check 4 below could not
//     see it — it asks whether a built page EXISTS, never whether the indexes that link to it
//     were regenerated — and no other check looks at an index at all. It was caught by grepping
//     the DEPLOYED html for the new work's slug, which is not a thing anyone remembers to do.
//     ⚑ mtime is the right instrument here and only here: preflight runs on a working tree
//     immediately after building, so a stale index really is an older file. Fix by running
//     `node scripts/build-site.mjs`, which is what this check is really asking for.
run('index freshness — no index older than the newest work page', () => {
  const newest = (dir, depth = 0) => {
    let t = 0;
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const q = path.join(dir, e.name);
      if (e.isDirectory() && depth < 3) t = Math.max(t, newest(q, depth + 1));
      else if (e.name === 'index.html') t = Math.max(t, fs.statSync(q).mtimeMs);
    }
    return t;
  };
  const worksDir = path.join(ROOT, 'site/pl');
  if (!fs.existsSync(worksDir)) return 'no built work pages yet';
  const newestWork = newest(worksDir);
  const INDEXES = ['index.html', 'glossa/index.html', 'authors/index.html', 'browse/index.html', 'scripture/index.html',
                   'latina/index.html', 'graeca/index.html', 'queue/index.html', 'sources/index.html'];
  const stale = INDEXES.filter(rel => {
    const q = path.join(ROOT, 'site', rel);
    return fs.existsSync(q) && fs.statSync(q).mtimeMs < newestWork - 1000;
  });
  if (stale.length) throw new Error(
    `these indexes are older than the newest work page and may not list it:\n  ${stale.join('\n  ')}\n` +
    `  fix: node scripts/build-site.mjs`);
  return `all ${INDEXES.length} indexes current`;
});

// 3b. Phase C word lookup: the global lookup layer (site/lex) must cover every shipped Latin
//     work. A work shipped after the last `build-lookup.py` run would still render, but its
//     words would answer "no analysis". Count AND mtime, same instrument as 3a.
run('word lookup — site/lex covers every shipped Latin work', () => {
  const man = path.join(ROOT, 'site/lex/manifest.json');
  if (!fs.existsSync(man)) throw new Error('site/lex/manifest.json missing; fix: ~/.venvs/collatinus-arm/bin/python scripts/build-lookup.py');
  const latDir = path.join(ROOT, 'src/latin');
  let works = 0, newest = 0;
  for (const d of fs.readdirSync(latDir, { withFileTypes: true })) {
    if (!d.isDirectory()) continue;
    // any chunk, not only 0000 (a first chunk can be a bare title line with no ⟦p⟧: 7748); same rule as build-lookup.py
    if (!fs.readdirSync(path.join(latDir, d.name)).some(f => /^\d{4}\.md$/.test(f) && fs.readFileSync(path.join(latDir, d.name, f), 'utf8').includes('⟦p'))) continue;
    works++;
    for (const f of fs.readdirSync(path.join(latDir, d.name))) newest = Math.max(newest, fs.statSync(path.join(latDir, d.name, f)).mtimeMs);
  }
  const m = JSON.parse(fs.readFileSync(man, 'utf8'));
  if (m.works !== works || fs.statSync(man).mtimeMs < newest - 1000) throw new Error(
    `lookup layer built over ${m.works} works, ${works} are shipped (or a chunk is newer than the layer)\n  fix: ~/.venvs/collatinus-arm/bin/python scripts/build-lookup.py`);
  return `${works} works, ${m.forms_n} forms, ${m.lemmas_n} lemmas`;
});

// 3c. Same for the Greek lookup layer (site/lexg), against src/greek works.
run('word lookup (Greek) — site/lexg covers every shipped Greek work', () => {
  const man = path.join(ROOT, 'site/lexg/manifest.json');
  if (!fs.existsSync(man)) throw new Error('site/lexg/manifest.json missing; fix: python3 scripts/build-lookup-grc.py');
  const gDir = path.join(ROOT, 'src/greek');
  let works = 0, newest = 0;
  for (const d of fs.readdirSync(gDir, { withFileTypes: true })) {
    if (!d.isDirectory()) continue;
    works++;
    for (const f of fs.readdirSync(path.join(gDir, d.name))) newest = Math.max(newest, fs.statSync(path.join(gDir, d.name, f)).mtimeMs);
  }
  const m = JSON.parse(fs.readFileSync(man, 'utf8'));
  if (m.works !== works || fs.statSync(man).mtimeMs < newest - 1000) throw new Error(
    `Greek lookup layer built over ${m.works} works, ${works} are shipped (or a chunk is newer than the layer)\n  fix: python3 scripts/build-lookup-grc.py`);
  return `${works} works, ${m.forms_n} forms, ${m.lemmas_n} lemmas`;
});

// 3d. Phase E2: the share-card function answers for a PL and a PG passage (og tags + PNG).
//     In-process only; Vercel bundling and the /q/ rewrites need a preview deploy to prove.
run('share card — /q/ handlers answer for a PL and a PG passage', () => {
  if (!fs.existsSync(path.join(ROOT, 'site/node_modules/@vercel/og'))) throw new Error('site/node_modules missing; fix: cd site && npm install');
  return execFileSync('node', [path.join(ROOT, 'scripts/check-quote-route.mjs')], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim();
});

// 4. Every englished work actually has a built page. Catches a work marked `ours`
//    whose page was never generated — invisible on the landing page, which lists
//    RECENT explicitly rather than deriving it.
run('built pages — every englished work has one', () => {
  const works = read('data/works.json');
  const missing = [];
  for (const w of works.works) {
    for (const t of w.texts ?? []) {
      if (!isOurs(w, t)) continue;
      if (String(t.volume ?? '') === '') continue;
      const slug = String(t.title).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      const p = path.join(ROOT, 'site/pl', String(t.volume), slug, 'index.html');
      if (!fs.existsSync(p)) missing.push(`${t.idno} ${t.title} → ${path.relative(ROOT, p)}`);
    }
  }
  if (missing.length) throw new Error(`no built page for:\n  ${missing.join('\n  ')}`);
  return 'all present';
});

// 4a. No DRAFT text on a shipped page. ⛔ 2026-12-07: the Maximus *Acta* went live with its About paragraph
//     opening «DRAFT (Wilson to read).» — the DRAFT prefix was removed from data/work-about.json after Wilson
//     approved it, but `build-site.mjs` was run WITHOUT the work key, so the work page was never regenerated, and
//     all 12 checks passed over it. A page of a work marked ours (or a page that names no work: landing, indexes)
//     fails on any DRAFT marker. A work not yet ours may carry its draft (it is awaiting Wilson's read); it passes,
//     but is NAMED here, because any deploy ships every page in site/.
run('no DRAFT text — nothing approved still reads as a draft', () => {
  const DRAFT = /DRAFT \(Wilson|DRAFT line|DRAFT \(Wilson to read\)/;
  const pgOurs = new Map(read('data/pg-works.json').works.map(w => [w.key, w.englishState === 'ours']));
  const plOurs = new Map();
  for (const w of read('data/works.json').works)
    for (const t of w.texts ?? []) plOurs.set(String(t.idno), isOurs(w, t));
  const bad = [], pending = [];
  const walk = dir => {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, e.name);
      if (e.isDirectory()) { walk(p); continue; }
      if (!e.name.endsWith('.html')) continue;
      const h = fs.readFileSync(p, 'utf8');
      if (!DRAFT.test(h)) continue;
      const pg = h.match(/<meta name="migne-pg-key" content="([^"]+)"/)?.[1];
      const pl = h.match(/<meta name="migne-idno" content="([^"]+)"/)?.[1];
      const ours = pg ? pgOurs.get(pg) : pl ? plOurs.get(pl) : undefined;
      const rel = path.relative(ROOT, p);
      if (ours === false) pending.push(rel); else bad.push(`${rel}${pg || pl ? ` (${pg || pl}, ours)` : ' (names no work)'}`);
    }
  };
  walk(path.join(ROOT, 'site'));
  if (bad.length) throw new Error(`DRAFT text on a shipped page — rebuild it with \`node scripts/build-site.mjs <key>\`:\n  ${bad.join('\n  ')}`);
  return pending.length ? `clean; ${pending.length} unshipped draft page(s) WILL deploy too: ${pending.join(', ')}` : 'clean';
});

// 5. THE 2026-08-05 FAILURE, made loud. A work page emits a link to its cruces page
//    whenever a cruces file exists; if build-cruces.mjs was not re-run, that link
//    404s while every other signal looks healthy.
run('cruces pages — every apparatus link has a page behind it', () => {
  const works = read('data/works.json');
  const missing = [];
  for (const w of works.works) {
    for (const t of w.texts ?? []) {
      if (!isOurs(w, t)) continue;
      const src = path.join(ROOT, 'src/english', String(t.idno));
      if (!fs.existsSync(src)) continue;
      const hasCruces = fs.readdirSync(src).some(f => /^cruces.*\.md$/.test(f));
      if (!hasCruces || String(t.volume ?? '') === '') continue;
      const slug = String(t.title).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      const p = path.join(ROOT, 'site/cruces/pl', String(t.volume), slug, 'index.html');
      if (!fs.existsSync(p)) missing.push(`${t.idno} ${t.title} → ${path.relative(ROOT, p)}  (run build-cruces.mjs)`);
    }
  }
  // PG works are not in works.json: they are keyed by directory name under src/english, and
  // data/index/pg/<key>.json (written by index-work-pg.mjs) carries the volume + slug. This
  // half was MISSING until 2026-11-04, which is how Dorotheus *Doctrinae* passed with no
  // cruces page (2026-10-27).
  let pg = 0;
  for (const key of fs.readdirSync(path.join(ROOT, 'src/english'))) {
    if (/^\d+$/.test(key)) continue;
    const src = path.join(ROOT, 'src/english', key);
    if (!fs.statSync(src).isDirectory() || !fs.readdirSync(src).some(f => /^cruces.*\.md$/.test(f))) continue;
    const idx = path.join(ROOT, 'data/index/pg', `${key}.json`);
    if (!fs.existsSync(idx)) { missing.push(`${key} → no data/index/pg/${key}.json  (run index-work-pg.mjs)`); continue; }
    const { volume, slug } = JSON.parse(fs.readFileSync(idx, 'utf8'));
    const p = path.join(ROOT, 'site/cruces/pg', String(volume), slug, 'index.html');
    pg++;
    if (!fs.existsSync(p)) missing.push(`${key} → ${path.relative(ROOT, p)}  (run build-cruces.mjs)`);
  }
  if (missing.length) throw new Error(`apparatus link would 404 for:\n  ${missing.join('\n  ')}`);
  return `all present (incl. ${pg} PG)`;
});

// 6. THE 2026-09-02 FAILURE, made loud. first-english.mjs reads work-level
//    `translation`; a ship flag written to the TEXT record is read by nothing.
//    (The one sanctioned text-level exception is a FLAT `englishState` / `badgeNew` on the
//    text entry — see scripts/lib/text-state.mjs. A nested `t.translation` is still stray.)
run('ship flags — translation lives on the WORK record, not the text', () => {
  const works = read('data/works.json');
  const stray = [];
  for (const w of works.works) {
    for (const t of w.texts ?? []) {
      if (t.translation && Object.keys(t.translation).length) {
        stray.push(`${t.idno} ${t.title} — text-level translation: ${JSON.stringify(t.translation).slice(0, 90)}`);
      }
    }
  }
  if (stray.length) {
    throw new Error(`translation written where nothing reads it:\n  ${stray.join('\n  ')}\n  Move it to the WORK record — first-english.mjs reads wk.translation.`);
  }
  return 'no stray text-level records';
});

// 6b. PLATE FIGURES (data/plate-figures/<idno>.tsv; data/briefs/BOETHIUS-A8-BRIEF.md). A figure that was specced, traced
//     and gate-green can still be absent from the page: the injector skips an anchor it cannot place, and the page copies
//     only the traces it uses. So for every work with figure rows that HAS been chunked: each row must be a [fig:] in the
//     Latin chunks, have its trace (or table), and — where the work's page is built — have that trace beside the page.
//     A work with no tsv is not looked at at all.
run('plate figures — every figure row is in its chunks, traced, and beside its page', () => {
  const dir = path.join(ROOT, 'data/plate-figures');
  if (!fs.existsSync(dir)) return 'no figure rows';
  const bad = []; let figs = 0, works = 0;
  for (const f of fs.readdirSync(dir).filter(f => /^[0-9]+\.tsv$/.test(f))) {
    const idno = f.replace('.tsv', '');
    const ids = fs.readFileSync(path.join(dir, f), 'utf8').split('\n').filter(l => l.trim() && !l.startsWith('#')).slice(1)
      .map(l => l.split('\t')[0].trim()).filter(Boolean);
    const latDir = path.join(ROOT, 'src/latin', idno);
    if (!fs.existsSync(latDir)) continue;                       // prepared but not chunked yet: a to-do, not a defect
    works++;
    const latin = fs.readdirSync(latDir).filter(x => /^\d{4}\.md$/.test(x)).map(x => fs.readFileSync(path.join(latDir, x), 'utf8')).join('\n');
    let page = null;
    const mf = path.join(latDir, 'manifest.json');
    if (fs.existsSync(mf)) {
      const m = JSON.parse(fs.readFileSync(mf, 'utf8'));
      const slug = String(m.title).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      const p = path.join(ROOT, 'site/pl', String(m.volume), slug);
      if (fs.existsSync(path.join(p, 'index.html'))) page = p;
    }
    const sgf = path.join(dir, `${idno}.signs.tsv`);               // the inline musical signs of the same work
    for (const id of !fs.existsSync(sgf) ? [] : fs.readFileSync(sgf, 'utf8').split('\n').filter(l => l.trim() && !l.startsWith('#')).slice(1).map(l => l.split('\t')[0].trim())) {
      if (!latin.includes(`[sg: ${id}]`)) bad.push(`${idno} ${id} — a sign in ${idno}.signs.tsv that no Latin chunk carries`);
      else if (!fs.existsSync(path.join(dir, idno, `${id}.svg`))) bad.push(`${idno} ${id} — sign without a trace`);
      else if (page && !fs.existsSync(path.join(page, 'fig', `${id}.svg`))) bad.push(`${idno} ${id} — sign not beside its built page (rebuild)`);
    }
    for (const id of ids) {
      figs++;
      if (!latin.includes(`[fig: ${id} |`)) { bad.push(`${idno} ${id} — in the tsv but not in the Latin chunks (the injector skipped it: re-chunk and read its warning)`); continue; }
      const svg = path.join(dir, idno, `${id}.svg`), tbl = path.join(dir, idno, `${id}.html`);
      if (!fs.existsSync(svg) && !fs.existsSync(tbl)) { bad.push(`${idno} ${id} — no trace (python3 scripts/trace-figure.py ${idno} ${id})`); continue; }
      // an English twin (<id>.en.html) must hold the same rows, the same cells per row and the same numerals as the Latin table
      const twin = path.join(dir, idno, `${id}.en.html`);
      if (fs.existsSync(twin)) {
        const shape = p => (fs.readFileSync(p, 'utf8').match(/<tr[\s\S]*?<\/tr>/g) || []).map(r => (r.match(/<t[dh][\s\S]*?<\/t[dh]>/g) || [])
          .map(c => (c.replace(/<[^>]+>/g, '').match(/\d+/g) || []).join(' ')).join('|')).join('\n');
        if (!fs.existsSync(tbl)) bad.push(`${idno} ${id} — has ${id}.en.html but no ${id}.html`);
        else if (shape(tbl) !== shape(twin)) bad.push(`${idno} ${id} — ${id}.en.html and ${id}.html differ in rows, cells or numerals`);
      }
      if (page && fs.existsSync(svg) && !fs.existsSync(path.join(page, 'fig', `${id}.svg`)))
        bad.push(`${idno} ${id} — its page is built but ${path.relative(ROOT, path.join(page, 'fig', `${id}.svg`))} is missing (rebuild: node scripts/build-work-page.mjs ${idno})`);
    }
  }
  if (bad.length) throw new Error(`figure rows without a figure on the page:\n  ${bad.join('\n  ')}`);
  return works ? `${figs} figures in ${works} work(s)` : 'no chunked work has figure rows';
});

// 6b-PG. PLATE FIGURES OF PG WORKS (data/plate-figures/<name>.tsv, <name> = the kt work name or the source key; data/briefs/PG-FIGURES.md).
//     Same question as 6b, asked of the Greek: every row must be a [fig:] in the work's Greek chunks AND (once the English exists) its English,
//     have its trace or table, and — where the page is built — have the trace beside the page. A tsv that names no PG work is a defect unless
//     the work is merely not set up yet (translate/<name>/ exists, no src/greek yet: a to-do). Numeric tsvs are 6b's.
run('plate figures (PG) — every figure row is in the Greek + English chunks, traced, and beside its page', () => {
  const dir = path.join(ROOT, 'data/plate-figures');
  if (!fs.existsSync(dir)) return 'no figure rows';
  const bad = []; let figs = 0, works = 0;
  const reg = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/pg-works.json'), 'utf8')).works;
  const kt = new Map([...fs.readFileSync(path.join(ROOT, 'scripts/kt-to-site.py'), 'utf8').matchAll(/^\s*'([a-z0-9-]+)':\s*dict\([^\n]*?\bkey='([^']+)'/gm)].map(m => [m[1], m[2]]));
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.tsv') && !/^[0-9]+\.[a-z]+\.tsv$/.test(f) && !/^[0-9]+\.tsv$/.test(f))) {
    const name = f.replace('.tsv', '');
    const ids = fs.readFileSync(path.join(dir, f), 'utf8').split('\n').filter(l => l.trim() && !l.startsWith('#')).slice(1)
      .map(l => l.split('\t')[0].trim()).filter(Boolean);
    const key = fs.existsSync(path.join(ROOT, 'src/greek', name)) ? name : kt.get(name);
    const grcDir = key ? path.join(ROOT, 'src/greek', key) : null;
    if (!grcDir || !fs.existsSync(grcDir)) {
      if (!fs.existsSync(path.join(ROOT, 'translate', name))) bad.push(`${name}.tsv — names no PG work (no src/greek/${name}, not in kt-to-site.py's CONF, no translate/${name}/)`);
      continue;                                                  // set up but not chunked yet: a to-do, not a defect
    }
    works++;
    const cat = d => fs.existsSync(d) ? fs.readdirSync(d).filter(x => /^\d{4}\.md$/.test(x)).map(x => fs.readFileSync(path.join(d, x), 'utf8')).join('\n') : null;
    const greek = cat(grcDir), english = cat(path.join(ROOT, 'src/english', key));
    let page = null;
    const w = reg.find(w => w.key === key), mf = path.join(grcDir, 'manifest.json');
    if (w && fs.existsSync(mf)) {
      const slug = w.slug ?? w.titleEn.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      const p = path.join(ROOT, 'site/pg', String(JSON.parse(fs.readFileSync(mf, 'utf8')).volume), slug);
      if (fs.existsSync(path.join(p, 'index.html'))) page = p;
    }
    for (const id of ids) {
      figs++;
      if (!greek.includes(`[fig: ${id} |`)) { bad.push(`${name} ${id} — in the tsv but not in the Greek chunks (the injector skipped it, or kt-to-site was not re-run: python3 scripts/kt-to-site.py ${name})`); continue; }
      if (english && !english.includes(`[fig: ${id} |`)) { bad.push(`${name} ${id} — in the Greek but not in the English chunks (the translator must mirror every [fig:])`); continue; }
      const svg = path.join(dir, name, `${id}.svg`), tbl = path.join(dir, name, `${id}.html`);
      if (!fs.existsSync(svg) && !fs.existsSync(tbl)) { bad.push(`${name} ${id} — no trace (python3 scripts/trace-figure.py ${name} ${id} --scan <pdf>)`); continue; }
      if (page && fs.existsSync(svg) && !fs.existsSync(path.join(page, 'fig', `${id}.svg`)))
        bad.push(`${name} ${id} — its page is built but ${path.relative(ROOT, path.join(page, 'fig', `${id}.svg`))} is missing (rebuild: node scripts/build-work-page-pg.mjs ${key})`);
    }
  }
  if (bad.length) throw new Error(`PG figure rows without a figure on the page:\n  ${bad.join('\n  ')}`);
  return works ? `${figs} figures in ${works} PG work(s)` : 'no chunked PG work has figure rows';
});

// 7. Optional: structural verify on the works named on the command line.
for (const idno of argv) {
  run(`verify-english ${idno}`, () => { sub('verify-english.mjs', [idno]); return 'columns/notes/sections aligned'; });
}

const pad = Math.max(...results.map(r => r.name.length));
console.log('');
for (const r of results) {
  console.log(`${r.ok ? '✓' : '⛔'} ${r.name.padEnd(pad)}  ${r.ok ? r.note : ''}`);
  if (!r.ok) console.log(`\n${r.note}\n`);
}
const failed = results.filter(r => !r.ok);
if (failed.length) {
  console.error(`\n⛔ PREFLIGHT FAILED — ${failed.length} of ${results.length}. Do not deploy.`);
  process.exit(1);
}
console.log(`\npreflight OK — ${results.length} checks. Clear to deploy.`);
