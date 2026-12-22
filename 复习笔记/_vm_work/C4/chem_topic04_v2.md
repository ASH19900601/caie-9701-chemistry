# 主题 4　States of Matter 物态 <span class="sub">CIE AS Chemistry 9701 ｜ 复习笔记 ｜ 考纲 2025–2027 ｜ English-primary, 中文串讲逻辑</span>

<hr class="h1rule">

<div class="box extension" markdown="1">
<span class="label">HOW TO READ THIS NOTE　怎么读这份笔记</span>
正文以英文为主；definition、standard answer、term、formula 一律保留英文，中文只串逻辑和点破陷阱。

- **【SYLLABUS x.x】**：当前考纲明确要求、会考。
- **【MS 万能背诵方案】**：逐份核对 CAIE 2015–2025 Paper 2 官方 MS；同一微知识点的多个版本只在本笔记层合并，尽量沿用原词，只补少量连接词，并列出全部支撑来源。ChemCollection 原数据库保持逐字、不改写、不合并。
- **【CORRECTED】**：SME 中的实际错误或易误导表述，按 syllabus、coursebook 与 MS 修正。
- **【TIP / COMMON ERROR】**：P1/P2 高频失分点。
- **【BEYOND 不考】**：不属于本主题当前考纲，了解即可。

本主题只有两条主线：**gas：microscopic collisions → macroscopic pressure → pV = nRT；solid：particles + attractions → structure → physical properties → use data to identify structure。**
</div>

---

## 4.1　The Gaseous State — Ideal & Real Gases and pV = nRT

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 4.1 ｜ 全部 3 条</span>
**4.1.1** explain the origin of pressure in a gas in terms of **collisions between gas molecules and the wall of the container**

**4.1.2** understand that ideal gases have **zero particle volume** and **no intermolecular forces of attraction**

**4.1.3** state and use **pV = nRT**, including determination of **Mᵣ**
</div>

### Gas pressure: from collisions to force

<div class="box definition" markdown="1">
<span class="label">ORIGIN OF PRESSURE ｜ 考纲 4.1.1</span>
Gas molecules move continuously and randomly. When they collide with a container wall, their momentum changes. The wall experiences an equal and opposite force; the combined force of many collisions per unit area produces the gas pressure.

**Answer chain**：**collisions with wall → change in momentum → force on wall → pressure = force / area**。

ChemCollection 在 4.1.1 下混入了 ideal-gas assumptions 和 vapour-equilibrium 答案；没有一条可靠 MS 同时覆盖这条完整链。因此这里严格用 syllabus + coursebook，不冒充 “MS 原文”。
</div>

<div class="box standard" markdown="1">
<span class="label">CLEAN MS FRAGMENT + SYLLABUS COMPLETION</span>
可靠 MS 片段是 **“gas particles exert a pressure on the walls of a container”**〔9701/23 M/J 2021 Q2(b)(i)〕。补成当前考纲完整答案应写：

**Gas molecules collide with the walls and change momentum; the resulting force on the walls produces pressure, where pressure is force per unit area.**
</div>

#### Changing volume or temperature

- At constant temperature, decreasing volume makes particles hit the walls **more frequently**, so pressure increases: **p ∝ 1/V**。
- At constant volume, increasing kelvin temperature increases average kinetic energy; particles collide **more frequently and with a greater change in momentum**, so pressure increases: **p ∝ T**。
- At constant pressure, increasing kelvin temperature makes the gas expand: **V ∝ T**。

<figure>
<img src="figs/gas_laws.png" alt="coursebook diagrams showing pressure increasing as gas volume decreases and gas volume increasing linearly with kelvin temperature at constant pressure">
<figcaption>Figure 4.1 — Gas-law trends：V 对 1/p 为直线；constant pressure 下 V 对 T/K 为直线。温度必须用 kelvin。（Coursebook Figures 5.3–5.4）</figcaption>
</figure>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — collision frequency alone is not always enough</span>
若升高 temperature 且 volume 固定，完整解释是 particles move faster，因而 collisions **more frequent and more forceful / greater momentum change**。只写“碰撞更多”常不够完整。

