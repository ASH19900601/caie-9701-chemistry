start('21.1   Identifying functional groups','21.1   Organic synthesis     多官能团分子怎样检验？（引申）')
syl(('1','for an organic molecule containing several functional groups:'),
    ('(a)','identify organic functional groups using the reactions in the syllabus'),
    ('(b)','predict properties and reactions'))
zh('另取新样品检验。问 observation 写颜色变化、沉淀或气泡，问 conclusion 再写官能团。')
h('C=C 与 –COOH     一个分子可以两项都阳性（引申）')
tag('Add bromine water, away from UV light.     C=C（基础）')
point('Bromine water changes from orange to colourless.', '209 421 549 889 965 1269 1524 1586 1961 2240 S21b7','按烯键使溴褪色的观察计，含暗处加溴的题。')
tag('Add aqueous sodium carbonate.     –COOH（基础）')
point('Effervescence is observed.', '704 1032 1195 1341 1484 1524 1586 1782 S21b2','限羧酸与碳酸盐或碳酸氢盐的观察。')
tag('Add sodium metal to a fresh, dry sample.     Alcohol or carboxylic acid（基础）')
point('Effervescence occurs when sodium is added to an alcohol.', '770 811 1450 1586 2129 S16d2','计金属钠与醇羟基反应的现象。必须另取无水样品。')
zh('CH₂=CHCOOH 使溴水褪色，与碳酸钠反应放出 CO₂。Na 不能区分醇和羧酸，每 2 mol 这类 O–H 给 1 mol H₂。')
tag('Why does ethanol have a higher boiling point than ethanal?（引申）')
point('Ethanol boils at a higher temperature due to intermolecular hydrogen bonding.', '119 B338','乙醇与乙醛的比较，联系蒸馏分离。')
zh('乙醛分子间无氢键。碳架相近时，醇羟基越多，通常沸点越高，也越易溶于水。')
h('Aldehyde or ketone?     先确认醛酮，再区分（引申）')
tag('Add 2,4-DNPH.     RCHO or RCOR′（基础）')
point('An orange precipitate forms.', '54 182 770 924 1000 1043 1195 1234 1341 1416 1450 1586 1616 1782 1872 1936 2052 2093 2129 2169 S21b7','沉淀颜色以该卷为准。试剂本身呈橙色，不能只写变橙。')
zh('酯或羧酸本身的 C=O 不给此沉淀。若题中只剩简单醛和酮两类候选物，再做下列任一项。')
tag('Warm with Tollens’ reagent.     RCHO（基础）')
point('A silver mirror forms with the aldehyde.', '53 78 811 1189 1234 1450 1616 1872 2093 S21b7')
point('There is no visible change with the ketone.', '1872 S17e3')
tag('Warm with Fehling’s solution.     RCHO（基础）')
point('A brick-red precipitate forms with the aldehyde.', '53 1616 1819 S17e2')
point('Fehling’s solution does not oxidise simple ketones.', '2053 S17e3')
tag('Warm with I₂(aq) and NaOH(aq).     CH₃COR or CH₃CH(OH)R（基础）')
point('A yellow precipitate of triiodomethane forms.', '811 1158 1192 1418 1586 1616 1782 1872 2093 2129 2395 S17a1','计黄色沉淀的观察，CHI₃ 的身份另见 SME。')
box('联合判断（引申）','R 为 H 或烃基。乙醇能氧化为乙醛，两者均阳性。酯 CH₃COOR 不据此判阳性。简单醛酮中，2,4-DNPH 阳性、银镜阴性、碘仿阳性，才选甲基酮。')
end()

start('21.1   Choosing reagents and conditions','官能团互换     看清溶剂、温度和反应位置（基础）')
syl(('2','devise multi-step synthetic routes for preparing organic molecules using the reactions in the syllabus'))
h('以卤代烷为起点     同一个 R–X，四条去路（基础）')
tbl(['Reagents and conditions|Change|Type of reaction',
     'NaOH(aq), heat under reflux|R–X → R–OH|Nucleophilic substitution',
     'NaOH in ethanol, heat|Remove H and X → C=C|Elimination',
     'KCN in ethanol, heat under reflux|R–X → R–C≡N|Nucleophilic substitution',
     'Excess NH₃ in ethanol, heat under pressure|R–X → R–NH₂|Nucleophilic substitution'],[2.3,1.82,1.86],10.5,3.8)
