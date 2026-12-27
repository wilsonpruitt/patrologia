#!/usr/bin/env node
// The schools and figures (design approved by Wilson 2026-12-26). Without a flag it writes a preview to sketch/next/;
// with --live to site/, as the last step of build-site.mjs, since it reworks the landing that build-landing.mjs has just written.
// Preview: node scripts/preview-next.mjs  ->  http://127.0.0.1:8938/
import fs from 'node:fs'; import path from 'node:path';
import { EN, BIBLE, LADDER, CIRCLE, RANKS, FENCE, MEADOW, MAXG, MARGINS } from './lib/school-data.mjs';
import { header, footer, head as baseHead, esc } from './lib/chrome.mjs';
const ROOT = path.join(import.meta.dirname, '..'), LIVE = process.argv.includes('--live'), OUT = path.join(ROOT, LIVE ? 'site' : 'sketch/next');
const J = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const V = J('data/schools.json').victorines, bios = J('data/author-bios.json'), W = J('data/works.json').works;
const live = [...J('site/resolver-data.json').works];
// idno -> built page
const byId = {}; for (const w of live) { const h = fs.readFileSync(path.join(ROOT, 'site', w.path, 'index.html'), 'utf8').slice(0, 12000); const m = h.match(/name="migne-idno" content="(\d+)"/); if (m) byId[m[1]] = w; }
const reg = {}; for (const w of W) for (const t of w.texts) reg[t.idno] = { ...t, author: w.author };
const cite = w => `${w.series.toUpperCase()} ${w.vol}`;
const NAVX = h => h.replace(/<a href="\/authors\/"[^>]*>Authors<\/a>/, '<a href="/schools/">Schools</a>');
const page = (o, body) => baseHead(o).replace('</head>', `<link rel="stylesheet" href="/${LIVE ? 'schools' : 'next'}.css">\n</head>`) + `<body class="nx ${o.cls || ''}">\n` + NAVX(header(o.cur)) + body + footer() + `\n${o.js ? `<script>${o.js}</script>` : ''}</body></html>`;
const write = (p, s) => { const f = path.join(OUT, p); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, s); };

