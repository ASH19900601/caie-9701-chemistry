"""T16–19 reactions and their examples in T13–15 and T20–22."""


def _oxidants(conditions, *, aldehyde=False):
    return [
        dict(reagent='Acidified K₂Cr₂O₇', add='稀 H₂SO₄', conditions=conditions,
             obs=['@17.4:34' if aldehyde else '@16.3:45']),
        dict(reagent='Acidified KMnO₄', add='稀 H₂SO₄', conditions=conditions,
             obs=['@17.4:35' if aldehyde else '@16.3:46'],
             notes=['酸性时 MnO₄⁻ 耗尽才褪色。Oxidising agent 过量可仍显紫色。']),
    ]


def _lialh4():
    return dict(reagent='LiAlH₄', solvent='dry ether', conditions='无水条件',
                after='then water', notes=['@18.3:32'])


def _carbonyl_reduction():
    return [
        dict(reagent='NaBH₄', solvent='aqueous solution'),
        dict(reagent='NaBH₄', solvent='ethanol'),
        _lialh4(),
    ]


# T14 p7, table columns 1–4. This is a conditional comparison only.
_hydrogenation = ('excess H₂, Ni, heat   ·   C=C → C–C   ·   '
                  'Aldehyde or ketone → can form an alcohol   ·   –COOH → usually unchanged')


def _hcn():
    return [dict(reagent='HCN', cat='KCN', conditions='Heat')]


def _esterification(reagent):
    return [dict(reagent=reagent, cat='concentrated H₂SO₄', conditions='Heat under reflux')]


def _ester_acid():
    return [dict(reagent='H₂O', cat=acid, conditions='Heat under reflux')
            for acid in ('dilute H₂SO₄', 'dilute HCl(aq)')]


def _ester_base():
    return [dict(reagent='Dilute NaOH(aq)', conditions='Heat under reflux',
                 notes=['@18.5:15'])]


def _acidification():
    return [dict(reagent='稀酸 / H⁺', notes=['@18.5:20', '@18.5:22-23'])]


def _nitrile_hcl(**details):
    return dict(reagent='Dilute HCl(aq)', conditions='Heat under reflux', **details)


