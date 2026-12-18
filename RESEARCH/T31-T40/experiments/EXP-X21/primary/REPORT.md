# X21 · Primary results

**Universal delivery still costs four slots.** At cap five a verified reply can cut truthful cost to three if the supervisor accepts worst cost five. At cap four this trade is impossible. Two multi-parcel cases also separate sequential requests from a batch. For U1 the original price persists through positive utility 1219/1536. A higher floor costs more and can be infeasible.

## Evidence and replay

Exploratory mathematical fixtures under [G0](../../../DEFINITIONS.md), [T34 B1–5](../../../theorems/T34/prove/PROOF.md) and [U1](../../../theorems/T34/UTILITY-QUESTION.md). This run had no holdout, model execution, physical transfer, sampling or timing claim. The primary author used no replay materials. The designer saw the predictions in the proof and manuscript. All times UTC on 2026-12-18.

| Event | Time | SHA256 |
|---|---|---|
| [Protocol](PROTOCOL.md) frozen before coding | 20:42:30 | 0fcec7c7c21fca0829a76815dd73831cbc5e1c1e2e47f8909242d8379d4232bc |
| [Runner](run.py) saved and hashed before outcomes | 20:45:39 | 6f55dfb62698ebc65d1fa01c4fc8c0876b72b28b744079d1ee2fc287b64b58dc |
| First run completed | 20:45:48 | Four JSON files below |
| Bytewise replay completed | 20:46:23 | All matched |

From this folder run `python run.py --check` with standard Python (tested 3.13.7). Omit `--check` to regenerate. Exact fractions are strings. Each file records both hashes. No external input beyond the frozen protocol and program.

## One parcel

[parcels.json](parcels.json) contains every distinct score, policy count and witness, plus full traces for the named controls. Scores minimize maximum paid slots, maximize minimum deliveries and minimum safety, then append the same three coordinates on truthful responses for joint scoring. The first three coordinates in S and T cover only silence and truth respectively. Counts include distinct assignments on unused branches. All five replies remain possible for every fixed route in Q. Taking coordinate extrema over routes within a reply and then over replies is exact.

| Arm | Cap 4 winners / plans | Cap 5 winners / plans |
|---|---:|---:|
| Disabled D or bypass B, each | 5 / 14 | 5 / 14 |
| Request Q, universal | 0 / 59,049 | 3,125 / 537,824 |
| S, silence only | 0 / 59,049 | 192,080 / 537,824 |
| T, truth only | 144 / 59,049 | 33,614 / 537,824 |
| Optional E, universal | 5 / 59,063 | 3,130 / 537,838 |

At either cap D and E have the same universal frontier {(0,0,1),(4,1,1)}. The first point fails service. E has 8 and 11 distinct universal scores versus D's 4. Every required-reply winner must deliver safely on every route within each reply branch, so only M and the four elimination plans can appear. This gives 5⁵ winners at cap five. Among optional hard winners the undominated (universal cost, truthful cost) pairs are (4,4) at both caps and (5,3) at cap five. All plan counts concern the specified menu.

Of 20 possible route/reply rows, blind trust sends 16 times, delivers four and harms 12. For x=1 and y=0 it dispatches 0 at slot two. Verifying once sends four times without harm and misses 16 deliveries, including all four erasures. At cap five, testing the suggested route first then eliminating alternatives dispatches safely in all 20 rows, costing three on each truthful row. For the same forgery it tests 0 then 1 and dispatches 1 at slot four. Reject-all safely misses all four disabled rows and manual service delivers all four. These counts describe support, with no frequency assumption.

## Multiple parcels

