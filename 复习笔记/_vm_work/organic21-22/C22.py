start('22.1   Infrared spectroscopy','22.1   Infrared spectroscopy     从吸收峰判断 functional groups（基础）')
syl(('1','analyse an infrared spectrum of a simple molecule to identify functional groups (see the Data section for the functional groups required)'))
point('Different bonds absorb infrared radiation at characteristic wavenumbers.', 'S22a3 B360')
zh('横轴为 wavenumber，常从左到右递减。纵轴若为 transmittance，向下的谷表示吸收，谷底越低吸收越强。若纵轴为 absorbance，则看向上的峰。')
h('Data     2025–2027 考纲第 90 页（基础）')
tbl(['Bond|Functional group(s)|Wavenumber / cm⁻¹',
     'C–O|Hydroxy, ester|1040–1300',
     'C=C|Aromatic compound, alkene|1500–1680',
     'C=O|Amide|1640–1690',
     'C=O|Carbonyl (aldehyde or ketone), carboxyl|1670–1740',
     'C=O|Ester|1710–1750',
     'C≡N|Nitrile|2200–2250',
     'C–H|Alkane|2850–2950',
     'N–H|Amine, amide|3300–3500',
     'O–H|Carboxyl|2500–3000',
     'O–H|Hydroxy|3200–3600'],[.85,3.5,1.62],10.5,2.35)
zh('有题表时按题表。旧卷上限有时为 3650。\n表中的 aromatic compound 和 amide 供读谱对照，不需要另背它们的合成反应。')
point('The O–H absorption is broad because of hydrogen bonding.', 'B361 S22a3')
point('The C=O absorption is strong and sharp.', 'S22a3 B361')
tag('Which bonds cause absorptions A, B, C and D in CH₂=C(CH₃)COOCH₃?（引申）')
fig('abcd',151)
caption('A   C–H     /     B   C=O     /     C   C=C     /     D   C–O')
zh('B 对应 ester 的 C=O，C 对应 alkene 的 C=C。横轴从大到小，约 1730 的 B 在约 1640 的 C 左侧。D 是另一条键，写成 C=O 就把同一条键认了两次。')
end()

start('22.1   Interpreting and comparing spectra','读未知谱与比较两张谱     哪条证据能排除另一种结构？（引申）')
tag('How do the absorptions distinguish a hydroxynitrile from a hydroxy acid?（引申）')
fig('hn',144)
point('The absorption at 2200–2250 cm⁻¹ is due to a C≡N bond.', '773 1145 1228 1316 1666 2055 S22a4','包括按题图读取 2250 的小问。只认已标字母或只填 functional group 的题没有计入。')
point('There is no absorption due to C=O, so the compound is not the carboxylic acid.', '1145','本句按 hydroxynitrile 与 hydroxy acid 二选一的题意作答。')
zh('约 3400 的宽谷说明有 O–H。两个候选物都有 alcohol 的 –OH。Hydroxynitrile 有 C≡N，没有 carboxylic acid 的 C=O 以及 2500–3000 的 O–H 宽峰。在图上标峰时，箭头要指向相应的谷。')
tag('Three molecules have alkyl groups. Why is the 2850–2950 cm⁻¹ region unhelpful?（引申）')
point('All three compounds contain C–H bonds.', '2054','共同吸收不能用来区分候选物。')
h('先看组合，再下结论（引申）')
tbl(['Evidence|Interpretation|再核对',
     'C=O + very broad O–H|Carboxylic acid|其 O–H 可跨过 C–H 区',
     'C=O + C–O, no O–H|Ester, if the formula fits|排除另有 –OH 的结构',
     'C=O, no O–H, one O atom|Aldehyde or ketone|再做 Tollens’ 或 Fehling’s test',
     'Broad O–H + C–O, no C=O|Alcohol|不能据此区分 primary、secondary 和 tertiary alcohols'],[2.06,1.84,1.89],10.35,3)
point('Absorptions at 1040–1300 cm⁻¹ and 1710–1750 cm⁻¹ are due to C–O and C=O in an ester.', '1381 1900','两个吸收必须同时与键配对。另一卷直接取 1100 和 1720。')
zh('约 1720 的强谷落在多个 C=O 区间。Alcohol 的 –OH 和 ketone 的 C=O 同时存在，不代表有 carboxyl group。先核对宽峰位置、molecular formula 和候选结构。N–H 与 alcohol 的 O–H 也有重叠。')
h('Compare spectra     用反应前后有无变化的键作答（引申）')
tag('A ketone is reduced to an alcohol. Compare the region above 1500 cm⁻¹.（引申）')
point('The ketone shows a C=O absorption at 1670–1740 cm⁻¹ which is absent in the alcohol.', '212 1938','对照 C=O 被还原的变化。较早的试题表取 1680–1730。')
point('The alcohol shows an O–H absorption at 3200–3600 cm⁻¹ which is absent in the ketone.', '212 1938','旧卷按题给 3200–3650。')
zh('若限定 above 1500，不能用 1040–1300 的 C–O 作答。比较两张谱要写清哪一张有、哪一张无，并写出相应的 bond 和 wavenumber。')
point('On esterification, the C=O absorption changes from 1670–1740 to 1710–1750 cm⁻¹.', '1747 1856','两类 C=O 的范围重叠。只有图中确有变化或题表可区分时才据此比较。')
end()

