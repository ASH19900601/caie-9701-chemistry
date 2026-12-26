start('21.1   Identifying functional groups','21.1   Organic synthesis     怎样检验多个 functional groups？（引申）')
syl(('1','for an organic molecule containing several functional groups:'),
    ('(a)','identify organic functional groups using the reactions in the syllabus'),
    ('(b)','predict properties and reactions'))
zh('每次取新样品。问 observation 写颜色变化、沉淀或气泡，问 conclusion 再写 functional group。')
h('C=C 与 –COOH     一个分子可以两项都阳性（引申）')
tag('Add bromine water, away from UV light.     C=C（基础）')
point('Bromine water changes from orange to colourless.', '209 421 549 889 965 1269 1524 1586 1961 2240 S21b7','按 C=C 使 Br₂ 褪色的观察计，含暗处加 Br₂ 的题。')
tag('Add aqueous sodium carbonate.     –COOH（基础）')
point('Effervescence is observed.', '704 1032 1195 1341 1484 1524 1586 1782 S21b2','限 carboxylic acid 与 carbonate 或 hydrogencarbonate 的观察。')
tag('Add sodium metal to a fresh, dry sample.     Alcohol or carboxylic acid（基础）')
point('Effervescence occurs when sodium is added to an alcohol.', '770 811 1450 1586 2129 S16d2','计 Na 与 alcohol 的 –OH 反应的现象。必须另取无水样品。')
zh('CH₂=CHCOOH 使 bromine water 褪色，与 Na₂CO₃ 反应放出 CO₂。\nNa 不能区分 alcohol 和 carboxylic acid。每 2 mol 这类 O–H 放出 1 mol H₂。')
tag('Why does ethanol have a higher boiling point than ethanal?（引申）')
point('Ethanol boils at a higher temperature due to intermolecular hydrogen bonding.', '119 B338','Ethanol 和 ethanal 的比较，联系 distillation。')
zh('Ethanal 分子间无 hydrogen bonding。结构相近时，alcohol 的 –OH 越多，通常沸点越高，越易溶于水。')
h('Aldehyde or ketone?     先确定范围，再区分类别（引申）')
tag('Add 2,4-DNPH.     RCHO or RCOR′（基础）')
point('An orange precipitate forms.', '54 182 770 924 1000 1043 1195 1234 1341 1416 1450 1586 1616 1782 1872 1936 2052 2093 2129 2169 S21b7','沉淀颜色以该卷为准。试剂本身呈橙色，不能只写变橙。')
zh('Ester 或 carboxylic acid 本身的 C=O 不产生该沉淀。若只剩简单的 aldehydes 和 ketones，再做下列任一项。')
tag('Warm with Tollens’ reagent.     RCHO（基础）')
point('A silver mirror forms with the aldehyde.', '53 78 811 1189 1234 1450 1616 1872 2093 S21b7')
point('There is no visible change with the ketone.', '1872 S17e3')
tag('Warm with Fehling’s solution.     RCHO（基础）')
point('A brick-red precipitate forms with the aldehyde.', '53 1616 1819 S17e2')
point('Fehling’s solution does not oxidise simple ketones.', '2053 S17e3')
tag('Warm with I₂(aq) and NaOH(aq).     CH₃COR or CH₃CH(OH)R（基础）')
point('A yellow precipitate of triiodomethane forms.', '811 1158 1192 1418 1586 1616 1782 1872 2093 2129 2395 S17a1','计黄色沉淀的观察，CHI₃ 的身份另见 SME。')
box('联合判断（引申）','R 为 H 或 hydrocarbon group。Ethanol 会氧化为 ethanal，二者均阳性。CH₃COOR 不据此判阳性。\n若只在 aldehyde 与 ketone 中选，2,4-DNPH 和 iodoform 均阳性、Tollens’ 阴性，才选 methyl ketone。')
end()

