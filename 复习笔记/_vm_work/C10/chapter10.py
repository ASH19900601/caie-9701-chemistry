"""AS Chemistry 9701 · Topic 10. Layout, vector diagrams and editable pages."""
import fitz, re, io, math, os, collections
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from functools import lru_cache
P = Path(__file__).resolve().parents[2] / '主题10_第2族.pdf'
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
        fmt(X, y + 19, '主题 10    Group 2   第 2 族', 18.2, 'b', nav)
        fmt(X, y + 41, 'CAIE AS Chemistry 9701   ｜   考纲 2025–2027', 10.1, 'r', gray)
        ln(X, y + 51, R, y + 51, nav, 1.55)
        adv(60)
    else:
        fmt(X, 33, '9701     AS CHEMISTRY     /     10', 8.85, 'z', nav)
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
        fmt(X, 818, 'AS Chemistry    /    10     Group 2', 8.7, 'a', gray)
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
    doc.set_metadata({'title': '主题 10\u3000第2族 | AS Chemistry 9701', 'subject': '2025–2027 · Group 2'})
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

def frame(H):
    gap(3)
    rect(K, y, w, H, 'FFFFFF', linecol, 0.6)

def close(H):
    adv(H)
    gap(4)

def label(x, t, s):
    C(x, t, s, 9.55, 'z', nav)


def plots(left, right, height=126):
    """Two qualitative traces. None is a missing value, not zero."""
    gap(4)
    rect(K, y, w, height, 'FFFFFF', linecol, .65)
    ln(K+w/2, y+9, K+w/2, y+height-9, linecol, .6)
    for j,(title, labels, values, emphasis) in enumerate([left, right]):
        x = K+w*j/2
        col = [blue,teal][j]
        labels = labels.split()
        assert len(labels)==len(values)
        C(x+w/4,16,title,10.1,'z',nav)
        base = y+height-23
        arr(x+17,base,x+17,y+23,gray,.65,3.6)
        ln(x+17,base,x+w/2-10,base,gray,.65)
        step_x = (w/2-59)/(len(values)-1)
        prev = None
        for i, (text, value) in enumerate(zip(labels,values)):
            xc=x+32+i*step_x
            if value is None:
                continue
            z=base-(height-52)*value
            if prev:
                ln(*prev,xc,z,col,1.5)
            prev=(xc,z)
            mark=red if i in emphasis else col
            ell(xc,z,2.25,2.25,mark,mark,.45)
            C(xc,height-8,text,9.5,'z',red if i in emphasis else ink)
    adv(height)
    gap(4)

start('10.1   Group 2 metals','10.1     Group 2 metals   从 Mg 到 Ba')
syl(('1','describe, and write equations for, the reactions of the elements with oxygen, water and dilute hydrochloric and sulfuric acids'),
    ('4','describe, and make predictions from, the trends in physical and chemical properties of the elements involved in the reactions in 10.1.1 and the compounds involved in 10.1.2, 10.1.3 and 10.1.5'))
tag('Alkaline earth metals   ·   Mg, Ca, Sr, Ba')
en('Group 2 atoms have two outer-shell electrons, ns².     M → M²⁺ + 2e⁻')
tag('Explain   ·   Reactivity increases down Group 2')
en('The outer electrons are further from the nucleus and more shielded by inner shells.',
   'These effects outweigh the increase in nuclear charge.',
   'The attraction between the nucleus and the outer electrons is weaker.',
   'The first and second ionisation energies decrease. The two electrons are lost more easily.',
   'The metals are stronger reducing agents down the group.')
zh('原子和 M²⁺ 的半径都向下增大。同一元素形成 M²⁺ 时失去最外层，所以离子半径小于原子半径。')
plots(('Melting point','Mg Ca Sr Ba',[.2,1,.71,.47],[1]),
      ('Density','Mg Ca Sr Ba',[.25,.16,.61,1],[1]),103)
