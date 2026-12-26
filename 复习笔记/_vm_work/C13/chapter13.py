"""AS Chemistry 9701 · Topic 13. Layout, vector diagrams and editable pages."""
import fitz, re, io, math, os, collections
import argparse
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from functools import lru_cache
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('--output', type=Path, help='Path to the unmarked PDF before the MS step')
P = cli.parse_args().output or Path(__file__).resolve().parents[2] / '主题13_有机化学基础.pdf'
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
        fmt(X, y + 19, '主题 13    Introduction to organic chemistry', 18.2, 'b', nav)
        fmt(X, y + 41, 'CAIE AS Chemistry 9701   ｜   考纲 2025–2027', 10.1, 'r', gray)
        ln(X, y + 51, R, y + 51, nav, 1.55)
        adv(60)
    else:
        fmt(X, 33, '9701     AS CHEMISTRY     /     13', 8.85, 'z', nav)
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
        fmt(X, 818, 'AS Chemistry    /    13     Organic chemistry', 8.7, 'a', gray)
        fmt(R, 818, '%02d    /    %02d' % (no, len(pages)), 8.7, 'z', nav, 'r')
        offset = 0
        for obj in op + [('RESET',)] + ops:
            action, *v = obj
            if action == 'G':
                offset += v[0] * min(scale, 1.07)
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
    doc.set_metadata({'title': '主题 13\u3000Introduction to organic chemistry | AS Chemistry 9701', 'subject': '2025–2027 · An introduction to AS Level organic chemistry'})
    data = doc.tobytes(deflate=True, garbage=4)
    doc.close()
    P.write_bytes(data)
    print(P)

def C(x, t, s, sz=11.4, k='a', col=ink):
    fmt(x, y + t, s, sz, k, col, 'c')

def bond(x1, t1, x2, t2, cl=ink, lw=1.15):
    ln(x1, y + t1, x2, y + t2, cl, lw)

def chain(pts, cl=ink):
    poly([(x, y + t) for x, t in pts], None, cl, 1.28)

def wedge(x, t, u, v, rev=False, cl=ink):
    dx = u - x
    dy = v - t
    d = math.hypot(dx, dy)
    a = dy / d * 4.7
    b = -dx / d * 4.7
    if rev:
        for i in range(1, 8):
            q = i / 7
            bond(x + q * (dx - a), t + q * (dy - b), x + q * (dx + a), t + q * (dy + b), cl, 0.97)
    else:
        poly([(x, y + t), (u + a, y + v + b), (u - a, y + v - b), (x, y + t)], cl, cl, 0.4)

def frame(H):
    gap(3)
    rect(K, y, w, H, 'FFFFFF', linecol, 0.6)

def close(H):
    adv(H)
    gap(4)

def label(x, t, s):
    C(x, t, s, 9.55, 'z', nav)

def dots(x, t):
    for j in [-1.8, 1.8]:
        ell(x, y + t + j, 0.84, 0.84, blue, blue, 0.15)


# Each start/end pair defines a single page.
start('13.1   Hydrocarbons and functional groups', '13.1     Hydrocarbons and functional groups')
syl(('1', 'define the term hydrocarbon as a compound made up of C and H atoms only'), ('2', 'understand that alkanes are simple hydrocarbons with no functional group'), ('3', 'understand that the compounds in the table on pages 29 and 30 contain a functional group which dictates their physical and chemical properties'))
tag('Hydrocarbon')
en('A hydrocarbon is a compound containing carbon and hydrogen only.', 'An alkane is a saturated, open-chain hydrocarbon with no functional group.')
tag('Functional group')
en('An atom or group of atoms responsible for the characteristic reactions of a compound.')
zh('Functional group 也影响物性。Alcohol 分子间有 hydrogen bonding，沸点通常比 Mᵣ 相近的 alkane 高。')
h('Which functional group is present?')
tbl(['Homologous series|Functional group|Structure|Example', 'alkane|none|C–C and C–H only¹|CH₃CH₂CH₃', 'alkene|C=C bond|C=C|CH₂=CHCH₃', 'halogenoalkane|halogen|R–X|CH₃CH₂CH₂Cl', 'alcohol|hydroxyl|R–OH|CH₃CH₂CH₂OH', 'aldehyde|carbonyl|R–C(=O)H|CH₃CH₂CHO', 'ketone|carbonyl|R–C(=O)–R′|CH₃COCH₃', 'carboxylic acid|carboxyl|R–C(=O)OH|CH₃CH₂COOH', 'ester|ester|R–C(=O)O–R′|CH₃CH₂COOCH₃', 'amine (primary)|amine / amino|R–NH₂|CH₃CH₂CH₂NH₂', 'nitrile|nitrile|R–C≡N|CH₃CH₂C≡N'], [25, 24, 24, 27], 10.65, 3.5)
zh('¹ Alkanes 只含 single bonds，methane 只含 C–H。X 为 halogen。R、R′ 通常是相同或不同的 alkyl groups。')
zh('Aldehyde、carboxylic acid 和 ester 的 carbonyl carbon 也可连 H，如 HCHO、HCOOH 和 HCOOCH₃。')
tag('How to distinguish carbonyl compounds')
en('An aldehyde has at least one H bonded to its carbonyl carbon.', 'A ketone has two carbon atoms bonded to its carbonyl carbon.')
box('一个 C=O 属于哪个 functional group？', '看 carbonyl carbon 是否还以 single bond 连 O。若连 –OH，整个 –COOH 是 carboxyl group。若连 –OR′，整个 –COOR′ 是 ester group。两者都不另算 ketone，–COOH 中的 –OH 也不另算 alcohol。')
warn('只写 contains carbon and hydrogen 会把 ethanol 也包括进去。定义必须有 only。')
end()



