# 主题 11　Group 17 真题与评分点核对

## 取题范围

从 [化学真题逐题索引](../../../化学真题逐题索引/README.md) 的 questions.jsonl 全部 5934 条记录中，按 topics 包含 11.1、11.2、11.3、11.4 之一提取。原始记录的标识、分值、主题、试卷、题面及评分页路径见 C11_questions.tsv。路径相对化学真题逐题索引。可用 id 到 [T11 索引](../../../化学真题逐题索引/topics/T11.md) 或离线题库回查。笔记中 Mar 即题库 F/M。

|口径|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|原始关联项|183|150|231|
|合并相同整卷，保留 id 等于 canonical_id，排除撤题|157|130|202|
|其中主标签 11.1|21|17|29|
|其中主标签 11.2|34|34|53|
|其中主标签 11.3|55|51|85|
|其中主标签 11.4|39|27|33|
|其中主标签 15.1|8|1|2|

共涉及 105 份保留卷。不同卷上的重复设问仍单独保留。所有关联题均有 P1 官方答案键或 P2 本机评分内容。正文引用的其他相邻小问用于讲解同一道题的前提与计算，不另计题数。

## 资料与评分注意事项

- 2025–2027 考纲 pp. 27–28。Coursebook Chemistry.pdf 第 12 章，印刷页 260–271。SME_Chem_Notes/11-group-17 下四份讲义。教材、SME 和试卷图版位置见 extract_c11.py。
- P1 只有选项为官方答案，正文的排除理由和中间计算为讲解。旧 Section B 组合按题头映射，A = 1、2、3，B = 1、2，C = 2、3，D = 1。新卷以当题给出的组合为准。
- P2 绿色框是合并给分点后的英文作答示范。以下 MS 文字来自题库，表格分栏、上下标及分值以链接的评分原页为准。
- s16_22/Q2(c)(iv) 的配离子方程式属旧题要求。s18_13/Q17、w20_12/Q14 的平衡只在题干提供方程式时解读。AgBr 在稀氨水中看 m20_22/Q2(c)(i)、s20_22/Q4(a)(iii)、s22_22/Q2(d)。
- 电子守恒核查见正文校正框。教材 p. 263 的 Cl₂ 还原半方程式对照 p. 268。SME The Reactions of Chlorine p. 2 热碱氧化半方程式由氧化数 0 到 +5 和总电荷 −6 校正。

## 跨考点题目

|id|topics|对应讲解|
|---|---|---|
|w15_12/Q38|11.3、15.1|11.3.2(a) C 卤代烃中的卤素检验|
|w17_12/Q25|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|m18_12/Q38|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|s18_12/Q25|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|s18_13/Q17|11.3、7.1|11.3.2(a) B 银盐溶解与平衡|
|s18_13/Q23|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|w20_11/Q23|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|s21_12/Q24|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|m23_22/Q2(d)(i)|11.3、10.1|11.3.2(b) C SrI₂ 与浓硫酸|
|m24_22/Q2(b)(i)|11.4、6.1|11.4.1 歧化|
|m24_22/Q2(b)(iii)|11.4、6.1|11.4.1 歧化|
|s24_21/Q1(b)|11.1、3.6|11.1.3 分子间力|
|s24_21/Q1(c)(i)|11.2、6.1|11.2.1 B 氧化剂与置换|
|s24_21/Q1(c)(ii)|11.2、6.1|11.2.1 B 氧化剂与置换|
|s24_21/Q1(d)(i)|11.3、7.2|11.3.2(b) A 质子转移|
|s24_21/Q1(d)(ii)|11.3、6.1|11.3.2(b) D 还原性与产率|
|w24_21/Q2(a)(iv)|11.2、3.6|11.2.3 H–X 键强|
|w24_21/Q2(c)(iv)|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|m25_12/Q32|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|
|w25_11/Q30|15.1、11.3|11.3.2(a) C 卤代烃中的卤素检验|

## Paper 2 分题核对

### 9701/21 O/N 2015 Q4(b)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/w15_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w15_21/qp08.png) ／ [评分05](../../../化学真题逐题索引/pages/w15_21/ms05.png)

**题面**　(ii) Nitric acid is added to the products of reaction of CH₃CH₂Cl with NaOH in ethanol. Silver nitrate solution is then added to this mixture. State what you would observe. … [1]

**MS**

~~~text
(ii) White ppt/solid/suspension [1] [1]
~~~

### 9701/21 O/N 2015 Q4(b)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/w15_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w15_21/qp08.png) ／ [评分05](../../../化学真题逐题索引/pages/w15_21/ms05.png)

**题面**　(iii) Write an ionic equation, including state symbols, for the reaction responsible for the observation in (ii). … [1]

**MS**

~~~text
(iii) Ag⁺(aq) + Cl⁻(aq) → AgCl (s) [1] [1]
~~~

### 9701/22 M/J 2016 Q2(c)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s16_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s16_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s16_22/qp05.png) ／ [评分03](../../../化学真题逐题索引/pages/s16_22/ms03.png)

**题面**　(i) Identify the halogens P₂ and Q₂. P₂ = … Q₂ = … [1]

**MS**

~~~text
(c) (i) P = iodine/I2 /I; Q = chlorine/Cl2/Cl [1] [1]
~~~

### 9701/22 M/J 2016 Q2(c)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s16_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s16_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s16_22/qp05.png) ／ [评分03](../../../化学真题逐题索引/pages/s16_22/ms03.png)

**题面**　(ii) HP readily decomposes into its elements when heated but HQ is stable to heat. Explain this with reference to bond energies. … [2]

**MS**

~~~text
(ii) weaker H–P than H–Q bond ORA/easier /less energy to break H–P than H–Q ORA [1]
due to greater distance/shielding of nucleus from bond pair ORA [1] [2]
~~~

### 9701/22 M/J 2016 Q2(c)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/s16_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s16_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s16_22/qp05.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_22/ms04.png)

**题面**　(iii) Write an equation for the thermal decomposition of HP. … [1]

**MS**

~~~text
(iii) 2HP (or 2HI) → (or ⇌) H2 + P2 (or I2) [1] [1]
~~~

### 9701/22 M/J 2016 Q2(c)(iv)　[2]

[整卷](../../../化学真题逐题索引/papers/s16_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s16_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s16_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/s16_22/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_22/ms04.png)

**题面**　(iv) Write ionic equations, including state symbols, for 1. the formation of the white precipitate on addition of aqueous silver ions to aqueous HQ, 2. the subsequent dissolving of this precipitate in dilute aqueous ammonia. [2]

**MS**

~~~text
(iv) Ag⁺(aq) + Q⁻(aq) (or Cl ⁻) →AgQ(s) (or AgCl(s)) [1]
AgQ(s)/AgCl(s) + 2NH3(aq) → Ag(NH3)2⁺(aq) + Q⁻(aq)/Cl ⁻(aq) [1] [2]
~~~

### 9701/22 F/M 2017 Q2(a)(iii)　[3]

[整卷](../../../化学真题逐题索引/papers/m17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m17_22/qp06.png) ／ [评分03](../../../化学真题逐题索引/pages/m17_22/ms03.png)

**题面**　(iii) Describe and explain the relative thermal stabilities of the hydrogen halides. … [3]

**MS**

~~~text
2(a)(iii) thermal stability of the hydrogen halides decreases down group (17) 1
larger (halogen) atoms/atomic radius (down group) / increased shielding 1
bond energies decrease/less energy required to break H–X 1
~~~

### 9701/22 F/M 2017 Q2(b)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/m17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m17_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/m17_22/qp07.png) ／ [评分03](../../../化学真题逐题索引/pages/m17_22/ms03.png)

**题面**　(ii) Explain why the reaction of concentrated sulfuric acid and sodium iodide is not suitable for the preparation of hydrogen iodide. … [2]

**MS**

~~~text
2(b)(ii) H2SO4 is (too strong) an oxidising agent 1
I2 would be formed instead 1
~~~

### 9701/21 M/J 2017 Q3(a)(iv)　[1]

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(iv) the most volatile element in a group that contains elements in all three states of matter at room temperature and pressure, … [1]

**MS**

~~~text
3(a)(iv) B 〔1〕
~~~

### 9701/22 M/J 2017 Q3(b)(iv)　[3]

