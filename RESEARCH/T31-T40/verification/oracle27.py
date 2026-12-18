"""Re-run the second solver to a new path. Compare all deterministic fields."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def fixed(path):
    for line in path.read_bytes().splitlines():
        row=json.loads(line)
        assert not row['anomalies']
        for k in ('optimizer_seconds','optimizer_peak_bytes'):
            assert row.pop(k)>=0
        yield json.dumps(row,sort_keys=True,separators=(',',':'),allow_nan=False)


if __name__=='__main__':
    assert __debug__
    with TemporaryDirectory() as root:
        target=Path(root)/'second.jsonl'
        subprocess.run([sys.executable,'-B','-X','utf8','oracle.py',str(target)],check=True)
        expected=list(fixed(Path('reference.jsonl')))
        actual=list(fixed(target))
        assert len(actual)==76
        for n,(x,y) in enumerate(zip(actual,expected,strict=True)):
            assert x==y, (n,json.loads(y)['id'])
        print('Reproduced 76 independent records apart from timing and peak allocations.')
