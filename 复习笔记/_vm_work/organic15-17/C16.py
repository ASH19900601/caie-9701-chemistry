start('16.1   Six routes to alcohols','16.1   Alcohols     从原料推醇的结构')
syl(('1','recall the reactions (reagents and conditions) by which alcohols can be produced:'),
    ('(a)','electrophilic addition of steam to an alkene, H₂O(g) and H₃PO₄ catalyst'),
    ('(b)','reaction of alkenes with cold dilute acidified potassium manganate(VII) to form a diol'),
    ('(c)','substitution of a halogenoalkane using NaOH(aq) and heat'),
    ('(d)','reduction of an aldehyde or ketone using NaBH₄ or LiAlH₄'),
    ('(e)','reduction of a carboxylic acid using LiAlH₄'),
    ('(f)','hydrolysis of an ester using dilute acid or dilute alkali and heat'))
h('从烯烃出发     双键两端分别接什么？')
tbl(['Reagents and conditions|Change|Product from CH₃CH=CH₂',
     'Steam, H₃PO₄ catalyst, about 300 °C and 60 atm|Add H and OH|CH₃CH(OH)CH₃ (major)\npropan-2-ol',
     'Cold, dilute, acidified KMnO₄(aq)|Add OH and OH|CH₃CH(OH)CH₂OH\npropane-1,2-diol'],[2,1.25,2.25])
zh('丙烯水合的次产物是 propan-1-ol，问所有产物时要写上。冷、稀、酸性 KMnO₄ 在两个原双键碳上各加一个 –OH，碳链不断。不能漏掉 cold 和 dilute，否则可能发生氧化断裂。')
h('从卤代烃或含氧化合物出发     先标原有碳骨架')
tbl(['Starting group|Reagents and conditions|Equation',
     'Halogenoalkane|NaOH(aq), heat under reflux|RX + OH⁻ → ROH + X⁻',
     'Aldehyde|NaBH₄ or LiAlH₄|RCHO + 2[H] → RCH₂OH',
     'Ketone|NaBH₄ or LiAlH₄|RCOR′ + 2[H] → RCH(OH)R′',
     'Carboxylic acid|LiAlH₄ in dry ether, then water|RCOOH + 4[H] → RCH₂OH + H₂O'],[1.4,1.84,2.95],10.6)
zh('取代时 X 原来连哪个碳，–OH 就连哪个碳。还原时羰基碳不丢失。要保留 –COOH 而只还原醛或酮，选 NaBH₄。LiAlH₄ 先在无水条件下反应，再加水处理。')
tag('Which alcohol is formed on hydrolysis of an ester?')
en('CH₃COOCH₂CH₃ + H₂O ⇌ CH₃COOH + CH₃CH₂OH     (dilute acid, heat)','CH₃COOCH₂CH₃ + NaOH → CH₃COONa + CH₃CH₂OH     (aqueous alkali, heat)')
zh('从酯的 C=O 沿单键找 O，O 另一端的烃基决定醇。酸水解和碱水解都得到同一种醇，酸端分别为酸和盐。')
box('倒推同一种醇','目标 CH₃CH(OH)CH₃。把中间的 CH(OH) 改回 C=O 得丙酮，把 OH 换回 Br 得 2-溴丙烷，或逆推丙烯水合。丙酸还原只能得到末端带 OH 的 propan-1-ol。')
end()

start('16.1   Classification, sodium and acidity','醇的级别、与钠反应及酸性')
syl(('3(a)','classify alcohols as primary, secondary and tertiary alcohols, to include examples with more than one alcohol group'),
    ('2(c)','describe the reaction with Na(s)'),
    ('5','explain the acidity of alcohols compared with water'))
h('分类逐个看羟基碳，计算再数全部反应位点')
tbl(['Class|Group|C atoms bonded to C–OH|H atoms on that C',
     'Primary|RCH₂OH|1|2','Secondary|R₂CHOH|2|1','Tertiary|R₃COH|3|0'],[1.25,1.3,2.55,1.85],10.7,3.3)
