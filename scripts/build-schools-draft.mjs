#!/usr/bin/env node
// DRAFT (2026-12-26): prototype of the schools redesign. Writes ONLY to sketch/next/ -- never to site/.
// Preview: node scripts/preview-next.mjs  ->  http://127.0.0.1:8938/
import fs from 'node:fs'; import path from 'node:path';
import { header, footer, head as baseHead, esc } from './lib/chrome.mjs';
const ROOT = path.join(import.meta.dirname, '..'), OUT = path.join(ROOT, 'sketch/next');
const J = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const V = J('data/schools.draft.json').victorines, bios = J('data/author-bios.json'), W = J('data/works.json').works;
const live = [...J('site/resolver-data.json').works];
// idno -> built page
const byId = {}; for (const w of live) { const h = fs.readFileSync(path.join(ROOT, 'site', w.path, 'index.html'), 'utf8').slice(0, 12000); const m = h.match(/name="migne-idno" content="(\d+)"/); if (m) byId[m[1]] = w; }
const reg = {}; for (const w of W) for (const t of w.texts) reg[t.idno] = { ...t, author: w.author };
const cite = w => `${w.series.toUpperCase()} ${w.vol}`;
const NAVX = h => h.replace('<a href="/authors/"', '<a href="/schools/">Schools</a>\n    <a href="/authors/"');
const page = (o, body) => baseHead(o).replace('</head>', '<link rel="stylesheet" href="/next.css">\n</head>') + `<body class="nx ${o.cls || ''}">\n` + NAVX(header(o.cur)) + body + footer() + `\n${o.js ? `<script>${o.js}</script>` : ''}</body></html>`;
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

// English titles for the plain pages (the Latin follows, small)
const EN = { ambigua: 'The Ambigua: Hard Places in Gregory and Dionysius', 'quaestiones-ad-thalassium': 'Questions to Thalassius', 'quaestiones-et-dubia': 'Questions and Doubts', 'capita-alia': 'Other Chapters', 'capita-de-caritate': 'Chapters on Love', 'capita-theologica': 'Chapters on Theology and the Economy', 'diversa-capita': 'Various Chapters', 'liber-asceticus': 'The Ascetic Life', mystagogia: 'The Mystagogy', 'oratio-dominica': 'On the Lord’s Prayer', 'psalm-59': 'On Psalm 59', opuscula: 'Theological and Polemical Works', disputatio: 'The Dispute with Pyrrhus', epistulae: 'Letters', 'acta': 'The Acts of the Trial', 'epistula-ad-thalassium-commemoratio': 'From a Letter to Thalassius', 'computus-ecclesiasticus': 'On Reckoning Easter', 'ad-theopemptum': 'To Theopemptus' };
const auth = n => live.filter(w => w.author === n), slug = r => live.filter(w => r.test(w.path));
const SCH = [
  { k: 'victorines', fig: 'ark', n: 'The Victorines', p: 'Paris, twelfth century', who: 'Hugh, Richard, Adam, Walter, the abbots', src: 'Hugh drew Noah’s ark as a map of the Church.', works: live.filter(w => /of Saint Victor$|Hugone/.test(w.author)) },
  { k: 'maximus', fig: 'five', n: 'Maximus the Confessor', p: 'Constantinople, Africa, exile; c. 580 – 662', who: 'Maximus, with the acts of his trial', src: 'Five divisions run through all things, and man was made to heal them.', works: auth('Maximus the Confessor') },
  { k: 'dionysius', fig: 'triads', n: 'Dionysius and his readers', p: 'Syria, then everywhere', who: 'The Areopagite, Eriugena, Hugh', src: 'Nine orders of angels, in three threes.', works: slug(/dionysii|\/pg\/3\/|hierarchi/) },
  { k: 'eriugena', fig: 'circle', n: 'John Scottus Eriugena', p: 'The court of Charles the Bald, ninth century', who: 'Eriugena and the books once given to him', src: 'Nature goes out from God in four forms, and returns.', works: live.filter(w => /Eriugena/.test(w.author)) },
  { k: 'boethius', fig: 'ladder', n: 'Boethius', p: 'Ravenna and Pavia, d. 524', who: 'The arts, the logic, the prison', src: 'Philosophy’s robe has a ladder woven into it.', works: auth('Boethius') },
  { k: 'gloss', fig: 'gloss', n: 'The Ordinary Gloss', p: 'Laon, twelfth century', who: 'Anselm of Laon and his school, with Lyra', src: 'Scripture in the middle of the page, the Fathers around it.', works: live.filter(w => /^Anselm of Laon|Lyra|Burgos|Douai/.test(w.author)) },
  { k: 'song', fig: 'garden', n: 'Readers of the Song of Songs', p: 'Six centuries', who: 'Justus, Alcuin, Haimo, Wolbero, Philip, and more', src: '“A garden enclosed, a fountain sealed.”', works: slug(/cantic[ao].*(cantic|contexta)|commentaria-in-cantica/) },
  { k: 'desert', fig: 'meadow', n: 'Palestine and the desert', p: 'Gaza, Mar Saba, Jerusalem; sixth and seventh centuries', who: 'Dorotheus, Moschus, Sophronius, Antiochus', src: 'John Moschus called his book of monks the Meadow.', works: live.filter(w => /Dorotheus|Moschus|Sophronius|Antiochus|Procopius/.test(w.author)) },
];

