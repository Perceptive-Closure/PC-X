"""Recreate both frozen X17 local native cohorts, including independent artifact readback."""
from hashlib import sha256
from pathlib import Path
import gzip, json, sys
from baseline import archive, run


def main(role):
    with archive(17) as (base,p):
        out=base/'recreated'
        cust=p/'custody'
        if role=='primary':
            run(base,str(p/'run_primary.py'),str(out),'--release',str(cust))
            fn='rows.jsonl.gz'
            report='report.json'
            field='compressed_rows_sha256'
        elif role=='independent':
            seed=base/'published-seed.bin'
            seed.write_bytes(bytes.fromhex(json.loads((cust/'independent-seed-reveal.json').read_bytes())['seed_hex']))
            run(base,str(p/'independent/run.py'),'--authorization',str(cust/'run-authorization.json'),
                '--draw',str(cust/'draw-plan.json'),'--beacon',str(cust/'verified-beacon.json'),
                '--opening',str(cust/'opening-roster.json'),'--independent-seed',str(seed),
                '--seed-commitment',str(cust/'independent-seed-commitment.json'),'--output',str(out))
            fn='independent-index.ndjson.gz'
            report='independent-summary.json'
            field='raw_index_sha256'
        else:
            raise ValueError(role)
        path=out/fn
        want=json.loads((p/'results'/role/report).read_bytes())[field]
        got=sha256(path.read_bytes()).hexdigest()
        print(role,'index bytes',got,'match',got==want)
        with gzip.open(path,'rb') as stream:
            actual=stream.read()
        with gzip.open(p/'results'/role/fn,'rb') as stream:
            expected=stream.read()
        if actual!=expected:
            raise AssertionError(f'{role} decompressed index differs')
        print(role,'identical decoded bytes',len(actual),'lines',len(actual.splitlines()),sha256(actual).hexdigest())


if __name__=='__main__':
    for role in sys.argv[1:] or ('primary','independent'):
        main(role)
