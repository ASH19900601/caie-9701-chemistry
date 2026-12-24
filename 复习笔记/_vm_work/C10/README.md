# 主题 10　第2族

[MS 出处](../../主题10_MS出处.html) · [角标对照表](../MS/C10.tsv) · [重建和验证](../MS/README.md)。第 2 页区分了水蒸气反应的白色固体和白光，第 4 页分开写水滴与棕色气体。见[原 15 处逐项复核](../MS/原15处自拟复核.md)。原逐题数据不变。

[背诵笔记](../../主题10_第2族.pdf) · [逐题分析](../../主题10_逐题分析.html) · [第 13–22 章改稿建议](../../9701-背诵笔记批注分析与第13-22章改稿建议.pdf)

背诵稿按 2025–2027 考纲 10.1 编排，共 5 页。逐题分析下载后用浏览器打开，可离线搜索，题面与评分页的 GitHub 链接需要联网。

## 编辑

| 文件 | 内容 |
| --- | --- |
| [chapter10.py](chapter10.py) | 英文得分句、中文说明和矢量图。每页由一对 `start()` 与 `end()` 界定。 |
| [questions.tsv](questions.tsv) | 按题库 ID 列出收录题目、跨章标记、考点、单题补充和内嵌图。分析栏留空时沿用题库的 `focus`。 |
| [guides.tsv](guides.tsv) | 考点、笔记页码和可复用的判断方法。 |
| [analysis.py](analysis.py) | 按题号读取题面、评分记录、同卷别名和原页图，生成单文件 HTML。 |
| [check.py](check.py) | 核查页数、必收题号、去重结果、章节分布和内嵌页图。 |

题库基准为 [3df88b4](https://github.com/ASH19900601/caie-9701-chemistry/tree/3df88b48db7c8df9023e93a09688cb1df52b3b7e/化学真题逐题索引)。2015–2025 年按整卷去重并排除撤题，保留带 10.x 标签的 265 条，补充相邻章节和共用考点 123 条。P1 共 222 题，P2 共 166 个小问。跨章补查了电子层与金属键、金属放氢、氧化物及碳酸盐中和、热分解计量、铵盐与石灰、沉淀鉴别等。只在题中作为背景出现的镁、钙等元素不据此收录。

冷水、蒸气和反应后是否还有固体会影响写法。个别题按给定的硝酸反应路线评分。热分解图表另核对了指示剂颜色和每克产气量的表头。更换题库时应同步核对筛选范围、页码和统计值。

## 重新生成

使用 Python 3.12。PDF 需要 Liberation Sans、Liberation Serif、DejaVu Sans 及 Noto Sans CJK 的常规与粗体字体。默认从 Linux 的 `/usr/share/fonts` 读取。其他系统可用 `CHEM_FONT_ROOT` 指定包含相同子目录的字体根目录。生成 HTML 需要完整仓库中的题库和相应的 PNG 文件。

在本目录运行以下命令。标注脚本会调用 chapter10.py 在临时目录生成底稿，核查后更新带角标的 PDF、出处及五章总表。单独生成未标注底稿时请用 python3 chapter10.py --output /tmp/C10.pdf，避免覆盖带标记版本。

```bash
python3 -m pip install -r requirements.txt
python3 ../MS/edition.py 10 --rebuild
python3 ../MS/audit.py --rebuild
python3 analysis.py
python3 check.py
```