start('13.1   Formulas and skeletal structures', '13.1     Formulas   从结构读出 molecular formula')
syl(('4', 'interpret and use the general, structural, displayed and skeletal formulas of the classes of compound stated in the table on pages 29 and 30'), ('6', 'deduce the molecular and/or empirical formula of a compound, given its structural, displayed or skeletal formula'))
tag('General formula')
en('A general formula represents all members of a homologous series.')
tbl(['Open-chain series|General formula|Minimum n', 'alkane  /  alkene with one C=C|CₙH₂ₙ₊₂   /   CₙH₂ₙ|1   /   2', 'halogenoalkane  /  alcohol|CₙH₂ₙ₊₁X   /   CₙH₂ₙ₊₁OH|1   /   1', 'aldehyde  /  ketone|CₙH₂ₙO|1   /   3', 'carboxylic acid  /  ester|CₙH₂ₙO₂|1   /   2', 'primary amine  /  nitrile|CₙH₂ₙ₊₃N   /   CₙH₂ₙ₋₁N|1   /   2'], [47, 35, 18], 10.65, 3.5)
zh('n 为总碳数。表中除 alkene 外均无 C=C 或 C≡C。各类 derivatives 只含一个所列 functional group。')
h('One molecule, five representations     Butanoic acid')
frame(107)
label(189, 17, 'Displayed formula')
label(426, 17, 'Skeletal formula')
for i in range(4):
    x = 139 + 26 * i
    C(x, 65, 'C')
    if i < 3:
        C(x, 40, 'H')
        C(x, 90, 'H')
        bond(x, 44, x, 54)
        bond(x, 68, x, 79)
        bond(x + 6, 61, x + 20, 61)
C(113, 65, 'H')
bond(119, 61, 133, 61)
C(217, 40, 'O')
for x in [215.3, 218.7]:
    bond(x, 44, x, 54)
bond(223, 61, 237, 61)
C(243, 65, 'O')
bond(249, 61, 263, 61)
C(269, 65, 'H')
chain([(365, 78), (390, 63), (415, 78), (440, 63), (461, 75)])
for x in [438.4, 441.6]:
    bond(x, 64, x, 41)
C(440, 37, 'O')
fmt(462, y + 81, 'OH', 11.5, 'a')
bond(312, 15, 312, 91, linecol, 0.6)
close(107)
tbl(['Formula|What it shows|Butanoic acid', 'Structural|How the atoms are connected.|CH₃CH₂CH₂COOH', 'Molecular|The actual number of atoms of each element in one molecule.|C₄H₈O₂', 'Empirical|The simplest whole-number ratio of the atoms of each element.|C₂H₄O'], [22, 52, 26], 10.65, 3.7)
tag('How to read a skeletal formula')
en('Each unlabelled end or vertex represents a carbon atom.', 'Add enough H atoms to give each carbon a total bond order of four.')
zh('先数 C，再补 H。从左到右是 CH₃、CH₂、CH₂、C，最后别漏掉 –OH 自带的 H。')
warn('Displayed formula 画全所有原子和键，包括 O–H。Skeletal formula 写出 heteroatoms 及其所连的 H。')
box('快速验算 H 的数目', '普通中性闭壳层分子只含 C、H、O、N 和 halogens 时，从 2C + 2 起算。每个 N 加 1，每个 halogen 减 1，每个独立环或 π bond 减 2。O 本身不改基数，但 C=O 要扣掉两个 H。')
end()



