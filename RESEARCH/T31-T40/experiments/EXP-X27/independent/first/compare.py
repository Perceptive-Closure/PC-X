"""Replay everything offline. Use --record once only. No primary code imports."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
import gzip
import hashlib
import json
import sys
import traceback

from universe import games
from oracle import execute
from decode import Rebuild

HERE = Path(__file__).resolve().parent
PRIMARY = HERE.parent / 'primary'
RUN_HASH = 'adc7159ebd74fadf980d5fe0ea2cfd16f50cb8706d05ac18a6645d9e1591e873'
SOLVERS = ('integrated', 'history', 'game')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lines(stream):
    data = {}
    for line in stream:
        row = json.loads(line)
        assert row['id'] not in data
        data[row['id']] = row
    return data


def mutations(check, cert, price):
    """Adversarial tests on in-memory copies only. Successful acceptance is an anomaly."""
    results = []
    label = cert['id']
    if label not in {'G2-base', 'G3-flip', 'ET-left', 'R3-short', 'V330-service', 'A-copy'}:
        return []
    if price is not None:
        fake = deepcopy(cert['policies']['integrated'])
        reason = {'G2-base':'substitute gate-only A', 'V330-service':'submit archive',
                  'ET-left':'suppress receipt branch', 'A-copy':'substitute wrong bit'}[label]
        node = fake
        if label == 'ET-left':
            node[1][0][1][1].pop()
        else:
            while len(node) > 1:
                node = node[1][0][1]
            if label == 'G2-base':
                node[0] -= node[0] % 4
            elif label == 'V330-service':
                node[0] = 4
            else:
                node[0] ^= 1
        replay = check.positive
    else:
        fake = deepcopy(cert['lower'])
        if label == 'R3-short':
            reason = 'omit legal batch'
            fake['nodes'][1].pop()
        else:
            reason = 'fabricate terminal failure reason'
            leaf = next(x for x in fake['nodes'] if isinstance(x[0][-1], str))
            leaf[0][-1] = 'work'
        replay = check.negative
    try:
        replay(fake, price)
    except AssertionError:
        results.append({'edit':reason, 'rejected':True})
    else:
        raise AssertionError(('accepted mutation', label, reason))
    return results


def compare(g, ref, row, cert):
    price = ref['price']
    assert ref['anomalies'] == []
    fresh = execute(g)
    for k in ('optimizer_seconds', 'optimizer_peak_bytes'):
        fresh.pop(k)
    fixed = {k:v for k, v in ref.items() if k not in ('optimizer_seconds','optimizer_peak_bytes')}
    assert json.loads(json.dumps(fresh)) == fixed, 'independent replay'
    packed = json.dumps(cert, separators=(',', ':'), sort_keys=True).encode()+b'\n'
    assert sha(packed) == row['certificate_sha256']
    assert row['price'] == price and row['all_equal'] is True
    assert row['pre'] == list(g.pre) and row['post'] == len(g.post)
    assert row['design_extra'] == (g.setup['U']-4 if 'U' in g.setup else None)
    assert len(g.worlds) == row['worlds'] == len(cert['worlds'])
    expected = set(SOLVERS) | {'prediction'} | ({'tiny'} if 'fixed' in ref else set())
    assert row['prices'] == {k:price for k in expected}
    assert set(cert['policies']) == set(cert['paths']) == set(row['checked']) == set(SOLVERS)
    assert set(row['resources']) == set(SOLVERS)
    last = g.maxcost if price is None else price
    assert len(row['trials']) == last+1
    for t, (cap, yes, states) in enumerate(row['trials']):
        assert cap == t and yes == (price == cap) and states >= 1
    check = Rebuild(g, cert['worlds'])
    check.fixed(cert['fixed_suites'])
    lower = check.negative(cert['lower'], price)
    paths, differences = 0, {}
    for method in SOLVERS:
        records, summary, traces = check.positive(cert['policies'][method], price)
        if method == 'integrated' and lower:
            summary['rejection'] = lower
        assert cert['paths'][method] == records, (method, 'physical records')
        assert row['checked'][method] == summary, (method, 'aggregate')
        paths += len(records)
        if price is not None:
            differences[method] = check.differences(ref['policy'], traces)
    return dict(id=g.label, price=price, worlds=len(g.worlds), verified_paths=paths,
                positive_trees=3 if price is not None else 0,
                differences_vs_reference=differences, lower=lower, anomalies=[],
                fixed_suites=len(cert['fixed_suites'] or []),
                mutations=mutations(check, cert, price))


def summarize(rows, reference, primary):
    for key in ('positive_trees','verified_paths','fixed_suites','worlds'):
        print(key, sum(r[key] for r in rows))
    blockers = [r['lower'] for r in rows if r.get('lower')]
    print('lower', len(blockers), 'states', sum(b['states'] for b in blockers),
          'actions', sum(b['actions'] for b in blockers))
    print('reasons', sum((Counter(b['failures']) for b in blockers), Counter()))
    print('mutations',sum(len(r['mutations']) for r in rows))
    for solver in SOLVERS:
        deltas = [r['differences_vs_reference'][solver] for r in rows if r['positive_trees']]
        print(solver, 'rows differing', sum(bool(d) for d in deltas),
              'world differences', sum((Counter(d) for d in deltas), Counter()))
        records = [r['resources'][solver] for r in primary.values()]
        print('seconds', sum(r['wall_ns'] for r in records)/1e9,
              'peak bytes', max(r['peak_bytes'] for r in records))
    print('reference seconds', sum(r['optimizer_seconds'] for r in reference.values()),
          'peak bytes', max(r['optimizer_peak_bytes'] for r in reference.values()))


def main(create):
    assert __debug__
    for name in ['FORECAST.md', 'universe.py', 'oracle.py', 'reference.jsonl']:
        lock = (HERE / (name+'.lock')).read_text().split()
        assert sha((HERE / name).read_bytes()) == lock[1] and lock[2] == name
    manifest = (PRIMARY/'run.json').read_bytes()
    assert sha(manifest) == RUN_HASH
    for name, expected in json.loads(manifest)['sha256'].items():
        assert sha((PRIMARY/name).read_bytes()) == expected, name
    with (HERE/'reference.jsonl').open('rb') as stream:
        reference = lines(stream)
    with (PRIMARY/'results.jsonl').open('rb') as stream:
        primary = lines(stream)
    with gzip.open(PRIMARY/'certificates.jsonl.gz','rb') as stream:
        evidence = lines(stream)
    catalog = {g.label:g for g in games()}
    assert len(catalog) == 76
    assert catalog.keys() == evidence.keys() == reference.keys() == primary.keys()
    records = []
    for name, g in catalog.items():
        try:
            record = compare(g, reference[name], primary[name], evidence[name])
        except Exception:
            record = dict(id=name, anomalies=[traceback.format_exc()])
        records.append(record)
    target = HERE/'comparison.jsonl'
    if create:
        with target.open('x', encoding='utf-8', newline='\n') as f:
            for d in records:
                print(json.dumps(d, sort_keys=True, separators=(',',':')), file=f)
    failed = [r for r in records if r['anomalies']]
    print('rows', len(records), 'anomalies',len(failed))
    if failed:
        print(failed[:3])
        raise SystemExit(1)
    if not create:
        with target.open('rb') as f:
            assert list(lines(f).values()) == records
    summarize(records, reference, primary)


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--record']):
        raise SystemExit('python -B compare.py [--record]')
    main(len(sys.argv) == 2)