start('22.2   Mass spectra and relative atomic mass','22.2   Mass spectrometry     峰的位置和高度各表示什么？（基础）')
syl(('1','analyse mass spectra in terms of m/e values and isotopic abundances (knowledge of the working of the mass spectrometer is not required)'),
    ('2','calculate the relative atomic mass of an element given the relative abundances of its isotopes, or its mass spectrum'))
point('The horizontal axis shows the mass-to-charge ratio, m/e. Peak heights show relative abundances.', 'B42 S22c2')
point('The base peak is the peak of the most abundant ion.', 'S22c2')
zh('Base peak 常定为 100，其他峰按比例缩放，合计不一定是 100。单正离子直接读质量，二价正离子的 m/e 是质量的一半。看峰位确定离子，看峰高比较相对多少。')
tag('Why are there four peaks for a sample of copper with two isotopes?（引申）')
fig('cu',125)
caption('m/e     31.5 → ⁶³Cu²⁺       32.5 → ⁶⁵Cu²⁺       63 → ⁶³Cu⁺       65 → ⁶⁵Cu⁺')
point('Isotopes are atoms of the same element with the same number of protons but different numbers of neutrons.', '2 716 1165 2141 2338 S22c2')
zh('四峰来自两种同位素各带两种电荷。若题目给出全部离子的百分比并要求合并，同一同位素的两种离子相加，⁶³Cu 为 23 + 46，⁶⁵Cu 为 10 + 21。不可把 31.5 当同位素的质量。')
h('Relative atomic mass     加权时分母用哪一组峰？（基础）')
point('Relative atomic mass is the weighted mean mass of the atoms of an element relative to one twelfth of the mass of a carbon-12 atom.', '2 58 1049 1562 1751 2183 B39 B40','以 unified atomic mass unit 为标准的等价作答计入。单独只给基准的填空不计为整句。')
point('The relative isotopic masses and the relative abundances of the isotopes are needed.', '2339 B42','仅问另一项数据的题可另见 s20_21/Q1(a)(ii) 和 w25_21/Q1(a)(iii)。')
en('Aᵣ = Σ(isotopic mass × abundance) / Σ(abundance)')
zh('给精确同位素质量时用给定值。若只有质量数，用题设的整数。Aᵣ 没有单位，必在最轻和最重的同位素质量之间。最后才按要求取有效数字或小数位。')
tag('An alloy contains 56.36% ⁶³Cu, 25.14% ⁶⁵Cu and 18.50% Au by number of atoms.（引申）')
en('Aᵣ(Cu) = (63 × 56.36 + 65 × 25.14) / (56.36 + 25.14) = 63.62')
box('反求丰度（引申）','若只有 ⁶³Cu 和 ⁶⁵Cu，且 Aᵣ = 63.55，设 ⁶³Cu 的分数为 x。63x + 65(1 − x) = 63.55，得 x = 0.725。两种丰度分别为 72.5% 和 27.5%。')
end()

start('22.2   Molecular ions and fragments','Molecular ions and fragments     先找完整分子，再解释较轻的峰（基础）')
syl(('3','deduce the molecular mass of an organic molecule from the molecular ion peak in a mass spectrum'),
    ('4','suggest the identity of molecules formed by simple fragmentation in a given mass spectrum'))
point('A molecular ion is formed when a complete molecule loses one electron.', 'B43 S22d1')
point('Relative molecular mass is the weighted mean mass of a molecule relative to one twelfth of the mass of a carbon-12 atom.', '393 756 1240 B40')
point('The molecular ion peak gives the relative molecular mass of the compound.', 'B43 S22d2','限通常的单正电荷。含 halogen 时须先分清 isotope peaks。')
zh('先找完整分子的峰组。最高峰可能来自 fragment ion，最右峰可能是 isotope peak。一个 Br 使 120 和 122 两峰等高，两者分别是特定同位素组合的分子质量，平均 Mᵣ 约为 121。')
tag('What is the difference between the base peak and the molecular ion peak of ethanol?（引申）')
fig('ethanol',133)
zh('Ethanol（CH₃CH₂OH）的 M⁺ 在 46，base peak 在 31，对应 CH₂OH⁺。右侧较小的 47 是 [M+1]⁺。Structural isomers 的 molecular formula 相同，M⁺ 的质量也相同，但 fragmentation patterns 可不同。')
h('Fragmentation     m/e 相同，离子未必相同（基础）')
point('A molecular ion can break up to form a positive ion and a radical.', 'B43 B44 S22c1')
en('[CH₃CH₂OH]⁺• → CH₂OH⁺ + CH₃•     (46 = 31 + 15)')
zh('写 fragment ion 不能漏正号。中性部分不出峰。Propanol 从 60 到 42，差 18，符合失去 H₂O。')
tbl(['m/e|Possible positive ions|结构检查',
     '15, 27, 29|CH₃⁺, C₂H₃⁺, C₂H₅⁺|29 也可能是 CHO⁺',
     '31, 41|CH₂OH⁺, C₃H₅⁺|核对 O 的位置或 degree of unsaturation',
     '43|C₃H₇⁺ or CH₃CO⁺|Propyl ion 和 acetyl ion 同质量',
     '45, 49|COOH⁺ or C₂H₅O⁺, CH₂³⁵Cl⁺|含 ³⁷Cl 的对应峰在 51',
     '57|C₄H₉⁺ or C₂H₅CO⁺|先看原分子是否含 O'],[.86,2.36,2.12],10.35,2.8)
