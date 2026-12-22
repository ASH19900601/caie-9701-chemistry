"""Extract C11 figures from the local coursebook and the original papers located via topics in questions.jsonl."""
from pathlib import Path
import sys, json, fitz
here=Path(__file__).resolve().parent
chem=Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[2]
fig=here/'figs'
fig.mkdir(exist_ok=True)
book=fitz.open(chem/'教材'/'12_p260-271.pdf')
base=chem/'化学真题逐题索引'
items=[json.loads(l) for l in (base/'questions.jsonl').read_text(encoding='utf-8-sig').splitlines() if l.strip()]
sources={x['id']: x for x in items if any(s.startswith('11.') for s in x['topics'])}
def crop(pg,name,box):
    pg.get_pixmap(clip=fitz.Rect(box),matrix=fitz.Matrix(3,3)).save(fig/(name+'.png'))
for name,n,box in [
    ('colour',262,(416,266,722,468)),
    ('layer',264,(420,617,718,835)),
    ('silver',266,(418,576,700,781)),
    ('hcl',267,(65,501,359,634)),
    ('cold',268,(409,497,732,548)),
    ('hot',268,(409,837,731,914)),
    ('water',269,(54,189,382,247))]:
    crop(book[n-260],name,[a/1.26 for a in box])
sme=fitz.open(next((chem/'SME_Chem_Notes').glob('11*/physical-properties*.pdf')))
crop(sme[2],'xx',[a/.72 for a in (38,75,402,267)])
crop(sme[3],'ff',[a/.72 for a in (69,122,397,340)])
for name,iid,box in [
    ('values','m25_22/Q3(a)(i)',(43,146,548,272)),
    ('trends','m25_12/Q23',(94,284,547,543)),
    ('nine','w21_11/Q16',(68,244,529,361)),
    ('extract','s22_13/Q22',(164,97,440,294)),
    ('uvw','m25_12/Q19',(150,111,464,203)),
    ('hx','m17_22/Q2(a)(iii)',(121,118,479,193)),
    ('bars','s16_13/Q17',(88,111,551,282)),
    ('ions','s22_22/Q2(d)',(41,325,548,493)),
    ('again','w16_12/Q16',(79,412,548,528)),
    ('isomer','m25_12/Q32',(71,322,548,374)),
    ('multi','w25_11/Q30',(222,123,400,226)),
    ('salts','w25_24/Q1(c)(i)',(39,105,550,260)),
    ('sulfur','m21_22/Q2(c)(i)',(100,253,523,363)),
    ('ratio','w19_12/Q15',(97,304,504,333)),
    ('tests','w23_21/Q1(c)',(80,380,525,516))]:
    x=sources[iid];d=fitz.open(base/x['qp_source'])
    crop(d[x['qp_pages'][0]-1],name,box)
