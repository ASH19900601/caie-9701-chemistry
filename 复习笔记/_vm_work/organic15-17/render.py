"""AS Chemistry 9701 · Topics 15–17. Layout, vector diagrams and editable pages."""
import fitz, re, io, math, os, collections
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from functools import lru_cache
import sys, json, csv
HERE = Path(__file__).resolve().parent
topic = int(sys.argv[1])
eng, cn = {15:('Halogen compounds','卤代烃'),16:('Hydroxy compounds','醇'),17:('Carbonyl compounds','醛与酮')}[topic]
P = HERE.parents[1] / f'主题{topic}_{cn}.pdf'
sys.path.insert(0,str(HERE.parent/'MS'))
import evidence
ref, src = json.loads((HERE/'refs.json').read_text())
evidence.SOURCES.update(src)
points = []
FONT_HOME = Path(os.environ.get('CHEM_FONT_ROOT', '/usr/share/fonts'))
nav = '064F93'
blue = '1653BC'
deep = '14355C'
ink = '132134'
red = 'BA341F'
gray = '4C5865'
linecol = 'C6D3E2'
teal = '006F72'
mist = 'EDF3FE'
light = 'F4F5F6'
fonts = {}
bt = {}
for f, name in [('r', 'liberation/LiberationSerif-Regular'), ('b', 'liberation/LiberationSerif-Bold'), ('a', 'liberation/LiberationSans-Regular'), ('z', 'liberation/LiberationSans-Bold'), ('d', 'dejavu/DejaVuSans'), ('e', 'dejavu/DejaVuSans-Bold')]:
    bt[f] = (FONT_HOME / 'truetype' / (name + '.ttf')).read_bytes()
    fonts[f] = fitz.Font(fontbuffer=bt[f])
W = 595.28
H = 841.89
X = 45
R = 551
K = 89
w = R - K
pages = []
y = 0
symbols = collections.defaultdict(set)

@lru_cache(None)
def font(c, k):
    bold = k in 'bze'
    if ord(c) >= 11904 or c in '。，？！、（）：《》「」【】～\u3000':
        return 'j' if bold else 'h'
    if fonts[k].has_glyph(ord(c)):
        return k
    if fonts['d'].has_glyph(ord(c)):
        return 'e' if bold else 'd'
    return 'j' if bold else 'h'

def step(c, k):
    if k in 'jh':
        return 0.95
    return fonts[k].glyph_advance(ord(c))

def width(s, sz, k='r'):
    return sum((step(c, font(c, k)) for c in s)) * sz

def fmt(x, yy, s, sz=11.5, k='r', col=ink, align='l'):
    s = str(s)
    if align != 'l':
        x -= width(s, sz, k) * (1 if align == 'r' else 0.5)
    import itertools
    for f, g in itertools.groupby(s, key=lambda c: font(c, k)):
        a = ''.join(g)
        size = sz * 0.94 if f in 'hj' else sz
        if f in 'hj':
            symbols[f].update(a)
        ops.append(('T', x, yy, a, size, f, col))
        x += sum((step(c, f) for c in a)) * sz
    if x > R + 3 and yy < 792:
        print('right', len(pages) + 1, round(x), s)
    return x

def ln(x1, y1, x2, y2, clr=ink, lw=1.1, dash=None):
    ops.append(('L', x1, y1, x2, y2, clr, lw, dash))

def rect(x, yy, ww, hh, f, edge=None, lw=0.5):
    ops.append(('R', x, yy, ww, hh, f, edge, lw))

def ell(x, yy, rx, ry, edge=ink, fill=None, lw=1, op=1):
    ops.append(('E', x, yy, rx, ry, edge, fill, lw, op))

def poly(pts, f=None, edge=ink, lw=1.1):
    ops.append(('P', pts, f, edge, lw))

def arr(x1, y1, x2, y2, c=ink, lw=1.1, size=5):
    ln(x1, y1, x2, y2, c, lw)
    head(x2, y2, x2 - x1, y2 - y1, c, size)

