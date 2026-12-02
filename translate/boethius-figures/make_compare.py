import base64, math, os, re, sys
S = sys.argv[1]; F = S + '/fig'
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
def kb(p): return f"{os.path.getsize(p)/1024:.1f} KB"
def svgin(p):
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'<\?xml[^>]*>\s*', '', t); t = re.sub(r'<!DOCTYPE[^>]*>\s*', '', t)
    t = re.sub(r'<metadata>[\s\S]*?</metadata>', '', t)
    return re.sub(r'<svg ', '<svg style="width:100%;height:auto" ', t, count=1)
LAB = 'font-family="EB Garamond, Georgia, serif" font-weight="700" font-size="34" text-anchor="middle"'
# --- hand SVG 1: Euclid I.1, exact construction; labels only those printed (A B C D)
A=(260,300); B=(510,300); r=250; h=r*math.sqrt(3)/2; C=(385,300-h); D=(385,300+h)
f1 = f'''<svg viewBox="-10 20 800 590" style="width:100%;height:auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two equal circles with centres A and B, each passing through the other's centre, meeting at C above and D below; the equilateral triangle ABC is drawn.">
<g fill="none" stroke="#1a1a1a" stroke-width="4"><circle cx="{A[0]}" cy="{A[1]}" r="{r}"/><circle cx="{B[0]}" cy="{B[1]}" r="{r}"/>
<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}"/></g>
<g {LAB} fill="#1a1a1a"><text x="{A[0]-40}" y="{A[1]+12}">A</text><text x="{B[0]+40}" y="{B[1]+12}">B</text>
<text x="{C[0]}" y="{C[1]-16:.1f}">C</text><text x="{D[0]}" y="{D[1]+44:.1f}">D</text></g></svg>'''
# --- hand SVG 2: Euclid IV.10-11, regular pentagon + all diagonals in a circle; isosceles triangle with base angles 72 deg.
cx,cy,R = 330,330,280
ang=[90,18,306,234,162]  # D, E, top-right, top-left, C (degrees, y down)
P=[(cx+R*math.cos(math.radians(a)), cy+R*math.sin(math.radians(a))) for a in ang]
edges=' '.join(f'{x:.1f},{y:.1f}' for x,y in P)
diag=''.join(f'<line x1="{P[i][0]:.1f}" y1="{P[i][1]:.1f}" x2="{P[(i+2)%5][0]:.1f}" y2="{P[(i+2)%5][1]:.1f}"/>' for i in range(5))
b=250; th=(b/2)*math.tan(math.radians(72)); H=(760,640); G=(760+b,640); Fp=(760+b/2,640-th)
f2 = f'''<svg viewBox="0 0 1080 720" style="width:100%;height:auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A regular pentagon inscribed in a circle, with all five diagonals forming a star; three vertices lettered C, D, E. Beside it an isosceles triangle FGH whose base angles are each double the angle at F.">
<g fill="none" stroke="#1a1a1a" stroke-width="4"><circle cx="{cx}" cy="{cy}" r="{R}"/><polygon points="{edges}"/>{diag}
<polygon points="{H[0]},{H[1]} {G[0]},{G[1]} {Fp[0]:.1f},{Fp[1]:.1f}"/></g>
<g {LAB} fill="#1a1a1a"><text x="{P[4][0]-40:.1f}" y="{P[4][1]+12:.1f}">C</text><text x="{P[0][0]:.1f}" y="{P[0][1]+48:.1f}">D</text>
<text x="{P[1][0]+40:.1f}" y="{P[1][1]+12:.1f}">E</text><text x="{Fp[0]:.1f}" y="{Fp[1]-20:.1f}">F</text>
<text x="{H[0]}" y="{H[1]+48}">H</text><text x="{G[0]}" y="{G[1]+48}">G</text></g></svg>'''
# --- HTML table demo for the counter grid: letters as read; value marks rows 1-3 read, rows 4+ UNVERIFIED (overbars unresolved on this scan)
L='ABCDEFGHIKLM'
rows=[]
marks=['i','x','c','i','x̄','c','xc','cc','mc','xc','cc','']
for r_ in range(12):
    cells=[]
    for c_ in range(12):
        k=c_-r_
        if k<0: cells.append((L[12+k],''))
        else: cells.append((L[k], marks[r_]))
    rows.append(cells)
rows[4][9]=('F','A ⚑')   # the plate seems to print A, not X, under F in row 5
rows[11][0]=('B','A')    # bottom-left cell prints B over A
def cell(r_,l,m):
    doubt = r_>=3 and m and m!='A'
    return f'<td><b>{l}</b>{"<br><i class=" + chr(34) + ("doubt" if doubt else "") + chr(34) + ">" + m + "</i>" if m else ""}</td>'
table='<table class="grid">'+''.join('<tr>'+''.join(cell(ri,l,m) for l,m in row)+'</tr>' for ri,row in enumerate(rows))+'</table>'
# reconstructed letter pattern must match what was read: check row 2 col 1 = A x, row 12 = B/A C D ... M A
def fig(title, note, items):
    cols=''.join(f'<div class="m"><h4>{h}</h4><div class="box">{body}</div><p class="cap">{cap}</p></div>' for h,body,cap in items)
    return f'<section><h2>{title}</h2><p class="note">{note}</p><div class="row">{cols}</div></section>'
