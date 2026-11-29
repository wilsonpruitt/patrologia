#!/usr/bin/env python3
"""Probe Google Books IDs that graeca.patristica.net lists for PG tomes with no archive.org source.
Reads the saved site page, hits https://www.googleapis.com/books/v1/volumes/<id> once per ID (public metadata),
writes data/pg-gap-probe.json. Resumable."""
import re, json, os, time, sys, urllib.request
SRC = sys.argv[1]; OUT = os.path.expanduser('~/patrologia/data/pg-gap-probe.json')
GAPS = "067 068 069 071 072 073 074 075 076 078 079 097 098 100 103 105 110 125 126 127 130 131 133 137 142 149 150 152 155 156 158 160 161".split()
h = open(SRC, encoding='utf-8', errors='replace').read()
secs = re.split(r"<a name='t(\d{3}(?:-\d)?)'></a>", h)
D = {secs[i]: re.findall(r"books\.google\.com/books\?id=([^'&]+)", secs[i+1].split('<hr/>')[0]) for i in range(1, len(secs), 2)}
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for g in GAPS:
    for i in D.get(g) or D.get(g+'-1') or []:
        if i in res and 'error' not in res[i]: continue
        try:
            req = urllib.request.Request(f'https://www.googleapis.com/books/v1/volumes/{i}', headers={'User-Agent': 'pg-gap-probe/1.0'})
            j = json.load(urllib.request.urlopen(req, timeout=30))
            v, a = j.get('volumeInfo', {}), j.get('accessInfo', {})
            res[i] = dict(tome=g, title=v.get('title'), sub=v.get('subtitle'), pub=v.get('publisher'), date=v.get('publishedDate'),
                          pages=v.get('pageCount'), lang=v.get('language'), viewability=a.get('viewability'), pdf=a.get('pdf', {}).get('isAvailable'),
                          pd=a.get('publicDomain'), authors=v.get('authors'))
        except Exception as e:
            res[i] = dict(tome=g, error=str(e)[:100])
            if '429' in str(e): json.dump(res, open(OUT, 'w'), indent=1); sys.exit('rate-limited, rerun later')
        time.sleep(1.5)
    json.dump(res, open(OUT, 'w'), indent=1)
print(len(res), 'probed')
