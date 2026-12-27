# RUN: Palestine P1: Lucian's letter + Avitus (PL 41) · Hesychius of Jerusalem, sermons and Martyrdom of Longinus (PG 93)
**GO: Wilson 2026-12-27 ("Let's do it. Looks like a great list"): Opus, Sonnet for setup, about 1.5M tokens, STOP LINE 2M.** Nothing deployed or pushed without asking; the introductions are shown in full first. At most 3 agents at once.
- Lucian = 7421, Avitus = 7420 (PL 41, 805-818; TEI on disk). Hesychius: kt method (`translate/sophronius-orationes/RUN.md`, `translate/maximus-epistulae/BUILD.md`); Kraken pages of the whole tome are done: `raw/kraken/pg-093/`.
- Badges: "New" (English status only looked at once).

## Log and spending (agents, M tokens)
- **SETUP L (Lucian, Avitus) and SETUP H (Hesychius) RUNNING** (Sonnet).
- **SETUP H DONE** (.36M; `hesychius/SETUP.md`): Sermones I-VIII (III an incipit) and the *Martyrium*, 9,161 Greek words, hs-001 to 007; 4.5% of words wrong after the rules; no leaf missing; 106 foot notes. Rulings in `CARD-H.md`: one Opus stint reads the plate and translates; two works. **S-H (Opus) RUNNING, with setup L.** Budget: .36 + S-H .55 + L .15 + Lucian .25 + blind .35 = 1.66M of 2M.
- **S-H DONE** (.47M): 385 rows (362 machine, 23 Migne), one whole line restored (1548 D), applied to `checked/`. **SETUP L DONE** (.14M): two versions of Lucian side by side, both to be translated; 8 chunks. **S-L (Opus) and blind reader R1 (Hesychius, Opus) RUNNING.** Spent .97M.
- Build plan H: two kt works (`hesychius-sermones` hs-001-005, `hesychius-longinus` hs-006-007), CONF entries with `xml=None` (no djvu XML, Dionysius precedent: no Latin twin).
