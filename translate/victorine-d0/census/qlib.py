# Agent Q helpers: read the FINAL chunks with column + chunk, notes kept as note tokens. Never edits Latin.
import re,os,glob,sys
sys.path.insert(0,'/Users/wilsonpruitt/patrologia/translate/victorine-d0/census')
from lib import *
def chunks():
    """yield (chunk id, colContext, body text) in order"""
    for f in chunk_files():
        raw=open(f,encoding='utf-8').read()
        head,_,body=raw.partition('\n---\n') if raw.startswith('---') is False else (None,None,None)
        # front matter is between first two '---' lines
        m=re.match(r'---\n(.*?)\n---\n(.*)',raw,re.S)
        fm,body=m.group(1),m.group(2)
        cc=re.search(r'colContext:\s*"([^"]*)"',fm)
        yield os.path.basename(f)[:4],(cc.group(1) if cc else None),body
def tokens():
    """list of dicts: k 'w' word / 'n' note / 'h' head; col, chunk, it (italic), para. Asterisk runs toggle italics."""
    out=[];para=0
    for ch,cc,body in chunks():
        col=cc
        for line in body.split('\n'):
            if not line.strip(): continue
            para+=1
            if line.startswith('## '):
                out.append(dict(k='h',w=line[3:],col=col,ch=ch,it=False,para=para))
                for m in re.finditer(r'\[(\d{4}[A-D]?)\]',line): col=m.group(1)
                continue
            ital=False
            for tok in re.findall(r'\[\d{4}[A-D]?\]|\[c?n:[^\]]*\]|\S+',line):
                m=re.fullmatch(r'\[(\d{4}[A-D]?)\]',tok)
                if m: col=m.group(1); continue
                if tok.startswith('[cn:'): continue
                if tok.startswith('[n:'):
                    out.append(dict(k='n',w=tok[tok.index(':')+1:-1].strip(),col=col,ch=ch,it=ital,para=para)); continue
                lead=len(tok)-len(tok.lstrip('*')); core=tok.strip('*'); trail=len(tok)-lead-len(core) if core else 0
                if core=='' :
                    if tok: ital=not ital if len(tok)%2 else ital
                    continue
                if lead%2: ital=True
                out.append(dict(k='w',w=core,col=col,ch=ch,it=ital,para=para))
                if trail%2: ital=False
    return out
