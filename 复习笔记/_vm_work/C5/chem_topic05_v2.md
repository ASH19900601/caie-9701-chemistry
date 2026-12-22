# 主题 5　Chemical Energetics 化学能量学 <span class="sub">CIE AS Chemistry 9701 ｜ 复习笔记 ｜ 考纲 2025–2027 ｜ English-primary, 中文串讲逻辑</span>

<hr class="h1rule">

<div class="box extension" markdown="1">
<span class="label">HOW TO READ THIS NOTE　怎么读这份笔记</span>
正文以英文为主；definition、standard answer、term、formula 一律保留英文，中文只串逻辑和点破陷阱。

- **【SYLLABUS x.x】**：当前考纲明确要求、会考。
- **【MS 万能背诵方案】**：逐份核对 CAIE 2015–2025 Paper 2 官方 MS；同一微知识点的多个版本只在本笔记层合并，尽量沿用原词，只补少量连接词，并列出全部支撑来源。ChemCollection 原数据库保持逐字、不改写、不合并。
- **【CORRECTED】**：SME 的实际错误或易误导表述，按 syllabus、coursebook 与 MS 修正。
- **【TIP / COMMON ERROR】**：P1/P2 高频失分点。
- **【BEYOND 不考】**：超出当前 Topic 5，了解即可。

本主题总主线：先比较 **Hproducts 与 Hreactants** 判断 ΔH sign；能直接测时用 **q = mcΔT**，不能直接测时用 **Hess’s law**，要从 molecular bonds 估算时用 **energy absorbed breaking bonds − energy released making bonds**。
</div>

---

## 5.1　Enthalpy Change, ΔH — 焓变

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 5.1 ｜ 全部 7 条</span>
**5.1.1** exothermic: ΔH negative；endothermic: ΔH positive

**5.1.2** construct and interpret a reaction pathway diagram using **ΔH and activation energy**

**5.1.3** define and use standard conditions, and standard enthalpy changes of **reaction, formation, combustion and neutralisation**

**5.1.4** understand energy transfer through breaking and making bonds

**5.1.5** use bond energies to calculate ΔHᵣ

**5.1.6** understand exact and average bond energies

**5.1.7** calculate experimental enthalpy changes using **q = mcΔT** and **ΔH = −mcΔT/n**
</div>

### Enthalpy, system and surroundings

<div class="box definition" markdown="1">
<span class="label">ENTHALPY CHANGE ｜ 定义与符号</span>
At constant pressure, the enthalpy change of a reaction is the heat energy transferred between the **system** and the **surroundings**：

**ΔH = Hproducts − Hreactants**

- **system** = reacting chemicals，即真正发生 chemical change 的部分；
- **surroundings** = solution, calorimeter, air 等 system 之外吸收或放出 heat 的部分。

Enthalpy change is quoted in **kJ mol⁻¹** for the reaction as written。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — standard enthalpy change of reaction</span>
<s>The heat / energy change, or Hproducts − Hreactants, measured at constant pressure; alternatively, the change when the amounts of reactants shown in an equation react to give products under standard conditions.</s>

**The standard enthalpy change of reaction, ΔHᵣ°, is the heat energy change at constant pressure when the amounts of reactants shown in the chemical equation react to form the products under standard conditions; ΔH = Hproducts − Hreactants.**

来源：〔9701/22 O/N 2015 Q2(a)〕

“per mole” means per **one stoichiometric reaction as written**。If the whole equation is doubled, the quoted ΔH doubles。
</div>

| Type | Energy transfer by system | Relative H levels | Sign of ΔH | Typical observation |
|---|---|---|---:|---|
| **exothermic** | releases heat to surroundings | products lower | negative | surroundings 吸热，temperature rises |
| **endothermic** | absorbs heat from surroundings | products higher | positive | surroundings 放热给 system，temperature falls |

<div class="box tip" markdown="1">
<span class="label">SYSTEM–SURROUNDINGS SIGN ｜ 量热最关键负号</span>
若 solution temperature rises，说明 surroundings gained heat：**qsurroundings > 0**，所以 reacting system must lose heat，**qreaction < 0**，ΔH negative。若 solution temperature falls，则方向完全相反，ΔH positive。

