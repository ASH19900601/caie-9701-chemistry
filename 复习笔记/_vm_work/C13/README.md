# 主题 13　Introduction to organic chemistry

[MS 出处](../../主题13_MS出处.html) · [角标对照表](../MS/C13.tsv) · [重建和验证](../MS/README.md)。有机化学术语已统一为英文。原有评分依据未改，已按最新排版调整角标位置。下方命令会从可编辑稿生成底稿，再输出带角标的 PDF。

[背诵笔记](../../主题13_有机化学基础.pdf) · [逐题分析](../../主题13_逐题分析.html) · [第 13–22 章改稿建议](../../9701-背诵笔记批注分析与第13-22章改稿建议.pdf)

背诵稿按 2025–2027 考纲 13.1–13.4 编排，共 12 页。逐题分析下载后用浏览器打开，可离线搜索，题面与评分页的 GitHub 链接需要联网。

## 编辑

| 文件 | 内容 |
| --- | --- |
| [chapter13.py](chapter13.py) | 英文得分句、中文说明和矢量图。每页由一对 `start()` 与 `end()` 界定。 |
| [questions.tsv](questions.tsv) | 按题库 ID 列出收录题目、跨章标记、考点、单题补充和内嵌图。分析栏留空时沿用题库的 `focus`。 |
| [guides.tsv](guides.tsv) | 考点、笔记页码和可复用的判断方法。 |
| [analysis.py](analysis.py) | 按题号读取题面、评分记录、同卷别名和原页图，生成单文件 HTML。 |
| [check.py](check.py) | 核查页数、必收题号、去重结果、章节分布和内嵌页图。 |

题库基准为 [3df88b4](https://github.com/ASH19900601/caie-9701-chemistry/tree/3df88b48db7c8df9023e93a09688cb1df52b3b7e/化学真题逐题索引)。2015–2025 年按整卷去重并排除撤题，保留带 13.x 标签的 486 条，补充相邻章节和共用考点 654 条。P1 共 573 题，P2 共 567 个小问。评分有争议或缺页的记录可用「评分需留意」筛出。更换题库时应同步核对筛选范围、页码和统计值。

## 重新生成

使用 Python 3.12。PDF 需要 Liberation Sans、Liberation Serif、DejaVu Sans 及 Noto Sans CJK 的常规与粗体字体。默认从 Linux 的 `/usr/share/fonts` 读取。其他系统可用 `CHEM_FONT_ROOT` 指定包含相同子目录的字体根目录。生成 HTML 需要完整仓库中的题库和相应的 PNG 文件。

在本目录运行以下命令。将同步更新带角标的 PDF、出处页、总表及逐题 HTML。

```bash
python3 -m pip install -r requirements.txt
python3 ../MS/edition.py 13 --rebuild
python3 ../MS/audit.py --rebuild
python3 analysis.py
python3 check.py
```