[整卷](../../../化学真题逐题索引/papers/s17_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s17_22/qp05.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_22/ms05.png)

**题面**　(iv) At 700 K HBr is approximately 10% decomposed but hydrogen iodide, HI, is approximately 20% decomposed. Explain this difference with reference to bond strengths and the factors that affect them. … [3]

**MS**

~~~text
3(b)(iv) H-I bond strength less than H-Br OR 〔1〕
less energy needed to break H-I ora
I (atom) is big(ger) (than Br) OR 〔1〕
I (atom) has more shielding (than Br) ora
Br (atom) has greater (%) orbital/outer shell overlap 〔1〕
OR
attraction (of nucleus in iodine) for shared (pair of) electrons is weak(er)
OR
attraction (of nucleus in iodine) for bonding pair (or electrons) is weak(er) ora
~~~

### 9701/23 M/J 2017 Q2(a)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [评分04](../../../化学真题逐题索引/pages/s17_23/ms04.png)

**题面**　(a) (i) Give the colours and states of chlorine, bromine and iodine at room temperature and pressure. halogen colour state chlorine bromine iodine [2]

**MS**

~~~text
2(a)(i) halogen colour state 〔2〕
chlorine yellow/green gas
bromine red/brown/orange liquid
iodine grey/black solid
~~~

### 9701/23 M/J 2017 Q2(a)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [评分04](../../../化学真题逐题索引/pages/s17_23/ms04.png)

**题面**　(ii) The halogens become less volatile down the group. Explain this trend in volatility. … [2]

**MS**

~~~text
2(a)(ii) increasing number of electrons 〔1〕
(gives) increasing strength of van der Waals’/id-id forces/London/dispersion forces 〔1〕
~~~

### 9701/23 M/J 2017 Q2(b)　[3]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [评分04](../../../化学真题逐题索引/pages/s17_23/ms04.png)

**题面**　(b) The halogens are oxidising agents. State and explain the trend in oxidising power of the halogens. … [3]

**MS**

~~~text
2(b) oxidising power decreases down the group. ora 〔1〕
ability to accept electrons decreases (down the group) ora 〔1〕
because (outer shell experiences) more shielding 〔1〕
OR
increased distance from nucleus (to outer shell) (outweighs the increasing nuclear charge down the group) ora
~~~

### 9701/23 M/J 2017 Q2(c)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [评分04](../../../化学真题逐题索引/pages/s17_23/ms04.png)

**题面**　(i) State any observations that would be made on addition of concentrated sulfuric acid to ● solid sodium chloride, … ● solid sodium iodide. … [2]

**MS**

~~~text
2(c)(i) solid sodium chloride: steamy/misty/white fumes 〔1〕
solid sodium iodide: purple fumes
〔1〕
~~~

### 9701/23 M/J 2017 Q2(c)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s17_23/qp05.png) ／ [评分04](../../../化学真题逐题索引/pages/s17_23/ms04.png)

**题面**　(ii) Give reasons for the difference in the observations in (i). … [2]

**MS**

~~~text
2(c)(ii) (conc sulfuric) not powerful enough oxidising agent (to oxidise chloride) 〔1〕
OR
chloride not powerful enough reducing agent (to reduce sulfuric acid)
iodide reduces sulfuric acid 〔1〕
OR
iodide/I⁻ is oxidised
OR
sulfuric acid oxidises iodide
~~~

### 9701/23 M/J 2017 Q2(c)(iii)　[2]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s17_23/qp05.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_23/ms05.png)

**题面**　(iii) The addition of concentrated sulfuric acid to solid sodium bromide, NaBr, produces brown fumes and an acidic gas that decolourises acidified potassium manganate(VII) solution. This acidic gas is a significant contributor to acid rain. Write the equation for the reaction of concentrated sulfuric acid with sodium bromide. … [2]

**MS**

~~~text
2(c)(iii) 2NaBr+2H2SO4→Br2+SO2+Na2SO4+2H2O 〔2〕
OR
NaBr+H2SO4→ NaHSO4+HBr AND 2HBr+H2SO4→ Br2+SO2+2H2O
OR
2NaBr+H2SO4→ Na2SO4+2HBr AND 2HBr+H2SO4→ Br2+SO2+2H2O
~~~

### 9701/23 M/J 2017 Q2(d)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s17_23/qp05.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_23/ms05.png)

**题面**　(i) Excess aqueous silver nitrate is added to Z in a test-tube. A yellow precipitate forms. Explain the colour of this precipitate. … [1]

**MS**

~~~text
2(d)(i) AgI (and AgCl solid)/silver ions reacting with iodide ions 〔1〕
~~~

### 9701/23 M/J 2017 Q2(d)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s17_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s17_23/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s17_23/qp05.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_23/ms05.png)

**题面**　(ii) Aqueous ammonia is then added to the test-tube in (i). The mass of precipitate decreases. Explain this observation. … [1]

**MS**

~~~text
2(d)(ii) AgCl (precipitate) dissolves (in ammonia) owtte 〔1〕
~~~

### 9701/22 O/N 2017 Q3(b)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w17_22/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/w17_22/ms04.png)

**题面**　(b) (i) State and explain the trend in melting point down Group 17. … [2]

**MS**

~~~text
3(b)(i) (Melting point) increases/higher because (molecules have an) increasing (number of) electrons 〔1〕
increasing strength/number/amount of IMFs/Van der Waals’/id–id/London/dispersion (forces) 〔1〕
~~~

### 9701/22 F/M 2018 Q3(c)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/m18_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m18_22/qp07.png) ／ [题面08](../../../化学真题逐题索引/pages/m18_22/qp08.png) ／ [评分06](../../../化学真题逐题索引/pages/m18_22/ms06.png)

**题面**　(i) Suggest a use for calcium chlorate(I). … [1]

**MS**

~~~text
3(c)(i) bleach 〔1〕
~~~

### 9701/22 F/M 2018 Q3(c)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/m18_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m18_22/qp07.png) ／ [题面08](../../../化学真题逐题索引/pages/m18_22/qp08.png) ／ [评分06](../../../化学真题逐题索引/pages/m18_22/ms06.png)

**题面**　(ii) The chlorate(I) ion is formed when cold aqueous sodium hydroxide reacts with chlorine. Write an ionic equation for this reaction. State symbols are not required. … [1]

**MS**

~~~text
3(c)(ii) Cl2 + 2OH⁻ → Cl⁻ + ClO⁻ + H2O 〔1〕
~~~

### 9701/23 M/J 2018 Q3(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_23/ms07.png)

**题面**　(i) State the trend in the volatility of the Group 17 elements down the group. … [1]

**MS**

~~~text
3(a)(i) (volatility) decreases 〔1〕
~~~

### 9701/23 M/J 2018 Q3(a)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_23/ms07.png)

**题面**　(ii) Explain this trend. … [2]

**MS**

~~~text
3(a)(ii) increasing numbers/more of electrons (in molecules) 〔1〕
increased strength of id-id/VdW/IMFs 〔1〕
~~~

### 9701/23 M/J 2018 Q3(b)　[1]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_23/ms07.png)

**题面**　(b) Iodine, I₂, can be displaced from NaI(aq), by chlorine, Cl₂. Write an equation for this reaction. … [1]

**MS**

~~~text
3(b) Cl2 + 2NaI → 2NaCl + I2 〔1〕
~~~

### 9701/23 M/J 2018 Q3(c)(i)　[3]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_23/ms07.png)

**题面**　(i) Complete the table to give the colour and name of the precipitate formed in each reaction and the effect of the addition of an excess of aqueous ammonia to each of the precipitates formed. NaI(aq) + AgNO₃(aq) NaCl (aq) + AgNO₃(aq) colour of precipitate name of precipitate effect of addition of an excess of aqueous ammonia to the precipitate [3]

**MS**

~~~text
3(c)(i) 〔3〕
NaI(aq) + AgNO3(aq) NaCl(aq) + AgNO3(aq)
colour of ppt yellow white
name of ppt silver iodide silver chloride
effect of addition of No (visible) change dissolves/soluble
aqueous ammonia to
the precipitate
~~~

### 9701/23 M/J 2018 Q3(c)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_23/ms07.png)

**题面**　(ii) Write an ionic equation, including state symbols, to show the reaction occurring when AgNO₃(aq) is added to NaI(aq). … [1]

**MS**

