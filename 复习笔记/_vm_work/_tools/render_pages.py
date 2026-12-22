# -*- coding: utf-8 -*-
"""Render PDF pages to PNG so they can be read multimodally.

Usage
  python render_pages.py <pdf> <from> <to> <outdir> <prefix> [dpi_scale] [--printed]

<from>/<to> are 0-based PDF indices by default. Pass --printed to give the
coursebook's PRINTED page numbers instead; the +12 offset is applied for you
(measured: PDF idx 36 == printed p24).
"""
import sys, os, fitz

COURSEBOOK_OFFSET = 12


def main():
    args = [a for a in sys.argv[1:] if a != "--printed"]
    printed = "--printed" in sys.argv
    pdf, a, b, outdir, prefix = args[0], int(args[1]), int(args[2]), args[3], args[4]
    scale = float(args[5]) if len(args) > 5 else 1.6
    if printed:
        a += COURSEBOOK_OFFSET
        b += COURSEBOOK_OFFSET
    os.makedirs(outdir, exist_ok=True)
    d = fitz.open(pdf)
    for i in range(a, min(b + 1, d.page_count)):
        pm = d[i].get_pixmap(matrix=fitz.Matrix(scale, scale))
        label = i - COURSEBOOK_OFFSET if printed else i
        fn = os.path.join(outdir, "%s%03d.png" % (prefix, label))
        pm.save(fn)
        print("%s  %dx%d  %dKB" % (fn, pm.width, pm.height, os.path.getsize(fn) // 1024))
    print("rendered %d pages" % (min(b + 1, d.page_count) - a))


if __name__ == "__main__":
    main()
