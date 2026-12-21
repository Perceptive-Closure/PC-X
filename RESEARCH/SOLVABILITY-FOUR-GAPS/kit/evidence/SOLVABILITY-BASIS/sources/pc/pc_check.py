"""Deterministic unit witnesses for pc v1. Usage python pc_check.py [Downloads-directory]
No imports from original experiments, no external calls. Use python without -O.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv, hashlib, json, sys, zipfile

assert __debug__
masks = ("", "E", "R", "A", "ER", "EA", "RA", "ERA")
W = frozenset((0,1))
U = ("u","*","h0","h1","b0","b1")
compatible = dict(zip(U,(W,set(),{0},{1},{0},{1})))
def partition(*block):
    return frozenset([frozenset(block)] if block else []) | frozenset(frozenset({v}) for v in U if v not in block)
def fiber(state):
    h,p,_ = state
    return set().union(*(compatible[v] for cell in p if h in cell for v in cell))
def kernel(flavor, g, backup):
    # A state records (H, P, Lambda). A single authority admits the declared entry menu.
    p = {"E":partition(), "ER":partition("h0","h1"), "R":partition("*","h0","h1")}[flavor]
    start = ("*" if flavor=="R" else "u",p,0)
    assert fiber(start) == W
    view, costs, touches = [], {}, {}
    for a,c in (("q",1),("b",1+g)) if backup else (("q",1),):
        costs[a] = c
        touches[a] = set()
        for i in sorted(W):
            h = "h"+str(i)
            post = ("b"+str(i), p, 0) if a=="b" else (
                ("*", partition("*",h),0) if flavor=="R" else (h,partition(),0))
            assert fiber(post)=={i}
            touches[a].update(j for j,u,v in zip("ERA",start,post) if u!=v)
            # Same raw datum already present, open start, source locator, transaction,
            # outcome, price, successor observation, closed label and stopping options.
            view.append((i,"open",a,("copy" if a=="q" else "sign",i),c,(a,i),"done",i))
    sig = [min((costs[a] for a in costs if touches[a].isdisjoint(f)),default="INF") for f in masks]
    return view, touches, sig

def witness_checks():
    for g,back in product((F(1,3),F(2),F(10**5)),(False,True)):
        v,t,e = kernel("E",g,back)
        v1,t1,er = kernel("ER",g,back)
        v2,t2,r = kernel("R",g,back)
        assert v==v1==v2 and t["q"]=={"E"} and t1["q"]=={"E","R"} and t2["q"]=={"R"}
        if back:
            assert t["b"]==t1["b"]==t2["b"]=={"E"}
        m = 1+g if back else "INF"
        I = "INF"
        assert e==[1,I,1,1,I,I,1,I]
        assert er==[1,I,m,1,I,I,m,I]
        assert r==[1,1,m,1,I,1,m,I]
        if g==2:
            print("backup",back,"E, ER, R",*[[str(x) for x in sig] for sig in (e,er,r)])
    # A T02 representative compatible directly with both worlds defeats pure R.
    compatible["*"]=W
    assert fiber(("*",partition("*","h0"),0))==W
    compatible["*"]=set()
    # P1. All set partitions up to renaming, h0,h1,w0,w1 in that order.
    partitions={tuple(tuple(i for i,x in enumerate(z) if x==j) for j in z) for z in product(range(4),repeat=4)}
    assert len(partitions)==15
    faithful = [p for p in partitions if all({j%2 for j in p[i]}==W and
                {j%2 for j in p[2+i]}=={i} for i in (0,1))]
    assert faithful and all(p[0]==p[1] for p in faithful)
    # T03 weak local bijections ignore empty intersection on one side.
    assert not {"q0"} & {"q1"} and {"q"} & {"q"} == {"q"}
    # P3. Exactly one of two routes is blocked. Both extrema can be loose on changing prices.
    def value(mask):
        return min((v for i,v in enumerate((1,1)) if i not in mask),default="INF")
    assert [value(m) for m in (set(),{0},{1},{0,1})]==[1,1,1,"INF"]
    print("P01",len(partitions),"partitions,",len(faithful),"faithful, 0 also separating")
    # P06. Ternary admitted history, -1 represents absence. All masks and worlds.
    count=0
    for d in range(1,6):
        for h,j in product(product((-1,0,1),repeat=d),product((0,1),repeat=d)):
            labels = {sum(x)%2 for x in product((0,1),repeat=d) if all(
                u==-1 or not k or u==v for u,k,v in zip(h,j,x))}
            assert (len(labels)==1)==(-1 not in h and all(j))
            count+=1
    print("P06",count,"history and exposure pairs for d=1..5")

def supplement(folder):
    data = (folder/"24823_Perceptive_Closure_Ident_Supplementary Material.zip").read_bytes()
    sha=lambda b:hashlib.sha256(b).hexdigest()
    assert sha(data)=="0cd72cbea44c4ab54bbc1240f7de44cce81c3c8f4937c457f38c07a3c77ed62f"
    import io
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        root="Experiment/Stage-3-Positive-XACML--anonymous/artifacts/"
        seal=json.loads(z.read(root+"seal/FINAL_RESULT_LAUNCH.json"))
        rec={}
        for key,file in (("completion_certificate","seal/completion_space_certificate.json"),
                        ("identified_set","freezes/identified_set.json"),("touch","contracts/touch.json")):
            b=z.read(root+file)
            assert sha(b)==seal[key+"_sha256"]
            rec[key]=json.loads(b)
        assert seal["decisions"]=={"x_nonpermit":"NotApplicable","x_permit":"Permit"}
        assert rec["touch"]==seal["derived_touch"]=={"q_supply_missing_attribute":["E"]}
        assert rec["completion_certificate"]["free_k_relevant_fields"]==0
        assert rec["identified_set"]["signature"]==seal["K"]==kernel("E",1,False)[2]
        assert rec["identified_set"]["identified_set_cardinality"]==1
        assert not any(seal[key] for key in ("manual_touch_labels_used","native_engine_modified","native_policy_modified"))
        print("Stage III archived seal, 3 SHA-256 bindings, derived E-only signature agree")

if __name__=="__main__":
    witness_checks()
    if len(sys.argv)>1:
        supplement(Path(sys.argv[1]))
    table=Path(__file__).with_name("inventory.csv")
    if table.exists():
        rows=list(csv.DictReader(table.open(encoding="utf-8-sig")))
        assert len(rows)==len({r["id"] for r in rows}) and all(
            len(r)==10 and None not in r and all(r.values()) for r in rows)
        print("inventory",len(rows),"unique complete records")
