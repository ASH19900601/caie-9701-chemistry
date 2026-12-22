# -*- coding: utf-8 -*-
"""Crop a figure out of a PDF page using an EXPLICIT pixel box measured off a render.

Deliberately not caption-based: auto-detecting figure bounds from "nearest text block
above the caption" kept swallowing adjacent coloured boxes, or clipping to just the
caption line. So the workflow is: render the page, read it, measure the box in pixels,
pass it here with the scale that render used.

Usage
  python crop_fig.py <pdf> <printed_page> <x0> <y0> <x1> <y1> <render_scale> <out.png> [dpi_scale]

<x0..y1> are pixel coords in the render you measured, <render_scale> is the Matrix
scale that produced it. Output is re-rendered at <dpi_scale> (default 3.0) for print.
"""
import sys, os, fitz

COURSEBOOK_OFFSET = 12


def main():
    pdf, printed = sys.argv[1], int(sys.argv[2])
    x0, y0, x1, y1 = (float(v) for v in sys.argv[3:7])
    rs = float(sys.argv[7])
    out = sys.argv[8]
    dpi = float(sys.argv[9]) if len(sys.argv) > 9 else 3.0
    idx = printed + COURSEBOOK_OFFSET
    d = fitz.open(pdf)
    page = d[idx]
    # measured pixels -> PDF points
    rect = fitz.Rect(x0 / rs, y0 / rs, x1 / rs, y1 / rs)
    pr = page.rect
    if not (rect.x0 >= -1 and rect.y0 >= -1 and rect.x1 <= pr.width + 1 and rect.y1 <= pr.height + 1):
        print("WARN clip %s exceeds page %s" % (rect, pr))
    pm = page.get_pixmap(matrix=fitz.Matrix(dpi, dpi), clip=rect)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    pm.save(out)
    print("%s  %dx%d  %dKB   clip=%s (printed p%d / idx %d)"
          % (out, pm.width, pm.height, os.path.getsize(out) // 1024, rect, printed, idx))
    print("NOW LOOK AT IT - confirm nothing is clipped off and no neighbouring box crept in.")


if __name__ == "__main__":
    main()