// ---------- the figures: each school is drawn from an image in its own books. One stroke weight, one accent. ----------
const S = (inner, label) => `<svg class="fig" viewBox="0 0 200 200" role="img" aria-label="${label}">${inner}</svg>`;
const FIG = {
  ark: S(`<rect x="62" y="10" width="76" height="180"/><rect x="71" y="26" width="58" height="148"/><rect x="80" y="42" width="40" height="116"/><path d="M93 10V190M107 10V190M62 93H138M62 107H138"/><rect class="hot" x="93" y="93" width="14" height="14"/><path d="M62 50h-14v20h14M138 50h14v20h-14M62 130h-14v20h14M138 130h14v20h-14"/>`, 'The plan of Noah’s ark, with nests on its outer wall'),
  five: S(`${[88, 71, 54, 37, 20].map(r => `<path d="M${100 - r} 150a${r} ${r} 0 0 1 ${2 * r} 0"/>`).join('')}<path d="M8 150H192M100 150V54"/><circle class="hot" cx="100" cy="150" r="4.5"/>`, 'Five divisions gathered into one point'),
  triads: S(`<circle class="hot" cx="100" cy="22" r="5"/>${[0, 1, 2].map(i => [0, 1, 2].map(j => { const y = 58 + i * 48 + j * 13, r = 26 + i * 24 + j * 6; return `<path d="M${100 - r} ${y + 10}Q100 ${y - 10} ${100 + r} ${y + 10}"/>`; }).join('')).join('')}`, 'Nine orders in three threes, under one light'),
  circle: S(`<circle cx="100" cy="100" r="78"/><path d="M100 22V178M22 100H178"/><path d="M152.6 35.3L155.2 44.8L145.5 42.4M47.4 164.7L44.8 155.2L54.5 157.6"/><circle class="hot" cx="100" cy="22" r="5"/><circle cx="178" cy="100" r="4"/><circle cx="100" cy="178" r="4"/><circle cx="22" cy="100" r="4"/>`, 'A circle that goes out and comes back, in four parts'),
  ladder: S(`<path d="M80 34V166M120 34V166${[50, 68, 86, 104, 122, 140, 156].map(y => `M80 ${y}H120`).join('')}"/><text x="100" y="26" class="gk hott">Θ</text><text x="100" y="192" class="gk">Π</text><path d="M80 34C58 60 46 110 34 180M120 34C142 60 154 110 166 180"/>`, 'The ladder on Philosophy’s robe, from Pi up to Theta'),
  gloss: S(`<rect x="24" y="14" width="152" height="172"/><path d="M72 46H128M72 62H128M72 78H128M72 94H128M72 110H128M72 126H128" class="heavy"/>${Array.from({ length: 20 }, (_, i) => `<path d="M34 ${24 + i * 8}H62M138 ${24 + i * 8}H166"/>`).join('')}<path d="M72 24H128M72 32H128M72 146H128M72 154H128M72 162H128M72 170H128"/><path class="hotl" d="M72 40h10v12h-10z"/>`, 'A page of the Gloss: Scripture in the middle, voices around it'),
  garden: S(`<rect x="26" y="26" width="148" height="148"/><rect x="34" y="34" width="132" height="132"/><circle cx="100" cy="100" r="17"/><circle class="hot" cx="100" cy="100" r="5"/>${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<g transform="rotate(${a} 100 100)"><path d="M100 78V52M100 62q-9-3-9-12q9 1 9 10q0-9 9-10q0 9-9 12"/></g>`).join('')}`, 'The enclosed garden with its fountain'),
  meadow: S(`<path d="M14 172H186"/>${[[30, 96], [52, 60], [76, 108], [100, 44], [124, 88], [148, 58], [170, 104]].map(([x, y], i) => `<path d="M${x} 172V${y + 8}M${x} ${y + 50}q-10-2-11-13"/><circle cx="${x}" cy="${y}" r="7" ${i === 3 ? 'class="hot"' : ''}/>${[0, 72, 144, 216, 288].map(a => `<path transform="rotate(${a} ${x} ${y})" d="M${x} ${y - 7}v-7"/>`).join('')}`).join('')}`, 'A meadow in flower'),
};

const auth = n => live.filter(w => w.author === n), slug = r => live.filter(w => r.test(w.path));
const SCH = [
  { k: 'victorines', fig: 'ark', n: 'The Victorines', p: 'Paris, twelfth century', who: 'Hugh, Richard, Adam, Walter, the abbots', src: 'Hugh drew Noah’s ark as a map of the Church.', works: live.filter(w => /of Saint Victor$|Hugone/.test(w.author)) },
  { k: 'maximus', fig: 'five', n: 'Maximus the Confessor', p: 'Constantinople, Africa, exile; c. 580 – 662', who: 'Maximus, with the acts of his trial', src: 'Five divisions run through all things, and man was made to heal them.', works: MAXG.flatMap(g => g[1]).map(k => live.find(w => w.path === `/${k}/`)) },
  { k: 'dionysius', fig: 'triads', n: 'Dionysius and his readers', p: 'Syria, then everywhere', who: 'The Areopagite, Eriugena, Hugh', src: 'Nine orders of angels, in three threes.', works: RANKS.flatMap(r => r.w).map(k => live.find(w => w.path === `/${k}/`)) },
  { k: 'eriugena', fig: 'circle', n: 'John Scottus Eriugena', p: 'The court of Charles the Bald, ninth century', who: 'Eriugena and the books once given to him', src: 'Nature goes out from God in four forms, and returns.', works: live.filter(w => /Eriugena|Thomas Gale/.test(w.author)) },
  { k: 'boethius', fig: 'ladder', n: 'Boethius', p: 'Ravenna and Pavia, d. 524', who: 'The arts, the logic, the prison', src: 'Philosophy’s robe has a ladder woven into it.', works: auth('Boethius') },
  { k: 'gloss', fig: 'gloss', n: 'The Ordinary Gloss', p: 'Laon, twelfth century', who: 'Anselm of Laon and his school, with Lyra', src: 'Scripture in the middle of the page, the Fathers around it.', works: live.filter(w => /^Anselm of Laon|Lyra|Burgos|Douai/.test(w.author) || /pl\/114\/expositio/.test(w.path)) },
  { k: 'song', fig: 'garden', n: 'Readers of the Song of Songs', p: 'Six centuries', who: 'Justus, Alcuin, Haimo, Wolbero, Philip, and more', src: '“A garden enclosed, a fountain sealed.”', works: FENCE.map(f => live.find(w => w.path === `/${f[0]}/`)) },
  { k: 'desert', fig: 'meadow', n: 'Palestine and the desert', p: 'Jerusalem, Gaza, Mar Saba; fifth to seventh centuries', who: 'Lucian, Hesychius, Dorotheus, Moschus, Sophronius, Antiochus', src: 'John Moschus called his book of monks the Meadow.', works: live.filter(w => /Dorotheus|Moschus|Sophronius|Antiochus|Procopius|Hesychius of Jerusalem|Caphargamala|Caphamargalae|Avitus of Braga|Avitus presbyter/.test(w.author)) },
];

// ---------- landing: hero, resolver and shelf stay as they are; the stream goes ----------
let L = fs.readFileSync(path.join(ROOT, 'site/index.html'), 'utf8');
const a = L.indexOf('<section class="recent"'), b = L.indexOf('<section class="support"');
const latest = (L.slice(a, b).match(/<li>[\s\S]*?<\/li>/g) || []).slice(0, 3).map(x => x.match(/<a href="([^"]+)">([\s\S]*?)<\/a>/)).map(m => `<a href="${m[1]}">${m[2].replace(/^.*?, (?=<i>)/, '')}</a>`);
const frieze = SCH.map(s => `<li><a href="/schools/${s.k}/">${FIG[s.fig]}<span class="n">${s.n}</span><span class="c">${s.works.length} works</span></a></li>`).join('\n');
L = L.slice(0, a) + `<section class="frieze" aria-labelledby="fz"><div class="fz-head"><h2 id="fz">Or come in by a school</h2><p>Each one is drawn from an image in its own books.</p></div><ul>${frieze}</ul>
<p class="fz-more"><a href="/schools/">All schools and figures</a><span class="latest">Newest in English: ${latest.join('; ')}. <a href="/browse/">All ${live.length} works</a></span></p></section>\n` + L.slice(b);
L = NAVX(L.replace('</head>', `<link rel="stylesheet" href="/${LIVE ? 'schools' : 'next'}.css">\n</head>`)).replace('<body>', '<body class="nx">');
if (a > 0 && b > a) write('index.html', L); else if (LIVE) console.log('landing already carries the schools: left as it is'); else throw new Error('site/index.html has no "recent" section: run build-landing.mjs first, or preview from a fresh build');

// ---------- schools index ----------
const names = {}; for (const w of live) (names[w.author] ??= []).push(w);
write('schools/index.html', page({ title: 'Schools and Figures — Migne', description: 'Find the Fathers by who they were and whom they learned from, not only by volume.', path: '/schools/', cur: 'schools' }, `
<main class="sx"><header class="sx-h"><h1>Schools and figures</h1><p>Migne filed his authors by date of death. Here they stand with the people they learned from and argued with.</p></header>
<ol class="sx-l">${SCH.map(s => `<li><a class="f" href="/schools/${s.k}/" tabindex="-1" aria-hidden="true">${FIG[s.fig]}</a><div><h2><a href="/schools/${s.k}/">${s.n}</a></h2><p class="pl">${s.p}</p><p>${s.who}.</p><p class="im">${s.src}</p><p class="ct">${s.works.length} works in English</p></div></li>`).join('')}</ol>
<section class="az"><h2>Every figure, A to Z</h2><ul>${Object.keys(names).sort((x, y) => x.localeCompare(y)).map(n => `<li><a href="/authors/">${esc(n)}</a> <span>${names[n].length}</span></li>`).join('')}</ul></section></main>`));

// ---------- shared pieces ----------
const KEY = w => w.path.slice(1, -1), byKey = Object.fromEntries(live.map(w => [KEY(w), w]));
const VEN = Object.fromEntries(V.figures.flatMap(f => Object.values(f.rooms).flat()).concat(V.nests.map(n => [n.id, n.en]), [['11517', 'Letters'], ['11513', 'Letters'], ['11516', 'Letters'], ['11518', 'Letters']]).filter(x => byId[x[0]]).map(x => [KEY(byId[x[0]]), x[1]]));
const en = w => EN[KEY(w)] || VEN[KEY(w)] || w.title;
const A_ = (k, t) => { const w = byKey[k]; if (!w) throw new Error('not live: ' + k); return `<a href="${w.path}" title="${esc(w.title)}, ${cite(w)}">${t || en(w)}</a>`; };
const NAME = { 'Auctor incertus': 'Anonymous', 'Auctor incertus (ex Hugone de S. Victore)': 'A Compiler from Hugh of Saint Victor', 'Gilbertus Foliot': 'Gilbert Foliot', 'Antiochus Monachus (Antiochus of the Laura of Saint Sabas)': 'Antiochus of Mar Saba' };
// a biography written for one work's page may speak of “this piece”; that sentence is dropped where no piece is in view
const life = t => t.split(/(?<=[.!?])\s+(?=[A-Z])/).filter(x => !/\b([Tt]his (piece|text|extract|commentary|compendious|translation|work|book|two-book|letter)|the present work|the dedication here)\b/.test(x) || /known of him beyond/.test(x)).join(' ');
const dispName = n => NAME[n] || n.replace(/ \([^)]*\)$/, m => /\?|ex /.test(m) ? m : '');
const fslug = n => dispName(n).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const BIO2 = { 'Angelomus of Luxeuil': { latin: 'Angelomus Luxovensis', dates: 'fl. c. 830s – 850s', bio: 'Benedictine monk of Luxeuil Abbey in Burgundy under the Carolingian emperor Lothair I, to whom his commentaries on the Song of Songs, on Genesis and on the Books of Kings are all dedicated. Little is known of his life outside these works.' }, 'Gilbert Foliot': { dates: 'd. 1187', bio: 'Bishop of Hereford and then of London, and the most formidable of Thomas Becket’s opponents: he argued the king’s case against him and was excommunicated for it.' }, 'Antiochus of Mar Saba': { bio: 'Monk of the Great Laura of Saint Sabas in the Judaean desert. Eustathius, an abbot in Galatia who had been driven from his home, asked him for an abridgement of Scripture that he could carry, and Antiochus wrote him the Pandectes.' }, 'A Compiler from Hugh of Saint Victor': { bio: 'Someone who copied out Hugh’s definitions and put them in a new order. When this was done is disputed.' } };
const bioOf = n => BIO2[dispName(n)] || Object.values(bios).find(b => b && b.displayName === dispName(n) && b.bio && !/^DRAFT/.test(b.bio));
const li = k => { const w = byKey[k]; return `<li>${A_(k)}<span class="la">${esc(w.title)}, ${cite(w)}</span></li>`; };
const school = (s, o) => write(`schools/${s.k}/index.html`, page({ title: `${s.n} — Migne`, description: o.d, path: `/schools/${s.k}/`, cur: 'schools', cls: 'pg-' + s.k }, `
<main class="mp"><header class="mh"><h1>${s.n}</h1><div class="ld">${o.lead}</div><p class="key"><b>The figure.</b> ${o.key}</p></header>
${o.map}${o.after || ''}</main>`));
const sch = Object.fromEntries(SCH.map(s => [s.k, s]));
const cell = (k, x = '') => `<li>${A_(k)}${x}</li>`;

// Maximus: the five divisions, labelled as he labels them
const DIV = [['uncreated', 'created'], ['understood', 'sensed'], ['heaven', 'earth'], ['paradise', 'the inhabited world'], ['male', 'female']];
school(sch.maximus, { d: 'Maximus the Confessor in English: the Ambigua, the Questions to Thalassius, the ascetic works, the controversy and the trial.', lead: `<p>${bios['Maximus Confessor'].bio.split(' In the Latin Patrology')[0]}</p>`,
  key: `Everything that exists, Maximus says, is divided five times over. Man was brought in last “as a kind of most binding workshop of the wholes”, to join what is divided. <a href="/pg/91/ambigua/#c1305">Ambigua, PG 91, 1305</a>`,
  map: `<div class="five">${DIV.reduceRight((inner, [l, r], i) => `<div class="dv d${i + 1}"><span>${l}</span>${inner}<span>${r}</span></div>`, '<b>man</b>')}</div>`,
  after: `<div class="cols">${MAXG.map(([t, ks]) => `<section><h2>${t}</h2><ul class="wl">${ks.map(li).join('')}</ul></section>`).join('')}</div><p class="note">Printed with his works but later than he is: the anonymous Life, and three hymns by Maximus Margunius, a Cretan bishop who died in 1602.</p>` });

// Boethius: the ladder on the robe, and the scraps torn off it
school(sch.boethius, { d: 'Boethius in English: the Consolation, the arts, the logic, the theological tracts, and the works wrongly printed as his.', lead: `<p>${life(bios.Boetius.bio)}</p>`,
  key: `Philosophy comes to him in prison in a robe she wove herself. Π is on the hem and Θ at the neck, practice and contemplation, with a ladder between. But “the hands of certain violent men had torn this same garment, and had carried off the little parts which each one could.” The works that are not his, or may not be, lie where the scraps fell. <a href="/pl/63/de-consolatione-philosophiae/#c589a">PL 63, 589A</a>`,
  map: `<div class="ladder"><p class="gk">Θ</p><ol>${LADDER.rungs.map(r => `<li class="${r.big ? 'big' : ''}"><h2>${r.t}</h2><div><ul>${r.w.map(k => cell(k)).join('')}</ul><p>${r.n}</p></div></li>`).join('')}</ol><p class="gk">Π</p></div>