start('13.1   Systematic naming', '13.1     Systematic naming   从结构到名称')
syl(('5', 'understand and use systematic nomenclature of simple aliphatic organic molecules with functional groups detailed in the table on pages 29 and 30, up to six carbon atoms (six plus six for esters, straight chains only for esters and nitriles)'))
tag('Choose and number the parent chain')
en('Choose the longest chain containing the principal functional group and the required C=C.', 'Give the principal suffix the lowest possible locant, then the C=C, then substituents.')
zh('碳数 1–6 对应 meth-, eth-, prop-, but-, pent-, hex-。–CHO、–COOH 和 –C≡N 中的 C 就是 C1。')
tbl(['Structure|Systematic name|Where numbering starts', 'CH₃CH(CH₃)CH₂CH₃|2-methylbutane|nearer the branch', 'CH₂=CHCH₂Cl|3-chloroprop-1-ene|nearer C=C', 'CH₃CHBrCH₃|2-bromopropane|Br on C2', 'CH₂=CHCH₂OH|prop-2-en-1-ol|nearer –OH', '(CH₃)₂CHCHO|2-methylpropanal|–CHO is C1', 'CH₃COCH₂CH₃|butan-2-one|nearer C=O', 'CH₃CH(OH)COOH|2-hydroxypropanoic acid|–COOH is C1', 'CH₃CH₂CH₂NH₂|propan-1-amine|nearer –NH₂', 'CH₃CH₂C≡N|propanenitrile|–C≡N is C1'], [33, 37, 30], 10.7, 3.6)
zh('相同 substituent 重复出现时用 di-、tri-，每个位置都写。按字母排序时忽略 di-、tri-。')
zh('例如 CH₃C(Br)(CH₃)CH₂CH₃ 写成 2-bromo-2-methylbutane。数字间用逗号，数字与字母间用短横。')
h('Esters   先找连在 O 上的 alkyl group')
frame(84)
C(170.5, 34, 'CH₃CH₂C', 15, 'z', nav)
C(174, 58, 'propanoate', 11.3, 'b', nav)
C(224, 34, 'O', 15, 'z', nav)
bond(205, 28, 217, 28, nav)
bond(197.5, 22, 197.5, 14, nav)
bond(200.5, 22, 200.5, 14, nav)
C(199, 12, 'O', 11.3, 'z', nav)
bond(231, 28, 250, 28, teal)
C(267, 34, 'CH₃', 15, 'z', teal)
C(268, 58, 'methyl', 11.3, 'b', teal)
arr(303, y + 32, 336, y + 32, gray)
fmt(353, y + 37, 'methyl', 13.7, 'b', teal)
fmt(399, y + 37, 'propanoate', 13.7, 'b', nav)
C(425, 59, 'alcohol part first', 10, 'a', gray)
close(84)
zh('先写 alcohol 的 alkyl group 名，空一格写 acid 对应的 alkanoate 名。反写 CH₃OCOCH₂CH₃ 不改名称。')
tag('Primary, secondary or tertiary?')
en('Count the carbon atoms directly bonded to the carbon bearing –OH or –X.')
tbl(['Primary   1°|Secondary   2°|Tertiary   3°', 'RCH₂OH   /   RCH₂X|R₂CHOH   /   R₂CHX|R₃COH   /   R₃CX'], [1, 1, 1], 10.7, 3.7)
zh('(CH₃)₃CCH₂OH 中的 CH₂ 只接一个 C，仍是 primary alcohol。判断是否为 primary amine，要数 N 上的 hydrocarbon groups。')
end()



start('13.2   Homologous series and bond fission', '13.2     Homologous series and bond fission')
syl(('1', 'interpret and use the following terminology associated with types of organic compounds and reactions:'), ('(a)–(d)', '(a) homologous series   (b) saturated and unsaturated   (c) homolytic and heterolytic fission   (d) free radical, initiation, propagation, termination'))
tag('Homologous series')
en('A family of organic compounds with the same general formula and similar chemical properties.', 'Successive members differ by a CH₂ unit.')
zh('同一 homologous series 的 functional group 类型相同，alkanes 都没有。\nStraight-chain alkanes 的 carbon chain 越长，London dispersion forces 越强，沸点越高。')
tag('Saturated and unsaturated')
en('A saturated hydrocarbon contains only single bonds.', 'An unsaturated hydrocarbon contains at least one C=C or C≡C bond.')
box('CₙH₂ₙ 一定是 alkene 吗？', 'Cyclohexane 和 hexene 都是 C₆H₁₂。前者是 cycloalkane，C–C 全为 single bonds，仍属 saturated hydrocarbon。后者含 C=C。判断是否 saturated，要看 C 之间的键，不能只看 molecular formula。')
h('Which atom takes the bonding electrons?')
tag('Homolytic fission')
en('The covalent bond breaks and each atom takes one electron from the bonding pair.')
tag('Heterolytic fission')
en('The covalent bond breaks and one atom takes both electrons from the bonding pair.')
tbl(['Bond in CH₃Br|Products|Where do the two electrons go?', 'Homolytic fission|CH₃•  +  Br•|one to C and one to Br', 'Heterolytic fission|CH₃⁺  +  Br⁻|both to Br'], [32, 26, 42], 10.6, 2.65)
tag('Free radical')
en('A free radical is a species with one or more unpaired electrons.')
warn('Unpaired electron 用 • 表示。CH₃•、CH₃⁺ 和 CH₃⁻ 分别有 9、8 和 10 个电子，不能把点写成电荷。')
h('Free-radical substitution   以 methane 的 chlorination 为例')
tbl(['Stage|What happens|Equation', 'Initiation|Radicals form by homolytic fission under UV light.|Cl₂ → 2Cl•', 'Propagation|A radical reacts to form a new radical.|Cl• + CH₄ → HCl + CH₃•\nCH₃• + Cl₂ → CH₃Cl + Cl•', 'Termination|Two radicals combine to form a molecule. No radical is formed.|CH₃• + Cl• → CH₃Cl\n2CH₃• → C₂H₆\n2Cl• → Cl₂'], [20, 42, 38], 10.65, 2.35)
zh('两步 propagation 相加，约去 Cl• 和 CH₃•，得 CH₄ + Cl₂ → CH₃Cl + HCl。Termination 也可得到 CH₃Cl，但不再产生 free radicals。')
end()