~~~text
3(c)(ii) Ag⁺(aq) + I⁻(aq) → AgI(s) 〔1〕
~~~

### 9701/23 M/J 2018 Q3(d)　[3]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [题面08](../../../化学真题逐题索引/pages/s18_23/qp08.png) ／ [评分08](../../../化学真题逐题索引/pages/s18_23/ms08.png)

**题面**　(d) Solid NaI reacts with concentrated sulfuric acid to form purple fumes of I₂(g) and hydrogen sulfide gas, H₂S(g). However, when solid NaCl reacts with concentrated sulfuric acid the only gas produced is HCl (g). Explain the difference in the reactions of concentrated sulfuric acid with NaI and with NaCl. Your answer should refer to the role of the sulfuric acid in each reaction. … [3]

**MS**

~~~text
3(d) M1 sulfuric acid acts as an acid with NaCl (and NaBr) 〔1〕
OR
NaCl + H2SO4 → NaHSO4 + HCl
OR
2NaCl + H2SO4 → Na2SO4 + 2HCl
sulfuric acid acts as an oxidising agent with NaI/I 〔1〕
OR
NaI is a reducing agent
I⁻ more powerful reducing agent than Cl⁻ 〔1〕
OR
sulfuric acid can oxidise I⁻ but not Cl⁻
OR
sulfuric acid is a stronger oxidising agent than iodide ions
OR
sulfuric acid is not as strong an oxidising agent than chloride ions
~~~

### 9701/23 M/J 2018 Q3(e)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [题面08](../../../化学真题逐题索引/pages/s18_23/qp08.png) ／ [评分08](../../../化学真题逐题索引/pages/s18_23/ms08.png)

**题面**　(ii) Suggest an equation for this reaction of chlorine with water. … [1]

**MS**

~~~text
3(e)(ii) Cl2 + H2O → HCl + HClO 〔1〕
~~~

### 9701/23 M/J 2018 Q3(e)(iii)　[2]

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面07](../../../化学真题逐题索引/pages/s18_23/qp07.png) ／ [题面08](../../../化学真题逐题索引/pages/s18_23/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/s18_23/qp09.png) ／ [评分08](../../../化学真题逐题索引/pages/s18_23/ms08.png)

**题面**　(iii) Write an equation for the reaction of chlorine with hot aqueous sodium hydroxide. Use oxidation numbers to explain why this is a redox reaction. equation … … [2] Question 4 starts on the next page.

**MS**

~~~text
3(e)(iii) 3Cl2 + 6NaOH → 5NaCl + NaClO3 + 3H2O 〔1〕
0 to –1 (+)5 AND chlorine has been oxidised and reduced. 〔1〕
~~~

### 9701/22 F/M 2019 Q2(b)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/m19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/m19_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m19_22/ms06.png)

**题面**　(ii) When Cl₂ is passed over hot iron, FeCl₃ is formed. However, when I₂(g) is passed over hot iron, the following reaction occurs. Fe(s) + I₂(g) → FeI₂(s) State what you would observe during the reaction between Fe and I₂. Explain why FeI₂(s) is formed rather than FeI₃(s). observation … explanation … [2]

**MS**

~~~text
2(b)(ii) M1 purple gas / vapour disappears 〔2〕
M2 iodine is not a strong enough oxidising agent ORA
~~~

### 9701/22 F/M 2019 Q2(b)(iii)　[2]

[整卷](../../../化学真题逐题索引/papers/m19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/m19_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m19_22/ms06.png)

**题面**　(iii) FeI₂ is soluble in water. A student carries out a chemical test to confirm that a solution of FeI₂ contains aqueous iodide ions, I⁻(aq). The student adds a single reagent and a precipitate forms. Identify the reagent the student uses. State the colour of the precipitate that forms. reagent … colour of precipitate … [2]

**MS**

~~~text
2(b)(iii) M1 silver nitrate / AgNO3 〔2〕
M2 yellow
~~~

### 9701/22 F/M 2019 Q2(b)(iv)　[1]

[整卷](../../../化学真题逐题索引/papers/m19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/m19_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m19_22/ms06.png)

**题面**　(iv) Compounds containing I⁻ are often contaminated by bromide ions, Br ⁻. Identify a further reagent that the student could use to show that the precipitate formed in (iii) contained iodide ions. … [1]

**MS**

~~~text
2(b)(iv) (aqueous) ammonia / NH3(aq) / ammonium hydroxide / NH4OH(aq) 〔1〕
~~~

### 9701/22 M/J 2019 Q2(a)　[3]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s19_22/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/s19_22/ms06.png)

**题面**　(a) State and explain the trend in volatility of chlorine, bromine and iodine down the group. … [3] Hydrogen gas reacts with the different halogens under different conditions.

**MS**

~~~text
2(a) trend in volatility down the group 〔1〕
decrease (in volatility)
identification of specific IMF increasing 〔1〕
increasing (strength of) induced dipole (id) (interactions between molecules)
explanation in terms of electrons 〔1〕
increasing number of electrons
~~~

### 9701/22 M/J 2019 Q2(b)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s19_22/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/s19_22/ms06.png)

**题面**　(b) (i) State the conditions required for chlorine to react with hydrogen at room temperature. … [1]

**MS**

~~~text
2(b)(i) Conditions for reaction with Cl2 at room temperature 〔1〕
ultra-violet / uv
~~~

### 9701/22 M/J 2019 Q2(b)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s19_22/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/s19_22/ms07.png)

**题面**　(ii) On heating, iodine reacts with hydrogen in a reversible reaction. Give the equation for this reaction. Include state symbols. … [2]

**MS**

~~~text
2(b)(ii) I2 (g / s) + H2 (g) ⇌ 2HI(g) 〔1〕
M1 correctly balanced equation
M2 correct state symbols AND use of equilibrium sign 〔1〕
~~~

### 9701/22 M/J 2019 Q3(b)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/s19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/s19_22/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/s19_22/ms08.png)

**题面**　(i) Identify the oxidation number of chlorine in each of the chlorine‑containing species in this reaction. chlorine-containing species Cl₂ HCl HCl O oxidation number of chlorine [2]

**MS**

~~~text
3(b)(i) Chlorine containing 〔2〕
species Cl 2 HCl HOCl
Oxidation number of 0 –1 (+)1
chlorine
Award 2 marks for 3 correct oxidation numbers
Award 1 Mark for 2 correct oxidation numbers
~~~

### 9701/22 M/J 2019 Q3(b)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/s19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/s19_22/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/s19_22/ms08.png)

**题面**　(ii) Name the type of reaction occurring. … [1]

**MS**

~~~text
3(b)(ii) disproportionation 〔1〕
~~~

### 9701/22 M/J 2019 Q3(b)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/s19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/s19_22/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/s19_22/ms08.png)

**题面**　(iii) Explain why chlorine is used in the purification of water. … [1]

**MS**

~~~text
3(b)(iii) kills micro-organisms 〔1〕
~~~

### 9701/22 M/J 2019 Q3(c)　[2]

[整卷](../../../化学真题逐题索引/papers/s19_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/s19_22/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/s19_22/qp06.png) ／ [评分09](../../../化学真题逐题索引/pages/s19_22/ms09.png)

**题面**　(c) A mixture of HCl and HCl O is added to cold dilute NaOH. One of the products behaves as a bleach. Suggest the equation for the reaction occurring. … [2]

**MS**

~~~text
3(c) 2NaOH + HCl + HClO → NaCl + NaClO + 2H2O 〔2〕
M1 Identifies the product NaClO
M2 Correctly balances the equation
OR
The overall equation may be seen as:
NaOH + HCl → NaCl + H2O AND NaOH + HClO → NaClO + H2O
~~~

### 9701/23 M/J 2019 Q2(c)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/s19_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s19_23/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s19_23/qp05.png) ／ [评分05](../../../化学真题逐题索引/pages/s19_23/ms05.png)

**题面**　(i) Write an equation for this reaction. You may wish to use oxidation numbers to help you. … [2]

**MS**

~~~text
2(c)(i) 2H2SO4 + 14HI → 7I2 + 8H2O + H2S + S 〔2〕
M1 correct species
M2 correctly balanced equation
~~~

### 9701/21 O/N 2019 Q1(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/w19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/w19_21/ms04.png)

**题面**　(ii) State what you would observe during this reaction. … [1]

**MS**

