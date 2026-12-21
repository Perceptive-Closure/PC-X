# T36 · independent check under G0/v0 and H8

2026-12-18 UTC. I sealed [FIRST.md](FIRST.md) before reading the workers or supplements. The blind inputs included [T36 R](../RESET-QUESTION.md). These are the SHA256 values of the versions audited.

| File | SHA256 |
|---|---|
| FIRST.md | c80d3026bcaae799a965767da69096b52a0b093b56ad08c2fb07f09c57d661c2 |
| prove/PROOF.md | a3db3cff1ffcdef4be8e06c43b250889cdda2883b2dcd9374329194db9629264 |
| break/ATTACK.md | 3a11f6d6cdddb6000f0e2b2fd7f12e63813619e888f6416d2a946cbb15e30d1f |
| SCOPE-v1.1.md | 1868002ef937b1c36b264d745865177c8b2dc73b02a9d1ea5ff7013128b412f0 |
| RESET-PROOF.md | afade0a5fd05a2550d1db23e735101a42e4e3315a982447a9faac603c747ae42 |

**Finding.** The v0 safety implication holds. For hard recurrence the sharp reset test survives independent reconstruction. The first unsupported inference under a rational-only reading is P5 line 47, a material gap for preservation of simultaneous quantitative guarantees. SCOPE v1.1 resolves it by allowing real behavioral kernels in that existence statement. I found no remaining mathematical objection under the revised scope. This is an independent paper review and bounded computation. Acceptance and novelty remain separate decisions.

## Prefix objectives and work

**P1, lines 7–9.** Extend each tested policy to all public histories even off its supported tree. For a purported losing limit prefix, only finitely many coordinates matter. Every sufficiently late selected policy agrees there and its horizon contains the prefix. The same hidden start and opponent moves remain possible. This contradicts the universal test. If the opponent knows the rule, it can still prescribe those moves against the selected policy by G0. This uses one arena throughout. An artificial end-of-test shutdown or discarded pending effects would invalidate this inference.

**P2, lines 13–17.** A fixed deadline adds a finitely witnessed violation at the last due tick. Every eligible arrival must enter the monitor, with real matching service or loss. A policy may otherwise reject everything. Two attacks confirm the limits. A burst of D+1 unit jobs at the first slot exceeds unit capacity by the Dth slot. Grants at every slot after D satisfy infinite fairness yet miss that same deadline. A deadline H+1 chosen anew per horizon gives no eventual guarantee. These examples concern the workload and scheduler assumptions, without weakening hard safety.

**P3, lines 21–29.** Exact support unions require a witness predecessor for each included state. They preserve fixed tags. To lift a whole infinite observation sequence, take the tree of all matching physical prefixes and follow children of unbounded remaining height. Choosing a fresh witness independently at each depth would be invalid. The safety iteration retains precisely common legal commands leading to surviving children. A sticky completion bit makes the still-unfinished prefixes a tree, so universal completion gives finite height. Safety after completion still requires the invariant W. For pinned C.19 count a permitted positive stop as rank zero on the original grid. Equivalently latch its lawful execution and make it absorbing. Opposite hidden phases toggling together show why latching mere visits fails, as ATTACK lines 25–30 and SCOPE explain. This recovers the constantly positive decision case with both balances public and finitely scaled.

## Reset cutoff and attempted refutations

**P3 and R.a, lines 7–17.** Write D = 2^n−1 for the reset cutoff in this section. Two histories reaching the same state may disagree on past delivery. Keep the state in O if even one has an unpaid history. The transition depends only on the full Markov state, so this witness can take every permitted continuation. After the last reset an endless nonempty O would give an infinite pulse-free continuation by the same tree argument. Thus such a public branch contradicts universal recurrence, even though a particular physical path on that branch might deliver often.

