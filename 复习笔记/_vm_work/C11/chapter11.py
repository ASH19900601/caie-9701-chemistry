"""AS Chemistry 9701 · Topic 11. Layout, vector diagrams and editable pages."""
import fitz, re, io, math, os, collections
import argparse
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from functools import lru_cache
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('--output', type=Path, help='Path to the unmarked PDF before the MS step')
P = cli.parse_args().output or Path(__file__).resolve().parents[2] / '主题11_第17族.pdf'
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
        fmt(X, y + 19, '主题 11    Group 17   第 17 族', 18.2, 'b', nav)
        fmt(X, y + 41, 'CAIE AS Chemistry 9701   ｜   考纲 2025–2027', 10.1, 'r', gray)
        ln(X, y + 51, R, y + 51, nav, 1.55)
        adv(60)
    else:
        fmt(X, 33, '9701     AS CHEMISTRY     /     11', 8.85, 'z', nav)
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
        fmt(X, 818, 'AS Chemistry    /    11     Group 17', 8.7, 'a', gray)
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
    doc.set_metadata({'title': '主题 11\u3000第17族 | AS Chemistry 9701', 'subject': '2025–2027 · Group 17'})
    data = doc.tobytes(deflate=True, garbage=4)
    doc.close()
    P.write_bytes(data)
    print(P)


start('11.1   Physical properties', '11.1     Physical properties of the halogens   卤素的物理性质')
syl(('1','describe the colours and the trend in volatility of chlorine, bromine and iodine'),
    ('2','describe and explain the trend in the bond strength of the halogen molecules'),
    ('3','interpret the volatility of the elements in terms of instantaneous dipole–induced dipole forces'))
tag('Halogens   ·   Group 17')
en('Halogen atoms have seven outer electrons (ns²np⁵). They form non-polar diatomic molecules, X₂.')
tbl(['Halogen|Colour and state at 293 K|Colour of vapour',
     'Chlorine, Cl₂|yellow-green gas|yellow-green',
     'Bromine, Br₂|red-brown liquid|red-brown',
     'Iodine, I₂|dark grey solid|purple'],[27,46,27],11.25,4.3)
en('Colours darken down the group. In a solid, X₂ molecules form a simple molecular lattice.')
zh('固体中，X₂ 分子规则排列。向下推到砹（astatine, At），可预测 At₂ 在室温下为深色固体。')
h('Volatility   ·   between molecules')
tag('Definition')
en('Volatility is the ease with which a substance evaporates.')
tag('Describe   ·   Cl₂ → Br₂ → I₂')
en('Volatility decreases. Melting points and boiling points increase.')
tag('Explain')
en('There are more electrons per molecule. The electron cloud is more easily distorted.',
   'The instantaneous dipole–induced dipole forces between molecules are stronger.',
   'More energy is needed to overcome these forces and separate the molecules.')
warn('碘升华时，克服的是 I₂ 分子之间的作用力。紫色蒸气中仍有完整的 I₂ 分子。')
h('Bond strength   ·   within a molecule')
tag('Describe   ·   Cl–Cl > Br–Br > I–I')
en('The X–X covalent bond becomes longer and weaker down the group.')
tag('Explain')
en('The atoms are larger. The bonding orbitals overlap less effectively.',
   'The bonding pair is further from the nuclei and is attracted less strongly.')
zh('F 原子很小，两个 F 上的孤对电子相距近、排斥强，F–F 比 Cl–Cl 弱。含 F₂ 时看题给键能。')
box('比较沸点   Br₂ (59 °C)  <  ICl (97 °C)  <  IBr (116 °C)',
    'Br₂ 和 ICl 均有 70 个电子。ICl 还有永久偶极间作用力（permanent dipole–permanent dipole forces）。\nICl 和 IBr 都有极性。IBr 有 88 个电子，电子云更易变形，瞬时偶极–诱导偶极作用更强。')
end()

start('11.2 / 11.3   Oxidation and displacement','11.2 / 11.3     Halogens and halide ions   氧化性、还原性与置换')
syl(('11.2.1','describe the relative reactivity of the elements as oxidising agents'),
    ('11.3.1','describe the relative reactivity of halide ions as reducing agents'))
