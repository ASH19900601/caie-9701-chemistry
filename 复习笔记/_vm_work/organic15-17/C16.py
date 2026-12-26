start('16.1   Six routes to alcohols','16.1   Alcohols     从原料推断产物结构')
syl(('1','recall the reactions (reagents and conditions) by which alcohols can be produced:'),
    ('(a)','electrophilic addition of steam to an alkene, H₂O(g) and H₃PO₄ catalyst'),
    ('(b)','reaction of alkenes with cold dilute acidified potassium manganate(VII) to form a diol'),
    ('(c)','substitution of a halogenoalkane using NaOH(aq) and heat'),
    ('(d)','reduction of an aldehyde or ketone using NaBH₄ or LiAlH₄'),
    ('(e)','reduction of a carboxylic acid using LiAlH₄'),
    ('(f)','hydrolysis of an ester using dilute acid or dilute alkali and heat'))
h('从 alkene 出发     C=C 两端分别接什么？')
tbl(['Reagents and conditions|Change|Product from CH₃CH=CH₂',
     'Steam, H₃PO₄ catalyst, about 300 °C and 60 atm|Add H and OH|CH₃CH(OH)CH₃ (major)\npropan-2-ol',
     'Cold, dilute, acidified KMnO₄(aq)|Add OH and OH|CH₃CH(OH)CH₂OH\npropane-1,2-diol'],[2,1.25,2.25])
zh('Propene 的 hydration 也生成少量 propan-1-ol，问所有产物时要写上。Cold, dilute, acidified KMnO₄ 使 C=C 两端各接一个 –OH，carbon chain 不断。不能漏掉 cold 和 dilute，否则可能发生 oxidative cleavage。')
h('从 halogenoalkanes 或含 O 的原料出发     先标出 carbon skeleton')
tbl(['Starting group|Reagents and conditions|Equation',
     'Halogenoalkane|NaOH(aq), heat under reflux|RX + OH⁻ → ROH + X⁻',
     'Aldehyde|NaBH₄ or LiAlH₄|RCHO + 2[H] → RCH₂OH',
     'Ketone|NaBH₄ or LiAlH₄|RCOR′ + 2[H] → RCH(OH)R′',
     'Carboxylic acid|LiAlH₄ in dry ether, then water|RCOOH + 4[H] → RCH₂OH + H₂O'],[1.4,1.84,2.95],10.6)
zh('Substitution 时，–OH 接在原来连 X 的 C 上。Reduction 时保留 carbonyl carbon。\n只还原 aldehyde 或 ketone 而保留 –COOH，选 NaBH₄。用 LiAlH₄ 要先在无水条件下反应，再加水。')
tag('Which alcohol is formed on hydrolysis of an ester?')
en('CH₃COOCH₂CH₃ + H₂O ⇌ CH₃COOH + CH₃CH₂OH     (dilute acid, heat)','CH₃COOCH₂CH₃ + NaOH → CH₃COONa + CH₃CH₂OH     (aqueous alkali, heat)')
zh('从 ester 的 C=O 沿 C–O 找到 O。O 另一端的 hydrocarbon group 决定生成哪种 alcohol。\nAcid hydrolysis 与 alkaline hydrolysis 得同一 alcohol，另分别得 carboxylic acid 和 carboxylate salt。')
box('倒推同一种 alcohol 的原料','目标 CH₃CH(OH)CH₃。CH(OH) 改回 C=O 得 propanone，–OH 换回 Br 得 2-bromopropane。\n也可逆推至 propene 的 hydration。Propanoic acid 经 reduction 只得 –OH 在末端的 propan-1-ol。')
end()

start('16.1   Classification, sodium and acidity','Alcohols     Classification, reaction with sodium and acidity')
syl(('3(a)','classify alcohols as primary, secondary and tertiary alcohols, to include examples with more than one alcohol group'),
    ('2(c)','describe the reaction with Na(s)'),
    ('5','explain the acidity of alcohols compared with water'))
h('分类看每个连 –OH 的 C，计算时数全所有反应位点')
tbl(['Class|Group|C atoms bonded to C–OH|H atoms on that C',
     'Primary|RCH₂OH|1|2','Secondary|R₂CHOH|2|1','Tertiary|R₃COH|3|0'],[1.25,1.3,2.55,1.85],10.7,3.3)
