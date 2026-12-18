"""Post-lock algebraic R check, independent of both world generators."""
from itertools import product, combinations


def profile(depth):
    vertices = [v for i in range(depth) for v in product((0, 1), repeat=i)]

    def unresolved(batch, reply):
        known = dict(zip(batch, reply))
        # Unqueried v is still a possible receipt iff no sampled ancestor
        # points away. Since x[v] itself is free, the last batch must buy v.
        return sum(v not in known and all(known.get(v[:j], b) == b for j, b in enumerate(v))
                   for v in vertices)

    for m in range(len(vertices)+1):
        yield min(max(unresolved(batch, y) for y in product((0, 1), repeat=m))
                  for batch in combinations(vertices, m))


if __name__ == '__main__':
    for d, forecast in [(2, [3, 1, 1, 0]), (3, [7, 3, 3, 1, 1, 1, 1, 0])]:
        widths = list(profile(d))
        assert widths == forecast
        print('depth', d, 'last-window minima by first purchase count', widths,
              'unrestricted two-batch price', min(i+w for i, w in enumerate(widths)))