There is also a direct strategy construction independent of the outer iteration. Truncate a successful finite-test tree at the first repeated boundary belief along each branch, counting initialization. D resets supply D+1 boundaries among D nonempty beliefs. The tree is finite by finite branching and physical lifting. Redirect each truncated leaf to its matching ancestor. The new suffix covers every current state because the beliefs coincide and all debts just restarted. Every cycle contains a reset, since any backward jump returns to a boundary and the next jump requires another completed block. Safety is checked through the closing edge. This construction allows different witnesses for different rules and histories. It proves existence of a new rule without requiring the tested rule to continue winning.

The decreasing diagonal iteration gives the same result. Even when all D deletions are strict, the final set is empty and fixed. Inner ranks still range over up to 3^n−2^n pairs, giving that many controller states and twice that bound on physical gaps. A reset cutoff alone gives no corresponding memory lower bound.

**R.b, lines 21–32.** My blind table coincides with the submitted one. An occupied command permits a completely silent successor history for every state. Once this happens the adversary can sustain silence by matching successive commands of the fixed blind word. The path depends on that rule, as universal failure permits. For any absent command the larger bits survive, all smaller bits disappear and the chosen bit appears. The total erased value is strictly smaller than the new bit. Least absent commands achieve unit increments, including the first move from mask one. At n=1 the zero-reset test passes and every actual step is silent. No hidden type changes are needed. The successful words with the leading zero obey the separation condition in [Even and Smorodinsky, Proposition 5](https://arxiv.org/pdf/1207.2598#page=7). The optimizing trajectory also matches the complemented countdown of [Ryzhikov, Theorem 4](https://arxiv.org/pdf/2405.19622#page=4) after its first decrement. Neither comparison alone proves the off-trajectory obstruction.

**Physical counts.** My three-state example and the breaker’s agree. Waiting k rounds then switching k rounds guarantees k physical completions by 2k, yet the first switch sends one possible start to permanent silence. Without a switch the other start starves. Both individual starts allow recurrence if disclosed.

## Probability and limits

**P4, lines 33–41.** A positive finite prefix under some opponent lets that opponent splice in a failing continuation from any witnessed child state. Public behavioral play gives the same continuation across the child belief. At an unranked pair the informed opponent can choose a blocking distribution *after* each sampled command. Conversely one good command per pair suffices since uniform mixing gives conditional progress at least p/a. Iterating over at most r ranks gives a geometric block bound without independent blocks. Deleting deficient beliefs preserves every valid family by induction on its ranks. This does not transfer to opponents required to commit before seeing commands.

**P5, lines 45–48.** Any positive atom on a finite blind attempt risks positive failure. The hazard product is 1/(t+1), whose sum diverges. Pinned C.15 needs costly continuation and lawful cap declarations, D.13 fixes time before taking a matched-law limit, and U.G4 bounds omitted costs with a lawful free fallback. None licenses a moving deadline argument.

In ATTACK lines 64–80 the ratio map has derivative magnitude at most 4/9 on the stated interval. Its alternating brackets therefore shrink to the irrational fixed point ρ. The two tail inequalities force p≤b/h and p≥1−b/l, both tending to ρ. Each finite bracket still contains rationals. With SCOPE’s real kernels choose the diagonal subsequence before fixing any opponent. Finite event probabilities are continuous for each fixed opponent, and increasing truncations then give the mean bound. The rational counterexample concerns the exact envelope only.

## Replay

Run `python reset_check.py` here. For all 50,625 total two-state, two-command, one-letter hidden-pulse tables and three nonempty starts, simple-path search detects recurrence by a reachable cycle containing a reset. Removing a zero-reset cycle preserves any finite score. Counts at maxima 0, 1, 2 and infinity were 84,768, 8,384, 320 and 58,403. Checking the R.b table from every mask through n=10 gave maximum D minus the mask. I also replayed `python ../break/attack.py` and `python ../break/tail.py` against their saved outputs. Both matched. These finite tests do not cover arbitrary observations or constitute a machine-checked proof.
