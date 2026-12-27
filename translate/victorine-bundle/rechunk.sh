#!/bin/zsh
# rechunk.sh <idno>: dedupe patches, chunk, restore volumes.json, copy new frontmatter into the English
cd ~/patrologia || exit 1
python3 translate/victorine-bundle/dedupe_patches.py $1 sources/pl/tei/$1.xml
node scripts/chunk-work.mjs $1 --target 1300 --max 1600 2>&1 | grep "validation\|matched\|rror"
cp translate/victorine-bundle/volumes.bak.json.keep data/volumes.json
python3 - $1 <<'P'
import glob,sys
n=0
for p in glob.glob(f'src/english/{sys.argv[1]}/0*.md'):
    l=open(p.replace('english','latin')).read(); e=open(p).read(); fl=l.split('\n---\n',1)[0]; fe,b=e.split('\n---\n',1)
    if fl!=fe: open(p,'w').write(fl+'\n---\n'+b); n+=1
print('frontmatter brought into line:',n)
P
node scripts/verify-english.mjs $1 2>&1 | grep -v "^warn\|MISSING"
