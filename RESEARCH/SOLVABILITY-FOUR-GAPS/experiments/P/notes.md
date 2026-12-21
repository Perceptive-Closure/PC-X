# Primary finite checks

CPython 3.13.7 x64 on Windows, standard library only, assertions on. The first run began at 2026-12-21 11:36:09.122704 UTC and ended at 11:36:10.164839 UTC. No failed checks, execution errors, sampling or input substitutions. The inputs are exactly the local protocol, regression, open, repair, four-carrier and held selector files. No comparison with another implementation was used. JSON is the captured stdout (UTF-8, ASCII subset). Timestamps and timings go to stderr.

| Check | Seconds | Coverage and observation |
|---|---:|---|
| R | 0.00225 | All 256 binary triple masks, 100 faithful, 480 excluded triples there, 2480 false mutations rejected |
| C | 0.00021 | All 256 ordered binary supplier masks, 31 empty cases and 28 strict gaps |
| E | 0.00072 | Every subset for t from 0 to 10, unique failing subset of size t+3. All eleven delays passed |
| O | 0.15500 | All 15 center devices for n from 2 to 6, optima by n of (1), (2,3), (3,5,6), (4,7,9,10), (5,9,12,14,15) |
| H | 0.00908 | All 256 ordered pairs at n=2 and the specified 60 at n=3. 141 infeasible. k was 0 in 314 cases and 2 in two |
| D | 0.86286 | 5984 multisets passed, center lower bound 12. 149338 cache misses. Budget 180 seconds |
| V | 0.01187 | All four regression indicators equal 1 |

## How to interpret the checks

R projects each triple onto its two adjacent pairs. A rejection must match the proposed triple on the cited scope and be absent there. Changing the pattern always breaks the first condition. A scope flip was checked whenever either condition ceased to hold.

C prunes dominated choices because both functions are monotone and the suppliers are independent. Singleton suppliers 01 and 10 give (1,2). Two suppliers each allowing both give the same result. Restricting this last product to equal choices gives (2,2).

E sets exactly the demanded bits at flag 0. No larger assignment can fix a violated negative clause. For the stream test the only possible ban is the word 1, with blanks continuing forever afterwards. The two streams agree for the first h reports. Prefix 1 can continue only on the always blank stream, while the infinite zero word survives both.

O stores all remaining (label,center) worlds. Stopping is exact when each center has at most one surviving answer. Otherwise take the cheapest worst binary split over nonconstant unit tests. Ignoring constant tests is safe since paying for them cannot remove any world. All singleton and pair promises meet their bounds and every positive test exit permits stopping. This calculation is specific to the center family.

H decodes left then right ranks least significant first. The 2 by 2 cost rows are (-4,3) and (2,1). For n=3 use (t,(127t+8071) mod 46656) and costs (i-2j)(i+j+1). A blocker between two already assigned agents persists in all completions, so branching can stop there. Intersect the single-profile stable edge sets, enumerate smallest vertex covers of ranking reversals until one is found, and partition assignments by the exact subset of that cover used. Recheck every completed witness against every original pair, profile by profile. This validates finite instances only. The branch search gives no evidence for LP running times or parameterized complexity.

D fills missing label entries arbitrarily in each receipt row. Flipping all bits within a row preserves its conflicts, so fixing label 0 to bit 0 leaves 32 possibilities per row. Permuting rows only renames receipts. Every multiset of three rows is checked. A conflicting pair admits a unit test whose outcome rules out at least one of its endpoints in each conflicting row, by the pair promise after pooling free observations. A policy can conservatively drop just one such endpoint in each row and ignore all other information. The recursion takes every combination of such deletions for a chosen pair, including outcomes that might not co-occur. Homogeneous rows stay solved. A mixed row with s labels can be handled alone in at most s-1 tests by repeatedly choosing a conflict. Whenever these bounds sum to at most the remaining budget the policy succeeds immediately. Otherwise the search tries pairs in decreasing number of rows split. The separate exact center calculation attains 12 at (6,3).

## Regression details

* V6 uses two pointed systems with histories (h0,h1,w0,w1), each individually compatible only with its subscript. Both have partition (0,0,1,2) in block notation, and one deterministic refinement to four singletons with H fixed. Only the current block is needed. The refinement is the sole positive-support action touching R. Starting at h0, refine and return 0. Freezing removes that action and the current block still has both targets. Starting at w0, return 0 immediately even after freezing. The genuinely refinable pool remains elsewhere in the carrier. Neither example relies on observing a hidden partition.
* V96 uses rational arithmetic for all x=0,...,30. At y=0 the choice t=x+1 witnesses failure. For x>0 and y=1/(4x), multiplying the excess over 1 by 4xt gives (2x-t)^2. The code checks every t=1,...,100. These inequalities check the numeric example alone, without testing any realizability of probe laws or claims about an archive.
* V210 allows a paid read of each address bit and each cell before free final disclosure of the address. The full product has 8 or 64 worlds. At a leaf the required answer must be constant conditional on the final address. The exact recursion minimizes worst continuation cost across every splitting coordinate. The fixed test enumerates all subsets and checks each resulting pool. Address-first fee lists (1,1,1), (1,2,2), and six unit fees give adaptive/fixed prices 2/2, 3/4, 3/4. Reading all data suffices, and omitting any cell from a fixed plan leaves two worlds differing only there with that cell requested.
* U046-R enumerates all 15 partitions via first-occurrence block numbering, including cross-merges. A w block must be monochrome and therefore cannot contain an ambiguous h. Both h entries must then merge, leaving (0,0,1,2) as the unique faithful partition. None separates the h entries. With only h0,h1 the ambiguity condition alone already forces the merge. No external history scope was imported.

SHA-256 for run.py is AF2AAAF8C1FAC1018D2E128B2DA3DEA21BB896D614C463C4C770C8A3CE6DE32B.

SHA-256 for raw.json is 07E413047BEECD05BB009A41A1AEC58680C95B64CF258DC36BA53A063B91987A.