[frontiers.json](frontiers.json) records duration traces, histograms, root pairs and sequential decisions. A decision row starts with remaining jobs, slots, universal and truthful minima. Children use the same four indices in duration order 2 through K. Null marks timeout. The tuple support factors across jobs. Enumeration verifies that each requested job can take every duration 2 through K, while truth always takes two. Any sequence of such durations is realized by some fixed tuple and replies. Thus recursive combination takes the minimum over duration branches for universal service and follows duration two for truth. Time left and remaining jobs determine the same continuation menu, and each parent can choose its own child witness. For a batch the histogram enumerates duration vectors after the upfront debit. Stop and timeout cannot improve the completion count by unfinished work.

For comparison, write d=min(n,⌊H/K⌋). Levels g>d are infeasible. At g≤d the B2 prediction takes M=min(n,⌊(H−gK)/r⌋) and the largest integer t≤n satisfying (r+2)min(t,M)+K max(0,t−M)≤H. B5 gives d when H−gK<r and min(n,⌊H/(r+2)⌋) otherwise.

All 32 guarantee levels agreed with both B2 and B5, including 13 infeasible levels. At (K,r,n,H)=(4,1,3,9), guaranteeing two deliveries gives cooperative optima 2 disabled, 2 batch and 3 sequential. The batch can reserve only one request. A first verified hit costs three, leaving six slots for two more hits or a safe fallback for the second required delivery. At (5,2,5,20) the batch frontier is {(2,5),(4,4)} and sequential is {(3,5),(4,4)}. At g=4 neither can risk a request against the full adverse search time. The search covers fixed order and specified macros. Optimality beyond this subclass relies on the separate adversarial bounds in B3 and B5.

## U1 · One prelude bit

[utility.json](utility.json) includes all ten deterministic single-record tables in 100 two-bit-value combinations, the setup power set, exact endpoint optimization vertices and 192 world scores. S, L, H denote skip, low, high. Suffix bits give the issuance decisions on blank or on zero and one in order. Vertex search enumerates positive supports of size at most one plus the number of inequality constraints. A larger support has a nonzero perturbation preserving mass and all active rows, precluding a vertex. Scores use the [pinned U.G3 law](../../../../../THEORY-FLAGSHIP-GENERALIZATION/T30-U-GENERALIZED/STATEMENTS.md). This is an analytic reproduction of the X17 base prices, without the direct extension or native trials.

Fix either route and average the two fixed tags equally **only for a necessary bound**. Then v is uniform for every θ and a=m xor v is independent of v with probability of one (1−θ(1−θ))/2. Indeed for each v the two possible tags contribute stay/flip probabilities whose sum is one, and the xor-one contribution is the smaller one. The probe is fresh. A policy with arbitrary private coins therefore induces a single mixture of the ten tables under this average, independent of θ. Its average cost lower-bounds worst cost. Its average issuance q is affine in θ, and average joint harm is

    q(θ) [θ/4 + (1−θ(1−θ))/32 + β].

Write p=q(1/4), w=q(3/4). At the positive endpoint and β=1/32 the bracket is 61/512. A worldwise utility floor u and classification imply

    p ≥ t = max(2/3, (2u−1)512/451),     w ≤ 1/3.

Each deterministic table of cost c obeys 4c ≥ 11p−9w−2 and w ≥ 3p−2, as verified by substitution in the enumerator. Both pass to mixtures. Consequently t>7/9 is impossible. Otherwise the **exact minimum worst expected charge** is

    C(u) = (11t−5)/4.

For attainment ignore v when choosing probe quality, use the actual receipt route and mix L10, H10, S1 with weights 14/3−6t, 5t−3, t−2/3. They are nonnegative and sum to one over the feasible interval. Direct substitution gives p=t, w=1/3 and the displayed cost. For each fixed tag the xor-one probability equals the same expression above and the lottery no longer depends on v. Thus the bracket is the actual conditional risk in each world. It increases with θ and β, while q decreases with θ. Positive safe utility is least at θ=1/4 and β=1/32. Negative utility is 1/2. Every good pre-draw cut is at most 5/16, below 3/8. This verifies the complete closed bands and every allowed surcharge, including both tags and routes. No prior on installations is required.

