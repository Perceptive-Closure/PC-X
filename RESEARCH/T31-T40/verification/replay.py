"""Reconcile the local task ledger and run registered checks in disposable copies."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
REG = ROOT/'verification'
LEAN = 'leanprover/lean4:v4.21.0'


def fingerprint(f):
    return sha256(f.read_bytes()).hexdigest()


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def audit(finished):
    entries = json.loads((ROOT/'QUEUE.json').read_text('utf8'))
    expected = {f'{role}_t{i}' for i in range(31,41) for role in ['prove','break','check','prior']}
    expected.update(f'{role}_x{i}' for i in range(18,29) for role in ['run','replay'])
    require({j['job_id'] for j in entries}==expected and len(entries)==62, 'assignment inventory')
    for j in entries:
        key = j['job_id']
        h = sha256(''.join(fingerprint(ROOT/p) for p in j['dependencies']).encode()).hexdigest()
        require(h == j['input_hash'],f'{key}: input changed')
        if j.get('review_target'):
            require(j['review_digest']==fingerprint(ROOT/j['review_target']),f'{key}: review target changed')
        for p,h in {**j.get('artifacts',{}),**j.get('reviewed_files',{})}.items():
            require(fingerprint(ROOT/p)==h,f'{key}: hash mismatch {p}')
        if j.get('artifacts') and key.startswith(('break_t','prior_t','check_t')):
            directory = (ROOT/j['result_path']).parent
            original = directory/'FIRST.md'
            locks = list(directory.glob('FIRST*.sha256'))
            require(original.is_file() and any(fingerprint(original) in p.read_text('utf8').lower()
                    for p in locks), key+' initial digest missing or changed')
        if j.get('decision_record'):
            for path,h in j['decision_record'].items():
                require(fingerprint(ROOT/path)==h, key+' decision modified '+path)
        if finished:
            require(j['status']=='adjudicated' and j.get('decision_record'),f'{key}: {j["status"]}')
            require(j['owner']=='/root/'+key and j['result_path'] in j['artifacts'],f'{key}: missing receipt')
    print('Assignments',dict(Counter(j['status'] for j in entries)))
    for filename,count in [('PCX-COVERAGE.csv',87),('PCX-ALIASES.csv',110),('PCX-DOSSIERS.csv',21),
                           ('PCX-PRESENTATIONS.csv',12),('EXPERIMENTAL-COVERAGE.csv',17)]:
        with (ROOT/filename).open(encoding='utf8') as f:
            rows=list(csv.DictReader(f))
        require(len(rows)==count,filename)
        if filename=='PCX-COVERAGE.csv':
            require(len({r['number'] for r in rows})==count,'duplicate printed number')
            for r in rows:
                require(all(r[f'T{i}'] in {'A','D','N','I','B'} for i in range(31,41)),r['number'])
    pins=json.loads((ROOT/'SOURCE-PINS.json').read_text())
    require(fingerprint(ROOT/'instructions/EXECUTION.md')==pins['prompt'],'prompt bytes')
    require(fingerprint(REPO/'PAPER/PC-X-FULL-PAPER.pdf')==pins['pdf'],'PDF')
    for pin in pins['sources']:
        got=subprocess.check_output(['git','rev-parse','--verify',pin['commit']+':'+pin['path'][:-1]],cwd=REPO,text=True)
        require(got.strip()==pin['tree'],pin['path'])
    print('Source pins, question and returned evidence verified.')


def invoke(cwd, args, label, expected=()):
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',PYTHONUTF8='1')
    out=subprocess.run(args,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                       encoding='utf8',errors='replace')
    require(not out.returncode and all(s in out.stdout for s in expected),
            label+' failed\n'+out.stdout[-2000:])
    if args[0]=='lean':
        require('sorry' not in out.stdout and 'admit' not in out.stdout,label)
    print('PASS',label,flush=True)


def suite(lean, selected):
    jobs=json.loads((REG/'checks.json').read_text('utf8'))
    with tempfile.TemporaryDirectory(prefix='pcx-check-') as scratch:
        work=Path(scratch)/'research'
        shutil.copytree(ROOT,work,ignore=shutil.ignore_patterns('.git','__pycache__','*.pyc'))
        for j in jobs:
            if selected and not any(s in j['name'] for s in selected):
                continue
            cmd=j['args']
            if cmd[0]=='lean':
                if not lean:
                    continue
                cmd=['lean','+'+LEAN,*cmd[1:]]
            elif cmd[0]=='python':
                cmd=[sys.executable,'-B','-X','utf8',*cmd[1:]]
            invoke(work/j['cwd'],cmd,j['name'],j.get('expect',[]))
            for name in j.get('identical',[]):
                item=Path(j['cwd'])/name
                require(fingerprint(ROOT/item)==fingerprint(work/item),
                        j['name']+' output changed '+name)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean',action='store_true')
    parser.add_argument('--historical',action='store_true')
    parser.add_argument('--finished',action='store_true')
    parser.add_argument('--audit-only',action='store_true')
    parser.add_argument('--select',action='append',default=[])
    args=parser.parse_args()
    audit(args.finished)
    if not args.audit_only:
        suite(args.lean,args.select)
    if args.historical:
        invoke(ROOT,[sys.executable,'-B','-X','utf8','verification/baseline.py'],'X14 X16 X17',['PASS 14','PASS 16','PASS 17'])