~~~text
1(a)(ii) effervescence / fizzing / bubbling 〔1〕
OR
green gas formed
OR
solid dissolves / disappears / soluble
~~~

### 9701/21 O/N 2019 Q1(b)　[3]

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/w19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/w19_21/ms04.png)

**题面**　(b) The halogens chlorine, bromine and iodine are all volatile elements. State and explain the trend in volatility down Group 17. … [3]

**MS**

~~~text
1(b) M1: decreases (down the group) 〔3〕
M2: increasing induced dipoles
M3: greater number of electrons
~~~

### 9701/21 O/N 2019 Q1(c)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/w19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/w19_21/ms04.png)

**题面**　(i) Write an equation for the reaction of chlorine with cold aqueous sodium hydroxide, NaOH. Explain why it is a disproportionation reaction. equation … explanation … [2]

**MS**

~~~text
1(c)(i) M1: Cl 2 + 2NaOH → NaCl + NaClO + H2O 〔2〕
M2: chlorine is oxidised and reduced
~~~

### 9701/21 O/N 2019 Q1(c)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/w19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/w19_21/ms04.png)

**题面**　(ii) One of the products of the reaction of chlorine with hot aqueous sodium hydroxide differs from those in (c)(i). Identify the compound that is formed in this reaction that is different from that formed in the reaction in (c)(i). … [1]

**MS**

~~~text
1(c)(ii) NaClO3 / sodium chlorate(V) 〔1〕
~~~

### 9701/21 O/N 2019 Q1(d)　[2]

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面03](../../../化学真题逐题索引/pages/w19_21/qp03.png) ／ [评分04](../../../化学真题逐题索引/pages/w19_21/ms04.png)

**题面**　(d) State and explain the use of chlorine in water purification. … [2]

**MS**

~~~text
1(d) M1: chloric(I) acid / hypochlorous acid / HClO 〔2〕
M2: kills bacteria / micro-organisms / microbes
~~~

### 9701/22 O/N 2019 Q3(c)(iii)　[2]

[整卷](../../../化学真题逐题索引/papers/w19_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w19_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w19_22/qp09.png) ／ [评分08](../../../化学真题逐题索引/pages/w19_22/ms08.png)

**题面**　(iii) Halogenoalkanes can also be prepared by reacting alcohols with hydrogen halides, such as HCl and HI. ● HCl is prepared using NaCl and concentrated H₂SO₄. ● HI is prepared by reacting NaI with concentrated H₃PO₄. Suggest why HI is not prepared by the reaction of NaI with concentrated H₂SO₄. … [2]

**MS**

~~~text
3(c)(iii) EITHER 〔2〕
M1: HI / I⁻ is a strong(er) reducing agent (than HCl / Cl⁻)
M2: HI / I⁻ is oxidised (to iodine but the chloride is not)
OR
M1: H2SO4 is a (strong enough) oxidising agent (to react with HI / I⁻ here)
M2: HI / I⁻ forms iodine
OR
M1: phosphoric acid is a weak / not an oxidising agent
M2: (so) does not react with iodide (where M2 is dependent on M1 here)
~~~

### 9701/22 F/M 2020 Q2(a)　[1]

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m20_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m20_22/ms06.png)

**题面**　(a) Describe the trend in the colour of the Group 17 elements down the group. … [1]

**MS**

~~~text
2(a) darker / stronger / deeper down the group 〔1〕
~~~

### 9701/22 F/M 2020 Q2(b)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m20_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m20_22/ms06.png)

**题面**　(i) Describe the relative reactivity of the elements in Group 17 as oxidising agents. … [1]

**MS**

~~~text
2(b)(i) weaker oxidising agents / (relative reactivity as oxidising agents) decreases down the group 〔1〕
~~~

### 9701/22 F/M 2020 Q2(c)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m20_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m20_22/ms06.png)

**题面**　(i) Describe what is seen when dilute AgNO₃(aq) is added to NaBr(aq) followed by aqueous ammonia. … [2]

**MS**

~~~text
2(c)(i) M1 cream ppt / solid 〔2〕
M2 (ppt / solid) partially dissolves in (aqueous) ammonia
~~~

### 9701/22 F/M 2020 Q2(c)(ii)　[3]

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m20_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/m20_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m20_22/ms07.png)

**题面**　(ii) NaCl reacts with concentrated H₂SO₄ to form HCl and NaHSO₄. Explain the difference between the reactions of concentrated H₂SO₄ with NaCl and with NaI. Your answer should refer to the role of the sulfuric acid in each reaction. … [3]

**MS**

~~~text
2(c)(ii) M1 Acid behaviour of H2SO4 〔3〕
H2SO4 acts as an acid with Cl⁻
OR acid / base reaction with Cl⁻
M2 Oxidising behaviour of H2SO4
H2SO4 acts as an oxidising agent with I⁻
OR H2SO4 does not oxidise Cl⁻
M3
Products formed
(for iodide reaction) I2 / S / SO2 / H2S is formed
OR (for chloride reaction) (only) HCl is formed
OR
Comparison of oxidising strength
H2SO4 not strong enough to / cannot oxidise Cl⁻ (to Cl2)
OR I⁻ more powerful reducing agent than Cl⁻
~~~

### 9701/22 F/M 2020 Q2(d)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m20_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/m20_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m20_22/ms07.png)

**题面**　(ii) Describe and explain the trend in the thermal stabilities of the hydrogen halides, HCl, HBr and HI. … [2]

**MS**

~~~text
2(d)(ii) M1 less stable (down the group) / decreases 〔2〕
M2 lower H–Hal bond enthalpy / energy
~~~

### 9701/22 M/J 2020 Q4(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s20_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/s20_22/qp08.png) ／ [评分09](../../../化学真题逐题索引/pages/s20_22/ms09.png)

**题面**　(i) Suggest the identity of X. … [1]

**MS**

~~~text
4(a)(i) Bromine / Br 〔1〕
~~~

### 9701/22 M/J 2020 Q4(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s20_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/s20_22/qp08.png) ／ [评分09](../../../化学真题逐题索引/pages/s20_22/ms09.png)

**题面**　(ii) Write an ionic equation to describe the formation of the cream precipitate. Include state symbols. … [1]

**MS**

~~~text
4(a)(ii) Ag⁺(aq) + X⁻(aq) → AgX(s) OR Ag⁺(aq) + Br⁻(aq) → AgBr(s) 〔1〕
~~~

### 9701/22 M/J 2020 Q4(a)(iii)　[2]

[整卷](../../../化学真题逐题索引/papers/s20_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/s20_22/qp08.png) ／ [评分09](../../../化学真题逐题索引/pages/s20_22/ms09.png)

**题面**　(iii) Describe a further test which would confirm the identity of X. test … expected result … [2]

**MS**

~~~text
4(a)(iii) M1 reagent 〔2〕
Add (aqueous) ammonia
M2 expected result
EITHER (Dilute ammonia) – partial amount precipitate dissolves OR not much precipitate dissolves
OR add concentrated ammonia – precipitate dissolves
~~~

### 9701/21 O/N 2020 Q4(a)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/w20_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w20_21/qp12.png) ／ [评分10](../../../化学真题逐题索引/pages/w20_21/ms10.png)

**题面**　(a) (i) State and explain the trend in volatility of the halogens, from chlorine to iodine. … [2]

**MS**

~~~text
4(a)(i) M1: (Volatility) decreases (down the group) 〔2〕
M2: more electrons so greater intermolecular forces / intermolecular attractions
OR
more electrons so greater VdW between molecules
~~~

### 9701/21 O/N 2020 Q4(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/w20_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w20_21/qp12.png) ／ [评分10](../../../化学真题逐题索引/pages/w20_21/ms10.png)

**题面**　(ii) Explain why HI is the least thermally stable of HCl, HBr and HI. … [1]

**MS**

~~~text
4(a)(ii) (HI has the) lowest bond enthalpy 〔1〕
~~~

### 9701/21 O/N 2020 Q4(a)(iv)　[1]

[整卷](../../../化学真题逐题索引/papers/w20_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w20_21/qp12.png) ／ [评分10](../../../化学真题逐题索引/pages/w20_21/ms10.png)

**题面**　(iv) Iodine reacts with hot concentrated aqueous sodium hydroxide in the same way as chlorine. Write an equation for the reaction of iodine and hot aqueous sodium hydroxide. … [1]

