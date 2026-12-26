# 主题 14　Hydrocarbons

[13 页成稿](../../主题14_烃.pdf) · [可编辑术语稿](terms.tsv) · [重建与核对](english_terms.py) · [用户原稿审阅记录](主题14_烃_背诵稿审阅.md)

以用户提供的 13 页 PDF 为底稿。原始文件可在[术语修订前的提交](https://github.com/ASH19900601/caie-9701-chemistry/blob/052559a14d7aacd908f4377a244742d09eb83d74/复习笔记/主题14_烃.pdf)中取回。原稿的 SHA-256 为 `d6890c15d246b606dce3fcfd892e80b4e056f9249a0466641a9f3c141baf111f`。

当前稿将 83 个文字区块中的名称和术语改为英文，保留中文推理。原始图形、反应箭头、页数、目录与其余文字保持不变。用户提供的是 PDF，未附完整制版源稿。此前的审阅记录针对原稿，本轮没有添加 MS 角标。

## 编辑和检查

[terms.tsv](terms.tsv) 的 `page` 是从 1 开始的页码，`first` 和 `last` 是本页原内容流的起止编号，从 0 开始且含两端。`style` 沿用原字体与字号。`text` 中的字面量 `\n` 分隔原有行，编辑时须保持行数一致。脚本按原位重排文字并检查每行右边界。未改动的绘图及文字内容流须逐一保留。

在本目录运行。依赖 [PyMuPDF、fontTools](../C13/requirements.txt) 与 Noto Sans CJK 字体。缺省字体目录为 `/usr/share/fonts`，可通过 `CHEM_FONT_ROOT` 指定。

```bash
python3 english_terms.py --check
python3 english_terms.py
```

第一条核对当前 PDF，第二条从原始文件重新生成并检查。没有完整 Git 历史时，给命令附加 `--input 原始文件.pdf`。要另存样稿，附加 `--output 样稿.pdf`。输入必须是上述原始文件，避免在同一稿件上重复修改。
