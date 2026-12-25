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

start('20.1   Addition polymerisation','20.1   Addition polymerisation     加聚时哪些键改变？（基础）')
syl(('1','describe addition polymerisation as exemplified by poly(ethene) and poly(chloroethene), PVC'))
point('A monomer is a small molecule that can join with others to form a polymer.', 'S20a1 B316')
point('A polymer is a long-chain molecule made up of many repeating units.', 'S20a1 B316')
point('In addition polymerisation, many monomers containing C=C bonds join to form a long chain. The polymer is the only product.', 'S20a1 B317','单独给反应名称的题不计为定义题。')
tag('Why can ethene undergo addition polymerisation?（基础）')
point('Ethene is unsaturated because it contains a carbon–carbon double bond.', '274 S20a1')
point('The π bond in each C=C breaks and new C–C single bonds form between monomers.', 'S20a1 B317')
zh('原 C=C 的 σ 键保留。双键两端的碳各获得一个向外连接的位置，分别连到相邻单元。原来的 C–H、C–Cl 键都不动，没有失去 H₂ 或 HCl。')
h('Ethene → poly(ethene)     两个碳都带两个 H（基础）')
transform('H','H','H','H')
h('Chloroethene → poly(chloroethene), PVC     每两碳有一个 Cl（基础）')
transform('H','H','Cl','H')
zh('左侧 n 表示参与反应的单体分子数，右侧 n 在括号外。两端的单键穿出括号，连接到相邻单元。若只问一个 repeat unit，保留两端伸出键即可，不在两端补 H。')
box('比较乙烯与聚乙烯（引申）','成链后碳由平面三角形变为四面体，键角由约 120° 变为 109.5°。原双键处的 C–C 键变长、变弱。链内原子间由共价键连接，不同链之间主要是分子间作用力。聚乙烯没有 C=C，常温下不能像乙烯那样使溴水褪色。')
end()

start('20.1   Drawing the repeat unit','由单体画重复单元     先标两个碳，再原位保留侧基（基础）')
syl(('2','deduce the repeat unit of an addition polymer obtained from a given monomer'))
point('A repeat unit is the smallest group of atoms that, when linked successively, makes up the polymer chain, apart from its ends.', 'B317 S20a2')
zh('画由一种单烯烃形成的重复单元时，保留一个单体贡献的两个主链碳。把 C=C 改成 C–C，左右各加一根伸出键。逐碳检查原来的两个侧基，H 也算一个。')
h('2-Methylbut-2-ene     同一碳上的两个甲基不能拆开（引申）')
transform('CH₃','H','CH₃','CH₃')
zh('单体 CH₃CH=C(CH₃)₂ 有五个碳，只有双键两端的两个碳进入主链。右碳已有两个甲基和两根主链键，不能再加 H。')
tbl(['Monomer|One repeat unit|保留的侧基',
     'CH₂=CHCH₂OH|–CH₂–CH(CH₂OH)–|–CH₂OH，不能漏 CH₂',
     'CH₂=CHCN|–CH₂–CH(CN)–|–C≡N 的三键不变',
     'CH₂=C(CH₃)COOCH₃|–CH₂–C(CH₃)(COOCH₃)–|甲基和酯基连同一个碳',
     'CH₂=C(CN)COOCH₃|–CH₂–C(CN)(COOCH₃)–|只动烯键，保留 C=O'],[1.65,2.06,1.76],10.65)
h('Cyclohexene     双键在环上，环还在吗？（引申）')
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
zh('两个烯碳之间由双键变单键，原来绕环相连的另外四个碳保持相连。每个烯碳向外接一根主链键，原来的 H 仍在。骨架式中每个折点代表一个碳。')
tag('What changes in the infrared spectrum when CH₂=C(CH₃)COOCH₃ polymerises?（引申）')
point('The C=C absorption disappears because the polymer no longer contains a C=C bond.', '1454','见题给数据表。酯的 C=O 保留。')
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
point('Optical isomerism is possible if the carbon bearing the methyl group is bonded to four different groups.', '2332','限试题中沿两侧链追踪得到不同基团的碳，不能把每个连甲基的碳直接判为手性碳。')
zh('问光学异构时，应沿两侧碳链分别追踪。只有左链和右链不同，再加上 H 和 CH₃，才是四个不同的基团。问两个单元须实际画出四个主链碳。')
end()

start('20.1   Identifying monomers','由链段找单体     先沿主链走，再分组（引申）')
syl(('3','identify the monomer(s) present in a given section of an addition polymer molecule'))
h('单一烯烃     去掉两端伸出键，在两碳间恢复双键（引申）')
en('–CH₂–CH(CH₂Cl)–CH₂–CH(CH₂Cl)–   →   CH₂=CHCH₂Cl')
zh('沿两端伸出键之间的连续碳链走，每两碳分一组。连在第二个主链碳上的整个 –CH₂Cl 都是侧基。若画成 CH₂=CHCl，就少算了一个碳和两个氢。')
tbl(['Section of chain|Monomer|辨认依据',
     '–CH(CH₃)–CH(CH₃)–|CH₃CH=CHCH₃|两个甲基分属两个碳',
     '–CH₂–C(CH₃)₂–|CH₂=C(CH₃)₂|两个甲基连同一碳',
     '–CH₂–C(CH₃)(CH₂CH₃)–|CH₂=C(CH₃)CH₂CH₃|2-methylbut-1-ene',
     '–CH₂–CH(OCOCH₃)–|CH₂=CH–O–C(=O)CH₃|通过单键氧连主链',
     '–CH₂–CH(COOCH₃)–|CH₂=CH–C(=O)OCH₃|通过羰基碳连主链'],[2.05,1.99,1.63],10.7)