start('21.1   Choosing reagents and conditions','Functional group interconversions     看溶剂、温度和反应位置（基础）')
syl(('2','devise multi-step synthetic routes for preparing organic molecules using the reactions in the syllabus'))
h('从 halogenoalkane 出发     同一个 R–X，四条路线（基础）')
tbl(['Reagents and conditions|Change|Type of reaction',
     'NaOH(aq), heat under reflux|R–X → R–OH|Nucleophilic substitution',
     'NaOH in ethanol, heat|Remove H and X → C=C|Elimination',
     'KCN in ethanol, heat under reflux|R–X → R–C≡N|Nucleophilic substitution',
     'Excess NH₃ in ethanol, heat under pressure|R–X → R–NH₂|Nucleophilic substitution'],[2.3,1.82,1.86],10.5,3.8)
zh('Aqueous NaOH 促使 substitution，热 ethanolic NaOH 促使 elimination。后者要从连 X 的 C 的相邻 C 上取 H。若有两种不等价的相邻 C，分别画出，再查 cis–trans isomerism。CN⁻ 换入多一个 C，NH₃ 不增碳。')
tag('Distinguish a bromoalkane from an alcohol.（引申）')
en('Warm with aqueous AgNO₃ in ethanol. Use a fresh sample for the PCl₅ test.')
point('A cream precipitate of silver bromide forms.', '990 1280 1501 1662 1961 2123 2383 S15c2','计 Br⁻ 与 Ag⁺ 所成沉淀的外观，包括无机题。')
point('Steamy fumes are produced when PCl₅ is added to the alcohol.', '1961 B341')
point('Chloride ions give a white precipitate of AgCl.', '116 665 1501 1571 1799 1879 2032 S15c2','计 AgCl 的白色沉淀，预填项不计。')
point('Iodide ions give a yellow precipitate of AgI.', '665 762 1501 2383 S15c2')
zh('Halogenoalkane 先经 hydrolysis 释放 X⁻。若用 NaOH(aq)，冷却后用稀 HNO₃ 酸化再加 AgNO₃，避免 OH⁻ 干扰。PCl₅ 检验须用干样，白雾来自 HCl。')
h('Alkene 作 intermediate     改变位置或引入两个 functional groups（基础）')
tbl(['Target from C=C|Reagent and conditions|Change',
     'Alkane|H₂, Ni or Pt, heat|Hydrogenation',
     'Alcohol|Steam, H₃PO₄ catalyst, high temperature and pressure|Hydration',
     'Halogenoalkane|HX(g), room temperature|Electrophilic addition',
     'Vicinal dihalide|Br₂ or Cl₂, in the dark|Electrophilic addition',
     'Vicinal diol|Cold, dilute, acidified KMnO₄|Oxidation'],[1.37,2.47,1.62],10.5,3.6)
zh('两步制 vicinal diol，先在暗处加 Br₂，再用热 NaOH(aq) 把两个 Br 换成 –OH。一步法见表末行。')
tag('How can propan-1-ol be converted into propan-2-ol?（引申）')
en('CH₃CH₂CH₂OH → CH₃CH=CH₂ → CH₃CH(OH)CH₃')
zh('用热 Al₂O₃，或与浓 H₂SO₄ 或浓 H₃PO₄ 一起加热，先 dehydration，再 catalytic hydration。若只做 oxidation 再做 reduction，–OH 位置不变。')
point('Propan-2-ol is the major product because it forms via the more stable secondary carbocation.', '1737 B312')
point('Two alkyl groups donate electron density by the positive inductive effect.', '388 1038 1276 1399 1448 1737 B312','只计两个 alkyl groups 或 secondary carbocation 的供电子效应解释，含不同 substrates。')
end()