h('Halogen molecules   ·   X₂')
tag('Oxidising agent   ·   accepts electrons and is reduced')
en('X₂ + 2e⁻ → 2X⁻                       Oxidation number of X changes from 0 to −1.')
tag('Describe   ·   Oxidising power decreases down the group')
en('Cl₂  >  Br₂  >  I₂')
tag('Explain')
en('The outer shell is further from the nucleus. There is more shielding by inner shells.',
   'These effects outweigh the increase in nuclear charge.',
   'The attraction for an incoming electron is weaker. The halogen gains electrons less readily.')
zh('向下电负性降低。F₂ 氧化性最强。I₂ 仍能作氧化剂，但与热铁反应时只生成 FeI₂，氧化性不足以生成 FeI₃。')
h('Halide ions   ·   X⁻')
tag('Reducing agent   ·   donates electrons and is oxidised')
en('2X⁻ → X₂ + 2e⁻                       Oxidation number of X changes from −1 to 0.')
tag('Describe   ·   Reducing power increases down the group')
en('Cl⁻  <  Br⁻  <  I⁻')
en('The outer electrons are further from the nucleus and more shielded. They are lost more easily.')
zh('在 Cl、Br、I 中，I₂ 最难夺取电子，I⁻ 最易失去电子。若包括 F⁻，它的还原性最弱。')
h('Displacement in aqueous solution')
en('A more reactive halogen displaces a less reactive halogen from a solution of its halide.')
tbl(['Ionic equation|Change in the halide solution',
     'Cl₂(aq) + 2Br⁻(aq) → 2Cl⁻(aq) + Br₂(aq)|colourless to orange-brown',
     'Cl₂(aq) + 2I⁻(aq) → 2Cl⁻(aq) + I₂(aq)|colourless to brown',
     'Br₂(aq) + 2I⁻(aq) → 2Br⁻(aq) + I₂(aq)|brown iodine solution forms'],[59,41],10.85,4.15,first=False)
en('Br₂ removes electrons from I⁻ ions. It is too weak an oxidising agent to oxidise Cl⁻ ions.')
tag('Identifying the halogen   ·   water and hexane')
tbl(['Halogen present|Cl₂|Br₂|I₂',
     'In water|pale green|orange-brown|brown',
     'In hexane|very pale green|orange|purple'],[28,24,25,23],10.9,4.3)
zh('Cl⁻、Br⁻、I⁻ 均无色。没有置换时，原来的卤素仍在。向 NaCl(aq) 加 bromine water，橙色保留。')
zh('Hexane 和 cyclohexane 均与水不互溶，密度较小，形成上层。非极性卤素分子易溶于此 organic layer。')
warn('上层呈紫色只能说明此时有 I₂。它可能由 I⁻ 被氧化而来，也可能是原先加入的 I₂。')
end()

start('11.2 / 11.3   Hydrogen halides and tests','11.2     Hydrogen halides   卤化氢的生成与热稳定性')
syl(('2','describe the reactions of the elements with hydrogen and explain their relative reactivity in these reactions'),
    ('3','describe the relative thermal stabilities of the hydrogen halides and explain these in terms of bond strengths'))
tag('Reactions with hydrogen   ·   Cl₂ reacts at room temperature in UV light')
tbl(['Equation|Conditions and observations',
     'H₂(g) + Cl₂(g) → 2HCl(g)|Explodes in sunlight. The green colour disappears.',
     'H₂(g) + Br₂(g) → 2HBr(g)|Slow on heating. The red-brown colour fades.',
     'H₂(g) + I₂(g) ⇌ 2HI(g)|Reversible on heating. Purple iodine vapour remains.'],[41,59],10.9,3.5,first=False)
zh('HCl、HBr、HI 都是无色气体。密闭瓶冷却时碘凝华，紫色蒸气消失，不能据此推断反应完全。')
tag('Explain   ·   Reactions become less vigorous from Cl₂ to I₂')
en('Electronegativity decreases. The halogens attract incoming electrons less strongly.',
   'They are weaker oxidising agents and oxidise hydrogen less readily.')
zh('从 Cl₂(g) 到 I₂(g)，形成 H–X 键释放的能量越来越少，气态卤素与氢气化合时的放热量也减小。')
tag('Thermal stability   ·   resistance to decomposition on heating')
en('Thermal stability decreases in the order HF > HCl > HBr > HI.',
   'The halogen atom gets larger. Its orbital overlaps less effectively with the H 1s orbital.',
   'The bonding pair is further from the halogen nucleus and is attracted less strongly.',
   'The H–X bond is longer and weaker. Less energy is needed to break it.')
