# PLAN — Pseudo-Dionysius, PG 3 (the corpus proper)

Written 2026-12-08 (Opus coordinator) from `SCOPE-FACTS.md` (measurement agent, same day). Wilson asked: "Scope pd".
Ruled place in the queue: after Eriugena E5, before E8 (`translate/ERIUGENA-QUEUE.md`), so that E8's version of
Dionysius can cite OUR English.

## 1. What we translate

**Dionysius's own text only: 59,601 Greek words** (Kraken, PG 3).

| # | work | cols | pdf pp. | ch. | Greek words |
|---|---|---|---|---|---|
| 1 | *De mystica theologia* | 997–1064 | 499–532 | 5 | 1,406 |
| 2 | *De caelesti hierarchia* | 119–370A | 60–185 | 15 | 11,444 |
| 3 | *De ecclesiastica hierarchia* | 369A–584 | 185–292 | 7 | 16,055 |
| 4 | *De divinis nominibus* | 585–996 | 293–498 | 13 | 24,004 |
| 5 | *Epistulae* I–X | 1065–1120A | 533–560 | 10 | 6,692 |

Each is its own work: its own page, run, and go.

**Not in this plan:**
- **Pachymeres's *Paraphrasis*** (101,828 words, printed after every chapter, with no English known). It is a separate later
  work and possibly the strongest "First English" candidate in PG 3. Per rule 8 we claim "First" only from triage, never from a hunt.
- Corderius's notes and Latin version, the prolegomena, the Onomasticum and the indexes.
- The scholia of Maximus and John of Scythopolis (PG 4).

## 2. Method: the kt chain, as shipped on Maximus (*Mystagogia*, *Ambigua*)

1. Kraken base: done for the whole tome.
2. `kt-rules.py`.
3. `kt-witness.py` against **Calfa PG003**. It is the same edition from a different scan, so it is a check on the OCR, not an independent copy (rule 4b).
4. Chunks at page ends.
5. Translator card and glossary.
6. Opus translation, with the translator reporting every place the Greek cannot be what the plate says.
7. Coordinator image check of the flagged rows.
8. Sonnet sweep.
9. Apparatus step for the *variae lectiones* at the foot (sigla on pdf 60: B, Ch, D, M, P, S, Sar, Sc, V, Ver).
10. Opus blind read and fix.
11. Build (`kt-to-site.py` … `build-site`), preflight, then Wilson's OKs.

**Latin twin.** The *Ambigua* shipped on this chain without a harvested twin, so the same holds here. Corderius's facing Latin
stays unharvested unless the image check needs it on a page; it is on the plate beside every Greek line. Eriugena's Latin
(PL 122, E8) comes after and cites us.

**PG 3 specifics the setup must carry:**
- Column map: pdf p = cols 2p−1/2p (p5–p596). **A leaf swap in DN ch. 2:** the reading order is 320, 322, 321, 324, 323, 325.
  Encode it in `data/pg-column-maps/pg003.json` before chunking DN.
- Greek side: left on odd pages, right on even.
- Band letters: Kraken glues the gutter A/B/C/D onto line ends as Greek capitals Α/Β. Capture them as `[b: X]` (ruling of
  2026-08-06) and strip them from the text.
- Spans: every chapter interleaves Dionysius → Corderius's notes → Pachymeres. The chunker takes only Dionysius's spans
  (the per-chapter span table is in SCOPE-FACTS). Spot-check each boundary at the plate.
- Critical edition: Suchla 1990 (DN) and Heil–Ritter 1991 (CH, EH, MT, Ep.). We translate Migne's text and say so in the
  About; the Maximus print plan's critical-edition ruling applies.
- Badge: **New**. Parker 1897–99 is complete and in the public domain; Luibheid–Rorem 1987 also exists.

## 3. Order and the pilot

**Pilot: *Mystical Theology* (1,406 words).** It is the smallest and the most-read. Its run sets the corpus card and the
corpus glossary that every later treatise inherits: ὑπερούσιος, θεαρχία, ἱεραρχία, ἀναγωγή, θεωνυμία, ἀπόφασις/κατάφασις,
γνόφος, ἕνωσις, μυσταγωγία, θέωσις, ἔκστασις. The glossary must also face two English decisions already live:
- the Maximus glossary (νοῦς "mind", νοερός "noetic", θεωρία "contemplation");
- the Latin side in `translate/eriugena-e3-ierarchia/GLOSSARY.md` (the -archy coinages, the nine orders).

Then: **CH** (it pairs with the live E3 commentary on it) → **EH** → **DN** → **Ep.**

## 4. Burn (measured rates: *Mystagogia* ≈225K, *Ambigua* ≈340K tokens per 1,000 Greek words)

| work | words | est. burn |
|---|---|---|
| MT (pilot, with card and glossary) | 1.4K | ≈0.8–1.0M |
| CH | 11.4K | ≈3–4M |
| EH | 16.1K | ≈4–5.5M |
| DN | 24.0K | ≈6–8M |
| Ep. | 6.7K | ≈1.7–2.3M |
| **Total** | **59.6K** | **≈15–21M** |

This is multi-session; agents run **three at a time** (rule 5). The queue's earlier "6–7M" used the *Epistulae* rate, which
predates the image-check and apparatus steps.

## 5. Models

- **Pilot card and glossary:** Fable, per the model rubric (a translation-convention pilot compounds across 60K words).
  It ends with a written card and glossary; cheaper sessions execute from it.
- **Translation and blind read:** Opus.
- **Setup, sweep, apparatus and build:** Sonnet.