start('13.2   Reaction types and redox equations', '13.2     Types of reaction   怎样判断？')
syl(('1(f)', 'addition, substitution, elimination, hydrolysis, condensation'), ('1(g)', 'oxidation and reduction (in equations for organic redox reactions, the symbol [O] can be used to represent one atom of oxygen from an oxidising agent and the symbol [H] to represent one atom of hydrogen from a reducing agent)'))
tag('Addition')
en('Two or more molecules combine to form a single product.', 'CH₂=CH₂ + HBr → CH₃CH₂Br')
tag('Substitution')
en('An atom or group of atoms is replaced by another atom or group.', 'CH₃CH₂Br + OH⁻ → CH₃CH₂OH + Br⁻')
tag('Elimination')
en('Atoms or groups are removed from a molecule, forming a multiple bond.', 'CH₃CH₂Br + OH⁻ → CH₂=CH₂ + Br⁻ + H₂O')
zh('以 RBr 为例，NaOH(aq) 主要引起 substitution。用热 ethanolic NaOH 则发生 elimination，脱去 Br 和相邻 C 上的 H，形成 C=C。')
tag('Hydrolysis')
en('A bond is broken by reaction with water.', 'CH₃COOCH₃ + H₂O ⇌ CH₃COOH + CH₃OH')
tag('Condensation')
en('Two molecules join together with the elimination of a small molecule, such as water.', 'CH₃COOH + CH₃OH ⇌ CH₃COOCH₃ + H₂O')
zh('Hydroxy acid 分子内的 –OH 与 –COOH 也能发生 condensation，失去 H₂O 形成 cyclic ester。')
h('Oxidation and reduction')
tbl(['Change|In terms of O and H|At a carbon atom', 'Oxidation|gain of O or loss of H|oxidation number increases', 'Reduction|loss of O or gain of H|oxidation number decreases'], [24, 36, 40], 10.75, 3.6)
tag('Balance using [O] and [H]')
en('CH₃CH₂OH + [O] → CH₃CHO + H₂O', 'CH₃CHO + [O] → CH₃COOH', 'CH₃CHO + 2[H] → CH₃CH₂OH', 'CH₃COOH + 4[H] → CH₃CH₂OH + H₂O')
box('为什么 carboxylic acid 的 reduction 需要 4[H]？', '–COOH 变成 –CH₂OH，多两个 H、少一个 O。这个 O 另需两个 H 形成 H₂O，共需 4[H]。反过来，primary alcohol 经 aldehyde 生成 carboxylic acid，合并上方两步共需 2[O]。')
warn('Alkene 的 hydrogenation 是 addition 和 reduction。加 Br₂ 时 C 升价、Br 降价，也是 redox。')
end()



start('13.2   Mechanisms and curly arrows', '13.2     Mechanisms   电子对从哪里移到哪里？')
syl(('1(e)', 'nucleophile, electrophile, nucleophilic, electrophilic'), ('2', 'understand and use the following terminology associated with types of organic mechanisms: (a) free-radical substitution (b) electrophilic addition (c) nucleophilic substitution (d) nucleophilic addition (in organic reaction mechanisms, the use of curly arrows to represent movement of electron pairs is expected; the arrow should begin at a bond or a lone pair of electrons)'))
tag('Nucleophile and electrophile')
en('A nucleophile is an electron-pair donor. It attacks an electron-deficient centre.', 'An electrophile is an electron-pair acceptor. It attacks an electron-rich region.')
zh('OH⁻、CN⁻ 和 NH₃ 提供 lone pair，H⁺ 和 carbocation 接受电子对。中性分子也可参与。\nAlkene 的 π electrons 使 Br₂ 极化，靠近 C=C 的一端成为 Brδ⁺。')
tag('Curly arrows')
en('A full curly arrow shows the movement of a pair of electrons.')
zh('箭头从 lone pair 或键出发。成键时指向受体原子，heterolytic fission 时从原键指向取得电子对的原子。')
h('Electrophilic addition   C=C + HBr')
frame(84)
C(122, 48, 'H₂C', 12)
C(175, 48, 'CH₂', 12)
for a in [42, 46]:
    bond(136, a, 161, a)
C(218, 48, 'H', 12)
C(261, 48, 'Br', 12)
bond(225, 44, 250, 44)
C(228, 31, 'δ+', 9, 'a', red)
C(262, 32, 'δ−', 9, 'a', nav)
curve((148, y + 42), (156, y + 7), (193, y + 6), (214, y + 39))
curve((237, y + 44), (236, y + 70), (262, y + 71), (262, y + 51))
arr(281, y + 44, 307, y + 44)
C(350, 48, 'CH₃CH₂⁺', 12)
C(388, 48, '+', 11)
C(414, 48, 'Br⁻', 12)
dots(401, 43)
curve((401, y + 43), (397, y + 13), (358, y + 15), (353, y + 37))
arr(435, y + 44, 457, y + 44)
C(502, 48, 'CH₃CH₂Br', 12)
close(84)
zh('π bond 向 H 供电子，H–Br 发生 heterolytic fission。Br⁻ 用 lone pair 进攻 C⁺。反应按第一步命名。')
h('Nucleophilic substitution   C–Br + OH⁻')
frame(78)
C(134, 46, 'HO⁻', 12)
dots(149, 41)
C(183, 46, '+', 11)
C(220, 46, 'H₃C', 12)
bond(235, 42, 269, 42)
C(281, 46, 'Br', 12)
C(229, 29, 'δ+', 9, 'a', red)
C(282, 29, 'δ−', 9, 'a', nav)
curve((149, y + 41), (164, y + 5), (193, y + 13), (226, y + 36))
curve((251, y + 42), (250, y + 69), (281, y + 72), (281, y + 50))
arr(313, y + 42, 350, y + 42)
C(431, 46, 'CH₃OH  +  Br⁻', 12)
close(78)
zh('图中两支箭同时画。若指定 SN1，先画 C–Br 的 heterolytic fission，再画 nucleophile 进攻 carbocation。')
h('Nucleophilic addition   C=O + HCN')
frame(94)
C(121, 49, 'N≡C⁻', 11.5)
dots(138, 45)
C(164, 49, '+', 11)
C(208, 49, 'C', 12)
C(208, 19, 'O', 12)
for a in [206.2, 209.8]:
    bond(a, 38, a, 22)
