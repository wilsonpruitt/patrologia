# D3: list heads of the slice (raw or patched) with column; check numbering of TIT./CAP. series. usage: heads.py [--raw]
import re,sys
SD='/Users/wilsonpruitt/patrologia/raw/scans/victorine-d3/sweep-data/'
x=open(SD+('raw.xml' if '--raw' in sys.argv else 'patched.xml')).read()
def rom(s):
    v={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000};t=0
    for i,ch in enumerate(s):
        a=v[ch]; b=v[s[i+1]] if i+1<len(s) else 0
        t+= -a if a<b else a
    return t
col=None; rows=[]
for part in re.split(r'(<pb n="[^"]*"/>|<head[^>]*>.*?</head>)',x,flags=re.S):
    m=re.fullmatch(r'<pb n="([^"]*)"/>',part)
    if m: col=m[1]; continue
    if part.startswith('<head'):
        t=re.sub(r'<[^>]+>','',part); t=re.sub(r'\s+',' ',t).strip(); rows.append((col,t))
series={}
out=[]
for c,t in rows:
    m=re.match(r'(TITULUS|TIT\.|CAP\.|CAPUT)\s+([IVXLCDM]+)\b',t)
    if m:
        k='TIT' if m[1].startswith('TIT') else 'CAP'; n=rom(m[2]); p=series.get(k,0)
        flag='' if n==p+1 else f'  <<<NUM prev={p}'
        series[k]=n; out.append(f'{c}\t{k} {n}{flag}\t{t[:100]}')
    else:
        out.append(f'{c}\tOTHER\t{t[:140]}')
print('\n'.join(out)); print(len(rows),series,file=sys.stderr)
