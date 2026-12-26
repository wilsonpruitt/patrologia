# D2: add patches to data/tei-patches/90021.json from (col, phrase_with_[[old]]_marked, new, why) ; phrase is matched across whitespace in the unpatched-by-this-call slice.
import json,re,sys
P='/Users/wilsonpruitt/patrologia/data/tei-patches/90021.json'
def run(items,applied=True):
    d=json.load(open(P)); raw=open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2/sweep-data/patched.xml').read()
    bad=[]
    for col,phrase,new,why in items:
        a,rest=phrase.split('[[',1); old,b=rest.split(']]',1)
        pat=re.escape(a+old+b)
        pat=re.sub(r'(\\ )+',r'\\s+',pat)
        pat=pat.replace('\\ ','\\s+')
        ms=list(re.finditer(pat,raw))
        if len(ms)!=1: bad.append((phrase,len(ms))); continue
        found=ms[0].group(0)
        # replace old inside found (last occurrence at the right offset)
        off=len(re.sub(r'\s+',' ',a)) 
        # find offset in found by walking
        i=0;k=0
        pre=a.replace(' ','')
        j=0;cnt=0
        while cnt<len(pre):
            if not found[j].isspace(): cnt+=1
            j+=1
        while found[j].isspace() and a.endswith(' '): j+=1
        assert found[j:j+len(old)]==old,(found,j,old)
        rep=found[:j]+new+found[j+len(old):]
        d['patches'].append({"work":"90021","col":col,"find":found,"replace":rep,"why":why})
    json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
    for b in bad: print('NOT UNIQUE',b)
    print(len(d['patches']),'patches')
