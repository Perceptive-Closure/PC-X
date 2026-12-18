"""T37 D1-D5. Independent exhaustive fixed menus and adaptive plan search."""
from functools import lru_cache
from itertools import product, combinations
import json

def game(r,d):
    n = d - 1
    data = []
    for j,t,z in product(range(2**r),range(d),range(1,d)):
        answers = tuple([(j>>i)&1 for i in range(r)] +
                        [t if i==j else 0 for i in range(2**r)] +
                        [int(i==z) for i in range(1,d)])
        order = [(t+i)%d for i in range(1,d)]
        data.append((answers,order[z-1:]+order[:z-1],(t,z)))
    reads = range(len(data[0][0]))
    worlds = tuple(range(len(data)))
    def cells(group,q):
        out = {}
        for w in group:
            out.setdefault(data[w][0][q],[]).append(w)
        return {key:tuple(indices) for key,indices in out.items()}

    @lru_cache(None)
    def first_allowed(group):
        # Return smallest tolerable rank for any one locker, d if impossible.
        return min(max((data[w][1]+[data[w][2][0]]).index(locker)+1 for w in group)
                   for locker in range(d))

    def enough(group,l):
        if l is None:
            return all(data[w][2]==data[group[0]][2] for w in group)
        return first_allowed(group)<=l

    def fixed(l):
        tested = 0
        for k in range(len(reads)+1):
            for qs in combinations(reads,k):
                tested += 1
                groups = [worlds]
                for q in qs:
                    groups = [c for g in groups for c in cells(g,q).values()]
                if all(enough(g,l) for g in groups):
                    return k,qs,tested
        raise AssertionError()

    @lru_cache(None)
    def adaptive(group,l):
        if enough(group,l):
            return (0,[],group[0])
        opts = []
        for q in reads:
            parts = cells(group,q)
            if len(parts)==1:
                continue
            k,path,w = max((k,[(q,report)]+suffix,w)
                            for report,g in parts.items() for k,suffix,w in [adaptive(g,l)])
            opts.append((k+1,path,w))
        return min(opts)

    for l in [*range(1,d), None]:
        p,menu,tried=fixed(l)
        c,path,w=adaptive(worlds,l)
        assert (c,p)==(r+1+n-(l or 1),2**r+n-(l or 1))
        yield dict(r=r,d=d,rank=l,adaptive=c,fixed=p,fixed_menu=menu,tested=tried,
                   adaptive_path=path,world=[w//(d*n),*data[w][2]],work=1)

rows = [out for r,d in product([1,2],range(3,7)) for out in game(r,d)]
print(json.dumps(rows,indent=2,sort_keys=True))