C(185, 66, 'H', 11)
C(232, 66, 'H', 11)
bond(202, 49, 191, 58)
bond(214, 49, 226, 58)
C(222, 46, 'δ+', 9, 'a', red)
C(192, 16, 'δ−', 9, 'a', nav)
curve((138, y + 45), (153, y + 17), (184, y + 19), (201, y + 42))
curve((210, y + 30), (236, y + 27), (234, y + 17), (215, y + 15))
arr(250, y + 44, 275, y + 44)
C(311, 50, 'N≡C–CH₂', 11.5)
bond(317, 39, 317, 24)
C(320, 20, 'O⁻', 11.6)
dots(333, 17)
C(364, 47, '+', 11)
C(388, 48, 'H', 11.5)
bond(395, 44, 415, 44)
C(430, 48, 'C≡N', 11.5)
curve((333, y + 17), (354, y + 7), (381, y + 17), (386, y + 37))
curve((405, y + 44), (404, y + 65), (421, y + 65), (421, y + 51))
arr(448, y + 44, 469, y + 44)
C(510, 40, 'HOCH₂CN', 11)
C(509, 57, '+  CN⁻', 11)
C(320, 81, 'The C end of CN⁻ attacks the carbonyl carbon.', 10.3, 'b', nav)
close(94)
en('O is more electronegative than C, so the carbonyl carbon is δ⁺.')
zh('C=O 的 π electrons 移向 O，得到 O⁻。O⁻ 从 HCN 取得 H⁺，H–C 的电子对回到 C，再生 CN⁻。')
warn('CN⁻ 遇 R–X 时替换 X，遇 C=O 时打开 π bond。Free-radical substitution 的三步见第 4 页。')
end()



start('13.3   Molecular shape and hybridisation', '13.3     Shapes and hybridisation   如何判断形状和 bond angle？')
syl(('1', 'describe organic molecules as either straight-chained, branched or cyclic'), ('2', 'describe and explain the shape of, and bond angles in, molecules containing sp, sp² and sp³ hybridised atoms'))
tag('Carbon skeleton')
frame(81)
chain([(124, 39), (149, 23), (174, 39), (199, 23)])
chain([(281, 42), (312, 24), (343, 42)])
bond(312, 24, 312, 5)
chain([(438, 12), (474, 12), (474, 48), (438, 48), (438, 12)])
for x, s in [(162, 'straight-chained'), (312, 'branched'), (456, 'cyclic')]:
    label(x, 68, s)
close(81)
zh('Straight-chain 指 carbon skeleton 没有分支。Butane 可画成锯齿形，四个 C 不必排在一条直线上。')
tag('How are hybrid orbitals formed?')
en('Atomic orbitals on the same atom mix to form an equal number of hybrid orbitals.')
tbl(['Carbon|Orbitals mixed|Hybrid orbitals formed|Unhybridised p orbitals left', 'sp|one 2s + one 2p|two sp|two', 'sp²|one 2s + two 2p|three sp²|one', 'sp³|one 2s + three 2p|four sp³|none'], [14, 26, 28, 32], 10.7, 3.6)
h('Predict the shape around a carbon atom')
tag('Describe')
frame(120)
C(163, 47, 'C', 12)
C(121, 47, 'H', 12)
C(207, 47, 'C', 12)
bond(214, 43, 232, 43)
C(239, 47, 'H', 12)
bond(129, 43, 156, 43)
for t in [40, 43, 46]:
    bond(170, t, 199, t)
C(313, 47, 'C', 12)
C(360, 47, 'CH₂', 12)
for t in [41, 45]:
    bond(320, t, 344, t)
for v in [1, -1]:
    bond(309, 43 + v * 6, 295, 43 + v * 27)
    C(290, 47 + v * 33, 'H', 11)
C(465, 45, 'C', 12)
bond(465, 33, 465, 16)
C(465, 13, 'H', 11)
bond(458, 44, 435, 52)
C(428, 59, 'H', 11)
wedge(468, 48, 478, 68)
C(482, 80, 'H', 11)
wedge(472, 42, 499, 46, True)
C(506, 51, 'H', 11)
for x, lab, ang in [(163, 'sp     linear', '180°'), (314, 'sp²     trigonal planar', '120°'), (463, 'sp³     tetrahedral', '109.5°')]:
    label(x, 96, lab)
    C(x, 112, ang, 11, 'b', ink)
close(120)
tag('Explain')
en('There are three regions of electron density around each carbon in ethene.', 'They repel one another and arrange themselves as far apart as possible.', 'The arrangement is trigonal planar, with bond angles of approximately 120°.')
zh('每个成键方向算一个 electron domain。C–C、C=C、C≡C 各占一个方向。对中性四价 C，数 σ bonds 即可。')
box('为什么连着 C=C 的 C 不一定是 sp²？', '在 CH₂=C=CH₂ 中，中央 C 只有两个成键方向，为 sp。两端各有三个方向，为 sp²。每个 sp³ C 贡献 4 个 sp³ orbitals，所以 but-2-ene 的两个 methyl groups 共贡献 8 个。')
zh('数 N、O 周围的 electron domains 还要加上 lone pairs。简单 amine 的 N 呈 trigonal pyramidal，alcohol 的 O 呈 bent。Lone pair 的排斥更强，bond angle 小于 109.5°。')
end()



