"""Map labels, original page anchors, AS mechanisms and source reconciliation."""
# id | class | general structure (or labelled example) | group / scope | displayed example | family | sources | search
table = """
alk|Alkane|CₙH₂ₙ₊₂|No functional group|Ethane|blue|13.1 13.2 14.1|hydrocarbon saturated methane
ene|Alkene|>C=C<|C=C bond|Ethene|blue|13.1 14.6 14.11|hydrocarbon unsaturated propene pi bond
pol|Addition polymer|[–CH₂–CH₂–]ₙ|Repeat unit · poly(ethene)|Poly(ethene)|blue|20.1 20.2 20.4 14.13|monomer polyethene polymerisation PVC
gas|Combustion products|CO₂ / CO / C …|Complete / incomplete combustion|Carbon dioxide|slate|14.2 16.4 20.4 12.7 12.8|carbon monoxide soot gases oxygen
rx|Halogenoalkane|R–X|Halogen · X = Cl, Br, I …|Bromoethane|blue|13.1 15.1 15.2 15.4 15.5 21.2|C-X alkyl halide chloride bromoalkane fluoroalkane iodoalkane chloroalkane halide
vic|Vicinal dihalide|–C(X)–C(X)–|Two adjacent C–X bonds|1,2-Dibromoethane|blue|14.6 15.1 21.2|dihalogenoalkane dibromide halogen
di|Vicinal diol|–C(OH)–C(OH)–|Hydroxyl × 2|Ethane-1,2-diol|pink|14.11 16.1 21.2|diol glycol adjacent alcohol hydroxy
oh|Alcohol|R–OH|Hydroxyl · 共用反应|Ethanol|pink|13.1 16.1 16.2 16.3|hydroxy -OH hydroxyl group
p|Primary alcohol|RCH₂OH|Hydroxyl · 1°|Ethanol|pink|16.2 16.3 16.6 21.3|1° hydroxy R-CH2OH
s|Secondary alcohol|R₂CHOH|Hydroxyl · 2°|Propan-2-ol|pink|16.2 16.3 16.5 21.3|2° hydroxy
t|Tertiary alcohol|R₃COH|Hydroxyl · 3°|2-Methylpropan-2-ol|pink|16.2 16.3 16.5|3° hydroxy
ox|Sodium alkoxide|RO⁻ Na⁺|Alkoxide ion|Sodium ethoxide|pink|16.2|ethoxide
al|Aldehyde|R–C(=O)H|Carbonyl · –CHO|Ethanal|rose|13.1 17.1 17.2 21.3|CHO methanal RCHO C=O
ke|Ketone|R–C(=O)–R′|Carbonyl · >C=O|Propanone|rose|13.1 17.1 17.2 21.3|RCOR C=O acetone
ac|Carboxylic acid|R–C(=O)OH|Carboxyl · –COOH|Ethanoic acid|rose|13.1 18.1 18.2 18.4|RCOOH C=O methanoic acid
salt|Carboxylate salt|RCOO⁻ · M⁺|Carboxylate · M⁺ = Na⁺, K⁺|Sodium ethanoate|rose|18.2 18.5 19.4|RCOONa RCO2- ion
es|Ester|R–C(=O)O–R′|Ester linkage · –COO–|Methyl ethanoate|rose|13.1 18.4 18.5 21.4|RCOOR C=O
am|Primary amine|R–NH₂|Amino|Ethylamine|violet|13.1 15.2 19.1|amine amino group ammonia
cn|Nitrile|R–C≡N|Nitrile · –C≡N|Propanenitrile|violet|13.1 19.2 19.4|cyanide RCN cyano
hn|Hydroxynitrile|R₂C(OH)CN|Hydroxyl + nitrile · R 可为 H|2-Hydroxypropanenitrile|violet|17.2 17.3 19.3 19.4|cyanohydrin CN
ha|Hydroxy acid|HO–R–COOH|Hydroxyl + carboxyl|2-Hydroxypropanoic acid|rose|18.3 18.6 19.4 21.3|hydroxycarboxylic acid
dn|Dinitrile|NC–R–CN|Nitrile × 2|Butanedinitrile|violet|19.4 21.3|dicyano
da|Dicarboxylic acid|HOOC–R–COOH|Carboxyl × 2|Butanedioic acid|rose|19.4 14.12|dioic
cy|Cyclic ester|–O–C(=O)–|Ester linkage · ring|Five-membered cyclic ester|rose|18.6|ring lactone
hs|Hydroxy carboxylate|HO–R–COO⁻|Hydroxyl + carboxylate|4-Hydroxybutanoate ion|rose|18.6|ion
br|Halogenoalcohol|–C(OH)–C(X)–|Hydroxyl + halogen|2-Bromoethanol|blue|14.6|bromohydrin halohydrin
"""
nodes={}
for line in table.strip().splitlines():
    k,name,formula,group,example,family,refs,tag=line.split('|')
    nodes[k]=dict(id=k,name=name,formula=formula,group=group,example=example,family=family,src=refs.split(),tag=tag)