zh('Ethanal 可给 CH₃CO⁺，propan-1-ol 和 propan-2-ol 可给 C₃H₇⁺，三者在 43 都可出峰。若 molecular ion peaks 在 64 和 66，fragment ions 有 29 的 C₂H₅⁺ 和 49 的 CH₂³⁵Cl⁺，可推得 CH₃CH₂Cl。')
tag('How can an empirical formula be used with the molecular ion peak?（引申）')
en('M⁺ at m/e 116     Empirical formula CHO     116 / (12 + 1 + 16) = 4     C₄H₄O₄')
zh('所有下标同乘 4。若结构为 HOOCCH=CHCOOH，断开靠近一端 –COOH 的 C–C，可分别解释 45 的 COOH⁺ 和 71 的 C₃H₃O₂⁺。两种离子来自不同分子的 fragmentation。若峰在 99，先算 116 − 99 = 17，对应失去 •OH，余下 HOOCCH=CHCO⁺。')
end()

start('22.2   Isotope peaks and carbon counting','Isotope peaks     用 [M+1]⁺ 数 C，用 [M+2]⁺ 认 halogen（基础）')
syl(('5','deduce the number of carbon atoms, n, in a compound using the [M + 1]⁺ peak and the formula below'),
    ('6','deduce the presence of bromine and chlorine atoms in a compound using the [M + 2]⁺ peak'))
point('The [M+1]⁺ peak arises mainly from molecules containing one ¹³C atom in place of a ¹²C atom.', 'S22e1 B45')
zh('¹³C 的 natural abundance 约为 1.1%。按 AS 近似，n 个 C 中任何一个换成 ¹³C 都使质量多 1。以下 I 表示对应峰的高度，不能代入横轴上的质量。')
rect(K,y,w,35,'EAF1FC')
text_at(319,y+22,'n = 100 × I([M+1]⁺) / (1.1 × I(M⁺))',14,nav,'z')
adv(35);gap(4)
en('I(M⁺) = 7.2,  I([M+1]⁺) = 0.55     n = 100 × 0.55 / (1.1 × 7.2) = 6.94 ≈ 7')
zh('反求峰高时，I([M+1]⁺) = I(M⁺) × n × 0.011。若有 6 个 C，M⁺ 高 34.7，邻峰高 2.29。若题给 [M+1]⁺ 与 M⁺ 的峰高比为 11%，直接用 11 ÷ 1.1 得 10 个 C。')
zh('若 IR 有 2200 和 1630 cm⁻¹ 两个吸收，I(M⁺) = 38，I([M+1]⁺) = 2.9。算得 6.94，即共 7 个 C。结构须同时满足 C≡N 与 C=C，nitrile carbon 也计入这 7 个 C。')
h('Cl or Br?     先看相差 2 的峰，再看相对高度（基础）')
point('Chlorine has two isotopes, ³⁵Cl and ³⁷Cl, with relative abundances of about 3 : 1.', '1559 2107 S22e3 B46')
point('The [M+2]⁺ ion contains ³⁷Cl instead of ³⁵Cl.', '1559 S22e2','限一个氯原子的情况。')
point('The relative abundances of ⁷⁹Br and ⁸¹Br are approximately equal.', '1667 S22e4 B46')
tbl(['Atoms in the ion|M : M+2 : M+4|Example     m/e',
     'One Cl / one Br|3 : 1   /   1 : 1|CH₃Cl   50, 52     CH₃Br   94, 96',
     'Two Cl|9 : 6 : 1|CH₂Cl₂   84, 86, 88',
     'Two Br|1 : 2 : 1|Br₂   158, 160, 162',
     'One Cl and one Br|3 : 4 : 1|CF₂ClBr   164, 166, 168'],[1.44,1.47,2.53],10.5,3)
zh('两个 Cl 时，轻轻、轻重、重轻、重重的相对概率为 9、3、3、1。中间两项同质量，合并成 6。ClBr 的中峰同理，³⁵Cl⁸¹Br 和 ³⁷Cl⁷⁹Br 都贡献给 M+2。')
tag('Why does chlorine gas give five peaks for singly charged ions?（引申）')
fig('cl2',110)
zh('V、W 为 ³⁵Cl⁺ 和 ³⁷Cl⁺，位置 35、37。X、Y、Z 为 Cl₂⁺ 的三种质量，位置 70、72、74。比较高度时各组内部单独取比。若有三种氧同位素，¹⁶O¹⁸O⁺ 与 ¹⁷O₂⁺ 同在 34，六种配对在整数质量下只出现五个 O₂⁺ 峰。')
end()