rows = [
    dict(
        id='opal', a=['p'], b=['al'], type='Oxidation',
        sy=['16.1.2(d)(i)', '16.1.3(b)', '17.1.1(a)'],
        src=['16.3', '17.1', '21.3', '13.5', '14.11', '16.2', '16.6', '18.1', '19.4', '21.1'],
        carbon='C unchanged', other='H₂O',
        methods=_oxidants('@16.3:20-21'),
        eq=['@16.3:22', '@13.5:39', '@17.1:26'],
        notes=['@17.1:31', '@17.1:32', '@16.2:30', '@16.3:51-52'],
        extra=['@16.3:34', '@16.3:35', '@16.3:37-38', '@16.3:43',
               '@17.1:34-35', '@16.6:33', '@19.4:39-40'],
        tag='distillation limited 蒸馏 蒸出 部分氧化 伯醇 醛',
    ),
    dict(
        id='pac', a=['p'], b=['ac'], type='Oxidation',
        sy=['16.1.2(d)(ii)', '16.1.3(b)', '18.1.1(a)'],
        src=['16.3', '18.1', '21.3', '13.5', '14.11', '14.12', '16.2', '16.6', '17.1'],
        carbon='C unchanged', other='H₂O',
        methods=_oxidants('@16.3:24-25'),
        eq=['@16.3:26', '@13.5:39', '@13.5:40'],
        notes=['@16.3:40', '@16.3:41-42', '@16.3:43', '@17.1:34-35', '@16.3:49'],
        extra=['@16.2:30', '@21.3:22', '@16.6:24', '@16.6:25-26', '@16.6:28',
               '@16.6:29-30', '@16.6:31', '@16.6:55-57', '@14.12:37-38'],
        tag='reflux 过量 回流 完全氧化 伯醇 羧酸',
    ),
    dict(
        id='sok', a=['s'], b=['ke'], type='Oxidation',
        sy=['16.1.2(d)(i)', '16.1.3(b)', '17.1.1(b)'],
        src=['16.3', '17.1', '21.3', '14.11', '14.12', '16.2', '16.6', '22.2'],
        carbon='C unchanged', other='H₂O',
        methods=_oxidants('@16.3:28'),
        eq=['@16.3:29', '@17.1:27'],
        notes=['@16.3:47', '@17.1:33', '@17.1:34-35', '@16.3:49', '@16.3:51-52'],
        extra=['@16.2:29', '@21.3:24-26',
               'CH₂=CHCH₂CH(OH)CH₃  ·  Acidified K₂Cr₂O₇ → CH₂=CHCH₂COCH₃',
               '@16.6:35', '@16.6:50-51', '@16.6:52-53', '@22.2:33', '@22.2:34'],
        tag='distillation 蒸馏 仲醇 酮 叔醇 tertiary',
    ),
    dict(
        id='aac', a=['al'], b=['ac'], type='Oxidation',
        sy=['18.1.1(a)', '17.1.5'],
        src=['18.1', '17.4', '21.3', '13.5', '14.11', '14.12', '16.3', '17.1', '18.4', '21.4'],
        carbon='C unchanged',
        methods=_oxidants('@16.3:24-25', aldehyde=True),
        eq=['@18.1:15', '@13.5:40'],
        notes=['@18.1:19-20', '@18.1:45', '@17.1:33', '@17.4:37-38'],
        extra=['Tollens’ reagent / Fehling’s solution  ·  两种检验都氧化 aldehyde，碱性时得 RCOO⁻，酸化后得 RCOOH。',
               '@14.12:37-38', '@18.4:51-53'],
        tag='reflux 回流 醛氧化 羧酸 Tollens Fehling',
    ),
    dict(
        id='rap', a=['al'], b=['p'], type='Reduction',
        sy=['16.1.1(d)', '17.1.2(a)'],
        src=['16.1', '17.2', '21.3', '13.5', '14.7', '18.3', '18.4', '21.4'],
        carbon='C unchanged', methods=_carbonyl_reduction(),
        eq=['@16.1:44', '@17.2:12'],
        notes=['@17.2:10', '@17.2:14', '@16.1:53'],
        extra=['CH₂=CHCHO  ·  NaBH₄ → CH₂=CHCH₂OH',
               'CH₂=CHCHO  ·  Excess LiAlH₄, then water → CH₂=CHCH₂OH',
               '@18.4:51-53', _hydrogenation],
        tag='醛 还原 伯醇 methanal methanol',
    ),
    dict(
        id='rks', a=['ke'], b=['s'], type='Reduction',
        sy=['16.1.1(d)', '17.1.2(a)'],
        src=['16.1', '17.2', '21.3', '14.7', '18.3', '21.4', '22.2'],
        carbon='C unchanged', methods=_carbonyl_reduction(),
        eq=['@16.1:47', '@17.2:13'],
        notes=['@17.2:11', '@17.2:15-16', '@17.2:18', '@17.2:19', '@17.2:20'],
        extra=['CH₃COCOOH  ·  NaBH₄ → CH₃CH(OH)COOH',
               'CH₃COCOOH  ·  Excess LiAlH₄, then water → CH₃CH(OH)CH₂OH',
               _hydrogenation, '@21.4:45', '@21.4:46', '@21.4:47-48'],
        tag='酮 还原 仲醇 手性 IR',
    ),
    dict(
        id='rac', a=['ac'], b=['p'], type='Reduction',
        sy=['16.1.1(e)', '18.1.2(e)'],
        src=['18.3', '16.1', '21.3', '13.5', '14.7', '17.2'],
        carbon='C unchanged', methods=[_lialh4()], other='H₂O',
        eq=['@18.3:29', '@13.5:42'],
        notes=['@18.3:30-31', '@18.3:33',
               '–COOH 变成 –CH₂OH，多两个 H、少一个 O。这个 O 另需两个 H 形成 H₂O，共需 4[H]。'],
        extra=['@18.3:34', '@18.3:35', '@18.3:37', '@18.3:39-41'],
        tag='羧酸 还原 伯醇 末端',
    ),
    dict(
        id='sod', a=['oh'], b=['ox'], type='Redox', title='Reaction with sodium',
        sy=['16.1.2(c)', '16.1.5'],
        src=['16.2', '18.2', '18.3', '21.1', '16.6'],
        carbon='C unchanged', other='H₂',
        methods=[dict(reagent='Na(s)', conditions='dry sample')],
        eq=['@16.2:34'], obs=['@16.2:35', '@16.2:37'],
        notes=['@16.2:36', '@16.2:38', '@16.2:39', '@16.2:41', '@16.2:42', '@16.2:46-47'],
        extra=['@16.2:43-44', '@18.3:18-19', '@16.2:54'],
        tag='醇钠 乙醇钠 sodium ethoxide 氢气 气泡 acidity',
    ),
    dict(
        id='oburn', a=['oh'], b=['gas'], type='Combustion', title='Complete combustion',
        sy=['16.1.2(a)'], src=['16.4', '14.2'], carbon='C → CO₂',
        methods=[dict(reagent='O₂', conditions='excess oxygen')],
        eq=['@16.4:13', '@16.4:14'],
        notes=['@16.4:15', '@16.4:16'],
        tag='燃烧 完全燃烧 oxygen ethanol diol',
    ),
    dict(
        id='ahcn', a=['al'], b=['hn'], type='Nucleophilic addition',
        sy=['17.1.2(b)', '17.1.3', '19.2.2(a)', '13.2.2(d)', '13.4.4'],
        src=['17.2', '17.3', '19.3', '13.6', '13.11', '19.4', '21.3'],
        carbon='+1 C', methods=_hcn(), mech='hcn',
        eq=['@19.3:10'],
        notes=['@17.2:36-37', '@17.2:38-39', '@17.3:22', '@19.3:20',
               '@19.3:21', '@17.3:25-26', '@17.3:28-29'],
        extra=['@19.3:27-28', '@17.2:44-45', '@21.3:39', '@21.3:33',
               '@21.3:34-35', '@19.4:39-40'],
        tag='亲核加成 羟基腈 加碳 ethanal methanal chiral centre optical isomers enantiomers',
    ),
    dict(
        id='khcn', a=['ke'], b=['hn'], type='Nucleophilic addition',
        sy=['17.1.2(b)', '17.1.3', '19.2.2(a)', '13.2.2(d)', '13.4.4'],
        src=['17.2', '17.3', '19.3', '13.6', '13.11', '21.3'],
        carbon='+1 C', methods=_hcn(), mech='hcn',
        eq=['@19.3:11'],
        notes=['@17.2:36-37', '@17.2:38-39', '@17.3:22',
               '@19.3:22', '@19.3:23-25', '@13.11:42'],
        extra=['@13.11:36', '@13.11:37', '@13.11:38',
               '@17.2:40', '@17.2:41-42', '@19.3:27-28', '@21.3:39'],
        tag='亲核加成 羟基腈 加碳 propanone butan-2-one chiral centre optical isomers enantiomers',
    ),
    dict(
        id='est', a=['ac', 'oh'], b=['es'], type='Esterification', title='Condensation',
        sy=['16.1.2(f)', '18.1.2(d)', '18.2.1(a)', '13.2.1(f)'],
        src=['16.4', '18.4', '21.4', '13.3', '13.5', '18.6', '22.2'],
        carbon='C from both', other='H₂O', rev=True,
        methods=_esterification('Alcohol + carboxylic acid'),
        eq=['@16.4:38', '@18.4:14', '@13.5:26'],
        notes=['@18.4:12', '@18.4:15', '@18.4:16', '@13.3:53', '@16.4:43-44'],
        extra=['@18.4:25', '@18.4:43', '@18.4:51-53', '@21.4:16',
               '@21.4:22-23', '@18.4:48-49', '@22.2:28'],
        tag='酯化 缩合 酯键 可逆 ester linkage equilibrium ethyl ethanoate methyl propanoate',
    ),
    dict(
        id='acid', a=['es'], b=['ac', 'oh'], type='Hydrolysis', title='Acid hydrolysis',
        sy=['16.1.1(f)', '18.1.1(c)', '18.2.2', '13.2.1(f)'],
        src=['18.5', '18.1', '16.1', '13.5', '18.6', '21.4'],
        carbon='C split', rev=True, methods=_ester_acid(),
        eq=['@18.5:8', '@13.5:23'],
        notes=['@18.5:9', '@18.5:10-11', '@21.4:19', '@16.1:57', '@16.1:58'],
        extra=['@18.1:41', '@18.1:42-43', '@18.5:30', '@18.5:32-33',
               '@18.6:51-52', '@18.6:53'],
        tag='酯 酸性水解 酸催化 稀酸 平衡 可逆 diester triglyceride',
    ),
    dict(
        id='base', a=['es'], b=['salt', 'oh'], type='Hydrolysis', title='Alkaline hydrolysis',
        sy=['16.1.1(f)', '18.1.1(c)', '18.2.2', '13.2.1(f)'],
        src=['18.5', '18.1', '16.1', '20.4', '21.4'],
        carbon='C split', methods=_ester_base(),
        eq=['@18.5:14', '@18.5:13'],
        notes=['@18.5:16', '@18.5:17-18', '@16.1:57', '@18.1:39'],
        extra=['@18.5:26', '@18.5:27-28', '@20.4:30', '@20.4:31', '@20.4:32-34'],
        tag='酯 碱性水解 热碱 羧酸盐 侧链 polymer side group',
    ),
    dict(
        id='acidify', a=['salt'], b=['ac'], type='Acidification',
        sy=['18.1.1(b)', '18.1.1(c)', '19.2.3'],
        src=['18.1', '18.5', '19.4', '21.3', '15.2'],
        carbon='C unchanged', methods=_acidification(),
        eq=['@18.5:21', '@19.4:20'],
        notes=['@21.3:38'],
        extra=['@18.5:26', '@18.5:27-28'],
        tag='酸化 游离羧酸 质子化 carboxylate protonation',
    ),
    dict(
        id='metal', a=['ac'], b=['salt'], type='Redox', title='Reactive metals',
        sy=['18.1.2(a)'], src=['18.2', '18.3', '16.2', '21.1'],
        carbon='C unchanged', other='H₂(g)',
        methods=[
            dict(reagent='Na', conditions='dry sample', eq=['@18.2:22'],
                 obs=['@18.2:48'], notes=['@21.1:20'],
                 extra=['@18.2:47', '@18.2:49', '@18.2:50']),
            dict(reagent='Mg', eq=['@18.2:25']),
        ],
        notes=['@18.2:35-36'],
        extra=['@18.3:18-19', '@16.2:46-47'],
        tag='羧酸 金属 钠 镁 氢气 氧化还原 sodium magnesium hydrogen',
    ),
    dict(
        id='neutral', a=['ac'], b=['salt'], type='Neutralisation',
        sy=['18.1.2(b)'], src=['18.2', '18.3', '16.2', '18.5', '20.4'],
        carbon='C unchanged', other='H₂O(l)',
        methods=[dict(reagent='NaOH(aq)')],
        eq=['@18.2:28'],
        notes=['@18.2:12', '@18.2:13', '@18.2:14-15', '@16.2:54'],
        extra=['@18.3:18-19', '@18.3:23-25', '@18.5:26', '@18.5:27-28',
               '@20.4:30', '@20.4:31', '@20.4:32-34'],
        tag='羧酸 中和 碱 酸碱 羧酸盐 weak acid alkali',
    ),
    dict(
        id='carb', a=['ac'], b=['salt'], type='Acid–base',
        title='Carbonate and hydrogencarbonate',
        sy=['18.1.2(c)'], src=['18.2', '18.3', '16.2', '21.1'],
        carbon='Organic C unchanged', other='H₂O(l) + CO₂(g)',
        methods=[
            dict(reagent='Na₂CO₃(aq)', conditions='room temperature',
                 eq=['@18.2:31'], obs=['@18.2:39', '@18.2:40'],
                 notes=['@18.2:41', '@18.2:45-46']),
            dict(reagent='NaHCO₃', eq=['@18.2:34'], notes=['@16.2:46-47']),
        ],
        notes=['@18.2:35-36', '@18.3:18-19', '@18.3:20-21'],
        extra=['@21.1:19', '@18.2:42', '@18.2:43'],
        tag='羧酸 碳酸钠 碳酸氢钠 气泡 二氧化碳 sodium carbonate hydrogencarbonate',
    ),
    dict(
        id='nac', a=['cn'], b=['ac'], type='Hydrolysis', title='Acid hydrolysis',
        sy=['18.1.1(b)', '19.2.3', '13.2.1(f)'],
        src=['19.4', '18.1', '15.2', '19.2', '21.3'],
        carbon='C unchanged',
        methods=[
            _nitrile_hcl(other='NH₄Cl', eq=['@21.3:36', '@19.4:11']),
            dict(reagent='Dilute H₂SO₄', conditions='Heat under reflux',
                 other='(NH₄)₂SO₄', notes=['@19.4:13-14']),
        ],
        eq=['@19.4:12'],
        notes=['@18.1:38', '@19.4:25', '@19.4:26-27'],
        extra=['@15.2:55-56', '@21.3:29', '@21.3:30-31'],
        tag='腈 酸性水解 稀酸 铵盐 ammonium',
    ),
    dict(
        id='nbase', a=['cn'], b=['salt'], type='Hydrolysis', title='Alkaline hydrolysis',
        sy=['18.1.1(b)', '19.2.3', '13.2.1(f)'],
        src=['19.4', '18.1', '15.2', '21.3'],
        carbon='C unchanged', other='NH₃',
        methods=[dict(reagent='Dilute NaOH(aq)', conditions='Heat under reflux')],
        eq=['@19.4:18', '@21.3:37', '@19.4:17'],
        notes=['@19.4:16', '@19.4:21', '@21.3:38'],
        extra=['@19.4:22', '@15.2:55-56'],
        tag='腈 碱性水解 稀碱 羧酸盐 氨 ammonia',
    ),
    dict(
        id='hac', a=['hn'], b=['ha'], type='Hydrolysis', title='Acid hydrolysis',
        sy=['19.2.3', '18.1.1(b)', '21.1.1(b)', '21.1.2'],
        src=['19.4', '21.3', '17.2', '22.2'],
        carbon='C unchanged', ext=True, other='NH₄Cl',
        methods=[_nitrile_hcl()],
        eq=['@21.3:36'],
        notes=['@21.3:33', '@21.3:34-35', '@19.4:13-14', '@19.4:39-40'],
        extra=['@19.4:26-27', '@22.2:4', '@22.2:5', '@22.2:6', '@22.2:7-8'],
        tag='羟基腈 羟基酸 水解 2-hydroxybutanoic acid 2-hydroxypropanoic acid IR',
    ),
    dict(
        id='dacid', a=['dn'], b=['da'], type='Hydrolysis', title='Acid hydrolysis',
        sy=['19.2.3', '18.1.1(b)', '21.1.1(b)', '21.1.2'],
        src=['19.4', '19.2', '15.2', '21.3'],
        carbon='C unchanged', ext=True, other='2NH₄Cl',
        methods=[_nitrile_hcl()],
        eq=['@19.4:24'],
        notes=['@19.4:25', '@19.4:26-27', '酸性条件下 N 以 NH₄⁺ 存在，不能写成放出 NH₃。'],
        extra=['@15.2:51', '@15.2:52-53', '@19.2:42-43'],
        tag='二腈 二羧酸 酸性水解',
    ),
    # T18 p6 draws (but does not give a text formula for) the five-membered
    # cyclic ester. Keep the open-chain formula and reuse the general conditions.
    dict(
        id='cyc', a=['ha'], b=['cy'], type='Esterification', title='Intramolecular condensation',
        sy=['13.2.1(f)', '18.2.1(a)', '21.1.1(b)'],
        src=['18.6', '13.5', '16.4', '18.4'],
        carbon='C unchanged', ext=True, rev=True, other='H₂O',
        scope='HOCH₂CH₂CH₂COOH → five-membered ring',
        methods=_esterification('@18.6:31'),
        notes=['@13.5:27', 'Hydroxy acid 分子内失去一分子 H₂O。从 alcohol 的 O 数到 carboxyl carbon，共 1 个 O 和 4 个 C，构成 five-membered ring。C=O 的 O 在环外。'],
        extra=['@18.6:46-48', '@18.6:49'],
        tag='羟基酸 环酯 成环 分子内缩合 cyclic diester',
    ),
    dict(
        id='ring', a=['cy'], b=['ha'], type='Hydrolysis', title='Acid hydrolysis',
        sy=['18.2.2', '21.1.1(b)'], src=['18.6', '18.5', '18.1', '21.4'],
        carbon='C unchanged', ext=True, rev=True,
        scope='five-membered ring → HOCH₂CH₂CH₂COOH',
        methods=_ester_acid(),
        notes=['@21.4:19', '@18.6:43-44', '@18.5:9'],
        tag='环酯 酸性水解 开环 羟基酸',
    ),
    dict(
        id='rbase', a=['cy'], b=['hs'], type='Hydrolysis', title='Alkaline hydrolysis',
        sy=['18.2.2', '21.1.1(b)'], src=['18.6', '18.5', '21.4'],
        carbon='C unchanged', ext=True,
        scope='five-membered ring → HOCH₂CH₂CH₂COO⁻',
        methods=_ester_base(),
        notes=['@18.6:42', '@18.5:17-18'],
        tag='环酯 碱性水解 开环 羟基羧酸盐',
    ),
    dict(
        id='hacid', a=['hs'], b=['ha'], type='Acidification',
        sy=['18.1.1(c)', '21.1.1(b)'], src=['18.6', '18.5', '21.3'],
        carbon='C unchanged', ext=True,
        methods=_acidification(),
        notes=['@18.6:42'],
        tag='羟基羧酸盐 羟基酸 酸化 质子化 protonation',
    ),
]
