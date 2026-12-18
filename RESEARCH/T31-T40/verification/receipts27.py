"""Parent cross-check of X27's claim-level predictions and all row denominators."""
from pathlib import Path
import gzip
import hashlib
import json

SOURCE=Path(__file__).resolve().parents[1]/"experiments"/"EXP-X27"/"primary"


def predictions():
    # G2 and G3. Uncovering both coordinates of a revision defeats one free slot.
    for n in (2,3):
        for label,price in {
            'base':5+n,'short':None,'double':6,'none':4+2*n,
            'late':None,'early':6,'dose':5,'right':5,'locker':5,
            'flip':None,'low':4+n,'tie':5+n,'high':5+n,'rescue':5+n
        }.items():
            yield f'G{n}-{label}',price,(1<<(2*n))*n*(1+(label=='flip'))
    # A single hit per edge. Short cap cannot cover the triangle.
    for graph,cover,edges in [('T',2,3),('S',1,2)]:
        for label,price in [('one',cover+1),('short',2 if cover==1 else None),
                            ('none',3),('double',2),('left',1)]:
            yield 'E'+graph+'-'+label,price,8*edges
    for form in ('common','disjoint'):
        for mode in ('seq','fixed'):
            yield 'A-'+form+'-'+mode,2,8
    yield 'A-copy',0,8
    yield 'A-hull',1,16
    # R4.6, take the d cheapest available marginal levels across windows.
    for d,windows in [(2,dict(fixed=[3],seq=[1,1],short=[2])),
                      (3,dict(fixed=[7],two=[7,7],seq=[1,1,1],short=[2,2],fit=[1,3]))]:
        for label,caps in windows.items():
            units=sorted(1<<j for c in caps for j in range(d) if (2<<j)-1<=c)
            price=sum(units[:d]) if len(units)>=d else None
            # For each input there are exactly d legal eventual receipts.
            yield f'R{d}-{label}',price,d*(1<<((1<<d)-1))
    for n in (2,3):
        for m in (2,3):
            for receipt in (0,1):
                for task,cost in [('verdict',1),('identity',n+m-1),('service',1 if receipt else n)]:
                    yield f'V{n}{m}{receipt}-{task}',cost,2*n*m


def main():
    assert __debug__
    expected={k:(p,count) for k,p,count in predictions()}
    assert len(expected)==76
    paid=possible=attempts=lower=0
    with gzip.open(SOURCE/'certificates.jsonl.gz','rb') as stream:
        for line in (SOURCE/'results.jsonl').read_bytes().splitlines():
            row=json.loads(line)
            ident=row['id']
            value,cardinality=expected.pop(ident)
            assert row['price']==value and set(row['prices'].values())=={value},ident
            assert row['worlds']==cardinality
            attempts+=cardinality
            proof=stream.readline()
            assert hashlib.sha256(proof).hexdigest()==row['certificate_sha256']
            cert=json.loads(proof)
            assert cert['id']==ident
            assert len(cert['worlds'])==len(set(map(str,cert['worlds'])))==cardinality
            if value!=0:
                assert cert['lower']['nodes']
                assert cert['lower']['threshold']==((value-1) if value else
                    (4 if ident.startswith('G') else 0)+sum(row['pre'])+row['post'])
                lower+=1
            if value is None:
                assert all(policy is None for policy in cert['policies'].values())
                continue
            possible+=1
            for name in ('integrated','history','game'):
                score=row['checked'][name]
                assert score['paths']==sum(score['charges'].values())==cardinality
                assert max(map(int,score['charges']))==value
                if ident.startswith('G'):
                    assert score['physical']['work']==cardinality*2
                    if not ident.endswith('-dose'):
                        assert score['physical']['harm']==0
                    if not ident.endswith('-locker'):
                        assert score['physical']['designated']==cardinality
                paid+=score['paths']
        assert not stream.readline()
    assert not expected
    second=SOURCE.parent/'independent'
    def records(path):
        return {v['id']:v for v in map(json.loads,path.read_bytes().splitlines())}
    original=records(second/'comparison.jsonl')
    corrected=records(second/'verified.jsonl')
    assert original.keys()==corrected.keys() and len(original)==76
    assert {k for k,v in original.items() if v!=corrected[k]}=={'ET-left','ES-left'}
    assert not any(c['anomalies'] for c in corrected.values())
    s=records(SOURCE/'results.jsonl')['A-common-seq']['checked']
    assert s['game']['charges']=={'1':2,'2':6}
    assert s['history']['charges']==s['integrated']['charges']=={'2':8}
    print('All 76 analytic prices,',possible,'feasible,',attempts,'world rows,',
          paid,'policy paths,',lower,'lower certificates.')


if __name__=='__main__':
    main()
