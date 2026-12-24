# 主题 9　周期性

[MS 出处](../../主题9_MS出处.html) · [角标对照表](../MS/C9.tsv) · [重建和验证](../MS/README.md)。本轮仅增加评分标记，原复核数据为之前的记录。生成底稿后请运行下列角标步骤，避免把未标注版当作成稿。

[背诵笔记](../../主题9_周期性.pdf) · [逐题分析](../../主题9_逐题分析.html) · [第 13–22 章改稿建议](../../9701-背诵笔记批注分析与第13-22章改稿建议.pdf)

背诵稿按 2025–2027 考纲 9.1–9.3 编排，共 7 页。逐题分析下载后用浏览器打开，可离线搜索，题面与评分页的 GitHub 链接需要联网。

## 编辑

| 文件 | 内容 |
| --- | --- |
| [chapter9.py](chapter9.py) | 英文得分句、中文说明和矢量图。每页由一对 `start()` 与 `end()` 界定。 |
| [questions.tsv](questions.tsv) | 按题库 ID 列出收录题目、跨章标记、考点、单题补充和内嵌图。分析栏留空时沿用题库的 `focus`。 |
| [guides.tsv](guides.tsv) | 考点、笔记页码和可复用的判断方法。 |
| [analysis.py](analysis.py) | 按题号读取题面、评分记录、同卷别名和原页图，生成单文件 HTML。 |
| [check.py](check.py) | 核查页数、必收题号、去重结果、章节分布和内嵌页图。 |

题库基准为 [3df88b4](https://github.com/ASH19900601/caie-9701-chemistry/tree/3df88b48db7c8df9023e93a09688cb1df52b3b7e/化学真题逐题索引)。2015–2025 年按整卷去重并排除撤题，保留带 9.x 标签的 361 条，补充相邻章节和共用考点 339 条。P1 共 300 题，P2 共 400 个小问。跨章补查了核电荷与屏蔽、等电子离子、晶格与熔融导电、卤化铝的配位键、氧化物的水合和中和、同族元素推断等。单纯以硫氧化物为背景的平衡计算不据此收录。

氯化物表格要区分已印好的数值与需要填写的答案。2025 O/N 22 的 AlCl₃ 键型与结构均为已知条件。液态、气态和水合物的题目分别按给定状态判断。更换题库时应同步核对筛选范围、页码和统计值。

## 重新生成

使用 Python 3.12。PDF 需要 Liberation Sans、Liberation Serif、DejaVu Sans 及 Noto Sans CJK 的常规与粗体字体。默认从 Linux 的 `/usr/share/fonts` 读取。其他系统可用 `CHEM_FONT_ROOT` 指定包含相同子目录的字体根目录。生成 HTML 需要完整仓库中的题库和相应的 PNG 文件。

在本目录运行以下命令。两个生成脚本分别覆盖对应的 PDF 和 HTML。

```bash
python3 -m pip install -r requirements.txt
python3 chapter9.py
python3 ../MS/edition.py 9 --rebuild --input ../../主题9_周期性.pdf
python3 analysis.py
python3 check.py
```
