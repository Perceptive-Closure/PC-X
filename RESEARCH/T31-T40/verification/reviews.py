"""Pin delivered and specifically declared review targets for future invalidation."""
import json
import sys
from pathlib import Path
from queue import ROOT, digest, record, write


def bind(key, job, relative):
    path=ROOT/relative
    expected=digest(path)
    targets=job.setdefault('reviewed_files',{})
    if relative in targets and targets[relative]!=expected:
        raise ValueError('Reopen '+key+' before updating this target: '+relative)
    if relative not in targets:
        targets[relative]=expected
        record(job,'review target',relative+' '+expected)


def main():
    jobs=json.loads((ROOT/'QUEUE.json').read_text('utf8'))
    by_key = {j['job_id']:j for j in jobs}
    for arg in sys.argv[1:]:
        key, *paths=arg.split(',')
        job=by_key[key]
        if job['status']!='returned':
            raise ValueError('Require a delivered audit before binding '+key)
        number=key[-2:]
        if '_t' in key and not key.startswith('prove'):
            bind(key,job,f'theorems/T{number}/prove/PROOF.md')
        for p in paths:
            bind(key,job,p)
        write(jobs)


if __name__=='__main__':
    main()
