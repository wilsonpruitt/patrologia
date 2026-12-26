"""Copy the frontmatter of each Latin chunk of 11082 verbatim onto its English chunk (heads line and word counts change when patches do)."""
import glob,os
R='/Users/wilsonpruitt/patrologia/src/'
for f in sorted(glob.glob(R+'english/11082/0*.md')):
    e=open(f).read(); l=open(R+'latin/11082/'+os.path.basename(f)).read()
    i=e.index('\n---\n',4); j=l.index('\n---\n',4)
    if e[:i]!=l[:j]: open(f,'w').write(l[:j]+e[i:]); print('synced',os.path.basename(f))
