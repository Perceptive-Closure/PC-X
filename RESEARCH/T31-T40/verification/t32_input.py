"""Bind the T32 author's row verifier to the entire declared fixture."""
from collections import Counter
from itertools import product
from pathlib import Path
import importlib.util

path = Path(__file__).resolve().parents[1]/'theorems/T32/prove/replay.py'
spec = importlib.util.spec_from_file_location('author32',path)
example = importlib.util.module_from_spec(spec)
spec.loader.exec_module(example)


def full_record(info, veto, flip):
    # Independent Cartesian construction. "writes" is the attempted lamp pair.
    table=[]
    for i, a, x, y in product(range(2), (0, 1, "idle"), range(4), range(4)):
        symbols=(0,1,"silent","invalid")
        for changed in (range(2) if flip and a!="idle" else range(1)):
            dispatched = a!="idle"
            ok = dispatched and (a+changed)%2==i
            table.append((i,i if info else "*",a,(symbols[x],symbols[y]),bool(changed),
                          ok,(1,1,1,2*int(dispatched),1,2)))
    return Counter(table)


def verify_fixture(config, rows, certificate):
    # Even a well-formed policy cannot establish source coverage of a truncated table.
    rows=tuple(rows)
    return Counter(rows)==full_record(*config) and example.verify(rows,certificate)


def main():
    assert example.verify([],("win",None,{}))
    for config in product((False,True),repeat=3):
        rows = [t for i in (0,1) for t in example.plant(i,*config)]
        cert = example.certificate(rows)
        assert verify_fixture(config,rows,cert)
        assert verify_fixture(config,iter(rows),cert)
        assert not verify_fixture(config,iter(rows),("win",None,{}))
        assert not verify_fixture(config,[],("win",None,{}))
        assert not verify_fixture(config,rows[1:],cert)
        assert not verify_fixture(config,rows+rows[:1],cert)
        assert not verify_fixture(config,rows[1:]+[rows[0]._replace(delivered=not rows[0].delivered)],cert)
    print("8 complete tables, 8 one-pass replays, 8 forged certificates and 32 malformed inputs checked. Empty-input behavior reproduced.")


if __name__ == "__main__":
    main()