zh('HOCH₂–CH(OH)–C(OH)(CH₃)₂ 从左到右依次为 primary alcohol、secondary alcohol 和 tertiary alcohol。\n环上 CHOH 接两个环内 C，属 secondary alcohol。–COOH 中的 –OH 不算 alcohol。\nMethanol 的 C 不连 alkyl group，oxidation 时按 primary alcohol 处理。')
point('In a secondary alcohol, the carbon bearing the OH group is bonded to two other carbon atoms.', 'S16b1')
tag('Describe the reaction of ethanol with sodium.')
en('2CH₃CH₂OH + 2Na → 2CH₃CH₂O⁻Na⁺ + H₂')
point('Effervescence is observed.', '770 811 1450 1586 2129 S16d2')
point('Hydrogen is evolved and sodium ethoxide is formed.', 'S16d2 B341')
point('The reaction is less vigorous than the reaction of sodium with water.', 'S16d2 B341')
zh('断 O–H，保留 C–O。蒸去过量 ethanol 可见白色 sodium ethoxide 固体。\nPrimary、secondary 和 tertiary alcohols 都能与 Na 放出 H₂，不能据此区分。样品含水也会冒泡。')
h('由气体体积反推 –OH 数目')
point('One mole of alcohol groups produces half a mole of H₂ with excess sodium.', '1557 1937')
en('Number of reacting O–H groups per molecule = 2n(H₂) / n(sample)')
zh('例如 0.00200 mol 纯 diol 与过量 Na 反应，在室温常压下得 48.0 cm³ 气体。\nn(H₂) = 48.0 / 24 000 = 0.00200 mol，故每个分子有 2 个可反应的 O–H。')
warn('–COOH 也与 Na 放出 H₂，须扣除。若 O–H 只来自 alcohol 和 carboxylic acid，可另用 NaHCO₃ 放出的 CO₂ 求出 –COOH 的数目。')
tag('Why is ethanol a weaker acid than water?')
point('The ethyl group has a positive inductive effect.', '2068 S16a1')
point('This makes ethanol less likely to donate a proton than water.', '2068 S16a1')
en('C₂H₅OH ⇌ C₂H₅O⁻ + H⁺                    H₂O ⇌ OH⁻ + H⁺')
box('从生成的 anion 看','Ethyl group 向 O 供电子，使 ethoxide ion 中的 O⁻ 更易重新接受 H⁺。OH⁻ 没有这样的 alkyl group。\nAlcohol 能与 Na 反应，并不表示能像 carboxylic acid 一样与 NaOH(aq) 明显中和。')
end()

start('16.1   Oxidation, distillation and reflux','Oxidation     先选产物，再定装置和条件')
syl(('2(d)','describe oxidation with acidified K₂Cr₂O₇ or acidified KMnO₄ to:'),
    ('(i)','carbonyl compounds by distillation'),
    ('(ii)','carboxylic acids by refluxing (primary alcohols give aldehydes which can be further oxidised to carboxylic acids, secondary alcohols give ketones, tertiary alcohols cannot be oxidised)'),
    ('3(b)','state characteristic distinguishing reactions, e.g. mild oxidation with acidified K₂Cr₂O₇, colour change from orange to green'))
h('保留 carbon skeleton     先去 O–H 的 H，再去同一个 C 上的 H')
tbl(['Starting alcohol|Conditions and product|Equation',
     'Primary|Limited oxidant, warm and distil off the aldehyde|RCH₂OH + [O] → RCHO + H₂O',
     'Primary|Excess oxidant, heat under reflux to form the acid|RCH₂OH + 2[O] → RCOOH + H₂O',
     'Secondary|Heat and distil the ketone|R₂CHOH + [O] → R₂CO + H₂O',
     'Tertiary|Mild oxidation|No reaction'],[1,2.2,2.95],10.7,3.5)
tag('Why is ethanal distilled off as it forms?')
point('Ethanal has a lower boiling point than ethanol.', '119')
point('There is hydrogen bonding between ethanol molecules.', '119')
point('Distillation removes ethanal before it is further oxidised to ethanoic acid.', '119 247 S16d3')
zh('Ethanal 分子间没有 O–H 提供 hydrogen bonding。蒸气离开反应瓶，在向下倾斜的 condenser 中液化后另行收集。只写加热不能说明怎样让反应停在 aldehyde。')
tag('Why use excess oxidising agent and heat under reflux to make the acid?')
point('Reflux allows complete oxidation of the alcohol and the aldehyde to the acid.', '1236 S16d3')
zh('Reflux 时，竖直的 condenser 使挥发物冷凝后流回反应瓶，aldehyde 继续与 oxidising agent 接触。第二步 RCHO + [O] → RCOOH，不再生成 H₂O。')
zh('若先 reflux 使 primary alcohol 完全氧化，最后才用 distillation 收集，产物仍是 carboxylic acid。')
h('Observations     酸化用稀 H₂SO₄')
point('Acidified potassium dichromate(VI) changes from orange to green.', '53 704 770 894 1480 1586 1616 2129 2370 S16d3','计 organic oxidation 中的同一颜色变化。哪种 substrate 呈阳性须另行判断。')
point('Acidified potassium manganate(VII) changes from purple to colourless.', '53 1586 1616 1819 S16d3')
point('A secondary alcohol is oxidised to a ketone.', '1345 S16d3')
point('A tertiary alcohol is not oxidised under these conditions.', '1345 S16d3')
point('With a tertiary alcohol alone, the dichromate solution remains orange.', '894 S16b3')
warn('Primary 和 secondary alcohols 都可使 acidified K₂Cr₂O₇ 变绿。要区分两者，先分别蒸出产物，\n再用 Tollens’ reagent 或 Fehling’s solution 区分 aldehyde 和 ketone。')
end()