start('13.3   Orbital overlap and planarity', '13.3     σ and π bonds   Orbital overlap and planarity')
syl(('3', 'describe the arrangement of σ and π bonds in molecules containing sp, sp² and sp³ hybridised atoms'), ('4', 'understand and use the term planar when describing the arrangement of atoms in organic molecules, for example ethene'))
tag('σ bond')
en('A σ bond forms by head-on overlap of orbitals along the internuclear axis.')
tag('π bond')
en('A π bond forms by sideways overlap of two parallel, unhybridised p orbitals.', 'The electron density lies above and below the plane of the σ bonds.')
frame(137)
for x, t in [(196, 'σ   head-on overlap'), (430, 'π   sideways overlap')]:
    label(x, 16, t)
bond(313, 12, 313, 125, linecol, 0.6)
ln(107, y + 64, 287, y + 64, gray, 0.7, '[3 3] 0')
for xx, dir, colr in [(150, 1, blue), (244, -1, teal)]:
    ell(xx - dir * 11, y + 64, 11, 7, colr, colr, 0.8, 0.13)
    ell(xx + dir * 30, y + 64, 30, 15, colr, colr, 1.05, 0.19)
    ell(xx, y + 64, 2, 2, ink, ink, 0.4)
C(197, 99, 'internuclear axis', 10, 'a', gray)
C(196, 123, 'sp–sp  in  HC≡CH', 10.5, 'b')
for xx in [404, 456]:
    for v in [-1, 1]:
        ell(xx, y + 65 + v * 19, 12, 19, blue, blue, 0.9, 0.14)
    ell(xx, y + 65, 1.8, 1.8, ink, ink, 0.45)
for v in [-1, 1]:
    ell(430, y + 65 + v * 24, 34, 10, teal, teal, 0.95, 0.17)
bond(405, 65, 454, 65, ink, 1.3)
C(430, 123, 'p–p  in  H₂C=CH₂', 10.5, 'b')
close(137)
en('Electrophiles are attracted to the high electron density of the π bond.')
zh('上下两部分 electron density 合起来只对应一个 π bond。π electrons 离核间轴较远，受原子核的吸引较弱。')
tag('Count the bonds')
tbl(['Bond|σ bonds|π bonds|Orbitals forming the C–C σ bond', 'C–C in ethane|1|0|sp³ with sp³', 'C=C in ethene|1|1|sp² with sp²', 'C≡C in ethyne|1|2|sp with sp'], [30, 14, 14, 42], 10.6, 2.55)
zh('C–H 的 σ bond 来自 C 的 hybrid orbital 与 H 的 1s orbital 重叠。Triple bond 中两组 p orbitals 互相垂直。')
en('CH₂=CH–C≡N   has 6 σ bonds and 3 π bonds.')
zh('先数三根 C–H，再数 C=C、C–C、C≡N 各一个 σ bond。π bonds 共 1 + 2 个，π electrons 数再乘 2。')
h('Which atoms must lie in the same plane?')
tag('Planar')
en('A molecule is planar if all its atoms lie in the same plane.')
tag('Why is ethene planar?')
en('Each carbon is sp² hybridised and has a trigonal planar arrangement.', 'The two p orbitals must remain parallel for sideways overlap.', 'Both carbon atoms and the four H atoms lie in the same plane.')
box('把 ethene 的一个 H 换成 CH₃', 'Propene 的 C=C 两端和直接相连的四个原子在同一平面内，包括 CH₃ 的 C。三个 C 彼此 coplanar，但 CH₃ 的 C 呈 tetrahedral，它的三个 H 不可能全在这个平面内，故整个分子并非 planar。')
end()



start('13.4   Structural isomerism', '13.4     Structural isomerism')
syl(('1', 'describe structural isomerism and its division into chain, positional and functional group isomerism'), ('2', 'describe stereoisomerism and its division into geometrical (cis/trans) and optical isomerism (use of E/Z nomenclature is acceptable but is not required)'))
tag('Structural isomers')
en('Compounds with the same molecular formula but different structural formulae.', 'Their atoms are connected in different ways.')
tag('Stereoisomers')
en('Compounds with the same structural formula but different arrangements of atoms in space.')
tbl(['What changes?|Class|Types', 'Connectivity|structural isomerism|chain, positional, functional group', 'Spatial arrangement only|stereoisomerism|geometrical, optical'], [30, 28, 42], 10.45, 4)
h('Which type of structural isomerism?')
tag('Chain isomerism')
en('The compounds have different carbon skeletons.')
tag('Positional isomerism')
en('The same functional group occupies different positions on the same carbon skeleton.')
tag('Functional group isomerism')
en('The compounds have different functional groups.')
frame(189)
for i, (a, b, nm, form) in enumerate([('CH₃CH₂CH₂CH₃', '(CH₃)₃CH', 'chain', 'C₄H₁₀'), ('CH₃CH₂CH₂OH', 'CH₃CH(OH)CH₃', 'positional', 'C₃H₈O'), ('CH₃CH₂CHO', 'CH₃COCH₃', 'functional group', 'C₃H₆O')]):
    yy = 62 * i
    C(188, yy + 22, a, 12, 'b')
    C(188, yy + 43, ['butane', 'propan-1-ol', 'propanal'][i], 10.1, 'a', gray)
    C(447, yy + 22, b, 12, 'b')
    C(447, yy + 43, ['2-methylpropane', 'propan-2-ol', 'propanone'][i], 10.1, 'a', gray)
    C(317, yy + 21, form, 10.65, 'b', nav)
    C(317, yy + 43, nm, 10.55, 'a', teal)
    if i < 2:
        bond(K + 12, yy + 63, R - 12, yy + 63, linecol, 0.6)