<section class="scraps"><h2>The scraps</h2><p>Eight texts that Migne prints under his name.</p><ul>${LADDER.scraps.map(x => `<li><p class="tg">${x.tag}</p><h3>${A_(x.w)}</h3><p>${x.n}</p></li>`).join('')}</ul></section>` });

// Eriugena: going out and coming back
const qt = q => `<li class="q-${q.p}"><h2>${A_(q.w)}</h2><p class="f">${q.f}</p><p>${q.n}</p></li>`;
school(sch.eriugena, { d: 'John Scottus Eriugena in English: the five books of the Periphyseon, the translations from Greek, the commentaries on John and Dionysius.', lead: `<p>${bios['Joannes Scotus Erigena'].bio}</p>`,
  key: `His great book, the Periphyseon, divides nature into four and lets it travel: out from God, into its causes, into the world, and home. The five books stand at the points of that journey. ${A_(CIRCLE.quarters[0].w, 'It begins here')}.`,
  map: `<div class="round"><svg viewBox="0 0 600 600" aria-hidden="true"><path d="M407.1 34.8A286 286 0 0 1 577.5 230.8M577.5 369.2A286 286 0 0 1 407.1 565.2M192.9 565.2A286 286 0 0 1 22.5 369.2M22.5 230.8A286 286 0 0 1 192.9 34.8M507.7 89.2L512.5 108.6M493.7 101.8L512.5 108.6M534.5 480.5L515.8 487.6M520.3 468.1L515.8 487.6M88.7 507.1L84.2 487.6M102.8 494.8L84.2 487.6M68.7 115.5L87.5 108.6M82.6 128.0L87.5 108.6"/></svg><ul>${CIRCLE.quarters.map(qt).join('')}<li class="q-c"><h2>${A_(CIRCLE.turn.w)}</h2><p>${CIRCLE.turn.n}</p></li></ul></div>`,
  after: `<div class="cols">${CIRCLE.groups.map(([t, ks]) => `<section><h2>${t}</h2><ul class="wl">${ks.map(li).join('')}</ul></section>`).join('')}</div><p class="note">The commentary on the Mystical Theology rests on one fourteenth-century manuscript, whose title is the only witness that it is his.</p>` });

// Dionysius: three ranks, the light handed down
school(sch.dionysius, { d: 'The Areopagite in English with his interpreters: Maximus, Eriugena and Hugh of Saint Victor.', lead: `<p>${bios['Pseudo-Dionysius Areopagita']?.bio || Object.values(bios).find(b => b?.displayName === 'Pseudo-Dionysius the Areopagite').bio}</p>`,
  key: `In his heaven nine orders of angels stand in three ranks, and each rank hands down to the next the light it has received. His books travelled the same way.`,
  map: `<ol class="ranks">${RANKS.map(r => `<li><svg viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 58Q500 -46 1000 58"/><path d="M0 58Q500 -24 1000 58"/><path d="M0 58Q500 -2 1000 58"/></svg><h2>${r.t}</h2><p>${r.n}</p><ul>${r.w.map(k => { const w = byKey[k]; return `<li>${A_(k)}${/^Pseudo-D/.test(w.author) ? '' : `<span class="la">${esc(dispName(w.author))}</span>`}</li>`; }).join('')}</ul></li>`).join('')}</ol>` });

// The Gloss: its own page
const ot = Object.keys(BIBLE), firstNT = ot.indexOf('evangelium-secundum-matthaeum'), gl = s => byKey['pl/113/' + s] ? 'pl/113/' + s : 'pl/114/' + s;
const books = l => `<ul>${l.map(s => `<li>${A_(gl(s), BIBLE[s].replace(/^(\d) /, '$1\u00a0'))}</li>`).join('')}</ul>`, mg = m => m.map(([t, ks]) => `<section><h3>${t}</h3><ul>${ks.map(k => cell(k)).join('')}</ul></section>`).join('');
school(sch.gloss, { d: 'The Glossa ordinaria in English, book by book, with the prologues of Nicholas of Lyra and Paul of Burgos.', lead: `<p>${Object.values(bios).find(b => b?.displayName === 'Anselm of Laon and his school').bio}</p>`,
  key: `A page of the Gloss keeps Scripture in the middle, in large letters, and lets the commentators crowd the margins. So does this one.`,
  map: `<div class="glp"><aside class="gl-l">${mg(MARGINS.left)}</aside><div class="gl-c"><h2>The Old Testament</h2>${books(ot.slice(0, firstNT))}<h2>The New Testament</h2>${books(ot.slice(firstNT))}</div><aside class="gl-r">${mg(MARGINS.right)}</aside></div>` });

// The Song: an enclosed garden
const fence = FENCE.map(([k, t, d]) => `<li><a href="${byKey[k].path}" title="${esc(byKey[k].title)}, ${cite(byKey[k])}"><b>${t}</b><span>${d}</span></a></li>`);
school(sch.song, { d: 'Seventeen commentaries on the Song of Songs in English, from Ambrose to Gilbert Foliot.', lead: `<p>No book of the Bible was explained more eagerly. Bishops, abbots and schoolmasters read the same eight chapters and heard the Church, the soul, or Mary answering her bridegroom. Seventeen of their books are here, in the order they were written as nearly as we can tell.</p>`,
  key: `“A garden enclosed, my sister, my bride, a garden enclosed, a fountain sealed.” The readers stand along the wall. Begin at the gate and walk around it.`,
  map: `<div class="garden"><ol><li class="gate"><span>The gate</span></li>${fence.join('')}</ol><div class="font">${FIG.garden}<p>Song 4:12</p></div></div>` });

// Palestine: the Meadow
school(sch.desert, { d: 'Lucian of Caphargamala, Hesychius of Jerusalem, Dorotheus of Gaza, John Moschus, Sophronius of Jerusalem and Antiochus of Mar Saba in English.', lead: `<p>In December 415 a village priest near Jerusalem announced that he had found the tomb of Stephen, and he wrote to all the churches about it. In the century and a half before the Arab conquest the hills between Gaza and the Jordan were full of monks. They kept infirmaries, walked great distances to hear one sentence from an old man, and wrote it down.</p>`,
  key: `John Moschus named his book after “the sight of meadows in spring”, where roses, lilies and violets each hold the passer-by in their own way.`,
  map: `<ul class="meadow">${MEADOW.map(([k, t, d, n, h], i) => `<li style="--h:${h}"><div class="fl"><svg viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="9" ${k === 'pg/87/pratum-spirituale' ? 'class="hot"' : ''}/>${[...Array(5 + i)].map((_, j) => `<ellipse cx="40" cy="17" rx="6.5" ry="13" transform="rotate(${360 / (5 + i) * j} 40 40)"/>`).join('')}</svg><i></i></div><h2>${A_(k)}</h2><p class="la">${t}${d ? `, ${d}` : ''}</p><p>${n}</p></li>`).join('')}</ul><p class="note">Sophronius was also the teacher and ally of <a href="/schools/maximus/">Maximus the Confessor</a>. Of the three pieces printed under Procopius, only the praise of Anastasius is his. Lucian’s letter went west with <a href="/pl/41/epistola-ad-palchonium/">a covering letter by Avitus</a>, who put it into Latin.</p>` });

// ---------- one page for each figure ----------
const about = J('data/work-about.json');
const idOf = w => { const h = fs.readFileSync(path.join(ROOT, 'site', w.path, 'index.html'), 'utf8').slice(0, 12000); const m = h.match(/name="migne-(idno|pg-key)" content="([^"]+)"/); return m ? (m[1] === 'idno' ? m[2] : 'pg:' + m[2]) : ''; };
const first = t => { const s = (t || '').replace(/<[^>]+>/g, '').trim(); if (!s || /^DRAFT/.test(s)) return ''; const m = s.match(/^.{25,260}?[.!?](?=\s|$)/); return m ? m[0] : ''; };
const figs = new Map(); for (const w of live) { const n = dispName(w.author); if (!figs.has(n)) figs.set(n, []); figs.get(n).push(w); }
for (const [n, ws] of figs) {
  const b = bioOf(n), ss = SCH.filter(s => ws.some(w => s.works.includes(w)));
  ws.sort((x, y) => x.series.localeCompare(y.series) || x.vol - y.vol || x.colFirst - y.colFirst);
  write(`figures/${fslug(n)}/index.html`, page({ title: `${esc(n)} — Migne`, description: `${esc(n)}: life, and every work in English on this site.`, path: `/figures/${fslug(n)}/`, cur: 'schools' }, `
