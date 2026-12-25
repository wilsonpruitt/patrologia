import json,re
ROOT='/Users/wilsonpruitt/patrologia/'
raw=open(ROOT+'sources/pl/tei/11084.xml').read()
turns=json.load(open('/private/tmp/claude-501/s/826141793762/scratchpad/vicB3-setup/turns_raw.json'))
TAGS=r'(?:\s|<pb[^>]*/>|</?p>|<note>|</note>|<hi>|</hi>)*'
def pat(words):
    ws=[re.escape(w) for w in words.split()]
    return r'(?:\s|<[^>]*>)+'.join(ws)
def locate(raw=raw):
    pos=0; out=[]
    for i,(col,lab,fw) in enumerate(turns,1):
        w=pat(fw)
        m=re.compile(r'(?<![A-Za-z])'+lab+r'\.'+TAGS+r'\s*'+w).search(raw,pos)
        kind='label'
        m2=re.compile(w).search(raw,pos)
        if m and m2 and m2.start()<m.start()+8+len(lab)+40 and m.start()<=m2.start():
            pass
        if not m or (m2 and m2.start()<m.start()-0 and m2.start()>pos and m.start()-m2.start()>200):
            m=m2; kind='nolabel'
        if not m: out.append((i,None,'MISSING')); print('MISSING',i,lab,fw); continue
        out.append((i,m.start(),kind,m.end())); pos=m.start()+1
    return out
if __name__=='__main__':
    o=locate()
    print(len(o),[x for x in o if x[2]!='label'])