若缩小 volume 且 temperature 固定，average kinetic energy 不变；pressure 增大主要来自 **collision frequency increases**，不要误写 particles gain kinetic energy。
</div>

### Ideal gas model and real-gas deviation

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — ideal-gas assumptions</span>
**In an ideal gas, the particles have negligible volume compared with the volume of the container, there are no intermolecular forces between the particles, and collisions between particles and with the walls are perfectly elastic.**

来源：〔9701/22 O/N 2018 Q3(b)(i)；9701/22 Mar 2021 Q1(b)(i)；9701/22 M/J 2021 Q2(c)(i)〕

考纲最硬的两点是 **zero particle volume** 与 **no intermolecular forces of attraction**；MS 还反复接受 **elastic collisions**。
</div>

<div class="box definition" markdown="1">
<span class="label">WHAT “IDEAL” MEANS</span>
An ideal gas obeys **pV = nRT exactly under all conditions**。它是一个模型，不是说 particles 真正不存在体积；“zero volume” 的考试含义是 particle volume 对 container volume **negligible**。

Real gases approach this model when the two ignored effects become insignificant：

- particles far apart ⟹ their own volume is negligible；
- kinetic energy large relative to attractions ⟹ intermolecular forces have little effect。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — when does a real gas behave ideally?</span>
**A real gas behaves most ideally at high temperature and low pressure: at low pressure the particles are far apart so their own volume is negligible, and at high temperature their kinetic energy is large so intermolecular attractions are insignificant.**

来源：〔9701/22 Mar 2021 Q1(b)(iii)；9701/21 M/J 2021 Q2(c)(i)〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — why does a real gas deviate?</span>
**At high pressure, gas particles are close together and their own volume is no longer negligible; at low temperature, their kinetic energy is lower and intermolecular attractions become significant. The gas therefore deviates from ideal behaviour.**

来源：〔9701/22 O/N 2018 Q3(b)(ii)；9701/21 M/J 2019 Q3(d)(iii)；9701/22 M/J 2021 Q2(c)(ii)〕
</div>

<div class="box tip" markdown="1">
<span class="label">P1 TRAP — conditions and gas identity</span>

- Most ideal conditions = **low pressure + high temperature**。〔9701/12 M/J 2016 Q4；9701/12 Mar 2023 Q9〕
- 在相同条件下，smaller / less polar particles with weaker IMF 通常更接近 ideal；例如 He 通常比 NH₃ 更理想。〔9701/11 M/J 2021 Q8〕
- “high temperature” 解决 IMF effect；“low pressure” 解决 finite particle volume effect。不要把对应关系反写。
</div>

### The ideal gas equation

<div class="box definition" markdown="1">
<span class="label">pV = nRT ｜ 必背量与单位</span>

| Symbol | Quantity | SI unit used with R = 8.31 |
|---|---|---|
| **p** | pressure | Pa |
| **V** | volume | m³ |
| **n** | amount of gas | mol |
| **R** | molar gas constant | 8.31 J K⁻¹ mol⁻¹ |
| **T** | thermodynamic temperature | K |

Because **1 Pa m³ = 1 J**, these SI units match R exactly。
</div>

<div class="box tip" markdown="1">
<span class="label">UNIT CONVERSIONS ｜ 最常见失分源</span>

- **T/K = temperature/°C + 273**（按题目精度；不要把 °C 直接代入）。
- **1 dm³ = 10⁻³ m³**；**1 cm³ = 10⁻⁶ m³**。
- **1 kPa = 10³ Pa**。
- p 用 kPa 且 V 用 dm³ 时，两边的 10³ 与 10⁻³ 正好抵消，numerically **kPa·dm³ = J**；但不要只换一个单位。
- 检查数量级：实验室气体通常是 10⁻⁴–10⁻² m³，不会是几百 m³。
</div>

