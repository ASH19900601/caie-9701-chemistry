"""Reconstruct the 677-page working PDF in the original order without rasterising pages."""
from pathlib import Path
import json
import fitz

root = Path(__file__).resolve().parents[1]
book = root / "教材"
out = root / "Chemistry.pdf"
if out.exists():
    raise FileExistsError(out)
with fitz.open() as result:
    for part in json.loads((book / "chapters.json").read_text(encoding="utf-8")):
        with fitz.open(book / part["file"]) as src:
            result.insert_pdf(src)
    result.save(out)
    print(out, result.page_count, "pages")
