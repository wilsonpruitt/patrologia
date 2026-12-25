import re,sys,html
R='/Users/wilsonpruitt/patrologia/'
def pages(idno='11087'):
    t=open(R+f'sources/pl/tei/{idno}.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
    return b
def page_lines(odd,patched=None):
    b=patched or pages()
    out=[];col=None;on=False;n=0
    for p in re.split(r'(<pb n="[^"]*"/>)',b):
        m=re.fullmatch(r'<pb n="(\d+)([A-D]?)"/>',p)
        if m:
            c=int(m.group(1)); on=c in (odd,odd+1); out.append(f'<<{m.group(1)}{m.group(2)}>>') if on else None; continue
        if on:
            txt=re.sub(r'<(div|/div)[0-9]*>','',p)
            txt=re.sub(r'<head[^>]*>','\n##HEAD ',txt); txt=txt.replace('</head>','\n')
            txt=re.sub(r'<[^>]+>','',txt); txt=html.unescape(txt)
            for ln in txt.split('\n'):
                if ln.strip(): out.append(ln.strip())
    return out
if __name__=='__main__':
    print('\n'.join(page_lines(int(sys.argv[1]))))