#### One routine for every pV = nRT calculation

<div class="box example" markdown="1">
<span class="label">CALCULATION ROUTINE ｜ 五步闭环</span>

1. Write the equation and identify the unknown: **pV = nRT**。
2. Convert temperature to K and make pressure/volume units consistent with R。
3. Find n from stoichiometry if needed; do not assume given mass is already moles。
4. Substitute with units and keep extra digits until the end。
5. Check sign, unit and sensible magnitude。

常用 rearrangements：

- **n = pV / RT**
- **V = nRT / p**
- **p = nRT / V**
- **T = pV / nR**
</div>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE 1 — volume</span>
Find the volume occupied by 0.250 mol of an ideal gas at 298 K and 100 kPa。

Convert p = 100 000 Pa。

**V = nRT/p = (0.250 × 8.31 × 298) / 100 000 = 6.19 × 10⁻³ m³ = 6.19 dm³.**

If using 100 kPa directly, use V in dm³ and obtain the same numerical result。
</div>

#### Determining Mᵣ

<div class="box definition" markdown="1">
<span class="label">Mᵣ FROM GAS DATA</span>
Since **n = m / Mᵣ**：

**pV = (m/Mᵣ)RT**　so　**Mᵣ = mRT / pV**。

Use mass m in g if you want the numerical value of molar mass in g mol⁻¹. Strictly, **relative molecular mass Mᵣ has no unit**；its numerical value equals molar mass in g mol⁻¹。
</div>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE 2 — Mᵣ</span>
A 0.650 g gas sample occupies 240 cm³ at 298 K and 101 kPa。

p = 101 000 Pa；V = 240 × 10⁻⁶ m³。

**Mᵣ = (0.650 × 8.31 × 298) / (101 000 × 240 × 10⁻⁶) = 66.4.**

Answer **Mᵣ = 66.4**, not “66.4 g mol⁻¹”；if asked for molar mass, then write 66.4 g mol⁻¹。
</div>

<div class="box tip" markdown="1">
<span class="label">STOICHIOMETRY + GAS LAW ｜ 联立题</span>
先用 limiting reagent 和 balanced equation 求 gaseous n，再代 pV = nRT。若反应前后都在同一 T、V，pressure ratio 可直接跟 total gaseous mole ratio 比；但 only count gaseous species。
</div>

---

## 4.2　Bonding and Structure — 晶体晶格与物理性质

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 4.2 ｜ 全部 3 条</span>
**4.2.1** describe lattice structures of crystalline solids：

- **giant ionic**：NaCl, MgO；
- **simple molecular**：iodine, C₆₀, ice；
- **giant molecular / giant covalent**：SiO₂, graphite, diamond；
- **giant metallic**：copper。

**4.2.2** describe, interpret and predict effects on **melting point, boiling point, electrical conductivity and solubility**

**4.2.3** deduce structure and bonding from given information
</div>

### The reasoning framework

<div class="box definition" markdown="1">
<span class="label">LATTICE ｜ 晶格</span>
A crystalline lattice is a **regular repeating three-dimensional arrangement of particles**. The particles may be ions, molecules or atoms/positive ions depending on the structure。

做 property explanation 时不要直接从“high melting point”跳到结构名称；固定沿着 **structure → particles → attractions → energy / charge carrier → property** 走。答案必须点名：

1. 固体中的 **particles** 是 ions、molecules 还是 atoms / positive ions；
2. particles 之间是哪一种 **attraction/bonding**；
3. 熔化时克服的是 weak intermolecular forces 还是 strong bonds；
4. 导电时是否存在、并能否移动 **mobile charge carrier**。
</div>

### Master comparison table