// ---------- landing: hero, resolver and shelf stay as they are; the stream goes ----------
let L = fs.readFileSync(path.join(ROOT, 'site/index.html'), 'utf8');
const a = L.indexOf('<section class="recent"'), b = L.indexOf('<section class="support"');
const latest = (L.slice(a, b).match(/<li>[\s\S]*?<\/li>/g) || []).slice(0, 3).map(x => x.match(/<a href="([^"]+)">([\s\S]*?)<\/a>/)).map(m => `<a href="${m[1]}">${m[2].replace(/^.*?, (?=<i>)/, '')}</a>`);
const frieze = SCH.map(s => `<li><a href="/schools/${s.k}/">${FIG[s.fig]}<span class="n">${s.n}</span><span class="c">${s.works.length} works</span></a></li>`).join('\n');
L = L.slice(0, a) + `<section class="frieze" aria-labelledby="fz"><div class="fz-head"><h2 id="fz">Or come in by a school</h2><p>Each one is drawn from an image in its own books.</p></div><ul>${frieze}</ul>
<p class="fz-more"><a href="/schools/">All schools and figures</a><span class="latest">Newest in English: ${latest.join('; ')}. <a href="/browse/">All ${live.length} works</a></span></p></section>\n` + L.slice(b);
L = NAVX(L.replace('</head>', '<link rel="stylesheet" href="/next.css">\n</head>')).replace('<body>', '<body class="nx">');
write('index.html', L);

// ---------- schools index ----------
const names = {}; for (const w of live) (names[w.author] ??= []).push(w);
write('schools/index.html', page({ title: 'Schools and Figures — Migne', description: 'Find the Fathers by who they were and whom they learned from, not only by volume.', path: '/schools/', cur: 'schools' }, `
<main class="sx"><header class="sx-h"><h1>Schools and figures</h1><p>Migne filed his authors by date of death. Here they stand with the people they learned from and argued with.</p></header>
<ol class="sx-l">${SCH.map(s => `<li><a class="f" href="/schools/${s.k}/" tabindex="-1" aria-hidden="true">${FIG[s.fig]}</a><div><h2><a href="/schools/${s.k}/">${s.n}</a></h2><p class="pl">${s.p}</p><p>${s.who}.</p><p class="im">${s.src}</p><p class="ct">${s.works.length} works in English</p></div></li>`).join('')}</ol>
<section class="az"><h2>Every figure, A to Z</h2><ul>${Object.keys(names).sort((x, y) => x.localeCompare(y)).map(n => `<li><a href="/authors/">${esc(n)}</a> <span>${names[n].length}</span></li>`).join('')}</ul></section></main>`));