warn('金属 Mg → Ca 熔点上升、密度下降。Ca → Sr → Ba 熔点下降、密度上升。')
tag('Explain   ·   Melting points of the metals and their oxides')
en('Down the group, the positive ions get larger but their charge stays at +2.')
tbl(['Substance|Why does the melting point fall?',
     'Metals, M\nCa → Ba|Each atom supplies two delocalised electrons. Their attraction to M²⁺ ions weakens. Less energy is needed to overcome metallic bonds.',
     'Oxides, MO\nMgO → BaO|The electrostatic attraction between M²⁺ and O²⁻ ions weakens. Less energy is needed to overcome the ionic bonds.'],[24,76],10.9,3.2)
en('Strong electrostatic attraction between Mg²⁺ and O²⁻ in the giant ionic lattice gives MgO a high melting point.')
zh('MgO 的巨型离子晶格耐高温，可用作炉衬材料（refractory lining）。')
h('Burning in oxygen')
en('2M(s) + O₂(g) → 2MO(s)        A white solid forms.')
tbl(['Metal|Mg|Ca|Sr|Ba',
     'Light / flame|brilliant white|brick-red|scarlet red|apple-green'],[21,22,19,19,19],10.9,4.5)
zh('Mg 燃烧发出耀眼白光，留下白色灰烬。做盐的焰色试验时，Mg²⁺ 没有特征焰色。')
end()

start('10.1   Water and dilute acids','10.1     Water and dilute acids   金属与水、稀酸')
tag('Cold water   ·   M + 2H₂O → M(OH)₂ + H₂')
tbl(['Metal|What is seen in cold water',
     'Mg|Very few bubbles form. A white coating forms slowly.',
     'Ca|Steady effervescence. The water becomes cloudy.',
     'Sr, Ba|Faster bubbling. The metal disappears more rapidly. Less white solid remains under comparable conditions.'],[18,82],11)
tag('Explain   ·   Magnesium in cold water and in steam')
en('Mg(s) + 2H₂O(l) → Mg(OH)₂(s) + H₂(g)',
   'A layer of sparingly soluble Mg(OH)₂ limits contact between Mg and water.',
   'Mg(s) + H₂O(g) → MgO(s) + H₂(g)',
   'Hot magnesium reacts vigorously with steam, giving a bright white light and a white solid.')
zh('H₂O 中氢由 +1 降到 0，水被还原。Mg 由 0 升到 +2，是还原剂。')
h('Calcium in cold water')
en('Ca(s) + 2H₂O(l) → Ca(OH)₂(s) + H₂(g)')
tag('Describe   ·   Observations')
en('The calcium sinks at first.',
   'Bubbles form on the surface of the metal.',
   'The metal gets smaller and eventually disappears in excess water.',
   'The water turns cloudy as a white suspension forms.')
box('为什么 Ba 反应更快，水却可能更清？','冒泡快慢取决于金属失电子的难易。浑浊来自没溶完的氢氧化物。Ba(OH)₂ 比 Ca(OH)₂ 易溶。题目若说明最后是澄清溶液，产物写 (aq)。上式的 (s) 对应出现白色悬浊的情形。')
h('Dilute hydrochloric acid and dilute sulfuric acid')
en('M(s) + 2HCl(aq) → MCl₂(aq) + H₂(g)',
   'Mg(s) + H₂SO₄(aq) → MgSO₄(aq) + H₂(g)',
   'Ca(s) + H₂SO₄(aq) → CaSO₄(s) + H₂(g)')
zh('四种金属遇足量稀盐酸都冒泡、逐渐溶解，得到无色溶液。稀硫酸与 Sr、Ba 反应时，硫酸盐更难溶。')
tag('Explain   ·   Why does calcium stop reacting with excess dilute H₂SO₄?')
en('A white crust of sparingly soluble calcium sulfate forms on the metal.',
   'It does not react with the dilute acid.',
   'It prevents the acid from reaching the remaining calcium, so bubbling stops.')
end()

start('10.1   Oxides, hydroxides and carbonates','10.1     Oxides, hydroxides and carbonates   三类化合物')
syl(('2','describe, and write equations for, the reactions of the oxides, hydroxides and carbonates with water and dilute hydrochloric and sulfuric acids'))
tag('Water')
tbl(['Compound|Change in water|Observation',
     'MO|MO + H₂O → M(OH)₂|MgO reacts slowly. CaO reacts vigorously and gets hot.',
     'M(OH)₂|M(OH)₂(s) ⇌ M²⁺(aq) + 2OH⁻(aq)|The dissolved portion gives an alkaline solution.',
     'MCO₃|insoluble, no visible reaction|White solid remains.'],[17,44,39],10.65,4.2)
