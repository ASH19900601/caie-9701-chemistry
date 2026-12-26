# 9701 化学笔记项目统一交接文档

[下载交接 PDF（历史快照）](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/9701-%E5%8C%96%E5%AD%A6%E7%AC%94%E8%AE%B0%E9%A1%B9%E7%9B%AE%E7%BB%9F%E4%B8%80%E4%BA%A4%E6%8E%A5%E6%96%87%E6%A1%A3.pdf)  ·  [README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/README.md)

## 最新交付　Reaction Atlas 有机反应网络

[公开站点](https://reaction-atlas-9701.cjw19900601.chatgpt.site) 已通过 Sites 发布。iPad 用户优先使用这个链接，无需下载或登录。网站由同版离线 HTML 构建，92 张图片按需加载。流程见 [网页版维护说明](复习笔记/_vm_work/reaction-map/README.md#网页版维护)。更新时复用现有站点，保留网址、公开权限和离线入口。推送主库后还需单独更新 Sites，并确认公开网址可匿名访问。

[离线 HTML](复习笔记/9701_Reaction_Map.html) · [ZIP](复习笔记/9701_Reaction_Map.zip) · [源码、范围与复现](复习笔记/_vm_work/reaction-map/) · [P2 / MS 核查](复习笔记/_vm_work/reaction-map/evidence.md)

以 main 的 c867ae9 为底稿。考纲 pp.29–38、T13–22 全部 65 页及 8 个交叉页内嵌。未修改 PDF。含 26 个节点、47 条转换（38 基础、9 引申）、74 个方法记录、11 项独立检验。路径按具体结构衔接，82 个例子、164 个步骤，保留需另加的底物及位置限制。默认只显示核心图。沿用笔记选取的独立 P2 计数，T21 p.1 bromine water 同类答案未全部列入，见核查文档。依据既有逐题分析和索引，未重做全部试卷。

用户反馈旧图多条线缠绕。本次重排保留 `cfb77f2` 的全部化学数据和原图。总览的卡片使用固定出入点，平行反应分开走线，C=C cleavage 的多个可能产物在 Alkene 旁展开查看。点物质进入左右分列的「只看相关」，点箭头进入「单步反应」，合成路径用具体结构逐步显示，均可切换「全图位置」。总览必须在点开详情前直接显示每条反应箭头的英文 reaction type，连同筛选后和引申部分都要保留。可切换「试剂提示」或「隐藏」，自测时自动隐藏。灰色虚线表示 Alcohol 分类。Nucleophile 和 electrophile 是反应物角色。后续调整布局需同时检查线与线之间的交叉、间距、卡片与标签的遮挡，以及触摸后新面板误触。验收脚本和截图见 [使用说明](复习笔记/_vm_work/reaction-map/README.md)。

后续须从 reaction-map 目录的 Python 数据与 JS 源文件改动并重新构建，原文按 PDF 页内行号取用。变更源稿后重新核对每条引用、结构图和条件。验证 HTML 与 ZIP 中的文件一致。保留原有交接要求。用户本次对子代理的许可仅限本项目。

## 最新要求　有机化学术语用英文

所有单元均适用。标题、表格、图注、命名例题、跨章例子及中文解释中，化合物名称、functional groups、substituents、反应名称、mechanisms 和 isomerism 的具体类别都直接写英文。保留原有化学式与上下标。中文解释条件、原因、例外和易错点。用 primary alcohol、secondary alcohol、tertiary alcohol、aldehyde、ketone、carboxylic acid、ester 等表达。区分 functional group 和化合物类别，例如 –OH 是 hydroxyl group，含 –COOH 的结构不据此另计 alcohol。英文得分句和出处仍按后文规定执行。

本次以主库 main 的 `052559a` 为起点，核查 22 份 PDF。主题 13–22 共 65 页，连同主题 1、2、3、11 的相关例子一并更新。其余主题 4–10、12 的 PDF 保持原样。中文文件名保留，正式入口见 [README 的单元导航](README.md#单元导航)。逐题分析和原始资料是研究记录，保留原题、历史批注和检索标签。使用已有题库索引及跨章留痕核对作答点和出处，本次没有重新独立做整套原卷，不推算覆盖率。

- 主题 1–3 有 [HTML 导出说明](复习笔记/_vm_work/early-pdf/README.md)。主题 2 来自历史分支的 v1，已补入主库，仍按旧稿体例整理。早期记录中的「主题 2 待整合」已过时。
- 主题 11、13 在可编辑稿中更新中英混排行，同步重定位 [MS 标记](复习笔记/_vm_work/MS/README.md)。主题 14 保留用户上传的 13 页、图和表格，使用 [文字对照稿与重建脚本](复习笔记/_vm_work/C14/README.md) 编辑。原版没有逐点 MS 角标，本次没有增添新评分主张。
- 主题 15–22 通过各组的 Cxx.py 和 render.py 生成，逐题页页尾绑定成稿摘要。文字作答点、独立卷数与证据编号沿用原记录。
- 主题 17–22 的 156 个小标题继续标「基础」或「引申」，分别 82 和 74 个。「基础」讲新知识本身，「引申」用已有知识解题，与难度无关。例如主题 22 第 2 页的 Compare spectra 是将已有吸收峰知识用于反应前后对照，保留「引申」。
- [主题 13–22 合订版](复习笔记/9701_T13-T22.pdf) 按章节与原页目录设置书签，正文与各章独立 PDF 一致。更新任一组成章节后，运行 `python3 复习笔记/_vm_work/_tools/combine_organic.py` 重新合并，或加 `--check` 比对已保存的合订版。
- 更新后运行各章原检查，并用 [术语检查](复习笔记/_vm_work/_tools/check_organic_terms.py) 查找剩余中文专名。检查器只辅助查漏，仍须结合上下文判断，并检查排版、符号和图形。

以下各次更新记录与旧说明如有冲突，以本节和用户最新意见为准。

## 续接更新　AS 主题 20–22

主题 20 聚合反应沿用原 4 页稿，补充聚丙烯连续两个单元的图和主链计数示例。主题 21 有机合成重编为 4 页，主题 22 分析技术重编为 5 页。三章按现行考纲第 37、38、90 页整理。21 重点是多官能团鉴别、路线逆推、试剂条件和副产物。22 用五张谱图说明红外、同位素、分子与碎片离子，另列相邻峰计算和氯溴峰组。

三章正文有 65 个文字作答点，46 个有直接 P2 依据，9 个取自 SME、10 个取自课本，无自拟文字答案。按用户指示沿用逐题索引与跨章留痕。主库原标签 306 个题号，加上跨章补查去重后共 481 个。2026 年另列 28 条，不纳入 2015–2025 年 MS 上标。主题 22 逐题页修正了 s22_12/Q40 和 w20_21/Q3(c)(v) 的旧摘要。已检查成品、标记、页码、索引及补充题例，未用最终 PDF 独立重做所有原卷，不能据此报告答题覆盖率。

[三章下载入口、逐题分析、文字题出处、可编辑源稿和重建说明](复习笔记/_vm_work/organic21-22/README.md)。主题 20 源稿及补充索引仍在 [organic18-20](复习笔记/_vm_work/organic18-20/)。主库待整合栏仅余主题 2。最新进度以本 Markdown 为准。

## 续接更新　主题 18–20 修订稿

主题 18 羧酸及衍生物、19 含氮有机物、20 聚合反应已按现行 AS 考纲修订为 6、4、4 页。正文 58 个文字作答点中，28 个有直接 P2 评分依据，19 个采用 SME，11 个采用课本。按用户指定沿用索引及既有留痕，主库原标签与跨章补查合并含 660 个不同题号。2026 年另列 26 条，不计入 2015–2025 年角标。

m25_12/Q38 按实验式修正旧摘要。s24_23/Q5(d)(i) 评分图空白，题面推导单独注明。s26_24/Q5(b)(ii) 按题干只答难生物降解。已检查成品及索引，未做第 07 节要求的全部原卷独立答卷复核，无实测覆盖率。

[三章下载入口、可编辑稿与核查说明](复习笔记/_vm_work/organic18-20/README.md) · [2026 年增补](复习笔记/_vm_work/organic18-20/2026.tsv)。该轮结束时待整合的主题 21、22 已在上方更新。旧版交接 PDF 保留为历史快照，最新进度以本 Markdown 为准。

## 续接更新　主题 15–17 修订稿

用户补充的长期标准是让学生只凭正文、题给条件和基础方法完成大部分真题。复合题须覆盖本章承担的全部知识和得分步骤。未列入现行 AS 考纲的知识不纳入背诵正文。用户允许查已有索引和留痕，未做的独立复核必须如实区分。

主题 14 为用户提供的 13 页 PDF。主题 15、16、17 已按现行考纲改写为 6、6、5 页。各章含可编辑源稿、文字题出处和逐题索引。80 处角标中 53 处有直接 MS，26 处依据 SME，1 处依据课本。主库原标签及跨章补查合计 943 个不同题号。2026 年增补另列，未计入角标。已做索引核查与成品检查，未完成第 07 节逐份原卷独立作答复核。请勿据索引数量推断答题覆盖率。

[修订说明、各章入口、例外与重建方法](复习笔记/_vm_work/organic15-17/README.md) · [2026 年增补核对](复习笔记/_vm_work/organic15-17/2026.tsv)。本次进度以本 Markdown 为准，历史交接 PDF 保留原快照。

## 续接更新　主题 9–13 及后续各章的文字题来源

以下是用户最新的长期要求。与后文历史记录冲突时，以此处为准。

- **先取材再写。** 定义、文字作答、现象描述、趋势和解释必须查 MS、SME 和课本，包括教材附录和术语表。找到任一直接依据，就采用原有得分用语并标出处，保留对象、条件、限定词和例外。译文和压缩句必须忠于原意。补充的推理另核。考纲用来界定范围。
- **只有三种资料都没有才可自拟。** 自拟必须明标，留存查证范围及缺少什么。尚未查完时记待核，禁止跳过查证。旧稿中未找到直接依据的句子按自拟处理，无法据此判断原作者。相关原理不等于完整表述的直接凭据。新发现直接依据时更新标签。
- **只标文字回答。** 方法、计算、命名和计数步骤、检验流程、结构式、官能团结构表、单列的物性数据、反应式等均不加角标，也不加无 MS。如果另有需要文字作答的解释，只标该解释。要区分物质本身的颜色和反应中的颜色变化。
- **按卷计数。** MS³ 代表三份独立 P2 评分文件明确支持同一点。同卷多问及补页只计一份。无直接 MS 时标 SME 无 MS、课本 无 MS 或自拟 无 MS。P1 字母、单纯画图或写名称、单列方程式、题干预填、撤题、重复题和空白评分不计。不能将写出 chain 的分算给链异构的定义。
- **本轮核查。** 按用户指示查已有 2015–2025 年主库索引、逐题记录和跨章留痕，另查课本及 SME。按索引复核，没有重新手工逐题回卷。原 15 处自拟另查了 2026 年补充卷，补充卷不计入 2015–2025 年角标。历史未决项目仍保持原状态。后续新编内容按最新要求进行最终复核。

**主题 9–13。** 五章共 39 页、392 处文字题标记。主依据为 MS 的有 277 处，SME 57 处，课本 43 处。15 处仍含没有直接依据的内容，标自拟。主题 12 采用已迁入主库的历史 v3。13 已有正式稿。主题 14–17 的进度见本页开头。

[原 15 处逐项复核](复习笔记/_vm_work/MS/原15处自拟复核.md)。其中 3 处拆出有直接依据的内容。主题 10 第 2 页的白色 MgO 和主题 13 第 10 页的断键耗能标课本，主题 10 第 4 页硝酸盐放出棕色气体标 MS³。保留另外的推理或限定，不用较弱的概括替代。新增的是 3 个分句角标，涉及的试卷此前已有收录。

[五章文字题来源核查](复习笔记/主题9-13_文字题来源核查.html) · [逐章出处、编辑和验证](复习笔记/_vm_work/MS/README.md)

<a id="s01"></a>

## 01　9701 化学笔记项目交接

CAIE AS Chemistry   /   2025–2027 考纲   /   主题 1–22   /   交接快照 2026 年 12 月 23 日

> **接手目标**
>
> 学生只看背诵稿，就能根据设问写出英文得分点、解释原因、完成图或计算。编者逐题读完真题和评分标准，筛出换一道题仍有用的知识。题目与依据保存在独立文件里。

### 第一次接手，按这个顺序做

| 项目 | 说明 |
| --- | --- |
| 先确认任务 | 只做当次指定的章节或修改。若只要求熟悉项目，先读资料并说明进度。没有指定下一章时，保留当前成稿，不自行替换。 |
| 先读现行版 | 打开 [ASH19900601/caie-9701-chemistry](https://github.com/ASH19900601/caie-9701-chemistry/tree/main) 的 main。读根目录 AI交接.md（本文同版）和 [README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/README.md)，再按第 02 节找历史资料。 |
| 看成品再写 | 读修订后的氮与硫，再看主题 9、10、11、13 的 PDF 与逐题分析。先分清学生背什么、编者查什么，再按目标章读考纲、教材、讲义和全部相关题。 |
| 交付前再做题 | 每次制作或修改后都要打开最终 PDF，逐题对照 P1、P2 及相关跨章题的原题、答案和 MS。发现缺口就补，导出后再逐题检查。成品验证后推送 GitHub 并回读。 |

### 按任务跳转

| 接手环节 | 先读 | 再查 |
| --- | --- | --- |
| 恢复上下文 | [02   仓库、分支与必读路径](#s02) | [03   用户要求与批注裁决](#s03) |
| 编写正文 | [04   一节怎样写到够分](#s04) | [05   四组改写与反例](#s05) |
| 查题与验收 | [06   取题、读题与证据](#s06) | [07   用最终 PDF 逐题复核](#s07) |
| 复盘已做章节 | [08   主题 9、10 的漏项](#s08) | [09   主题 11、12 的教训](#s09) |
| 选择目标章节 | [10   22 章资料与进度](#s10) | [11   主题 13–22 改写路线](#s11) |
| 生成与交接 | [12   源稿、生成与旧版风险](#s12) | [13   交付、续接与启动词](#s13) |

> **这份文档的边界**
>
> 依据现存对话要求、六份批注、旧交接文档、原分析报告、各版成稿与复核记录合并。旧会话逐字记录未完整找回。下文把明确要求、历史判断和操作建议分开，后续以用户最新指示和实际文件为准。

<a id="s02"></a>

## 02　两个仓库，四条分支

主仓库用于续写与交付。历史仓库保留改稿依据、旧样稿和补充题册。PDF 中蓝色文字可点击。

### 01   先打开主仓库，确认最新提交

[ASH19900601/caie-9701-chemistry](https://github.com/ASH19900601/caie-9701-chemistry/tree/main)    ·    main    ·    本次整合前的基准为 [fd2d735c](https://github.com/ASH19900601/caie-9701-chemistry/commit/fd2d735c44905e8ff833848dc93163b49db41150)。新会话先检查 main 的最新提交和文件改动，避免把快照覆盖到较新的版本。

| 项目 | 说明 |
| --- | --- |
| 根目录 | [AI交接.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/AI%E4%BA%A4%E6%8E%A5.md) 与 [README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/README.md)。后者的单元导航直接链接考纲页、教材分卷、讲义、分章题表、P1、P2 和现有成品。 |
| 标准与样稿 | 在复习笔记/ 读 [9701-背诵笔记批注分析与第13-22章改稿建议.pdf](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/9701-%E8%83%8C%E8%AF%B5%E7%AC%94%E8%AE%B0%E6%89%B9%E6%B3%A8%E5%88%86%E6%9E%90%E4%B8%8E%E7%AC%AC13-22%E7%AB%A0%E6%94%B9%E7%A8%BF%E5%BB%BA%E8%AE%AE.pdf)。再读 [主题11_第17族.pdf](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9811_%E7%AC%AC17%E6%97%8F.pdf)、[_vm_work/C11/README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C11/README.md)、[_vm_work/coverage09-10/README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/coverage09-10/README.md) 和 [主题13_有机化学基础.pdf](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9813_%E6%9C%89%E6%9C%BA%E5%8C%96%E5%AD%A6%E5%9F%BA%E7%A1%80.pdf)。 |
| 资料与题库 | [2025–2027 考纲原件](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/664563-2025-2027-syllabus%20%281%29.pdf)、[教材/README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/README.md)、讲义检索/Tnn.md、[题库说明](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/README.md)、[考法对照](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/%E8%80%83%E6%B3%95%E5%AF%B9%E7%85%A7.md)、[校勘说明](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/%E6%A0%A1%E5%8B%98%E8%AF%B4%E6%98%8E.md)。nn 是两位章号，例如 09。 |
| 目标章 | 打开逐题阅读/Tnn/P1.md 和 P2.md，复习笔记/_vm_work/Cn/ 是编辑目录，n 不补零。先核对本章 README、当前 PDF 和逐题文件。 |

### 02   再按分支进入历史仓库

[Origami0410/Chem](https://github.com/Origami0410/Chem/tree/claude/quirky-pascal-f8xufk)    ·    化学历史分支为 claude/quirky-pascal-f8xufk。默认分支 unit1 是计算机资料。若工具默认读取 unit1，请显式传入分支名或化学快照 [8bb689da](https://github.com/Origami0410/Chem/commit/8bb689dadcb0acc96079cccb62917be0901ce9cb)。

| 项目 | 说明 |
| --- | --- |
| 历史分支必读 | 在 [复习笔记/](https://github.com/Origami0410/Chem/tree/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0) 读 [分析报告_无机笔记问题.md](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E5%88%86%E6%9E%90%E6%8A%A5%E5%91%8A_%E6%97%A0%E6%9C%BA%E7%AC%94%E8%AE%B0%E9%97%AE%E9%A2%98.md)、[主题12_氮与硫.pdf](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9812_%E6%B0%AE%E4%B8%8E%E7%A1%AB.pdf)、[主题12_逐题分析.md](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9812_%E9%80%90%E9%A2%98%E5%88%86%E6%9E%90.md) 和 [_vm_work/C12/src_v3.txt](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C12/src_v3.txt)。逐框依据在 [_vm_work/审计/无机笔记_逐框去留.tsv](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/%E5%AE%A1%E8%AE%A1/%E6%97%A0%E6%9C%BA%E7%AC%94%E8%AE%B0_%E9%80%90%E6%A1%86%E5%8E%BB%E7%95%99.tsv)。 |
| 补查 P1 时使用 | [claude/pensive-newton-xu8g8s](https://github.com/Origami0410/Chem/tree/claude/pensive-newton-xu8g8s/chem9701_p1)  ·  0dda30aa<br>chem9701_p1/ 下读 README.md、question_index.csv、分类题册和原卷包。 |
| 补查 P2 时使用 | [claude/skill-review-3omjs4](https://github.com/Origami0410/Chem/tree/claude/skill-review-3omjs4/9701_P2_SQ)  ·  eece80ee<br>9701_P2_SQ/README.md 及 deliverables/ 下配套的题册与评分册。 |

若历史资料暂不可读，先按本文第 03–05 节掌握批注规则，再读主库现行样稿。新旧资料冲突时，学生的后续反馈决定写法，最新仓库文件决定进度，旧版的页数、章末专题、勘误框和正文附题号等要求不沿用。

> **年份与权限**
>
> 两套补充题册标为 2020–2026。2026 增补独立列卷别、缺页和核查结果。若有缺件，先用可访问资料推进，说明具体缺失路径及影响。不要要求学生重述已有原则，也不要把未读资料记作已核。

<a id="s03"></a>

## 03　怎样读懂学生的批注

最新明确要求优先。考纲决定考查边界，原题与评分页决定这道题怎样给分，批注决定怎样选材和呈现。

### 明确要求    /    长期沿用

| 项目 | 说明 |
| --- | --- |
| 手写编号 | 只有手写罗马数字、汉字数字或阿拉伯数字编号处，才当作学生明确选中的背诵内容。打叉排除，未编号默认忽略。星号、勾、圈、下划线与印刷序号均不能代替手写编号。 |
| 如何处理空白 | 上述规则用来读旧批注。新章仍须逐项核对考纲与教材关键词。旧稿漏掉的定义或评分条件，要按证据重新写，不能把整段被叉掉的旧文字搬回来。 |
| 研究与成品分开 | 逐题读完并提炼。正文不放题号、卷别、年份、考频、按卷变式、选项解析、勘误过程、用法前言或章末题目清单。逐题分析独立保存。 |
| 完整且能背 | 英文短句能独立回答，中文说明理由、条件、例外和易错点。不要为压页删必要知识。新做与每一次修改后都要逐题反查，包含跨章节题，补完再查。 |
| 完成就交付 | 笔记、修改、新内容及交接文档均要在完成和验证后推送项目 GitHub，并验证远端。若用户要求先推送现有成品，先交付已完成部分，再继续其余工作。 |

### 六份批注分别说明了什么

| 项目 | 说明 |
| --- | --- |
| 主题 1 · 原子结构 | 同位素把质子数、中子数分行。电离能按定义、方程式、易错条件、因素、趋势、解释、反常与大跳判断组织。补齐 shell、sub-shell、orbital 的区别。 |
| 主题 3 · 化学键 | 金属键定义、离域电子的含义、晶格图是三个任务。保留能直接回答的最短定义，避免把三者拼成一句加长版。 |
| 主题 5 · 能量学 | 焓变说明一摩尔指什么以及条件。反应路径图要会重画，量热实验要保留假设、误差影响和改进方法。 |
| 主题 6 · 氧化还原 | 氧化和还原作对照。氧化剂、还原剂要说清自身得失电子及对方的变化。半方程式保留可执行的配平步骤。 |
| 主题 7 · 平衡 | 酸碱定义、识别共轭对的例子、强弱定义和同浓度比较承担不同任务。例子应能教会一次判断。 |
| 主题 8 · 动力学 | 活化能、分布图、升温解释分开。两轴、曲线起点和形状、面积及阈值线都要能单独检查。 |

> **仍有歧义的两处**
>
> “看 IG”“用 IG def”没有确认是省略旧知识还是采用旧定义。暂保留 9701 要求的最短完整表述。旧主题 11 只见前十页批注，后续页的取舍属于编者判断。

<a id="s04"></a>

## 04　把一节写成能默写的答案

先问学生遮住这一段后，究竟该写一句定义、列出两个条件、解释一个趋势，还是画一张图。

### 从学习目标拆出独立任务

保留经原件核过的 syllabus 编号、原文、字母小项和限制词。每条目标关联到正文位置，逐一检查教材 key words。标题尽量让学生一看就知道答什么。左边留手写编号空间，不预先替学生编号。

| 任务 | 成稿写法 |
| --- | --- |
| Define | 给最短、完整且限定词齐全的英文定义。相似概念共用句架，只换关键对象。可选词有证据才加方括号。定义、性质、例子分别处理。 |
| Describe | 先说对象和变化方向，写必要的起点、终点、次序、反常或可观察现象。若同时问原因，再开 Explain。 |
| Explain / Compare | 每行一个得分点。写出变化、作用对象、作用力或能量如何改变、最终结果。比较要写明另一端。题干已给结论时，腾出位置写原因。 |
| Predict / Deduce | 先认条件，再用规则，最后说明限制。给一个换物质后仍能用的例子。若分子名只能由原来四个选项确定，保留筛选办法。 |
| Calculate | 列式前交代反应关系、化学计量、限量试剂和假设。保留关键中间量、单位转换、有效数字和最终单位。只用一个例子说明同一算法。 |
| Draw / Sketch | 标清必须画的元素。保留能重画、能辨认或能讲清过程的图。坐标名称与单位、相对位置、面积、箭头、孤对和电荷逐项验。 |

### 中英文与版面的分工

英文承担术语、定义、反应、标准答句。中文紧跟相关得分点，说清为什么、什么时候变、容易漏哪一步。后半章、机理和计算同样有中文解释。避免整段逐句翻译。较长但必要的推导可放浅灰“理解”框。

同一原理完整讲一次，跨章只写当前作答必需的那一步并指向原章。条件改变答案时才并排。实验表按条件、方程式、现象、解释组织。先确保每种物质都能判断，再删可由规则直接推出的重复行。

无机解释可复用四组思路。半径和得失电子先比较核电荷、距离与屏蔽。键强比较键长和轨道重叠。挥发性看分子间作用力。金属熔点看阳离子与离域电子间的吸引。每次点明对象，不能用 I–I 键强解释 I₂ 的挥发性。

> **落笔前的三个问题**
>
> 离开这道题还成立吗？换一道题能用吗？已有知识能否一步推得？能推就保留方法，推不出的颜色、状态、转折条件和例外才单列。易错提醒通常一行即可。

[六份批注与有机改稿示例](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/9701-%E8%83%8C%E8%AF%B5%E7%AC%94%E8%AE%B0%E6%89%B9%E6%B3%A8%E5%88%86%E6%9E%90%E4%B8%8E%E7%AC%AC13-22%E7%AB%A0%E6%94%B9%E7%A8%BF%E5%BB%BA%E8%AE%AE.pdf) · [版式 · 物态](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%984_%E7%89%A9%E6%80%81.pdf) · [表达 · 动力学](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%988_%E5%8F%8D%E5%BA%94%E5%8A%A8%E5%8A%9B%E5%AD%A6.pdf) · [分层 · 化学键](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C3/chem_topic03_v2.md) · [计算 · 平衡](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%987_%E5%B9%B3%E8%A1%A1.pdf)

<a id="s05"></a>

## 05　四组改写，判断该留哪几句

下列英文是综合示范。题号只供编者核验，背诵稿不带出处。每组都应能用另一道题检验。

### 01   Define metallic bonding    /    先给最小完整定义

> **定义**
>
> Metallic bonding is the electrostatic attraction between positive metal ions and delocalised electrons.

问 delocalised 再写电子不属于某一个特定原子，可在整个金属结构中移动。问导电再补它们能携带电荷。画晶格时标正离子和离域电子。把三个任务拆开，定义就无须再背一段结构描写。

### 02   How does NH₃ act as a base?    /    让每行承担一个步骤

```text
NH₃ accepts a proton.
The lone pair on the nitrogen atom forms a coordinate bond with H⁺.
An NH₄⁺ ion is formed.
```

定义碱先回答接受质子。解释成键时，要说清电子对来自哪一个原子、接受体是谁，最后点出产物。弱酸是 NH₄⁺，另列 NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺。

### 03   两道水解速率题    /    同样两分，第二句不同

| 项目 | 说明 |
| --- | --- |
| 三者排序并解释<br>O/N 2019 · 22 Q3(c)(iv) | C₂H₅I reacts fastest and C₂H₅Cl reacts slowest.<br>The C–I bond is the weakest and the C–Cl bond is the strongest. |
| 题干已给谁更快<br>M/J 2022 · 22 Q5(b) | The C–I bond is weaker than the C–Br bond.<br>The hydrolysis of 2-iodopropane has a lower activation energy than that of 2-bromopropane. |

第一问要比较最快和最慢，也要比较最弱和最强。第二问已给快慢，需写两步解释。这里只选活化能这条路径，其他可接受机理保存在逐题分析。

### 04   两个阴性能否锁定一种醇    /    换选项验证

M/J 2016 · 12 Q26 的官方键为 B。原选项中 propan-1-ol 对碘仿和 2,4-DNPH 检验都呈阴性。换成 butan-1-ol 仍成立，所以“两个阴性就一定是 propan-1-ol”不能进正文。

> **可迁移的判断**
>
> 2,4-DNPH 阳性提示醛或酮。碘仿阳性再考虑乙醛、甲基酮、乙醇或能氧化成甲基酮的仲醇。结合其他限制缩小范围。把试剂、可见现象和能推出的结论分别写清。

<a id="s06"></a>

## 06　从考纲找到全部相关真题

QP 为原卷，MS 为评分标准。P1 按整道选择题记录，P2 按结构题小问记录。SME 指 Save My Exams。

### 先建立资料范围

按考纲第 16–38 页逐条列目标。第 29–30 页有有机官能团表，第 90 页有红外数据。教材为 677 页扫描件，按印刷页读正文、图、例题和章末题。按单元看 SME 原讲义，全库 134 篇。文本检索只用于定位。

主库范围为 2015–2025 年，156 份 QP、156 份配套 MS、2,540 张原页图。5,934 条原始记录按整卷去重并排除撤题后有 5,090 条有效记录。用当前库重新计算，换库时更新范围与数量。

### 按 topics 查全，再去其他章补搜

```bash
python tools/unit.py 12 --raw
python tools/unit.py 12
```

在主仓库根目录执行，12 换为目标章号。第一条含同卷别名与撤题，第二条输出有效 JSONL。以主题 12 为例，199 条原始关联记录得到 92 道 P1 和 82 个 P2 小问。只读 GitHub 时可直接用下方分卷入口。

| 项目 | 说明 |
| --- | --- |
| 标签内 | 读取化学真题逐题索引/questions.jsonl。topics 任一标签的首段等于章号即收录，再保留 id 等于 canonical_id 且 answer_kind 不为 withdrawn 的记录。保留别名。 |
| 标签外 | 从剩余有效题按物质与别名、离子、反应、试剂、产物、现象、典型问法和前后小问查找。补查只出现在图中的结构。区分实际用到、仅作背景、待核，记录排除依据。 |
| 考频 | primary 用于主考点统计。P1 题数、P2 小问数、P2 分值分别报。相似题在不同卷仍逐题读。补搜项与章内项分列，跨章重合先按题库 ID 去重。X 标记提示核对范围。 |
| 回原页 | 先读 context、question_text 和所有选项，再读 answer_kind、answer 及评分图。沿 qp_images、ms_images、qp_source、ms_source 查原页和整卷。focus 只是提示。 |

> **已知资料例外**
>
> 4 条 withdrawn 不作有效题。s24_22/Q5 共 7 小问需查外部 14 页版 MS，本地 13 页版有缺页。s24_23/Q4(f)(i) 和 Q5(d)(i) 的评分图留白。记录推导依据并标明性质，不得称为官方原文。

[题库说明](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/README.md) · [原始索引](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/questions.jsonl) · [考法对照](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/%E8%80%83%E6%B3%95%E5%AF%B9%E7%85%A7.md) · [校勘说明](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/%E6%A0%A1%E5%8B%98%E8%AF%B4%E6%98%8E.md) · [T12 · P1](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T12/P1.md) · [T12 · P2](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T12/P2.md)

<a id="s07"></a>

## 07　每次改完，用最终 PDF 重新做题

写前读题决定写什么。写后反查决定这份成稿究竟能答什么。两轮目的不同，不能相互替代。

> **固定验收条件**
>
> 拿最新导出的 PDF，只允许使用背诵稿、题给信息和基础方法，例如周期表、配平、读图及常规计量。先独立作答，再打开答案与评分页核对。不能借逐题分析里的解释替正文补分。

### 逐题读到什么程度

| 项目 | 说明 |
| --- | --- |
| P1 | 说明正确项依据及其他每项错在哪里。2015–2021 的旧 Section B 第 31–40 题须按当卷 context 解码。官方只给答案字母时，排除过程、算式和考点归纳标为编者分析。 |
| P2 | 核对动词、分值、共用条件、预填格与前问依赖。把 M1、M2、AND、OR、ALLOW、IGNORE、REJECT 和后续给分条件分开。至少验证一条完整满分路径，不拼接互斥答案。 |
| 图表题 | 结构式、点叉图、弯箭头、楔线、表格、坐标、谱图、分式及图形选项须看原图。核查评分图或替代图，分清题目印好和学生要画的部分。文字层只剩字母时也要查。 |

### 每题记下一个主要判定

| 项目 | 说明 |
| --- | --- |
| A   可以作答 | 能从成稿直接回答或经合理推导完成。写出哪一页、哪句话或哪张图，如何得到答案。 |
| B   容易漏答 | 条件、英文名、比较对象、状态、现象或因果步骤不足。把能迁移的缺口补回相应位置，重新验题。 |
| C   需要其他知识 | 明确哪一步属于另一章。本章应教的部分仍需齐全。若短句就能补上本章缺项，不能借跨章标签跳过它。 |
| D   特定题设 | 记录预填模型、特定数据、旧考纲要求或额外假设。保留题目限定，不推广为通则。证据缺失另标待核。 |

### 如何留下可核查的记录

每行至少含题库 ID、卷别小问、标签内或补查、考纲小项、题设、答案与给分路径、证据页、成稿版本及页码、判定、缺口和复查结果。官方原文、综合句、题干、教材、推导分开标识。

> **补完后从头再走一遍**
>
> 重新导出，逐题检查标签内和相关跨章项，再从每条正文反查来源。核对原来能答的题是否仍能答。检查脚本可以核数量、页码、文字与文件摘要，不能代替化学判断。未核实的范围必须明示。

<a id="s08"></a>

## 08　为什么题题都收了，仍会漏分

旧版把“所有真题都在正文出现过”当成完成标准。新标准要求学生用成稿独立作答，且能把同一原则用于新题。

### 旧稿的五个失误

| 项目 | 说明 |
| --- | --- |
| 按试卷组织正文 | 9–12 旧版共审了 375 个框。逐题解说挤走定义和通用解释。删掉题号后仍要问，剩下的句子离开原选项是否成立。 |
| 把评分版本全拼上 | 把每种同义表述都放入长句会掩盖必需词。保留共同核心，另列会改变答案的限定条件和真正互斥的路径。 |
| 为补全现象而穷举 | 同类组合曾铺成约 140 行。先写生成物、颜色和溶解性规则，再列推不出的例外。检查每种物质能否判断，避免只缩短表格。 |
| 压短后不查遗漏 | 英文物质名、晶格名、配位箭头和比较对象容易先被删。页数由学习任务决定。旧建议的页数上限与删减比例均不作为验收指标。 |
| 只检查排版和引用 | 题号、页码和答案键完全一致，仍可能少一句给分理由。应遮住答案重做，反向找到成稿落点，再查跨章一致性。 |

### 同一批 626 项，修订前后怎样变化

| 范围 | 总项 | 原 A | 现 A | 现 C | 现 D |
| --- | --- | --- | --- | --- | --- |
| 主题 9 · 周期性 | 361 | 330 | 341 | 14 | 6 |
| 主题 10 · 第 2 族 | 265 | 249 | 253 | 7 | 5 |
| 合计 | 626 | 579 | 594 | 21 | 11 |

A 从 92.5% 增至 94.9%。13 项 B 补齐，另有 2 道 P1 因补入氨水提供 OH⁻ 与 Mg(OH)₂ 沉淀转为 A。修订后 B 为 0。按题或小问计数，未按分值加权，不能据此预测成绩。

主题 9 在方程式旁补 H₃PO₄ 的英文名，区分酸与磷酸根、桥氯与端氯、PCl₅ 的不同物态。主题 10 补多雨地区石灰石不易被冲走的理由。比较等质量盐的产气量前要先确认能否完全分解。

两章完整分析分别含 700 项（P1 300，P2 400）和 388 项（P1 222，P2 166）。例如 w16_22/Q3(b)(ii) 需要解释两段熔点增幅的差异，只写出熔点上升仍不够。复核记录定位到主题 9 第 1–2 页。

> **版本与分母**
>
> 两页《主题9-10_真题覆盖核查》是修订前记录。现状按 audit.tsv 与 recheck.tsv 的题库 ID 合并，重合用后者。两章分析各补 339、123 项，剔除重合与标签内记录后另有 351 项，另补查 3 问，均不计入 626。

[主题 9 · 7 页](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%989_%E5%91%A8%E6%9C%9F%E6%80%A7.pdf) · [主题 10 · 5 页](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9810_%E7%AC%AC2%E6%97%8F.pdf) · [修订后说明](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/coverage09-10) · [原始表](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/coverage09-10/audit.tsv) · [重点复核](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/coverage09-10/recheck.tsv) · [375 条逐框去留表](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/%E5%AE%A1%E8%AE%A1/%E6%97%A0%E6%9C%BA%E7%AC%94%E8%AE%B0_%E9%80%90%E6%A1%86%E5%8E%BB%E7%95%99.tsv)

<a id="s09"></a>

## 09　跨章补查和例外怎样改变成稿

两章各有多个历史版本。认准仓库、分支与源文件，再看页数和题量。此处的结果仅对应注明的版本。

### 主题 11    /    当前以主仓库五页版为准

旧仓库按 39、6、11、10 页先后改写，v4 属于旧分支。主仓库现行版另行重写为 5 页。前 3 页分清物态、氧化还原和银盐检验，后 2 页集中处理浓硫酸、冷热碱与氯水。

333 条原始关联记录合并 46 条别名，得到 157 道 P1 和 130 个 P2 小问（202 分）。其中 9 项主考点在主题 15。另补 88 道 P1 与 84 个 P2 小问。共 459 项，85 张原页内嵌，其余看仓库原页。

| 项目 | 说明 |
| --- | --- |
| 本章与补查分开 | 本章 A 为 146 + 128 = 274 项，占 287 项的 95.5%，另有 C 11、D 2。跨章 172 项中 A 101、C 68、D 3。不能把补查总量当作本章考频。 |
| 浓度与用量 | AgBr 在稀氨水中只溶少量，过量稀氨水仍是稀氨水，足量浓氨水才可完全溶去。M/J 2016 · 22 Q2(c)(iv) 要配离子方程式，现行 11.3.2(a) 不要求背该配离子的形成与化学式。 |
| 答案与假设 | O/N 2022 · 11 Q22 官方选 B。Na⁺ 的量守恒，要推出浓度下降还需末体积增大，题面未给末体积。保留答案键，明确额外假设。 |
| 预填与实际得分 | O/N 2025 · 24 Q1(c)(i) 的反应类型已印好，四个空是两项沉淀及两项浓酸反应现象。F/M 2022 · 22 Q3(a) 的一条屏蔽解释有争议，应保留原页并选用相容路径。 |

### 主题 12    /    修订版 v3 已收入主库，保留历史逐题分析

23 页压到 8 页后又补成 10 页 v3。174 条标签内题加 144 条跨章题，共 192 道 P1 和 126 个 P2 小问。原记录称补入 16 个缺项、完善 15 项，新增知识涉及 73 条。重点保留 NH₄⁺ 弱酸方程式、NH₃ 的孤对来源，以及 NOₓ、CO、未燃烃分别怎样转化。

跨章候选 780 条中，原作者细读 358 条、快筛 187 条、未细读 235 条。最终记录含 12 条只用于划清章节边界的题。不能把快筛和未读项算作逐题复核。

例如 m23_12/Q30 的题库标签是 14.1，答案键为 A，历史分析另关联到 12.1.3。主考点、官方答案与编者判断要分列。若只查 12.x，就会漏掉这道催化转化器题。

> **本次交接新增核对**
>
> 旧表有 102 条跨章题未能定位。本次将 318 个历史题号中的 Mar 统一写作 F/M 后，与主库有效记录逐条匹配，318 条均能找回，含 144 条标签外题。此项仅核对题号，未重评整章给分路径。

[主题 11 成稿](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9811_%E7%AC%AC17%E6%97%8F.pdf) · [逐题记录](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C11/questions.tsv) · [复核说明](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C11) · [主题 12 · 氮与硫 v3](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9812_%E6%B0%AE%E4%B8%8E%E7%A1%AB.pdf) · [主题 12 · 318 条记录](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9812_%E9%80%90%E9%A2%98%E5%88%86%E6%9E%90.md)

<a id="s10"></a>

## 10　22 章资料与当前进度

点击章名看原始题号，点击 P1、P2 看去重后的逐题材料，点击教材页码或 SME 篇数进入对应资料。

| 主题 | 考纲页 | 教材印刷页 | SME | P1 | P2 | 版本入口 |
| --- | --- | --- | --- | --- | --- | --- |
| [01 原子结构](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T01.md) | 16–17 | [1–13](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/01_p001-013.pdf) / [14–35](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/02_p014-035.pdf) | [11](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T01.md) | [143](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T01/P1.md) | [173](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T01/P2.md) | [早期稿](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C1) |
| [02 化学计量](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T02.md) | 18–19 | [36–73](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/03_p036-073.pdf) | [7](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T02.md) | [184](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T02/P1.md) | [175](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T02/P2.md) | [历史 v1](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C2/chem_topic2_v1.md) |
| [03 化学键](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T03.md) | 19–22 | [74–108](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/04_p074-108.pdf) | [16](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T03.md) | [157](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T03/P1.md) | [168](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T03/P2.md) | [早期稿](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C3) |
| [04 物质状态](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T04.md) | 22 | [109–132](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/05_p109-132.pdf) | [4](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T04.md) | [112](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T04/P1.md) | [96](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T04/P2.md) | [早期 PDF](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%984_%E7%89%A9%E6%80%81.pdf) |
| [05 化学能量学](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T05.md) | 23 | [133–152](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/06_p133-152.pdf) | [5](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T05.md) | [126](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T05/P1.md) | [93](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T05/P2.md) | [早期 PDF](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%985_%E5%8C%96%E5%AD%A6%E8%83%BD%E9%87%8F%E5%AD%A6.pdf) |
| [06 氧化还原](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T06.md) | 23 | [153–168](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/07_p153-168.pdf) | [3](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T06.md) | [121](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T06/P1.md) | [75](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T06/P2.md) | [早期 PDF](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%986_%E7%94%B5%E5%8C%96%E5%AD%A6.pdf) |
| [07 平衡与酸碱](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T07.md) | 24 | [169–207](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/08_p169-207.pdf) | [13](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T07.md) | [150](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T07/P1.md) | [148](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T07/P2.md) | [早期 PDF](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%987_%E5%B9%B3%E8%A1%A1.pdf) |
| [08 反应动力学](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T08.md) | 25 | [208–224](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/09_p208-224.pdf) | [4](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T08.md) | [116](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T08/P1.md) | [73](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T08/P2.md) | [早期 PDF](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%988_%E5%8F%8D%E5%BA%94%E5%8A%A8%E5%8A%9B%E5%AD%A6.pdf) |
| [09 周期性](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T09.md) | 26 | [225–246](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/10_p225-246.pdf) | [8](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T09.md) | [162](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T09/P1.md) | [199](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T09/P2.md) | [现行 7 页](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%989_%E5%91%A8%E6%9C%9F%E6%80%A7.pdf) |
| [10 第 2 族](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T10.md) | 27 | [247–259](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/11_p247-259.pdf) | [5](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T10.md) | [149](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T10/P1.md) | [116](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T10/P2.md) | [现行 5 页](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9810_%E7%AC%AC2%E6%97%8F.pdf) |
| [11 第 17 族](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T11.md) | 27–28 | [260–271](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/12_p260-271.pdf) | [4](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T11.md) | [157](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T11/P1.md) | [130](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T11/P2.md) | [现行 5 页](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9811_%E7%AC%AC17%E6%97%8F.pdf) |
| [12 氮与硫](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T12.md) | 28 | [272–280](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/13_p272-280.pdf) / [225–246](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/10_p225-246.pdf) | [2](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T12.md) | [92](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T12/P1.md) | [82](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T12/P2.md) | [主库 v3](复习笔记/主题12_氮与硫.pdf) · [MS 出处](复习笔记/主题12_MS出处.html) |
| [13 有机基础](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T13.md) | 29–32 | [281–302](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/14_p281-302.pdf) | [13](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T13.md) | [251](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T13/P1.md) | [235](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T13/P2.md) | [现行 12 页](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9813_%E6%9C%89%E6%9C%BA%E5%8C%96%E5%AD%A6%E5%9F%BA%E7%A1%80.pdf) |
| [14 烃](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T14.md) | 33–34 | [303–323](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/15_p303-323.pdf) | [11](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T14.md) | [187](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T14/P1.md) | [191](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T14/P2.md) | [PDF](复习笔记/主题14_烃.pdf) · [审阅记录](复习笔记/_vm_work/C14/) |
| [15 卤代烃](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T15.md) | 34 | [324–334](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/16_p324-334.pdf) | [5](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T15.md) | [163](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T15/P1.md) | [101](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T15/P2.md) | [PDF](复习笔记/主题15_卤代烃.pdf) · [逐题](复习笔记/主题15_逐题分析.html) · [出处](复习笔记/主题15_MS出处.html) · [源稿](复习笔记/_vm_work/organic15-17/C15.py) |
| [16 醇](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T16.md) | 35 | [335–349](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/17_p335-349.pdf) | [4](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T16.md) | [194](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T16/P1.md) | [113](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T16/P2.md) | [PDF](复习笔记/主题16_醇.pdf) · [逐题](复习笔记/主题16_逐题分析.html) · [出处](复习笔记/主题16_MS出处.html) · [源稿](复习笔记/_vm_work/organic15-17/C16.py) |
| [17 醛与酮](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T17.md) | 36 | [350–366](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/18_p350-366.pdf) | [5](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T17.md) | [184](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T17/P1.md) | [113](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T17/P2.md) | [PDF](复习笔记/主题17_醛与酮.pdf) · [逐题](复习笔记/主题17_逐题分析.html) · [出处](复习笔记/主题17_MS出处.html) · [源稿](复习笔记/_vm_work/organic15-17/C17.py) |
| [18 羧酸及衍生物](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T18.md) | 36–37 | [335–349](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/17_p335-349.pdf) | [2](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T18.md) | [181](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T18/P1.md) | [91](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T18/P2.md) | [PDF](复习笔记/主题18_羧酸及衍生物.pdf) · [逐题](复习笔记/主题18_逐题分析.html) · [出处](复习笔记/主题18_MS出处.html) · [源稿](复习笔记/_vm_work/organic18-20/C18.py) · [历史 v1](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C18/chem_topic18_v1.md) |
| [19 含氮有机物](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T19.md) | 37 | [见三章分卷](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/README.md) | [2](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T19.md) | [106](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T19/P1.md) | [44](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T19/P2.md) | [PDF](复习笔记/主题19_含氮有机物.pdf) · [逐题](复习笔记/主题19_逐题分析.html) · [出处](复习笔记/主题19_MS出处.html) · [源稿](复习笔记/_vm_work/organic18-20/C19.py) · [历史 v1](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C19/chem_topic19_v1.md) |
| [20 聚合反应](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T20.md) | 37 | [303–323](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/15_p303-323.pdf) | [2](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T20.md) | [50](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T20/P1.md) | [39](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T20/P2.md) | [PDF](复习笔记/主题20_聚合反应.pdf) · [逐题](复习笔记/主题20_逐题分析.html) · [出处](复习笔记/主题20_MS出处.html) · [源稿](复习笔记/_vm_work/organic18-20/C20.py) · [历史 v1](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C20/chem_topic20_v1.md) |
| [21 有机合成](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T21.md) | 38 | [见五章分卷](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/README.md) | [3](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T21.md) | [63](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T21/P1.md) | [15](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T21/P2.md) | [PDF](复习笔记/主题21_有机合成.pdf) · [逐题](复习笔记/主题21_逐题分析.html) · [出处](复习笔记/主题21_MS出处.html) · [源稿](复习笔记/_vm_work/organic21-22/C21.py) · [历史 v1](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C21/chem_topic21_v1.md) |
| [22 分析技术](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%8C%96%E5%AD%A6%E7%9C%9F%E9%A2%98%E9%80%90%E9%A2%98%E7%B4%A2%E5%BC%95/topics/T22.md) | 38、90 | [36–73](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/03_p036-073.pdf) / [350–366](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/18_p350-366.pdf) | [5](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E8%AE%B2%E4%B9%89%E6%A3%80%E7%B4%A2/T22.md) | [58](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T22/P1.md) | [81](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB/T22/P2.md) | [PDF](复习笔记/主题22_分析技术.pdf) · [逐题](复习笔记/主题22_逐题分析.html) · [出处](复习笔记/主题22_MS出处.html) · [源稿](复习笔记/_vm_work/organic21-22/C22.py) · [历史 v1](https://github.com/Origami0410/Chem/blob/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C22/chem_topic22_v1.md) |

### 怎样理解表里的版本

主题 1、3 已有早期 HTML 与源稿，4–8 另有 PDF。9–13 已有新版 PDF、独立逐题分析、MS 出处和源稿。主题 14 已收录 13 页新版，15–22 已有索引核查修订稿。主仓库待制作栏中的主题 2 在历史分支另有稿件，原 v1 待按新标准重审。

按 topics 查全，一题可出现在多章，整表不得求和。19 的教材要跨卤代烃、羧酸及羰基化合物查阅，21 见教材第 14–18 章。12 的硫氧化物要回查教材第 10 章。页码与优先级以后续考纲和仓库为准。

主题 2 重写时，把四种相对质量定义的比较对象并排列清，区分 average、weighted 和 isotope 的适用条件，再对照经验式与分子式。旧稿仅作线索。

[README.md](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/README.md) · [2025–2027 考纲原件](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/664563-2025-2027-syllabus%20%281%29.pdf) · [教材各分卷](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E6%95%99%E6%9D%90/README.md) · [全部逐题文件](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E9%80%90%E9%A2%98%E9%98%85%E8%AF%BB) · [历史笔记目录](https://github.com/Origami0410/Chem/tree/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0)

<a id="s11"></a>

## 11　有机化学怎样把例题写成方法

旧版 13–22 章出现 2,892 次卷号，含 1,110 行带卷号的表格。这里统计引用次数和表格行数，不代表题量或应删条数。

### 主题 13    /    先读已重写的十二页版

第 1–3 页从官能团、化学式走到命名。第 4–6 页拆开同系列、断键、反应类型与机理。第 7–8 页讲形状和轨道重叠。第 9–12 页区分结构、几何、光学异构，最后用对称性排重。

251 道 P1 与 235 个 P2 小问带 13.x 标签，另补 654 项。分析合计 1,140 项，含 573 道 P1 与 567 个 P2 小问。可筛“评分需留意”。没有与 9–11 同口径的成稿可答率，不能由收录量推算。

### 主题 14–22    /    历史改写建议，最新进度见本文开头

| 项目 | 说明 |
| --- | --- |
| 14   烃 | 对照烷烃和烯烃的反应条件。先写不完全燃烧与未燃烃的来源，尾气处理接主题 12。避免把酸雨、光化学烟雾和焓变塞入同一框。 |
| 15   卤代烃 | 区分亲核取代与消去的试剂、溶剂、温度和产物。先从有机物释放卤离子再检验。每引入一个 –CN 增一个碳，分别写酸性和碱性水解产物。 |
| 16   醇 | 先判断醇的级别，再保留碳骨架推产物。伯醇氧化时对照蒸出醛与回流得酸的条件。分开写反应现象和能否据此鉴别。 |
| 17   醛与酮 | 按试剂、阳性现象、能推出什么、仍不能推出什么排列。用本交接第 05 节的双阴性例子检验是否把选项写成了唯一结论。 |
| 18   羧酸及衍生物 | 从羰基定位酯的酸端，沿单键氧找醇端。分开酸水解、碱水解与后续酸化。结构反向书写后检查连接关系，避免重复。 |
| 19   含氮有机物 | 伯胺、腈、羟基腈的路线跨章查。由羟基腈倒推时去掉 –CN，将连 –OH 的碳改回羰基碳，保留其他取代基。避免整章套用 A Level 教材。 |
| 20   聚合反应 | 从加聚重复单元圈出来自双键的主链碳，恢复双键并保留侧基。核对括号、穿出连接键、下标 n 和翻转后是否同一结构。 |
| 21   有机合成 | 从目标官能团反推，先查碳数、步数与碳骨架，再沿每个箭头核实试剂、条件、副产物和最终结构。重复机理指回 14–19。 |
| 22   分析技术 | 分别查教材第 3 章质谱和第 18 章红外。识别分子离子峰后再用同位素峰强度比估算碳数。红外按考纲数据表判断，并交代证据的局限。 |

> **检查有机图时换一个角度**
>
> 把分子旋转或反向重画后，连接关系和立体构型是否相同？几何异构先查双键两端各自的两个基团。遇到机理题，先指认电子来源与受体，再检查弯箭头的起点、终点、键变化、电荷及中间体。

[主题 13 背诵稿](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9813_%E6%9C%89%E6%9C%BA%E5%8C%96%E5%AD%A6%E5%9F%BA%E7%A1%80.pdf) · [独立逐题分析](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/%E4%B8%BB%E9%A2%9813_%E9%80%90%E9%A2%98%E5%88%86%E6%9E%90.html) · [源稿与检查](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C13) · [六份批注与有机改稿示例](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/9701-%E8%83%8C%E8%AF%B5%E7%AC%94%E8%AE%B0%E6%89%B9%E6%B3%A8%E5%88%86%E6%9E%90%E4%B8%8E%E7%AC%AC13-22%E7%AB%A0%E6%94%B9%E7%A8%BF%E5%BB%BA%E8%AE%AE.pdf)

<a id="s12"></a>

## 12　从可编辑源稿生成成品

先读目标章的 README，确认哪份文件会被生成脚本覆盖。保留旧稿与原始题库，在副本中试跑，核对后再更新目标文件。

### 主仓库    /    主题 9、10、11、13

以复习笔记/_vm_work/C11/ 为例。其他三章用相应章号和该章实际脚本。推荐 Python 3.12，按各章 requirements.txt 安装依赖。字体为 Noto Sans CJK、Liberation 和 DejaVu，默认根目录 /usr/share/fonts，可设 CHEM_FONT_ROOT。

```bash
cd 复习笔记/_vm_work/C11
python3 -m pip install -r requirements.txt
python3 chapter11.py
python3 ../MS/edition.py 11 --rebuild --input ../../主题11_第17族.pdf
python3 analysis.py
python3 check.py
```

| 项目 | 说明 |
| --- | --- |
| chapter11.py | 可编辑的正文、表格与图。改这里生成主题11_第17族.pdf。旧版 HTML 长稿另存，避免编辑了已归档的版本。 |
| questions.tsv | 逐题 ID、分类和说明。主题 11 另存 result、pages 和原页图等字段。用 question_id 回查，T、X 等显示编号只在对应文件内有意义。 |
| guides.tsv | 考点和页码。不同章字段有差异。补写或重排 PDF 时同步检查所有相关页码、知识点和链接。 |
| analysis.py | 从完整题库、逐题表与 PNG 原页生成独立 HTML。下载后在浏览器打开，实测搜索、筛选、展开、链接和图像。未内嵌页需能访问仓库。 |
| check.py | 查数量、去重、答案和图像等。主题 11 还检查成稿摘要。先完成人工逐题核对，确认改动后再更新摘要。若仅 PDF 内部标识不同，逐页比较渲染和文字。 |

### 历史仓库    /    只在追溯旧版时使用

在复习笔记/_vm_work/ 下，C12/src_v3.txt 经 gen_v3.py 生成 chem_topic12_v3.md。旧 C11/src_v4.txt 经 gen_v4.py 生成 chem_topic11_v4.md。直接改生成的 Markdown 可能被覆盖。这两条旧命令只生成 Markdown，不能保证复刻当时的 PDF。

旧格式用 :::syl 和 :::und 表示考纲、理解框，::: 结束。@ 为小标题，- 为得分点，= 为结论，~ 为方程式，[n] 为非 MS 标记。图片看 figs/，@@PB 控制换页。旧工具可能依赖 CHEM_REPO 或外部图源，先检查读写路径。

> **旧脚本会验错版本**
>
> 历史 check_c11.py 读取 v2，check_c12.py 读取 v1，还要求正文出现题号。旧逐题对应.py 会重写逐题分析。新稿以主仓库当前章脚本和最终 PDF 的实际复核为准。

[C9](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C9) · [C10](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C10) · [C11](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C11) · [C13](https://github.com/ASH19900601/caie-9701-chemistry/tree/main/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C13) · [工具说明](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/tools/README.md) · [旧 C12 文件](https://github.com/Origami0410/Chem/tree/8bb689dadcb0acc96079cccb62917be0901ce9cb/%E5%A4%8D%E4%B9%A0%E7%AC%94%E8%AE%B0/_vm_work/C12)

<a id="s13"></a>

## 13　交付前逐项核对，长对话可随时接续

把永久要求留在交接文档，把本次做到哪一步留在章目录。新会话只需给出新的目标或修改意见。

### 交付清单

| 项目 | 说明 |
| --- | --- |
| 01   知识 | 按考纲小项双向查漏。与相邻章节核对术语、物态、数值及条件。例如 Mg 与冷水生成 Mg(OH)₂(s)，不可随意写成水溶液。AlCl₃ 的 pH 要看题设与浓度。 |
| 02   逐题 | 用本次最终 PDF 完成第 07 节全套复核。明确总量、跨章、尚缺材料和未决题。改动后再导出、再逐题检查。P1 的分析和 P2 的综合句都不能冒充官方原文。 |
| 03   图式 | 逐页查看实物。优先核对教材、讲义和原卷图。检查裁切、清晰度、图注、断页、Unicode 上下标、物态、电荷、配平、条件与箭头。机理核查孤对、箭头起终点及中间体。清除裸露的排版标记。 |
| 04   文件 | 提供主题N_章名.pdf、主题N_逐题分析.html、可编辑源稿及复核说明。更新主页和章节入口。实测文件打开、题号反查、选项与评分图。保留原始材料和更正依据。 |
| 05   推送 | 确认主仓库 main 没有新冲突，只提交相关内容。完成后回读远端提交、路径、大小和文件摘要，回复成品与提交链接。推送受阻则先交付已验证文件，明示缺什么权限及尚未同步的内容。 |

### 避免再次因会话截断而丢进度    /    建议记录格式

在章节 README 或工作记录写明当前分支、提交、目标、成稿版本、已读题库范围、已核 ID、剩余 ID、跨章候选、未决图页和下一步。已审核的成品及时推送，草稿标明状态。恢复时先比较远端版本，再从缺口继续。

> **可直接复制给接手 AI**
>
> 你将接手 CAIE AS Chemistry 9701 笔记。请先读 GitHub 上 ASH19900601/caie-9701-chemistry 的 main 分支根目录 AI交接.md 和 README.md。再读 Origami0410/Chem 的 claude/quirky-pascal-f8xufk 分支，按第 02 节核对旧报告和《氮与硫》v3。默认分支 unit1 存放计算机资料。按本次目标继续，无须我重复规则。逐题分析另存，每次改完都用最新 PDF 对照全部相关原题、答案及 MS，含跨章题。补完再查，验证后推送主仓库 main 并回读。

> **本次交接的终点**
>
> 主题 11 的五页版、逐题分析及复核记录已在主仓库。本次只统一项目说明和入口，未改写化学笔记，也未对所有历史版本重新判卷。下一步按学生新指定的章节或任务执行。

[主仓库最新版本](https://github.com/ASH19900601/caie-9701-chemistry/tree/main) · [章节导航](https://github.com/ASH19900601/caie-9701-chemistry/blob/main/README.md) · [历史化学分支](https://github.com/Origami0410/Chem/tree/claude/quirky-pascal-f8xufk) · [返回首页](#s01)