// ---------- plain school page ----------
const GROUPS = {
  maximus: [['The great questions', /ambigua|thalassium\/$|quaestiones-et-dubia/], ['The ascetic life', /asceticus|caritate|theologica\/$|diversa|alia/], ['Prayer and liturgy', /mystagogia|oratio-dom|psalm-59/], ['The controversy and the trial', /opuscula|disputatio|acta|commemoratio|epistulae/], ['Smaller things', /./]],
  boethius: [['The arts', /arithmetica|geometr|musica/], ['Philosophy in prison', /consolatione/], ['Logic', /topic|syllogis|analytic|sophistic|porphyrium|categorias|interpretatione|divisione|rhetor|diffinitione/], ['On God and Christ', /trinit|person|fidei|substantiae/], ['Printed as his', /./]],
};
const LEDE = { maximus: bios['Maximus Confessor'].bio.split(' In the Latin Patrology')[0], boethius: bios.Boetius?.bio, eriugena: bios['Joannes Scotus Erigena']?.bio };
for (const s of SCH) if (s.k !== 'victorines') {
  let left = [...s.works]; const gs = (GROUPS[s.k] || [[s.k === 'song' || s.k === 'gloss' ? 'The works' : 'The works', /./]]).map(([t, r]) => { const g = left.filter(w => r.test(w.path)); left = left.filter(w => !g.includes(w)); return [t, g]; }).filter(g => g[1].length);
  const many = new Set(s.works.map(w => w.author)).size > 1;
  write(`schools/${s.k}/index.html`, page({ title: `${s.n} — Migne`, description: `${s.n}: every work in English on this site.`, path: `/schools/${s.k}/`, cur: 'schools' }, `
<main class="sc"><header class="sc-h">${FIG[s.fig]}<div><h1>${s.n}</h1><p class="pl">${s.p}</p>${LEDE[s.k] ? `<p class="ld">${LEDE[s.k]}</p>` : ''}<p class="im">The figure: ${s.src}</p></div></header>
${gs.map(([t, g]) => `<section><h2>${t}</h2><ul>${g.map(w => `<li><a href="${w.path}">${s.k === 'maximus' && EN[w.slug] || esc(w.title)}</a>${s.k === 'maximus' && EN[w.slug] ? ` <span class="by"><i>${esc(w.title)}</i></span>` : ''}${many ? ` <span class="by">${esc(w.author)}</span>` : ''} <span class="ci">${cite(w)}</span></li>`).join('')}</ul></section>`).join('')}</main>`));
}

// ---------- the Victorines: the ark ----------
const link = (id, en, sz) => { const w = byId[id], r = reg[id]; const la = r?.title.replace(/ \(Liber exc.*/, '') || ''; const lab = `<span class="en">${en}</span>`; const sub = `${la}${r ? ` · PL ${r.volume} · ${r.words.toLocaleString('en-US')} words` : ''}`; return w ? `<li class="z${sz}" data-w="${id}"><a href="${w.path}" title="${esc(sub)}">${lab}</a></li>` : `<li class="z${sz} no" data-w="${id}" title="${esc(sub)}">${lab}</li>`; };
const chamber = f => { const rooms = Object.entries(f.rooms); return `<article class="ch ${f.side}${f.empty ? ' empty' : ''}" id="${f.id}" data-w="${f.id}"><header><h2>${f.name} <small>${f.of}</small></h2>${f.dates ? `<p class="dt">${f.dates}</p>` : ''}<p class="ln">${f.line}</p></header><div class="rooms r${rooms.length}">${rooms.map(([t, ws]) => `<section><h3>${t}</h3><ul>${ws.map(w => link(...w)).join('')}</ul></section>`).join('')}</div></article>`; };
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