| Structure | Particles / arrangement | Attractions that hold the solid | Melting / boiling | Electrical conductivity | Typical solubility |
|---|---|---|---|---|---|
| **giant ionic** | alternating cations and anions in a 3D lattice | strong electrostatic attractions in all directions | high | solid: no; molten/aqueous: yes, mobile ions | often water-soluble if hydration compensates lattice attraction; not universal |
| **simple molecular** | discrete molecules in a regular lattice | intermolecular forces between molecules; covalent bonds stay within each molecule | usually low | no mobile ions/electrons | depends on solute–solvent interactions; “like dissolves like” is a guide, not a law |
| **giant covalent / molecular** | continuous 2D or 3D network of covalently bonded atoms | many strong covalent bonds | very high | usually no; graphite/graphene exception | insoluble in common solvents |
| **giant metallic** | positive metal ions in a regular lattice surrounded by delocalised electrons | strong electrostatic attraction between ions and delocalised electrons | often high, but varies | yes as solid and liquid: mobile electrons | insoluble; some metals react with water/acids rather than dissolve molecularly |

读表时抓住两个问题：**melting 要克服什么？conductivity 由谁 carry charge？** 前者决定所需 energy，后者决定该 physical state 能否导电。不要把“粒子很多”本身当作 high melting point 的原因；关键是要克服的 attractions 数量与强度。

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ①／4 — giant covalent has no “molecules between which IMF act”</span>
SME 有一处把 giant covalent structures 描述成 molecules 之间有 intermolecular forces。这是错误的：diamond 和 SiO₂ 没有 discrete molecules；它们是 **continuous covalent networks**。Graphite 的弱作用力只存在于 covalent layers **between layers**，不能泛化到所有 giant covalent solids。
</div>

### Giant ionic: NaCl and MgO

<figure>
<img src="figs/nacl_lattice.png" alt="coursebook model of the regular three-dimensional sodium chloride lattice with alternating sodium and chloride ions">
<figcaption>Figure 4.2 — NaCl giant ionic lattice：每个 Na⁺ 周围有六个 Cl⁻，反之亦然；画出的 lines 只帮助看位置，不是 discrete covalent bonds。（Coursebook Figure 5.7）</figcaption>
</figure>

<div class="box definition" markdown="1">
<span class="label">NaCl & MgO STRUCTURE</span>
Both contain a giant cubic ionic lattice with alternating oppositely charged ions. In NaCl the ions are Na⁺ and Cl⁻；in MgO they are Mg²⁺ and O²⁻。The formula gives the simplest ion ratio, not a separate NaCl or MgO molecule。

比较 NaCl 与 MgO 时，逻辑不是“MgO 更 ionic”，而是 **higher ionic charge / greater charge density → stronger electrostatic attractions → more energy required → higher melting point**。因此 Mg²⁺/O²⁻ lattice 的 attractions 通常强于 Na⁺/Cl⁻ lattice。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — ionic structure + high melting point</span>
**A giant ionic lattice contains a regular three-dimensional arrangement of oppositely charged ions held by many strong electrostatic attractions in all directions, so a large amount of energy is required to separate the ions and the melting point is high.**

来源：〔9701/22 Mar 2019 Q2(a)(iii)；9701/23 M/J 2019 Q3(c)；9701/22 M/J 2021 Q2(a)(ii)〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — ionic conductivity</span>
**An ionic solid does not conduct because its ions are fixed in the lattice. When molten or aqueous, the ions are mobile and move through the liquid, carrying charge.**

来源：〔9701/21 & 9701/23 O/N 2020 Q2(e)(i)；9701/21 M/J 2025 Q1(a)(iii)〕
</div>

<div class="box definition" markdown="1">
<span class="label">SOLUBILITY OF IONIC SOLIDS ｜ 不能只背 “ionic soluble”</span>
Water molecules can form **ion–dipole attractions** with separated ions。能否溶解要比较两边：拆开 ionic lattice 要付出 energy，而 ions 与 water 形成新 attractions 会补偿这部分代价。只有补偿足够时 dissolving 才有利；所以 many ionic compounds dissolve in water，但 MgO 等 strong lattices 只 sparingly soluble，不能写成 “all ionic compounds are soluble”。
</div>

