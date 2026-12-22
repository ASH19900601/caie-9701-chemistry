# 主题 8　Reaction Kinetics 反应动力学 <span class="sub">CIE AS Chemistry 9701 ｜ 复习笔记 ｜ 考纲 2025–2027 ｜ English-primary, 中文串讲逻辑</span>

<hr class="h1rule">

<div class="box extension" markdown="1">
<span class="label">HOW TO READ THIS NOTE　怎么读</span>
本章只有 7 条 outcome，篇幅集中在真正会丢分的三件事：**rate from gradient**、**Boltzmann distribution**、**catalyst lowers Ea without changing the distribution or ΔH**。不额外堆实验细节。

MS 绿色框来自 2015–2025 CAIE Paper 2 真实 MS 的归并；ChemCollection 数据库本身不改写、不合并。
</div>

---

## 8.1　Rate of reaction and collision theory

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 8.1 ｜ 全部 3 条</span>
**8.1.1** explain and use rate of reaction, frequency of collisions, effective and non-effective collisions

**8.1.2** explain concentration and pressure effects through frequency of effective collisions

**8.1.3** calculate rate from experimental data
</div>

<div class="box standard" markdown="1">
<span class="label">MS + COURSEBOOK 万能背诵方案 ｜ rate and collisions</span>
<s>rate: “change in amount of substance with time”; rate explanation: “frequency of successful collisions / more successful collisions per unit time”.</s>

**Rate of reaction is the change in amount or concentration of a reactant used up or product formed per unit time. An effective / successful collision is a collision that leads to reaction because the colliding particles have energy greater than or equal to the activation energy and the correct orientation; a non-effective collision does not lead to reaction.**

来源：9701/22 M/J 2021 Q3(a)；9701/23 M/J 2016 Q2(b)(ii)；9701/22 M/J 2017 Q3(b)(ii)；orientation 按 syllabus/coursebook 补全。
</div>

**rate = change in amount or concentration / time**

Common units 跟随 measured quantity：mol s⁻¹、mol dm⁻³ s⁻¹、cm³ s⁻¹、g s⁻¹。题目若要求 s⁻¹，必须先把 minutes convert to seconds，不能只改 unit label。

<figure>
<img src="figs/effective_collisions.png" alt="Coursebook diagrams of ineffective and effective molecular collisions">
<figcaption>Figure 8.1 ｜ Energy sufficient 但 orientation wrong 仍是 non-effective；effective collision 必须同时满足 E ≥ Ea 与 correct orientation。（Coursebook p.217）</figcaption>
</figure>

**collision frequency** = total number of collisions per unit time。  
**frequency of effective collisions** = 真正 leads to reaction 的 collisions per unit time；rate explanation 最终要落到这一项。

<div class="box tip" markdown="1">
<span class="label">COLLISION FREQUENCY ≠ FRACTION ABOVE Ea</span>
Increasing concentration 只改变 particles meet 的频率；constant temperature 下 **does not change energy distribution**。Increasing temperature 才会同时改变 collision frequency 与 energy distribution。不要把“more particles”写成“particles have more energy”。
</div>

### Concentration and pressure

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案</span>
<s>“molecules / particles / reacting species are closer together so frequency of collisions increases”; “frequency of effective collisions decreases as concentration ... decreases”.</s>

**Increasing concentration, or increasing the pressure of reacting gases, puts more reacting particles in a given volume / brings them closer together, so collision frequency and the frequency of effective collisions increase; therefore rate increases.**

来源：9701/23 M/J 2018 Q1(c)(i)；9701/22 Mar 2024 Q3(c)(iii)；9701/23 M/J 2025 Q4(a)(iii)。
</div>

<figure>
<img src="figs/concentration_collision.png" alt="Coursebook particle boxes comparing collision frequency at high and low concentration">
<figcaption>Figure 8.2 ｜ Same volume 内 reacting particles 更多 → collisions per unit time 更多 → effective-collision frequency 上升。（Coursebook p.218）</figcaption>
</figure>

Pressure explanation 只适用于 **gases**：compression 减小 volume、提高 number density，使 particles closer。Pressure 本身不提高 particle energy；改变 energy distribution 的是 temperature。

### Calculating rate from graphs

- **average rate** over an interval = secant gradient = Δy / Δt；
- **instantaneous rate** at a time = 该 point 的 tangent gradient；
- **initial rate** = t = 0 处 tangent gradient；
- reactant concentration graph 的 gradient negative；除非题目问该 reactant 的 rate of change，reaction rate 通常报 positive magnitude。