zh('水碱取代，醇碱消去。消去须从与 C–X 相邻的碳上拿走 H。若有两种不等价的邻碳，两边分别画，再检查顺反异构。氰根取代多一个碳，氨取代不增碳。')
tag('Distinguish a bromoalkane from an alcohol.（引申）')
en('Warm with aqueous AgNO₃ in ethanol. Use a fresh sample for the PCl₅ test.')
point('A cream precipitate of silver bromide forms.', '990 1280 1501 1662 1961 2123 2383 S15c2','计 Br⁻ 与 Ag⁺ 所成沉淀的外观，包括无机题。')
point('Steamy fumes are produced when PCl₅ is added to the alcohol.', '1961 B341')
point('Chloride ions give a white precipitate of AgCl.', '116 665 1501 1571 1799 1879 2032 S15c2','计 AgCl 的白色沉淀，预填项不计。')
point('Iodide ions give a yellow precipitate of AgI.', '665 762 1501 2383 S15c2')
zh('卤代烷先水解释出 X⁻。若先用 NaOH 水解，冷却后用稀 HNO₃ 酸化再加 AgNO₃，避免 OH⁻ 干扰。PCl₅ 要用干样，白雾来自 HCl。')
h('以烯烃为中间体     移动官能团或引入两个基团（基础）')
tbl(['Target from C=C|Reagent and conditions|Change',
     'Alkane|H₂, Ni or Pt, heat|Hydrogenation',
     'Alcohol|Steam, H₃PO₄ catalyst, high temperature and pressure|Hydration',
     'Halogenoalkane|HX(g), room temperature|Electrophilic addition',
     'Vicinal dihalide|Br₂ or Cl₂, in the dark|Electrophilic addition',
     'Vicinal diol|Cold, dilute, acidified KMnO₄|Oxidation'],[1.37,2.47,1.62],10.5,3.6)
zh('若题目指定两步制邻二醇，可先在暗处加 Br₂，再用热 NaOH(aq) 将两个 Br 各换成 OH。一步制备则用上表最后一行。')
tag('How can propan-1-ol be converted into propan-2-ol?（引申）')
en('CH₃CH₂CH₂OH → CH₃CH=CH₂ → CH₃CH(OH)CH₃')
zh('用加热的 Al₂O₃，或用浓 H₂SO₄ 或浓 H₃PO₄ 加热脱水，再催化水合。仅氧化后还原，OH 位置不变。')
point('Propan-2-ol is the major product because it forms via the more stable secondary carbocation.', '1737 B312')
point('Two alkyl groups donate electron density by the positive inductive effect.', '388 1038 1276 1399 1448 1737 B312','只计两个烷基或仲碳正离子有较强供电子作用的解释，跨底物。')
end()

start('21.1   Building and cleaving carbon chains','倒推目标结构     哪一步改变碳数？（引申）')
h('先分清保留碳数的氧化和还原（基础）')
tbl(['Conversion|Reagents and conditions',
     'RCH₂OH → RCHO|Acidified K₂Cr₂O₇, warm and distil off RCHO as it forms',
     'RCH₂OH or RCHO → RCOOH|Excess acidified K₂Cr₂O₇, heat under reflux',
     'RCH(OH)R′ → RCOR′|Acidified K₂Cr₂O₇, heat',
     'RCHO → RCH₂OH, RCOR′ → RCH(OH)R′|NaBH₄ in aqueous solution or ethanol',
     'RCOOH → RCH₂OH|LiAlH₄ in dry ether, then water'],[2.05,2.93],10.65,3.6)
