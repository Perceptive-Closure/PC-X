"""Offline replay from immutable objects. python -B reconcile.py [--check]"""
import csv, io, sys, re, subprocess, hashlib
from pathlib import Path
from collections import Counter
here = Path(__file__).resolve().parent
P = '0b181f24e637a0905a6f993cd1bfc48ba6de45da'
T = '4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572'
objects = {}
git = subprocess.Popen(['git','cat-file','--batch'],cwd=here,stdin=subprocess.PIPE, stdout=subprocess.PIPE)
def read(ref):
    if ref not in objects:
        git.stdin.write((ref+'\n').encode())
        git.stdin.flush()
        oid,typ,size=git.stdout.readline().split()
        assert typ==b'blob', ref
        buf=git.stdout.read(int(size))
        assert git.stdout.read(1)==b'\n'
        objects[ref]=(oid.decode(),hashlib.sha256(buf).hexdigest(),buf.decode('utf-8-sig'))
    return objects[ref][2]
def paper(path):
    return read(P+':PAPER/'+path)
def get(name,n):
    result=list(csv.DictReader(io.StringIO(read(T+':RESEARCH/T31-T40/PCX-'+name+'.csv'))))
    assert len(result)==n
    return result
def emit(name,records):
    buf=io.StringIO(newline='')
    writer=csv.DictWriter(buf,fieldnames=list(records[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
    path=here/(name+'.csv')
    if '--check' in sys.argv:
        assert path.read_text('utf8')==buf.getvalue(),path
    else:
        path.write_bytes(buf.getvalue().encode())
    print(name,len(records))
def flat(s):
    return ' '.join(re.sub(r'\\label\{[^}]+\}','',s).split())
cross=paper('THEOREM-CROSSWALK.md').splitlines()
manifest=paper('SOURCE-MANIFEST.md')
for k in ['NOTATION-REGISTRY.md','NOVELTY-AND-CLAIMS.md']:
    paper(k)
def references(raw):
    refs=[]
    for c,path in re.findall(r'/blob/([0-9a-f]{40})/([^)]+)',raw):
        assert c in manifest
        ref=c+':'+path
        assert read(ref)
        refs.append(ref)
    return refs
references(manifest)
coverage=get('COVERAGE',87)
aliases=get('ALIASES',110)
byid={r['id']:r for r in aliases}
assert len(byid)==110
numbers={r['number']:r for r in coverage}
assert len(numbers)==87
count=Counter()
rows=[]
def line_ref(text):
    label,path,line=re.search(r'\[([^\]]+)\]\((manuscript/.*?\.tex)#L(\d+)\)',text).groups()
    line=int(line)
    t=paper(path).splitlines()[line-1]
    assert r'\label{'+label+'}' in t,(label,path,line,t)
    return path,line
for a in aliases:
    raw=a['original_markdown']
    role=a['role']
    count[role]+=1
    assert raw in cross
    path,line=line_ref(raw)
    refs=references(raw)
    num=a['printed_label']
    assert f"[{num}, p. {a['page']}]" in raw
    if role=='section':
        # The subsection counter is independent of the theorem counter.
        dest=' '.join('C.'+str(i) for i in range(*[(2,5),(5,10),(10,12),(12,16),(16,19),(19,20),(20,21),(21,24)][int(a['id'][-1])-1]))
    else:
        dest=num
        assert num in numbers
        r=numbers[num]
        if role=='result':
            assert r['source']==f'PAPER/{path}#L{line}'
            assert a['id']==r['identifier'] or num in ('D.13','D.14')
            assert set(refs)=={p[:40]+':'+p[41:] for p in r['governing_sources'].split(' | ')},num
        else:
            assert a['id'] in r['aliases_or_clauses'].split()
    rows.append(dict(name=a['id'],role=role,printed=num,page=a['page'],numbered_scope=dest,crosswalk_line=cross.index(raw)+1,tex=f'{path}#L{line}',accepted_objects=' | '.join(refs)))
emit('aliases',rows)
print(count)
links=[]
for d in get('DOSSIERS',21):
    prefix='| '+d['target']+' | '+d['locations']+' |'
    line,raw=next((i,s) for i,s in enumerate(cross,1) if s.startswith(prefix))
    ref,=references(raw)
    dst=re.findall(r'\[([^,]+), p. (\d+)\]',raw)
    assert all(byid[a]['page']==page for a,page in dst)
    body=read(ref)
    names=' '.join(a for a,page in dst)
    links.append(dict(kind='extension',anchor=d['target'],crosswalk_line=line,linked_labels=names,source=ref,
                      source_heading=body.splitlines()[0],literal_names_in_dossier=' '.join(a for a,page in dst if a in body)))
for d in get('PRESENTATIONS',12):
    raw='| '+' | '.join(d.values())+' |'
    line=cross.index(raw)+1
    path,k=line_ref(d['main'])
    target=d['appendix'].split(',')[0][1:]
    assert target in numbers or target=='H'
    links.append(dict(kind='presentation',anchor=d['question'],crosswalk_line=line,linked_labels=d['governing'],source=f'PAPER/{path}#L{k}',source_heading=target,literal_names_in_dossier=''))
emit('links',links)
rows=[]
for r in coverage:
    num=r['number']
    path,start=r['source'].split('#L')
    start=int(start)
    lines=read(P+':'+path).splitlines()
    typ=r['type']
    assert lines[start-1].startswith(r'\begin{'+typ+'}'), (num,lines[start-1])
    end=lines.index(r'\end{'+typ+'}',start)+1
    statement=flat(' '.join(lines[start:end-1]))
    canon=flat(r['quantified_statement_with_local_notation'])
    assert statement==canon,(num,statement[:120],canon[:120])
    ps=next(i for i,l in enumerate(lines[end:],end+1) if l.startswith(r'\begin{proof}'))
    pe=lines.index(r'\end{proof}',ps)+1
    refs=[p[:40]+':'+p[41:] for p in r['governing_sources'].split(' | ')]
    proofs=[s for s in refs if 'PROOF' in s or 'BOUNDARIES' in s or 'PROPOSITIONS' in s]
    assert proofs
    rows.append(dict(number=num,id=r['identifier'],title=r['title'],page=r['page'],statement=f'{path}#L{start}-L{end}',proof=f'{path}#L{ps}-L{pe}',governing=' | '.join(proofs),active_hypothesis=r['active_hypothesis'],conclusion=r['conclusion'],scope_and_quantifiers=statement))
emit('register',rows)
# Include the accepted proof headings as independent navigation anchors.
headings=[]
for name,(oid,digest,s) in sorted(objects.items()):
    if 'PROOF' in name or 'BOUNDARIES' in name or 'PROPOSITIONS' in name:
        for k,l in enumerate(s.splitlines(),1):
            if l.startswith('#'):
                headings.append(dict(object=name,line=k,heading=l))
emit('headings',headings)
emit('objects',[dict(source=k,oid=o,sha256=h,lines=len(s.splitlines())) for k,(o,h,s) in sorted(objects.items())])
git.stdin.close()
assert git.wait()==0

with (here/'recovery.psv').open(encoding='utf8') as f:
    details=list(csv.DictReader(f,delimiter='|'))
lookup={r['number']:r for r in rows}
assert {r['number'] for r in details}=={n for n in lookup if n[0]!='A'}
assert len({(r['number'],r['variant']) for r in details})==len(details)
for r in details:
    assert None not in r and all(r.values()),r
    reg=lookup[r['number']]
    r.update({key:reg[key] for key in ['statement','proof','governing']})
    r['review']='source reconstruction only'
assert {a['id'] for a in aliases if a['role']=='clause'}<={r['variant'] for r in details}
emit('recovery',details)
print(Counter(r['role'] for r in details))