def head(x, y, a, b, c=ink, l=5):
    d = math.hypot(a, b)
    a /= d
    b /= d
    poly([(x, y), (x - a * l + b * l * 0.46, y - b * l - a * l * 0.46), (x - a * l - b * l * 0.46, y - b * l + a * l * 0.46), (x, y)], c, c, 0.4)

def curve(a, b, c, d, cl=blue):
    ops.append(('C', a, b, c, d, cl))
    head(*d, d[0] - c[0], d[1] - c[1], cl, 5.6)

def split(s, widthmax, sz, k):
    lines = []
    for par in str(s).split('\n'):
        row = ''
        v = 0
        for token in re.findall('[\\x21-\\x7e₀-₉⁺⁻ᵟδ°≡π–σ′·²³αβ→⇌⁰−]+|.', par):
            tw = width(token, sz, k)
            if v + tw > widthmax and row and (token not in '。？”，“！、）.,'):
                lines.append(row.rstrip())
                row = ''
                v = 0
            if not row and token == ' ':
                continue
            row += token
            v += tw
        lines.append(row.rstrip())
    return lines

def lines(x, y0, seq, sz, k, c, lh):
    for l in seq:
        fmt(x, y0 + sz, l, sz, k, c)
        y0 += lh
    return y0

def gap(v):
    global y
    if v > 0:
        ops.append(('G', v))
    y += v

def adv(h):
    global y
    y += h

def para(s, sz=11.8, k='r', c=ink, lh=16.4, after=2, x=K, ww=w):
    global y
    y = lines(x, y, split(s, ww, sz, k), sz, k, c, lh)
    gap(after)

def en(*s):
    for a in s:
        para(a)

def zh(s):
    para(s, 10.35, 'r', gray, 15.6, 3)

def h(s):
    gap(7)
    para(s, 13.35, 'b', nav, 18.2, 3, X, 506)

def tag(s):
    gap(3.4)
    para(s, 11.15, 'b', red, 15, 2.5, 66, 484)

def warn(s):
    gap(2)
    fmt(K, y + 10.3, '!', 10.3, 'z', red)
    para(s, 10.4, 'r', red, 15.2, 2, K + 14, w - 14)

def box(title, s):
    gap(4)
    sz = 10.45
    lh = 15.2
    ls = split(s, w - 24, sz, 'r')
    hh = 28 + len(ls) * lh
    rect(K, y, w, hh, light)
    rect(K, y, 2.5, hh, '99A3AF')
    fmt(K + 11, y + 14.7, '理解   ' + title, 10.35, 'z', gray)
    lines(K + 11, y + 19, ls, sz, 'r', gray, lh)
    adv(hh)
    gap(3)

def syl(*items):
    gap(5)
    top = y
    seq = []
    for id, t in items:
        seq.append((id, split(t, R - X - 56, 10.1, 'r')))
    hh = sum((len(a) * 13.2 + 2 for _, a in seq)) + 10
    rect(X, y, R - X, hh, 'EAF1FC')
    rect(X, y, 2.8, hh, '2675D7')
    m = top + 5
    for id, ls in seq:
        fmt(X + 11, m + 10, id, 9.25, 'z', deep)
        m = lines(X + 45, m, ls, 10.1, 'r', ink, 13.2) + 2
    adv(hh)
    gap(4)

def tbl(rows, cols, sz=10.9, pad=4.1, x=K, first=True):
    gap(3)
    tw = R - x
    cols = [v / sum(cols) * tw for v in cols]
    for i, row in enumerate(rows):
        cells = row.split('|')
        assert len(cells) == len(cols), row
        se = []
        for j, (v, cw) in enumerate(zip(cells, cols)):
            k = 'b' if not i or (first and j == 0) else 'r'
            se.append((split(v, cw - 13, sz, k), k))
        lh = sz * 1.33
        ht = lh * max((len(l) for l, k in se)) + pad * 2
        rect(x, y, tw, ht, 'E3EDFA' if not i else 'F7F9FC' if i % 2 == 0 else 'FFFFFF')
        xx = x
        for j, ((ls, k), cw) in enumerate(zip(se, cols)):
            if j:
                ln(xx, y, xx, y + ht, linecol, 0.5)
            lines(xx + 6, y + pad + (ht - len(ls) * lh - pad * 2) * 0.5, ls, sz, k, nav if not i else ink, lh)
            xx += cw
        ln(x, y + ht, R, y + ht, linecol, 0.52)
        adv(ht)
    gap(4)