<main class="fg"><header><h1>${esc(n)}</h1>${b?.latin && b.latin !== n && !/incertus/.test(b.latin) || b?.dates ? `<p class="pl">${[b.latin !== n && !/incertus/.test(b.latin || '') ? `<i>${esc(b.latin || '')}</i>` : '', b.dates].filter(Boolean).join(', ')}</p>` : ''}${b ? `<p class="ld">${life(b.bio)}</p>` : ''}
${ss.length ? `<p class="co">Find ${/^(The|Various|Anonymous)/.test(n) ? 'these' : 'the works'} on the map: ${ss.map(s => `<a href="/schools/${s.k}/">${FIG[s.fig]}<span>${s.n}</span></a>`).join('')}</p>` : ''}</header>
<ul>${ws.map(w => { const f = first(about[idOf(w)]); return `<li><h2><a href="${w.path}">${en(w)}</a></h2><p class="la"><i>${esc(w.title)}</i>, ${cite(w)}</p>${f ? `<p>${f}</p>` : ''}</li>`; }).join('')}</ul></main>`));
}
{ const f = path.join(OUT, 'schools/index.html'); let h = fs.readFileSync(f, 'utf8'); const i = h.indexOf('<section class="az">'), j = h.indexOf('</section>', i);
  h = h.slice(0, i) + `<section class="az" id="figures"><h2>Every figure, A to Z</h2><ul>${[...figs.keys()].sort((x, y) => x.localeCompare(y)).map(n => `<li><a href="/figures/${fslug(n)}/">${esc(n)}</a> <span>${figs.get(n).length}</span></li>`).join('')}</ul>` + h.slice(j); fs.writeFileSync(f, h); }
if (new Set([...figs.keys()].map(fslug)).size !== figs.size) throw new Error('two figures share a page');
console.log('figures', figs.size, '| no biography:', [...figs.keys()].filter(n => !bioOf(n)));
const noEn = live.filter(w => en(w) === w.title); if (noEn.length) console.log('no English title:', noEn.map(KEY));

// ---------- the Victorines: the ark ----------
const link = (id, en, sz) => { const w = byId[id], r = reg[id]; const la = r?.title.replace(/ \(Liber exc.*/, '') || ''; const lab = `<span class="en">${en}</span>`; const sub = `${la}${r ? ` · PL ${r.volume} · ${r.words.toLocaleString('en-US')} words` : ''}`; return w ? `<li class="z${sz}" data-w="${id}"><a href="${w.path}" title="${esc(sub)}">${lab}</a></li>` : `<li class="z${sz} no" data-w="${id}" title="${esc(sub)}">${lab}</li>`; };
const chamber = f => { const rooms = Object.entries(f.rooms); return `<article class="ch ${f.side}${f.empty ? ' empty' : ''}" id="${f.id}" data-w="${f.id}"><header><h2>${f.empty ? f.name : `<a href="/figures/${f.name.toLowerCase()}-of-saint-victor/">${f.name}</a>`} <small>${f.of}</small></h2>${f.dates ? `<p class="dt">${f.dates}</p>` : ''}<p class="ln">${f.line}</p></header><div class="rooms r${rooms.length}">${rooms.map(([t, ws]) => `<section><h3>${t}</h3><ul>${ws.map(w => link(...w)).join('')}</ul></section>`).join('')}</div></article>`; };
const nest = n => { const w = byId[n.id]; return `<li class="nest ${n.state}" data-w="${n.id}"><p class="tg">${n.tag}</p><h3>${w ? `<a href="${w.path}"><span class="en">${n.en}</span></a>` : `<span class="en">${n.en}</span>`}</h3><p>${n.now}</p>${w ? '' : `<p class="nt">Not yet in English here</p>`}</li>`; };
const nests = (at, side) => `<ul class="nests ${side}" aria-label="Disputed texts printed near ${at}">${V.nests.filter(n => n.at === at && n.side === side).map(nest).join('')}</ul>`;
const F = Object.fromEntries(V.figures.map(f => [f.id, f])), B = V.band.map(x => { const w = x.id && byId[x.id]; return `<li>${x.y ? `<b>${x.y}</b>` : ''}${w ? `<a href="${w.path}">${x.t}</a>` : x.t}</li>`; });
const nWorks = SCH[0].works.length;
const cubit = `<svg class="cubit" viewBox="0 0 100 100" role="img" aria-label="The center of Hugh’s drawing: a golden cross in a square, flame above and sapphire below"><rect width="100" height="100" fill="#4E2447"/><rect x="7" y="7" width="86" height="86" fill="#2C5A43"/><rect x="14" y="14" width="72" height="36" fill="#C4502C"/><rect x="14" y="50" width="72" height="36" fill="#27477A"/><path d="M50 14V86M14 50H86" stroke="#D2B04C" stroke-width="15"/><text x="50" y="12">α</text><text x="50" y="98">ω</text></svg>`;
const row = (at, mid) => `<div class="row">${nests(at, 'left')}${mid}${nests(at, 'right')}</div>`;
write('schools/victorines/index.html', page({ title: 'The Victorines — Migne', description: 'Hugh, Richard, Adam, Walter and the abbots of Saint Victor in Paris: every work, and every disputed text, on one map.', path: '/schools/victorines/', cur: 'schools', cls: 'vic', js: `
(function(){var T=${JSON.stringify(V.threads)},R={};Object.keys(T).forEach(function(k){T[k].forEach(function(j){(R[k]=R[k]||[]).push(j);(R[j]=R[j]||[]).push(k)})});
var ark=document.querySelector('.arkmap');function on(e){var x=e.target.closest('[data-w]');off();if(!x||!R[x.dataset.w])return;ark.classList.add('tr');[x.dataset.w].concat(R[x.dataset.w]).forEach(function(i){ark.querySelectorAll('[data-w="'+i+'"]').forEach(function(n){n.classList.add('lit')})})}
function off(){ark.classList.remove('tr');ark.querySelectorAll('.lit').forEach(function(n){n.classList.remove('lit')})}
${JSON.stringify(V.nests.map(n=>n.id))}.forEach(function(i){if(ark.querySelectorAll('[data-w="'+i+'"]').length>1)R[i]=R[i]||[]});
Object.keys(R).forEach(function(i){ark.querySelectorAll('li[data-w="'+i+'"]').forEach(function(n){n.classList.add('kin')})});
ark.addEventListener('mouseover',on);ark.addEventListener('focusin',on);ark.addEventListener('mouseleave',off);ark.addEventListener('focusout',off)})();` }, `
<main>
<header class="vh"><h1>The Victorines</h1><p class="ld">In 1108 William of Champeaux, archdeacon of Paris, withdrew to a hermitage outside the city. The house that grew there read Scripture, argued doctrine and prayed as if they were one work. Here is what its people wrote, and what was put under their names.</p>
<div class="key"><p><b>How to read it.</b> Hugh of Saint Victor once drew Noah’s ark as a map, with time running from its head to its foot and a line of names down the middle. We have drawn his school the same way. On the outer wall he put nests for the animals “which can live neither always in water nor always on dry ground”. The disputed texts live there. <a href="/pl/176/de-arca-noe-morali/#c628a">PL 176, 628A</a></p><p>Larger names are longer works. A gold line means the text has kin here: point at it, and the works it grew from or into stay lit.</p></div></header>
<div class="arkmap">
<div class="row top"><div class="hd"><span>1108</span></div></div>
${row('hugh', `<div class="deck">${chamber(F.hugh)}</div>`)}
<div class="row"><div class="deck mid"><div class="bandl"><ol>${B.slice(0, 3).join('')}</ol></div>${cubit}<div class="bandr"><ol start="4">${B.slice(3).join('')}</ol></div></div></div>
<div class="row"><div class="deck two">${chamber(F.adam)}${chamber(F.odo)}</div></div>
${row('richard', `<div class="deck">${chamber(F.richard)}</div>`)}
<div class="row"><div class="deck two">${chamber(F.walter)}${chamber(F.andrew)}</div></div>
<div class="row foot"><div class="hd"><span>c. 1200</span></div></div>
</div>
<section class="plain"><h2>The disputed texts, plainly</h2><p>What Migne’s page says, what is thought now, and how far we have checked. Where we have seen only a report of an argument, we say so.</p>
<div class="tw"><table><thead><tr><th>Text</th><th>Migne prints it as</th><th>What is thought</th><th>What we checked</th></tr></thead><tbody>${V.nests.map(n => { const w = byId[n.id], r = reg[n.id]; return `<tr><th scope="row">${w ? `<a href="${w.path}">${n.en}</a>` : n.en}<span>${n.t}, PL ${r.volume}</span></th><td>${n.as}</td><td><b class="${n.state}">${n.tag}.</b> ${n.now}</td><td>${n.chk[0].toUpperCase() + n.chk.slice(1)}</td></tr>`; }).join('')}</tbody></table></div></section>
</main>`));
console.log('built sketch/next:', nWorks, 'Victorine works;', SCH.map(s => `${s.k} ${s.works.length}`).join(', '));
const placed = new Set(V.figures.flatMap(f => Object.values(f.rooms).flat().map(x => x[0])).concat(V.band.map(x => x.id), V.nests.map(x => x.id)));
console.log('live but not on the map:', Object.entries(byId).filter(([i, w]) => /of Saint Victor$|Hugone/.test(w.author) && !placed.has(i)).map(([i, w]) => i + ' ' + w.title));
console.log('on the map but not live:', [...placed].filter(i => i && !byId[i]));

if (LIVE) {
  fs.copyFileSync(path.join(ROOT, 'sketch/next/next.css'), path.join(OUT, 'schools.css'));
  // the nav is baked into every page: "Authors" becomes "Schools"
  let n = 0; const walk = d => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const f = path.join(d, e.name); if (e.isDirectory()) { if (!/^(node_modules|\.vercel|authors)$/.test(e.name)) walk(f); } else if (e.name.endsWith('.html')) { const h = fs.readFileSync(f, 'utf8'), k = h.replace(/<a href="\/authors\/"[^>]*>Authors<\/a>/, '<a href="/schools/">Schools</a>'); if (k !== h) { fs.writeFileSync(f, k); n++; } } } }; walk(OUT);
  const vf = path.join(OUT, 'vercel.json'), v = J('site/vercel.json'); if (!v.redirects) { v.redirects = [{ source: '/authors', destination: '/schools/#figures', permanent: false }, { source: '/authors/', destination: '/schools/#figures', permanent: false }]; fs.writeFileSync(vf, JSON.stringify(v, null, 2) + '\n'); }
  const now = new Date(); fs.utimesSync(path.join(OUT, 'authors/index.html'), now, now); // kept on disk, reached only through the redirect
  console.log('live: nav changed on', n, 'pages; /authors/ now leads to /schools/#figures');
}
