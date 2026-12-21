"""Run using python -I -B -X utf8 verification/replay.py. No network access required."""
from pathlib import Path as P
import sys, os, subprocess, hashlib, json, csv, math, tempfile, platform
from itertools import product
R=P(__file__).resolve().parents[1]
V=R/'verification'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(dir,args,timeout=120):
    x=subprocess.run(args,cwd=dir,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',PYTHONUTF8='1'),capture_output=True,encoding='utf8',errors='replace',timeout=timeout)
    if x.returncode:
        raise RuntimeError((x.args,x.returncode,x.stdout[-1300:],x.stderr[-1300:]))
    return x.stdout
def py(dir,path,*args,timeout=120):
    return run(dir,[sys.executable,'-I','-B','-X','utf8',str(path),*args],timeout)
def check():
    for l in V.glob('*.lock'):
        for k,h in json.loads(l.read_text())['hashes'].items():
            assert digest(R/k)==h,k
    print('Inputs and locks OK', flush=True)
    print(py(R,'sources/pins.py','--check').strip())
    print(py(R,'sources/clauses.py','--check').strip())
    print(py(R,'sources/graph.py','--check').strip())
    print(py(R,'sources/priorpc/check.py').strip())
    print(py(R/'sources/atlas','reconcile.py','--check').strip())
    down=P.home()/'Downloads'
    pc=py(R,'sources/pc/pc_check.py',*([str(down)] if list(down.glob('24823*zip')) else []))
    print(pc.strip())
    results=[]
    with tempfile.TemporaryDirectory(dir=V) as blank:
        for role in ['direct','primary']:
            a=json.loads(py(blank,V/role/'run.py'))
            assert a==json.loads((V/role/'raw.json').read_text(encoding='utf-8-sig'))
            results.append(a)
        v2=[]
        for role in ['grid','anchor']:
            obs=json.loads(py(blank,V/role/'run.py',timeout=60))
            assert obs==json.loads((V/role/'raw.json').read_text(encoding='utf-8-sig'))
            v2.append(obs)
    assert v2[0]==v2[1]
    assert [len(n) for n in v2[0]]==[2048,1944]
    assert [sum(x<y for x,y in n) for n in v2[0]]==[518,768]
    for den,n in enumerate(v2[0],2):
        assert all(0<=x<=y and (j%8%den or x==y) for j,(x,y) in enumerate(n))
    print('PASS C5 independent direct and anchor 3992')
    with (R/'results/decisions.psv').open(encoding='utf8') as f:
        claims=list(csv.DictReader(f,delimiter='|'))
    assert len(claims)==len({r['ID'] for r in claims})==32
    for row in claims:
        assert all(row.values())
        for field in ['proof','attack','verification','priority']:
            assert (R/row[field]).is_file(),row[field]
    with (R/'JOBS.csv').open(encoding='utf8') as f:
        jobs=list(csv.DictReader(f))
    assert len(jobs)==len({r['agent'] for r in jobs})==24
    for j in jobs:
        assert j['state']=='adjudicated' and j['agent']=='/root/'+j['assignment']
        assert all((R/j['path']/f).is_file() for f in j['files'].split(',')),j['assignment']
    print('PASS 32 scoped decisions, 24 assignments')
    a,b=results
    assert a==b
    assert len(a['H'])==1562 and sum(len(x[1]) for x in a['H'])==14004
    assert a['H'][-8:]==[[0,'11'],[0,'1'],[5,'0011'],[10,'01'],[12,'001'],[12,'01'],[6,'01'],[2000000000,'01']]
    assert sum(a['I'].values())==256 and a['I']['1111']==16
    assert all(a['I'][x] for x in ('0100','1000','0000'))
    assert len(a['A'])==64 and all(len(t)==32 for t in a['A'])
    grid=[''.join(p) for p in product('0129',repeat=7)]
    assert all(len(t)==len(grid) for t in a['B']) and len(a['B'])==2
    assert [sum(v==w for v,w in zip(t,grid)) for t in a['B']]==[585,719]
    assert all(0<=spread<=loss<=2*max(s-r,0) for (r,s),(loss,spread) in zip(product(range(3), repeat=2),a['C'],strict=True))
    for (r2,s),(loss,spread) in zip(product(range(5),range(3)),a['Cq'],strict=True):
        assert spread==4*max(0,s-math.ceil(r2/2)) and loss==4*max(0,s-r2/2)
    print('PASS independent H 14004, I 256, A 2048, B 229376, C 9, Cq 15')
    lean=run(R,['lean','+leanprover/lean4:v4.21.0','verification/Core.lean'])
    assert 'sorry' not in lean and 'admit' not in lean and lean.count('Shared.')==7
    print(lean.strip(),flush=True)
    ext=run(R,['lean','+leanprover/lean4:v4.21.0','verification/Extensions.lean'])
    assert 'sorry' not in ext and 'admit' not in ext and ext.count('Limits.')==6
    print(ext.strip(),flush=True)
    if '--quick' not in sys.argv:
        h=py(R,'verification/historical.py',timeout=3680)
        assert h.splitlines()==(V/'history.log').read_text(encoding='utf-8-sig').splitlines()
        print('PASS archived suite, historical subset and independent comparison with kit outputs')
    manifest=R/'ARTIFACTS.sha256'
    if manifest.exists():
        exp={k:h for h,k in (line.split('  ',1) for line in manifest.read_text(encoding='utf8').splitlines())}
        actual={p.relative_to(R).as_posix():digest(p) for p in sorted(R.rglob('*')) if p.is_file() and p not in (manifest,R/'PC-X-Solvability-Basis.zip') and '__pycache__' not in p.parts}
        assert exp==actual, sorted(k for k in set(actual)|set(exp) if exp.get(k)!=actual.get(k))
        print('PASS manifest',len(exp))
        print(py(R,'verification/package.py').strip())
    else:print('No closing manifest yet')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    print(platform.system(),platform.machine(),platform.python_version(),run(R,['git','--version']).strip(),flush=True)
    check()
    print('PASS replay', 'quick' if '--quick' in sys.argv else 'full')