### Simple molecular: iodine, C₆₀ and ice

<figure>
<img src="figs/iodine_lattice.png" alt="coursebook diagram of discrete iodine molecules packed regularly in a molecular lattice">
<figcaption>Figure 4.3 — I₂(s)：discrete I₂ molecules regular packing；melting 只克服 molecules 之间的 id-id forces，不断 I–I covalent bonds。（Coursebook Figure 5.13）</figcaption>
</figure>

<figure>
<img src="figs/c60.png" alt="coursebook molecular model of buckminsterfullerene C60 shaped like a football">
<figcaption>Figure 4.4 — C₆₀：每个 football-shaped entity 是一个 discrete covalent molecule；solid C₆₀ 是 simple molecular，不是 giant covalent。（Coursebook Figure 5.18）</figcaption>
</figure>

<figure>
<img src="figs/ice_lattice.png" alt="coursebook model of the open regular hydrogen-bonded lattice of ice">
<figcaption>Figure 4.5 — ice：discrete H₂O molecules 以 hydrogen bonds 形成 open lattice；O–H covalent bonds stay intact during melting。（Coursebook Figure 4.46）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — simple molecular melting / boiling</span>
**A simple molecular solid contains discrete covalent molecules in a regular lattice. Only weak intermolecular forces between the molecules are overcome during melting or boiling; the covalent bonds within the molecules are not broken, so relatively little energy is required and the melting and boiling points are low.**

来源：〔9701/21 O/N 2015 Q1(c)(i)；9701/22 Mar 2018 Q2(a)(i)–(ii)；9701/22 O/N 2020 Q2(d)；9701/22 O/N 2023 Q1(a)(ii)〕
</div>

| Example | Within each molecule | Between molecules in solid | Key consequence |
|---|---|---|---|
| **I₂** | strong I–I covalent bond | id-id forces; many electrons make them appreciable | 相对 giant lattices 为 low mp；无 mobile charge carrier，故不导电 |
| **C₆₀** | strong C–C covalent bonds inside each cage | id-id forces between cages | 熔化/升华只分开 cages，故远低于 diamond |
| **ice** | strong O–H covalent bonds | hydrogen bonds in an open lattice | hydrogen bonds 抬高 mp；open lattice 使 ice 密度低于 liquid water |

共同点是“**inside strong, between weak(er)**”：melting 时完整 molecules 保留，只克服 between molecules 的 forces。例外感来自 IMF 的相对强弱，不代表要断 molecule 内的 covalent bond。

<div class="box tip" markdown="1">
<span class="label">C₆₀ / GRAPHITE / DIAMOND TRAP</span>
All are carbon allotropes, but **C₆₀ is simple molecular**；graphite and diamond are **giant covalent**。P1 has directly paired C₆₀ with iodine as the two simple molecular substances。〔9701/12 M/J 2019 Q7〕
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ②／4 — “simple molecular is soluble if polar” is too absolute</span>
Solubility 的核心仍是新形成的 **solute–solvent attractions** 能否补偿原有 attractions。Non-polar I₂ 更易溶于 non-polar solvents；polar / hydrogen-bonding molecules 可能 water-soluble，但 molecular size 与 functional groups 也会改变结果。因此不能只凭 “covalent” 或 “polar” 一词下结论。
</div>

### Giant covalent / giant molecular: graphite, diamond and SiO₂

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — giant covalent properties</span>
**A giant covalent structure contains a continuous network of many strong covalent bonds, so much energy is required to break the bonds and the melting point is very high. It normally does not conduct because it has no mobile charged particles or delocalised electrons.**

来源：〔9701/22 O/N 2016 Q3(b)(iv)；9701/22 O/N 2019 Q1(b)(ii)；9701/22 M/J 2024 Q1(d)(i)；9701/22 M/J 2025 Q1(a)(iii)〕
</div>