en('2HI(g) ⇌ H₂(g) + I₂(g)              Purple iodine vapour appears on heating HI.')
warn('HCl 到 HI，键的极性减小，电子数增加、色散力增强，沸点升高。HF 有分子间氢键，沸点最高。')
band('11.3     Testing for halide ions   卤离子的检验')
syl(('2(a)','describe and explain the reactions of halide ions with aqueous silver ions followed by aqueous ammonia (the formation and formula of the [Ag(NH₃)₂]⁺ complex is not required)'))
tag('Method')
en('Acidify the solution with dilute nitric acid, then add aqueous silver nitrate.',
   'Ag⁺(aq) + X⁻(aq) → AgX(s)            Add aqueous ammonia to the precipitate.')
zh('稀 HNO₃ 除去 CO₃²⁻ 等干扰离子，避免形成 Ag₂CO₃ 沉淀。HCl 会引入 Cl⁻，造成假阳性。')
tbl(['Ion|Precipitate|Dilute NH₃(aq)|Conc. NH₃(aq)',
     'Cl⁻|white silver chloride, AgCl|dissolves completely|dissolves',
     'Br⁻|cream silver bromide, AgBr|partially dissolves|dissolves',
     'I⁻|yellow silver iodide, AgI|insoluble|insoluble'],[10,36,30,24],10.65,3.25)
zh('氨与 Ag⁺ 形成可溶性配合物。AgBr 在稀氨水中只溶少量，大部分仍留在管底。')
zh('过量稀氨水仍是稀氨水。用足量浓氨水才能完全溶去 AgBr，混合物中剩下的黄色固体是 AgI。')
zh('AgCl 溶于氨水后再加过量稀硝酸，NH₃ 转化成 NH₄⁺，白色 AgCl 重新析出。')
warn('对同一 R 的 R–X，C–I 比 C–Br、C–Cl 弱，iodoalkane 的 hydrolysis 最快，最先出现沉淀。')
end()

start('11.3   Concentrated sulfuric acid','11.3     Halides and concentrated sulfuric acid   卤化物与浓硫酸')
syl(('2(b)','describe and explain the reactions of halide ions with concentrated sulfuric acid, to include balanced chemical equations'))
h('1     Acid–base reaction   ·   all three solid salts')
en('Concentrated sulfuric acid donates a proton to the halide ion.',
   'X⁻ + H₂SO₄ → HX + HSO₄⁻')
tbl(['Salt|First reaction|Gas released',
     'NaCl|NaCl + H₂SO₄ → NaHSO₄ + HCl|hydrogen chloride',
     'NaBr|NaBr + H₂SO₄ → NaHSO₄ + HBr|hydrogen bromide',
     'NaI|NaI + H₂SO₄ → NaHSO₄ + HI|hydrogen iodide'],[15,55,30],11.05,3.6)
zh('只有质子转移，卤素仍为 −1，硫仍为 +6。HX 是无色酸性气体，在潮湿空气中形成白雾。')
h('2     Redox reactions   ·   bromide and iodide')
en('Br⁻ and I⁻ can reduce concentrated sulfuric acid, which acts as an oxidising agent.',
   'The halide ion is the reducing agent. It is oxidised to the halogen.')
tbl(['HX|Further reaction|Change in S',
     'HCl|No further reaction|stays at +6',
     'HBr|2HBr + H₂SO₄ → Br₂ + SO₂ + 2H₂O|+6 → +4',
     'HI|2HI + H₂SO₄ → I₂ + SO₂ + 2H₂O|+6 → +4',
     'HI|6HI + H₂SO₄ → 3I₂ + S + 4H₂O|+6 → 0',
     'HI|8HI + H₂SO₄ → 4I₂ + H₂S + 4H₂O|+6 → −2'],[13,68,19],11.05,3.5)
box('为什么 HI 的系数分别是 2、6、8？',
    '每个 I⁻ 失去一个电子。S 从 +6 降到 +4、0、−2，依次得到 2、6、8 个电子。若生成的 S 和 H₂S 各有 1 mol，合并后两式共需 6 + 8 = 14 mol HI。')