因此 **ΔH = −mcΔT/n** 的 minus sign 不是死记号，而是 system 与 measured surroundings 的 heat flow 方向相反。
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ①／4 — exothermic does not mean spontaneous or fast</span>
SME 把 exothermic 描述成 “thermodynamically possible”，并暗示它通常有较低 activation energy。两者都不能由 ΔH 符号推出：

- spontaneity depends on more than ΔH；
- rate depends on activation energy and mechanism；
- a strongly exothermic reaction may still be extremely slow if Ea is large。
</div>

### Reaction pathway diagrams

<figure>
<img src="figs/pathway_exothermic.png" alt="coursebook reaction pathway diagram for an exothermic reaction with products lower than reactants, showing activation energy and negative enthalpy change">
<figcaption>Figure 5.1a — Exothermic pathway：products lower；Ea 从 reactant level 到 peak；ΔH arrow 向下。（Coursebook Figure 6.3）</figcaption>
</figure>

<figure>
<img src="figs/pathway_endothermic.png" alt="coursebook reaction pathway diagram for an endothermic reaction with products higher than reactants, showing activation energy and positive enthalpy change">
<figcaption>Figure 5.1b — Endothermic pathway：products higher；Ea 从 reactant level 到 peak；ΔH arrow 向上。（Coursebook Figure 6.4）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能作图方案 — one answer covers both signs</span>
**Label the vertical axis enthalpy and the horizontal axis reaction pathway. Draw and label the reactant and product energy levels with one hump. Draw Eₐ vertically from the reactant level to the peak and ΔH vertically from the reactant level to the product level. Products are lower and ΔH is negative for an exothermic reaction; products are higher and ΔH is positive for an endothermic reaction.**

来源：〔9701/21 M/J 2016 Q3(b)(i)；9701/22 Mar 2019 Q2(c)(iii)；9701/22 Mar 2021 Q1(c)(i)；9701/21 M/J 2022 Q1(f)(ii)；9701/22 M/J 2024 Q2(a)〕
</div>

<div class="box definition" markdown="1">
<span class="label">HOW TO READ THE GRAPH</span>

- products 与 reactants 的 vertical gap = **ΔH**；看终点相对起点在上还是在下，决定 sign。
- reactants → peak 的 vertical gap = **forward Eₐ**。
- products → same peak 的 vertical gap = **reverse Eₐ**。
- peak 是 pathway 上的 highest-energy point，不是 product energy。
- ΔH 与 Eₐ 是不同 vertical gaps；ΔH 数值不能推出 hump 高低。
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ②／4 — x-axis is not time</span>
SME pathway wording can be read as energy changing “with time”。The exam axis is **reaction pathway / reaction progress / reaction coordinate**, not time。A taller hump means a larger energy barrier, not that the reaction takes more seconds on the page。
</div>

<div class="box extension" markdown="1">
<span class="label">BEYOND THIS TOPIC — catalyst link</span>
A catalyst 提供 different pathway，使 Eₐ lower；但 reactant / product levels 不变，所以 ΔH unchanged。完整 catalyst diagram 属于 Topic 8；本章先锁死陷阱：**catalyst does not change ΔH**。
</div>

### Standard conditions and standard states

<div class="box definition" markdown="1">
<span class="label">STANDARD CONDITIONS ｜ 考纲指定</span>
For this syllabus，standard conditions 是 **298 K and 101 kPa**，用 superscript **°** 表示。

A substance’s **standard state** is its most stable physical state under standard conditions，例如 C as graphite、Br₂(l)、I₂(s)、H₂O(l)、O₂(g)。Aqueous concentration 若相关要按题给数据明确写出，不能用 ° 自动代替所有 concentration information。
</div>

<div class="box tip" markdown="1">
<span class="label">STATE SYMBOLS ARE PART OF THE DEFINITION</span>
H₂O(l) 与 H₂O(g) 有不同 enthalpy；C(graphite) 与 diamond 也不是同一 standard state。所以 formula 正确但 state symbols 错，仍不是题目要求的 standard formation / combustion equation。
</div>

### Four standard enthalpy definitions

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — formation, ΔHf°</span>
<s>The enthalpy change when one mole of a compound is formed from its elements in their standard states.</s>