point('Distillation removes the aldehyde before it is oxidised further to the carboxylic acid.', '119 247 S16d3')
point('Acidified potassium dichromate(VI) changes from orange to green.', '53 704 770 894 1480 1586 1616 2129 2370 S21b5')
point('With a tertiary alcohol alone, the dichromate solution remains orange.', '894 S16b3')
point('Acidified potassium manganate(VII) changes from purple to colourless.', '53 1586 1616 1819 S16d3','只指有机物被氧化时的阳性现象。')
zh('KMnO₄ 也能氧化烯键。伯醇到醛、醛到酸、仲醇到酮各用 1[O]。醛、酮还原成醇用 2[H]，羧酸到伯醇用 4[H]，另生成一分子水。')
zh('多元醇要逐个看连 OH 的碳。HOCH₂CH(OH)C(OH)(CH₃)CH₂OH 有两个伯、一个仲、一个叔醇羟基。充分氧化后得到 HOOC–C(=O)–C(OH)(CH₃)–COOH，计为两酸、一酮，叔醇羟基保留。')
h('增一个碳     以丙醇为起点比较两条路线（引申）')
tag('A     Butanoic acid     目标酸在 2 号碳上没有 OH（引申）')
en('CH₃CH₂CH₂OH → CH₃CH₂CH₂Cl → CH₃CH₂CH₂CN → CH₃CH₂CH₂COOH')
zh('① 室温 PCl₅，取代。② 乙醇中 KCN 加热，亲核取代。③ 稀 HCl 回流，水解。倒推时先将 –COOH 改为 –CN，再把整个 –CN 换成 –Cl。')
tag('B     2-Hydroxybutanoic acid     目标酸在 2 号碳上有 OH（引申）')
en('CH₃CH₂CH₂OH → CH₃CH₂CHO → CH₃CH₂CH(OH)CN → CH₃CH₂CH(OH)COOH')
zh('① 酸化 K₂Cr₂O₇ 氧化并蒸出丙醛。② HCN，KCN 催化，加热，亲核加成。③ 稀 HCl 回流，水解。原羰基氧变成羟基氧，新引入的腈碳成为羧基碳。')
en('RCN + 2H₂O + HCl → RCOOH + NH₄Cl','RCN + NaOH + H₂O → RCOONa + NH₃')
zh('碱解后要另加稀酸才得到羧酸。两处卤素都换成 CN，或两个羰基各加一次 HCN，会多两个碳。腈水解本身不增碳。')
h('断开 C=C     Hot, concentrated, acidified KMnO₄（基础）')
en('=CH₂ → CO₂       RCH= → RCOOH       R₂C= → R₂C=O')
box('按每个烯碳原有的 H 数判断（引申）','两 H 得 CO₂，一 H 得羧酸，无 H 得酮。逆推时把两个生成 C=O 的碳重新用双键相连，按原有支链补 H。两分子丙酸可来自 CH₃CH₂CH=CHCH₂CH₃。环烯只断一处可仍是一条链。')
end()

start('21.1   Analysing a route and its by-products','分析合成路线     主产物之外还生成什么？（引申）')
syl(('3','analyse a given synthetic route in terms of type of reaction and reagents used for each step of it, and possible by-products'))
h('制酯     先断酯键，再分别准备两端（引申）')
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
zh('分两份处理，最后用浓 H₂SO₄ 催化并加热回流，类型为 esterification 或 condensation。每形成一个酯键净脱一分子水。若从酯倒推，羰基碳补 OH，单键氧补 H。')
zh('反向水解用稀酸回流得酸和醇。热 NaOH(aq) 给羧酸盐和醇。若原料还带游离羧基，每个 –COOH 另耗一份 NaOH。')
zh('两步按 1 ∶ 1 连续转化时，逐步乘产率，如 80% × 75% = 60%。上图分两路，先各算酸和醇，按较少的物质的量确定理论酯量。')
h('副产物     先配平方程，再查竞争反应（基础）')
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
zh('丙烷光氯代可生成 1-氯丙烷或 2-氯丙烷，二者还可继续取代。若另问 organic by-product，须画另一种有机物。丁-2-醇脱水可能生成丁-1-烯、顺-丁-2-烯和反-丁-2-烯。')
tag('In one step, CH₂=CHCOCH₃ becomes CH₃CH₂CH(OH)CH₃. What is the role of the reagent?（引申）')
point('The reagent acts as a reducing agent for both the C=O and C=C bonds.', '1933','限题给产物表明酮羰基和烯键都已被还原的情境。')
zh('这句只用于产物显示两处都被还原的情形。若只把酮羰基变成醇并保留 C=C 和酯基，选 NaBH₄。若用过量 HBr 处理含 C=C 的醇，双键可加成，–OH 可被 Br 取代。')
end()
