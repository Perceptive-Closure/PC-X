"""Independent exact vertex enumeration for the U1 parent addendum (Python 3)."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter

ZERO = F(0)
ONE = F(1)
QUARTER = F(1,4)
HALF = F(1,2)
S = F(451,512)


def evaluate(theta, tag, plan):
    signed = 1 - 2*tag
    stay = HALF + signed*theta*(1-theta)/2
    q = cost = violation = ZERO
    for v, p in enumerate([stay,1-stay]):
        probe, outputs = plan[v]
        chance = [ZERO, QUARTER+theta/2, theta][probe]
        issue = (1-chance)*outputs[0]+chance*outputs[1]
        q += p*issue
        cost += p*[ZERO,F(3,8),ONE][probe]
        violation += p*issue*(theta/4 + F(tag^v,16) + F(1,32))
    return q,cost,violation


def avg(theta,plan):
    return tuple((a+b)/2 for a,b in zip(evaluate(theta,0,plan),evaluate(theta,1,plan)))


def check():
    moves = [(0,(0,0)),(0,(1,1))]
    moves.extend(product([1,2],product([0,1],repeat=2)))
    counts = Counter()
    for plan in product(moves,repeat=2):
        x,c,h=avg(QUARTER,plan)
        y,d,_=avg(F(3,4),plan)
        z,_,_=avg(F(7,8),plan)
        assert x-h==S*x
        assert c==d and c >= (11*x-9*y)/4-HALF and 3*x-y<=2
        assert 4*z==5*y-x
        counts[x,y,c]+=1
    assert sum(counts.values())==100
    print('100 deterministic post-bit rules;',len(counts),'distinct endpoint triples')
    print('tight face', sorted((str(x),str(y),str(c)) for x,y,c in counts if c==(11*x-9*y)/4-HALF))
    for j in range(17):
        t=F(j,16)
        weights=[t/9,2*(1-t)/3,(1-t)/3+8*t/9]
        x=F(2,3)+t/9
        c=(11*x-5)/4
        assert weights[1]*F(3,8)+weights[2]==c
        for i in [*range(8,17),*range(48,57)]:
            theta=F(i,64)
            for tag in [0,1]:
                weighted=[(w,evaluate(theta,tag,[(probe,(1,0))]*2)) for probe,w in enumerate(weights)]
                q,price,risk = (sum(w*record[k] for w,record in weighted) for k in range(3))
                assert price==c and q>0 and risk/q<=F(5,16)
                if theta<=QUARTER:
                    assert q>=F(2,3) and q-risk>=x*S
                    if theta==QUARTER:
                        assert q-risk==x*S
                else:
                    assert q<=F(1,3)
                if theta==F(7,8):
                    assert q==QUARTER-t/36
    print('612 fixed-tag checks, 17 mixtures; exact lower faces and strengthened exposure obstruction verified')


if __name__=='__main__':
    check()