**The standard enthalpy change of formation, ΔHf°, is the enthalpy change when one mole of a compound is formed from its constituent elements in their standard states under standard conditions.**

来源：〔9701/21 & 9701/23 O/N 2015 Q2(a)(i)；9701/23 M/J 2017 Q3(a)(i)；9701/22 Mar 2020 Q1(g)(ii)；9701/21 M/J 2020 Q3(a)；9701/22 O/N 2021 Q1(b)；9701/21 & 9701/23 O/N 2023 Q1(e)(i)；9701/24 O/N 2025 Q1(b)(iii)〕
</div>

写 formation equation 时，product 必须是 **exactly one mole** of one compound，reactants 只能是 constituent elements in standard states；为了凑 1 mol product，fractions are allowed：

- H₂(g) + ½O₂(g) → H₂O(l)
- C(s, graphite) + O₂(g) → CO₂(g)
- 2Fe(s) + 3/2 O₂(g) → Fe₂O₃(s)

**ΔHf° of an element in its standard state is zero.** 注意 zero 只属于“element + standard state”这组条件；同元素的 non-standard allotrope / physical state 不为 zero。

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — combustion, ΔHc°</span>
<s>The enthalpy change when one mole of a substance completely burns / reacts in excess oxygen.</s>

**The standard enthalpy change of combustion, ΔHc°, is the enthalpy change when one mole of a substance is completely burned in excess oxygen under standard conditions, with all substances in their standard states.**

来源：〔9701/21 & 9701/23 O/N 2016 Q2(a)(i)；9701/21 & 9701/23 O/N 2019 Q3(b)(ii)；9701/22 M/J 2020 Q3(d)(i)；9701/21 & 9701/23 O/N 2021 Q1(b)(i)〕
</div>

写 combustion equation 时固定检查 **one mole of fuel + excess O₂ + complete-combustion products**，例如：

CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l)

含 C、H 的 substance complete combustion 生成 CO₂ 与 H₂O；别忘了 standard data 中 state symbols 也属于答案。

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — neutralisation, ΔHneut°</span>
<s>The energy change when one mole of water is formed from an aqueous acid and an alkali / aqueous base.</s>

**The standard enthalpy change of neutralisation, ΔHneut°, is the enthalpy change when one mole of water is formed by the reaction of an aqueous acid with an aqueous alkali or base under standard conditions.**

来源：〔9701/21 M/J 2023 Q2(a)；9701/23 M/J 2023 Q3(a)〕
</div>

Strong acid + strong alkali 的共同本质反应是：

**H⁺(aq) + OH⁻(aq) → H₂O(l)**

Weak acid 必须先 ionise / dissociate 才产生 H⁺(aq)，这一步需要 energy，抵消一部分 neutralisation release，因此 measured ΔHneut **less exothermic / less negative**。〔9701/23 M/J 2023 Q3(c)(ii)〕

<div class="box definition" markdown="1">
<span class="label">REACTION, ΔHᵣ° ｜ 与 “one mole” 区分</span>
The standard enthalpy change of reaction refers to **the stoichiometric amounts in the equation as written**。它不要求某一种 substance 恰好 1 mol；“one mole” 条件属于 formation、combustion 与 neutralisation 的特定定义。若整条 equation 乘 2，对应 ΔHᵣ° 也乘 2。
</div>

<div class="box tip" markdown="1">
<span class="label">DEFINITION CHECKLIST ｜ 每个空缺都是一分</span>

- formation：**one mole compound + constituent elements + standard states + standard conditions**；
- combustion：**one mole substance + completely burns / excess oxygen + standard conditions**；
- neutralisation：**one mole water + aqueous acid + aqueous alkali/base + standard conditions**；
- reaction：**amounts shown in equation + constant pressure + standard conditions**。
</div>

### Bond breaking, bond making and bond-energy calculations

<figure>
<img src="figs/bond_break_make.png" alt="coursebook energy diagrams showing endothermic bond breaking followed by exothermic bond formation for exothermic and endothermic reactions">
<figcaption>Figure 5.2 — Bond breaking always absorbs energy；bond forming always releases energy。Overall sign depends on which total is larger。（Coursebook Figure 6.12）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS + SYLLABUS 万能句 — breaking and making bonds</span>
**Bond breaking is endothermic because energy is absorbed to overcome attractions, whereas bond making is exothermic because energy is released when new attractions form. Therefore, ΔHᵣ = ΣE(bonds broken) − ΣE(bonds formed).**

