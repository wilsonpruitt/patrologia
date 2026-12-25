# 11054: pending patches, stint S21 (2026-12-25), cols 44A-58B
The reprint (four copies, 1879) is the only plate. Nothing here is applied.

1. **Note (38*) at 51B has the wrong layer, and `verify-english` fails on it.** `[cn: 38* | Inspice Adnot. F. Sixti ...]` is one of the same editor's prose notes as (20)-(48), which stand as `[fn: N | ...]`. The verifier pairs only `*` and letter keys of `[cn:]`, so it counts Latin 17, English 18 in 0008. The English has the translated `[nt:]`, as the WORK-NOTES ask. Set the layer to `fn` in `data/plate-notes/11054.tsv` and re-inject; the key form `38*` is refused for `fn` too (allowed: letters, digits, or `*`), so either `[fn: * | ...]`, or let the script accept `[0-9]+\*`. **Note (48*) at 72D (0014, S23) is the same case.**
2. **56B:** *Tulit autem uxores suas, et filios.* etc.: the plate has a comma, *et filios,* etc. The English has the comma.
3. **Capitals, plate clean, ours not:** 54A *A domino est sermo* (plate *A Domino*) · 54C *dilatavit me dominus* (plate *Dominus*).
4. **44C** *Ubi est Abel frater tuus?*: plate *Abel, frater*. Trivial.

## Reprint readings not in PASS2 (ours kept)
53D *de scapulo* (g135 and g37 by eye, all four in OCR) · 55D *secundam certam conventionem* (g135, g37, u175) · 57C *desirabat* (g135, g37, u175) · 57D *magnam ejus potestatem*, no *esse* (g135; OCR of all four; SETUP names it, PASS2 has no row).