#### Graphite

<figure>
<img src="figs/graphite.png" alt="coursebook diagram of graphite layers of hexagonally bonded carbon atoms separated by weak attractions">
<figcaption>Figure 4.6 — Graphite：strong covalent bonds within each layer；weak id-id forces between layers。（Coursebook Figure 5.14）</figcaption>
</figure>

<div class="box definition" markdown="1">
<span class="label">GRAPHITE ｜ 三性质同一结构解释</span>

- 每个 carbon atom 在 planar hexagonal layer 内形成 **three covalent bonds**。
- 第四个 outer electron 成为 **delocalised electron**，可沿 layers 移动并 carry charge ⟹ electrical conductivity。
- 熔化要破坏大量 strong C–C covalent bonds ⟹ very high melting point。
- layers 之间只有 weak id-id forces，容易彼此滑动 ⟹ soft / lubricating。

同一张 layered structure 图要同时推出三个 property；不要把 conductivity 错归因于 layers sliding，也不要把 softness 错归因于 covalent bonds weak。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — graphite conductivity</span>
**Graphite conducts electricity because its delocalised electrons can move through the structure and between the layers, carrying charge.**

来源：〔9701/22 M/J 2025 Q1(a)(ii)〕
</div>

#### Diamond

<figure>
<img src="figs/diamond.png" alt="coursebook diagram of the three-dimensional tetrahedral giant covalent structure of diamond">
<figcaption>Figure 4.7 — Diamond：each C makes four covalent bonds in a tetrahedral 3D network；all four outer electrons are localised in bonds。（Coursebook Figure 5.15）</figcaption>
</figure>

Diamond 中每个 C 的 four outer electrons 全部用于 **four localised covalent bonds**，形成 rigid 3D tetrahedral network。strong bonds extend in all directions ⟹ very hard；熔化要断大量 covalent bonds ⟹ very high melting point；没有 delocalised electrons / mobile ions ⟹ does not conduct electricity。

#### Silicon(IV) oxide

<figure>
<img src="figs/silica.png" alt="coursebook model of the giant covalent silicon dioxide network with each silicon bonded to four oxygen atoms and each oxygen to two silicon atoms">
<figcaption>Figure 4.8 — SiO₂：each Si bonds to 4 O；each O bridges 2 Si，therefore Si:O = 1:2。（Coursebook Figure 5.17）</figcaption>
</figure>

SiO₂ is a giant covalent three-dimensional network：each Si atom is tetrahedrally bonded to four O atoms，each O atom bridges two Si atoms。由 counting 得 Si:O = 1:2，但这只是整个 network 的 simplest ratio。大量 strong Si–O covalent bonds ⟹ high melting point；无 mobile charge carriers ⟹ no electrical conduction。

<div class="box tip" markdown="1">
<span class="label">FORMULA DOES NOT MEAN MOLECULE</span>
SiO₂ gives the simplest atom ratio in the giant network；there is no discrete “one silicon plus two oxygen” molecule in solid silica。The same idea applies to ionic NaCl and MgO formula units。
</div>

### Giant metallic: copper

<figure>
<img src="figs/metallic_bonding.png" alt="coursebook diagram showing positive metal ions surrounded by a sea of delocalised electrons">
<figcaption>Figure 4.9 — 完整 metallic bonding model：regular positive ions + surrounding sea of delocalised electrons。（Coursebook Figure 4.30）</figcaption>
</figure>

<figure>
<img src="figs/copper_lattice.png" alt="coursebook diagram of closely packed layers of copper ions">
<figcaption>Figure 4.10 — Copper ions form close-packed layers；这张结构图未画 electrons，必须与 Figure 4.9 的 delocalised sea 一起理解。（Coursebook Figure 5.9）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — metallic structure</span>
**A giant metallic structure is a regular lattice of positive metal ions surrounded by a sea of delocalised electrons, held together by strong electrostatic attractions between the ions and the delocalised electrons.**

