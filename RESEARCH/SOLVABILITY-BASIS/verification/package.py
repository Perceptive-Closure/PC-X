"""Check the final intact archive after local packaging. Sealing is intentionally separate."""
from pathlib import Path as P
import zipfile,hashlib
R=P(__file__).resolve().parents[1]
archive=R/'PC-X-Solvability-Basis.zip'
manifest=R/'ARTIFACTS.sha256'
def hexd(b):return hashlib.sha256(b).hexdigest()
def members():
    return {p.relative_to(R).as_posix():p for p in sorted(R.rglob('*')) if p.is_file() and p not in [archive,manifest] and '__pycache__' not in p.parts}
def check():
    items=members()
    recorded={k:h for h,k in (l.split('  ',1) for l in manifest.read_text(encoding='utf8').splitlines())}
    assert recorded=={k:hexd(p.read_bytes()) for k,p in items.items()}
    if archive.exists():
        with zipfile.ZipFile(archive) as z:
            paths={R.name+'/'+k:v for k,v in items.items()}
            paths[R.name+'/'+manifest.name]=manifest
            assert len(z.namelist())==len(paths) and set(z.namelist())==set(paths)
            for name,f in paths.items():assert z.read(name)==f.read_bytes(),name
        print('ZIP members',len(paths),'sha256',hexd(archive.read_bytes()))
    print('Checked',len(items),'manifest entries')
if __name__=='__main__':
    assert __debug__
    check()
