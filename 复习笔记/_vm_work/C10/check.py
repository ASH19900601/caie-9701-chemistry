"""Check Topic 10 outputs and their links to the question archive."""
import base64
import csv
import json
from collections import Counter
from pathlib import Path

import fitz
from lxml import html

HERE = Path(__file__).resolve().parent
NOTES = HERE.parents[1]
ARCHIVE = HERE.parents[2] / "化学真题逐题索引"


def check_pdf():
    with fitz.open(NOTES / "主题10_第2族.pdf") as doc:
        assert len(doc) == len(doc.get_toc()) == 5
        for page in doc:
            text = page.get_text()
            assert len(text) > 460 and "10." in text, page.number
            assert not any(v in text for v in ("\ufffd", "\x00", "9701/", "Paper 1", "Paper 2", "逐题")), page.number
            assert all(b[2] < 563 for b in page.get_text("blocks")), page.number
            assert page.get_pixmap().width > 0
        assert "crust" in doc[1].get_text()
        assert "108 g" in doc[3].get_text()


def check_analysis():
    with (HERE / "questions.tsv").open(encoding="utf-8") as fh:
        manifest = {r["key"]: r for r in csv.DictReader(fh, delimiter="\t")}
    with (ARCHIVE / "questions.jsonl").open(encoding="utf-8") as fh:
        db = {x["id"]: x for x in map(json.loads, fh)}
    tagged = {x["id"] for x in db.values() if x["canonical_id"] == x["id"]
              and x["answer_kind"] != "withdrawn"
              and any(t.startswith("10.") for t in x["topics"])}
    assert tagged == {r["question_id"] for r in manifest.values() if r["coverage"] == "tag"}
    doc = html.fromstring((NOTES / "主题10_逐题分析.html").read_text(encoding="utf-8"))
    rows = doc.xpath("//article")
    assert len(rows) == len(manifest) == len({r["question_id"] for r in manifest.values()}) == 388
    assert {r.get("id") for r in rows} == {"r" + k for k in manifest}
    assert Counter((r.get("data-part"), r.get("data-origin")) for r in rows) == {
        ("P1", "b"): 149, ("P2", "b"): 116, ("P1", "x"): 73, ("P2", "x"): 50}
    assert sum("e" in r.get("data-mode") for r in rows) == 11
    for row in rows:
        entry = manifest[row.get("id")[1:]]
        question = db[entry["question_id"]]
        assert question["id"] in row.get("data-key")
        assert question["answer"].strip()
        assert question["qp_images"] and question["ms_images"]
        assert len(row.xpath('./details/summary/span[@class="note"]')[0].text_content()) > 12
        assert question["reference"] in row.xpath("./details/summary")[0].text_content()
        assert 1 <= int(row.get("data-page")) <= 5
        assert row.xpath(".//a[@target]") and row.xpath('.//div[@class="detail"]')
        assert bool(row.xpath(".//img")) == ("p" in row.get("data-mode"))
        for img in row.xpath(".//img"):
            data = base64.b64decode(img.get("src").split(",", 1)[1], validate=True)
            assert data == (ARCHIVE / img.get("alt")).read_bytes()


if __name__ == "__main__":
    check_pdf()
    check_analysis()
    print("OK: 5 pages, 388 records")
