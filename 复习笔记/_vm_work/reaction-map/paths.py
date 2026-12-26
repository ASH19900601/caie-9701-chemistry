"""Worked examples for formula-level route search.

A compound has a stable identity across steps. The class 'oh' accepts the
specific alcohol examples, but their primary, secondary and tertiary forms
are never interchangeable. Page references anchor the example or the rule
applied. Reaction rows supply the full preparative conditions.
"""

# The cracking example in T14 gives molecular formulae only. The cis and
# trans isomers and the two isomeric hydroxybutanoic acids stay distinct.
_COMPOUNDS = """
dodec alk C₁₂H₂₆
oct alk C₈H₁₈
methane alk CH₄
ethane alk CH₃CH₃
propane alk CH₃CH₂CH₃
ethene ene CH₂=CH₂
propene ene CH₃CH=CH₂
b1ene ene CH₂=CHCH₂CH₃
cisb2 ene cis-CH₃CH=CHCH₃
transb2 ene trans-CH₃CH=CHCH₃
mepropene ene CH₂=C(CH₃)₂
mebutene ene (CH₃)₂C=CHCH₃
hex3ene ene CH₃CH₂CH=CHCH₂CH₃
vinylcl ene CH₂=CHCl
pe pol [–CH₂–CH₂–]ₙ
pp pol [–CH₂–CH(CH₃)–]ₙ
pvc pol [–CH₂–CHCl–]ₙ
co2 gas CO₂
co gas CO
mecl rx CH₃Cl
mebr rx CH₃Br
etbr rx CH₃CH₂Br
etcl rx CH₃CH₂Cl
p1br rx CH₃CH₂CH₂Br
p2br rx CH₃CHBrCH₃
p1cl rx CH₃CH₂CH₂Cl
p2cl rx CH₃CHClCH₃
b2br rx CH₃CHBrCH₂CH₃
tbr rx (CH₃)₃CBr
tcl rx (CH₃)₃CCl
ibr rx (CH₃)₂CHCH₂Br
etbr2 vic BrCH₂CH₂Br
prbr2 vic CH₃CHBrCH₂Br
broh br HOCH₂CH₂Br
etdi di HOCH₂CH₂OH
prdi di CH₃CH(OH)CH₂OH
methanol p CH₃OH
ethanol p CH₃CH₂OH
p1ol p CH₃CH₂CH₂OH
p2ol s CH₃CH(OH)CH₃
b2ol s CH₃CH(OH)CH₂CH₃
tbuol t (CH₃)₃COH
eto ox CH₃CH₂O⁻Na⁺
methanal al HCHO
ethanal al CH₃CHO
propanal al CH₃CH₂CHO
propanone ke CH₃COCH₃
b2one ke CH₃COCH₂CH₃
meacid ac HCOOH
etacid ac CH₃COOH
pracid ac CH₃CH₂COOH
buacid ac CH₃CH₂CH₂COOH
etna salt CH₃COONa
prna salt CH₃CH₂COONa
etmg salt (CH₃COO)₂Mg
methylet es CH₃COOCH₃
ethylet es CH₃COOCH₂CH₃
propylet es CH₃COOCH₂CH₂CH₃
iproet es CH₃COOCH(CH₃)₂
methylprop es CH₃CH₂COOCH₃
propylprop es CH₃CH₂COOCH₂CH₂CH₃
ethylme es HCOOCH₂CH₃
propylme es HCOOCH₂CH₂CH₃
iprome es HCOOCH(CH₃)₂
etam am CH₃CH₂NH₂
b2am am CH₃CH(NH₂)CH₂CH₃
mecn cn CH₃CN
etcn cn CH₃CH₂CN
prcn cn CH₃CH₂CH₂CN
iprcn cn (CH₃)₂CHCN
h2cn hn HOCH₂CN
h3cn hn CH₃CH(OH)CN
h4cn hn CH₃CH₂CH(OH)CN
ih4cn hn (CH₃)₂C(OH)CN
ih5cn hn CH₃CH₂C(OH)(CH₃)CN
lactic ha CH₃CH(OH)COOH
h2bu ha CH₃CH₂CH(OH)COOH
dicn dn NCCH₂CH₂CN
diacid da HOOCCH₂CH₂COOH
h4bu ha HOCH₂CH₂CH₂COOH
cyclic cy 五元环 –O–CH₂–CH₂–CH₂–C(=O)–
h4ion hs HOCH₂CH₂CH₂COO⁻
"""


