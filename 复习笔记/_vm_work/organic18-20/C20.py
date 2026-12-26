# All diagrams use the same width for each of the two participating carbon atoms.
def brack(a,b,t,u,sub=True):
    for x,d in [(a,6),(b,-6)]:
        ln(x,t,x,u,nav);ln(x,t,x+d,t,nav);ln(x,u,x+d,u,nav)
    if sub:text_at(b+10,u+1,'n',11,nav)

def transform(top1,bot1,top2,bot2):
    m=y+41
    for x,r in [(187,False),(424,True)]:
        a,b=x-35,x+35
        for z,t,u in [(a,top1,bot1),(b,top2,bot2)]:
            text_at(z,m+4,'C',12.6)
            for sign,g in [(-1,t),(1,u)]:
                col=ink if g=='H' else teal
                if r:
                    ln(z,m+6*sign,z,m+20*sign,col)
                    text_at(z,m+30*sign+4,g,11.7,col)
                else:
                    d=-1 if z==a else 1
                    ln(z+d*5,m+5*sign,z+d*22,m+19*sign,col)
                    text_at(z+d*30,m+29*sign+4,'H₃C' if d<0 and g=='CH₃' else g,11.7,col)
        if not r:
            double(a+6,m,b-6,m,blue)
            text_at(104,m+4,'n',12,nav)
        else:
            ln(a+6,m,b-6,m,blue)
            ln(a-55,m,a-6,m);ln(b+6,m,b+55,m)
            brack(a-37,b+37,m-37,m+37)
    arr(276,m,316,m,nav)
    adv(85);gap(3)

start('20.1   Addition polymerisation','20.1   Addition polymerisation     哪些键改变？（基础）')
syl(('1','describe addition polymerisation as exemplified by poly(ethene) and poly(chloroethene), PVC'))
point('A monomer is a small molecule that can join with others to form a polymer.', 'S20a1 B316')
point('A polymer is a long-chain molecule made up of many repeating units.', 'S20a1 B316')
point('In addition polymerisation, many monomers containing C=C bonds join to form a long chain. The polymer is the only product.', 'S20a1 B317','单独给反应名称的题不计为定义题。')
tag('Why can ethene undergo addition polymerisation?（基础）')
point('Ethene is unsaturated because it contains a carbon–carbon double bond.', '274 S20a1')
point('The π bond in each C=C breaks and new C–C single bonds form between monomers.', 'S20a1 B317')
zh('C=C 的 σ bond 保留。两端的 C 各得到一个向外连接的位置，分别接到相邻的 repeat units。原来的 C–H、C–Cl 都不动，不会失去 H₂ 或 HCl。')
h('Ethene → poly(ethene)     两个 C 都带两个 H（基础）')
transform('H','H','H','H')
h('Chloroethene → poly(chloroethene), PVC     每两个 C 有一个 Cl（基础）')
transform('H','H','Cl','H')
zh('左侧 n 表示参与反应的 monomer 分子数，右侧 n 写在括号外。两端的 single bonds 穿出括号，连到相邻的 repeat units。若只问一个 repeat unit，保留两端伸出键即可，不在两端补 H。')
box('比较 ethene 与 poly(ethene)（引申）','成链后 C 由 trigonal planar 变成 tetrahedral，bond angle 从约 120° 变为 109.5°。原 C=C 处的 C–C 变长、变弱。链内靠 covalent bonds 连接，链间主要是 intermolecular forces。Poly(ethene) 没有 C=C，常温下不能像 ethene 那样使 bromine water 褪色。')
end()

start('20.1   Drawing the repeat unit','从 monomer 画 repeat unit     先标两个 C，保留 side groups（基础）')
syl(('2','deduce the repeat unit of an addition polymer obtained from a given monomer'))
point('A repeat unit is the smallest group of atoms that, when linked successively, makes up the polymer chain, apart from its ends.', 'B317 S20a2')
zh('若 monomer 只有一个 C=C，每个 repeat unit 有两个来自它的 backbone carbons。把 C=C 改成 C–C，左右各加一条伸出键。逐个检查每个 C 原来连的两个 groups，H 也算一个。')
h('2-Methylbut-2-ene     同一 C 上的两个 methyl groups 不能拆开（引申）')
transform('CH₃','H','CH₃','CH₃')
zh('Monomer CH₃CH=C(CH₃)₂ 有 5 个 C，只有原 C=C 的两个 C 进入 backbone。右边的 C 已有两个 methyl groups 和两条 backbone bonds，不能再加 H。')
tbl(['Monomer|One repeat unit|Side groups retained',
     'CH₂=CHCH₂OH|–CH₂–CH(CH₂OH)–|–CH₂OH，不能漏 CH₂',
     'CH₂=CHCN|–CH₂–CH(CN)–|保留 –C≡N 的 triple bond',
     'CH₂=C(CH₃)COOCH₃|–CH₂–C(CH₃)(COOCH₃)–|同一 C 连 –CH₃ 和 –COOCH₃',
     'CH₂=C(CN)COOCH₃|–CH₂–C(CN)(COOCH₃)–|只改 C=C，保留 C=O'],[1.65,2.06,1.76],10.65)
