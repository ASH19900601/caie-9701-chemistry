"""Produce a static web edition of the validated offline atlas in an empty dist/."""
from pathlib import Path
import base64, hashlib, json, re, sys
import fitz

SOURCE = Path(__file__).resolve().parents[2] / '9701_Reaction_Map.html'
out = Path(sys.argv[1]).resolve()
out.mkdir(exist_ok=True, parents=True)
if any(out.iterdir()):
    sys.exit('Choose an empty output directory.')
assets = out / 'assets'
assets.mkdir()
html = SOURCE.read_text(encoding='utf-8')
before, raw = html.split('const D=', 1)
data, after = raw.split(';\nconst N=', 1)
records = json.loads(data)
images = records['images']
assert len(images) == 92 and len(records['rx']) == 47
for key, url in images.items():
    header, encoded = url.split(',', 1)
    assert header == 'data:image/webp;base64'
    blob = base64.b64decode(encoded, validate=True)
    assert blob.startswith(b'RIFF') and blob[8:12] == b'WEBP'
    target = assets / (hashlib.sha256(blob).hexdigest()[:24] + '.webp')
    target.write_bytes(blob)
    images[key] = target.relative_to(out).as_posix()

packed = json.dumps(records,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html = before + 'const D=' + packed + ';\nconst N=' + after
html = html.replace('所有页面已嵌入文件。','原页按需加载。')
html = html.replace('本文件供考前学习。','本站供考前学习。').replace('请用支持 JavaScript 的浏览器打开本文件。','请在浏览器中开启 JavaScript 后重新加载。')
html = html.replace('chain.at(-1)', 'chain[chain.length-1]')
html = html.replace('id="scan" style=', 'id="scan" decoding="async" style=')
# Retain the same dialog controls on iPadOS versions predating native dialog.
html = html.replace("const $=id=>document.getElementById(id)", """const $=id=>document.getElementById(id)
const reader=$('modal')
if(!reader.showModal){
 reader.showModal=()=>{reader.open=true;reader.setAttribute('open','');reader.classList.add('legacy-reader')}
 reader.close=()=>{reader.open=false;reader.removeAttribute('open')}
}
document.addEventListener('error',event=>{
 const image=event.target
 if(image.tagName!=='IMG'||!image.closest('#modalbody,#detail'))return
 const retry=document.createElement('button')
 retry.className='outline full'
 retry.textContent='图片加载失败，点此重试'
 retry.onclick=()=>{retry.replaceWith(image);image.src=image.src}
 image.replaceWith(retry)
},true)""")
extra = """
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
#detail p:not(.hint),#modalbody p:not(.hint),input[type=search]{font-size:16px}
#modalbody{-webkit-overflow-scrolling:touch}
dialog.legacy-reader[open]{position:fixed;top:4vh;left:2vw;right:2vw;z-index:90;max-height:92vh;margin:auto;box-shadow:0 0 0 100vmax #10265473}
dialog.legacy-reader.paper{height:92vh}
@supports not (height:100dvh){body{height:-webkit-fill-available}html{height:100%}}
"""
html = html.replace('</style>',extra+'</style>',1)
head = """<meta name="description" content="CAIE 9701 AS Chemistry · 探索有机反应网络，查阅制备条件、合成路径和 Chemical tests。">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Reaction Atlas">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="mobile-web-app-capable" content="yes">
<meta name="format-detection" content="telephone=no">
<link rel="icon" type="image/svg+xml" href="atlas.svg">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
"""
html = html.replace('<title>',head+'<title>',1)
# Reuse the program's existing logo on the Home Screen.
logo = re.search(r'<div class="brand"><svg [^>]+>(.*?)</svg>',html).group(1)
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 54 54" width="180" height="180" fill="none"><rect x="-5" y="-5" width="54" height="54" fill="#f9fbff"/>'+logo+'</svg>'
(out/'atlas.svg').write_text(svg)
with fitz.open('svg',svg.encode()) as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(180/doc[0].rect.width,180/doc[0].rect.height)).save(out/'apple-touch-icon.png')
# The small shell, logic and checked dataset are sent together on first visit.
# Keep references relative for both a Sites URL and standalone static hosting.
(out/'index.html').write_text(html, encoding='utf-8')
check = json.loads(html.split('const D=', 1)[1].split(';\nconst N=', 1)[0])
for key,name in check['images'].items():
    check['images'][key]='data:image/webp;base64,'+base64.b64encode((out/name).read_bytes()).decode('ascii')
assert check == json.loads(data)
print('Entry', (out/'index.html').stat().st_size, 'bytes, compared all',len(images),'images and the entire dataset.')
