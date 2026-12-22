# -*- coding: utf-8 -*-
"""Build a self-contained revision-note HTML (and optional PDF) from hand-written Markdown.

Code renders only. Every word of prose is hand-written in the .md file.

Layout is the ORIGINAL physics layout on purpose: full-width sheet, symmetric
margins, no right-hand note gutter, break-inside:avoid on boxes/tables/figures.
The only CSS addition versus the physics build is `.example`, which the markdown
has always referenced (`<div class="box example">`) but which was never defined,
so worked-example boxes fell back to a plain grey border.

Usage
  python build_chem.py <in.md> <out.html> [--pdf out.pdf]
"""
import sys, os, re, base64, mimetypes, subprocess, glob

CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body {
  font-family: "Cambria","Georgia","Microsoft YaHei",serif;
  font-size: 10.6pt; line-height: 1.62; color: #1b1b1b; margin: 0;
  background: #e9edf2;
}
/* .sheet = the printable page: full-width content, symmetric margins (no note gutter). */
.sheet {
  background:#fff; max-width: 210mm; margin: 16px auto; position: relative;
  padding: 18mm 18mm 20mm 18mm;
  box-shadow: 0 2px 14px rgba(0,0,0,.18);
}
@media print {
  body { background:#fff; }
  .sheet { margin:0; max-width:none; box-shadow:none; padding: 15mm 16mm 16mm 16mm; }
}
h1 { font-size: 21pt; color: #0b5394; margin: 0 0 2pt 0; }
h1 .sub { display:block; font-size: 11pt; color:#666; font-weight: normal; margin-top:3pt;}
.h1rule { border:0; border-top:3px solid #0b5394; margin: 6pt 0 14pt 0; }
h2 { font-size: 15pt; color:#fff; background:#1155cc; padding:5pt 9pt; border-radius:4px;
     margin: 20pt 0 9pt 0; break-after: avoid; }
h3 { font-size: 12.4pt; color:#0b5394; margin: 14pt 0 5pt 0; border-bottom:1px solid #d7e3f5;
     padding-bottom:2pt; break-after: avoid; }
h4 { font-size: 11pt; color:#333; margin: 10pt 0 4pt 0; break-after: avoid;}
p { margin: 5pt 0; orphans: 3; widows: 3; }
ul,ol { margin: 4pt 0 6pt 0; padding-left: 20pt; break-inside: avoid; }
li { margin: 2.5pt 0; break-inside: avoid; }
strong { color:#0b3d6b; }
code { background:#f1f3f4; padding:1px 4px; border-radius:3px; font-family:"Consolas",monospace; font-size:9.6pt;}
table { border-collapse: collapse; width: 100%; margin: 7pt 0; font-size: 9.9pt; break-inside: avoid;}
th,td { border:1px solid #c3ccd6; padding:4pt 7pt; text-align:left; vertical-align:top;}
th { background:#eaf1fb; color:#0b3d6b; }
tr:nth-child(even) td { background:#f7faff; }
figure { margin: 10pt auto; text-align:center; break-inside: avoid; }
figure img { max-width: 82%; border:1px solid #e2e2e2; border-radius:4px; padding:4px; background:#fff;}
figcaption { font-size: 9pt; color:#666; font-style: italic; margin-top:4pt; }
.box { border-left:5px solid #999; border-radius:5px; padding:7pt 11pt; margin:9pt 0; break-inside: avoid; }
.box .label { font-weight:bold; font-size:9.4pt; letter-spacing:.3px; display:block; margin-bottom:3pt; }
.box p { margin:3pt 0; }
.syllabus  { background:#e8f0fe; border-color:#1a73e8; }
.syllabus .label { color:#1a67d2; }
.definition{ background:#fff; border-color:#0b5394; border:1px solid #b8cce6; border-left:5px solid #0b5394;}
.definition .label{ color:#0b5394; }
.standard  { background:#e6f4ea; border-color:#1e8e3e; }
.standard .label { color:#187a36; }
.corrected { background:#fce8e6; border-color:#d93025; }
.corrected .label { color:#c5221f; }
.extension { background:#f1f3f4; border-color:#80868b; }
.extension .label { color:#5f6368; }
.tip { background:#fef7e0; border-color:#f9ab00; }
.tip .label { color:#b06000; }
.exam { background:#f3e8fd; border-color:#8e24aa; }
.exam .label { color:#7b1fa2; }
h2.examhead { background:#7b1fa2; }
.example { background:#e8f6f8; border-color:#0f8b9e; }
.example .label { color:#0b6b7a; }
.cn { color:#333; }
.eq { text-align:center; font-style: italic; margin:7pt 0; font-size:11pt; }
.muted { color:#777; font-size:9pt; }
""".strip()


def inline_images(html, base):
    """Embed every local <img> as a data URI so the .html is one portable file."""
    def repl(m):
        pre, src, post = m.group(1), m.group(2), m.group(3)
        if src.startswith("data:") or src.startswith("http"):
            return m.group(0)
        path = src if os.path.isabs(src) else os.path.join(base, src)
        if not os.path.exists(path):
            sys.stderr.write("WARN missing image: %s\n" % path)
            return m.group(0)
        mime = mimetypes.guess_type(path)[0] or "image/png"
        b = base64.b64encode(open(path, "rb").read()).decode()
        return "%sdata:%s;base64,%s%s" % (pre, mime, b, post)
    return re.sub(r'(<img[^>]*?src=")([^"]+)("[^>]*?>)', repl, html)


def find_browser():
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    cands = glob.glob(os.path.expandvars(
        r"%LOCALAPPDATA%\ms-playwright\chromium-*\chrome-win*\chrome.exe"))
    cands += [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]
    for c in cands:
        if os.path.exists(c):
            return c
    return None


def lint(md, html):
    """Catch the render bugs this project has actually hit before."""
    warn = []
    for pat, msg in [(r"\$[^$\n]{1,60}\$", "LaTeX math left in ($...$) - use Unicode sup/sub"),
                     (r"\\bar|\\text|\\frac", "LaTeX macro left in")]:
        for m in re.finditer(pat, md):
            warn.append("%s: %r" % (msg, m.group(0)[:50]))
    # a '-' bullet directly after a non-blank line inside a markdown="1" div
    for m in re.finditer(r"\n([^\n\-|<>].*[^\n])\n(- )", md):
        warn.append("list not preceded by blank line, near: %r" % m.group(1)[-45:])
    if re.search(r"\{\.\w+\}", html):
        warn.append("attr_list braces leaked into HTML - is the attr_list extension on?")
    # Check the OUTPUT, not the source: any literal ** that survived is an unclosed
    # emphasis run. (Physics T2 shipped one, from `*... **tangent***` - three
    # trailing asterisks are ambiguous. Write `*...* **tangent**` instead.)
    for m in re.finditer(r"\*\*", html):
        warn.append("literal ** survived into HTML near: %r" % html[max(0, m.start() - 60):m.end() + 20])
    # Boxes whose class has no styling rule.
    for m in set(re.findall(r'class="box (\w+)"', html)):
        if ".%s " % m not in CSS and ".%s{" % m not in CSS and ".%s  " % m not in CSS:
            warn.append("box type '%s' has no CSS rule - it will render as a plain grey box" % m)
    # markdown="1" is required or the div's contents stay unparsed.
    for m in re.finditer(r"<div class=\"box [^\"]+\"(?! markdown)", md):
        warn.append("box div missing markdown=\"1\": %r" % m.group(0))
    return warn


def main():
    md_path = sys.argv[1]
    out_html = os.path.abspath(sys.argv[2])
    pdf_out = None
    if "--pdf" in sys.argv:
        pdf_out = os.path.abspath(sys.argv[sys.argv.index("--pdf") + 1])
    os.makedirs(os.path.dirname(out_html), exist_ok=True)
    base = os.path.dirname(os.path.abspath(md_path))
    import markdown
    text = open(md_path, encoding="utf-8").read()
    body = markdown.markdown(text, extensions=[
        "tables", "fenced_code", "attr_list", "sane_lists", "md_in_html", "footnotes"])
    title = os.path.splitext(os.path.basename(out_html))[0]
    html = ('<!doctype html><html lang="zh"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>%s</title><style>%s</style></head><body><div class="sheet">%s</div>'
            '</body></html>' % (title, CSS, body))
    html = inline_images(html, base)
    open(out_html, "w", encoding="utf-8").write(html)
    print("HTML %s  (%d KB)" % (out_html, os.path.getsize(out_html) // 1024))

    for w in lint(text, html):
        print("  LINT:", w)

    if pdf_out:
        br = find_browser()
        if not br:
            print("  no Chrome/Edge found; skipping PDF (open the HTML and Ctrl+P instead)")
            return
        profile = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_chrome_pdf_profile")
        cmd = [br, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
               "--run-all-compositor-stages-before-draw", "--virtual-time-budget=10000",
               "--user-data-dir=" + profile, "--print-to-pdf=" + pdf_out,
               "file:///" + out_html.replace("\\", "/")]
        subprocess.run(cmd, capture_output=True, text=True)
        if os.path.exists(pdf_out):
            print("PDF  %s  (%d KB)" % (pdf_out, os.path.getsize(pdf_out) // 1024))
        else:
            print("  PDF not produced by", br)


if __name__ == "__main__":
    main()
