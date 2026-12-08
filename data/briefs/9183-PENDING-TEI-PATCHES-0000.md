# 9183 *Versio Ambiguorum S. Maximi*: pending TEI patches (E6 stint A, chunks 0000–0002, cols 1193–1203C)

These are the sites where this stint read the column at the plate and Migne's type differs from our Corpus Corporum twin.
The English already renders the plate at each one. Do not edit `sources/pl/tei/9183.xml` or `data/tei-patches/9183.json` from here: the coordinator merges.

Plate: archive.org `patrologiaecurs113unkngoog`, leaves n635–n640. The corner numbers were read first on every leaf, and the map `leaf = (odd column + 77) / 2` held on all six.

⚠ **No second PL witness.** The Google copy (`YkVOAAAAYAAJ`) was refused by the session's permission classifier and was not opened. Under the PL 122 rule, nothing stands on the archive copy alone, so **every patch below is a CANDIDATE**.

The control used instead is PG 91's Latin column (local plates `raw/kraken/maximus-ambigua/pages/`). That column reprints this version from Gale, collated with Floss. It counts as a second printing (E26), but for the preface and the letter it is not independent of Floss. The coordinator should open the Google page for each site before merging.

Each find string was checked to match exactly once in `sources/pl/tei/9183.xml`.

---

## 1194C: twin `archiepiscopi`, plate `archiepiscopo`

- **Find (TEI l. 82):** `beatissimo archiepiscopi Cyzici`
- **Replace:** `beatissimo archiepiscopo Cyzici`
- **Plate:** n635, corners 1193/1194, right column, first line of the preface body after *quod*. The *-o* is clear at full resolution.
- **Second printing:** PG 91 pdf p. 585 (cols 1061/1062), Latin preface, line 1 reads *sanctissimo atque beatissimo archiepiscopo Kyzico*. It has the same *-o*, though it spells the city differently.
- **Why patch (E11):** the twin's *archiepiscopi … Joanne* does not construe. The plate's dative-ablative agrees with *sanctissimo atque beatissimo … Joanne* (ablative absolute with *postulante*). One letter, so it is a candidate until the second witness is read.

## 1198B: twin `cum vero`, plate `eum vero`

- **Find (TEI l. 289):** `eam quidem in caritatem, cum vero in gaudium`
- **Replace:** `eam quidem in caritatem, eum vero in gaudium`
- **Plate:** n637, corners 1197/1198, left column, band B. The *e* is clear at full resolution.
- **Second printing:** PG 91 pdf p. 588 (cols 1067/1068), Latin column: *eam quidem in charitatem, eum vero in gaudium mutans*.
- **Why patch (E11):** *eam … eum* is the construing pair: *concupiscentiam … furorem*. The twin's *cum* leaves *vero* without a clause. One letter, so it is a candidate.

## 1201A: twin `Moyses quidem.`, plate `Moyses quidem:`

- **Find (TEI l. 446):** `Moyses quidem. <hi>Ne gustet ex ligno,</hi>`
- **Replace:** `Moyses quidem: <hi>Ne gustet ex ligno,</hi>`
- **Plate:** n639, corners 1201/1202, left column, band A. A colon before the italic quotation.
- **Second printing:** PG 91 pdf p. 591 (cols 1073/1074), Latin column: *Moyses quidem : Ne gustet ex ligno vitæ*. That printing sets *vitae* inside the italic, which our PL plate does not. Our PL plate was collated as *ligno,* | *vitae primum parentem*, as in the twin.
- **Why patch:** Pattern 8 (pointing as on the plate). Point-level and on one PL copy only, so it is a candidate. **Withdraw it if the Google copy prints a full stop.**

---

## Considered and NOT filed

- **1196A, the last `καταφατκὴ`.** The plate is worn at the line end, and the iota cannot be settled on the archive copy, so there is no sound plate to patch toward. PG 91 p. 585 prints *καταφατικὴ* at all three places. The English writes καταφατικὴ (E12/E26) and the crux records it. Re-open this one when the Google page is read.
- **1203A, `solius Dei, utpote`.** The archive plate shows a point (*Dei.*). PG 91 p. 592 prints *Dei,*. A point on one copy against a comma in the other printing reads as a worn comma. No patch. The English keeps the comma.
- **The Gale/Mabillon banner line** (n635, above the preface): *A Mabillonio acceptam edidit Thomas Gale in Appendice ad Joannis Scoti opus de divisione Naturae p. 1-45.* It is on the plate and absent from the twin. Per the stint brief, this is a **proposal only**, set out in `src/english/9183/cruces-0000.md`.
