"""Validate saved PDF, question-by-question records, identifiers and offline references."""
from pathlib import Path
from collections import Counter
from lxml import html
from urllib.parse import unquote
import base64,csv,hashlib,json,re,unicodedata,fitz
here=Path(__file__).resolve().parent
out=here.parents[1]
archive=out.parent/'化学真题逐题索引'
def table(n):
 with (here/n).open(encoding='utf8')as f:return list(csv.DictReader(f,delimiter='\t'))
def norm(v):return re.sub(r'\s+','',unicodedata.normalize('NFKC',v).lower())
pdf=out/'主题11_第17族.pdf'
pdfhash=hashlib.sha256(pdf.read_bytes()).hexdigest()
assert pdfhash=='9f55889e8780f72f6f1a966353b0a1bc96b8ec61949e6ad5320ecb5800131518','PDF changed. Review the individual answers against the new version before updating the fingerprint.'
with fitz.open(pdf) as d:
 assert len(d)==len(d.get_toc())==5
 pg={i:norm(''.join(s['text'] for b in p.get_text('dict')['blocks'] for l in b.get('lines',[])
                  for s in l['spans'] if 'Droid' not in s['font'] and s['font']!='Helvetica-Bold'))
     for i,p in enumerate(d,1)}
 for i,p in enumerate(d,1):
  assert '�' not in pg[i] and '□' not in pg[i]
  for w in p.get_text('words'):assert w[0]>42 and w[2]<555 and w[3]<828,(i,w)
  assert p.get_pixmap(matrix=fitz.Matrix(.65,.65)).width>350
evidence={
 'v':['yellow-green gas','red-brown liquid','dark grey solid','more electrons per molecule','simple molecular lattice','volatility decreases'],
 'b':['overlap less effectively','Cl–Cl > Br–Br > I–I','attracted less strongly'],
 'i':['IBr','70','88','permanent dipole'],
 'o':['accepts electrons','more shielding','oxidising power decreases','incoming electron'],
 'r':['2X⁻ → X₂ + 2e⁻','reducing power increases','lost more easily'],
 'd':['Cl₂(aq) + 2Br⁻(aq)','Cl₂(aq) + 2I⁻(aq)','Br₂(aq) + 2I⁻(aq)','oxidise Cl⁻ ions'],
 's':['in hexane','purple','上层','brown'],
 'h':['UV light','H₂(g) + I₂(g) ⇌ 2HI(g)','electronegativity decreases','less vigorous','green colour disappears'],
 't':['HF > HCl > HBr > HI','H 1s orbital','less strongly','H–X bond','2HI(g) ⇌ H₂(g) + I₂(g)','氢键'],
 'a':['dilute nitric acid','Ag⁺(aq) + X⁻(aq) → AgX(s)','white silver chloride','cream silver bromide','yellow silver iodide','partially dissolves','C–I'],
 'f':['donates a proton','NaCl + H₂SO₄','NaBr + H₂SO₄','NaI + H₂SO₄','steamy white fumes'],
 'x':['2HBr + H₂SO₄','2HI + H₂SO₄','6HI + H₂SO₄','8HI + H₂SO₄','effervescence','yellow solid','red-brown vapour','purple vapour'],
 'k':['the same species','3Cl₂ + 6NaOH','Cl₂ + 2OH⁻','5 : 1','3ClO⁻ → 2Cl⁻ + ClO₃⁻','sodium chlorate(V)'],
 'w':['HCl(aq) + HOCl(aq)','HOCl(aq) ⇌ H⁺(aq) + ClO⁻(aq)','kill bacteria by oxidation','partially dissociates']}
guides={r['key']:r for r in table('guides.tsv')}
raw=[json.loads(v)for v in (archive/'questions.jsonl').read_text(encoding='utf-8-sig').splitlines()]
src={q['id']:q for q in raw}
tagged=[q for q in raw if any(c.startswith('11.')for c in q['topics'])]
expect={q['id']for q in tagged if q['id']==q['canonical_id'] and q['answer_kind']!='withdrawn'}
assert len(raw)==5934 and len(tagged)==333 and len(expect)==287
items=table('questions.tsv')
assert len(items)==len(set(r['question_id']for r in items))==459
assert expect=={r['question_id']for r in items if r['coverage']=='tag'}
h=html.fromstring((out/'主题11_逐题分析.html').read_bytes(),parser=html.HTMLParser(encoding='utf-8'))
bank={e.get('id'):base64.b64decode(e.text,validate=True) for e in h.xpath('//script[@id]')}
assert len(bank)==85
articles={r.get('id'):r for r in h.xpath('//article')}
assert len(articles)==459
cnt=Counter()
for r in items:
 q=src[r['question_id']]
 assert q['id']==q['canonical_id']and q['answer_kind'] in ('key','ms')
 assert r['result'] in ('A','C','D')
 a=articles['r'+r['key']]
 assert a.get('data-result')==r['result'] and a.get('data-page')==r['pages']
 assert norm(r['analysis'])in norm(a.xpath('./details/summary')[0].text_content())
 assert q['reference']in a.text_content()
 assert norm(q['answer'])==norm(a.xpath('.//div[@class="detail"]')[-1].text_content()),q['id']
 assert norm(q['question_text'])==norm(a.xpath('.//div[@class="detail"]')[-2].text_content()),q['id']
 if q['context'].strip():assert norm(q['context'])==norm(a.xpath('.//div[@class="detail"]')[-3].text_content())
 urls=[unquote(e.get('href'))for e in a.xpath('.//a')]
 for f in q['qp_images']+q['ms_images']+[q['paper_text']]:assert any(u.endswith('/'+f)for u in urls)
 for c in r['guides']:
  p=int(guides[c]['page']);assert str(p)in r['pages']
  for phrase in evidence[c]:assert norm(phrase)in pg[p],(q['id'],p,phrase)
 files=[z for z in r['offline_images'].split(',')if z]
 refs=a.xpath('.//details[@data-src]/@data-src')
 assert len(files)==len(refs)
 for ref,f in zip(refs,files):assert bank[ref]==(archive/f).read_bytes()
 cnt[r['coverage'],q['paper_type'],r['result']]+=1
print('Records',len(articles),'Images',len(bank),'PDF SHA-256',pdfhash)
for x in ['tag','cross']:
 for y in ['P1','P2']:print(x,y,{z:cnt[x,y,z]for z in 'ACD'})