zh('HOCH₂–CH(OH)–C(OH)(CH₃)₂ 从左至右依次为伯、仲、叔醇羟基。环上 CHOH 连两个环碳，属仲醇。甲醇没有烷基连在羟基碳上，氧化时按伯醇处理。–COOH 内的 OH 不计作醇羟基。')
point('In a secondary alcohol, the carbon bearing the OH group is bonded to two other carbon atoms.', 'S16b1')
tag('Describe the reaction of ethanol with sodium.')
en('2CH₃CH₂OH + 2Na → 2CH₃CH₂O⁻Na⁺ + H₂')
point('Effervescence is observed.', '770 811 1450 1586 2129 S16d2')
point('Hydrogen is evolved and sodium ethoxide is formed.', 'S16d2 B341')
point('The reaction is less vigorous than the reaction of sodium with water.', 'S16d2 B341')
zh('断 O–H 键，C–O 保留。蒸去过量乙醇可见白色乙醇钠固体。伯、仲、叔醇都能放氢，因此不能仅用钠区分级别。样品含水也会冒泡。')
h('由气体体积反推 –OH 数目')
point('One mole of alcohol groups produces half a mole of H₂ with excess sodium.', '1557 1937')
en('Number of reacting O–H groups per molecule = 2n(H₂) / n(sample)')
zh('例如 0.00200 mol 纯二元醇与过量 Na 反应，在室温常压下得 48.0 cm³ 气体。n(H₂) = 48.0 / 24 000 = 0.00200 mol，故每个分子有 2 个可反应的 O–H。')
warn('有 –COOH 时它也与 Na 放氢，须扣除。若已知只有醇和羧酸两类 O–H，可另用 NaHCO₃ 放出 CO₂ 的量求羧基数。')
tag('Why is ethanol a weaker acid than water?')
point('The ethyl group has a positive inductive effect.', '2068 S16a1')
point('This makes ethanol less likely to donate a proton than water.', '2068 S16a1')
en('C₂H₅OH ⇌ C₂H₅O⁻ + H⁺                    H₂O ⇌ OH⁻ + H⁺')
box('从生成的负离子看','乙基向 O 供电子，使乙醇根上已经带负电的 O 更易重新接受 H⁺。OH⁻ 没有这样的供电子烷基。醇能和金属钠反应，并不表示能像羧酸一样与 NaOH 水溶液发生明显中和。')
end()

start('16.1   Oxidation, distillation and reflux','氧化     先选产物，再定装置和条件')
syl(('2(d)','describe oxidation with acidified K₂Cr₂O₇ or acidified KMnO₄ to:'),
    ('(i)','carbonyl compounds by distillation'),
    ('(ii)','carboxylic acids by refluxing (primary alcohols give aldehydes which can be further oxidised to carboxylic acids, secondary alcohols give ketones, tertiary alcohols cannot be oxidised)'),
    ('3(b)','state characteristic distinguishing reactions, e.g. mild oxidation with acidified K₂Cr₂O₇, colour change from orange to green'))
h('保留碳骨架     先去 O–H 的 H，再去同一碳上的 H')
tbl(['Starting alcohol|Conditions and product|Equation',
     'Primary|Limited oxidant, warm and distil off the aldehyde|RCH₂OH + [O] → RCHO + H₂O',
     'Primary|Excess oxidant, heat under reflux to form the acid|RCH₂OH + 2[O] → RCOOH + H₂O',
     'Secondary|Heat and distil the ketone|R₂CHOH + [O] → R₂CO + H₂O',
     'Tertiary|Mild oxidation|No reaction'],[1,2.2,2.95],10.7,3.5)
tag('Why is ethanal distilled off as it forms?')
point('Ethanal has a lower boiling point than ethanol.', '119')
point('There is hydrogen bonding between ethanol molecules.', '119')
point('Distillation removes ethanal before it is further oxidised to ethanoic acid.', '119 247 S16d3')
zh('乙醛分子之间没有 O–H 提供氢键。蒸气离开反应瓶，在斜向下的冷凝管中液化后另行收集。若只写“加热”不能说明怎样停在醛。')
tag('Why use excess oxidising agent and heat under reflux to make the acid?')
point('Reflux allows complete oxidation of the alcohol and the aldehyde to the acid.', '1236 S16d3')
zh('竖直冷凝管使挥发物冷凝后流回反应瓶，醛继续与氧化剂接触。第二步 RCHO + [O] → RCOOH，不再生成水。')
zh('反应顺序与装置要分清。若题目先回流使伯醇完全氧化，最后才蒸馏收集，得到的仍然是酸。')
h('Observations     酸化用稀 H₂SO₄')
point('Acidified potassium dichromate(VI) changes from orange to green.', '53 704 770 894 1480 1586 1616 2129 2370 S16d3','计有机氧化中同一颜色变化。阳性底物须另行判断。')
point('Acidified potassium manganate(VII) changes from purple to colourless.', '53 1586 1616 1819 S16d3')
point('A secondary alcohol is oxidised to a ketone.', '1345 S16d3')
point('A tertiary alcohol is not oxidised under these conditions.', '1345 S16d3')
point('With a tertiary alcohol alone, the dichromate solution remains orange.', '894 S16b3')
warn('伯醇、仲醇都可使重铬酸钾变绿。要区分两者，先分别蒸出产物，再用 Tollens’ 或 Fehling’s 试剂区分醛和酮。')
end()

