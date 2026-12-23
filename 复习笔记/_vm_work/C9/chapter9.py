"""AS Chemistry 9701 · Topic 9. Layout, vector diagrams and editable pages."""
import fitz, re, io, math, os, collections
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from functools import lru_cache
P = Path(__file__).resolve().parents[2] / '主题9_周期性.pdf'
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
        fmt(X, y + 19, '主题 9    Chemical periodicity   周期性', 18.2, 'b', nav)
        fmt(X, y + 41, 'CAIE AS Chemistry 9701   ｜   考纲 2025–2027', 10.1, 'r', gray)
        ln(X, y + 51, R, y + 51, nav, 1.55)
        adv(60)
    else:
        fmt(X, 33, '9701     AS CHEMISTRY     /     9', 8.85, 'z', nav)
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
        fmt(X, 818, 'AS Chemistry    /    9     Chemical periodicity', 8.7, 'a', gray)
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
    doc.set_metadata({'title': '主题 9\u3000周期性 | AS Chemistry 9701', 'subject': '2025–2027 · Chemical periodicity'})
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

start('9.1   Atomic and ionic radii', '9.1     Atomic and ionic radii   原子半径与离子半径')
syl(('1', 'describe qualitatively (and indicate the periodicity in) the variations in atomic radius, ionic radius, melting point and electrical conductivity of the elements'))
tag('Periodicity')
en('The regular repetition of properties as elements are arranged in order of increasing atomic number.')
zh('同族元素的最外层电子排布相似。每逢新的一周期，电子开始填入更外一层，半径又增大。')
plots(('Atomic radius','Na Mg Al Si P S Cl',[1,.85,.69,.53,.45,.39,.35],[]),
      ('Ionic radius','Na⁺ Mg²⁺ Al³⁺ P³⁻ S²⁻ Cl⁻',[.49,.34,.25,1,.87,.83],[2,3]),133)
tag('Describe   ·   Na to Cl')
en('Atomic radius decreases across the period.',
   'Ionic radius decreases from Na⁺ to Al³⁺, increases sharply to P³⁻, then decreases to Cl⁻.')
tag('Explain   ·   Why do the radii decrease within each series?')
en('Nuclear charge increases.',
   'The number of occupied electron shells stays the same and shielding is similar.',
   'The nucleus attracts the outer electrons more strongly.')
tbl(['Ions|Electrons per ion|Occupied shells|Largest → smallest',
     'Cations|10   (2, 8)|2|Na⁺  >  Mg²⁺  >  Al³⁺',
     'Anions|18   (2, 8, 8)|3|P³⁻  >  S²⁻  >  Cl⁻'],[18,26,24,32],11)
box('为什么出现跳跃？','Al³⁺ 失去了整个第三层，P³⁻ 却有完整的第三层。两组各自等电子，跨组时要先数电子层。Si 通常形成共价键，常见简单离子的图中跳过 Si。')
h('Comparing an atom with its ion')
en('Mg²⁺ is smaller than Mg because the atom loses its entire outer shell.',
   'S²⁻ is larger than S because two extra electrons increase repulsion within the same shell.',
   'The nuclear charge is unchanged in each case.')
warn('Na 原子比 S 大，形成离子后却是 Na⁺ 比 S²⁻ 小。')
zh('同主题 1。Na 至 Cl 电负性逐项增大。第一电离能整体上升，Al 和 S 处各有一次回落。')
end()

start('9.1   Melting point and conductivity','9.1     Melting point and electrical conductivity   熔点与导电性')
syl(('2','explain the variation in melting point and electrical conductivity in terms of the structure and bonding of the elements'))
plots(('Melting point','Na Mg Al Si P S Cl Ar',[.22,.545,.555,1,.187,.23,.103,.05],[3,5]),
      ('Electrical conductivity','Na Mg Al Si P S Cl Ar',[.49,.64,1,.037,0,0,0,0],[2]),137)
zh('定性示意。P 取白磷，S 取 S₈。右图放大了 Si 与绝缘体的差别。')
tag('Lattice structure')
tbl(['Na, Mg, Al|Si|P₄, S₈, Cl₂|Ar',
     'giant metallic|giant covalent|simple molecular|monatomic'],[24,24,30,22],10.8,3.3,first=False)
tag('Describe   ·   Melting point')
en('It rises from Na to a maximum at Si, falls sharply at P, rises at S, then falls to Ar.')
tag('Explain   ·   Na, Mg and Al')
en('Each atom contributes more delocalised electrons, from one in Na to three in Al.',
   'The positive ions have a higher charge and a smaller radius.',
   'The electrostatic attraction between positive ions and delocalised electrons is stronger.',
   'More energy is needed to overcome the stronger metallic bonds.')