**MS**

~~~text
4(a)(iv) 3I2 + 6NaOH → 5NaI + NaIO3 + 3H2O 〔1〕
~~~

### 9701/22 F/M 2021 Q2(a)　[1]

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/m21_22/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/m21_22/ms06.png)

**题面**　(a) State how Cl₂ is used in water purification. … [1]

**MS**

~~~text
2(a) kills bacteria/microbes/micro-organisms 〔1〕
~~~

### 9701/22 F/M 2021 Q2(c)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/m21_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/m21_22/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/m21_22/ms07.png)

**题面**　(i) State and explain the relative thermal stabilities of the hydrogen halides, HX. … [2] The halide ions react easily with concentrated H₂SO₄. The main sulfur-containing product of each reaction is shown in the table. halide ion Cl ⁻ Br ⁻ I⁻ main sulfur-containing product of HSO ⁻ SO H S reaction with concentrated H₂SO₄ ⁴ ² ² oxidation number of sulfur

**MS**

~~~text
2(c)(i) M1: (thermal stability) decreases (down group) 〔2〕
M2: (H—X) bond energy / strength decreases
~~~

### 9701/22 F/M 2021 Q2(c)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/m21_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/m21_22/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/m21_22/ms07.png)

**题面**　(ii) Complete the table to show the oxidation number of sulfur in each of the sulfur-containing products. [1]

**MS**

~~~text
2(c)(ii) (+)6, (+)4, –2 〔1〕
~~~

### 9701/22 F/M 2021 Q2(c)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/m21_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/m21_22/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/m21_22/ms07.png)

**题面**　(iii) Explain why different sulfur-containing products are produced when each of these halide ions reacts with concentrated H₂SO₄. … [1]

**MS**

~~~text
2(c)(iii) halides are better / stronger / more able reducing agents / are more easily oxidised down group 〔1〕
~~~

### 9701/22 F/M 2021 Q2(d)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/m21_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/m21_22/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/m21_22/ms07.png)

**题面**　(ii) Write an equation for the reaction of Cl₂ with cold aqueous sodium hydroxide. … [1]

**MS**

~~~text
2(d)(ii) Cl2 + 2NaOH → NaCl + NaClO + H2O 〔1〕
~~~

### 9701/21 M/J 2021 Q3(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/s21_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s21_21/ms07.png)

**题面**　(a) (i) Write an equation to represent the reaction of NaCl (s) with concentrated sulfuric acid. … [1]

**MS**

~~~text
3(a)(i) NaCl + H2SO4 → NaHSO4 + HCl 〔1〕
OR
2NaCl + H2SO4 → Na2SO4 + 2HCl
~~~

### 9701/21 M/J 2021 Q3(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/s21_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s21_21/ms07.png)

**题面**　(ii) Name this type of reaction. … [1]

**MS**

~~~text
3(a)(ii) displacement / acid-base (reaction) 〔1〕
~~~

### 9701/21 M/J 2021 Q3(b)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/s21_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s21_21/ms07.png)

**题面**　(i) Identify the chemical responsible for the steamy fumes. … [1]

**MS**

~~~text
3(b)(i) hydrogen iodide / HI 〔1〕
~~~

### 9701/21 M/J 2021 Q3(b)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/s21_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s21_21/ms07.png)

**题面**　(ii) The reaction of NaI(s) with concentrated sulfuric acid continues, forming several other products, including a dark grey solid. Identify the chemical responsible for the dark grey solid and one other product of this further reaction. dark grey solid … other product … [2]

**MS**

~~~text
3(b)(ii) dark grey solid I2 / iodine 〔1〕
other product S / sulfur OR H2S / hydrogen sulfide 〔1〕
OR H2O / water / steam
~~~

### 9701/21 M/J 2021 Q3(c)　[2]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/s21_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s21_21/ms07.png)

**题面**　(c) Explain the differences in observations, at room temperature, when NaI(s) reacts with concentrated sulfuric acid compared to those for NaCl (s). … [2]

**MS**

~~~text
3(c) M1 iodide ions are strong(er) reducing agents (than chloride ions) ORA 〔1〕
M2 HI / iodide is oxidised OR HCl/ chloride is not oxidised 〔1〕
~~~

### 9701/21 M/J 2021 Q3(d)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/s21_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s21_21/ms07.png)

**题面**　(d) Complete the equation for the reaction of Br ⁻ with excess concentrated H₂SO₄ at room temperature. … Br ⁻ + … H⁺ + … H₂SO₄ → … [1]

**MS**

~~~text
3(d) 2Br⁻ + 2H⁺ + H2SO4 → Br2 + 2H2O + SO2 〔1〕
~~~

### 9701/21 M/J 2021 Q4(b)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s21_21/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/s21_21/ms08.png)

**题面**　(b) Suggest one change you would observe, ignoring temperature changes, when bromine reacts with methanoic acid. … [1]

**MS**

~~~text
4(b) (solution) turns (from brown / orange / red to) colourless / decolorises 〔1〕
OR brown / orange / red fades
~~~

### 9701/22 M/J 2021 Q1(a)　[2]

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_22/ms05.png)

**题面**　(a) State the formula and colour of the precipitate. … [2]

**MS**

~~~text
1(a) M1 cream 〔1〕
M2 AgBr 〔1〕
~~~

### 9701/22 M/J 2021 Q1(b)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_22/ms05.png)

**题面**　(b) Complete the equation to represent the reaction between MBr₂ and AgNO₃. … MBr₂ + … AgNO₃ → … [1]

**MS**

~~~text
1(b) (1)MBr2 + 2AgNO3 → 2AgBr + M(NO3)2 〔1〕
~~~

### 9701/22 M/J 2021 Q1(d)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_22/ms05.png)

**题面**　(i) Describe the observations for this reaction. … [1]

**MS**

~~~text
1(d)(i) (solution / mixture / liquid) turns (colourless to) orange or brown 〔1〕
~~~

### 9701/22 M/J 2021 Q1(d)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_22/ms05.png)

**题面**　(ii) Name the type of reaction that occurs when MBr₂ reacts with chlorine gas. … [1]

**MS**

~~~text
1(d)(ii) displacement 〔1〕
~~~

### 9701/22 M/J 2021 Q1(e)　[2]

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/s21_22/qp03.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_22/ms05.png)

**题面**　(e) Compound Y is a pure insoluble solid which contains halide ions. A single reagent is added directly to compound Y to determine the halide ion present. Identify the reagent added. State the observation which would confirm that Y contains bromide ions. reagent … observation … [2]

**MS**

~~~text
1(e) M1 reagent: concentrated sulfuric acid 〔1〕
M2 observation: brown vapour / gas (forms) 〔1〕
~~~

### 9701/23 M/J 2021 Q1(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_23/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_23/ms05.png)

**题面**　(i) State the trend in the relative strength of van der Waals’ forces down Group 17. … [1]

**MS**

~~~text
1(a)(i) increases 〔1〕
~~~

### 9701/23 M/J 2021 Q1(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_23/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_23/ms05.png)

**题面**　(ii) State the physical state of each of the halogens under room conditions. chlorine … bromine … iodine … [1]

**MS**

~~~text
1(a)(ii) chlorine gas 〔1〕
bromine liquid
iodine solid
~~~

### 9701/23 M/J 2021 Q1(b)　[3]

[整卷](../../../化学真题逐题索引/papers/s21_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_23/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_23/ms05.png)

**题面**　(b) A solution of aqueous bromide ions, Br ⁻(aq), is added to separate samples of Cl₂(aq) and I₂(aq). Describe what is observed in each reaction. Explain your answer in terms of the relative reactivity of these elements as oxidising agents. observation on addition to Cl₂(aq) … observation on addition to I₂(aq) … explanation … [3]

**MS**

~~~text
1(b) M1 observation with Cl2(aq) (colourless / pale green to) orange / brown 〔1〕
M2 observation with I2(aq) no visible change 〔1〕
M3 explanation chlorine is a stronger oxidising agent (than bromine) AND iodine is a weaker oxidising agent 〔1〕
~~~

### 9701/23 M/J 2021 Q1(c)　[1]

[整卷](../../../化学真题逐题索引/papers/s21_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_23/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_23/ms05.png)

**题面**　(c) Bleach is made by reacting Cl₂ with cold NaOH(aq). Write an equation for the reaction of Cl₂ with cold NaOH. … [1]

