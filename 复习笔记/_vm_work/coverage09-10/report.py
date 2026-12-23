"""Make the two-page audit from the reviewed table. No past-paper text is copied."""
from pathlib import Path
from urllib.parse import quote
from collections import Counter
from functools import lru_cache
from itertools import groupby
import csv, io, json, os, re
import fitz
from fontTools import subset
from fontTools.ttLib import TTFont

here = Path(__file__).resolve().parent
root = here.parents[2]
outfile = here.parents[1] / '主题9-10_真题覆盖核查.pdf'
anchor = '50bca775c459c0fd5b0dde7e6d69e45dc23934e2'
base = 'https://github.com/ASH19900601/caie-9701-chemistry/blob/' + anchor + '/'
data = root / '化学真题逐题索引/questions.jsonl'
with data.open(encoding='utf-8') as f:
    bank = {x['id']: x for x in map(json.loads, f)}
with (here/'audit.tsv').open(encoding='utf-8', newline='') as f:
    records = list(csv.DictReader(f, delimiter='\t'))
index = {x['题库ID']:x for x in records}
assert len(records) == len(index) == 626
for n in ('9','10'):
    ids = {k for k,x in bank.items() if x['canonical_id']==k and x['answer_kind']!='withdrawn'
           and any(t.startswith(n+'.') for t in x['topics'])}
    assert ids == {k for k,r in index.items() if r['单元']==n}
    with (here.parent/('C'+n)/'questions.tsv').open(encoding='utf-8') as f:
        keys = {r['question_id']:r['key'] for r in csv.DictReader(f, delimiter='\t') if r['coverage']=='tag'}
    assert ids == keys.keys()
    for k in ids:
        r = index[k]
        assert keys[k] == r['逐题索引'] and bank[k]['paper_type'] == r['卷别']
        assert r['判定'] in ('A','B','C','D') and (r['判定']=='A' or r['需注意'])
        assert re.fullmatch(r'(9p[1-7]|10p[1-5])(,(9p[1-7]|10p[1-5]))*',r['相关页'])
assert Counter(x['判定'] for x in records) == dict(A=579,B=13,C=23,D=11)
home = Path(os.environ.get('CHEM_FONT_ROOT','/usr/share/fonts'))
fonts = {}
for k,face in [('r','Regular'),('b','Bold')]:
    fonts[k] = fitz.Font(fontfile=str(home/('truetype/dejavu/DejaVuSans-'+face+'.ttf' if k=='b' else 'truetype/dejavu/DejaVuSans.ttf')))
nav='143454'
blue='16569E'
green='006C69'
gray='43596E'
ink='182D42'
thin='BFCDDC'
bg='EFF5FB'
left,right=39,556
pages=[]
used={k:set() for k in 'rbhj'}
@lru_cache(None)
def glyph(c,k):
    if ord(c)>=11904 or c in '。？！、（），《》「」【】～　' or not fonts[k].has_glyph(ord(c)):
        return ('j' if k=='b' else 'h'), 1
    return k, fonts[k].glyph_advance(ord(c))
def txt(x,y,s,size=10.7,k='r',col=ink,pos='l',limit=None):
    st=str(s)
    w=sum(glyph(c,k)[1] for c in st)*size
    if limit is not None and w>limit: print('width',round(w,2),limit,st)
    if pos=='c': x-=w/2
    if pos=='r': x-=w
    if x+w>right+1: print('overflow',round(x+w,2),st)
    for key,cs in groupby(st,key=lambda c:glyph(c,k)[0]):
        a=''.join(cs)
        used[key].update(a)
        ops.append(('text',x,y,a,size,key,col))
        x+=sum(glyph(c,k)[1] for c in a)*size
    return x
def rect(x,y,w,h,col):
    ops.append(('rect',x,y,x+w,y+h,col))
def link(x,y,label,path,sz=8.6):
    x2=txt(x,y,label,sz,'r',blue)
    ops.append(('url',x,y-sz-1,x2,y+2,base+quote(path,safe='/')))
    return x2
def refs(y,keys,x=left):
    for key in keys.split():
        qp=key.endswith('*')
        k=key.rstrip('*')
        rec=bank[k]
        if rec['paper_type']=='P1': qp=True
        p=rec['qp_images'][-1] if qp else rec['ms_images'][0]
        x=link(x,y,k.replace('/',' '),'化学真题逐题索引/'+p)+14
def start(title,remark,no):
    global ops
    ops=[]
    pages.append((title,ops))
    rect(left,29,22,3,green)
    txt(left+31,34,'9701    /    AS CHEMISTRY      +      2015–2025',8.5,'b',green)
    txt(right,34,'背诵笔记核查     /     P1  +  P2',9,'b',gray,'r')
    txt(left,72,title,22,'b',nav)
    txt(left,97,remark,11.1,'r',ink)
    rect(left,793,right-left,.65,thin)
    txt(left,810,'蓝色题号可打开原页。P1 链接题目，P2 优先链接评分标准。',8.65,'r',gray)
    txt(right,810,'09 + 10     /     0'+str(no)+'    OF    02',8.5,'b',green,'r')