en('From Mg to Al the ionic radius decreases less than from Na to Mg, so the melting point rises less.')
tag('Explain   ·   Si and the sharp fall to P')
en('Si has a giant covalent (giant molecular) lattice. Each atom bonds to four others.',
   'Much energy is required to break many strong covalent bonds.',
   'White phosphorus consists of P₄ molecules. Only weak intermolecular forces are overcome.')
tag('Explain   ·   S₈, P₄, Cl₂ and Ar')
en('The number of electrons per particle decreases in the order S₈ > P₄ > Cl₂ > Ar.',
   'Fewer electrons give weaker instantaneous dipole–induced dipole forces.',
   'Less energy is needed to overcome these forces, so the melting point decreases.')
warn('熔化 S₈ 时只克服分子间作用力，环内 S–S 键保留。Ar 的粒子是单个原子。')
h('Electrical conductivity')
en('Conductivity increases from Na to Al as the number of delocalised electrons per atom increases.',
   'These electrons are free to move through the metal lattice and carry charge.',
   'Si is a semiconductor with very few mobile charge carriers at room temperature.',
   'P₄, S₈, Cl₂ and Ar have no mobile ions or delocalised electrons.')
end()

start('9.2   Elements and oxidation numbers','9.2     Reactions of the elements   单质的反应与氧化数')
syl(('1','describe, and write equations for, the reactions of the elements with oxygen (to give Na₂O, MgO, Al₂O₃, P₄O₁₀, SO₂), chlorine (to give NaCl, MgCl₂, AlCl₃, SiCl₄, PCl₅) and water (Na and Mg only)'),
    ('2','state and explain the variation in the oxidation number of the oxides (Na₂O, MgO, Al₂O₃, P₄O₁₀, SO₂ and SO₃ only) and chlorides (NaCl, MgCl₂, AlCl₃, SiCl₄, PCl₅ only) in terms of their outer shell (valence shell) electrons'))
tag('Burning in oxygen')
tbl(['Equation|Observation',
     '4Na + O₂ → 2Na₂O|yellow flame, white solid',
     '2Mg + O₂ → 2MgO|brilliant white light, white ash',
     '4Al + 3O₂ → 2Al₂O₃|powder burns brightly, white solid',
     'P₄ + 5O₂ → P₄O₁₀|bright white flame, dense white smoke',
     'S + O₂ → SO₂|yellow solid melts, blue flame, colourless gas'],[43,57],11.1,3.7)
zh('Na 按普通氧化物写。铝块有致密氧化膜。S 燃烧主要生成 SO₂，再氧化可得 SO₃。')
en('White phosphorus ignites readily in air. Silicon needs strong heating to react with oxygen.')
tag('Heating in chlorine   ·   The yellow-green colour fades as Cl₂ is used up.')
tbl(['Equation|Observation / product on cooling',
     '2Na + Cl₂ → 2NaCl|yellow flame, white smoke of NaCl',
     'Mg + Cl₂ → MgCl₂|white solid',
     '2Al + 3Cl₂ → 2AlCl₃|white fumes condense to a white solid',
     'Si + 2Cl₂ → SiCl₄|colourless liquid',
     'P₄ + 10Cl₂ → 4PCl₅|white fumes, white or pale yellow solid'],[43,57],11.1,3.7)
zh('磷用过量 Cl₂，生成 PCl₅。白磷在反应式里写 P₄。')
tag('Water   ·   Na and Mg')
en('2Na(s) + 2H₂O(l) → 2NaOH(aq) + H₂(g)')
en('Sodium floats, melts into a ball, fizzes and disappears, leaving a colourless solution.')
en('Mg(s) + 2H₂O(l) → Mg(OH)₂(s) + H₂(g)      very slow',
   'Mg(s) + H₂O(g) → MgO(s) + H₂(g)                vigorous on heating')
zh('冷水只见极少气泡，热镁在水蒸气中发白光，留下白色固体。详见主题 10 第 2 页。')
tag('Explain   ·   Maximum oxidation number')
en('The maximum oxidation number rises by one per element, from +1 to +6 in the oxides of Na to S and from +1 to +5 in the chlorides of Na to P.',
   'Each successive atom has one more outer-shell electron available for bonding.',
   'Chlorine is reduced from 0 in Cl₂ to −1 in each of these chlorides.')