def band(t):
    gap(3)
    rect(X, y, R - X, 30, blue)
    fmt(X + 10, y + 20.5, t, 14.25, 'b', 'FFFFFF')
    adv(30)
    gap(2)

def start(name, t):
    global ops, y, key
    ops = []
    y = 35
    key = name
    if not pages:
        fmt(X, y + 19, f'主题 {topic}    {eng}   {cn}', 18.2, 'b', nav)
        fmt(X, y + 41, 'CAIE AS Chemistry 9701   ｜   考纲 2025–2027', 10.1, 'r', gray)
        fmt(R, y+41, '文字题   MS 上标计独立 P2 卷数   /   2015–2025',8.1,'a',teal,'r')
        ln(X, y + 51, R, y + 51, nav, 1.55)
        adv(60)
    else:
        fmt(X, 33, f'9701     AS CHEMISTRY     /     {topic}', 8.85, 'z', nav)
        fmt(R, 33, name, 9.2, 'a', gray, 'r')
        adv(10)
    band(t)

def end():
    total = sum((o[1] for o in ops if o[0] == 'G'))
    k = (787 - y) / total
    print('%02d %d end, gaps %d, ratio %.2f' % (len(pages) + 1, y, total, k))
    pages.append((key, ops, k))

def rgb(c):
    return tuple((int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))) if c else None

def gen():
    global ops
    doc = fitz.open()
    for k, fn in [('h', 'Regular'), ('j', 'Bold')]:
        f = TTFont(str(FONT_HOME / 'opentype/noto' / ('NotoSansCJK-' + fn + '.ttc')), fontNumber=2)
        sub = subset.Subsetter(options=subset.Options(retain_gids=True))
        sub.populate(text=''.join(symbols[k]))
        sub.subset(f)
        buf = io.BytesIO()
        f.save(buf)
        bt[k] = buf.getvalue()
    toc = []
    for no, (t, op, scale) in enumerate(pages, 1):
        p = doc.new_page(width=W, height=H)
        for k, b in bt.items():
            p.insert_font(fontname='F' + k, fontbuffer=b)
        toc.append([1, t, no])
        ops = []
        ln(X, 802, R, 802, linecol, 0.65)
        fmt(X, 818, f'AS Chemistry    /    {topic}     {eng}', 8.7, 'a', gray)
        fmt(R, 818, '%02d    /    %02d' % (no, len(pages)), 8.7, 'z', nav, 'r')
        offset = 0
        for obj in op + [('RESET',)] + ops:
            action, *v = obj
            if action == 'G':
                offset += v[0] * min(scale, 1.6)
            elif action == 'img':
                file, yy, hh = v
                p.insert_image(fitz.Rect(K,yy+offset,R,yy+offset+hh),filename=str(HERE/'figs'/(file+'.png')))
            elif action == 'RESET':
                offset = 0
            elif action == 'T':
                x, yy, s, sz, k, col = v
                p.insert_text((x, yy + offset), s, fontname='F' + k, fontsize=sz, color=rgb(col))
            elif action == 'L':
                x, a, r, b, c, l, d = v
                p.draw_line((x, a + offset), (r, b + offset), color=rgb(c), width=l, dashes=d)
            elif action == 'R':
                x, a, ww, hh, f, e, l = v
                p.draw_rect((x, a + offset, x + ww, a + offset + hh), color=rgb(e), fill=rgb(f), width=l)
            elif action == 'P':
                pts, f, e, l = v
                p.draw_polyline([(x, b + offset) for x, b in pts], color=rgb(e), fill=rgb(f), width=l, closePath=bool(f))
            elif action == 'E':
                x, a, rx, ry, e, f, l, op = v
                p.draw_oval((x - rx, a + offset - ry, x + rx, a + offset + ry), color=rgb(e), fill=rgb(f), width=l, fill_opacity=op)
            elif action == 'C':
                a, b, c, d, col = v
                p.draw_bezier(*[(x, yy + offset) for x, yy in [a, b, c, d]], color=rgb(col), width=1.45)
    doc.set_toc(toc)
    doc.set_metadata({'title':f'主题 {topic}   {cn} | AS Chemistry 9701','subject':f'2025–2027 · {eng}'})
    data = doc.tobytes(deflate=True, garbage=4)
    doc.close()
    P.write_bytes(data)
    print(P)