h('Cyclohexene     C=C 在环上，环还在吗？（引申）')
for x,r in [(199,False),(430,True)]:
    b=y+10
    pts=[(x-19,b),(x+19,b),(x+38,b+33),(x+19,b+66),(x-19,b+66),(x-38,b+33),(x-19,b)]
    for p,q in zip(pts,pts[1:]):ln(*p,*q)
    if r:
        ln(x-19,b,x-74,b);ln(x+19,b,x+74,b)
        brack(x-53,x+53,b-8,b+73,False)
    else:ln(x-16,b+4,x+16,b+4,nav)
arr(286,y+40,337,y+40,nav)
adv(89);gap(3)
zh('C=C 变成 C–C，绕环相连的另外四个 C 保持相连。原 C=C 两端的 C 各向外接一条 backbone bond，原来的 H 仍在。Skeletal formula 中每个折点代表一个 C。')
tag('What changes in the infrared spectrum when CH₂=C(CH₃)COOCH₃ polymerises?（引申）')
point('The C=C absorption disappears because the polymer no longer contains a C=C bond.', '1454','见题给数据表。Ester 的 C=O 保留。')
tag('Draw two repeat units of poly(propene).（引申）')
b=y+27
for j in range(4):
    x=214+70*j
    text_at(x,b+4,'CH' if j%2 else 'CH₂',11.7)
    ln(x-54 if j==0 else x-56,b,x-14,b)
    if j%2:
        ln(x,b-6,x,b-11,teal)
        text_at(x,b-13,'CH₃',10.8,teal)
ln(x+14,b,x+54,b)
adv(36);gap(3)
point('Optical isomerism is possible if the carbon bearing the methyl group is bonded to four different groups.', '2332','限沿两侧追踪得到不同 groups 的 C，不能把每个连 CH₃ 的 C 都判为 chiral centre。')
zh('判断 optical isomerism，沿 backbone 向两边看。两侧须不同，加上 H 和 CH₃ 才有四个不同的 groups。\n问两个 repeat units 时须画出四个 backbone carbons。')
end()

start('20.1   Identifying monomers','从一段 polymer 找 monomer     先沿 backbone 走，再分组（引申）')
syl(('3','identify the monomer(s) present in a given section of an addition polymer molecule'))
h('一种 alkene     去掉两端伸出键，恢复 C=C（引申）')
en('–CH₂–CH(CH₂Cl)–CH₂–CH(CH₂Cl)–   →   CH₂=CHCH₂Cl')
zh('沿两端伸出键之间的连续 carbon chain 走，每两个 C 分一组。第二个 backbone carbon 上的整个 –CH₂Cl 都是 side group。若画成 CH₂=CHCl，就少算一个 C 和两个 H。')
tbl(['Section of chain|Monomer|辨认依据',
     '–CH(CH₃)–CH(CH₃)–|CH₃CH=CHCH₃|两个 –CH₃ 分属两个 C',
     '–CH₂–C(CH₃)₂–|CH₂=C(CH₃)₂|两个 –CH₃ 连同一个 C',
     '–CH₂–C(CH₃)(CH₂CH₃)–|CH₂=C(CH₃)CH₂CH₃|2-methylbut-1-ene',
     '–CH₂–CH(OCOCH₃)–|CH₂=CH–O–C(=O)CH₃|由 –O– 连到 backbone',
     '–CH₂–CH(COOCH₃)–|CH₂=CH–C(=O)OCH₃|由 carbonyl carbon 连接'],[2.05,1.99,1.63],10.7)
warn('画 fully displayed formula 时展开全部 C–H 及 side groups 内的键。\n命名时选含 C=C 的 longest chain，给 C=C 最小的 locant。')
h('同一种 monomer 反向接入，还是两种不同的 monomers？（引申）')
def section(tokens):
    m=y+18
    for j,(a,b) in enumerate(tokens):
        x=105+j*110
        rect(x,m-15,104,28,'EAF1FD' if j%2==0 else 'E3F4F0')
        text_at(x+52,m+4,'–'+a+'–'+b+'–',12,nav if j%2==0 else teal)
    adv(36);gap(3)
