#!/usr/bin/env python3
"""Integrate one harmonised work: splice the stints' plate reads into data/plate-reads.json (as text),
sync the English frontmatter to the Latin, stamp and align. usage: integrate.py <idno> S16 S17 ..."""
import json,sys,glob,os,subprocess
idno,st=sys.argv[1],sys.argv[2:]
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
xs=[json.load(open(f'data/briefs/{idno}-PLATE-READS-{s}.json')) for s in st]
p='data/plate-reads.json'; s=open(p).read()
if f'"{idno}"' not in s:
    e={k:xs[0][k] for k in('series','volume','scan','second_witness','page_map') if k in xs[0]}
    e['reads']=[r for x in xs for r in x['reads']]
    blk='\n'.join(' '+l for l in json.dumps({idno:e},ensure_ascii=False,indent=1)[2:-2].split('\n'))
    r=s.rstrip(); assert r.endswith('\n  }\n }\n}')
    new=r[:-len('\n }\n}')]+',\n'+blk+'\n }\n}'+s[len(r):]
    d=json.loads(new); assert idno in d['works']; open(p,'w').write(new); print('reads',len(e['reads']),{q['depth'] for q in e['reads']})
def cut(t): i=t.index('\n---',4)+4; return t[:i],t[i:]
for f in sorted(glob.glob(f'src/latin/{idno}/0*.md')):
    g=f.replace('latin','english'); a,b=cut(open(f).read())[0],cut(open(g).read())
    if a!=b[0]: open(g,'w').write(a+b[1]); print('frontmatter synced',g)
run=lambda *c:print(subprocess.run(c,capture_output=True,text=True).stdout[-900:])
run('node','scripts/mark-sentences.mjs',idno); run('node','scripts/align-sentences.mjs',idno,'--write')
run('cp','/private/tmp/claude-501/s/826141793762/scratchpad/volumes.bak.json','data/volumes.json')
run('node','scripts/verify-english.mjs',idno); run('node','scripts/plate-gate.mjs',idno)
