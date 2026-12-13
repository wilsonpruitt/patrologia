#!/usr/bin/env python3
"""Add the tier B volumes (PG 1-14, data/pg-toc/works/00N.json .. 014.json) to data/pg-toc/works.tsv.

Same row format and endCol rule as pg-toc-merge.py (endCol = next distinct located start - 1; last = "end"),
but it does NOT touch the Byzantine queue JSON. Idempotent: rows for volumes < 100 are replaced.
Columns are OCR evidence, not plate reads."""
import json, csv, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
TSV = ROOT / "data/pg-toc/works.tsv"
head, keep = None, []
with TSV.open() as f:
    rd = list(csv.reader(f, delimiter="\t"))
head, body = rd[0], rd[1:]
new = []
for p in sorted((ROOT / "data/pg-toc/works").glob("0*.json")):
    d = json.loads(p.read_text()); vol = str(d["volume"])
    ents = d["entries"]
    located = sorted({e["bodyCol"] for e in ents if e.get("kind") != "crossref" and isinstance(e.get("bodyCol"), int)})
    for e in ents:
        sc = e.get("bodyCol") if isinstance(e.get("bodyCol"), int) else None
        ec = None
        if sc is not None and e["kind"] != "crossref":
            later = [c for c in located if c > sc]
            ec = later[0] - 1 if later else None
        new.append([vol, e["author"], e["title"], e["kind"], sc or "", ec or ("end" if sc and e["kind"] != "crossref" else ""),
                    e.get("colStatus"), e.get("greek"), len(e["parts"]) if e.get("parts") else "", e.get("listedIn", ""),
                    f'{e.get("crossRefVolume") or ""} {e.get("crossRefCol") or ""}'.strip()])
have = {r[0] for r in new}                       # replace only the volumes this script has JSON for
body = [r for r in body if r[0] not in have]
new.sort(key=lambda r: int(r[0]))
with TSV.open("w", newline="") as f:
    w = csv.writer(f, delimiter="\t"); w.writerow(head); w.writerows(new + body)
print(len(new), "early rows added;", len(body), "later rows kept")