start('21.1   Building and cleaving carbon chains','倒推目标结构     哪一步改变碳数？（引申）')
h('先分清保留碳数的 oxidation 与 reduction（基础）')
tbl(['Conversion|Reagents and conditions',
     'RCH₂OH → RCHO|Acidified K₂Cr₂O₇, warm and distil off RCHO as it forms',
     'RCH₂OH or RCHO → RCOOH|Excess acidified K₂Cr₂O₇, heat under reflux',
     'RCH(OH)R′ → RCOR′|Acidified K₂Cr₂O₇, heat',
     'RCHO → RCH₂OH, RCOR′ → RCH(OH)R′|NaBH₄ in aqueous solution or ethanol',
     'RCOOH → RCH₂OH|LiAlH₄ in dry ether, then water'],[2.05,2.93],10.65,3.6)
point('Distillation removes the aldehyde before it is oxidised further to the carboxylic acid.', '119 247 S16d3')
point('Acidified potassium dichromate(VI) changes from orange to green.', '53 704 770 894 1480 1586 1616 2129 2370 S21b5')
point('With a tertiary alcohol alone, the dichromate solution remains orange.', '894 S16b3')
point('Acidified potassium manganate(VII) changes from purple to colourless.', '53 1586 1616 1819 S16d3','只指 organic compound 被氧化时的阳性现象。')
zh('KMnO₄ 也氧化 C=C。RCH₂OH → RCHO → RCOOH 每步耗 1[O]，RCH(OH)R′ → RCOR′ 也耗 1[O]。\nAldehyde 或 ketone → alcohol 耗 2[H]。Carboxylic acid → primary alcohol 耗 4[H]，另得 H₂O。')
zh('Polyol 要逐个看连 –OH 的 C。HOCH₂CH(OH)C(OH)(CH₃)CH₂OH 含两个 primary、一个 secondary 和一个 tertiary alcohol 位点。充分氧化得 HOOC–C(=O)–C(OH)(CH₃)–COOH。\n产物有两个 –COOH 和一个 ketone，tertiary alcohol 的 –OH 保留。')
h('增加一个 C     从 propan-1-ol 出发比较两条路线（引申）')
tag('A     Butanoic acid     C2 上没有 –OH（引申）')
en('CH₃CH₂CH₂OH → CH₃CH₂CH₂Cl → CH₃CH₂CH₂CN → CH₃CH₂CH₂COOH')
zh('① PCl₅，室温，substitution。② KCN in ethanol，加热，nucleophilic substitution。\n③ 稀 HCl，reflux，hydrolysis。倒推时先将 –COOH 改成 –CN，再把整个 –CN 换成 –Cl。')
tag('B     2-Hydroxybutanoic acid     C2 上有 –OH（引申）')
en('CH₃CH₂CH₂OH → CH₃CH₂CHO → CH₃CH₂CH(OH)CN → CH₃CH₂CH(OH)COOH')
zh('① 用 acidified K₂Cr₂O₇ 氧化并蒸出 propanal。② HCN、KCN catalyst，加热，nucleophilic addition。\n③ 稀 HCl，reflux，hydrolysis。Carbonyl O 变为 –OH 的 O，nitrile carbon 成为 carboxyl carbon。')
en('RCN + 2H₂O + HCl → RCOOH + NH₄Cl','RCN + NaOH + H₂O → RCOONa + NH₃')
zh('Alkaline hydrolysis 后加稀酸才得 RCOOH。–CN 变 –COOH 不增碳。\n若两个 X 都换成 –CN，或两个 C=O 各加一分子 HCN，则多两个 C。')
h('断开 C=C     Hot, concentrated, acidified KMnO₄（基础）')
en('=CH₂ → CO₂       RCH= → RCOOH       R₂C= → R₂C=O')
box('按原 C=C 两端各自的 H 数判断（引申）','有 2、1、0 个 H 依次得 CO₂、carboxylic acid、ketone。倒推时用 C=C 连回两个 carbonyl carbons，\n再按原 side chains 补 H。两分子 propanoic acid 可来自 CH₃CH₂CH=CHCH₂CH₃。\nCycloalkene 只断一处时，产物仍可是一条连续的 carbon chain。')
end()