section([('CH₂','CCl₂'),('CCl₂','CH₂'),('CH₂','CCl₂'),('CCl₂','CH₂')])
zh('按图中边界，第一组得 CH₂=CCl₂，第二组得 CCl₂=CH₂。旋转后是同一分子。若一组是 –CHCl–CHCl–，则得到 CHCl=CHCl，Cl 的分布不同，才是另一种连接方式。')
section([('CH₂','CH(CH₃)'),('CH₂','C(CH₃)₂'),('CH₂','CH(CH₃)'),('CH₂','CH(CH₃)')])
zh('第二段可由 CH₂=CHCH₃ 与 CH₂=C(CH₃)₂ 两种 monomers 形成。若未划边界，要尝试两种起点，按题给 monomers、原子数和整段结构排除错误分法。')
zh('若截到 –CH₂–CH₂–CCl₂–CCl₂–CH₂–CH₂–，可把首尾看作不完整的 repeat units。从第二个 C 起分出 –CH₂–CCl₂– 和 –CCl₂–CH₂–，两组均符合 CH₂=CCl₂。')
zh('若仍有 C=C，先圈出它。选项有 diene 时，把 –CH₂–CH=CH–CH₂– 与 CH₂=CH–CH=CH₂ 对照。若另问 cis–trans isomerism，看剩余 C=C 两端接回 backbone 的键，同侧为 cis，异侧为 trans。')
zh('用 skeletal formula 计数。若 –CH₂–CH(COOH)– 连续重复，每个 –COOH 对应一个 repeat unit。8 个 –COOH 对应 16 个 backbone carbons，另 8 个 carboxyl carbons 不在 backbone 上。')
box('从 polymer chain 计算 monomer 数目（引申）','单一 monomer 发生 addition polymerisation 时没有小分子脱出，repeat unit 与 monomer 的 Mᵣ 相同。忽略 end groups，n ≈ Mᵣ(polymer) ÷ Mᵣ(monomer)。PVC 的 repeat unit 为 C₂H₃Cl，Mᵣ = 62.5。若整链 Mᵣ = 125 000，约有 2000 个 repeat units 和 4000 个 backbone carbons。')
end()

start('20.1   Disposal and reactions of side groups','Disposal     Landfill 和 incineration 各有什么问题？（基础）')
syl(('4','recognise the difficulty of the disposal of poly(alkene)s, i.e. non-biodegradability and harmful combustion products'))
tag('Why is it difficult to dispose of poly(alkenes)?（基础）')
point('Poly(alkenes) are non-biodegradable.', '541 591 703 1517 2333 S20b1 B317')
point('Burning them can produce harmful combustion products.', '541 591 703 1517 2333 S20b1 B317')
zh('问两种处置困难时，landfill 和 incineration 各写一点。若限定 landfill，不能用 incineration 产生气体作答。若问具体污染物及危害，须写物质名并解释危害。')
h('Landfill     为什么长期占用土地？（基础）')
point('Poly(alkenes) are unreactive and resistant to chemical attack.', 'S20b1 B317')
point('They can take hundreds of years to decompose and occupy valuable landfill space.', 'B317 S20b1')
point('Recycling saves landfill space and conserves non-renewable resources.', '591','两项好处在同一份评分标准中，按一份计。')
zh('Poly(ethene) 的 backbone 像 long-chain alkane，只有 C–C 和 C–H single bonds。使用时稳定，废弃后也难分解。只写造成污染没有说明难处。')
h('Incineration     按元素和供氧情况选气体（基础）')
point('Complete combustion of a hydrocarbon polymer produces carbon dioxide and water.', 'B317')
point('Carbon dioxide contributes to global warming.', 'B317')
point('Incomplete combustion can produce carbon monoxide, which is toxic.', '1272 B317','MS 对 CO 和毒性给分，供氧条件见课本。')
point('Burning a chlorine-containing polymer such as PVC can release harmful hydrogen chloride gas.', '1517 B317')
point('Burning PTFE can release harmful gases such as hydrogen fluoride.', '703','限题给的含氟材料。')
zh('即使供氧充足，含 Cl 材料仍可能生成酸性气体。HCl(g) 是 hydrogen chloride，溶于水形成酸。Poly(ethene) 只含 C、H，不能产生 HCl 或 HF。')
tag('Why is PTFE suitable for coating equipment exposed to chemicals?（引申）')
point('PTFE is chemically inert.', '702')
h('Backbone 不变时，side groups 能否反应？（引申）')
en('–CH₂–CH(COOH)–  +  NaOH  →  –CH₂–CH(COONa)–  +  H₂O','–CH₂–CH(COOCH₃)–  +  NaOH  →  –CH₂–CH(COONa)–  +  CH₃OH')
zh('第一行是 –COOH 的 neutralisation，第二行是 side group 中的 ester 与热 NaOH(aq) 发生 hydrolysis。每个 repeat unit 各耗一个 OH⁻，backbone 的 C–C 不断。若 side group 是 –OCOCH₃，alkaline hydrolysis 后 backbone 上留下 –OH，另得 CH₃COONa。')
warn('Backbone 难降解，side groups 仍可反应。看图中有无 ester group、carboxyl group 或其他 functional groups，不能因为属于 addition polymer 就一律判为不反应。')
end()
