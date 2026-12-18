"""Independent two-window audit. Exhaust all first batches and charged windows."""
from fractions import Fraction
from itertools import product, combinations
from json import dumps

def all_subsets(n):
    return [s for k in range(n+1) for s in combinations(range(n), k)]

def scan(q, d):
    S = [(q**k - 1)//(q-1) for k in range(d+1)]
    n = S[-1]
    x = list(product(range(q), repeat=n))

    # Heap indices. Every possible receipt asks for its own path coordinate.
    def path(bits):
        v = 0
        for _ in range(d):
            yield v
            v = v*q + 1 + bits[v]
    paths = [tuple(path(bits)) for bits in x]
    portfolios = []
    for batch in all_subsets(n):
        table = {}
        for bits, branch in zip(x, paths):
            key = tuple(bits[v] for v in batch)
            cell = table.setdefault(key, {})
            for v in branch:
                cell.setdefault(v, set()).add(bits[v])
        # In the final window each ambiguous coordinate is required. Toggling
        # that coordinate leaves the receipt v valid and all other tests equal.
        residual = [sum(len(vals)>1 for vals in cell.values()) for cell in table.values()]
        portfolios.append((batch, max(residual), Fraction(sum(residual), len(residual))))
    cases = 0
    for c1, c2, p1, p2 in product(range(n+1), range(n+1), range(3), range(3)):
        worst = min((p1*len(b)+p2*k for b,k,_ in portfolios if len(b)<=c1 and k<=c2),
                    default=None)
        formula = min((p1*S[i]+p2*S[d-i] for i in range(d+1)
                       if S[i]<=c1 and S[d-i]<=c2), default=None)
        if worst != formula:
            raise ValueError((q,d,c1,c2,p1,p2,worst,formula))
        cases += 1
    result = dict(q=q, d=d, cases=cases, mismatches=0)
    if q==d==2:
        row = next(row for row in portfolios if row[0]==(0,1))
        result['average_scope'] = dict(caps=[2,1], prices=[0,1], first=row[0],
                                        worst=row[1], uniform_mean=str(row[2]))
    return result

def restricted(k):
    # Slot 1 optionally tests j. Slot 2 optionally tests a single parity.
    # Last k slots permit arbitrary individual bit reads, including repeats.
    # Unlimited padding. Support is the product, receipt j.
    inputs = list(product(range(2), repeat=1+2*k))
    def parity(x,j):
        return sum(x[1+k*j:1+k*(j+1)])%2
    fixed = []
    for read, par, s in product((False,True),(None,0,1),all_subsets(2*k)):
        if len(s)>k:
            continue
        outputs = {}
        for x in inputs:
            key = (x[0], None if par is None else parity(x,par), tuple(x[i+1] for i in s))
            if outputs.setdefault(key,parity(x,x[0]))!=parity(x,x[0]):
                break
        else:
            fixed.append((int(read)+int(par is not None)+len(s),read,par,s))
    optimum = min(fixed, key=lambda row:row[0])
    assert optimum[0]==k+1
    return dict(k=k, fixed_plan=optimum, adaptive='read j then parity j')

if __name__ == '__main__':
    print(dumps(dict(schedule=[scan(2,2),scan(2,3),scan(3,2)],
                     availability=[restricted(k) for k in (2,3,4)]),indent=2))
