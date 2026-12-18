"""Bind every numbered appendix statement and cross-reference to pinned source lines."""
from pathlib import Path
import csv, re, subprocess
ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
paper = REPO/'PAPER'
cross = (paper/'THEOREM-CROSSWALK.md').read_text(encoding='utf8')
registry = {}
for row in (ROOT/'verification/coverage.tsv').read_text(encoding='utf8').splitlines():
    name,premise,conclusion,bindings = row.split('\t')
    roles = {f'T{k}':'N' for k in range(31,41)}
    for group in bindings.split():
        for k in group[1:].split(','):
            assert roles['T'+k]=='N'
            roles['T'+k] = group[0]
    registry[name] = dict(active_hypothesis=premise,conclusion=conclusion,**roles)
assert len(registry)==87
lines = [l for l in cross.splitlines() if l.startswith('| ')]
row_by_id = {l.split('|')[1].strip():l for l in lines if 'p. ' in l and '](manuscript/appendices/' in l}
groups = ['foundations','principal','extensions','flagship','advanced-probability','advanced-strategy','advanced-unified']
aliases = {'T30.CG.1':['T30.CG','T30.G'],'T30.C.3':['T30.C']}
names = {'D.13':'Finite-prefix threshold boundary','D.14':'Activation ROC and risk slack'}
tex = re.compile(r'\\begin\{(theorem|lemma|proposition)\}\[(.*?)\](.*?)\\end\{\1\}',re.S)
def write(name,rows):
    with (ROOT/name).open('w',encoding='utf8',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def location(line):
    return re.search(r'\[([^]]+), p\. (\d+)\]',line).groups()
def normalized(t):
    return ' '.join(re.sub(r'\\label\{[^}]+\}','',t).split())
def references(line):
    return ' | '.join(dict.fromkeys(re.findall(r'github.com/Perceptive-Closure/PC-X/blob/([a-f0-9]{40}/[^)]+)',line)))
rows=[]
for letter,stem in zip('ABCDEFG',groups):
    f=paper/'manuscript/appendices'/f'{stem}.tex'
    content=f.read_text(encoding='utf8')
    for j,m in enumerate(tex.finditer(content),1):
        number=f'{letter}.{j}'
        key=number if number in names else m[2].split('. ')[0]
        record=row_by_id[names.get(key,key)]
        loc,page=location(record)
        assert loc==number,(key,number,loc)
        clause=[k for k in row_by_id if re.fullmatch(re.escape(key)+r'\.[a-z]',k)]
        extras=clause+aliases.get(key,[])
        source=f.relative_to(REPO).as_posix()+'#L'+str(content.count('\n',0,m.start())+1)
        rows.append(dict(number=number,type=m[1],identifier=key,aliases_or_clauses=' '.join(extras),page=page,
                         source=source,title=m[2],quantified_statement_with_local_notation=normalized(m[3]),
                         governing_sources=references(record),**registry[key]))
assert len(rows)==87
write('PCX-COVERAGE.csv',rows)
index=[]
for k,line in row_by_id.items():
    if re.fullmatch(r'(?:[PTM]\d\d|[AU]\.G\d|G0[12])(?:\.[A-Za-z0-9]+)*',k) or k in names.values():
        index.append(dict(id=k,printed_label=location(line)[0],page=location(line)[1],
                          role='section' if re.fullmatch(r'M0[1-8]',k) else 'clause' if re.search(r'\.[a-z]$',k) else 'alias' if k in sum(aliases.values(),[]) else 'result',
                          original_markdown=line))
write('PCX-ALIASES.csv',index)
presentations=[]
for line in cross.split('## Main results')[1].split('## Foundations')[0].splitlines():
    if line.startswith('| ') and 'PC-X-FULL-PAPER.pdf' in line:
        fields=[s.strip() for s in line.split('|')[1:-1]]
        presentations.append(dict(zip(['question','main','appendix','governing'],fields)))
assert len(presentations)==12
write('PCX-PRESENTATIONS.csv',presentations)
dossiers=[]
for l in cross.split('## Generalization dossiers')[1].split('## Finite probability')[0].splitlines():
    if re.match(r'^\| T\d\d ',l):
        dossiers.append(dict(target=l.split('|')[1].strip(),locations=l.split('|')[2].strip()))
assert len(dossiers)==21
write('PCX-DOSSIERS.csv',dossiers)
exp=[]
mapping=['31 32 35','32 33 37','33 39','33 37 39','33 40','31 32 39','33 39','35 38','34 38','38','35 38','35 38','38 39','31 32 34 40','31 32 33 34 35 37 38 39 40','31 32 33 34 40','31 34 35 36 38 39 40']
for i,block in enumerate(re.split(r'(?m)^## X\d{2} — ',(paper/'EXPERIMENTAL-EVIDENCE-MAP.md').read_text(encoding='utf8'))[1:],1):
    name=f'X{i:02}'
    h=re.search(r'Revision .([a-f0-9]{40})',block)[1]
    path='EXPERIMENTS/EXP-'+name
    tree=subprocess.check_output(['git','rev-parse','--verify',h+':'+path],cwd=REPO,text=True).strip()
    exp.append(dict(study=name,topic=block.splitlines()[0],commit=h,tree=tree,path=path,
                    relevant_to=mapping[i-1],observed_evidence_only=block.split('\n\n')[1],
                    evidence_links=block.split('\n\n')[2]))
assert len(exp)==17
write('EXPERIMENTAL-COVERAGE.csv',exp)
print(len(rows),'numbered,',len(index),'index rows,',len(presentations),'presentations,',len(dossiers),'dossiers,',len(exp),'experiments')
