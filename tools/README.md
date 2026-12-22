# 制作工具

所有命令均在仓库根目录运行。阅读资料可直接用[单元导航](../README.md)，无需安装工具。原化学排版代码在 [build_chem.py](../复习笔记/_vm_work/_tools/build_chem.py)，示例源稿见 [C8](../复习笔记/_vm_work/C8/chem_topic08_v2.md)。

## 逐题检索

~~~bash
python tools/unit.py 12
python tools/unit.py 12 --raw
~~~

分别输出默认题集、全部关联题集。执行 `python tools/unit.py 12 --readers` 会从新版题库重建该章的 P1、P2 阅读文件。按单元改数字。题卷和评分页路径相对 `化学真题逐题索引/`，不依赖原电脑盘符。

## 准备讲义和教材

~~~bash
python -m pip install -r requirements.txt
python 复习笔记/_vm_work/_tools/sme_text.py 12 sme12.txt
python tools/join_book.py
python 复习笔记/_vm_work/_tools/render_pages.py Chemistry.pdf 272 280 cb cb_ 1.6 --printed
~~~

- 已备好[各章 SME 页码与文字](../讲义检索/)，`sme_text.py` 可另外导出纯文本。
- [教材分卷](../教材/README.md)可直接读。旧工具需要整本 Chemistry.pdf 时，运行一次 `join_book.py` 将原页按顺序合并。保留页序和图像，PDF 二进制与原件不同。合并文件仅供本地使用。
- `--printed` 采用教材印刷页码。整本 PDF 从 0 开始的索引为印刷页码 + 12。分卷 PDF 的页索引则为印刷页码减该卷起始页。
- [crop_fig.py](../复习笔记/_vm_work/_tools/crop_fig.py) 用法为 `python 复习笔记/_vm_work/_tools/crop_fig.py Chemistry.pdf 印刷页 x0 y0 x1 y1 预览倍率 输出.png 3.0`。在渲染后的图片上量像素坐标。另见[主题 11 图源脚本](../复习笔记/_vm_work/C11/extract_c11.py)，其教材坐标已适配分卷，试卷按新版题库取图。重新运行前注意它会写回 C11/figs。

## 输出一份笔记

复制现有源稿的结构到新目录，例如 `复习笔记/_vm_work/C12/chem_topic12_v1.md`。图片放同级 `figs/`，源稿内用相对路径。用下列命令在仓库根目录生成**示例**，避免覆盖参考成品。

~~~bash
python 复习笔记/_vm_work/_tools/build_chem.py 复习笔记/_vm_work/C8/chem_topic08_v2.md 示例.html
python tools/note_pdf.py 示例.html --channel msedge
~~~

已安装 Chrome 时可指定 `--channel chrome`。使用 Playwright 自带 Chromium 时，先运行 `python -m playwright install chromium`，打印时去掉 `--channel msedge`。脚本保留背景色、A4 版心和标题书签。若只需 HTML，安装 Markdown 即可。

交付时改为新单元的输入和输出名。成品采用 `复习笔记/主题12_氮与硫.html` 与同名 PDF。过程文件留在对应 C 目录，至少包括源稿、实际使用的图和题号评分记录。

## 目视检查

检查生成器的 LINT 提示，逐页查看 PDF。重点看分页处的绿色框、表格行、题图与图注，确认曲线或机理标注没有被裁掉。重读章末，核对考纲小项与正文、题号与原卷、图像与题目条件是否一致。