zh('氧化物与水的反应向下更剧烈。金属和氧化物都能生成氢氧化物，只有金属与水反应放 H₂。')
h('Dilute acids')
tbl(['Solid|With dilute HCl|With dilute H₂SO₄',
     'MO|MO + 2HCl → MCl₂ + H₂O|MO + H₂SO₄ → MSO₄ + H₂O',
     'M(OH)₂|M(OH)₂ + 2HCl → MCl₂ + 2H₂O|M(OH)₂ + H₂SO₄ → MSO₄ + 2H₂O',
     'MCO₃|MCO₃ + 2HCl →\nMCl₂ + CO₂ + H₂O|MCO₃ + H₂SO₄ →\nMSO₄ + CO₂ + H₂O'],[13,42,45],10.65,4.1)
tag('Describe   ·   With excess dilute HCl')
en('Oxides and hydroxides dissolve to form colourless solutions. No bubbles form.',
   'Carbonates also dissolve, but effervescence is seen as CO₂ is evolved.',
   'MCO₃(s) + 2H⁺(aq) → M²⁺(aq) + CO₂(g) + H₂O(l)')
warn('改用稀硫酸，Ca、Sr、Ba 的硫酸盐可覆盖固体，反应可能提前停止。')
h('The lime cycle   ·   石灰石、生石灰、熟石灰')
tbl(['Process|Equation|Observation',
     'Heat limestone strongly|CaCO₃ → CaO + CO₂|white solid remains, mass falls',
     'Add water to quicklime|CaO + H₂O → Ca(OH)₂|solid crumbles, steam may be seen',
     'Pass CO₂ into limewater|Ca(OH)₂ + CO₂ → CaCO₃ + H₂O|white precipitate forms'],[29,42,29],10.4,3.9)
en('Excess CO₂ dissolves the precipitate.     CaCO₃(s) + CO₂(g) + H₂O(l) → Ca(HCO₃)₂(aq)')
zh('熟石灰是 Ca(OH)₂，石灰水是其澄清水溶液。加水制熟石灰释放大量热。')
tag('Agriculture')
en('CaCO₃ or Ca(OH)₂ neutralises acidic soil and raises its pH.',
   'CaCO₃ is less soluble than Ca(OH)₂, so less is washed away by heavy rain.',
   'Adding lime with an ammonium fertiliser can release NH₃, causing a loss of nitrogen.')
end()

start('10.1   Thermal decomposition','10.1     Thermal decomposition   热分解与热稳定性')
syl(('3','describe, and write equations for, the thermal decomposition of the nitrates and carbonates, to include the trend in thermal stabilities'))
tag('Thermal decomposition')
en('The breakdown of a compound into two or more simpler substances by heating.')
tag('Thermal stability')
en('The ability of a substance to resist decomposition on heating.')
h('Heating the anhydrous salts')
tag('Carbonates')
en('MCO₃(s) → MO(s) + CO₂(g)',
   'A white solid remains. The colourless gas turns limewater milky.')
tag('Nitrates')
en('2M(NO₃)₂(s) → 2MO(s) + 4NO₂(g) + O₂(g)',
   'A white solid remains and a brown gas, NO₂, is evolved.',
   'Oxygen relights a glowing splint.',
   'NO₂ dissolves in water to give an acidic solution. Universal indicator turns from green to red.')
zh('加热水合硝酸盐时，结晶水可先在试管较冷处凝成无色小液滴。强热分解时放出棕色气体。')
tag('Distinguish   ·   MgCO₃, Mg(NO₃)₂ and MgO by heating')
en('Both salts lose mass. Only the nitrate gives brown fumes. MgO remains unchanged.')
tag('Describe   ·   Mg → Ca → Sr → Ba')
en('The thermal stability of both the carbonates and the nitrates increases down the group.',
   'A higher temperature is needed to decompose the salt.')
