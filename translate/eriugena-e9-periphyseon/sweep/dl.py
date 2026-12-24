import subprocess, json, time, os, sys, csv
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
IDS={'lyon':'LN69JIR37F8C','mich':'AXTYAAAAMAAJ','prin':'YkVOAAAAYAAJ'}
def curl(args):
    return subprocess.run(['curl','-s','-A',UA]+args,capture_output=True)
def gfetch(kind,col):
    out=f'{kind}/PA{col}.png'
    if os.path.exists(out) and os.path.getsize(out)>12000: return
    ID=IDS[kind]; ck=f'{kind}/ck.txt'
    r=curl(['-c',ck,f'https://books.google.com/books?id={ID}&pg=PA{col}&jscmd=click3'])
    time.sleep(2.5)
    try:
        d=json.loads(r.stdout.decode())
        src=[p['src'] for p in d['page'] if p.get('pid')==f'PA{col}' and p.get('src')][0]
    except Exception as e:
        print('nosrc',kind,col,flush=True); return
    r=curl(['-b',ck,'-e',f'https://books.google.com/books?id={ID}','-o',out,src])
    print(kind,col,os.path.getsize(out),flush=True)
    time.sleep(2.5)
def afetch(n):
    out=f'arc/n{n}.jpg'
    if os.path.exists(out) and os.path.getsize(out)>50000: return
    curl(['-L','-o',out,f'https://archive.org/download/patrologiaecurs113unkngoog/page/n{n}.jpg'])
    print('arc',n,os.path.getsize(out),flush=True)
    time.sleep(3)
rows=[r for r in csv.reader(open('/Users/wilsonpruitt/patrologia/translate/eriugena-e9-periphyseon/PAGE-MAP.tsv'),delimiter='\t')][1:]
rows=[r for r in rows if 523<=int(r[0].split('/')[0])<=619]
for r in rows:
    c=int(r[0].split('/')[0])
    gfetch('lyon',c)
    if r[2].startswith('n'): afetch(int(r[2][1:]))
    gfetch('mich',c)
    gfetch('prin',c)
open('DONE','w').write('x')