def section(y,title):
    rect(left,y-12,3.5,15,green)
    txt(left+12,y,title,13.6,'b',nav)
def label(y,pg,t):
    txt(left,y,pg,9.8,'b',green)
    txt(left+63,y,t,11,'b',nav)
def line(y,s,indent=63,color=ink,siz=10.45):
    txt(left+indent,y,s,siz,'r',color)
def render():
    payload={}
    for key,chars in used.items():
        if key in 'hj':
            font=TTFont(str(home/'opentype/noto'/('NotoSansCJK-'+('Bold' if key=='j' else 'Regular')+'.ttc')),fontNumber=2)
        else:
            font=TTFont(str(home/'truetype/dejavu'/('DejaVuSans-Bold.ttf' if key=='b' else 'DejaVuSans.ttf')))
        assert not set(ord(c)for c in chars)-set(font.getBestCmap())
        ss=subset.Subsetter(options=subset.Options(retain_gids=True))
        ss.populate(text=''.join(chars))
        ss.subset(font)
        buf=io.BytesIO()
        font.save(buf)
        payload[key]=buf.getvalue()
    def rgb(s):
        return tuple(bytes.fromhex(s)[i]/255 for i in range(3))
    doc=fitz.open()
    for title,cmds in pages:
        p=doc.new_page(width=595.28,height=841.89)
        for k,data in payload.items():p.insert_font(fontname='Face'+k,fontbuffer=data)
        for kind,x,y,*v in cmds:
            if kind=='text':
                s,sz,k,col=v
                p.insert_text((x,y),s,fontname='Face'+k,fontsize=sz,color=rgb(col))
            elif kind=='rect':
                r,b,col=v
                p.draw_rect((x,y,r,b),color=None,fill=rgb(col))
            elif kind=='url':
                r,b,url=v
                p.insert_link(dict(kind=fitz.LINK_URI,uri=url,**{'from':fitz.Rect(x,y,r,b)}))
    doc.set_toc([[1,t,i]for i,(t,_)in enumerate(pages,1)])
    doc.set_metadata({'title':'主题 9、10 的笔记够用吗？ | CAIE AS Chemistry 9701','subject':'2015–2025 · 真题与评分标准核查'})
    doc.save(outfile,garbage=4,deflate=True)
    doc.close()

start('第 9、10 单元的笔记够用吗？','626 道题或小问中，579 项能用现稿作答。保留现有表格，优先补名称和容易漏写的解释。',1)
cols=[98,214,316,407,500]
rect(left,115,right-left,24,nav)
for x,s in zip(cols,['单元与题量','可作答','易漏答','需其他章','特定题设']):
    txt(x,131,s,10,'b','FFFFFF','c')
for j,(n,t) in enumerate([('9','09  周期性'),('10','10  第 2 族')]):
    sub=[x for x in records if x['单元']==n]
    cnt=Counter(x['判定'] for x in sub)
    y=139+28*j
    rect(left,y,right-left,28,bg if j==0 else 'F6F9FB')
    for i,(x,s) in enumerate(zip(cols,[t+'  ·  '+str(len(sub))]+[cnt[c] for c in 'ABCD'])):
        txt(x,y+18.6,s,10.1 if i==0 else 11.4,'b' if i<2 else 'r',green if i==1 else ink,'c')
line(213,'共 311 道 P1 和 315 个 P2 小问。按题库标签去重、剔除撤题，每项只计一次，不按分值加权。',0,gray,9.8)
line(230,'可作答指借助两章正文、题给信息及常规读图、配平和计算，能选出答案或写齐一组得分点。',0,gray,9.8)
line(247,'其余三栏按主要障碍归类。标签外的跨章题单独核查，不计入总数。以上数量不能用来预测得分。',0,gray,9.8)
section(281,'09    周期性   ·   先补考场上需要直接写出的词')
label(309,'第 4、6 页','化学式写对了，遇到 name 还要写出英文名称')
line(330,'H₃PO₄   phosphoric(V) acid        SiCl₄   silicon(IV) chloride 或 silicon tetrachloride',63,green,10.75)
line(350,'四道题都问到了磷酸的英文名。两个名称分别标在氧化物和氯化物的表里，各写一次即可。')
refs(368,'m17_22/Q1(b)(iii) w20_22/Q2(c) s21_23/Q3(a)(iii) m25_22/Q1(b)(iv) s24_21/Q2(a)(ii)',left+63)
label(399,'第 2 页','问晶格类型时，要把结构和成键说全')
line(420,'Na–Al   giant metallic       Si   giant covalent       P₄, S₈, Cl₂   simple molecular',63,green,10.8)
line(440,'导电性那段已经解释了电子怎样移动。写晶格时，只写 metallic 会漏掉 giant。')
refs(458,'s25_24/Q1(a) w24_22/Q3(d)',left+63)
label(489,'第 3 页','同一组氯化物中，氯的氧化数也要交代')
line(510,'From NaCl to SiCl₄, the oxidation number of the Period 3 element rises from +1 to +4.',63,green,10.2)
line(528,'Chlorine has an oxidation number of −1 in all four chlorides.',63,green,10.2)
line(548,'第 3 页已解释价态上升的原因。若题目问双方，还要交代氯在这些化合物中均为 −1。')
refs(566,'s18_21/Q3(c)(i) m25_22/Q1(a)(i)',left+63)
section(599,'哪些内容已经够用？')
line(624,'看白雾还要看液体。第 6 页已写明 SiCl₄ 和 PCl₅ 水解都能产生白雾。前者另有白色 SiO₂ 沉淀，',0)
line(642,'后者完全水解后溶液澄清。再结合第 5 页白色沉淀能否溶于过量 NaOH，也能区分 Al³⁺ 和 Mg²⁺。',0)
refs(661,'s25_22/Q1(b)(iii) m25_12/Q20 w25_12/Q23')
line(691,'Al₂Cl₆ 点叉图。第 7 页的两条配位键足以画骨架。若问孤对电子，端氯各 3 对、桥氯各 2 对，',0)
line(709,'所以共有 4 × 3 + 2 × 2 = 16 对。在原图边标出两类氯的孤对数，也能用来推同型二聚体。',0)
refs(728,'s20_13/Q9 w22_22/Q2(c)(i)')
rect(left,745,right-left,34,bg)
line(766,'AlCl₃ 溶液的 pH 随浓度而变。保留水合铝离子释出 H⁺ 的解释，遇到题给 pH 再按条件判断。',11,nav,10.1)

