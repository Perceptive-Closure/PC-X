"""Read-only replay of source maps against immutable Git blobs. No historical code."""
import collections, csv, hashlib, io, re, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parent
ROOT = D.parents[3]
B = "6d140a39d195d004ee30af7e25cc7eaf48649dd0:RESEARCH/SOLVABILITY-BASIS/sources/"
T = "4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572:RESEARCH/T31-T40/"
P = "0b181f24e637a0905a6f993cd1bfc48ba6de45da:PAPER/"
A = "109eac055f466c609c0dcb9ba880827a0fde675f:THEORY-FLAGSHIP-GENERALIZATION/T30-A-GENERALIZED/SCOPE-CLARIFICATIONS.md"
assert __debug__, "Do not use -O"
def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data, cwd=ROOT)
def table(path):
    return list(csv.DictReader(io.StringIO(git("show",path).decode("utf-8-sig"))))
reg, rec, als, links, objs, heads = [table(B+"atlas/"+s+".csv") for s in ("register","recovery","aliases","links","objects","headings")]
cov, names, dos, pres = [table(T+"PCX-"+s+".csv") for s in ("COVERAGE","ALIASES","DOSSIERS","PRESENTATIONS")]
later, blocks, edges, claims = map(table,(B+"later.csv",B+"clause-index.csv",B+"dependency-edges.csv",T+"CLAIMS.csv"))
assert [len(x) for x in (reg,rec,als,links,objs,heads,cov,names,dos,pres,later,blocks,edges,claims)] == [87,121,110,33,186,228,87,110,21,12,32,227,215,32]
theorems = [T+"theorems/"+n for n in git("ls-tree","--name-only","-r",T+"theorems/").decode().splitlines() if n.endswith(".md")]
sources = [r["source"] for r in objs] + [A] + theorems
assert len(set(sources)) == len(sources)
now = ["HEAD:"+s.split(":",1)[1] for s in sources]
raw = io.BytesIO(git("cat-file","--batch",data=("\n".join(sources+now)+"\n").encode()))
lines, digests, ids = {}, {}, {}
for path in sources+now:
    oid, typ, length = raw.readline().decode().split()
    assert typ == "blob"
    blob = raw.read(int(length))
    assert raw.read(1)==b"\n"
    ids[path] = oid
    digests[path] = hashlib.sha256(blob).hexdigest()
    lines[path] = blob.decode("utf-8-sig").splitlines()
for r in objs:
    x=r["source"]
    assert (ids[x],digests[x],len(lines[x]))==(r["oid"],r["sha256"],int(r["lines"])), x
for r in heads:
    assert lines[r["object"]][int(r["line"])-1].strip()==r["heading"],r
def span(loc,root):
    path,first,last=re.fullmatch(r"(.*?)#L(\d+)(?:-L(\d+))?",loc).groups()
    file=lines[root+path]
    assert 1<=int(first)<=int(last or first)<=len(file)
    return file[int(first)-1:int(last or first)]
paper=P.split(":",1)[0]+":"
numbered={r["number"]:r for r in reg}
assert len(numbered)==87
for r,c in zip(reg,cov):
    for k,j in (("number","number"),("id","identifier"),("page","page"),("scope_and_quantifiers","quantified_statement_with_local_notation"),("active_hypothesis","active_hypothesis"),("conclusion","conclusion")):
        assert r[k]==c[j],(r["id"],k)
    assert r["statement"].split("-L")[:-1]==[c["source"]]
    body=span(r["statement"],paper)
    text=" ".join(re.sub(r"\\label\{[^}]+\}",""," ".join(body[1:-1])).split())
    assert text==r["scope_and_quantifiers"],r["number"]
    proof=span(r["proof"],paper)
    assert len(proof)>2 and lines[r["governing"]]
    assert r["governing"].replace(":","/",1) in c["governing_sources"],r["id"]
assert {r["number"] for r in rec}=={k for k in numbered if not k.startswith("A.")}
for r in rec:
    assert all(r[k]==numbered[r["number"]][k] for k in ("statement","proof","governing"))
cross=lines[P+"THEOREM-CROSSWALK.md"]
assert len(set(r["name"] for r in als))==110
for a,n in zip(als,names):
    entry=cross[int(a["crosswalk_line"])-1]
    assert entry.strip()==n["original_markdown"].strip(),a["name"]
    assert all(a[k]==n[j] for k,j in (("name","id"),("printed","printed_label"),("role","role"),("page","page")))
    assert a["tex"] in entry and span(a["tex"],P)
    assert all(label in numbered for label in a["numbered_scope"].split())
    assert all(lines[loc] for loc in a["accepted_objects"].split(" | "))
    if a["role"]=="result":
        assert numbered[a["numbered_scope"]]["id"]=={"Finite-prefix threshold boundary":"D.13","Activation ROC and risk slack":"D.14"}.get(a["name"],a["name"])
for i,(l,r) in enumerate(zip(links,dos+pres)):
    entry=cross[int(l["crosswalk_line"])-1]
    assert all(v in entry for v in r.values()),(i,r)
    if i<21:
        assert l["kind"]=="extension" and l["anchor"]==r["target"]
        assert l["source_heading"] in lines[l["source"]]
        assert re.findall(r"\[(.*?), p\. ",r["locations"])==l["linked_labels"].split()
    else:
        assert l["kind"]=="presentation" and l["anchor"]==r["question"]
        assert l["linked_labels"]==r["governing"] and span(l["source"],paper)
assert len({r["source_id"] for r in edges})==215
for r,c in zip(later,claims):
    assert all(r[k]==v for k,v in c.items())
    for loc in r["qualifications"].split()+r["review"].split(" / ")+[r["decision"],r["proof"]]:
        assert span(loc,T) if "#L" in loc else lines[T+loc]
byclaim={r["claim"]:r for r in later}
counter=collections.Counter(r["claim_group"] for r in blocks)
assert len(set(r["locator"] for r in blocks))==227
ends={}
for b in blocks:
    r=byclaim[b["claim_group"]]
    loc=b["locator"]
    path,start=loc.split("#L")
    assert int(start)>ends.get(path,0)
    ends[path]=int(b["range_end"])
    chunk=span(loc+"-L"+b["range_end"],T)
    assert chunk[0][:135]==b["source_opening"],loc
    assert all(b[k]==r[j] for k,j in (("governing_qualifications","qualifications"),("group_premises","dependencies"),("step_or_boundary","step")))
print("87 numbered statements, 80 B-G numbers, 121 readings,",dict(collections.Counter(r["role"] for r in als)))
print("21 dossiers, 12 presentations, 186 inventory blobs, 228 headings, extra A.G clarification SHA256",digests[A])
print("32 later claims, 227 locators across",len(ends),"files. Distribution",dict(sorted(counter.items())))
print("Claims without assigned blocks",sorted(set(byclaim)-set(counter)))
print("Compared",len(now),"objects to",git("rev-parse","HEAD").decode().strip())
print("Changed paths",[x for x,y in zip(sources,now) if ids[x]!=ids[y]])

