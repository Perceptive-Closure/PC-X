"""Replay frozen historical subsets without modifying any source checkout."""
from pathlib import Path
from contextlib import contextmanager
from hashlib import sha256
from tempfile import TemporaryDirectory
import io, json, os, subprocess, sys, tarfile

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
PINS = json.loads((ROOT / 'SOURCE-PINS.json').read_text())
OLD = json.loads((REPO / 'THEORY-RECONSTRUCTION/SOURCE-PINS.json').read_text())
COMMITS = {14: OLD["experiments"]["X14"], 16: PINS['sources'][5]['commit'], 17: PINS['sources'][6]['commit']}


def run(cwd, *args):
    command = [sys.executable, '-B', '-X', 'utf8', *args]
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                            env=dict(os.environ, PYTHONNOUSERSITE='1'))
    if result.returncode:
        raise RuntimeError((args, result.stdout[-500:],result.stderr[-1200:]))
    print(' '.join(args), result.stdout.strip()[-450:], result.stderr.strip()[-200:], flush=True)


@contextmanager
def archive(number):
    path = f'EXPERIMENTS/EXP-X{number}'
    data = subprocess.check_output(['git','-c','core.autocrlf=false','archive',COMMITS[number],path],cwd=REPO)
    print('X',number,COMMITS[number],flush=True)
    with TemporaryDirectory(prefix='pcx-history-') as scratch:
        with tarfile.open(fileobj=io.BytesIO(data)) as handle:
            handle.extractall(scratch,filter='data')
        yield Path(scratch), Path(scratch)/path


def replay(number):
    with archive(number) as (base, p):
        if number == 14:
            run(p, 'run.py','replay')
        elif number == 16:
            plan = json.loads((p/'custody/draw-plan.json').read_text())
            source = next(v for k,v in plan.items() if 'source' in k.lower() and isinstance(v,str) and len(v)==40)
            run(p,'experiment.py','forecast',source,'custody/draw-plan.json','redo.json')
            a,b = ((p/name).read_bytes() for name in ('redo.json','results/forecast.json'))
            assert a == b
            print('Byte-identical forecast',sha256(a).hexdigest())
            run(p,'independent/reference.py','cases/catalogue.json','ref.json')
            run(p,'compare_reference.py','cases/catalogue.json','redo.json','ref.json','agree.json')
            print((p/'agree.json').read_text()[:450])
        else:
            for name in ['verify_predictions.py','tests/controller_exact.py','tests/native_controls.py','tests/independent_controls.py','verify_evidence.py']:
                run(base,'EXPERIMENTS/EXP-X17/'+name)
    print('PASS',number,flush=True)


if __name__ == '__main__':
    for n in (sys.argv[1:] or [14,16,17]):
        replay(int(n))