warn('SO₂ 中 S 为 +4。SO₃ 中 S 为 +6，才是最高氧化数。')
end()

start('9.2   Oxides in water','9.2     Oxides and water   氧化物的结构、酸碱性与 pH')
syl(('3','describe, and write equations for, the reactions, if any, of the oxides Na₂O, MgO, Al₂O₃, SiO₂, P₄O₁₀, SO₂ and SO₃ with water including the likely pHs of the solutions obtained'),
    ('6','explain the variations and trends in 9.2.2, 9.2.3, 9.2.4 and 9.2.5 in terms of bonding and electronegativity'))
tag('Describe   ·   From Na to S')
tbl(['Oxide|Structure and bonding|Acid / base character',
     'Na₂O, MgO|giant ionic|basic',
     'Al₂O₃|giant ionic, some covalent character|amphoteric',
     'SiO₂|giant covalent, four O around each Si|acidic',
     'P₄O₁₀, SO₂, SO₃|simple molecular, covalent|acidic'],[24,49,27])
tag('Explain   ·   Why do the oxides become more acidic?')
en('Electronegativity increases across the period.',
   'The difference in electronegativity between the element and oxygen decreases.',
   'Bonding changes from predominantly ionic to covalent.',
   'In basic ionic oxides, oxide ions accept protons.     O²⁻ + 2H⁺ → H₂O',
   'The molecular oxides of phosphorus and sulfur react with water to form acids.')
h('Adding the oxides to water')
tbl(['Equation or change|Observation|Likely pH',
     'Na₂O + H₂O → 2NaOH\nNaOH   sodium hydroxide|solid disappears, solution gets hot|12–14',
     'MgO + H₂O → Mg(OH)₂|slow, white suspension|8–10',
     'Al₂O₃, SiO₂    no reaction|white solid remains|—',
     'P₄O₁₀ + 6H₂O → 4H₃PO₄\nH₃PO₄   phosphoric(V) acid|vigorous, solid disappears, colourless solution|≈ 2',
     'SO₂ + H₂O ⇌ H₂SO₃|colourless gas dissolves|≈ 2–3',
     'SO₃ + H₂O → H₂SO₄|very exothermic, acid mist|≈ 1'],[49,37,14],10.6,4)
zh('pH 是常见量级，随浓度改变。H₃PO₄ 是弱酸，部分电离也能使 pH 降到约 2。')
tag('Explain   ·   MgO gives a lower pH than Na₂O')
en('Mg(OH)₂ is only sparingly soluble in water.',
   'The concentration of OH⁻ ions is lower than in the solution formed from Na₂O.')
box('表中的横线填 7 吗？','Al₂O₃ 和 SiO₂ 都不溶，也不与水反应。问水的 pH 有何变化，答 no change。问所得溶液的 pH，说明没有形成这种氧化物的溶液。SiO₂ 能与热浓碱反应，因此仍属酸性氧化物。')
end()

start('9.2   Acid–base reactions','9.2     Acid–base reactions   中和与两性')
syl(('4','describe, explain, and write equations for, the acid / base behaviour of the oxides Na₂O, MgO, Al₂O₃, P₄O₁₀, SO₂ and SO₃ and the hydroxides NaOH, Mg(OH)₂ and Al(OH)₃ including, where relevant, amphoteric behaviour in reactions with acids and bases (sodium hydroxide only)'))
tag('Amphoteric')
en('An amphoteric substance can react with both acids and bases.')
h('Basic oxides and hydroxides   ·   with dilute HCl')
tbl(['Oxide + acid|Hydroxide + acid',
     'Na₂O + 2HCl → 2NaCl + H₂O|NaOH + HCl → NaCl + H₂O',
     'MgO + 2HCl → MgCl₂ + H₂O|Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O'],[47,53],11)
en('The white solids dissolve in excess acid. No gas is evolved.')
zh('Na、Mg 的氧化物和氢氧化物都呈碱性，与 NaOH 无中和反应。')
h('Al₂O₃ and Al(OH)₃   ·   amphoteric')
tag('Acting as bases   ·   with acid')
en('Al₂O₃ + 6HCl → 2AlCl₃ + 3H₂O',
   'Al(OH)₃ + 3HCl → AlCl₃ + 3H₂O')
tag('Acting as acids   ·   with aqueous NaOH')
en('Al₂O₃ + 2NaOH + 3H₂O → 2Na[Al(OH)₄](aq)',
   'Al(OH)₃ + NaOH → Na[Al(OH)₄](aq)')