start('16.1   Combustion, substitution and esters','燃烧、卤代与酯化     产物中保留哪条键？')
syl(('2(a)','describe the reaction with oxygen (combustion)'),
    ('2(b)','substitution to form halogenoalkanes, e.g. by reaction with HX(g) or with KCl and concentrated H₂SO₄ or concentrated H₃PO₄ or with PCl₃ and heat or with PCl₅ or with SOCl₂'),
    ('2(f)','formation of esters by reaction with carboxylic acids and concentrated H₂SO₄ as catalyst as exemplified by ethanol'))
h('Complete combustion     原分子中的 O 也要计入')
en('C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O','2HOCH₂CH₂OH + 5O₂ → 4CO₂ + 6H₂O')
zh('先按 C、H 配 CO₂ 和 H₂O，再从产物氧原子总数中扣除有机物自带的 O，余数除以 2。乙醇和乙二醇碳氢数相同，后者每摩尔完全燃烧少用 0.5 mol O₂。')
h('Substitution     整个 –OH 换成 X')
tbl(['Reagent|Equation',
     'HX(g), e.g. HBr|C₂H₅OH + HBr → C₂H₅Br + H₂O',
     'KCl + concentrated H₂SO₄ or H₃PO₄|C₂H₅OH + HCl → C₂H₅Cl + H₂O',
     'PCl₃, heat|3C₂H₅OH + PCl₃ → 3C₂H₅Cl + H₃PO₃',
     'PCl₅|C₂H₅OH + PCl₅ → C₂H₅Cl + POCl₃ + HCl',
     'SOCl₂|C₂H₅OH + SOCl₂ → C₂H₅Cl + SO₂ + HCl'],[2,3.25],10.65,3.1)
tag('What is observed with PCl₅? Why must the sample be dry?')
point('Steamy fumes are produced.', '1961 B341')
point('Water also reacts with PCl₅, producing hydrogen chloride.', '1482 B341')
en('PCl₅ + H₂O → POCl₃ + 2HCl')
zh('HCl 遇湿空气形成白雾。样品含水也会给出这个现象。分子另有 –COOH 时，不能单凭白雾认定有醇羟基。')
h('Esterification     醇的 C–O 键保留')
en('Heat the alcohol and carboxylic acid under reflux with concentrated sulfuric acid as catalyst.')
en('CH₃COOH + HOCH₂CH₃ ⇌ CH₃COOCH₂CH₃ + H₂O')
zh('从羧基去 OH，从醇羟基去 H，连接成 –C(=O)–O–。所得 ethyl ethanoate 的 ethyl 来自乙醇。每生成一个酯键净失一分子水。羟基酸分子内成酯时，从醇氧沿碳链数到羧基碳，两端都计入环。')
box('多官能团','HOCH₂CH₂OH 与足量 CH₃COOH 可形成 CH₃COOCH₂CH₂OCOCH₃。完全二酯化的计量比为 1 : 2。反应可逆，实得量仍取决于平衡，催化剂只加快到达平衡。')
end()

start('16.1   Dehydration and the iodoform test','脱水与碘仿检验     看清羟基旁边的碳')
syl(('2(e)','dehydration to an alkene, by using a heated catalyst, e.g. Al₂O₃ or a concentrated acid'),
    ('4','deduce the presence of a CH₃CH(OH)– group in an alcohol, CH₃CH(OH)–R, from its reaction with alkaline I₂(aq) to form a yellow precipitate of tri-iodomethane and an ion, RCO₂⁻'))
h('Dehydration     哪些相邻碳能提供 H？')
en('Pass alcohol vapour over heated aluminium oxide, or heat the alcohol with concentrated sulfuric acid.')
en('CH₃CH₂OH → CH₂=CH₂ + H₂O')
zh('先找带 OH 的碳，再找与它直接相连且有 H 的碳。去掉 OH 和邻碳的 H，在这两碳之间画 C=C。按对称性去重，最后检查每个双键是否存在 cis/trans 异构。')
tbl(['Alcohol|Possible products',
     'CH₃CH(OH)CH₂CH₃|but-1-ene, cis-but-2-ene, trans-but-2-ene',
     '(CH₃)₃COH|2-methylpropene',
     '(CH₃)₃CCH₂OH|No adjacent C–H bond for direct elimination'],[1.85,3.2])