**MS**

~~~text
1(c) Cl2 + 2NaOH → NaCl + NaClO + H2O 〔1〕
~~~

### 9701/22 F/M 2022 Q3(a)　[2]

[整卷](../../../化学真题逐题索引/papers/m22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m22_22/qp08.png) ／ [评分06](../../../化学真题逐题索引/pages/m22_22/ms06.png)

**题面**　(a) The hydrogen halides can be formed by reacting the halogens with hydrogen. Describe and explain the relative reactivity of the halogens down the group when they react with hydrogen to form HCl, HBr and HI. … [2]

**MS**

~~~text
3(a) M1: reaction less vigorous (down the group) 〔2〕
M2: Any two of the following for one mark:
• electronegativity decreases
• less attractive to e⁻ addition
• weaker oxidising agent
• greater nuclear charge outweighing increased shielding (ENC argument)
~~~

### 9701/22 F/M 2022 Q3(b)(ii)　[3]

[整卷](../../../化学真题逐题索引/papers/m22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m22_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/m22_22/qp09.png) ／ [评分06](../../../化学真题逐题索引/pages/m22_22/ms06.png)

**题面**　(ii) In reaction 2, NaCl reacts with concentrated H₂SO₄ to form HCl and NaHSO₄. When NaBr reacts with concentrated H₂SO₄, the products include Br₂ and SO₂. Identify the type(s) of reaction that occur in each case by completing Table 3.1. Explain the difference in these reactions. Table 3.1 reactants type(s) of reaction NaCl and concentrated H₂SO₄ NaBr and concentrated H₂SO₄ explanation … [3]

**MS**

~~~text
3(b)(ii) M1: All three correct for two marks: 〔3〕
row 1 • acid–base
row 2 • acid–base • redox
M2: explanation
H2SO4 is strong enough to oxidise / is an oxidising agent with NaBr / HBr / bromide
~~~

### 9701/22 F/M 2022 Q3(c)　[1]

[整卷](../../../化学真题逐题索引/papers/m22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m22_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/m22_22/qp09.png) ／ [评分07](../../../化学真题逐题索引/pages/m22_22/ms07.png)

**题面**　(c) When heated with a Bunsen burner, HCl does not decompose, whereas HI forms H₂ and I₂. Explain the difference in the effect of heating on HCl and HI. … [1]

**MS**

~~~text
3(c) H—Cl bond is stronger than H—I / BDE decreases down the group 〔1〕
~~~

### 9701/22 M/J 2022 Q2(d)　[3]

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s22_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s22_22/qp05.png) ／ [评分08](../../../化学真题逐题索引/pages/s22_22/ms08.png)

**题面**　(d) A sample of aqueous calcium halide, CaX₂(aq), contains either chloride, bromide or iodide ions. Complete Table 2.1 to describe a two-step process that could be used to identify the halide ion present. Table 2.1 step method observation observation observation with CaCl₂ with CaBr₂ with CaI₂ step 1 step 2 [3]

**MS**

~~~text
2(d) step method observation with CaCl observation with CaBr 〔3〕
2 2 observation with CaI2
step 1 AgNO3(aq) white ppt cream OR off-white ppt (pale) yellow ppt
(+HNO3(aq)
NH3 (aq) (ppt) (ppt) partly soluble / slightly soluble (ppt) insoluble / solid remains
dissolves / (completely) (in dilute or conc) (in dilute or concentrated)
step 2 soluble (in dilute or conc) ALLOW (ppt) dissolves in excess
OR (forms) colourless (in dilute or conc)
solution ALLOW (ppt) soluble in conc.NH3
M1 step 1 AgNO3(aq) / silver nitrate solution AND step 2 NH3(aq) / ammonia solution / dilute NH3 / concentrated NH3
M2 ALL solid / precipitate AND correct colours described in row 1
M3 correct observations on addition of ammonia
~~~

### 9701/22 M/J 2022 Q3(d)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/s22_22/qp07.png) ／ [评分09](../../../化学真题逐题索引/pages/s22_22/ms09.png)

**题面**　(i) Identify the type of reaction that occurs when NaI(s) reacts with concentrated H₂SO₄ to form HI(g). … [1]

**MS**

~~~text
3(d)(i) acid-base 〔1〕
~~~

### 9701/22 M/J 2022 Q3(d)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/s22_22/qp07.png) ／ [评分10](../../../化学真题逐题索引/pages/s22_22/ms10.png)

**题面**　(ii) Write an equation for the reaction of HI(g) and concentrated H₂SO₄. … [1]

**MS**

~~~text
3(d)(ii) 8HI + H2SO4 → 4I2 + H2S + 4H2O 〔1〕
OR
8H⁺ + 8I⁻ + H2SO4 → 4I2 + H2S + 4H2O
~~~

### 9701/22 M/J 2022 Q3(d)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/s22_22/qp07.png) ／ [评分10](../../../化学真题逐题索引/pages/s22_22/ms10.png)

**题面**　(iii) Explain why HI(g) reacts with concentrated H₂SO₄ whereas HCl does not. … [1]

**MS**

~~~text
3(d)(iii) explanation in terms of comparison of reducing nature of HI to HCl 〔1〕
i.e. HI / I⁻ is stronger reducing agent compared to Cl⁻ / HCl
OR
explanation in terms of additional behaviour of HI (compared to HCl)
i.e. HI / I⁻ reduces S (in sulfuric acid) / (concentrated) sulfuric acid
~~~

### 9701/23 M/J 2022 Q4(b)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s22_23.txt) ／ [题面10](../../../化学真题逐题索引/pages/s22_23/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/s22_23/qp11.png) ／ [评分11](../../../化学真题逐题索引/pages/s22_23/ms11.png)

**题面**　(ii) Construct an ionic equation to describe the formation of the yellow precipitate produced when M reacts with AgNO₃(aq) in ethanol. … [1]

**MS**

~~~text
4(b)(ii) I⁻ + Ag⁺ → AgI 〔1〕
~~~

### 9701/21 O/N 2022 Q2(c)　[2]

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/w22_21/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/w22_21/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/w22_21/ms06.png)

**题面**　(c) 1 cm³ of MgCl₂(aq) is placed in a test-tube. A few drops of AgNO₃(aq) are added, followed by 1 cm³ of dilute NH₃(aq). State in full what is observed in this experiment. … [2]

**MS**

~~~text
2(c) white ppt / solid / 〔1〕
solid (re)dissolves (on addition of NH3) 〔1〕
~~~

### 9701/21 O/N 2022 Q2(d)　[1]

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/w22_21/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/w22_21/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/w22_21/ms06.png)

**题面**　(d) When 1 cm³ of MgCl₂(aq) is added to 1 cm³ of Br₂(aq) in a test-tube, the solution remains orange. Explain this observation. … [1]

**MS**

~~~text
2(d) bromine / Br2 is not a strong enough / (too) weak as a oxidising agent (to oxidise chloride / Cl⁻) owtte 〔1〕
/ Bromine / Br2 cannot oxidise chloride (ion) / Cl ⁻
~~~

### 9701/21 O/N 2022 Q3(b)　[1]

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w22_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w22_21/ms07.png)

**题面**　(b) NaCl is one product of the reaction of chlorine gas and cold aqueous sodium hydroxide. Identify the other products. … [1]

**MS**

~~~text
3(b) NaClO / sodium hypochlorite / chlorate(I) AND H2O / water 〔1〕
~~~

### 9701/22 O/N 2022 Q2(e)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/w22_22/qp05.png) ／ [题面07](../../../化学真题逐题索引/pages/w22_22/qp07.png) ／ [评分10](../../../化学真题逐题索引/pages/w22_22/ms10.png)

**题面**　(e) (i) An excess of Cl⁻(aq) is added to 1 cm³ of Br₂(aq). Describe what is observed. Explain your answer. … [2]

**MS**

~~~text
2(e)(i) M1 orange colour (of solution) remains / no visible reaction 〔1〕
M2 〔1〕
bromine/Br2 cannot oxidise chloride/Cl⁻
OR
bromine/Br2 is not a strong enough oxidising agent (to oxidise chloride/Cl⁻)
~~~

### 9701/22 F/M 2023 Q2(d)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m23_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/m23_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m23_22/ms07.png)