def build(rows):
    compounds = {cid: [node, formula] for cid, node, formula in
                 (line.split(maxsplit=2) for line in _COMPOUNDS.strip().splitlines())}
    reactions = {row['id']: row for row in rows}
    steps = []

    def compatible(cid, allowed):
        kind = compounds[cid][0]
        return kind in allowed or ('oh' in allowed and kind in {'p', 's', 't', 'di'})

    def step(x, y, rid, ref, qualifier='', idx=0):
        reaction = reactions[rid]
        assert compatible(x, reaction['a']) and compatible(y, reaction['b']), (x, y, rid)
        assert 0 <= idx < len(reaction['methods']), (rid, idx)
        steps.append([x, y, rid, idx, qualifier, ref])

    # T14. Product formulae belong to one particular cracking equation.
    for product in ('ethene', 'oct'):
        step('dodec', product, 'crack', '14.1', '本例产物为 C₈H₁₈ + 2C₂H₄')
    step('ethene', 'ethane', 'hydrogen', '14.1')
    step('propene', 'propane', 'hydrogen', '14.6')
    step('oct', 'co2', 'burn', '14.2', 'complete combustion，生成 8CO₂ + 9H₂O')
    step('oct', 'co', 'burn', '14.2', 'incomplete combustion，例中生成 8CO + 9H₂O', 1)
    step('methane', 'mecl', 'rad', '13.4', '可发生 further substitution，另得 HCl')
    step('ethane', 'etcl', 'rad', '14.3', '可发生 further substitution，另得 HCl')
    step('ethane', 'etbr', 'rad', '14.3', '可发生 further substitution，另得 HBr', 1)
    for product in ('p1cl', 'p2cl'):
        step('propane', product, 'rad', '21.4', '混合物中的一种，另得 HCl，可发生 further substitution')

    step('ethene', 'ethanol', 'hydrate', '14.10')
    step('propene', 'p2ol', 'hydrate', '21.2', 'major product')
    step('propene', 'p1ol', 'hydrate', '14.6', '少量副产物')
    step('ethene', 'etbr', 'hx', '13.5', '用 HBr(g)')
    step('propene', 'p2br', 'hx', '14.9', '用 HBr(g)，major product')
    step('propene', 'p1br', 'hx', '14.9', '用 HBr(g)，少量副产物')
    step('mepropene', 'tcl', 'hx', '14.9', '用 HCl(g)，major product')
    step('ethene', 'etbr2', 'x2', '15.1')
    step('propene', 'prbr2', 'x2', '14.6')
    step('ethene', 'etdi', 'cold', '21.2', '两个 C 各接一个 –OH')
    step('propene', 'prdi', 'cold', '14.11', '两个 C 各接一个 –OH')
    step('etbr2', 'etdi', 'vdi', '15.3', '两个 Br 都换成 –OH，另得 2NaBr')
    step('prbr2', 'prdi', 'vdi', '21.2', '两个 Br 都换成 –OH，另得 2NaBr')
    step('ethene', 'broh', 'bwater', '14.6', 'bromine water 中可能生成')
    step('broh', 'etdi', 'bdi', '14.6', '另得 NaBr')
    step('etbr2', 'dicn', 'diCN', '15.2', '两个 Br 都换成 –CN，增加两个 C')
    step('dicn', 'diacid', 'dacid', '19.4', '两个 –CN 均发生 hydrolysis，另得 2NH₄Cl')

    step('propene', 'etacid', 'hot', '14.12', '另得 CO₂ + H₂O')
    step('b1ene', 'pracid', 'hot', '14.11', '另得 CO₂ + H₂O')
    for reactant in ('cisb2', 'transb2'):
        step(reactant, 'etacid', 'hot', '14.12', '得到 2CH₃COOH')
    step('hex3ene', 'pracid', 'hot', '21.3', '得到 2CH₃CH₂COOH')
    for product in ('propanone', 'etacid'):
        step('mebutene', product, 'hot', '14.11', '产物为 CH₃COCH₃ + CH₃COOH')
    step('ethene', 'pe', 'poly', '20.1', 'n 个monomers')
    step('propene', 'pp', 'poly', '14.13', 'n 个monomers')
    step('vinylcl', 'pvc', 'poly', '20.1', 'n 个monomers')
    for polymer in ('pe', 'pp'):
        step(polymer, 'co2', 'dispose', '20.4', 'complete combustion，另得 H₂O')

    # T15 and T19. Same alkyl group does not make bromides and chlorides
    # interchangeable. Follow CN and NH3 separately, including by-products.
    for halide, alcohol, ref in [
        ('mebr', 'methanol', '13.6'), ('mecl', 'methanol', '16.1'),
        ('etbr', 'ethanol', '15.3'), ('etcl', 'ethanol', '16.1'),
        ('p1br', 'p1ol', '16.1'), ('p1cl', 'p1ol', '16.1'),
        ('p2br', 'p2ol', '16.1'), ('p2cl', 'p2ol', '16.1'),
        ('b2br', 'b2ol', '16.1'), ('tbr', 'tbuol', '15.5'), ('tcl', 'tbuol', '16.1'),
    ]:
        step(halide, alcohol, 'sub', ref, '另得 NaBr' if halide.endswith('br') else '另得 NaCl')
    step('etbr', 'ethene', 'elim', '15.3', '另得 NaBr + H₂O')
    step('p2br', 'propene', 'elim', '15.3', '两个 methyl groups 等价')
    step('ibr', 'mepropene', 'elim', '15.3', '另得 NaBr + H₂O')
    step('tbr', 'mepropene', 'elim', '15.3', '另得 NaBr + H₂O')
    for product in ('b1ene', 'cisb2', 'transb2'):
        step('b2br', product, 'elim', '15.3', '三种可能的 alkene products 之一')
        step('b2ol', product, 'dry', '16.5', '三种可能的 alkene products 之一')
    step('etbr', 'etam', 'ammo', '19.1', '另得 NH₄Br')
    step('b2br', 'b2am', 'ammo', '19.1', '另得 NH₄Br')
    step('mebr', 'mecn', 'cyan', '19.2', '增加一个 C，另得 KBr')
    step('etbr', 'etcn', 'cyan', '19.2', '增加一个 C，另得 KBr')
    step('p1cl', 'prcn', 'cyan', '21.3', '增加一个 C，另得 KCl')
    step('p1br', 'prcn', 'cyan', '15.4', '增加一个 C，另得 KBr')
    step('p2br', 'iprcn', 'cyan', '19.2', '保留支链，增加一个 C')
    step('mecn', 'etna', 'nbase', '19.4', '另得 NH₃，得到 free acid 须再做 acidification')
    step('mecn', 'etacid', 'nac', '19.4', '另得 NH₄Cl')
    step('etcn', 'prna', 'nbase', '19.4', '另得 NH₃，得到 free acid 须再做 acidification')
    step('etcn', 'pracid', 'nac', '19.4', '另得 NH₄Cl')
    step('prcn', 'buacid', 'nac', '21.3', '另得 NH₄Cl')

    # T16. Make the PCl5 example an explicit method choice.
    step('ethanol', 'etbr', 'hal', '16.4', '用 HBr(g)，另得 H₂O')
    step('ethanol', 'etcl', 'hal', '16.4', '另得 POCl₃ + HCl', 4)
    step('p1ol', 'p1cl', 'hal', '21.3', '另得 POCl₃ + HCl', 4)
    step('ethanol', 'ethene', 'dry', '16.5', '另得 H₂O')
    step('p1ol', 'propene', 'dry', '21.2', '另得 H₂O')
    step('p2ol', 'propene', 'dry', '16.5', '相邻 C 上有 H，另得 H₂O')
    step('tbuol', 'mepropene', 'dry', '16.5', 'Tertiary alcohol 也可发生 dehydration')
    step('ethanol', 'eto', 'sod', '16.2', '每 2 mol ethanol 放出 1 mol H₂')
    step('ethanol', 'co2', 'oburn', '16.4', 'complete combustion，生成 2CO₂ + 3H₂O')
    step('etdi', 'co2', 'oburn', '16.4', '每 2 mol diol 生成 4 mol CO₂ 和 6 mol H₂O')

    # T16–18. Direct reflux and immediate distillation are different edges.
    step('ethanol', 'ethanal', 'opal', '13.5', '生成后立即蒸出，防止继续氧化')
    step('p1ol', 'propanal', 'opal', '17.1', '生成后立即蒸出，防止继续氧化')
    step('ethanol', 'etacid', 'pac', '16.6', '经 CH₃CHO 继续氧化')
    step('p1ol', 'pracid', 'pac', '18.1', '经 CH₃CH₂CHO 继续氧化')
    step('ethanal', 'etacid', 'aac', '13.5')
    step('propanal', 'pracid', 'aac', '21.4')
    step('methanal', 'methanol', 'rap', '17.2')
    step('ethanal', 'ethanol', 'rap', '17.2')
    step('propanal', 'p1ol', 'rap', '21.4')
    step('etacid', 'ethanol', 'rac', '13.5', '另得 H₂O')
    step('pracid', 'p1ol', 'rac', '16.1', '末端 –CH₂OH，另得 H₂O')
    step('p2ol', 'propanone', 'sok', '17.1', 'Heat and distil the ketone')
    step('b2ol', 'b2one', 'sok', '16.5', 'Heat and distil the ketone')
    step('propanone', 'p2ol', 'rks', '17.2')
    step('b2one', 'b2ol', 'rks', '17.2', '原 carbonyl carbon 成为chiral centre')

    # Hydroxynitriles are attached to a specific carbonyl compound.
    step('methanal', 'h2cn', 'ahcn', '19.3', '两个 H，不产生chiral centre')
    step('ethanal', 'h3cn', 'ahcn', '17.2', '增加一个 C，生成一对optical isomers')
    step('propanal', 'h4cn', 'ahcn', '21.3', '增加一个 C，–OH 与 –CN 连在同一个 C 上')
    step('propanone', 'ih4cn', 'khcn', '17.2', '两个 CH₃，不产生chiral centre')
    step('b2one', 'ih5cn', 'khcn', '17.2', '原 carbonyl carbon 成为chiral centre')
    step('h3cn', 'lactic', 'hac', '19.4', '–CN 的 C 成为 –COOH 的 C，另得 NH₄Cl')
    step('h4cn', 'h2bu', 'hac', '21.3', '–OH 在 C2，另得 NH₄Cl')

    # T18 p6: only the specific 4-hydroxy acid reaches the five-membered ring.
    step('h4bu', 'cyclic', 'cyc', '18.6', '分子内失去一分子 H₂O，环内有 1 个 O 和 4 个 C')
    step('cyclic', 'h4bu', 'ring', '18.6', '开环，只得一种organic product')
    step('cyclic', 'h4ion', 'rbase', '18.6', '开环，写出organic ion')
    step('h4ion', 'h4bu', 'hacid', '18.6', '–COO⁻ 接受 H⁺')

    # The free acid is its own step after alkaline hydrolysis.
    step('etacid', 'etna', 'neutral', '18.2', '另得 H₂O')
    step('etacid', 'etna', 'metal', '18.2', '另得 H₂')
    step('etacid', 'etmg', 'metal', '18.2', '每 2 mol carboxylic acid与 1 mol Mg 反应，另得 H₂', 1)
    step('etacid', 'etna', 'carb', '18.2', '每 2 mol carboxylic acid生成 1 mol CO₂ 和 1 mol H₂O')
    step('etacid', 'etna', 'carb', '18.2', '每 1 mol carboxylic acid生成 1 mol CO₂ 和 1 mol H₂O', 1)
    step('etna', 'etacid', 'acidify', '18.5', 'CH₃COO⁻ 接受 H⁺')
    step('prna', 'pracid', 'acidify', '19.4', 'CH₃CH₂COO⁻ 接受 H⁺')

    # One record per concrete ester. Both views of the same step identify
    # the co-reactant or all organic products, whichever is appropriate.
    for ester, acid, alcohol, ref in [
        ('ethylet', 'etacid', 'ethanol', '16.4'),
        ('methylet', 'etacid', 'methanol', '13.5'),
        ('methylprop', 'pracid', 'methanol', '18.4'),
        ('propylprop', 'pracid', 'p1ol', '21.4'),
        ('propylet', 'etacid', 'p1ol', '18.1'),
        ('iproet', 'etacid', 'p2ol', '18.4'),
        ('ethylme', 'meacid', 'ethanol', '18.4'),
        ('propylme', 'meacid', 'p1ol', '18.6'),
        ('iprome', 'meacid', 'p2ol', '18.6'),
    ]:
        salt = {'etacid': 'etna', 'pracid': 'prna'}.get(acid)
        a, b = compounds[acid][1], compounds[alcohol][1]
        step(acid, ester, 'est', ref, f'另加 {b}，同时生成 H₂O')
        step(alcohol, ester, 'est', ref, f'另加 {a}，同时生成 H₂O')
        for target in (acid, alcohol):
            step(ester, target, 'acid', '18.5' if ester == 'ethylet' else ref,
                 f'organic product为 {a} + {b}')
        if salt:
            for target in (salt, alcohol):
                step(ester, target, 'base', '18.5',
                     f'产物为 {compounds[salt][1]} + {b}')
    assert set(compounds) == {cid for record in steps for cid in record[:2]}
    return dict(compounds=compounds, steps=steps)