MS 对 bond forming 的原词来源：〔9701/21 M/J 2017 Q2(c)(iii)〕；bond breaking counterpart 与公式来自 syllabus/coursebook。
</div>

<div class="box definition" markdown="1">
<span class="label">EXACT VS AVERAGE BOND ENERGY ｜ 考纲 5.1.6</span>

- An **exact bond energy / bond dissociation enthalpy** is the energy required to break one mole of a specified covalent bond in a specified gaseous molecule。
- An **average bond energy** is the mean energy required to break one mole of the same type of bond in a range of gaseous molecular environments。

All tabulated bond-breaking energies are **positive**。同样写作 C–H，在不同 molecules 中 surrounding atoms 改变 electronic environment，所以 exact values 不同；表中的 average value 是跨多个 environments 的平均。

ChemCollection 在 5.1.6 没有 2015–2025 P2 可背文字卡；这里按 current syllabus + coursebook，不虚标为 MS。
</div>

<div class="box tip" markdown="1">
<span class="label">WHY BOND-ENERGY ΔH IS AN ESTIMATE</span>
Average bond energies 把不同 gaseous molecular environments 平均化；若 reactants / products 不全是 gaseous，intermolecular attractions 与 state changes 也没有完整计入。因此 bond-energy calculation 只能给 estimate，和 experimental standard enthalpy 不完全相同是正常的。
</div>

<div class="box example" markdown="1">
<span class="label">BOND-ENERGY ROUTINE</span>

1. 先画 full displayed structures；只看 molecular formula 无法正确 count bonds。
2. 数清 reactants 中 every bond broken，并乘 coefficient 与 bond energy。
3. 数清 products 中 every bond formed，并乘 coefficient 与 bond energy。
4. 代入 **ΣE(bonds broken) − ΣE(bonds formed)**。
5. 保留 calculated sign 与 unit kJ mol⁻¹。

等价的 balance-sheet method：broken bonds 记 positive，formed bonds 记 negative，再 add all terms。
</div>

<figure>
<img src="figs/ammonia_bond_cycle.png" alt="coursebook Hess cycle and balance table for ammonia synthesis using one nitrogen triple bond, three hydrogen bonds and six nitrogen hydrogen bonds">
<figcaption>Figure 5.3 — N₂ + 3H₂ → 2NH₃：break 1 N≡N + 3 H–H；form 6 N–H。Coefficients multiply bond counts。（Coursebook Figure 6.14）</figcaption>
</figure>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — N₂(g) + 3H₂(g) → 2NH₃(g)</span>
Given E(N≡N) = 945, E(H–H) = 436 and E(N–H) = 391 kJ mol⁻¹：

- bonds broken = 945 + 3(436) = **2253 kJ mol⁻¹**；
- bonds formed = 6(391) = **2346 kJ mol⁻¹**；
- **ΔHᵣ = 2253 − 2346 = −93 kJ mol⁻¹**。

这里形成 six N–H bonds，是因为 coefficient 2 表示 two NH₃ molecules，而 each NH₃ contains three N–H bonds；最常漏掉的是 coefficient 对 bond count 的倍乘。
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON BOND-COUNT ERRORS</span>

- Double / triple bond 用自己的 tabulated value；C=C 不能当 two C–C single bonds。
- Coefficients 表示 molecule 数，也必须倍乘其中的 bonds。
- 不要凭感觉交换 subtraction；固定写 **broken − formed**。
- Bond energies 指 **covalent bonds within gaseous molecules**，不是 molecules 之间的 intermolecular forces。
</div>

### Experimental enthalpy changes: calorimetry

<figure>
<img src="figs/calorimeter.png" alt="coursebook diagram of a polystyrene cup calorimeter with lid, thermometer and reaction mixture">
<figcaption>Figure 5.4 — Polystyrene-cup calorimeter：lid and insulation reduce heat exchange；thermometer measures the solution, which is surroundings relative to the reacting chemicals。（Coursebook Figure 6.5）</figcaption>
</figure>

