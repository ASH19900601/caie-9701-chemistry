# -*- coding: utf-8 -*-
"""Dump the text of the SME notes for one topic, so the prose can be read as text
instead of as page images.

SME's print-to-PDF keeps a real text layer, so this is the cheap way in. It strips the
boilerplate that repeats on every page ("Your notes", the copyright/marketing footer,
page numbers) because that is pure noise when reading 11 notes back to back.

Usage
  python sme_text.py <topic_dir_or_number> [outfile]
"""
import sys, os, re, glob

ROOT = os.environ.get("SME_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "SME_Chem_Notes")))

NOISE = [
    r"©\s*20\d\d\s*Save My Exams.*?$",
    r"Get more and ace your exams at savemyexams\.com",
    r"^\s*Your notes\s*$",
    r"^\s*Head to www\.savemyexams\.com.*$",
    r"^\s*Page \d+ of \d+\s*$",
    r"^\s*\d+\s*$",
]


def clean(t):
    for p in NOISE:
        t = re.sub(p, "", t, flags=re.M | re.I)
    t = t.replace("\x03", " ").replace("\xa0", " ")
    t = re.sub(r"[ \t]{2,}", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def main():
    import fitz
    arg = sys.argv[1]
    if arg.isdigit():
        cands = [d for d in os.listdir(ROOT)
                 if os.path.isdir(os.path.join(ROOT, d)) and d.split("-")[0] == arg]
        if not cands:
            print("no topic dir starting with", arg)
            return
        tdir = os.path.join(ROOT, cands[0])
    else:
        tdir = arg if os.path.isabs(arg) else os.path.join(ROOT, arg)
    files = sorted(glob.glob(os.path.join(tdir, "*.pdf")))
    out = []
    for f in files:
        d = fitz.open(f)
        txt = clean("\n".join(p.get_text() for p in d))
        d.close()
        out.append("\n" + "#" * 78 + "\n### SME: %s\n" % os.path.basename(f)[:-4] + "#" * 78 + "\n" + txt)
    blob = "\n".join(out)
    dest = sys.argv[2] if len(sys.argv) > 2 else None
    if dest:
        open(dest, "w", encoding="utf-8").write(blob)
        print("%d notes, %d chars -> %s" % (len(files), len(blob), dest))
    else:
        print(blob)


if __name__ == "__main__":
    main()