来源：〔9701/21 O/N 2015 Q1(a)；9701/21 & 9701/23 O/N 2018 Q1(b)；9701/21 & 9701/23 O/N 2020 Q3(a)(iv)；9701/22 Mar 2024 Q1(a)；9701/22 M/J 2024 Q1(c)〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — metallic properties</span>
**A metal conducts electricity because its delocalised electrons are free to move through the structure and carry charge. A metal has a high melting point when its giant metallic lattice contains many strong electrostatic attractions between positive ions and delocalised electrons, so much energy is required to overcome them.**

来源：〔9701/23 M/J 2022 Q1(f)(ii)；9701/21 & 9701/23 O/N 2024 Q3(a)(iii)；9701/21 M/J 2025 Q1(a)(ii)〕
</div>

Metals 能 malleable / ductile，是因为 ion layers 滑动后，positive ions 与 mobile delocalised electrons 之间的 non-directional attraction 仍能维持或重新形成；这不是“metallic bonds 被轻易打断”。Molten metal 中 electrons 仍 mobile，所以液态仍能 conduct。

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ③／4 — not every metal has a high melting point</span>
“Metals have high melting points” 只是 useful trend，不是 absolute identifier。Metallic bond strength 会随 cation charge、ionic radius 与 number of delocalised electrons 改变；mercury 甚至在 room temperature 为 liquid。判断 metallic structure 时，**solid and liquid states 都能 electrical conduction** 是更有辨识度的 evidence。
</div>

### Deducing structure from data

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — evidence-based deduction</span>
**Use all the data together: a low melting/boiling point and no conductivity indicate a simple molecular structure; a high melting point with conductivity only when molten or aqueous indicates a giant ionic lattice; conductivity in both solid and liquid states indicates a giant metallic structure; and a very high melting point with no conductivity usually indicates a giant covalent structure, except graphite.**

来源：〔9701/22 Mar 2020 Q2(b)(ii)；9701/21 & 9701/23 O/N 2020 Q2(e)(i)；9701/22 Mar 2024 Q1(b)(ii)；9701/22 Mar 2025 Q1(a)(iv)；9701/24 O/N 2025 Q1(d)(i)〕
</div>

| Given evidence | Best first deduction | Check before final answer |
|---|---|---|
| low mp/bp, volatile, no conductivity | simple molecular | polar / IMF data 可细分 identity，不改变 structure class |
| high mp, solid non-conductor, molten conductor | giant ionic | aqueous conductivity 只有在 compound dissolves 时才成立 |
| conducts as solid and liquid, malleable | giant metallic | graphite 也导电，但 soft/brittle，不是 metallic |
| very high mp, hard, no conductivity | giant covalent | 先排除 conducting exception graphite |
| very high mp, conducts through layers, soft | graphite-type giant covalent | 必须写 delocalised electrons + layered structure |

<div class="box tip" markdown="1">
<span class="label">DEDUCTION RULE — never use one property alone</span>
只凭 high melting point，无法区分 ionic、metallic 与 giant covalent；只凭 no conductivity，也无法区分 simple molecular、solid ionic 与多数 giant covalent。至少组合两个 independent clues，并分别连接到 **bond strength** 与 **mobile charge carrier** 后再下结论。
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ④／4 — ionic bond is not electron transfer</span>
Electron transfer **forms ions**；the ionic bond is the **electrostatic attraction between oppositely charged ions**。When explaining a lattice property, name attractions between ions—not “electrons were transferred”。
</div>

<div class="box extension" markdown="1">
<span class="label">BEYOND 不考 — graphene and nanotubes</span>
Coursebook 提到 graphene 与 carbon nanotubes，但它们不是 Topic 4 点名要求。若以 unfamiliar structure + data 出题，仍只套相同的 **structure–property logic**；不必花时间背 manufacture 或 uses。
</div>

