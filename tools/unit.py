"""Select a 9701 unit by every topic tag. With --readers, write paper-by-paper reading guides."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "化学真题逐题索引"


def select(unit, raw=False):
    with (DB / "questions.jsonl").open(encoding="utf-8-sig") as f:
        for line in f:
            q = json.loads(line)
            if not any(t.startswith(f"{unit}.") for t in q["topics"]):
                continue
            if raw or (q["id"] == q["canonical_id"] and q["answer_kind"] != "withdrawn"):
                yield q


def readers(unit):
    topic = f"T{unit:02}"
    path = ROOT / "逐题阅读" / topic
    path.mkdir(exist_ok=True, parents=True)
    base = "../../化学真题逐题索引/"
    for paper in ("P1", "P2"):
        qs = [q for q in select(unit) if q["paper_type"] == paper]
        out = [f"# {topic} · {paper}　{len(qs)} 条",
               f"[单元导航](../../README.md) · [本章全部题号]({base}topics/{topic}.md) · [校勘说明]({base}校勘说明.md)",
               "按 topics 保留跨章题，合并相同整卷，跳过撤题。下方为真题和评分材料。表格、结构式、机理、图形与排版以原页为准。共用条件在同题内首次出现时列出。"]
        last = None
        for q in qs:
            paper_no = q["paper"]
            if last != paper_no:
                out.append(f"## {paper_no}　[整卷文本]({base}{q['paper_text']}) · [题卷 PDF]({base}{q['qp_source']})")
                last = paper_no
                context = None
            labels = "、".join(q["topics"])
            marks = f"{q['marks']} 分" if paper == "P2" else "选择题"
            out.append(f"### {q['reference']}　{marks}")
            links = [q["id"], labels]
            for field, label in (("qp_images", "题"), ("ms_images", "MS")):
                for image in q[field]:
                    page = Path(image).stem[2:]
                    links.append(f"[{label} {page}]({base}{image})")
            if q["ms_source"].startswith("https:"):
                links.append(f"[外部评分页]({q['ms_source']})")
            else:
                links.append(f"[评分 PDF]({base}{q['ms_source']})")
            out.append(" · ".join(links))
            if q["context"] and q["context"] != context:
                out.append("共用条件\n\n~~~text\n" + q["context"] + "\n~~~")
            context = q["context"]
            out.append("~~~text\n" + q["question_text"] + "\n~~~")
            kind = {"ms":"MS 文字转写", "key":"官方选项", "blank":"题面推导，原评分图空白",
                    "external_ms":"外部评分页中文整理"}[q["answer_kind"]]
            out.append(f"**{kind}**\n\n~~~text\n{q['answer']}\n~~~")
        (path / (paper + ".md")).write_text("\n\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("unit", type=int, choices=range(1, 23))
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--raw", action="store_true", help="keep repeat papers and withdrawals")
    mode.add_argument("--readers", action="store_true", help="regenerate the two Markdown readers for this unit")
    args = ap.parse_args()
    if args.readers:
        readers(args.unit)
    else:
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
        for row in select(args.unit, args.raw):
            print(json.dumps(row, ensure_ascii=False))