zh('两种白色固体都可溶于酸或过量强碱。若题目指定 NaAlO₂，配成 Al₂O₃ + 2NaOH → 2NaAlO₂ + H₂O。')
tag('Adding NaOH dropwise, then in excess, to Al³⁺(aq)')
tbl(['A few drops|In excess',
     'Al³⁺(aq) + 3OH⁻(aq) → Al(OH)₃(s)|Al(OH)₃(s) + OH⁻(aq) → [Al(OH)₄]⁻(aq)',
     'A white precipitate forms.|It dissolves to give a colourless solution.'],[46,54],10.6,3.4,first=False)
warn('换成过量氨水，Al(OH)₃ 不溶。换成 Mg²⁺，白色 Mg(OH)₂ 也不溶于过量 NaOH。')
h('Acidic oxides   ·   with excess NaOH')
en('SiO₂ + 2NaOH → Na₂SiO₃ + H₂O                hot, concentrated NaOH',
   'P₄O₁₀ + 12NaOH → 4Na₃PO₄ + 6H₂O',
   'SO₂ + 2NaOH → Na₂SO₃ + H₂O',
   'SO₃ + 2NaOH → Na₂SO₄ + H₂O')
zh('PO₄³⁻ 为 phosphate(V)。4 个 PO₄³⁻ 需 12 个 Na⁺。SO₂ 和 SO₃ 中 S 的氧化数在中和前后不变。')
end()

start('9.2   Chlorides in water','9.2     Chlorides and water   溶解、水解与现象')
syl(('5','describe, explain, and write equations for, the reactions of the chlorides NaCl, MgCl₂, AlCl₃, SiCl₄, PCl₅ with water including the likely pHs of the solutions obtained'))
tag('Describe   ·   Anhydrous chlorides added to water')
tbl(['Chloride|Equation in excess water|Observation|pH ≈',
     'NaCl\nwhite solid|NaCl(s) → Na⁺(aq) + Cl⁻(aq)|solid dissolves, colourless solution|7',
     'MgCl₂\nwhite solid|MgCl₂(s) → Mg²⁺(aq) + 2Cl⁻(aq)|solid dissolves, no misty fumes|6.5–7',
     'AlCl₃\nwhite solid|AlCl₃ + 6H₂O → [Al(H₂O)₆]³⁺ + 3Cl⁻|solid disappears, gets hot, misty fumes with little water|3',
     'SiCl₄\ncolourless liquid|SiCl₄(l) + 2H₂O(l) →\nSiO₂(s) + 4HCl(aq)\nSiCl₄   silicon(IV) chloride|misty fumes and a white precipitate|1–2',
     'PCl₅\nwhite solid|PCl₅(s) + 4H₂O(l) →\nH₃PO₄(aq) + 5HCl(aq)|misty fumes, colourless solution|1–2'],[17,45,27,11],10.6,5.2)
zh('pH 随用量改变。白雾在液面上方，白色沉淀或悬浊物在液体里。PCl₅ 固体也可呈淡黄色。')
h('Why does the pH fall?')
tag('NaCl and MgCl₂   ·   dissociation')
en('Water separates and hydrates the ions in the ionic lattice.',
   'Na⁺ and Cl⁻ do not hydrolyse appreciably, so the solution is neutral.',
   'Hydrated Mg²⁺ undergoes slight hydrolysis, so the solution can be slightly acidic.')
tag('AlCl₃   ·   hydrolysis of the hydrated aluminium ion')
en('Al³⁺ is smaller and more highly charged than Mg²⁺. It has a higher charge density.',
   'It attracts electron density from the oxygen atoms of the surrounding water molecules.',
   'This weakens the O–H bonds, so a proton is released.',
   '[Al(H₂O)₆]³⁺(aq) ⇌ [Al(H₂O)₅(OH)]²⁺(aq) + H⁺(aq)')
tag('SiCl₄ and PCl₅   ·   hydrolysis of covalent chlorides')
en('These covalent chlorides react vigorously with water, producing hydrogen chloride.',
   'HCl dissolves and ionises in water to give a strongly acidic solution.')
box('白雾和白色固体分别是什么？','HCl 气体本身无色，遇湿空气中的水形成盐酸小液滴，看到的是白雾。SiCl₄ 水解还会生成不溶的 SiO₂。PCl₅ 完全水解生成的两种酸都留在溶液中。')
end()