start('16.1   Combustion, substitution and esters','Combustion, substitution and esterification     保留哪条键？')
syl(('2(a)','describe the reaction with oxygen (combustion)'),
    ('2(b)','substitution to form halogenoalkanes, e.g. by reaction with HX(g) or with KCl and concentrated H₂SO₄ or concentrated H₃PO₄ or with PCl₃ and heat or with PCl₅ or with SOCl₂'),
    ('2(f)','formation of esters by reaction with carboxylic acids and concentrated H₂SO₄ as catalyst as exemplified by ethanol'))
h('Complete combustion     原分子中的 O 也要计入')
en('C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O','2HOCH₂CH₂OH + 5O₂ → 4CO₂ + 6H₂O')
zh('先按 C、H 配 CO₂ 和 H₂O。从产物 O 的总数扣掉 alcohol 自带的 O，余数除以 2。\nEthanol 和 ethane-1,2-diol 的 C、H 数相同，后者每 mol 发生 complete combustion 少用 0.5 mol O₂。')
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
zh('HCl 遇湿空气形成白雾。样品含水也会起白雾。若另有 –COOH，不能据此认定有 alcohol group。')
h('Esterification     保留 alcohol 的 C–O')
en('Heat the alcohol and carboxylic acid under reflux with concentrated sulfuric acid as catalyst.')
en('CH₃COOH + HOCH₂CH₃ ⇌ CH₃COOCH₂CH₃ + H₂O')
zh('从 –COOH 去掉 –OH，从 alcohol 的 –OH 去掉 H，接成 –C(=O)–O–。Ethyl ethanoate 的 ethyl group 来自 ethanol。每形成一个 ester linkage 净失一分子 H₂O。Hydroxy acid 形成 cyclic ester 时，从 alcohol 的 O 沿 carbon chain 数到 carboxyl carbon，两端都算入环。')
box('多个 functional groups','HOCH₂CH₂OH 与足量 CH₃COOH 可生成 CH₃COOCH₂CH₂OCOCH₃。两个 –OH 都参与 esterification 时，计量比为 1 : 2。反应可逆，实得量取决于平衡，catalyst 只加快达到平衡。')
end()

start('16.1   Dehydration and the iodoform test','Dehydration and the iodoform test     检查 –OH 附近的结构')
syl(('2(e)','dehydration to an alkene, by using a heated catalyst, e.g. Al₂O₃ or a concentrated acid'),
    ('4','deduce the presence of a CH₃CH(OH)– group in an alcohol, CH₃CH(OH)–R, from its reaction with alkaline I₂(aq) to form a yellow precipitate of tri-iodomethane and an ion, RCO₂⁻'))
h('Dehydration     哪些相邻的 C 能提供 H？')
en('Pass alcohol vapour over heated aluminium oxide, or heat the alcohol with concentrated sulfuric acid.')
en('CH₃CH₂OH → CH₂=CH₂ + H₂O')
zh('找到连 –OH 的 C，再找与它直接相连且有 H 的 C。删去 –OH 和相邻 C 上的 H，在这两个 C 间画 C=C。\n按对称性去重，再检查每个 C=C 能否产生 cis–trans isomerism。')
tbl(['Alcohol|Possible products',
     'CH₃CH(OH)CH₂CH₃|but-1-ene, cis-but-2-ene, trans-but-2-ene',
     '(CH₃)₃COH|2-methylpropene',
     '(CH₃)₃CCH₂OH|No adjacent C–H bond for direct elimination'],[1.85,3.2])
