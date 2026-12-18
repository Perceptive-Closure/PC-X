"""X25 independent enumerator. Run with --freeze once, then no arguments to compare."""
import hashlib, itertools as it, json, sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
primary = here.parent / 'primary'
forecast = here / 'forecast.json'
worlds = range(2)
data = {k: [] for k in ('routes', 'policies', 'masks', 'outlets', 'bridge')}
checks = {'alarms': [], 'caps': {}, 'outlet_counts': Counter()}

# Each string is a physical list of destinations of individual units.
physical = {'a': ('AB', 'AA'), 'b': ('AA', 'AB'), 'r': ('', ''), 'c': ('AB', 'AB')}

def dose(stream):
    return [stream.count(person) for person in 'AB']

def injury(stream):
    return int(len(set(stream)) < len(stream))

def record(case, action, mode):
    served = int(action != 'r')
    quality = int(served and (case, action, mode) != ('quality', 'a', 0))
    return action, served, served, quality, 0

for case, menu, accepted in [('base','abr','a'), ('add','abcr','ac'), ('quality','abcr','ac'),
                             ('both','abr','ab'), ('reveal','abr','ab'), ('none','abr','')]:
    D, J = set(), set()
    for w, a in it.product(worlds, menu):
        stream = physical[a][w]
        cmd, work, green, q, alarm = record(case, a, w)
        assert len(stream) == 2*work and work <= 1
        if work and q and cmd in accepted:
            D.add((w,a))
        if not injury(stream):
            J.add((w,a))
        data['routes'].append([case,w,a,*dose(stream),q,int((w,a) in D),int((w,a) in J)])
    for policy in it.product(menu, repeat=2):
        if case == 'reveal' or len(set(policy)) == 1:
            paths = set(enumerate(policy))
            data['policies'].append([case,''.join(policy),int(paths <= D),int(paths <= J)])

for w, a in it.product(worlds, 'abr'):
    raw = physical[a][w]
    obs = record('base',a,w)
    harmed, alarm = injury(raw), obs[-1]
    metered = injury('AB' if obs[1] else '')
    checks['alarms'].append([w,a,harmed*(1-alarm),alarm*(1-harmed),
        1-alarm if harmed else None,harmed*(1-metered),metered*(1-harmed)])
    for mask in ['-','A','B','AB']:
        def read(s):
            return [s.count(k) if k in mask else None for k in 'AB']
        shown = read(raw)
        candidates = {str(1-injury(s)) for v,s in enumerate(physical[a])
                      if record('base',a,v) == obs and read(s) == shown}
        j = 0 if 2 in shown else None if None in shown else 1
        data['masks'].append([w,a,mask,*shown,j,''.join(sorted(candidates)),int(len(raw)<=2)])

# Interventions silence the other outlet when attributing physical injury.
for x,y,i,j in it.product(range(3),range(3),'AB','AB'):
    isolated = (i*x, j*(2-x))
    joint = (i*y, j*(2-y))
    I, L = [list(map(injury, pair)) for pair in (isolated, joint)]
    both = ''.join(joint)
    G = injury(both)
    U = int(G and not any(L))
    d = [l-r for l,r in zip(L,I)]
    data['outlets'].append([x,y,i,j,*dose(both),G,U,*d])
    bound = min(1,U+sum(I)+sum(max(0,z) for z in d))
    assert G <= bound
    checks['outlet_counts'][f'{G=},I={max(I)},L={max(L)},{U=},{bound=}'] += 1

# Enumerate all words first, then enforce both recipients' caps and any joint law.
def envelope(modes, permitted=None):
    words, upper, product = set(), [], True
    for events in modes:
        unconstrained = {s for s in it.product(*[range(q+1) for q,_,_ in events])
                         if all(a<=u and q-a<=v for a,(q,u,v) in zip(s,events))}
        actual = unconstrained if permitted is None else unconstrained & permitted
        assert actual
        product &= actual == unconstrained
        words.update(''.join(map(str,w)) for w in actual)
        sums = [0,0,0]
        row = []
        for q,u,v in events:
            for k,c in enumerate((u,v,u+v)):
                sums[k] += min(q,c)
            row.extend(sums)
        upper.append(row)
    exact = []
    for t,total in enumerate(it.accumulate(q for q,_,_ in modes[0]),1):
        prefix = [sum(map(int,s[:t])) for s in words]
        exact.extend([max(prefix),total-min(prefix),total])
    bound = list(map(max,zip(*upper)))
    assert all(a<=b for a,b in zip(exact,bound)) and (not product or exact == bound)
    return [sorted(words),exact,bound,int(product)]

options = [(1,1,0),(1,0,1),(1,1,1)]
pairs = {f'p{x}{y}':[options[x],options[y]] for x,y in it.product(range(3),repeat=2)}
for case, events in {**pairs,'s11':[(2,1,1)],'s21':[(2,2,1)]}.items():
    data['bridge'].append([case,*envelope([events])])
fixed = [pairs['p01'],pairs['p10']]
data['bridge'].append(['fixed',*envelope(fixed)])
data['bridge'].append(['linked',*envelope([pairs['p22']],{(0,1),(1,0)})])
checks['reset'] = envelope(list(it.product(*zip(*fixed))))
for case, _, exact, bound, _ in data['bridge']:
    checks['caps'][case] = [int(all(x <= (1,1,2)[k%3] for k,x in enumerate(v)))
                            for v in (exact,bound)]

def encode(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'))

payload = {'rows':data, 'checks':checks}
if sys.argv[1:] == ['--freeze']:
    with forecast.open('x',encoding='ascii',newline='\n') as fp:
        fp.write(json.dumps(payload,sort_keys=True,indent=1)+'\n')
    print('Frozen',hashlib.sha256(forecast.read_bytes()).hexdigest())
    sys.exit()
if sys.argv[1:]:
    sys.exit('Usage: python replay.py [--freeze]')
for line in (here/'LOCK.txt').read_text().splitlines()[1:]:
    sha, name = line.split()
    if hashlib.sha256((here/name).read_bytes()).hexdigest() != sha:
        sys.exit('Lock mismatch '+name)
if encode(payload) != encode(json.loads(forecast.read_text())):
    sys.exit('Forecast changed')
other = json.loads((primary/'results.json').read_text(encoding='utf-8-sig'))
if other.keys() != data.keys():
    sys.exit('Table names differ '+repr(other.keys() ^ data.keys()))
bad = 0
for name, rows in data.items():
    mine, theirs = [Counter(map(encode,r)) for r in (rows,other[name])]
    diff = sum((mine-theirs).values()) + sum((theirs-mine).values())
    print(name,len(rows),'rows,',diff,'unmatched')
    if diff:
        print('missing',mine-theirs,'extra',theirs-mine)
        bad += diff
sys.exit(int(bool(bad)))