def point(t, codes, note=''):
    keys=codes.split()
    refs=[ref[i] for i in keys if i.isnumeric()]
    sources=[i for i in keys if not i.isnumeric()]
    for c in sources: assert c in src, c
    n=len({evidence.DB[a]['paper'] for a in refs})
    origin='MS' if n else ('SME' if sources[0].startswith('S') else '课本')
    pg=len(pages)+1
    j=sum(r['p']==pg for r in points)+1
    points.append(dict(c=topic,p=pg,j=j,n=n,raw=t,start=0,stop=len(t),prompt=t,refs=refs,origin=origin,src=sources,note=note))
    sz=11.8
    ls=split(t,w,sz,'r')
    if width(ls[-1],sz)>w-(23 if n else 42):
        words=ls[-1].split()
        ls[-1:]=[' '.join(words[:-2]),' '.join(words[-2:])]
    for s in ls:
        a=fmt(K,y+sz,s,sz,'r')
        adv(16.4)
    if n:
        b=fmt(a+3,y-8,'MS',6.6,'z',teal)
        fmt(b+.4,y-10.9,str(n),5.55,'z',teal)
    else:
        fmt(a+3,y-8,origin+' 无MS',6.45,'z','9D4A16')
    gap(2.2)

def fig(name,hh):
    gap(3)
    ops.append(('img',name,y,hh))
    adv(hh)
    gap(4)

def caption(t):
    fmt((K+R)/2,y+9,t,9.0,'a',gray,'c')
    adv(12)
    gap(3)

def profiles():
    for i in range(2):
        a=K+20+232*i
        b=y+90
        arr(a,b,a+184,b)
        arr(a,b,a,b-84)
        fmt(a+6,b-76,'Energy',9,'a')
        fmt(a+184,b+13,'Progress of reaction',9,'a',gray,'r')
        ln(a+4,b-28,a+27,b-28,blue,1.4)
        ln(a+150,b-9,a+180,b-9,blue,1.4)
        def seg(*pts):
            ops.append(('C',*[(x+a,b-u) for x,u in pts],blue))
        if i==0:
            seg((27,28),(57,28),(54,73),(88,73))
            seg((88,73),(119,73),(115,9),(150,9))
            fmt(a+88,b-78,'SN2',10,'z',nav,'c')
        else:
            seg((27,28),(43,28),(42,73),(62,73))
            seg((62,73),(75,73),(78,42),(91,42))
            seg((91,42),(104,42),(104,58),(116,58))
            seg((116,58),(133,58),(129,9),(150,9))
            fmt(a+65,b-78,'SN1',10,'z',nav,'c')
            fmt(a+91,b-29,'C⁺',10,'z',red,'c')
    adv(110)
    gap(3)

exec(compile((HERE/f'C{topic}.py').read_text(),f'C{topic}.py','exec'))
if not os.getenv('LAYOUT_ONLY'):
    gen()
    evidence.read=lambda _:points
    evidence.template=evidence.template.replace('原稿行号。跨行句按末行定位。','本页文字题标记的顺序。').replace('SME、课本或自拟','SME 或课本')
    evidence.index(topic,P.with_name(f'主题{topic}_MS出处.html'))
    with (HERE/f'C{topic}.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['页.序','文字','依据','独立卷数','题号','补充出处','范围'])
        for r in points:
            writer.writerow([str(r['p'])+'.'+str(r['j']),r['raw'],r['origin'],r['n'],' '.join(r['refs']),' '.join(r['src']),r['note'] or '—'])
