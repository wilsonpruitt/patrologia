# 90021: pending patches, stint S139 (2026-12-26), cols 773C-786C

One, and it takes back a patch of the setup.

| col | chunk | find | replace | why |
|---|---|---|---|---|
| 0774D | 0048 | `Propterea [majus vitium` | `Propterea majus vitium` | the bracket is a reader's pen stroke in g135; g37, the same printing, has none (both seen by eye) |
| 0774D | 0048 | `inveniri potest. ]` | `inveniri potest.` | the same |

With it, in `src/english/90021/0048.md`: `On that account [it is` > `On that account it is`; `rational will. ]` > `rational will.`
In `data/tei-patches/90021.json` it is enough to delete the two rows that put the brackets in (col 0774D, `[majus vitium` and `potest. ]`).
Not applied by me: the order was to leave the Latin.
