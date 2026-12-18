"""G0 T39. Standard library. Run python attack.py, compare stdout with traces.json."""
import itertools as it
import json

def subsets(s):
    return [''.join(c) for i in range(len(s)+1) for c in it.combinations(s, i)]

def solve(rows):
    # Rows give the required route and the entire public transcript before routing.
    pi = {}
    for target, obs in rows:
        if pi.setdefault(obs, target) != target:
            return None
    return pi

def monotone(F):
    return all(not F[x] or F[y] for x in F for y in F if set(x) <= set(y))

def redesign(initial):
    designs = subsets('xy')
    summary = {}
    for maps in it.product(('00','01','10','11'), repeat=3):
        laws = dict(zip(designs,(initial,)+maps))
        F = {s:solve(enumerate(laws[s])) is not None for s in designs}
        key = ''.join(str(int(F[s])) for s in designs)
        summary[key] = summary.get(key,0) + 1
    return summary, sum(n for k,n in summary.items()
                        if not monotone(dict(zip(designs,map(int,k)))))

cost = dict(zip('abcdr',(1,2,3,4,10)))
def fault_model(faults=('', 'A','B','C'), late='', omitted=''):
    domains = dict(zip('abcdr','AABCR'))
    def view(s,t,f):
        return ''.join('?' if x in late+omitted else str(t ^ (domains[x] in f)) for x in s)
    edges = [''.join(x for x in cost if view(x,0,f)!=view(x,1,g))
             for f,g in it.product(faults,repeat=2)]
    winners, losing, bases = {}, {}, {}
    for s in subsets(cost):
        rows = [(t, f, view(s,t,f)) for t,f in it.product((0,1),faults)]
        policy = solve((t,v) for t,_,v in rows)
        assert (policy is not None) == all(set(s)&set(e) for e in edges)
        if policy is not None:
            winners[s] = policy
            if not any(set(q)<set(s) for q in winners):
                bases[s] = {'cost':2+sum(cost[x] for x in s), 'policy':policy}
        else:
            a,b = next((a,b) for a,b in it.combinations(rows,2) if a[0]!=b[0] and a[2]==b[2])
            losing[s] = {'worlds':[a,b], 'policy':{a[2]:0,'default':0},
                         'cost':2+sum(cost[x] for x in s), 'failed_world':b}
    return {'minimal':bases, 'edges':sorted(set(edges)), 'losing':losing,
            'winning':sorted(winners)}

if __name__ == '__main__':
    result = dict(empty_loses=redesign('00'),empty_wins=redesign('01'),
                  baseline=fault_model(), correlated=fault_model(('','A','B','C','AB')),
                  delayed=fault_model(late='r'),
                  failed={x:fault_model(omitted=x)['minimal'] for x in cost})
    print(json.dumps(result,sort_keys=True,indent=1))