<div class="box definition" markdown="1">
<span class="label">TWO EQUATIONS, ONE SIGN LOGIC</span>
Measured liquid 得到或失去的 heat：

**qsolution = mcΔT**

Reacting system 的 heat 方向相反，再除以 defined amount 得 molar enthalpy：

**qreaction = −qsolution**　and　**ΔH = −mcΔT / n**

where m in g，c in J g⁻¹ K⁻¹，ΔT in K or °C，q in J；n 必须对应 definition 中的 reaction event。最后 divide by 1000 才得到 kJ mol⁻¹。
</div>

<div class="box example" markdown="1">
<span class="label">CALORIMETRY ROUTINE ｜ 六步</span>

1. 求 **ΔT = final / maximum temperature − initial temperature**。
2. 求 solution 的 total m；若 density = 1.00 g cm⁻³，total volume in cm³ 数值即 mass in g。
3. 用 qsolution = mcΔT，先得到 J。
4. 由 concentration × volume 求 moles，并 identify limiting reagent。
5. 依 definition 选择 n：moles burned、moles water formed 或 moles of reaction。
6. 用 ΔH = −qsolution/n，并 convert J → kJ。
</div>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — neutralisation</span>
50.0 cm³ of 1.00 mol dm⁻³ HCl is mixed with 50.0 cm³ of 1.00 mol dm⁻³ NaOH. Temperature rises by 6.80 °C. Assume density 1.00 g cm⁻³ and c = 4.18 J g⁻¹ K⁻¹。

- total mass = 100.0 g；
- qsolution = 100.0 × 4.18 × 6.80 = **2842 J**；
- n(H₂O formed) = 0.0500 mol；
- **ΔHneut = −2842 / 0.0500 / 1000 = −56.8 kJ mol⁻¹**。

qsolution 对应被加热的 **total solution mass**，不是只取其中 50.0 g reagent；而 denominator n 取 H₂O formed，两者不要混用。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — why measured |ΔHc| is too small</span>
**The experimental value may have too small a magnitude because heat is lost to the surroundings and the apparatus, combustion may be incomplete, some volatile fuel may evaporate, the fuel may be impure, and not all of the energy released is transferred as heat to the water or solution.**

来源：〔9701/21 & 9701/23 O/N 2016 Q2(b)(iii)〕

按装置选相关项：acid–alkali cup experiment 不要写 incomplete combustion 或 fuel evaporation。
</div>

<div class="box tip" markdown="1">
<span class="label">DIRECTION OF EXPERIMENTAL ERROR</span>
Exothermic experiment 若 heat lost to external surroundings：measured ΔT smaller → calculated q smaller → |ΔH| too small，也就是比 true value **less negative**。Endothermic experiment 若从 surroundings 吸回 heat，则 observed cooling 变小，positive |ΔH| 同样被低估。
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ③／4 — ΔH is not “the temperature change”</span>
Temperature change 只是 experimental observation；enthalpy change 是每个 stoichiometric amount 的 energy change。同一 reaction 改变 mass、concentration 或 insulation 会得到不同 ΔT，但其 standard molar ΔH 不因此改变。
</div>

---

## 5.2　Hess’s Law — 赫斯定律与能量循环

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 5.2 ｜ 全部 2 条</span>
**5.2.1** apply Hess’s law to construct simple energy cycles

**5.2.2** calculate with cycles and relevant energy terms, including enthalpy changes not found directly and use of bond-energy data
</div>

<div class="box definition" markdown="1">
<span class="label">HESS’S LAW ｜ SYLLABUS / COURSEBOOK WORDING</span>
**Hess’s law states that the total enthalpy change of a reaction is independent of the route taken, provided the initial and final states and conditions are the same.**

Enthalpy is a **state function**：只要 initial / final states 与 conditions 相同，total ΔH 只看起点终点，与中间 route 无关。因此不能直接测的 reaction 可改走由 known ΔH 组成的 indirect route。

ChemCollection 在 5.2.1 和 5.2.2 没有 2015–2025 P2 可背文字卡；本节不会把 coursebook wording 冒充 MS 原文。
</div>

