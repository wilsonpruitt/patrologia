import sys, os, json, re, csv, difflib
sys.path.insert(0,'.')
from common import *
SUP=set("*•°'’‘`´¹²³⁴⁵⁶⁷⁸⁹⁰")
RM=re.compile(r'^[Mm][aA][gGcCqQ0oO][.,:;]?$'); RD=re.compile(r'^[Dd][iIl1t][sS5][cCeE][.,:;]?$')
def ckey(tok, tei=False):
    if tei and tok in ('M.','D.','DISC','DIC.','MAGISTER.','DISCIPULUS.'): return 'IRREG|'+tok
    if RM.match(tok) and (not tei or tok=='MAG.'): return 'SPKM'
    if RD.match(tok) and (not tei or tok=='DISC.'): return 'SPKD'
    k=key(tok)
    if '|' in k:
        a,b=k.split('|',1); return a+'|'+b.replace('!','')
    return k.replace('!','')

def clean_stream(items):
    """items: list of lines, each a list of (word, box|None). Returns list of (word, box, line_id)"""
    out=[]
    n=len(items)
    carry=None
    for li,line in enumerate(items):
        for wi,(w,box) in enumerate(line):
            w=''.join(c for c in w if c not in SUP)
            if not w: continue
            if carry is not None:
                w=carry[0]+w; box=carry[1]; carry=None
            # hyphen at line end
            if wi==len(line)-1 and (w.endswith('-') or w.endswith('—')) and li<n-1 and len(w)>2:
                carry=(w[:-1],(box+('J',)) if box else None); continue
            out.append([w,box,li])
    if carry: out.append([carry[0],carry[1],n])
    # handle lone hyphen tokens '-' following a word at line end: merge
    res=[]
    for w,box,li in out:
        if not any(c.isalnum() for c in w):
            puns=''.join(c for c in w if c in '.,;:?')
            if res and puns and not res[-1][0].endswith(puns[-1]):
                res[-1][0]+=puns
            continue
        if re.fullmatch(r'\d{1,3}',w) and res is not None and False: continue
        res.append([w,box,li])
    return res

def parse_tsv(txt):
    lines={}
    for ln in txt.splitlines()[1:]:
        p=ln.split('\t')
        if len(p)<12 or not p[11].strip(): continue
        try: lid=(int(p[2]),int(p[3]),int(p[4]))
        except: continue
        box=(int(p[6]),int(p[7]),int(p[8]),int(p[9]),float(p[10]))
        lines.setdefault(lid,[]).append((p[11].strip(),box))
    ordered=[v for k,v in sorted(lines.items())]
    return ordered

def stream_text(txt):
    return [[(w,None) for w in ln.split()] for ln in txt.splitlines() if ln.strip()]
def stream_vis(txt):
    return [[(w,None) for w in ln.split('\t',1)[-1].split()] for ln in txt.splitlines() if ln.strip()]

def build_streams(ocr, region_order):
    """-> dict passname -> list [word, box, global_line_id]; line ids encoded as region index*1000+line"""
    S={}
    names=set()
    for r in region_order: names|=set(ocr['passes'][r].keys())
    for nm in names:
        if nm=='n1_tsv': continue
        allw=[]
        for ri,r in enumerate(region_order):
            txt=ocr['passes'][r].get(nm,'')
            items=stream_vis(txt) if nm.startswith('vis_') else stream_text(txt)
            for w,box,li in clean_stream(items): allw.append([w,None,ri*1000+li])
        S[nm]=allw
    # n1 with boxes
    allw=[]
    for ri,r in enumerate(region_order):
        items=parse_tsv(ocr['passes'][r]['n1_tsv'])
        for w,box,li in clean_stream(items): allw.append([w,box,ri*1000+li])
    S['n1b']=allw
    return S

def match(tei_keys, ocr_words):
    ok=[ckey(w[0]) for w in ocr_words]
    sm=difflib.SequenceMatcher(None,tei_keys,ok,autojunk=False)
    m={}
    for a,b,n in sm.get_matching_blocks():
        for k in range(n): m[a+k]=b+k
    return m