<figure>
<img src="figs/tangent_rate.png" alt="Coursebook worked example drawing a tangent and calculating reaction rate">
<figcaption>Figure 8.3 ｜ 用 large tangent triangle；coordinates 必须取自 tangent 而非 curve，并检查 time-unit conversion。（Coursebook p.214）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS GRAPH LANGUAGE</span>
<s>“as the gradient decreases the rate decreases”; “rate decreases until the reaction stops when gradient = 0”.</s>

**As reactant concentration decreases during the reaction, the frequency of effective collisions decreases; the gradient becomes less steep and the rate decreases. When the graph becomes horizontal, gradient = 0 and the reaction has stopped / no further net change is measured.**

来源：9701/23 M/J 2018 Q1(c)(ii)；9701/22 M/J 2025 Q3(b)(ii)。
</div>

<div class="box tip" markdown="1">
<span class="label">TANGENT CHECK</span>

- tangent 必须在 required point 接触 curve；
- triangle 尽量 large，两个 coordinates 都清楚且落在 tangent 上；
- 做 Δy / Δt 时全程保留 units；
- product graph slopes upward，reactant graph slopes downward；但 reaction-rate magnitude 取 positive。
</div>

---

## 8.2　Activation energy and temperature

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 8.2 ｜ 全部 3 条</span>
**8.2.1** define activation energy, Ea

**8.2.2** sketch and use the Boltzmann distribution to explain the significance of Ea

**8.2.3** explain temperature effects using both Boltzmann distribution and frequency of effective collisions
</div>

<div class="box standard" markdown="1">
<span class="label">MS 原文照录 ｜ activation energy</span>
<s>minimum energy required for a collision to be effective</s>

**Activation energy, Ea, is the minimum energy required for a collision to be effective.**

来源：9701/23 M/J 2025 Q3(b)(ii)。
</div>

### Boltzmann distribution anatomy

- y-axis：number / proportion of particles；
- x-axis：molecular / kinetic energy；
- curve 从 origin 开始，上升到 one peak，再无限 approach energy axis 而不 touch；
- total area under curve = total number of particles；same sample 下保持 constant；
- Ea 右侧 area 表示 particles with **E ≥ Ea**，不是 rate 本身；rate 取决于 effective collisions per unit time。

<figure>
<img src="figs/boltzmann_temperature.png" alt="Coursebook Boltzmann distributions showing activation energy and a higher-temperature curve">
<figcaption>Figure 8.4 ｜ Heating 使 peak lower and shifts right；whole area 不变，但 E ≥ Ea 的 area 明显增大。（Coursebook p.219）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 ｜ higher temperature</span>
<s>“start at origin”; “peak sits below the original”; “peak sits to the right-hand side”; “new line crosses the original once only”; “greater proportion ... energy ≥ Ea”; “frequency of successful collisions increases”.</s>

**At higher temperature, draw a curve starting at the origin with a lower peak to the right of the original, crossing it once beyond the original peak. A greater proportion of particles has E ≥ Ea, so the frequency of effective collisions and the rate increase; particles also move faster, increasing collision frequency.**

来源：9701/22 M/J 2021 Q3(b)(ii)；9701/21 M/J 2025 Q3(a)(i–ii)；9701/22 Mar 2021 Q1(c)(ii)。
</div>

<div class="box tip" markdown="1">
<span class="label">WHAT DOES NOT MOVE?</span>
Same reaction 且 catalyst unchanged 时，temperature change 只改 curve，**Ea stays fixed**，vertical Ea line 不动。Same temperature 下加入 catalyst，则 curve stays fixed，lower Ea line moves left。两种图改动对象正好相反。
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ｜ main temperature effect</span>
SME 有时把 explanation 压成 “particles move faster, so more effective collisions”。Full-credit chain 要分两层：collision frequency 有所上升；更关键的是 **proportion with E ≥ Ea** 大幅增加，因此 frequency of effective collisions 大幅上升。
</div>

---

## 8.3　Catalysis

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 8.3 ｜ 1 outcome, 3 required parts</span>
Explain catalyst / catalysis through **a different mechanism with lower Ea**, the Boltzmann distribution, and pathway diagrams with and without an effective catalyst.
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 ｜ catalyst and catalyst types</span>
<s>“increases rate by providing a different mechanism with a lower activation energy”; “regenerated / not used up / recovered unchanged”; homogeneous: “same phase / state as the reactants”; heterogeneous: “different state / phase to the reactants”.</s>

**A catalyst increases the rate of reaction by providing a different mechanism with a lower activation energy; it is regenerated / not used up at the end of the reaction.**

**A homogeneous catalyst is in the same phase / state as the reactants; a heterogeneous catalyst is in a different phase / state from the reactants.**