h('Observations')
tbl(['Salt|Observation|Species responsible',
     'NaCl|steamy white fumes|HCl in moist air',
     'NaBr|red-brown vapour or brown liquid|Br₂',
     'NaI|purple vapour or a grey-black solid|I₂',
     'NaI|yellow solid|S',
     'NaI|effervescence (rotten-egg smell)|H₂S'],[15,52,33],10.9,3.25)
zh('SO₂ 无色、有刺激性气味。若起始物为 NaCl(aq)，滴加浓硫酸后溶液仍无色。')
tag('Explain   ·   Why can concentrated H₂SO₄ be used to prepare HCl but not pure HBr or HI?')
en('Cl⁻ is too weak a reducing agent to reduce concentrated H₂SO₄.',
   'HBr and HI are oxidised to Br₂ and I₂. Other gases such as SO₂ can also form.')
zh('浓磷酸能提供 H⁺，在这里不会氧化 I⁻，因此可用来制取 HI。')
end()

start('11.4   Reactions of chlorine','11.4     Reactions of chlorine   氯气的歧化与净水')
syl(('1','describe and interpret, in terms of changes in oxidation number, the reaction of chlorine with cold and with hot aqueous sodium hydroxide and recognise these as disproportionation reactions'),
    ('2','explain, including by use of an equation, the use of chlorine in water purification to include the production of the active species HOCl and ClO⁻ which kill bacteria'))
tag('Disproportionation')
en('The same species is both oxidised and reduced in the same reaction.')
h('Chlorine and aqueous sodium hydroxide')
tag('Cold, dilute NaOH(aq)   ·   sodium chlorate(I), NaClO')
en('Cl₂ + 2NaOH → NaCl + NaClO + H₂O',
   'Cl₂ + 2OH⁻ → Cl⁻ + ClO⁻ + H₂O')
tag('Hot, concentrated NaOH(aq)   ·   sodium chlorate(V), NaClO₃')
en('3Cl₂ + 6NaOH → 5NaCl + NaClO₃ + 3H₂O',
   '3Cl₂ + 6OH⁻ → 5Cl⁻ + ClO₃⁻ + 3H₂O')
tbl(['Conditions|Cl reduced|Cl oxidised|Cl atoms reduced : oxidised',
     'Cold|0 → −1 in Cl⁻|0 → +1 in ClO⁻|1 : 1',
     'Hot|0 → −1 in Cl⁻|0 → +5 in ClO₃⁻|5 : 1'],[20,22,25,33],10.85,4.8)
en('In both reactions, chlorine is oxidised and reduced. Both are disproportionation reactions.')
box('为什么热碱中生成 5 份 NaCl？',
    '一个 Cl 从 0 升至 +5，失去 5 个电子。每个被还原的 Cl 只得到 1 个电子，所以需要另外 5 个 Cl。共 6 个 Cl，来自 3 个 Cl₂。\n若 Cl₂ 过量，每 1 mol NaOH 在冷、热条件下分别生成 ½ mol 和 5/6 mol NaCl。')
en('Sodium chlorate(I) is the active ingredient in household bleach.',
   'On heating, chlorate(I) ions disproportionate.       3ClO⁻ → 2Cl⁻ + ClO₃⁻')
zh('NaClO 也叫 sodium hypochlorite。ClO⁻ 也可写作 OCl⁻。若换成 KOH，净离子方程式不变。')
h('Chlorine and water')
tag('Water purification')
en('Chlorine disproportionates in water to form hydrochloric acid and chloric(I) acid.',
   'Cl₂(aq) + H₂O(l) ⇌ HCl(aq) + HOCl(aq)')
zh('Cl 从 0 变成 HCl 中的 −1 和 HOCl 中的 +1。氯水呈酸性，HCl 也可写成 H⁺(aq) + Cl⁻(aq)。')
tag('Active species')
en('Chloric(I) acid (hypochlorous acid) is a weak acid. It partially dissociates in water.',
   'HOCl(aq) ⇌ H⁺(aq) + ClO⁻(aq)',
   'Both HOCl and ClO⁻ kill bacteria by oxidation.')
warn('问活性分子写 HOCl，问活性离子写 ClO⁻。两者中 Cl 都是 +1。Cl⁻ 是氯离子。')
end()

if not os.getenv('LAYOUT_ONLY'):
    gen()
