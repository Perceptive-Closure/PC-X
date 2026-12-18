"""Check the T36 R example by physical transition union and diagonal fixed points."""
from itertools import product
def successor(n,b,o,i):
    states=owing=0
    mask=(1<<n)-1
    for s in range(n):
        if b>>s&1:
            if s==i:
                states |= mask
                if o>>s&1: owing |= mask
            else:
                states |= 1<<i
                if s>i: states |= 1<<s
    return states,owing or states,not owing

def test(n):
    full=(1<<n)-1
    # Build all real transitions on diagonal states. Check diagonal closure.
    edges={b:[successor(n,b,b,i) for i in range(n)] for b in range(1,full+1)}
    assert all(u==v for row in edges.values() for u,v,_ in row)
    values={b:None for b in edges}
    # Backward resolution from the unproductive trap, no numeric rank assumed.
    assert set(edges[full])=={(full,full,False)}
    values[full]=0
    for _ in range(full):
        if all(z is not None for z in values.values()):break
        changed=False
        for b,row in edges.items():
            if values[b] is not None:continue
            if all(values[c] is not None for c,o,reset in row):
                values[b]=max(values[c]+reset for c,o,reset in row)
                changed=True
        assert changed
    assert all(values[b]==full-b for b in edges)
    if n<=5:
        states=[(b,o) for b in edges for o in edges if o&b==o]
        z={b for b in edges}
        for k in range(1,full+1):
            y=set()
            while True:
                prev=y.copy()
                for b,o in states:
                    for i in range(n):
                        c,p,r=successor(n,b,o,i)
                        if (r and c in z) or (not r and (c,p) in prev):
                            y.add((b,o))
                if y==prev:break
            z={b for b in edges if (b,b) in y}
            assert z=={b for b in edges if values[b]>=k}
        assert not z
    # Construct the actual optimizing transcript from the graph.
    word=[]
    b=1
    while values[b]:
        i=next(i for i,(c,_,r) in enumerate(edges[b]) if r and values[c]+1==values[b])
        word.append(i)
        b=edges[b][i][0]
    assert len(word)==full-1
    if n==3: assert word==[1,0,2,0,1,0]
    print(n,len(edges),n*len(edges),len(word), 'pair iteration' if n<=5 else 'diagonal iteration')

if __name__=='__main__':
    for n in range(1,10):test(n)
