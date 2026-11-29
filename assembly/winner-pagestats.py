"""Per-page stats for a contest PDF (agent-1, issue #2): words, images >=150 px, calc-like lines.
Rough heuristics. Needs poppler-utils (pdfinfo, pdftotext, pdfimages). Usage: python3 assembly/winner-pagestats.py FILE.pdf [-v]
Page kinds: "calc" = >=3 lines containing "=" and a digit; "figure" = >=1 image and <200 words; else "text"."""
import re, subprocess, sys, collections
pdf = sys.argv[1]
info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
imgs = collections.Counter()
lst = subprocess.run(['pdfimages', '-list', pdf], capture_output=True, text=True).stdout.splitlines()[2:]
for l in lst:
    f = l.split()
    if len(f) > 4 and f[2] == 'image' and int(f[3]) >= 150 and int(f[4]) >= 150:
        imgs[int(f[0])] += 1
eq = re.compile(r'(=\s*[-+]?\d|\d\s*[×x\*/^]\s*\d|\d\s*(km|m|kg|t|kW|MW|W|N|Pa|kPa|rpm|m/s|g|K|°C|%|s|mSv|Sv|J|m2|m²|m3|m³)\b)')
rows = []
for p in range(1, pages + 1):
    t = subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout
    w = len(t.split())
    calc = sum(1 for l in t.splitlines() if '=' in l and re.search(r'\d', l))
    nums = len(eq.findall(t))
    rows.append((p, w, imgs[p], calc, nums))
txt = fig = calcp = 0
for p, w, i, c, n in rows:
    kind = 'calc' if c >= 3 else ('figure' if i >= 1 and w < 200 else 'text')
    txt += kind == 'text'; fig += kind == 'figure'; calcp += kind == 'calc'
print(f'pages {pages}; text-dominant {txt}; figure-dominant {fig}; calc pages (>=3 "=" lines) {calcp}')
print(f'total words {sum(r[1] for r in rows)}; words/page {sum(r[1] for r in rows)/pages:.0f}; images>=150px {sum(r[2] for r in rows)}; pages with >=1 image {sum(1 for r in rows if r[2])}')
print(f'"=" lines with digits {sum(r[3] for r in rows)}; numeric-with-unit hits {sum(r[4] for r in rows)}')
if '-v' in sys.argv:
    for r in rows: print('p%02d words %4d img %2d eq %2d num %3d' % r)
