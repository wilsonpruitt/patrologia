# ERIUGENA QUEUE — the rest of Migne's Eriugena (PL 122)

Written 2026-12-06 (Opus). Wilson: "queue up the rest of maximus, eriugena, boethius, and the victorines." This
supersedes the 2026-09-16 direction ("slow down shipping on PL 122; do not run all of Eriugena") as to scope; the method
of that run (the "maximal" mode) stands. Read first: `data/briefs/PL122-ERIUGENA-GAP-MAP.md` (classes A–D, defects) and
`data/briefs/PL122-WITNESSES.md` (witnesses, the page map, Floss's *Variae lectiones*). Register: `translation-style.md`
"Eriugena — register rules E1–E9" + E11 (two printings).

Each work is its own run with its own go (model + burn), its own `translate/<slug>/RUN.md`, shipping to
`migne.app/pl/122/<slug>/`. **No part of this file is a go.**

## Already live (2026-09-17)
9176 *Commentarius in Ev. Joannis* (20,121) · 9175 *Commentarii* fragment (175) · 9178 *De egressu et regressu* (262) ·
9181 *Exp. in Ier. eccl.* prologue (450). Measured: stints ≈965K + readers ≈805K ≈ 1.77M for 21,008 words
(≈ 85K per 1,000), plus the *Variae lectiones* recovery.

## ⭐ ORDER RULED — Wilson 2026-12-08 ("Let's go with your order")
E6 ✅ live (fragment) → **E1 → E2 → E3 → E4 → E5** → **Pseudo-Dionysius, PG 3** (the corpus proper: CH, EH, DN, MT, Ep.; ≈55–60K Greek words;
Calfa PG003 + full-PG Kraken pg-003/004 as witnesses; English exists → "New"; ≈6–7M; own setup + go) → **E8** *Versio Dionysii* (so its `[gr:]`
glosses cite OUR Dionysius English, E27 — the reason for the order) → E7 → E9. E6's full print version: its own go, any time.
Each step still gets its own model + go.

## The order: no-English first (the funding lever), then English-exists ascending

| # | idno | work | PL 122 cols | words | English | notes |
|---|---|---|---|---|---|---|
| E1 | 21405 | *Expositiones in Mysticam theologiam* | 267D–284A | 4,840 | none | **Spurious**: byline Ps.-Eriugena (gap map). Seam with 9181 at 267–268. |
| E2 | 9174 | *Testimonia aliquot veterum de Joanne Scoto* | 89D–100D | 4,053 | none known | Not his; the tome's dossier on him (feeds `/authors`). ⚠ Its `workStatus: none` carries a triage note about a DIFFERENT work (Optatian, PL 19/186): see decision 2. |
| E3 | 9180 | ⭐ *Expositiones super Ierarchiam caelestem* | 125C–266B | 43,626 | Rorem 2005 = study with excerpts only | The largest genuine gap. Floss's text (Barbet, CCCM 31, supersedes it: say so on the page). |
| E4 | 9185 | *Versus* | 1221C–1240C | 3,843 | Herren 1993 (facing) | Verse with Greek: LV1–LV11 apply; may need a short verse ruling for his Greek lines. Seam with 9183 at 1221–1222. |
| E5 | 9182 | *Homilia in prologum Ev. Joannis* (*Vox spiritualis*) | 283B–296D | 5,343 | Bamford 1990; O'Meara 1988 | Pairs with the live John commentary. |
| E6 | 9183 | *Versio Ambiguorum S. Maximi* (class C) | 1193–1222B | 10,280 | none of the Latin | Eriugena's Latin of Maximus. **Run it beside Maximus #17 (the Ambigua)** so the two Englishes share a glossary; decision 3. ⚠ **PL 122 prints only a fragment (preface + to PG col 1117); the whole version is PG 91's Latin column (~70K words). Read `translate/eriugena-versio-ambiguorum/CONTEXT.md` first** (2026-12-07). **Wilson 2026-12-07: web = PL 122 as is; print reader's edition = the full version from PG 91.** |
| E7 | 9179 | *De praedestinatione* | 347–440A | 28,936 | Brennan 1998 | |
| E8 | 9184 | *Versio operum S. Dionysii* (class C) | 1025–1194C | 55,995 | none of the Latin | The Dionysius the Latin West read; decision 3. Seam with 9183 at 1193–1194. |
| E9 | 9177 | *De divisione naturae* (*Periphyseon*) | 441–1022D | 213,674 | Sheldon-Williams/O'Meara 1987, in print | ⚠ The 2026-09 plan said "never"; "the rest" now includes it unless Wilson says otherwise (decision 1). Last. |

**Not in this queue:** 9173 Adrian II, *Epistola et decreta* (22,954; the tome's appendix, not Eriugena).

**Totals.** E1–E8 = 156,916 words; E9 = 213,674. At ≈ 85–140K tokens per 1,000 words (the PL 122 run's 85K; Boethius
tier C measured ≈ 111K; short works with dense notes ≈ 150K): **E1–E8 ≈ 15–22M, E9 ≈ 20–30M.**

## Method (inherited; nothing new to invent)
- Every page opened at the plate by the translating stint, text + notes in one visit (exhaustiveness rule).
- Floss's *Variae lectiones* recovered in full for each work, as for the four live works.
- PL 122 has one archive witness and no Gallica copy: the Google second witness per `PL122-WITNESSES.md`; no `[sic:]` on
  a single letter. Calibrate the page map at the printed corners for every work (seams above).
- Byline is part of the text: E1 Ps.-Eriugena; E2 "Auctores varii".

## Decisions owed by Wilson (one word each)
1. ✅ **RULED IN, LAST (Wilson 2026-12-19).** **E9 *Periphyseon*: in or out?** (September said never: well translated, in print, half the tome.) Recommended: in, last.
2. **E2 badge:** its `none` rests on a note about another work. Recommended: render "New" (leave `workStatus` as is, add the
   idno to the fail-safe override), no research.
3. **Class C (E6, E8), translating Eriugena's Latin versions:** in? Recommended: yes. E6 beside Maximus #17; E8 after E7.