start('21.1   Analysing a route and its by-products','分析 synthetic route     除 major product 外还生成什么？（引申）')
syl(('3','analyse a given synthetic route in terms of type of reaction and reagents used for each step of it, and possible by-products'))
h('制备 ester     先断 ester linkage，再分别准备两端（引申）')
tag('Prepare propyl propanoate using propanal as the only organic starting material.（引申）')
b=y+46
text_at(145,b+4,'CH₃CH₂CHO',12.4,nav,'z')
for j,proc,reag,prod in [(-1,'Oxidation','K₂Cr₂O₇ / H⁺, reflux','CH₃CH₂COOH'),(1,'Reduction','NaBH₄(aq)','CH₃CH₂CH₂OH')]:
    a=b+j*24
    ln(193,b,216,a,nav);arr(216,a,359,a,nav)
    text_at(286,a-6,reag,10.7,nav)
    text_at(286,a+13,proc,10,gray)
    text_at(430,a+4,prod,12.4,teal,'z')
adv(95);gap(4)
en('CH₃CH₂COOH + HOCH₂CH₂CH₃ ⇌ CH₃CH₂COOCH₂CH₂CH₃ + H₂O')
zh('将 propanal 分两份处理。最后用浓 H₂SO₄ 作 catalyst，heat under reflux。\n反应类型为 esterification 或 condensation，每形成一个 ester linkage 净失一分子 H₂O。\n从 ester 倒推时，carbonyl carbon 补 –OH，C–O 的 O 补 H。')
zh('逆反应为 hydrolysis。与稀酸一起 reflux 得 carboxylic acid 和 alcohol，热 NaOH(aq) 给 carboxylate salt 和 alcohol。若原料还带游离的 –COOH，每个另耗一份 NaOH。')
zh('两步按 1 ∶ 1 连续转化时，逐步乘收率，如 80% × 75% = 60%。上图分两路，先分别算出 carboxylic acid 和 alcohol，再按较小的物质的量确定 ester 的 theoretical yield。')
h('By-products     先配平方程，再查 competing reactions（基础）')
tbl(['Intended conversion|Other product(s) in the equation',
     'RH + Cl₂ → RCl     UV light|HCl     Free-radical substitution',
     'ROH + HBr → RBr|H₂O     Substitution',
     'ROH + PCl₅ → RCl|POCl₃ + HCl     Substitution',
     'ROH + SOCl₂ → RCl|SO₂ + HCl     Substitution',
     'RBr + 2NH₃ → RNH₂|NH₄Br     Nucleophilic substitution',
     'RCH₂CH₂Br + NaOH → RCH=CH₂|NaBr + H₂O     Elimination'],[2.26,2.63],10.6,3.8)
tag('Why is chlorination of an alkane a poor way to make a single chloroalkane?（引申）')
point('Further substitution can occur.', '777 B309')
point('A mixture of substitution products is formed.', 'B309')
zh('Propane 在 UV 下与 Cl₂ 生成 1-chloropropane 或 2-chloropropane，二者可继续 substitution。\n若问 organic by-product，须画另一种 organic compound。Butan-2-ol 经 dehydration 可得\nbut-1-ene、cis-but-2-ene 和 trans-but-2-ene。')
tag('In one step, CH₂=CHCOCH₃ becomes CH₃CH₂CH(OH)CH₃. What is the role of the reagent?（引申）')
point('The reagent acts as a reducing agent for both the C=O and C=C bonds.', '1933','限题给产物表明 ketone 的 C=O 和 C=C 均已被还原的情境。')
zh('只在产物显示两处都被还原时用这句话。若只将 ketone 还原为 alcohol 并保留 C=C 和 ester group，选 NaBH₄。若含 C=C 的 alcohol 遇过量 HBr，C=C 可发生 addition，–OH 可被 Br 替换。')
end()
