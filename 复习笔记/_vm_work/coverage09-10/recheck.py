"""Check the archived QP/MS against both analyses and the revised coverage decisions.

Read-only. The page map and judgements are editorial. A text match cannot assess
an explanation, a graph, an electron diagram or whether an answer earns a mark.
"""
from collections import Counter
import csv
import json
from pathlib import Path
import re

import fitz
from lxml import html

HERE = Path(__file__).resolve().parent
NOTES = HERE.parents[1]
ARCHIVE = NOTES.parent / "化学真题逐题索引"


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def clean(value):
    return " ".join(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", value).split())


def index(name):
    rows = table(HERE / name)
    out = {row["题库ID"]: row for row in rows}
    assert len(rows) == len(out), f"duplicate ID in {name}"
    return out


def unit(n, title, db, pages):
    with fitz.open(NOTES / f"主题{n}_{title}.pdf") as pdf:
        for page in pdf:
            pages[f"{n}p{page.number + 1}"] = clean(page.get_text())

    manifest = table(HERE.parent / f"C{n}" / "questions.tsv")
    doc = html.fromstring((NOTES / f"主题{n}_逐题分析.html").read_bytes().decode("utf-8"))
    rows = doc.xpath("//article")
    by_key = {row.get("id")[1:]: row for row in rows}
    assert len(rows) == len(by_key) == len(manifest) == len({r["question_id"] for r in manifest})
    tagged, cross = {}, set()
    for item in manifest:
        qid = item["question_id"]
        q = db[qid]
        assert qid == q["canonical_id"] and q["answer_kind"] in {"key", "ms"}, qid
        row = by_key[item["key"]]
        assert qid in row.get("data-key") and row.get("data-part") == q["paper_type"], qid
        assert f"{n}p{row.get('data-page')}" in pages, qid
        # Include any shared stem (including the old P1 combination key), then QP and MS.
        expected = [clean(q[k]) for k in ("context", "question_text", "answer") if q[k].strip()]
        shown = [clean(t.text_content()) for t in row.xpath('.//div[@class="detail"]')]
        assert expected == shown and q["answer"].strip(), (qid, "QP/MS changed")
        if q["paper_type"] == "P1":
            assert q["answer"].strip() in {"A", "B", "C", "D"}, qid
            assert clean(row.xpath('.//span[@class="result"]')[0].text_content()) == "答案 " + expected[-1], qid
        if item["coverage"] == "tag":
            tagged[qid] = (str(n), item["key"])
        else:
            assert item["coverage"] == "cross"
            cross.add(qid)
    assert set(tagged) == {k for k, q in db.items() if q["canonical_id"] == k
                           and q["answer_kind"] != "withdrawn"
                           and any(t.startswith(f"{n}.") for t in q["topics"])}
    return tagged, cross


def main():
    with (ARCHIVE / "questions.jsonl").open(encoding="utf-8") as stream:
        db = {q["id"]: q for q in map(json.loads, stream)}
    old = index("audit.tsv")
    checks = index("recheck.tsv")
    pages, tagged, cross = {}, {}, set()
    for n, title in [(9, "周期性"), (10, "第2族")]:
        core, more = unit(n, title, db, pages)
        assert not tagged.keys() & core.keys()
        tagged.update(core)
        cross.update(more)
    cross.difference_update(tagged)
    assert tagged.keys() == old.keys() and len(old) == 626 and len(cross) == 351

    for k, detail in checks.items():
        q = db[k]
        prev = old[k]["判定"] if k in old else ("跨章" if k in cross else "补查")
        assert detail["修订前"] == prev and detail["复核要点"].strip(), k
        assert q["canonical_id"] == k and q["answer_kind"] in {"key", "ms"}, k
        if k not in old:
            assert detail["修订后"] == prev
        assert q["question_text"].strip() and q["answer"].strip() and q["qp_images"] and q["ms_images"], k
        texts = [pages[p] for p in detail["成稿页"].split(",")]
        for phrase in detail["正文定位词"].split("|"):
            assert phrase and any(clean(phrase) in t for t in texts), (k, phrase)

    counts, moves = Counter(), Counter()
    for k, row in old.items():
        assert (row["单元"], row["逐题索引"]) == tagged[k], k
        assert db[k]["paper_type"] == row["卷别"]
        if k in checks:
            decision, refs = checks[k]["修订后"], checks[k]["成稿页"]
        else:
            decision, refs = row["判定"], row["相关页"]
        assert all(pages[p] for p in refs.split(",")), k
        assert decision in ("A", "B", "C", "D")
        counts[row["单元"], row["卷别"], decision] += 1
        if row["判定"] != decision:
            moves[row["判定"], decision] += 1
    assert moves == {("B", "A"): 13, ("C", "A"): 2}
    for n in ("9", "10"):
        for paper in ("P1", "P2"):
            print(n, paper, {grade: counts[n, paper, grade] for grade in "ABCD"})
    other = checks.keys() - old.keys() - cross
    assert other == {"m20_22/Q1(b)", "w22_22/Q1(d)(i)", "s24_21/Q2(c)(iii)"}
    print(f"{len(old)} tagged + {len(cross)} cross + {len(other)} additional. "
          f"{len(checks)} focused checks, {sum(moves.values())} revised decisions.")


if __name__ == "__main__":
    main()