zh('Tertiary alcohol 中连 –OH 的 C 上没有 H，仍可从相邻 C 取 H 发生 dehydration。\n要氧化为 carbonyl compound，才要求同一个 C 上有 H。环上要逐侧检查，环外的 –CH₂OH 也可能经 dehydration 形成环外 C=C。')
h('Iodoform test     哪些 alcohols 能生成黄色沉淀？')
tag('Warm a fresh sample with aqueous iodine and aqueous NaOH.')
point('A yellow precipitate forms.', '811 1158 1192 1418 1586 1616 1782 1872 2093 2129 2395 S16b4','计 iodoform test 的共同现象，含 alcohols 和 carbonyl compounds。部分 MS 也接受其他相近色调。')
point('For a simple alcohol, a positive test indicates the group CH₃CH(OH)–R.', '387 1694 1742 2172 S16b4')
zh('R 可为 H 或 alkyl group。Ethanol 先氧化为 ethanal，符合条件的 secondary alcohol 先变为 methyl ketone。\n两者都提供 CH₃C(=O)–，再生成 CHI₃ 和 RCOO⁻。')
tbl(['Alcohol|Intermediate|Products to identify',
     'CH₃CH₂OH|CH₃CHO|CHI₃ + HCOO⁻',
     'CH₃CH(OH)CH₂CH₃|CH₃COCH₂CH₃|CHI₃ + CH₃CH₂COO⁻',
     'CH₃CH₂CH(OH)CH₂CH₃|CH₃CH₂COCH₂CH₃|No yellow precipitate'],[2.25,1.8,2.05],10.6,3.6)
warn('Secondary alcohol 不一定呈阳性，必须有 CH₃ 直接连在 CH(OH) 上。Tertiary alcohol 即使带多个 methyl groups 也没有所需的 CH(OH)。')
box('两项检验均呈阴性','2,4-DNPH test 和 iodoform test 都呈阴性，不能锁定一种 alcohol。Propan-1-ol、butan-1-ol、pentan-3-ol 均符合，仍须结合 molecular formula、oxidation products 或其他证据判断。')
end()

start('16.1   Applying several reactions to one molecule','多个 functional groups     各个反应位点怎样合并？')
h('Reflux with excess oxidising agent     逐个检查 –OH')
en('HOCH₂–CH(OH)–C(OH)(CH₃)–CH₂OH')
zh('四个 alcohol 位点都能与 Na 放出 H₂。判断 oxidation 时，须逐个看连 –OH 的 C。\n用过量 acidified K₂Cr₂O₇ 进行 reflux，先画完整 carbon skeleton，再只改动能被氧化的位置。')
tbl(['Group|Number|Product at each site|Total [O]',
     'Primary   –CH₂OH|2|–COOH|2 × 2 = 4',
     'Secondary   –CH(OH)–|1|–C(=O)–|1 × 1 = 1',
     'Tertiary   >C(OH)–|1|unchanged|0'],[2.1,1,1.85,1.2])
en('HOCH₂CH(OH)C(OH)(CH₃)CH₂OH + 5[O] → HOOC–CO–C(OH)(CH₃)–COOH + 3H₂O')
zh('核对 molecular formula。两个 primary alcohol 位点各少 2H、多 1O，secondary alcohol 位点少 2H。由 C₅H₁₂O₄ 得 C₅H₆O₆。生成的 H₂O 分子数等于发生上述 oxidation 的 alcohol 位点数。')
tag('How much acidified dichromate is needed?')
en('Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O')
zh('1 个 [O] 对应转移 2 个电子。每 mol 该 alcohol 放出 10 mol 电子，每 mol Cr₂O₇²⁻ 接受 6 mol。取最小整数比 3 : 5，再用 H⁺ 和 H₂O 配平。')
en('3C₅H₁₂O₄ + 5Cr₂O₇²⁻ + 40H⁺ → 3C₅H₆O₆ + 10Cr³⁺ + 29H₂O')
warn('原有 –CHO 变为 –COOH 另需 1[O]。Primary alcohol 只变到 aldehyde 时，每个 –CH₂OH 耗 1[O]。')
h('改变试剂，还要重新圈哪些位置？')
tag('Consider CH₂=CHCH₂CH(OH)CH₃.')
tbl(['Reagent|Change to check|Organic product',
     'Excess HBr|Add HBr across C=C and replace OH by Br|CH₃CHBrCH₂CHBrCH₃ (major)',
     'Acidified K₂Cr₂O₇|Oxidise the secondary alcohol|CH₂=CHCH₂COCH₃',
     'Cold, dilute, acidified KMnO₄|Form a vicinal diol at C=C|HOCH₂CH(OH)CH₂CH(OH)CH₃'],[1.55,2.1,2.55],10.6)
point('Hot concentrated acidified KMnO₄ cleaves the C=C bond and also oxidises the secondary alcohol.', '2157','同一分子兼有 C=C 和可氧化的 alcohol group。此处用另一种 substrate 运用同一原则。')
zh('此例末端 CH₂ 生成 CO₂，C=C 另一端的 CH 变成 –COOH，secondary alcohol 变成 ketone，留下 HOOCCH₂COCH₃。Oxidative cleavage 的规则见主题 14。')
box('若改问产率','先按反应式确定 limiting reagent。2.30 g ethanol 与过量 oxidising agent 一起 reflux，ethanol 与 ethanoic acid 的物质的量比为 1 : 1。若 percentage yield 为 80.0%，则实得 ethanoic acid 的质量为 (2.30 / 46.0) × 60.0 × 0.800 = 2.40 g。')
end()
