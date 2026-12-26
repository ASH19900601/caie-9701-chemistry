# 主题 1–3　早期笔记

| 单元 | 可编辑源稿 | 单文件 HTML | PDF |
|---|---|---|---|
| 1 · Atomic structure | [v3](../C1/chem_topic01_v3.md) | [HTML](../../主题1_原子结构.html) | [22 页](9701_T01.pdf) |
| 2 · Atoms, molecules and stoichiometry | [v1](../C2/chem_topic2_v1.md) | [HTML](../../主题2_化学计量.html) | [30 页](9701_T02.pdf) |
| 3 · Chemical bonding | [v2](../C3/chem_topic03_v2.md) | [HTML](../../主题3_化学键.html) | [31 页](9701_T03.pdf) |

主题 2 取自历史仓库 Origami0410/Chem 的 `claude/quirky-pascal-f8xufk` 分支，提交 [8bb689d](https://github.com/Origami0410/Chem/tree/8bb689dadcb0acc96079cccb62917be0901ce9cb/复习笔记/_vm_work/C2)。主库已收录可编辑源稿、[8 幅配图](../C2/figs/)、HTML 和打印稿。只更新了有关术语和打印排版，保留原有题号、例题及历史标注。历史分支的研究记录仍在原处。

本轮同步更新三个单元可编辑稿及 HTML 的跨章术语，沿用早期笔记体例。更改正文时应同步源稿与 HTML。打印输入是内嵌配图的 HTML 文件。

## 导出

使用 Python 3、PyMuPDF、Playwright、Chromium 及 Liberation、Noto CJK、DejaVu 字体。在本目录运行 `python3 export.py`，也可用 `python3 export.py 2` 单独导出。Chromium 默认位于 `/usr/bin/chromium`，可通过 `CHROMIUM` 指定可执行文件路径。

导出时比对 HTML 与 PDF 的正文字符、图片数和文字边界。更换字体或浏览器可能改变换行，重建后需查看每页图、表与化学式，并运行[术语检查](../_tools/check_organic_terms.py)。