<figure>
<img src="figs/hess_formation.png" alt="coursebook Hess cycle with elements below and arrows from elements to reactants and products, with the reaction arrow from reactants to products">
<figcaption>Figure 5.5 — Formation cycle：reactants and products both connect to the same elements。Follow arrow directions rather than memorising plus/minus blindly。（Coursebook Figure 6.8）</figcaption>
</figure>

<div class="box definition" markdown="1">
<span class="label">THREE ALGEBRA RULES</span>

1. Reverse an equation ⟹ ΔH 同时 reverse sign。
2. Equation 乘 x ⟹ ΔH 也乘 x。
3. Add equations ⟹ add their ΔH values；两边完全相同的 species 才可 cancel。

运算前保留 every state symbol；formula 相同但 physical state 不同，不能 cancel。
</div>

### Hess cycles using formation data

<div class="box definition" markdown="1">
<span class="label">FORMATION SHORTCUT</span>
For a reaction under standard conditions：

**ΔHᵣ° = ΣνΔHf°(products) − ΣνΔHf°(reactants)**

ν 是 stoichiometric coefficient，必须一起倍乘。Elements in standard states 的 ΔHf° = 0，但构造 balanced equation 时仍要写出，不能因数值为 zero 就漏 species。
</div>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — thermal decomposition of NaHCO₃</span>
2NaHCO₃(s) → Na₂CO₃(s) + CO₂(g) + H₂O(l)

Given ΔHf° / kJ mol⁻¹：NaHCO₃ = −950.8；Na₂CO₃ = −1130.7；CO₂ = −393.5；H₂O(l) = −285.8。

- products = −1130.7 − 393.5 − 285.8 = **−1810.0**；
- reactants = 2(−950.8) = **−1901.6**；
- **ΔHᵣ° = −1810.0 − (−1901.6) = +91.6 kJ mol⁻¹**。

最后做 chemistry check：products total enthalpy 较高，所以 positive sign 对应 endothermic decomposition，和结果一致。
</div>

### Hess cycles using combustion data

<figure>
<img src="figs/hess_combustion.png" alt="coursebook Hess cycle in which elements plus oxygen and the compound plus oxygen both combust to common combustion products">
<figcaption>Figure 5.6 — Combustion cycle：both upper routes go down to the same complete-combustion products。（Coursebook Figure 6.10）</figcaption>
</figure>

<div class="box definition" markdown="1">
<span class="label">COMBUSTION SHORTCUT</span>
当 cycle 两侧都 complete combustion 到相同 products 时：

**ΔHᵣ° = ΣνΔHc°(reactants) − ΣνΔHc°(products)**

这是 “reactants − products”，与 formation shortcut 顺序相反。最稳方法仍是画共同终点 cycle 并沿箭头走。
</div>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — ΔHf° of ethane from combustion data</span>
Target：2C(s) + 3H₂(g) → C₂H₆(g)

Given ΔHc° / kJ mol⁻¹：C = −393.5；H₂ = −285.8；C₂H₆ = −1559.7。

两侧都 combust 到共同终点 2CO₂ + 3H₂O，因此两条 routes 的 total ΔH 相等：

**ΔHf° + (−1559.7) = 2(−393.5) + 3(−285.8)**

so **ΔHf° = −1644.4 + 1559.7 = −84.7 kJ mol⁻¹**。
</div>

### Hess cycle using bond energies

<div class="box definition" markdown="1">
<span class="label">COMMON INTERMEDIATE = GASEOUS ATOMS</span>
用 bond energies 时，把 indirect route 统一拆成：

reactant molecules → **separated gaseous atoms** → product molecules

第一段 breaks all reactant bonds，吸收 energy，所以 positive；第二段 forms all product bonds，释放 energy，所以 negative。因此：

**ΔHᵣ = ΣE(bonds broken) − ΣE(bonds formed)**。
</div>

Figure 5.3 的 ammonia cycle 只是把这条 Hess route 画出来；algebra method 与 bond-count method 是同一个 energy balance，不是两套 laws。

<div class="box tip" markdown="1">
<span class="label">HESS CYCLE CHECKLIST ｜ 交卷前 15 秒</span>