zh('同类盐在相同加热条件下比较，镁盐更易分解。稳定性决定分解难易，方程式系数决定完全分解的产气量。')
h('Complete decomposition of 1 mol of anhydrous salt')
tbl(['Salt|Solid left|Gases formed|Total gas|Mass lost',
     'MCO₃|1 mol MO|1 mol CO₂|1 mol|44 g',
     'M(NO₃)₂|1 mol MO|2 mol NO₂ + ½ mol O₂|2.5 mol|108 g'],[17,19,32,17,15],10.8,4.8)
zh('108 g = 2 × 46 g + ½ × 32 g。若只问 O₂，物质的量是硝酸盐的一半。')
box('由失重反推金属','1.64 g 无水 M(NO₃)₂ 完全分解后剩下 0.56 g 固体。\n气体质量 = 1.64 − 0.56 = 1.08 g，原盐的物质的量 = 1.08 ÷ 108 = 0.0100 mol。\n原盐的摩尔质量 = 1.64 ÷ 0.0100 = 164 g mol⁻¹。扣去两份 NO₃，金属的相对原子质量为 40，故为 Ca。')
warn('等物质的量的同类盐完全分解，产气量相同。等质量跨类比较时，用每摩尔产气量除以盐的摩尔质量。')
end()

start('10.1   Solubility and precipitation','10.1     Solubility and precipitation   溶解度与沉淀')
syl(('5','state the variation in the solubilities of the hydroxides and sulfates'))
tag('Saturated solution')
en('A solution that contains the maximum amount of dissolved solute at a given temperature.')
tag('State   ·   Mg → Ca → Sr → Ba')
en('The solubility of the hydroxides increases down the group.',
   'The solubility of the sulfates decreases down the group.')
tbl(['In water|Mg|Ca|Sr|Ba',
     'M(OH)₂|very slightly soluble|slightly soluble|more soluble|most soluble',
     'MSO₄|soluble|sparingly soluble|very slightly soluble|virtually insoluble'],[17,21,20,21,21],10.6,4.8)
zh('这一族的硝酸盐和氯化物均易溶，碳酸盐均难溶。CaSO₄ 微溶，在足够稀的溶液里未必看见沉淀。')
tag('Explain   ·   Why does saturated Ba(OH)₂ have a higher pH than saturated Ca(OH)₂?')
en('Barium hydroxide is more soluble than calcium hydroxide at the same temperature.',
   'Each mole of dissolved Ba(OH)₂ or Ca(OH)₂ provides two moles of OH⁻ ions.',
   'The Ba(OH)₂ solution therefore has a higher concentration of OH⁻ ions and a higher pH.')
box('两杯同样多的碱，pH 一定不同吗？','有过量固体时，饱和浓度由溶解度决定。若两份氢氧化物物质的量相同、均完全溶解且溶液体积相同，每摩尔都给出 2 mol OH⁻，两杯的 pH 近似相同。')
h('Distinguishing aqueous Mg²⁺ and Ba²⁺')
tag('Add aqueous sodium sulfate to separate samples.')
en('Ba²⁺ gives a white precipitate. Mg²⁺ gives no visible change.',
   'Ba²⁺(aq) + SO₄²⁻(aq) → BaSO₄(s)')
tag('Alternatively, add aqueous sodium hydroxide to fresh samples.')
en('Mg²⁺ gives a white precipitate, insoluble in excess NaOH. Ba²⁺ gives no visible change.',
   'Mg²⁺(aq) + 2OH⁻(aq) → Mg(OH)₂(s)')
en('Aqueous ammonia also precipitates Mg(OH)₂.     NH₃ + H₂O ⇌ NH₄⁺ + OH⁻')
warn('Na₂CO₃ 不能区分这两种离子。两者都形成白色碳酸盐沉淀。')
tag('Precipitating a carbonate')
en('M²⁺(aq) + CO₃²⁻(aq) → MCO₃(s)')
zh('制备难溶盐时，过滤收集沉淀，用蒸馏水洗去可溶性杂质，再干燥。')
end()

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=P, help='unmarked PDF destination')
    P = parser.parse_args().output
    gen()