close(189)
box('先核对 molecular formula，再比较谁连谁', 'CH₃CH₂OH 反写为 HOCH₂CH₃ 仍是同一个分子。CH₃OCH₃ 虽也有两个 C，却是 C–O–C，和 ethanol 构成 functional group isomers。')
warn('只写 same empirical formula 不够。Ethene 和 propene 都简化为 CH₂，molecular formula 却不同。')
zh('只需绕一个 single bond 自由旋转就能重合的结构，在本章只计一种。')
end()



start('13.4   Geometrical isomerism', '13.4     Geometrical isomerism   cis and trans')
syl(('3', 'describe geometrical (cis/trans) isomerism in alkenes, and explain its origin in terms of restricted rotation due to the presence of π bonds'), ('5', 'identify chiral centres and geometrical (cis/trans) isomerism in a molecule of given structural formula including cyclic compounds'))
tag('Definition')
en('Geometrical isomers have the same structural formula but different spatial arrangements of groups about a double bond or a ring.')
tag('Why does but-2-ene show geometrical isomerism?')
en('Rotation about the C=C bond is restricted by the π bond.', 'Each carbon of the C=C is attached to two different groups, H and CH₃.')
frame(125)
for x, t in [(201, False), (434, True)]:
    for dx in [-1, 1]:
        z = x + dx * 19
        C(z, 55, 'C', 12.2, 'a')
        for v in [-1, 1]:
            isme = (v == -1) ^ (t and dx == 1)
            s = ('H₃C' if dx < 0 else 'CH₃') if isme else 'H'
            bond(z + dx * 5, 51 + 5 * v, z + 28 * dx, 51 + 22 * v)
            C(z + (42 if isme else 34) * dx, 55 + 26 * v, s, 11.7, 'z' if isme else 'a', teal if isme else ink)
    for a in [49, 53]:
        bond(x - 12, a, x + 12, a)
    label(x, 99, 'trans-but-2-ene' if t else 'cis-but-2-ene')
    C(x, 115, 'CH₃ groups on opposite sides' if t else 'CH₃ groups on the same side', 9.8, 'r', gray)
close(125)
tag('Explain the restriction')
en('Rotation would prevent sideways overlap of the two p orbitals.', 'The π bond would have to break, which requires energy.')
tag('Why does but-1-ene not show geometrical isomerism?')
en('One carbon of the C=C bond is attached to two identical H atoms.')
zh('分别看 C=C 的两端。同一端的两个 groups 必须不同。两端之间允许重复，如上图每端都是 H 和 CH₃。出现 CH₂= 或 =C(CH₃)₂ 时，这个 C=C 不产生 cis–trans isomerism。')
h('Cyclic compounds   比较环的两个面')
en('The ring restricts rotation. Substituents can lie on the same face or on opposite faces of the ring.')
frame(112)
for x, T in [(205, False), (432, True)]:
    chain([(x - 24, 43), (x + 24, 43), (x + 24, 82), (x - 24, 82), (x - 24, 43)])
    for dx in [-1, 1]:
        wedge(x + 24 * dx, 43, x + 41 * dx, 21, T and dx == 1, teal)
        C(x + 45 * dx, 15, 'CH₃', 10.45, 'z', teal)
    label(x, 101, ('trans' if T else 'cis') + '-1,2-dimethylcyclobutane')
close(112)
zh('同为 solid wedges 或同为 hashed wedges 表示同侧，一实一虚表示异侧。比较的是相对朝向，four-membered ring 本身不必是 planar。')
warn('小环中的 C=C 通常没有另一种稳定的 trans configuration。不能见到环中的 C=C 就乘 2。')
end()



start('13.4   Optical isomerism', '13.4     Optical isomerism   Chiral centres and mirror images')
syl(('4', 'explain what is meant by a chiral centre and that such a centre gives rise to two optical isomers (enantiomers) (Candidates should appreciate that compounds can contain more than one chiral centre, but knowledge of meso compounds, or nomenclature such as diastereoisomers is not required.)'))
tag('Chiral centre')
en('A chiral carbon atom is a tetrahedral carbon atom bonded to four different atoms or groups.')
tag('Optical isomers (enantiomers)')
en('A molecule is chiral if it cannot be superimposed on its mirror image.', 'Optical isomers are non-superimposable mirror images of each other.')
tag('Why is butan-2-ol chiral?')
en('Carbon 2 is attached to four different groups: H, OH, CH₃ and CH₂CH₃.')
frame(141)
ln(320, y + 13, 320, y + 117, gray, 0.9, '[3 3] 0')
C(320, 132, 'mirror', 9.3, 'a', gray)
for x, q in [(202, 1), (438, -1)]:
    C(x, 72, 'C', 13, 'a')
    bond(x, 59, x, 29)
    C(x, 24, 'OH', 12, 'z', teal)
    bond(x - 8 * q, 68, x - 46 * q, 83)
    C(x - 68 * q, 90, 'H₃C' if q == 1 else 'CH₃', 12)
    wedge(x + 3 * q, 75, x + 20 * q, 104)
    C(x + 25 * q, 118, 'H', 12)
    wedge(x + 9 * q, 67, x + 45 * q, 60, True)
    C(x + 72 * q, 62, 'CH₂CH₃' if q == 1 else 'H₃CCH₂', 11.3)
