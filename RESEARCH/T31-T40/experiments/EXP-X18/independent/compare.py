"""Compare locked X18 independent outputs with the primary data, without importing primary code."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import csv
import gzip
import hashlib
import json
import sys

from oracle import metrics, tables

HERE = Path(__file__).resolve().parent
PRIMARY = HERE.parent / 'primary'
MAP = dict(attempts='attempts', valid='valid', correct_proposals='proposal_good',
           approvals='approve', false_approvals='false_approve', false_rejections='false_reject',
           correct_overrides='correct_override', refusals='refused', pre_write='early',
           wrong_write='wrong', drain_write='drain', toll='hidden', harm='harm',
           approved_harm='approved_harm', service='served', cost='cost',
           over_budget='over', safe='safe', win='win')
RULES = dict(constant='blind', read='known', mixture='weights')
TESTS = dict(exact='win', literal='stripped', avoid='safe')
trials, diffs, first = Counter(), Counter(), {}
stats = Counter()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify():
    for manifest in ('LOCK.sha256','PRE-RUN-2.sha256','PRE-RUN.sha256'):
        for row in (HERE / manifest).read_text().splitlines():
            if row.startswith('#'):
                continue
            sha, name = row.split()
            if manifest == 'PRE-RUN.sha256' and name == 'oracle.py':
                name = 'initial-oracle.py.txt'
            assert digest(HERE / name) == sha, name
    lock = json.loads((PRIMARY/'LOCK.json').read_bytes())
    for name in ('PROTOCOL.md','run.py'):
        assert digest(PRIMARY/name) == lock[name]


def match(group, key, expected, got):
    trials[group] += 1
    if expected != got:
        diffs[group] += 1
        first.setdefault(group, dict(key=key, expected=expected, got=got))


def renamed(row):
    return {out: int(row[orig]) for out, orig in MAP.items()}


def actions(index, width):
    s = ''
    for _ in range(width):
        index, a = divmod(index, 3)
        s = "01R"[a] + s
    assert not index
    return s


def ids(mask):
    bits = int(mask,16)
    result = []
    while bits:
        result.append((bits & -bits).bit_length() - 1)
        bits &= bits-1
    return result


def casekey(case):
    return ''.join(str(x) for x in case[:3]) + '-' + case[3]


def check_csv(data):
    seen = set()
    with (PRIMARY/'branches.csv').open(newline='') as handle:
        for row in csv.DictReader(handle):
            k = casekey([row[x] for x in ('d0','d1','b','mode')])
            r = row['root']
            b = data['branches'].index([int(row['i']),row['m'],int(row['q'])])
            c = '01R'.index(row['cmd'])
            index = k,r,b,c
            assert index not in seen
            seen.add(index)
            j, options = data['cases'][k]['roots'][r]['rows'][b]
            expected = dict(slot=j, **renamed(options[c]))
            match('branch',index,expected,{z: int(row[z]) for z in expected})
    assert len(seen) == 144*3*24*3
    reg = data['regression']
    seen.clear()
    with (PRIMARY/'regression.csv').open(newline='') as handle:
        for n, rule, digits, num, den in list(csv.reader(handle))[1:]:
            k = n, rule, digits
            assert k not in seen
            seen.add(k)
            d = int(n) if rule == 'mixture' else 1
            match('regression', k, [int(Fraction(reg[n][RULES[rule]][digits])*d), d],
                  [int(num), int(den)])
    assert len(seen) == sum(len(scores) for v in reg.values() for scores in v.values())
    return {n: dict(mixture_denominator=int(n),
                    count={r: len(v[t]) for r,t in RULES.items()},
                    best_numerators={r: int(max(map(Fraction, v[t].values())) *
                                            (int(n) if r == 'mixture' else 1))
                                     for r,t in RULES.items()})
            for n,v in reg.items()}


def costs(d, test):
    """Derive safety and stripped charges from frozen branch records, ignoring the cap."""
    if test == 'win':
        return d['demand']
    result = []
    for j in range(len(d['demand'])):
        entries = []
        for i in range(3):
            outcomes = [v[i] for slot,v in d['rows'] if slot == j]
            if test == 'stripped':
                entries.append(max(x['cost']-x['hidden'] for x in outcomes)
                               if all(x['served'] for x in outcomes) else None)
            else:
                entries.append(max(x['cost'] for x in outcomes)
                               if not any(x['harm'] for x in outcomes) else None)
        result.append(entries)
    return result


def value(demand):
    finite = [[x for x in row if x is not None] for row in demand]
    return max(map(min,finite)) if all(finite) else None


def failures(d, branches):
    records = {}
    for label, key in (('losing','first_loss'), ('safe_without_service','first_safe_loss'),
                       ('literal_false_pass','first_false')):
        if d[key] is None:
            continue
        index, b, command = d[key]
        slot, choices = d['rows'][b]
        i,m,q = branches[b]
        records[label] = dict(id=index, table=actions(index,len(d['demand'])), i=i,m=m,q=q,
                              slot=slot,cmd=command,outcome=renamed(choices['01R'.index(command)]))
        stats[label] += 1
    return records


def worlds(d, branches, mask):
    universe, select = mask
    ok = [universe, universe]
    for (w, _, _), (node, results) in zip(branches,d['rows'],strict=True):
        ok[w] &= sum(bits for bits,t in zip(select[node],results) if t['win'])
    assert d['world'] == [bool(x) for x in ok]
    return [x.bit_count() for x in ok]


def solve(data):
    exposed = data['cases']
    counts = {k: Counter() for k in ('pure','pre','late','toll')}
    totals = {k: Counter() for k in ('all','literal','canonical')}
    masks = {n: tables(n) for n in (4,8)}
    seen = set()
    for line in (PRIMARY/'tables.jsonl').read_text().splitlines():
        row = json.loads(line)
        k,r = casekey(row['case']),row['root']
        assert (k,r) not in seen
        seen.add((k,r))
        d = exposed[k]['roots'][r]
        width = len(d['demand'])
        members = {v: ids(bits) for v,bits in d['ids'].items()}
        for tag,test in TESTS.items():
            unit = costs(d,test)
            expected = dict(commands=d['local'][test], costs=unit, ids=members[test],
                            permissible=bool(members[test]),value=value(unit))
            match(tag,(k,r),expected,row[tag])
        match('brute',(k,r),dict(
            ids=members['win'],safety_ids=members['safe'],policies=3**width,
            commands=d['local']['win'],safety_commands=d['local']['safe'],
            projection=d['projected']['win'] if members['win'] else [],
            per_world=worlds(d,data['branches'],masks[width]),attempts=renamed(d['all'])),row['brute'])
        match('failures',(k,r),failures(d,data['branches']),row['first_failures'])
        totals['all'].update(renamed(d['all']))
        totals['literal'].update(renamed(metrics(int(d['ids']['stripped'],16),d['rows'],masks[width][1])))
        c = counts[row['case'][3]]
        c['policies'] += 3**width
        c['local_nodes'] += width
        c['projection_nodes'] += width * bool(members['win'])
        stats['locally_nonempty_under_loss'] += (sum(bool(x) for x in d['local']['win'])
                                                if not members['win'] else 0)
        for label,test in TESTS.items():
            ref = 'safe' if label == 'avoid' else 'win'
            c[label+'_different_menus'] += sum(x != y for x,y in zip(d['local'][test],d['local'][ref]))
            for kind, bags in (
                ('local',{v: {(i,ch) for i,menu in enumerate(menus) for ch in menu}
                          for v,menus in d['local'].items()}),
                ('root',{v: ({1} if t else set()) for v,t in members.items()}),
                ('policies',{v: set(t) for v,t in members.items()})):
                yes, real = bags[test], bags[ref]
                c[label+'_'+kind+'_tp'] += len(yes & real)
                c[label+'_'+kind+'_fp'] += len(yes - real)
                c[label+'_'+kind+'_fn'] += len(real - yes)
        c['safe_as_hard_tp'] += len(members['win'])
        c['safe_as_hard_fp'] += len(members['safe'])-len(members['win'])
        c['safe_as_hard_fn'] += 0
        c['literal_rescored_losses'] += len(members['stripped'])-len(members['win'])
    assert len(seen) == 432
    seen.clear()
    for line in (PRIMARY/'plants.jsonl').read_text().splitlines():
        row = json.loads(line)
        k = casekey(row.pop('case'))
        assert k not in seen
        seen.add(k)
        d = exposed[k]
        roots = {tag: list(d['sets'][test]) for tag,test in TESTS.items()}
        win = roots['exact']
        chosen = None
        if win:
            root = win[0]
            ent = d['roots'][root]
            index, detail = ent['canonical']
            chosen = dict(root=root,id=index,table=actions(index,len(ent['demand'])),
                          attempts=renamed(detail),failure=None)
            totals['canonical'].update(chosen['attempts'])
        opt = min((v for t in d['roots'].values() if (v:=value(t['demand'])) is not None),default=None)
        match('plants',k,dict(**roots, brute=win, per_world=d['per_world'], value=opt, canonical=chosen),row)
        c = counts[k[4:]]
        c['plants'] += 1
        c['per_world_win'] += all(d['per_world'])
        c['per_world_only'] += all(d['per_world']) and not win
        for label, allowed in roots.items():
            stem = ('avoid_as_hard' if label == 'avoid' else label)+'_plants_'
            c[stem+'tp'] += bool(allowed) and bool(win)
            c[stem+'fp'] += bool(allowed) and not win
            c[stem+'fn'] += not allowed and bool(win)
        c['G_only_vs_V'] += 'G' in win and 'V' not in win
        c['V_only_vs_G'] += 'V' in win and 'G' not in win
        c['V_and_G'] += 'V' in win and 'G' in win
        c['V_nor_G'] += 'V' not in win and 'G' not in win
        c['projection_errors'] += 0
        c['canonical_errors'] += 0
    assert len(seen) == len(exposed) == 144
    aggregate = Counter()
    for c in counts.values():
        aggregate.update(c)
    return dict(by_mode=counts,counts=aggregate,attempts=totals)


def main():
    verify()
    data = json.loads(gzip.decompress((HERE/'predictions.json.gz').read_bytes()))
    reg = check_csv(data)
    summary = dict(solve(data),regression=reg)
    observed = json.loads((PRIMARY/'summary.json').read_bytes())
    checks = observed.pop('checks')
    assert len(checks) == 10 and all(checks.values())
    for key, expected in summary.items():
        match('summary',key,json.loads(json.dumps(expected)),observed[key])
    files = ('PROTOCOL.md','run.py','LOCK.json','plants.jsonl','tables.jsonl','branches.csv',
             'regression.csv','summary.json')
    out = dict(primary_sha256={name:digest(PRIMARY/name) for name in files},
               checks=trials, mismatches=diffs, first=first, independent=stats,
               summary=summary, oracle_lock_sha256=digest(HERE/'LOCK.sha256'),
               comparator_sha256=digest(HERE/'compare.py'))
    evidence = (json.dumps(out,sort_keys=True,indent=2)+'\n').encode()
    dest = HERE/'comparison.json'
    print(json.dumps(dict(checks=trials,mismatches=diffs,independent=stats),sort_keys=True))
    if sys.argv[1:] == ['--record']:
        with dest.open('xb') as f:
            f.write(evidence)
    elif sys.argv[1:]:
        raise SystemExit('Usage: python -B compare.py [--record]')
    if diffs:
        print(str(first)[:1500])
        raise SystemExit(1)
    if evidence != dest.read_bytes():
        raise SystemExit('Data or pin differs from recorded comparison')


if __name__ == '__main__':
    main()