**题面**　(d) (i) Describe what is observed when SrI₂(aq) reacts with concentrated sulfuric acid. … [2]

**MS**

~~~text
2(d)(i) white precipitate 〔2〕
yellow solid effervescence / misty fumes
(dark) grey solid / purple gas rotten egg smell
~~~

### 9701/22 F/M 2023 Q4(b)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/m23_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/m23_22/qp13.png) ／ [评分09](../../../化学真题逐题索引/pages/m23_22/ms09.png)

**题面**　(b) (i) Predict what is observed in reaction 2. … [1]

**MS**

~~~text
4(b)(i) cream(-coloured) / off-white precipitate (forms) 〔1〕
~~~

### 9701/21 M/J 2023 Q3(c)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s23_21/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/s23_21/ms08.png)

**题面**　(c) (i) State the reagent and conditions required for the formation of sodium chlorate(V) from Cl₂(g). … [1]

**MS**

~~~text
3(c)(i) hot aqueous sodium hydroxide / hot NaOH(aq) 〔1〕
~~~

### 9701/22 M/J 2023 Q2(d)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s23_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s23_22/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/s23_22/ms07.png)

**题面**　(d) (i) Write an equation for the reaction of chlorine with water. … [1]

**MS**

~~~text
2(d)(i) Cl2 + H2O ⇌ HOCl + HCl 〔1〕
~~~

### 9701/22 M/J 2023 Q2(d)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s23_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s23_22/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/s23_22/ms07.png)

**题面**　(ii) Write an equation for the reaction of chlorine with hot NaOH(aq). … [1]

**MS**

~~~text
2(d)(ii) 3Cl2 + 6NaOH → 5NaCl + NaClO3 + 3H2O 〔1〕
~~~

### 9701/22 M/J 2023 Q2(e)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s23_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s23_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s23_22/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s23_22/ms07.png)

**题面**　(i) Identify the formula of the ion present in bleach that kills bacteria. … [1]

**MS**

~~~text
2(e)(i) ClO⁻ 〔1〕
~~~

### 9701/23 M/J 2023 Q4(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s23_23.txt) ／ [题面08](../../../化学真题逐题索引/pages/s23_23/qp08.png) ／ [评分08](../../../化学真题逐题索引/pages/s23_23/ms08.png)

**题面**　(i) Construct an equation for this reaction. … [1]

**MS**

~~~text
4(a)(i) 2KCl + H2SO4 → K2SO4 + 2HCl 〔1〕
OR
KCl + H2SO4 → KHSO4 + HCl
~~~

### 9701/23 M/J 2023 Q4(a)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s23_23.txt) ／ [题面08](../../../化学真题逐题索引/pages/s23_23/qp08.png) ／ [评分09](../../../化学真题逐题索引/pages/s23_23/ms09.png)

**题面**　(ii) Explain why hydrogen iodide is not prepared by adding concentrated sulfuric acid to sodium iodide. … [2]

**MS**

~~~text
4(a)(ii) M1 HI(g) is not the only gaseous product 〔2〕
OR
SO2 and / or H2S and / or I2(g) is (also) made
M2 HI / iodide (ion) is oxidised
OR
H2SO4 oxidises HI
OR
HI reduces sulfuric acid
~~~

### 9701/21 O/N 2023 Q1(c)　[3]

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/w23_21/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/w23_21/qp03.png) ／ [评分10](../../../化学真题逐题索引/pages/w23_21/ms10.png)

**题面**　(c) A student does three tests on separate samples of NaCl (aq). Complete Table 1.2 with the observations the student makes in each test. Table 1.2 test test observations 1 addition of a few drops of Br₂(aq) 2 addition of a few drops of concentrated H₂SO₄ 3 addition of a few drops of dilute AgNO₃(aq) [3]

**MS**

~~~text
1(c) (Br2) no visible reaction 〔1〕
OR
colourless to orange / brown / yellow solution
(conc. H2SO4) no visible reaction 〔1〕
OR
Solution remains colourless
(dil. AgNO3) white precipitate forms 〔1〕
~~~

### 9701/22 F/M 2024 Q2(b)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m24_22/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/m24_22/ms06.png)

**题面**　(i) State the type of redox reaction in which the same species is both oxidised and reduced. … [1]

**MS**

~~~text
2(b)(i) disproportionation 〔1〕
~~~

### 9701/22 F/M 2024 Q2(b)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m24_22/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/m24_22/ms06.png)

**题面**　(ii) Identify G. … [1]

**MS**

~~~text
2(b)(ii) NaClO / sodium chlorate(I) 〔1〕
~~~

### 9701/22 F/M 2024 Q2(b)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m24_22/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/m24_22/ms06.png)

**题面**　(iii) Write an equation for the reaction between Cl₂ and hot NaOH(aq). … [1]

**MS**

~~~text
2(b)(iii) 3Cl2 + 6NaOH → NaClO3 + 5NaCl + 3H2O 〔1〕
~~~

### 9701/22 F/M 2024 Q2(b)(iv)　[2]

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m24_22/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/m24_22/ms06.png)

**题面**　(iv) Describe fully what is observed when AgNO₃(aq) is added to the aqueous solution of the chloride of sodium, followed by dilute NH₃(aq). … [2]

**MS**

~~~text
2(b)(iv) white ppt / solid 〔1〕
dissolves (in NH3(aq)) 〔1〕
~~~

### 9701/21 M/J 2024 Q1(a)　[1]

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s24_21/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_21/ms06.png)

**题面**　1 (a) The elements of Group 17 are called halogens. Complete Table 1.1. Table 1.1 halogen colour at 293 K chlorine bromine iodine [1]

**MS**

~~~text
1(a) halogen colour at 293 K 〔1〕
chlorine green
bromine brown
iodine (dark) grey
All three correct for one mark
~~~

### 9701/21 M/J 2024 Q1(b)　[3]

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s24_21/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_21/ms06.png)

**题面**　(b) State the trend in volatility of the halogens chlorine, bromine and iodine. Explain your answer. … [3]

**MS**

~~~text
1(b) M1 (it / volatility) decreases 〔3〕
M2 more electrons in molecules
M3 (so) increased strength of instantaneous dipole – induced dipole forces (of attraction)
~~~

### 9701/21 M/J 2024 Q1(c)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s24_21/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_21/ms06.png)

**题面**　(i) Construct an ionic equation for the reaction of bromine with sodium iodide. … [1]

**MS**

~~~text
1(c)(i) Br2 + 2I⁻ → 2Br ⁻ + I2 〔1〕
~~~

### 9701/21 M/J 2024 Q1(c)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s24_21/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_21/ms06.png)

**题面**　(ii) State the role of bromine in the reaction. Explain your answer. … [1]

**MS**

~~~text
1(c)(ii) (Br2 / bromine is an) oxidising agent 〔1〕
AND
removes electron(s) from iodide (ions) I⁻ OR increases the oxidation number of I⁻ / iodide (ion)
~~~

### 9701/21 M/J 2024 Q1(d)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面03](../../../化学真题逐题索引/pages/s24_21/qp03.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_21/ms06.png)

**题面**　(i) Write an equation to describe the acid–base reaction that occurs when concentrated sulfuric acid reacts with NaBr. … [1]

**MS**

~~~text
1(d)(i) NaBr + H2SO4 → HBr + NaHSO4 〔1〕
OR
2NaBr + H2SO4 → 2HBr + Na2SO4
~~~

### 9701/21 M/J 2024 Q1(d)(ii)　[3]

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面03](../../../化学真题逐题索引/pages/s24_21/qp03.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_21/ms06.png)

**题面**　(ii) Deduce which sodium halide, NaCl , NaBr or NaI, produces the largest percentage yield of hydrogen halide when concentrated sulfuric acid is added. Explain your answer by considering the relative reactivity of the halide ions as reducing agents. identity of sodium halide … explanation … [3]

**MS**

~~~text
1(d)(ii) M1 sodium chloride 〔3〕
M2 Cl⁻ is not a strong enough reducing agent to reduce H2SO4
M3 Br⁻ & I⁻ are strong enough reducing agents to react (further) with (the S in) H2SO4
Alternative M2 and M3
M2 ability to behave as reducing agents increases down the group
M3 EITHER Cl⁻ is not strong enough to reduce H2SO4 OR Br ⁻ and I⁻ react (further) with (the S in) H2SO4
~~~