1. Target equation 是否 balanced，state symbols 是否 correct？
2. 每条 data equation 与 ΔH 是否都乘 required coefficient？
3. Reversed arrow 是否同步 sign change？
4. 两条 routes 是否有 exactly the same start and finish？
5. 是否只 cancel identical intermediate species？
6. Final sign 是否与 diagram 的 energy direction 一致？
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ④／4 — do not memorise a sign without identifying data type</span>
**Formation data** 用 “products − reactants”；到共同 products 的 standard **combustion cycle** 用 “reactants − products”；**bond energies** 用 “broken − formed”。把三句混成一个无标签 mnemonic 最容易 sign error；route 稍陌生就 draw the cycle 并沿 arrows 走。
</div>

---

## 常考考点／题型／套路 — Paper 1 + Paper 2

<div class="box exam" markdown="1">
<span class="label">PAPER 1 MCQ TRAPS</span>

**1. Sign and energy levels**

- products lower ⟹ exothermic / ΔH negative；products higher ⟹ endothermic / ΔH positive。
- Ea 从 reactants → peak；不是 y-axis → peak，也不是 products → peak，除非题目问 reverse Ea。

**2. Formation equation**

- 必须由 elements in standard states 形成 exactly **one mole of one compound**；fractions allowed，state symbols 也参与判分。H₂ + ½O₂ → H₂O(l) is valid。〔9701/12 Mar 2018 Q8〕

**3. Standard-state zero**

- ΔHf° = 0 只适用于 element in its standard state；O(g)、diamond、H₂O 都不满足整组条件。

**4. Calorimetry denominator**

- q 用 total heated / cooled mass；n 用 limiting reagent 或 definition 指定的 moles water / fuel；最后 J ÷ 1000。

**5. Bond count**

- 先画 displayed structure；bond count 乘 stoichiometric coefficients；double bond 不是 two single bonds。

**6. Hess arithmetic**

- 先认 data type：formation = products − reactants；combustion = reactants − products；reverse equation 必须 flip sign。

**7. Exact vs average**

- same bond type 在不同 molecular environments 有不同 exact values；使用 average values，所以 calculated ΔH 只是 approximate。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 2 ROUTINES ｜ 看到问法立刻套</span>

**A. Define a standard enthalpy change**

先写 “the enthalpy change when ...” → 补 one mole 或 equation amounts → standard states / conditions → 点名 exact reactants（elements、O₂、aqueous acid/base）。

**B. Draw a pathway diagram**

axes → labelled reactant / product levels → hump → Ea 从 reactants 到 peak → ΔH 从 reactants 到 products → 检查 sign / direction。

**C. Calculate from bond energies**

displayed structures → count bonds × coefficients → Σ broken − Σ formed → 保留 sign + kJ mol⁻¹。

**D. Calculate from calorimetry**

ΔT → total m → q = mcΔT → moles of limiting / defined species → system 的 negative sign → J to kJ。

**E. Explain experimental discrepancy**

先 state 与装置相关的 cause → 写 smaller measured ΔT / q → conclude |ΔH| too small；exothermic 时即 less negative。

**F. Construct a Hess cycle**

target reactants / products 放 top → formation 用 common elements、combustion 用 common products 放 below → arrows 标 coefficient-adjusted data → 沿 route 处理 signs。

**G. Weak-acid neutralisation**

weak acid ionise / dissociate 需要 energy → 抵消部分 released energy → ΔHneut less negative。
</div>

<div class="box tip" markdown="1">
<span class="label">LAST-MINUTE NON-NEGOTIABLES ｜ 本章最后 12 句</span>

1. **ΔH = Hproducts − Hreactants**。
2. Exothermic：negative；endothermic：positive。
3. Pathway x-axis 是 reaction progress，不是 time。
4. Ea：reactant level → peak；ΔH：reactant → product level。
5. Standard conditions：298 K + 101 kPa。
6. Formation：elements in standard states → exactly one mole compound。
7. Combustion：exactly one mole substance 完全燃烧于 excess O₂。
8. Neutralisation：aqueous acid + base 形成 exactly one mole H₂O。
9. Bond breaking absorbs；bond forming releases。
10. Bond energy：**broken − formed**。
11. Calorimetry：**qreaction = −mcΔT**，并 convert J → kJ。
12. Hess：reverse arrow flips sign；multiply equation multiplies ΔH。
</div>