close(141)
zh('普通线在纸面内，solid wedge 朝前，hashed wedge 朝后。画全四个 groups，再把整图左右反射。也可固定两个 groups，只交换另外两个一次。')
h('How to find chiral centres')
en('Exclude carbon atoms in double or triple bonds and any carbon carrying two identical groups.', 'Compare the complete groups, following each path to the first point of difference.')
zh('C2 两侧都从 C 开始。再看下一层，左边连 H、H、H，右边连 C、H、H，故 CH₃ 与 CH₂CH₃ 不同。')
box('环上的两条路径算不算不同的 groups？', '看第 10 页的 1,2-dimethylcyclobutane。从 C1 向 C2 走，先遇到带 CH₃ 的 CH，向 C4 走先遇到 CH₂。两条路不同，C1 和 C2 都是 chiral centres。若去掉 C2 的 CH₃，C1 两侧就等价了。')
h('Why can addition to a carbonyl give equal amounts of two enantiomers?')
en('The carbonyl carbon is trigonal planar.', 'In an achiral environment, the nucleophile is equally likely to attack either face.', 'If this creates the only chiral centre, the two enantiomers are produced in equal amounts.')
zh('CH₃CHO 加 HCN 得 CH₃CH(OH)CN，原 carbonyl carbon 连 H、CH₃、OH、CN。换成 CH₃COCH₃，两侧都是 CH₃，产物没有 chiral centre。')
warn('Planar structure 只说明有两个进攻面。还要看两面是否等价、产物是否有四个不同的 groups。')
end()



start('13.4   Deducing possible isomers', '13.4     Deducing possible isomers   怎样列全而不重复')
syl(('6', 'deduce the possible isomers for an organic molecule of known molecular formula'))
h('Which structures should be counted?')
tag('Read the restriction first')
en('For structural isomers, count each different connectivity once.', 'For all isomers, include distinct geometrical and optical isomers as well.')
zh('限定 alcohol 就排除 ether，限定 alkene 就排除 cycloalkane。只给 C₄H₈ 时，后两类都有可能。')
tag('Fix the functional group, then vary the carbon skeleton')
en('Draw each possible carbon skeleton. Place the functional group at non-equivalent positions.')
frame(134)
for i in range(4):
    x = 146 + 115 * i
    if i < 2:
        chain([(x - 37, 51), (x - 16, 39), (x + 5, 51), (x + 26, 39)])
        if i == 0:
            bond(x + 26, 39, x + 40, 47)
            C(x + 49, 53, 'OH', 9.5, 'z', teal)
        else:
            bond(x + 5, 51, x + 5, 69)
            C(x + 5, 80, 'OH', 9.5, 'z', teal)
    else:
        chain([(x - 32, 53), (x - 7, 39), (x + 18, 53)])
        bond(x - 7, 39, x - 7, 16)
        if i == 2:
            bond(x + 18, 53, x + 33, 44)
            C(x + 43, 45, 'OH', 9.5, 'z', teal)
        else:
            bond(x - 7, 39, x - 7, 66)
            C(x - 7, 78, 'OH', 9.5, 'z', teal)
    C(x, 100, ['butan-1-ol', 'butan-2-ol', '2-methylpropan-1-ol', '2-methylpropan-2-ol'][i], 10.05, 'b', nav)
    C(x, 119, ['primary', 'secondary', 'primary', 'tertiary'][i], 9.4, 'a', gray)
close(134)
zh('C₄H₁₀O 限定为 alcohol 时，两种 carbon skeletons 各有两个不等价位置，共 4 种结构。只有 butan-2-ol 有一对 enantiomers，计入 stereoisomers 后共 1 + 2 + 1 + 1 = 5 种。')
h('How to split the carbon atoms in an ester')
en('Include the carbonyl carbon in the acid part. Both parts must contain carbon.')
tbl(['C₄H₈O₂  esters|Acid part + alcohol part|Distinct structures', 'methanoates|1 + 3|HCOOCH₂CH₂CH₃   and   HCOOCH(CH₃)₂', 'ethanoate|2 + 2|CH₃COOCH₂CH₃', 'propanoate|3 + 1|CH₃CH₂COOCH₃'], [22, 29, 49], 10.6, 3.7)
zh('三碳的 alcohol 可用末端或中间的 C 连 O，所以 1 + 3 有两种。\n三碳的 carboxylic acid 必须保留末端 –COOH，所以 3 + 1 只有一种。')
h('When can the number of arrangements be multiplied?')
en('Each independent stereogenic feature can double the count if it gives distinct structures.')
zh('一个能形成 cis–trans isomers 的 C=C 和一个 chiral centre，若各组合互不重复，共 2 × 2 = 4 种。')
box('对称性会让两种画法重合', 'CH₃CH=CHCH=CHCH₃ 两端相同。cis/trans 和 trans/cis 只是从不同一端读同一个分子。因此只有 cis/cis、cis/trans、trans/trans 三种。')
warn('若问 other isomers，最后扣除题目已经给出的结构。问几种产物时，先把相同结构合并。')
end()

if not os.getenv('LAYOUT_ONLY'):
    gen()