### 9701/21 O/N 2024 Q2(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w24_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w24_21/ms07.png)

**题面**　(a) (i) Describe the colours of the Group 17 elements, chlorine to iodine, at room temperature. … [1]

**MS**

~~~text
2(a)(i) chlorine = yellow-green 〔1〕
bromine = orange / brown / red
iodine = silver grey / black
~~~

### 9701/21 O/N 2024 Q2(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w24_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w24_21/ms07.png)

**题面**　(ii) Describe the relative reactivity of the elements chlorine to iodine as oxidising agents. … [1]

**MS**

~~~text
2(a)(ii) oxidising strength decreases from chlorine to iodine 〔1〕
~~~

### 9701/21 O/N 2024 Q2(a)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w24_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w24_21/ms07.png)

**题面**　(iii) State what is observed when chlorine reacts with hydrogen. … [1]

**MS**

~~~text
2(a)(iii) green colour disappears 〔1〕
~~~

### 9701/21 O/N 2024 Q2(a)(iv)　[1]

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w24_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w24_21/ms07.png)

**题面**　(iv) Explain why the thermal stability of the hydrogen halides decreases down the group. … [1]

**MS**

~~~text
2(a)(iv) H—Hal covalent bond strength decreases down the group 〔1〕
~~~

### 9701/21 O/N 2024 Q2(c)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w24_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w24_21/ms07.png)

**题面**　(i) Identify a reagent and conditions that can be used to convert chlorine to NaClO. … [1]

**MS**

~~~text
2(c)(i) cold NaOH(aq) 〔1〕
~~~

### 9701/21 O/N 2024 Q2(c)(iv)　[2]

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w24_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w24_21/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/w24_21/ms07.png)

**题面**　(iv) Aqueous AgNO₃ dissolved in ethanol reacts with an aqueous solution of CHCl₃. State what is observed in this reaction. Explain your answer. … [2]

**MS**

~~~text
2(c)(iv) M1 white precipitate/white ppt forms 〔1〕
M2 CHCl3 is hydrolysed / chloride ions are released 〔1〕
OR
Cl⁻ / chloride ions which are released react with Ag⁺
OR
silver chloride / AgCl is formed
~~~

### 9701/22 F/M 2025 Q3(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m25_22/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(a) (i) Complete Table 3.1. [1]

**MS**

~~~text
3(a)(i) bromine: (dark / red-)brown liquid 〔1〕
iodine: grey / black solid
~~~

### 9701/22 F/M 2025 Q3(a)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m25_22/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(ii) The bond energy values in Table 3.1 refer to the X—X bond where X is the halogen. Explain the trend in the bond strength of the X—X bond in the halogens. … [2]

**MS**

~~~text
3(a)(ii) • atoms larger (down the group) 〔2〕
• distance between electron pair and nucleus greater / longer bond length / lesser orbital overlap
• weaker attraction
~~~

### 9701/22 F/M 2025 Q3(b)　[2]

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m25_22/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(b) Explain, with the use of an equation, how chlorine, Cl₂, is used in water purification. State the role of the active species produced. … [2]

**MS**

~~~text
3(b) Cl2 + H2O → HCl + HOCl 〔2〕
ClO⁻ / HOCl kills bacteria
~~~

### 9701/22 F/M 2025 Q3(c)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m25_22/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(i) Identify the sodium halide that reacts with concentrated H₂SO₄ to form H₂S. … [1]

**MS**

~~~text
3(c)(i) sodium iodide / NaI 〔1〕
~~~

### 9701/22 F/M 2025 Q3(c)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m25_22/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(ii) Identify the sodium halide that only undergoes a Brønsted–Lowry acid–base reaction with concentrated H₂SO₄. … [1]

**MS**

~~~text
3(c)(ii) sodium chloride / NaCl 〔1〕
~~~

### 9701/22 F/M 2025 Q3(c)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m25_22/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(iii) A student adds a few drops of AgNO₃(aq) to a solution of NaBr(aq). State what is observed. … [1]

**MS**

~~~text
3(c)(iii) cream(-coloured) / off-white precipitate / solid forms 〔1〕
~~~

### 9701/23 M/J 2025 Q6(a)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/s25_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s25_23/qp12.png) ／ [评分10](../../../化学真题逐题索引/pages/s25_23/ms10.png)

**题面**　(ii) Describe how Cl₂ is used to produce HOCl. … [1]

**MS**

~~~text
6(a)(ii) mix / add Cl2 into water 〔1〕
~~~

### 9701/23 M/J 2025 Q6(a)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/s25_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s25_23/qp12.png) ／ [评分11](../../../化学真题逐题索引/pages/s25_23/ms11.png)

**题面**　(iii) State one use for HOCl. … [1]

**MS**

~~~text
6(a)(iii) water purification / killing bacteria or microbes 〔1〕
~~~

### 9701/24 M/J 2025 Q3(d)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/s25_24.txt) ／ [题面06](../../../化学真题逐题索引/pages/s25_24/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s25_24/qp07.png) ／ [评分09](../../../化学真题逐题索引/pages/s25_24/ms09.png)

**题面**　(ii) Describe and explain the relative thermal stabilities of the hydrogen halides HCl and HI. … [2]

**MS**

~~~text
3(d)(ii) M1 HCl is more stable 〔2〕
AND (because) Cl atom is smaller / less distance between electron pair and nucleus / shorter (H-X) bond length
M2 (In HCl) stronger attraction between nucleus and shared pair of electrons
OR (In HCl) (fewer shells of electrons so) less shielding
OR (In HCl) greater orbital overlap so stronger interaction
~~~

### 9701/24 O/N 2025 Q1(a)(i)　[1]

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_24/qp02.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_24/ms07.png)

**题面**　(a) (i) Explain how the Group 17 elements act as oxidising agents. … [1]

**MS**

~~~text
1(a)(i) (halogens can) remove electron(s) (from a reactant) 〔1〕
~~~

### 9701/24 O/N 2025 Q1(a)(iii)　[1]

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_24/qp02.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_24/ms07.png)

**题面**　(iii) A student heats equal amounts of I₂(g) and H₂(g) in a sealed flask. The student leaves the contents to cool. State what you would observe during the reaction. … [1]

**MS**

~~~text
1(a)(iii) purple (gas) disappears 〔1〕
~~~

### 9701/24 O/N 2025 Q1(b)(i)　[2]

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_24/qp02.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_24/ms07.png)

**题面**　(i) Describe and explain the difference in the X–X bond strengths of Cl₂ and Br₂. … [2]

**MS**

~~~text
1(b)(i) M1 Br—Br is weaker (than Cl —Cl) AND Br atoms are larger 〔2〕
M2 less (significant) overlap of orbitals (in Br-Br)
~~~

### 9701/24 O/N 2025 Q1(b)(ii)　[1]

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_24/qp02.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_24/ms07.png)

**题面**　(ii) Describe the relative thermal stabilities of HCl and HBr. … [1]

**MS**

~~~text
1(b)(ii) HCl is more thermally stable 〔1〕
~~~

### 9701/24 O/N 2025 Q1(c)(i)　[4]

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_24/qp02.png) ／ [题面04](../../../化学真题逐题索引/pages/w25_24/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_24/ms07.png)

**题面**　(i) Complete Table 1.2. [4]

**MS**

~~~text
1(c)(i) NaCl NaBr 〔4〕
NaI
with Ag⁺(aq) white precipitate M1 cream / off-white M2 yellow ppt
ppt
with conc. acid – base acid – base, acid – base,
H2SO4 then redox then redox
observations M3 steamy fumes M4 brown liquid • black solid
with conc. OR OR • yellow solid
H2SO4 fizzing fizzing • effervescence
~~~

### 9701/24 O/N 2025 Q1(c)(ii)　[2]

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_24/qp02.png) ／ [题面04](../../../化学真题逐题索引/pages/w25_24/qp04.png) ／ [评分08](../../../化学真题逐题索引/pages/w25_24/ms08.png)

**题面**　(ii) Suggest an identity for the species that produces each observation in the reaction of NaI with concentrated H₂SO₄. black solid … yellow solid … effervescence … [2]

**MS**

~~~text
1(c)(ii) M1 black solid = iodine / I2 AND yellow solid = sulfur / S(8) 〔2〕
M2 effervescence = hydrogen sulfide / H2S(g)
~~~

