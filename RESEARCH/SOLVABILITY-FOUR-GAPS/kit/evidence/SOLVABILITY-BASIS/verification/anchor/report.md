# Independent V2 anchor calculation

I used only the protocol, the two proposed anchor expressions and the C5p statement. I did not generate bands or consult native results. To reproduce in PowerShell from this directory, run

```powershell
Start-Process -FilePath (Get-Command python).Source -ArgumentList 'run.py' -WindowStyle Hidden -Wait -RedirectStandardOutput raw.json
```

The run used Windows x64 and CPython 3.13.7 with the standard library. CPU time was 0.109375 s. An instrumented repeat using runpy and Windows GetProcessMemoryInfo returned identical JSON text and measured peak working set 18,812,928 bytes and peak commit 10,956,800 bytes. The saved file has 23,959 bytes and SHA-256 F6EFEB0BF4F9F6679B806B00C2A525376424FC8055AF228FC4431DF923CEDBA7.

For denominator d, the program scales the tariff by d and scans every grid key at each anchor. It subtracts the envelope with weight d min(m,ceil(j/d)) or min(dm,j) from that with weight dm, then maximizes each difference separately. Within each range row 8i+j uses the zero-based lexicographic tariff index i and numerator j. All computations use integers.

| Range | Rows | Rows with loss above spread | First strict example (T, r) | Scaled [spread, loss] |
|---|---:|---:|---|---|
| 1 | 2048 | 518 | (0,0,0,1), 1/2 | [0,1] |
| 2 | 1944 | 768 | (0,0,0,0,1), 1/3 | [0,2] |

I checked the parsed output for row counts, zero loss on every constant tariff and all rates at least m, equality at integer rates, nonnegative spread bounded by loss, and integral unscaled spread. All passed. Comparison with the native worker is separate. This experiment tests finite grids only.

## C5p from the statement

The proposed expressions admit a linear scan. This is conditional on the C5 identities for interpreting them as the actual widths. A shortcut that checks only input breakpoints fails. On [0,6] take T(z) = min(4z,4,4(6−z)), m = 2 and r = 1. The envelopes for q = 1,2 are min(qz,4,q(6−z)). Their difference reaches 2 at anchors 2 and 4, whereas the largest difference at the input breakpoints 0,1,5,6 is 1.

Let the ordered breakpoints be s₀ through sₚ, with values vᵢ. For each of at most three distinct weights q in {m, min(m,ceil r), min(m,r)}, store

- Pᵢ(q) = min over j ≤ i of (vⱼ − q sⱼ)
- Sᵢ(q) = min over j ≥ i of (vⱼ + q sⱼ).

Each array takes one directional scan, keeping the smaller of the previous entry and the new endpoint expression. For z in [sᵢ,sᵢ₊₁], the continuous envelope is

    H_q(z) = min(T(z), q z + Pᵢ(q), −q z + Sᵢ₊₁(q)).

Indeed the objective as a function of x is affine between successive points in the breakpoint list augmented by z. Some minimum occurs at a listed point, including in a tie. The three terms account for x = z, earlier endpoints and later endpoints. In particular this uses continuous minimization even for integer z.

For each lower weight t, work on one input piece at a time. Form the three lines for H_m and the three for H_t. Include both endpoints and the at most six pairwise intersections within each triple that lie on the piece. Skip parallel or coincident pairs. Between consecutive such points each minimum follows one line, so the difference is affine and continuous on the closed subinterval. Its integer maximum, if the subinterval contains an integer, occurs at the ceiling of the left endpoint or the floor of the right endpoint. Thus evaluate both roundings of all collected points, discarding keys outside the piece. No sorting is needed. Use ceil u = −floor(−u), including for negative keys. Repeated candidates, zero weights and ties are harmless. A singleton domain gives zero directly.

Computing endpoint values costs O(p). Each weight takes two scans of p+1 entries. The two maximizations together require at most 12 pair tests and 32 candidate evaluations per input piece, each with bounded rational arithmetic, comparisons and floors. Total cost is O(p) such operations with O(p) stored rationals, independent of span in this model.

There is no uniform linear bit-time guarantee. For maximum input integer, numerator and denominator bit length L, each stored minimum selects a direct endpoint expression. Construct all lines from these expressions and the input affine data, avoiding recursive accumulation of rational denominators. Intersections, rounded keys and evaluated differences then have O(L) bits by bounded arithmetic depth, and the running maximum simply selects one value. With direct fraction comparisons and schoolbook integer multiplication and division, O(p L²) arithmetic bit work suffices, excluding indexing and encoding costs. Binary span and rate lengths enter through L.