def img(p,alt): return f'<img alt="{alt}" src="data:image/png;base64,{b64(p)}">'
out=[]
out.append(fig('1. Euclid I.1 — the equilateral triangle on a given line (PL 63.1329–1330, p. 670)',
 'Geometric and lettered: the drawing is fully determined by the construction the text describes.',
 [('A. Scan crop (400 dpi, grey)', img(F+'/f1-euclid-i1-raw.png','scan'), kb(F+'/f1-euclid-i1-raw.png')+' · exactly what Migne printed, including the woodcut’s wobble and specks'),
  ('B. Cleaned 1-bit crop', img(F+'/f1-euclid-i1-clean.png','clean'), kb(F+'/f1-euclid-i1-clean.png')+' · sharper on screen; still a picture of the plate'),
  ('C. Auto-traced vector (potrace)', svgin(F+'/f1-euclid-i1-trace.svg'), kb(F+'/f1-euclid-i1-trace.svg')+' · scales cleanly; keeps the plate’s exact lines, broken arcs and specks, letters become shapes'),
  ('D. Redrawn SVG (exact construction)', f1, f'{len(f1)/1024:.1f} KB · crisp, tiny, accessible (letters are real text). Idealises the woodcut: only the letters the plate prints')]))
out.append(fig('2. Euclid IV.10–11 — the pentagon in a circle, and the triangle with base angles double the vertex (p. 670)',
 'Geometric; the plate letters only C, D, E and F, G, H (the two top vertices are unlettered on the plate). The woodcut’s pentagon is irregular and one diagonal is broken.',
 [('A. Scan crop', img(F+'/f2-star-raw.png','scan'), kb(F+'/f2-star-raw.png')),
  ('B. Cleaned 1-bit crop', img(F+'/f2-star-clean.png','clean'), kb(F+'/f2-star-clean.png')),
  ('C. Auto-traced vector', svgin(F+'/f2-star-trace.svg'), kb(F+'/f2-star-trace.svg')+' · keeps the broken diagonal (a printing fault) as a broken line'),
  ('D. Redrawn SVG (regular pentagon)', f2, f'{len(f2)/1024:.1f} KB · the construction Euclid describes; the woodcut’s irregularity and break are NOT reproduced (would need a note)')]))
out.append(fig('3. The hill with its measurements (PL 63.1351, p. 681)',
 'Freehand surveyor’s drawing with numerals (850, 200, 750, 1400). Nothing to construct from: any redraw would be our invention.',
 [('A. Scan crop', img(F+'/f3-hill-raw.png','scan'), kb(F+'/f3-hill-raw.png')),
  ('B. Cleaned 1-bit crop', img(F+'/f3-hill-clean.png','clean'), kb(F+'/f3-hill-clean.png')),
  ('C. Auto-traced vector', svgin(F+'/f3-hill-trace.svg'), kb(F+'/f3-hill-trace.svg')),
  ('D. Redrawn', '<div class="no">Not attempted: no geometry to draw from. Option: the scan or trace plus the numerals as text in a caption, so they are searchable and readable aloud.</div>','')]))
out.append(fig('4. The table of counters (PL 63.1352C, p. 681)',
 'This is a TABLE printed as a block: 12×12 counters A–M with value marks. As text it would be searchable and translatable; but the value marks (overbars, dots) decide the numbers and are not reliably legible on our scan from row 4 down.',
 [('A. Scan crop', img(F+'/f4-grid-raw.png','scan'), kb(F+'/f4-grid-raw.png')),
  ('B. Cleaned 1-bit crop', img(F+'/f4-grid-clean.png','clean'), kb(F+'/f4-grid-clean.png')+' · the halftone-like block thresholds badly'),
  ('C. Auto-traced vector', svgin(F+'/f4-grid-trace.svg'), kb(F+'/f4-grid-trace.svg')),
  ('D. HTML table (FORMAT DEMO ONLY)', table, 'Letters as printed. <span class="doubt">Grey</span> marks are UNVERIFIED (overbars unresolved at 800 dpi); ⚑ the plate seems to print A for X in one cell. A real transcription needs a stint with the second printing.')]))
css='''body{font-family:Georgia,serif;background:#F2EAD8;color:#1a1a1a;max-width:1400px;margin:2rem auto;padding:0 1rem}
h1{font-size:1.6rem}h2{font-size:1.15rem;border-top:2px solid #1E3B2C;padding-top:1rem;margin-top:2.5rem}
.row{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}.m h4{margin:.2rem 0 .4rem;font-size:.9rem;color:#7E2D26}
.box{background:#fff;border:1px solid #C3A343;padding:.5rem;min-height:120px;display:flex;align-items:center;justify-content:center}
.box img{max-width:100%;height:auto}.cap{font-size:.8rem;color:#444}.note{font-size:.9rem}
.no{font-size:.85rem;font-style:italic;color:#555;padding:1rem}
table.grid{border-collapse:collapse;font-size:.62rem;line-height:1.05}table.grid td{border:1px solid #333;padding:1px 2px;text-align:center;vertical-align:top}
.doubt{color:#999}@media(max-width:900px){.row{grid-template-columns:1fr 1fr}}'''
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>A8 Geometria — figure reproduction test</title><style>{css}</style></head><body>
<h1>Boethius A8 <i>Geometria</i> (PL 63.1307–1352): four ways to reproduce a figure</h1>
<p>Four figures of four kinds, each shown four ways: <b>A</b> the scan as cut from our PDF, <b>B</b> the same cleaned to black and white,
<b>C</b> an automatic vector tracing of B, <b>D</b> a fresh drawing (or, for the table, HTML). Migne’s volumes are public domain, so A–C can be published freely.</p>
{"".join(out)}</body></html>'''
open(S+'/A8-FIGURE-TEST.html','w',encoding='utf-8').write(html)
print('written', os.path.getsize(S+'/A8-FIGURE-TEST.html')//1024, 'KB')
