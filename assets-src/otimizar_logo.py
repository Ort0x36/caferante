import re, sys
s = open(sys.argv[1]).read(); N = int(sys.argv[3]) if len(sys.argv) > 3 else 2
out = []; cur = None
for m in re.finditer(r'<g([^>]*)>|<path([^>]*)/?>', s):
    if m.group(1) is not None:
        f = re.search(r'fill="([^"]+)"', m.group(1))
        if f: cur = f.group(1)
        continue
    a = m.group(2); d = re.search(r' d="([^"]+)"', a)
    if not d or 'clip-path' not in a: continue
    f = re.search(r'fill="([^"]+)"', a); out.append((f.group(1) if f else cur, d.group(1)))
TOK = re.compile(r'[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)')
def fmt(v):
    s = ('%.' + str(N) + 'f') % v
    if '.' in s: s = s.rstrip('0').rstrip('.')
    if s in ('-0', ''): s = '0'
    if s.startswith('0.'): s = s[1:]
    elif s.startswith('-0.'): s = '-' + s[2:]
    return s
def rnd(d):
    o = ''; prev = ''
    for t in TOK.findall(d):
        if t.isalpha(): o += t; prev = t; continue
        s = fmt(float(t))
        if prev and not prev.isalpha() and not s.startswith('-') and not (s.startswith('.') and '.' in prev): o += ' '
        o += s; prev = s
    return o
merged = []
for fill, d in out:
    if len(d) < 70: continue
    d = rnd(d)
    if merged and merged[-1][0] == fill: merged[-1][1].append(d)
    else: merged.append([fill, [d]])
NAMES = {'#D62026': 'var(--lg-r,#D62026)', '#FAA124': 'var(--lg-o,#FAA124)', '#105A8F': 'var(--lg-a,#105A8F)', '#fff': 'var(--lg-b,#fff)'}
paths = ''.join('<path class="lg-%s" style="fill:%s" d="%s"/>' % ({'#D62026':'r','#FAA124':'o','#105A8F':'a','#fff':'b'}[f], NAMES[f], ''.join(ds)) for f, ds in merged)
open(sys.argv[2], 'w').write('<svg viewBox="0 0 231.08 110.8" aria-hidden="true">' + paths + '</svg>')
print([(f, len(ds)) for f, ds in merged], len(paths), file=sys.stderr)