zh('叔醇的羟基碳上没有 H，仍可从邻碳取 H 脱水。氧化成羰基才要求同一个碳上有 H。环上逐侧检查，环外 –CH₂OH 脱水时也可能形成环外双键。')
h('Iodoform test     哪些醇能生成黄色沉淀？')
tag('Warm a fresh sample with aqueous iodine and aqueous NaOH.')
point('A yellow precipitate forms.', '811 1158 1192 1418 1586 1616 1782 1872 2093 2129 2395 S16b4','计碱性碘试验的共同现象，含醇及羰基化合物。部分 MS 也接受其他相近色调。')
point('For a simple alcohol, a positive test indicates the group CH₃CH(OH)–R.', '387 1694 1742 2172 S16b4')
zh('R 可为 H 或烷基。乙醇先氧化为乙醛，符合条件的仲醇先氧化为甲基酮。两者都提供 CH₃C(=O)–，再生成 CHI₃ 和 RCOO⁻。')
tbl(['Alcohol|Intermediate|Products to identify',
     'CH₃CH₂OH|CH₃CHO|CHI₃ + HCOO⁻',
     'CH₃CH(OH)CH₂CH₃|CH₃COCH₂CH₃|CHI₃ + CH₃CH₂COO⁻',
     'CH₃CH₂CH(OH)CH₂CH₃|CH₃CH₂COCH₂CH₃|No yellow precipitate'],[2.25,1.8,2.05],10.6,3.6)
warn('仲醇不一定阳性。要有 CH₃ 直接连在 CH(OH) 上。叔醇即使带多个甲基也没有所需的 CH(OH)。')
box('两种阴性','2,4-DNPH 与碘仿试验都阴性，不能锁定某一种醇。propan-1-ol、butan-1-ol 和 pentan-3-ol 均符合，还须结合分子式、氧化产物或其他证据。')
end()

start('16.1   Applying several reactions to one molecule','多官能团分子     各个反应位点怎样合并？')
h('过量氧化剂回流     每个羟基分别计数')
en('HOCH₂–CH(OH)–C(OH)(CH₃)–CH₂OH')
zh('四个醇羟基都能与钠放氢，但氧化时要逐个看带 OH 的碳。用过量酸性 K₂Cr₂O₇ 回流时，先画完整碳架，再只改动能被氧化的位置。')
tbl(['Group|Number|Product at each site|Total [O]',
     'Primary   –CH₂OH|2|–COOH|2 × 2 = 4',
     'Secondary   –CH(OH)–|1|–C(=O)–|1 × 1 = 1',
     'Tertiary   >C(OH)–|1|unchanged|0'],[2.1,1,1.85,1.2])
en('HOCH₂CH(OH)C(OH)(CH₃)CH₂OH + 5[O] → HOOC–CO–C(OH)(CH₃)–COOH + 3H₂O')
zh('检验分子式。两个伯醇各少 2H、多 1O，仲醇少 2H。由 C₅H₁₂O₄ 得 C₅H₆O₆。水分子数等于发生上述氧化的醇羟基数。')
tag('How much acidified dichromate is needed?')
en('Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O')
zh('1 个 [O] 对应转移 2 个电子。每摩尔该醇放出 10 mol 电子，每摩尔重铬酸根接受 6 mol。取最小整数比 3 : 5，再用 H⁺ 和 H₂O 配平。')
en('3C₅H₁₂O₄ + 5Cr₂O₇²⁻ + 40H⁺ → 3C₅H₆O₆ + 10Cr³⁺ + 29H₂O')
warn('若原有 –CHO，氧化成酸另需 1[O]。若将伯醇氧化停在醛，每个 –CH₂OH 只耗 1[O]。')
h('改变试剂，还要重新圈哪些位置？')
tag('Consider CH₂=CHCH₂CH(OH)CH₃.')
tbl(['Reagent|Change to check|Organic product',
     'Excess HBr|Add HBr across C=C and replace OH by Br|CH₃CHBrCH₂CHBrCH₃ (major)',
     'Acidified K₂Cr₂O₇|Oxidise the secondary alcohol|CH₂=CHCH₂COCH₃',
     'Cold, dilute, acidified KMnO₄|Form a vicinal diol at C=C|HOCH₂CH(OH)CH₂CH(OH)CH₃'],[1.55,2.1,2.55],10.6)
point('Hot concentrated acidified KMnO₄ cleaves the C=C bond and also oxidises the secondary alcohol.', '2157','同一分子兼有烯键和可氧化的醇羟基。此处以另一种底物运用同一原则。')
zh('此例的末端 CH₂ 生成 CO₂，双键另一端的 CH 变成 –COOH，仲醇变成酮，留下 HOOCCH₂COCH₃。断键规则见主题 14。')
box('若改问产率','按反应式先确定限量试剂。例，2.30 g 乙醇与过量氧化剂回流，乙醇和乙酸的物质的量比为 1 : 1。若收率 80.0%，则实得乙酸质量为 (2.30 / 46.0) × 60.0 × 0.800 = 2.40 g。')
end()