more = dict(rad=['13.4','1.13'], hx=['13.6','3.17'], x2=['13.6','3.17'], hydrogen=['13.5'], burn=['12.7','12.8'],sub=['13.5','13.6','3.18','11.3'],elim=['13.5'],cyan=['13.6'],ammo=['13.6'],est=['13.5','7.5','22.2'],acid=['13.5'],base=['2.29'],rac=['13.5'],opal=['13.5'],rap=['13.5'],rks=['22.2'],ahcn=['13.6','13.11'],khcn=['13.6','13.11'],hot=['16.6'])
def guide(title,*lines,src=''):
    return dict(title=title,lines=list(lines),src=src.split())
sn=['@15.4:12','@15.4:13','@15.5:6','@15.5:7','@15.5:8','@15.5:19']
mechBase=['@14.8:64-65']
mechanisms={
    'rad':guide('Free-radical substitution','Initiation','@14.3:19-20','@14.3:21','Propagation','@14.3:26','@14.3:28','@14.3:30','Termination','@14.3:34','@14.3:37','@14.3:39','@14.3:41',src='14.3 13.4 1.13'),
    'hx':guide('Electrophilic addition · propene + HBr','@14.8:9','@14.8:39','#hbr','@14.8:61-62',*mechBase,src='14.8 14.9 13.6'),
    'x2':guide('Electrophilic addition · ethene + Br₂','@14.8:13-14','#br2','@14.8:36-37',*mechBase,src='14.8 13.6'),
    'sn':guide('Nucleophilic substitution · SN2 / SN1','SN2 · primary','@15.4:17','@15.4:18','#sn2','@15.4:20-21','SN1 · tertiary','@15.5:12-13','@15.5:14','@15.5:15','@15.5:16','@15.5:17','Secondary','@15.5:19','#sn1','@15.5:20-22','Positive inductive effect',*sn[:-1],src='15.4 15.5 13.6'),
    'sncn':guide('Nucleophilic substitution · CN⁻','@19.2:16','#cn','@19.2:17-18','@19.2:19-20','SN2 / SN1',*sn,src='19.2 15.4 15.5'),
    'snam':guide('Nucleophilic substitution · NH₃','@19.1:17','#nh','@19.1:18-19','@19.1:29','@19.1:30-31','@19.1:38-39','SN2 / SN1',*sn,src='19.1 15.4 15.5'),
    'hcn':guide('Nucleophilic addition · HCN','@17.3:8-9','@17.3:10','#hcn','1 · Nucleophilic attack','@17.3:14','@17.3:15-16','2 · Protonation','@17.3:18','@17.3:19-20',src='17.3 19.3 13.6')
}
support={
 'alk':guide('Hydrocarbon','@13.1:12','@13.1:13','@14.1:19-21'),
 'oh':guide('Classification','@13.3:55','@16.2:28-29','@16.2:30','@16.2:39'),
 'p':guide('Primary alcohol','@16.2:30','@16.3:36','@16.3:40'),
 's':guide('Secondary alcohol','@16.2:31-32','@16.3:47','@16.3:51-52'),
 't':guide('Mild oxidation · acidified K₂Cr₂O₇','@16.3:48','@16.3:49','@16.5:23'),
 'rx':guide('Primary / secondary / tertiary','@13.3:55',*sn,src='15.1 15.2'),
 'al':guide('Carbonyl','@13.1:65','@13.1:66'),
 'ke':guide('Carbonyl','@13.1:65','@13.1:66'),
 'ac':guide('Carboxyl','@13.1:63','@13.1:68-69'),
 'es':guide('Ester linkage','@13.1:68-69','@21.4:19'),
 'cn':guide('Nitrile carbon','@19.2:13-14','@19.4:25'),
 'hn':guide('Hydroxynitrile','@19.3:8','@19.3:12-13','@19.3:27-28'),
 'pol':guide('Addition polymerisation','#pol',src='20.1'),
 'cy':guide('Cyclic ester','#cyclic','@18.6:40-41','@18.6:42',src='18.6'),
 'test':guide('Chemical tests','@21.1:11'),
 'matrix':guide('Simple compounds',*[f'@17.5:{i}' for i in range(31,59)],'@17.5:61-62'),
 'ir':guide('IR · ketone → alcohol','@22.2:32','@22.2:33','@22.2:34','@22.2:35-36'),
 'ir2':guide('IR · esterification','@22.2:37'),
 'chain':guide('Carbon skeleton','@21.3:38-39','@21.3:43-45'),
 'split':guide('Propyl propanoate','@21.4:8','@21.4:16','@21.4:17-18','@21.4:22-23'),
 'switch':guide('Propan-1-ol → propan-2-ol','@21.2:55','@21.2:56-57','@21.2:58','@21.2:59'),
 'contrast':guide('Butanoic acid / 2-hydroxybutanoic acid','@21.3:29','@21.3:30-31','@21.3:33','@21.3:34-35'),
 'redox':guide('Oxidation / reduction','@13.5:39','@13.5:40','@13.5:41','@13.5:42','@13.5:44-45'),
 'sodium':guide('Alcohol / water','@16.2:49','@16.2:50','C₂H₅OH ⇌ C₂H₅O⁻ + H⁺', 'H₂O ⇌ OH⁻ + H⁺','@16.2:53')
}
issues=[
 ['sok opal pac','Distillation / reflux','Topic 21 的路线简表有简写。制备 aldehyde 和 ketone 时保留 Topic 16、17 及 17.1.1 要求的 distillation。制备 carboxylic acid 时看 excess oxidant 与 reflux。','16.3 17.1 21.3 AS.36'],
 ['hydrate','Hydration','Topic 21 写 high temperature and pressure。Topic 16 给出 about 300 °C and 60 atm。与 Topic 14 的工业实例一起读，数值不外推到所有底物。','14.6 16.1 21.2 AS.33'],
 ['hydrogen rap rks rac','Hydrogenation / reduction','14.2.2(a) 的列表包含 hydrogenation。分类沿用 Topic 13 的 addition / reduction。14.2.4 的 mechanism 指定 Br₂ 与 HBr 的例子。Topic 14 的过量 H₂ 实例另读，17.1.2(a) 列出 NaBH₄ 和 LiAlH₄，18.1.2(e) 指定 LiAlH₄。','13.5 14.7 17.2 18.1 AS.33 AS.34 AS.36'],
 ['sub elim','NaOH / KOH','15.1.3–4 点名 NaOH。KOH 作为笔记及已核对的特定 P2 答案选项。aqueous 与 ethanolic、加热条件要跟随各自路线。','15.3 14.5 21.2 AS.34'],
 ['est acid base acidify nac nbase','Hydrolysis / acidification','18.1.1 以得到 free acid 为目标。alkaline hydrolysis 后先保留 salt。需要得到 free acid 时才继续 acidification。酸性路线的 dilute HCl、dilute H₂SO₄ 分开查看，避免与 esterification 的 concentrated H₂SO₄ 混用。','18.1 18.4 18.5 19.4 AS.36'],
 ['x2 bwater','Br₂ / bromine water','14.2.4 要求的是 ethene + bromine。原图采用笔记注明的简化模型。水中的竞争反应放在引申，检验现象单列。','14.6 14.8 21.1 AS.34'],
 ['cyan','Nitrile nomenclature','13.1 的命名范围对 nitriles 与 esters 有 straight chains only 限制。Topic 19 的 branched 例子用于判断 carbon skeleton，不扩展必背命名范围。','13.3 19.2 AS.30']
]