start('第 10 单元   /   第 2 族','现稿的反应、热分解和溶解度足以支撑多数题。优先补氧化物熔点的解释，再补实验现象。',2)
section(137,'最容易混淆的是金属和氧化物的熔点')
line(162,'第 1 页讲的是金属。题库另有一道归在“物态”的题，给出 MgO 至 BaO 的熔点，要求解释变化。',0)
line(181,'沿族向下，M²⁺ 半径增大。金属和氧化物中与它相互吸引的粒子不同，写解释时要分清。',0)
rect(left,197,right-left,79,bg)
txt(left+13,218,'金属 M',10.5,'b',nav)
txt(left+116,218,'Attraction between M²⁺ ions and delocalised electrons weakens.',10.4,'r',ink)
rect(left+13,228,490,.6,thin)
txt(left+13,248,'氧化物 MO',10.5,'b',green)
txt(left+116,248,'The M²⁺ ions get larger, but their charge stays the same.',10.4,'r',green)
txt(left+116,265,'The electrostatic attraction between M²⁺ and O²⁻ ions weakens.',10.4,'r',green)
line(293,'熔化氧化物所需的能量随之减少。MgO 中离子间吸引力强，熔点高，适合做耐火材料。',0)
refs(312,'m20_22/Q1(b) s15_23/Q2(c) s16_21/Q3(b)(iii) s15_12/Q14')
section(348,'实验和应用题要写出能观察到的结果')
label(375,'第 4 页','用加热区分 MgCO₃、Mg(NO₃)₂ 和 MgO')
line(396,'Both salts lose mass. Only the nitrate gives brown fumes. MgO remains unchanged.',63,green,10.35)
line(416,'两种盐最后都留下白色 MgO。只写白色残渣，无法区分样品。')
refs(434,'s21_22/Q1(f)(i)',left+63)
label(462,'第 3 页','选择石灰石处理多雨地区的酸性土壤')
line(483,'CaCO₃ is less soluble than Ca(OH)₂, so less is washed away by rain.',63,green)
line(503,'两者都能中和酸。比较题要写出溶解度差异，并解释它怎样影响使用效果。')
refs(521,'w16_21/Q3(c)(ii)',left+63)
section(556,'三类题可以省下背诵篇幅')
line(581,'等质量比较产气量。完全分解 1 mol 无水盐，碳酸盐放出 1 mol 气体，硝酸盐放出 2.5 mol。比较',0)
line(600,'每克产气量时，分别用 1 或 2.5 除以对应的摩尔质量。只求 O₂ 时，每摩尔硝酸盐按 0.5 mol 算。',0)
refs(619,'m22_12/Q20 s25_12/Q23 w25_11/Q20')
line(646,'跨章现象。SrI₂ 与浓硫酸反应时，第 5 页能推出白色 SrSO₄ 沉淀。结合第 11 单元的 I⁻ 还原性，',0)
line(665,'还可写出碘的紫色蒸气。遇到题目已给出 Mg₃N₂ 水解产物时，直接配平即可。',0)
refs(684,'m23_22/Q2(d)(i) s24_21/Q2(c)(ii)*')
line(711,'特定条件。热稳定性给出分解难易顺序，不能单凭它断定某个火焰能分解哪些盐。旧卷中金属',0)
line(730,'与硝酸的特定产物也不宜写入通式。现行 10.1.1 指定的酸是稀盐酸和稀硫酸。',0)
refs(749,'w16_12/Q35 m18_22/Q3(a)(i)')
line(778,'核查版本  50bca77     ·     第 9 单元 7 页，第 10 单元 5 页     ·     逐题记录与原页链接独立保存。',0,gray,9.6)
render()
