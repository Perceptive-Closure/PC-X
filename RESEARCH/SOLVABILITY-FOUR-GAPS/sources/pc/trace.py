"""Read-only source inventory. Emit JSON to stdout. Run from any cwd with Python and pymupdf."""
import hashlib, io, json, re, subprocess, unicodedata, zipfile
from collections import Counter
from pathlib import Path
import pymupdf

out = Path(__file__).resolve().parents[2]
repo = out.parents[1]
kit = out/'kit'
downloads = Path.home()/'Downloads'
old = kit/'evidence/SOLVABILITY-BASIS/sources/pc/t0.json'
prior = json.loads(old.read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
def git(*args, inp=None):
    return subprocess.check_output(['git', *args], input=inp, cwd=repo)
def norm(s):
    return unicodedata.normalize('NFKC', s)
skip = re.compile(r'(?i)(?:^|/)(?:held|unreviewed)(?:/|$)')
query = re.compile(r'(?i)(?<![^\W_])(?:(?:T|Thm\.?|Theorem)[\s_:{}.$#\-–—]*(?:00?|zero)|zeroth[ _-]+theorem)(?![^\W_])')
alt = re.compile(r'(?i)turn1file0|(?:early|earlier|separate|extension|original)[ ,\w-]{0,18}charter|attack\s+(?:I{1,3}|IV|VI?)\b')
hits, alt_sources, pdfs, inputs, paths, counts = {}, {}, {}, {}, [], Counter()
def scan(text, source, page=None):
    text=norm(text)
    for match in query.finditer(text):
        i=match.start()
        loc=f'p{page}' if page else f'L{text.count(chr(10),0,i)+1}'
        hits.setdefault(source,[]).append([loc, ' '.join(text[max(0,i-27):match.end()+36].split())])
    if alt.search(text):
        alt_sources.setdefault(source,[]).append(page or 'text')
def read(name,b):
    ext=Path(name).suffix.lower()
    if skip.search(name):
        counts['excluded']+=1
        return
    if re.search(r'(?i)charter|extension[._ -]?(?:proposal|plan|draft|package)|turn1file0', name) or query.search(norm(name)):
        paths.append(name)
    if b.startswith(b'%PDF'):
        digest=sha(b)
        with pymupdf.open(stream=b,filetype='pdf') as d:
            pdfs[name]=[digest,len(d)]
            for i,p in enumerate(d):
                scan(p.get_text(),name,i+1)
        return
    if b.startswith(b'PK\x03\x04') and ext=='.zip':
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            for m in z.infolist():
                if m.is_dir() or skip.search(m.filename): continue
                counts['members_listed']+=1
                if Path(m.filename).suffix.lower() in {'.pdf','.tex','.rst','.md','.txt','.csv','.html'} or 'charter' in m.filename.lower():
                    counts['documents_in_archives']+=1
                    read(name+'!'+m.filename,z.read(m))
        return
    if ext not in {'.txt','.md','.rst','.tex','.csv','.html','.json','.bib','.tsv','.psv','.yaml','.yml','.xml','.py','.lean','.sh','.log','.toml','.js','.mdx'}:
        counts['non_document_skipped']+=1
        return
    scan(b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf8','replace'),name)
    counts['text_documents']+=1

manifest={k:v for v,k in (l.split(maxsplit=1) for l in (kit/'SHA256SUMS.txt').read_text('utf8').splitlines())}
pins={}
for p in [*sorted((kit/'evidence/papers').glob('*.pdf')),old]:
    name=p.relative_to(kit).as_posix()
    b=p.read_bytes()
    assert sha(b)==manifest[name],name
    pins[name]=sha(b)
    if p!=old: read('kit/'+name,b)
assert git('show','6d140a39d195d004ee30af7e25cc7eaf48649dd0:RESEARCH/SOLVABILITY-BASIS/sources/pc/t0.json')==old.read_bytes()
for p in sorted(downloads.iterdir()):
    if p.is_file() and re.match('(?i)^(24823_Perceptive_Closure|PC[-_]?X[-_ ]|Universal_Resource_Federation_PCX_)',p.name):
        b=p.read_bytes()
        inputs[p.name]=[sha(b), 'same' if prior['downloaded'].get(p.name)==sha(b) else 'added_or_changed']
        read('Downloads/'+p.name,b)
objs=git('rev-list','--objects','--all','--reflog')
names=dict(line.partition(' ')[::2] for line in objs.decode('utf8').splitlines())
types=git('cat-file','--batch-check=%(objectname) %(objecttype)',inp=('\n'.join(names)+'\n').encode()).decode().splitlines()
entries=[]
for line in types:
    oid,t=line.split()
    counts[t]+=1
    if skip.search(names[oid]): counts['excluded']+=1
    elif t in ('blob','commit'): entries.append((oid,t))
reader=subprocess.Popen(['git','cat-file','--batch'],cwd=repo,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for oid,t in entries:
    reader.stdin.write((oid+'\n').encode())
    reader.stdin.flush()
    size=int(reader.stdout.readline().split()[-1])
    b=reader.stdout.read(size)
    assert reader.stdout.read(1)==b'\n'
    if t=='commit': scan(b.partition(b'\n\n')[2].decode('utf8','replace'),oid)
    else: read(oid+' '+names[oid],b)
reader.stdin.close()
assert reader.wait()==0
refs=git('show-ref')
scan(refs.decode('utf8','replace'),'git refs')
print(json.dumps({'head':git('rev-parse','HEAD').decode().strip(),'refs':len(refs.splitlines()),'ref_sha256':sha(refs),'object_list_sha256':sha(objs),'engine':pymupdf.VersionBind,'query':query.pattern,'charter_query':alt.pattern,'prior_hit_summary':[prior['n_other_hits'],sum(prior['turn_ids'].values())],'kit_sha256':pins,'downloads_sha256_vs_baseline':inputs,'counts':counts,'pdfs':pdfs,'candidate_paths':paths,'charter_references':alt_sources,'hits':hits},ensure_ascii=False,indent=2))