---

## 常考考点／题型／套路 — Paper 1 + Paper 2

<div class="box exam" markdown="1">
<span class="label">PAPER 1 MCQ TRAPS</span>

**1. Ideal conditions**

- 选 **low pressure + high temperature**：low p 使 particle volume negligible；high T 使 IMF effect insignificant。〔9701/12 M/J 2016 Q4；9701/12 Mar 2023 Q9〕

**2. pV = nRT units**

- 先 convert °C → K；cm³ → m³；kPa → Pa；只有 matched kPa/dm³ pair 可成对保留。
- 涉及 reaction 时先由 balanced equation + limiting reagent 求 gaseous moles，再进 gas equation。

**3. Mᵣ expression**

- 从 n = m/Mᵣ 推得 **Mᵣ = mRT/pV**；volatile-liquid experiment 常把单位换算与这一步合并考。〔9701/13 M/J 2024 Q7〕

**4. C₆₀ classification**

- 不要因都是 carbon allotropes 就归同类：C₆₀ + iodine 是 simple molecular；graphite + diamond 是 giant covalent。〔9701/12 M/J 2019 Q7〕

**5. What is broken on melting?**

- 先写被克服对象：simple molecular 是 **intermolecular forces**；giant covalent 是 **covalent bonds**；ionic 是 **electrostatic attractions between ions**；metallic 是 **attractions between ions and delocalised electrons**。

**6. Conductivity carrier**

- metal / graphite 由 electrons carry charge；molten / aqueous ionic 由 ions carry charge；绝不能写 “atoms carry charge”。

**7. Structure deduction**

- 把 clues 成对使用：high mp + only molten conduction ⟹ ionic；solid conduction + malleability ⟹ metallic；very high mp + no conduction ⟹ giant covalent；low mp + no conduction ⟹ simple molecular。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 2 ROUTINES ｜ 看到问法立刻套</span>

**A. Explain gas pressure**

按因果链写满：collide with walls → momentum change → force on wall → force per unit area = pressure。

**B. Explain real-gas deviation**

分开对应两个 assumption：high pressure → particles close → particle volume significant；low temperature → lower KE → IMF significant。

**C. Calculate gas quantity**

先 balanced equation 求 n → 统一 units → 代 pV = nRT → 最后做 sensible magnitude check。

**D. Explain a melting-point difference**

先 identify both structures → 点名 exact forces / bonds overcome → 比 strength / number / charge density → 比 required energy → conclude mp。

**E. Explain conductivity**

必须同时 name mobile charged particle，并说明它在题给 physical state 中能否移动。

**F. Deduce structure**

quote 两条 data → 各自连接 particle / charge-carrier model → 最后把 structure 与 bonding 分开写清。

**G. Explain solubility**

identify solvent polarity → 比较 new solute–solvent attractions 与 attractions broken；避开 “all ionic soluble / all covalent insoluble” 这类 absolute statement。
</div>

<div class="box tip" markdown="1">
<span class="label">LAST-MINUTE NON-NEGOTIABLES ｜ 本章最后 12 句</span>

1. Gas pressure：collisions with container walls 产生 force / area。
2. Ideal particles：negligible volume + no IMF。
3. Most ideal：high T, low p；两条件解决不同 deviation。
4. 用 R = 8.31 时：p in Pa, V in m³, T in K。
5. **Mᵣ = mRT/pV**，且 Mᵣ unitless。
6. Formula unit 表示 ratio，不一定是 molecule。
7. Ionic melt 靠 mobile ions 导电；solid ions fixed。
8. Simple molecular melting 克服 IMF，不断 covalent bonds。
9. Giant covalent solids 没有 discrete molecules。
10. Graphite：delocalised electrons 导电；layers slide 导致 soft。
11. Metals 在 solid / liquid 都由 mobile delocalised electrons 导电。
12. Deduce structure 必须组合 multiple properties，不能只押一个 clue。
</div>