来源：9701/22 Mar 2024 Q3(c)(ii)；9701/24 O/N 2025 Q2(c)(i)；9701/22 M/J 2018 Q3(d)(iii)；9701/22 M/J 2023 Q4(c)(v)；9701/21 M/J 2020 Q3(e)(i)；9701/23 O/N 2021 Q4(a)(iv)；9701/21 M/J 2018 Q1(a)(ii)。
</div>

**Catalysis** is the increase in reaction rate brought about by a catalyst.

<figure>
<img src="figs/boltzmann_catalyst.png" alt="Coursebook Boltzmann curve with lower catalysed activation energy and larger reactive area">
<figcaption>Figure 8.5 ｜ Constant temperature 下 distribution unchanged；lowering Ea 把 threshold 左移，使 E ≥ Ea area 增大。（Coursebook p.220）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 ｜ catalyst + Boltzmann</span>
<s>“catalysed Ea shown to left of original”; “greater area / proportion of particles with sufficient energy”; “higher frequency of successful collisions”.</s>

**At the same temperature, the Boltzmann distribution does not change, but the catalyst provides a lower Ea, shown to the left of the original Ea. A greater proportion of particles has E ≥ Ea, so the frequency of effective collisions and the rate increase.**

来源：9701/23 M/J 2016 Q2(b)(iii)；9701/23 M/J 2025 Q3(b)(iii)。
</div>

<figure>
<img src="figs/catalysed_pathway.png" alt="Coursebook reaction pathway diagram comparing catalysed and uncatalysed activation energies">
<figcaption>Figure 8.6 ｜ Reactant / product levels 相同，catalysed peak 更低：Ea changes，但 ΔH 不变。（Coursebook p.218）</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 ｜ pathway diagram</span>
<s>“uncatalysed hump”; “catalysed hump lower than uncatalysed”; “same start energy and finishing energy”.</s>

**Draw the catalysed and uncatalysed pathways from the same reactant energy level to the same product energy level. The catalysed pathway has a lower maximum, so its Ea is lower; ΔH is unchanged because the initial and final energy levels are unchanged.**

来源：9701/21 & 9701/23 O/N 2023 Q3(b)；9701/23 M/J 2024 Q4(d)。
</div>

<div class="box tip" markdown="1">
<span class="label">CATALYST DOES NOT...</span>

- fixed temperature 下不 change Boltzmann distribution；
- 不 give particles more energy；
- 不 change ΔH；
- 不 change equilibrium position、equilibrium yield 或 K；
- 不 permanently disappear：它参与 mechanism steps，但最后 regenerated。
</div>

---

## 常考考点 / 题型 / 套路

<div class="box exam" markdown="1">
<span class="label">PAPER 1 ｜ graph traps</span>

1. Lower temperature 下，在 fixed high energy（如 Ea）处的 y-value 更低；2025 P1 直接考 fixed x 的 particle number（9701/12 Mar 2025 Q1，answer D）。
2. Catalyst 与 concentration 都可 increase rate，**without changing Boltzmann distribution**；temperature 才改变 distribution。9701/12 Mar 2020 Q34 中 only statements 1 and 2 correct（answer B）。
3. Peak 表示 most probable energy，不是 average energy，也不是 activation energy。
4. Same number of particles 时，whole area under curve 保持相同。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 2 ｜ full-mark chains</span>

- concentration / pressure：more particles per volume / closer → collision frequency increases → frequency of effective collisions increases → rate increases；
- temperature：particles move faster → collisions more frequent，**and** greater proportion E ≥ Ea → more effective collisions per unit time → rate increases；
- catalyst：different mechanism → lower Ea → unchanged curve 上 E ≥ Ea area larger → higher effective-collision frequency → faster rate；
- tangent：draw at required point → large triangle → gradient → units → positive rate magnitude。
</div>

### Final QA checklist

- 是否区分 collision frequency 与 frequency of effective collisions？
- 是否写 **E ≥ Ea**，而不是笼统 “more energy”？
- Higher-T curve 是否 start at origin、lower right-shifted peak、且只 cross once？
- Temperature change 时是否 keep Ea fixed？
- Catalyst 情况是否 keep curve fixed、move Ea left？
- 有 catalyst 时 reactant / product levels 是否相同，因此 ΔH unchanged？
- Graph rate 是否来自 required point 的 tangent？

<div class="box extension" markdown="1">
<span class="label">SOURCE AUDIT</span>
考纲：CAIE 9701 syllabus 2025–2027, 8.1.1–8.3.1。课本：Chapter 9 pp.208–224 全部逐页视觉检查；成品采用 pp.214, 217–220 真图。SME：Topic 8 四份笔记全部读取，用作组织与补充并修正碰撞因果混淆。MS：ChemCollection 2015–2025 Paper 2 全 outcome 检索；归并记录见 `C8_ms_harvest.md`，数据库未修改。P1：代表原卷页和答案键已视觉核对。
</div>