| Positive utility floor | Basic price | With negative exposure ≥1/4 |
|---|---:|---:|
| Up to 1219/1536, including 25/32 | 7/12 | 7/12 |
| 15079/18432 | 53/72 | infeasible |
| 7765/9216 | 8/9 | infeasible |
| Above 7765/9216 | infeasible | infeasible |

The extra exposure rule forces 4q(7/8)=5w−p≥1 by affinity, so p=2/3 and w=1/3. The baseline mix attains this bound. With classification alone the same lower price 7/12 is sharp. Guarded risk and the original utility floor do not raise it. High or skip costs 2/3, achieved by buying high with probability 2/3 and guessing fairly otherwise. Low or skip cannot separate by 1/3 since the maximal gap is 1/4. Hence hard price one is necessary. Bad revision β=1/2 forces risk at least 17/32 on every issued cut and positive issuance is compulsory on positives. Only the guard or comprehensive check can exclude it. The cheapest sufficient realized setup on a good revision is **1/4 once**, separate from each paid charge.

## Regression 3

[regression.json](regression.json) checks the [D.12–14 record experiment](../../../../../PAPER/manuscript/appendices/flagship.tex). The matched prelude, receipt and independent seed have equal law across signs. The negative-to-positive likelihood ratio is 1 on skip, 1/3 on dry zero and 3 on dry one. Integrating its lower bound on issuance and upper bound on the complement gives w ≥ max(p/3,3p−2) for positive and negative issuance p,w. To attain the lower envelope buy once and accept zeros with probability min(1,4p/3), ones with max(0,4p−3). This frontier concerns record tests. The negative joint harm is 3w/4, so the smallest possible additive slack over (2/5)w at given p is (7/20)max(p/3,3p−2). A cap on selective harm implies the same whole-attempt cap since harm requires issuance. The converse fails. Zero exposure leaves conditional risk undefined. Positive p forces positive w, whose selective risk is 3/4.

A read probability h gives p−w≤h/2 by the two conditional bit laws. Error δ needs h≥2−4δ. Below 1/4 this is impossible. From 1/4 through 1/2 buy with that probability, issue on zero and guess fairly on skip. This yields p=1−δ, w=δ, whole risks (1−δ)/4 and 3δ/4, and positive artifact completion 1−δ. Hard price one drops to zero at the final boundary. At δ=1/3 even the carried Boolean variant has worst whole harm 7/24 and positive safe work ≥3/8, yet its negative issued risk is at least 3/4. U.G3 changes the physical finalizer and verifies its surcharge. Better verdict accuracy alone cannot remove the original selective obstruction.

For D.13, at fixed H couple the common startup, coins and adaptive bit draws. If the largest mean difference is e, divergence probability is at most He. A negative-world finite-issuance upper bound δ thus implies the threshold-world bound δ for issuance by each H after e tends to zero. Increasing H then gives the same bound for eventual finite issuance. This direction uses no uniform stopping deadline. A fixed gap between the original two signs prevents importing that limit there.

## Prior benchmarks searched 2026-12-18

Public searches used “untrusted advice Pareto frontier robustness consistency”, “query uncertainty predictions sorting” and “selective classification risk coverage”. [Angelopoulos et al., ITCS 2020, Proposition 1 and Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.52/LIPIcs.ITCS.2020.52.pdf#page=6) give a sharp trusted/adversarial ski-rental ratio comparison. [Erlebach et al., IJCAI 2023, Theorem 2.1](https://ijcai.org/proceedings/2023/0619.pdf) bound the prediction tradeoff for costly queries in hypergraph orientation. Here the measured quantities are actual slots and safe deliveries with a charged information channel, so those ratios cannot rank these policies. [El-Yaniv and Wiener, JMLR 2010, Definitions 1–2](https://jmlr.org/papers/volume11/el-yaniv10a/el-yaniv10a.pdf#page=3) separate coverage from accepted loss. X21 scores worldwise physical harm after activation. These are conceptual comparisons only.
