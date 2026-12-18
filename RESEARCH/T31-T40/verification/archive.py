"""Create or check a research manifest. Writes only the explicit manifest on request."""
from __future__ import annotations
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/'ARTIFACTS.sha256'

def files():
    for p in sorted(ROOT.rglob('*')):
        if p.is_file() and p!=PATH and '__pycache__' not in p.parts and p.suffix!='.pyc':
            yield p.relative_to(ROOT).as_posix(),p

def fingerprint(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--register',action='store_true')
    parser.add_argument('--tracked',action='store_true')
    args=parser.parse_args()
    current={key:fingerprint(p) for key,p in files()}
    if args.register:
        entries=json.loads((ROOT/'QUEUE.json').read_bytes())
        assert len(entries)==62 and all(j['status']=='adjudicated' for j in entries)
        PATH.write_bytes(''.join(f'{h}  {f}\n' for f,h in current.items()).encode('utf8'))
    want={k:h for h,k in (line.split('  ',1) for line in PATH.read_text('utf8').splitlines())}
    differences=[k for k in set(current)|set(want) if current.get(k)!=want.get(k)]
    if differences:
        raise RuntimeError(('Research tree differs',sorted(differences)))
    if args.tracked:
        data=subprocess.check_output(['git','ls-files','-z','--','.'],cwd=ROOT)
        recorded=set(data.decode('utf8').rstrip('\x00').split('\x00'))
        if recorded!=set(want)|{PATH.name}:
            raise RuntimeError(('Git paths differ',sorted(recorded^(set(want)|{PATH.name}))))
        subprocess.run(['git','diff','--exit-code','HEAD','--','.'],cwd=ROOT,check=True)
    print('Verified',len(want),'research files')
