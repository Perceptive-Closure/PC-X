# X20 independent replay · G0/v0

**No discrepancies.** From this directory run `python -B audit.py` with Python 3.10+ and assertions enabled. Tested on 3.13.7. This verifies LOCK.sha256, recomputes both reference files, compares all primary raw fields and checks primary witnesses. `python ../primary/run.py --check` also passed. Independent outputs and code froze at 2026-12-18 20:40:24 UTC before reading primary results or implementation. FIRST.md records predictions. The post-lock audit reads diagnostics. Primary SHA256 at comparison follows.

```
328e70b26a2ac4346eb268f4df479471a1cd717d8fa7bb339a4ecc9d90f41d64  run.py
e9d8b116f74ea14dd10f7f0b1e743961956f6b04cd56e297d703cc182b888b76  raw.json
8831bc97c4ea3280a4a989c9721e4d82e79b698a8296d16974cf7cd19118cad3  diagnostics.json
```

## Exact results

| Catalog | legal fixed masks across valid setups | winning | minimal codes | best fixed | best adaptive |
|---|---:|---:|---:|---:|---:|
| tri | 96 | 60 | 8 | 2 | 2 |
| route | 192 | 56 | 16 | 4 | 3 |
| token | 36 | 0 | 0 | infeasible | infeasible |

No least code exists. The 192 setup rows include 174 invalid rows, covering every C,G,S combination and contradictory promises. Setups 0 and 2 lose even locally since b=1 survives every read at the same i. Setups 1,4,5,6 cost 1,2,3,3 respectively. Add those costs to the read counts in FIRST.md for every protected price. Realized cost always adds one read in those setups. The cheapest setup B0 changes the contract. Retaining both types requires E, adding one to each finite global optimum.

* Tri at q=0 passes every pair but fails all three lanes together, giving four false permissions and zero false rejections in 324 legal comparisons. Any one query suffices. A duplicate field produces distinct syntactic minima.
* Route needs three fixed reads. Two point tests leave two alternatives, and a half split plus one point leaves the other half unresolved. The eight minimal triples are three points or the half split with one point per half. Adaptive testing first halves the routes then tests one point in the observed half. For token each pair has a distinguishing point test, but one binary result cannot distinguish four lanes. A world-specific certificate gives no executable rule here.
* The unauthorized S projection passes all four b=0 rows of full route mask 31. It fails all four b=1 rows, including command 0 at (0,1). Genuine B0 passes within its declared support. Circularity and admissibility are supplied by the protocol, so rejection of those inputs only tests enforcement of the declared rules.
* Regression 4 matched all 24 rows and all 1,728 masks. Fixed and adaptive prices are 1 for verdict, N for service without receipt, 1 for service with receipt, N+M−1 for pre-intake identity. The g read is compulsory to distinguish otherwise identical worlds. On a positive job an adversary can deny point tests until the last route remains. The receipt supplies that route only at dispatch. Identity also needs M−1 archive tests on a worst branch. Intake and route consume 2 work, while intake and archive require 4. These prices count paid checks.

## Coverage and limits

The oracle intersects winning actions in each answer cell and generates blockers by selecting one rejecting witness per action then removing strict supersets. An impossible world yields a singleton. Empty action unions use all singletons. Cover checks agree on 324 fixed and 1,600 realized decisions. Upward reconstruction holds within the legal domain. Adaptive depth follows by starting with solvable terminal cells, then adding cells split into two cells solvable in the previous layer. Reads are pure and fixed, so an already used test is constant and cannot help. This reduction depends on G0 with this protocol's extra restrictions. All 246 depth checks, 335 fixed dispatches and 335 adaptive traces matched. No sampling, holdout, model-backed validation or physical inference. Exactness concerns this bounded grid. The general mathematical ideas have close precedents.

## Benchmark search · 2026-12-18

Searches for “decision region determination overlapping regions hyperedge cutting” and “minimum test set exact algorithms benchmark instances” found [Javdani et al., AISTATS, April 2014](https://proceedings.mlr.press/v33/javdani14.html), whose [§5](https://publications.ri.cmu.edu/storage/publications/pub_files/2014/4/javdani14hec_extended.pdf) evaluates overlapping decision regions on MovieLens and simulated robot localization, and [Douek-Pinkovich et al., September 2019 draft, §§2–4](https://www.eng.tau.ac.il/~talraviv/Publications/GTCP_Sep2019.pdf), testing fixed sensor selection on water networks. The former evaluates Bayesian policies, the latter identifies a unique class via pair separation. Both inform comparator design. Neither benchmark was rerun or assumed to establish this catalog's worst-case prices.
