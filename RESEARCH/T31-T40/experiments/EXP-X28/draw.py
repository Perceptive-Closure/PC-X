"""X28 v1 draw specification. Parent opens only after program freeze."""
from hashlib import sha256
from pathlib import Path
import json, random, secrets, sys


def generate(seed):
    rng = random.Random(int.from_bytes(seed, 'big'))
    rows = []
    for i in range(8):
        n = 3+i
        k = rng.randrange(n)
        mapping = list(range(n))
        rng.shuffle(mapping)
        if mapping[k] == k:
            other = (k+1+rng.randrange(n-1))%n
            mapping[k], mapping[other] = mapping[other],mapping[k]
        for j, (receipt, revised, map_visible, refresh, deadline) in enumerate([
            (1,0,0,0,2), (0,0,0,0,2), (0,0,0,1,2), (0,0,0,1,3),
            (1,1,1,0,2), (1,1,0,0,2), (1,1,0,1,2), (1,1,0,1,3),
            (0,1,1,0,2), (0,1,0,1,3)]):
            for protected in [True,False]:
                rows.append(dict(id=f'h{i:02}-{j:02}-{int(protected)}', n=n,k=k,perm=mapping,
                                 receipt=bool(receipt),revised=bool(revised),map_visible=bool(map_visible),
                                 refresh=bool(refresh),deadline=deadline,protected=protected))
    return rows


if __name__ == '__main__':
    path = Path(__file__).resolve().parent / 'results'
    if sys.argv[1:]==['open']:
        assert (path/'LOCK.json').is_file()
        seed=secrets.token_bytes(32)
        with (path/'seed.sha256').open('x') as f:
            f.write(sha256(seed).hexdigest()+'\n')
        with (path/'seed.hex').open('x') as f:
            f.write(seed.hex()+'\n')
    else:
        seed=bytes.fromhex((path/'seed.hex').read_text().strip())
    assert sha256(seed).hexdigest()==(path/'seed.sha256').read_text().strip()
    print(json.dumps(generate(seed),sort_keys=True,indent=2))