warn('要求 fully displayed formula 时，展开全部 C–H 键和侧基内的键。命名从含双键的最长链开始，让双键位次最小。')
h('一种单体反向接入，还是两种不同单体？（引申）')
def section(tokens):
    m=y+18
    for j,(a,b) in enumerate(tokens):
        x=105+j*110
        rect(x,m-15,104,28,'EAF1FD' if j%2==0 else 'E3F4F0')
        text_at(x+52,m+4,'–'+a+'–'+b+'–',12,nav if j%2==0 else teal)
    adv(36);gap(3)
section([('CH₂','CCl₂'),('CCl₂','CH₂'),('CH₂','CCl₂'),('CCl₂','CH₂')])
zh('按图中边界，第一组得 CH₂=CCl₂，第二组得 CCl₂=CH₂。旋转后是同一分子。若一组是 –CHCl–CHCl–，则得到 CHCl=CHCl，氯的分布不同，才是另一种连接方式。')
section([('CH₂','CH(CH₃)'),('CH₂','C(CH₃)₂'),('CH₂','CH(CH₃)'),('CH₂','CH(CH₃)')])
zh('第二段可由 CH₂=CHCH₃ 与 CH₂=C(CH₃)₂ 两种单体形成。题图若没划边界，要试两种起点，用题给单体、原子数和整段结构排除错误分法。')
zh('若截到 –CH₂–CH₂–CCl₂–CCl₂–CH₂–CH₂–，可把首尾看作不完整的单元。从第二个碳起分出 –CH₂–CCl₂– 和 –CCl₂–CH₂–，两组均符合 CH₂=CCl₂。')
zh('若给出的链段仍含 C=C，先圈出残留双键。题给二烯选项时，可把 –CH₂–CH=CH–CH₂– 与 CH₂=CH–CH=CH₂ 对照。若题目另问顺反，观察残留双键两端接回主链的键，同侧为 cis，异侧为 trans。')
zh('骨架式计数例，若链段为 –CH₂–CH(COOH)– 的连续重复，每个 –COOH 对应一个单元。数出 8 个羧基时应有 16 个主链碳，另外 8 个羧基碳不在主链上。')
box('从长链计算单体数（引申）','一种单体加聚时没有小分子脱出，单元与单体的 Mᵣ 相同。忽略端基，n ≈ Mᵣ(聚合物) ÷ Mᵣ(单体)。PVC 单元 C₂H₃Cl 的 Mᵣ 为 62.5，若整链 Mᵣ 为 125 000，约含 2000 个单元和 4000 个主链碳。')
end()

start('20.1   Disposal and reactions of side groups','Disposal     填埋与焚烧各有什么问题？（基础）')
syl(('4','recognise the difficulty of the disposal of poly(alkene)s, i.e. non-biodegradability and harmful combustion products'))
tag('Why is it difficult to dispose of poly(alkenes)?（基础）')
point('Poly(alkenes) are non-biodegradable.', '541 591 703 1517 2333 S20b1 B317')
point('Burning them can produce harmful combustion products.', '541 591 703 1517 2333 S20b1 B317')
zh('问两种处置困难时，填埋与焚烧各写一点。若题干限于填埋，不能用焚烧产生气体来答。若问具体污染物及危害，写物质名并解释危害。')
h('Landfill     为什么长期占用土地？（基础）')
point('Poly(alkenes) are unreactive and resistant to chemical attack.', 'S20b1 B317')
point('They can take hundreds of years to decompose and occupy valuable landfill space.', 'B317 S20b1')
point('Recycling saves landfill space and conserves non-renewable resources.', '591','两项好处在同一份评分标准中，按一份计。')
zh('聚乙烯的主链像长链烷烃，只有 C–C 和 C–H 单键。使用时稳定，废弃后也难分解。只写“造成污染”没有说明难处。')
h('Incineration     按元素和供氧情况选气体（基础）')
point('Complete combustion of a hydrocarbon polymer produces carbon dioxide and water.', 'B317')
point('Carbon dioxide contributes to global warming.', 'B317')
point('Incomplete combustion can produce carbon monoxide, which is toxic.', '1272 B317','MS 对 CO 和毒性给分，供氧条件见课本。')
point('Burning a chlorine-containing polymer such as PVC can release harmful hydrogen chloride gas.', '1517 B317')
point('Burning PTFE can release harmful gases such as hydrogen fluoride.', '703','限题给的含氟材料。')
zh('供氧充足也没有消除含氯材料生成酸性气体的风险。HCl(g) 是 hydrogen chloride，溶于水形成酸。只有 C、H 的聚乙烯不能产生 HCl 或 HF。')
tag('Why is PTFE suitable for coating equipment exposed to chemicals?（引申）')
point('PTFE is chemically inert.', '702')
h('主链不变时，侧基还能不能反应？（引申）')
en('–CH₂–CH(COOH)–  +  NaOH  →  –CH₂–CH(COONa)–  +  H₂O','–CH₂–CH(COOCH₃)–  +  NaOH  →  –CH₂–CH(COONa)–  +  CH₃OH')
zh('第一行是羧基中和，第二行是侧链酯基与热 NaOH(aq) 水解。每个单元各耗一个 OH⁻，主链 C–C 不断。若侧基是 –OCOCH₃，碱解后主链上留下 –OH，另得 CH₃COONa。')
warn('区分“主链不易降解”和“侧基能发生反应”。按题图判断是否仍有酯基、羧基或其他官能团，不能因为它是加聚物就一律判为不反应。')
end()