start('9.2–9.3   Bonding and prediction','9.2–9.3     Bonding and prediction   由性质推结构与元素')
syl(('9.2.7','suggest the types of chemical bonding present in the chlorides and oxides from observations of their chemical and physical properties'))
tag('Explain   ·   NaCl and SiCl₄ (silicon tetrachloride)')
en('The electronegativity difference between Na and Cl is larger than that between Si and Cl.',
   'NaCl has a giant ionic lattice. SiCl₄ consists of discrete covalent molecules.')
tbl(['Evidence|Particle model|Example',
     'High m.p., conducts when molten|Ions are fixed in the solid but mobile in the melt.|NaCl, MgO',
     'High m.p., molten liquid does not conduct|Many strong covalent bonds must be broken. There are no mobile charges.|SiO₂',
     'Low m.p., pure liquid does not conduct|Weak forces between molecules. No mobile ions or delocalised electrons.|SiCl₄'],[35,48,17],10.6,4.1)
warn('SiCl₄ 形成的酸性溶液能导电，载流的是反应产生的离子。判断原物质时看纯液体。')
h('Aluminium chloride   ·   AlCl₃ and Al₂Cl₆')
en('Small, highly charged Al³⁺ strongly polarises Cl⁻, giving substantial covalent character.')
# The dots show lone pairs only. Each bond uses a line or an arrow.
def lone_pair(x, t, vertical=False, colour=ink):
    for d in (-1.93, 1.93):
        ell(x if vertical else x+d, y+t+d if vertical else y+t, 1.03, 1.03,
            colour, colour, .18)

frame(107)
for x,terminal,side in [(148,109,-1),(257,296,1)]:
    C(x,57,'Al',12.4,'z',nav)
    for t in (24,81):
        C(terminal,t+4,'Cl',11.7,'a')
        bond(x+side*8,53+(t-53)*.20,terminal-side*9,t+(53-t)*.19)
        lone_pair(terminal,t-9)
        lone_pair(terminal,t+9)
        lone_pair(terminal+side*10,t,True)
for t,side in [(22,1),(84,-1)]:
    C(202.5,t+4,'Cl',11.7,'z',teal)
    bond(202.5-side*46,53+(t-53)*.17,202.5-side*9,t+(53-t)*.17)
    arr(202.5+side*9,y+t+(53-t)*.17,202.5+side*45,y+53+(t-53)*.19,teal,1.4)
    for dx in (-5.1,5.1):
        lone_pair(202.5+dx,t-side*9,False,teal)
ln(318,y+9,318,y+98,linecol,.7)
for i,u in enumerate(['Each bridging Cl donates a lone pair',
                      'to an electron-deficient Al atom.',
                      'Each Al is tetrahedrally coordinated.']):
    fmt(331,y+18+15.4*i,u,11.4,'r',ink)
ln(331,y+59,535,y+59,linecol,.5)
fmt(331,y+76,'4 terminal Cl × 3 lone pairs',11.3,'b',ink)
fmt(331,y+94,'2 bridging Cl × 2 lone pairs',11.3,'b',teal)
close(107)
en('Al₂Cl₆ has six ordinary covalent bonds, two coordinate bonds and 4 × 3 + 2 × 2 = 16 lone pairs.')
zh('点叉图中，普通键的两个电子由 Al 和 Cl 各提供一个。配位键的两个电子都由桥上的 Cl 提供。')
zh('固态无水 AlCl₃ 为层状晶格。升华后的蒸气中有 Al₂Cl₆，升至更高温度可解离成平面三角形的 AlCl₃。')
en('Liquid PCl₅ is described as simple molecular, with covalent P–Cl bonds.')
zh('气态 PCl₅ 为三角双锥。固态若给出 [PCl₄]⁺ 和 [PCl₆]⁻，两种离子分别为四面体和八面体。')
h('9.3     Chemical periodicity of other elements')
syl(('1','predict the characteristic properties of an element in a given group by using knowledge of chemical periodicity'),
    ('2','deduce the nature, possible position in the Periodic Table and identity of unknown elements from given information about physical and chemical properties'))
tag('Predict   ·   Al → Ga')
en('Elements in the same group have similar outer-shell electronic configurations.',
   'Ga forms Ga₂O₃. Like Al₂O₃, it reacts with both acids and strong bases.',
   'Ga₂O₃ + 2NaOH + 3H₂O → 2Na[Ga(OH)₄]')
zh('由化学式推价态，再看物性。第三周期熔点最高且为半导体的是 Si，导电性最强且氧化物两性的是 Al。')
end()

if __name__ == '__main__':
    gen()
