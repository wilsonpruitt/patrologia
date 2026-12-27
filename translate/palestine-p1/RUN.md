# RUN: Palestine P1: Lucian's letter + Avitus (PL 41) · Hesychius of Jerusalem, sermons and Martyrdom of Longinus (PG 93)
**GO: Wilson 2026-12-27 ("Let's do it. Looks like a great list"): Opus, Sonnet for setup, about 1.5M tokens, STOP LINE 2M.** Nothing deployed or pushed without asking; the introductions are shown in full first. At most 3 agents at once.
- Lucian = 7421, Avitus = 7420 (PL 41, 805-818; TEI on disk). Hesychius: kt method (`translate/sophronius-orationes/RUN.md`, `translate/maximus-epistulae/BUILD.md`); Kraken pages of the whole tome are done: `raw/kraken/pg-093/`.
- Badges: "New" (English status only looked at once).

## Log and spending (agents, M tokens)
- **SETUP L (Lucian, Avitus) and SETUP H (Hesychius) RUNNING** (Sonnet).
- **SETUP H DONE** (.36M; `hesychius/SETUP.md`): Sermones I-VIII (III an incipit) and the *Martyrium*, 9,161 Greek words, hs-001 to 007; 4.5% of words wrong after the rules; no leaf missing; 106 foot notes. Rulings in `CARD-H.md`: one Opus stint reads the plate and translates; two works. **S-H (Opus) RUNNING, with setup L.** Budget: .36 + S-H .55 + L .15 + Lucian .25 + blind .35 = 1.66M of 2M.
- **S-H DONE** (.47M): 385 rows (362 machine, 23 Migne), one whole line restored (1548 D), applied to `checked/`. **SETUP L DONE** (.14M): two versions of Lucian side by side, both to be translated; 8 chunks. **S-L (Opus) and blind reader R1 (Hesychius, Opus) RUNNING.** Spent .97M.
- **R1 DONE** (.20M): 28 findings; 26 taken with small changes, "the deed" kept, one only a note; negatives re-checked by the coordinator, all hold. **Migne's note on Severus and Gregory of Nyssa belongs to sermon III, not IV** (PG 46, 627 has the same opening words): notes moved, Wilson to be told. Longinus: the Huji catalogue gives its companion (Hom. 20) to another Hesychius, not the fifth-century one; ours (Hom. 19) not looked up: leave open in the About. **BUILD H (Sonnet) RUNNING** (`BUILD-H.md`). Spent 1.18M + S-L + build.
- **S-L DONE** (.22M); read whole by the coordinator (Latin beside English): five wordings changed, no error of sense. **BUILD H DONE** (.24M). **Agents 1.65M of 2M** (.36 + .14 + .47 + .20 + .02 + .22 + .24).
- **BUILT LOCALLY 2026-12-27, preflight 13/13; WAITS FOR WILSON** (four introductions, deploy, push). Rides along: the three Victorine corrections; Palestine page with nine flowers. The PG page builder had an old style copy that undid the phone fix for long titles: fixed in `build-work-page-pg.mjs`.
- Left as it is: Greek band letters 62 of 91 placed (the English has them all); 34 English paragraph breaks have no Greek break (paired by group).
- Later: the Easter sermon whole, PG 46, 627-652 (Hesychius / Severus / Gregory of Nyssa). The *Pandect* is next in `PALESTINE-QUEUE.md`, own go.
- **LIVE 2026-12-27** (Wilson: "Approve all"): dpl_9yYzNVayhTDrfj4PzPQ6ckVzxE7Z, live pages compared byte for byte, pushed at e490a3b67. The three Victorine corrections went out with it. **P1 CLOSED.**