# Original lines for frequently confused pairs, preserved next to the split fields.
parallel = {
 'hydrogen':['@14.1:28'], 'rad':['@15.1:23'], 'hx':['@14.6:27'], 'x2':['@14.6:31-32','@21.2:48'],
 'hydrate':['@16.1:23-24','@21.2:41-42'], 'dry':['@16.5:10-11','@21.2:55','@21.2:56-57'],
 'sub':['@15.2:22','@21.2:23-24'], 'elim':['@15.3:14-15','@14.5:25-26','@21.2:23-24'],
 'cyan':['@15.2:27','@21.3:38-39'], 'ammo':['@15.2:32-33'],
 'hal':['@15.1:13-14','@21.3:29','@21.3:30-31'],
 'cold':['@14.11:13','@14.11:14'], 'hot':['@14.11:30','@21.3:43-45'],
 'opal':['@21.3:8','@17.1:30-31'], 'sok':['@17.1:29','@17.1:30','@16.3:28'],
 'pac':['@21.3:9','@21.3:10','@18.1:16-17'], 'aac':['@21.3:9','@21.3:10','@18.1:16-17'],
 'rap':['@21.3:13-14','@21.3:15','@16.1:53'], 'rks':['@21.3:13-14','@21.3:15','@16.1:53'],
 'rac':['@21.3:16','@21.3:17','@18.3:30-31'],
 'ahcn':['@17.2:33','@17.2:34'], 'khcn':['@17.2:33','@17.2:35'],
 'est':['@16.4:37','@18.4:13'], 'acid':['@18.1:26-27','@18.5:10-11'],
 'base':['@18.5:15','@18.1:39'], 'acidify':['@19.4:19','@18.1:37'],
 'nac':['@19.4:9-10','@19.4:13-14'], 'nbase':['@19.4:16','@18.1:28','@18.1:39']
}
for rid,parts in parallel.items():
    support['raw-'+rid]=guide('笔记原文 · 条件对照',*parts)
