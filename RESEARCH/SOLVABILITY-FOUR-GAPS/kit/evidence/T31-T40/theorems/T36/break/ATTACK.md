# T36 | adversarial audit

2026-12-18 UTC. G0/v0 and all v1 claims, PROOF.md SHA256
a3db3cff1ffcdef4be8e06c43b250889cdda2883b2dcd9374329194db9629264.
FIRST.sha256 seals the pre-proof analysis and enumeration. Run
`python attack.py` and `python tail.py` here. Outputs are trace.txt and
tail.txt. This is a paper audit with bounded exact checks.

## Lines 3-29

* **P1, 7-9.** A policy winning depth h can make arbitrary losing choices
  later. The diagonal keeps every coordinate on the proposed bad prefix,
  including off-path responses. Thus that prefix appears at some tested
  depth. This works under the fixed arena and extendible opponent premise.
  A shutdown available only at cutoff breaks that premise.
* **P2, 13-17.** Countdown loss is finite even for a hidden job when its
  identity persists until actual matching service. With unit throughput,
  D+1 arrivals at slot one leave a miss by slot D. Grants first at D+1
  and forever after obey infinite fairness while breaking the deadline.
  The quantifier over all legal schedules is essential.
* **P3, 21-23.** A common legal command precedes the letter split. The
  union preserves exactly the reachable tags, provided no reset or
  independent row substitution is introduced. First-completion necessity
  uses the tree of prefixes still unfinished, closed under prefixes by
  the latch. Its finite height gives the attractor rank. For C.19 use the
  common lawful positive stop itself as target, or latch its execution.
  Merely latching visits to useful states fails. Two blind starts alternate
  opposite useful phases under the only continuing command. Both visit
  usefulness by step two, yet no common positive stop exists. This is a
  scope caution under the stated certified-stop proviso.
* **P3, 25-29.** Merging fired and unfired histories at one state leaves
  that state in O whenever any unfired path remains. An endless nonempty
  O gives one infinite unfired suffix by finite branching. Each nested
  predecessor round forces a reset against all letters. At most N strict
  outer deletions are possible and two adjacent reset blocks bound the
  gap by 2N. FIRST's smaller example separates raw counts from resets.
  In the positive control alternating routes cannot miss twice.

## Lines 33-48

* **P4, 33-41.** The informed opponent can foil a particular action by
  selecting a row after seeing it. At an unranked pair every retained
  action has such a row, hence infinite avoidance. Splicing a failing
  continuation works because a finite compatible history has positive
  probability under some opponent and start. Conversely one rank-decreasing
  action suffices per pair under uniform sampling. Iterated conditioning,
  without independence between blocks, gives the geometric bound. Deletion
  cannot remove a certified family because its ranks remain witnesses in
  every superset. The pair count sums belief sizes. No defect found.
* **P5, 45-46, 48.** FIRST reproduces the blind commitment and hazard
  boundaries. A violation of positive probability at one late slot
  defeats safety for every discount. U.G4's omitted cost bound needs the
  stated zero-cost lawful fallback and uniform tail envelope.
* **P5, 47.** The first potentially unsupported inference is compactness
  if G0 rational data also restrict policy kernels. Explicitly allow
  real behavioral probabilities for this nonconstructive existence claim.
  With that convention, finite products are continuous for each fixed
  opponent, then monotone convergence handles the mean. C.15 requires
  legal declarations and positive probe prices. D.13 fixes the event time
  before taking its limit. Neither makes rational kernels closed.

## Exact boundary for line 47

Two hidden starts A,B, one blind command bit with bias p for 1, then
forced waits. Unit slots, zero cost, always safe. In A only 1 delays,
entering H. In B only 0 delays, entering L. Otherwise deliver immediately.
From H go equiprobably to H or L. From L go equiprobably to H or actual
absorbing delivery. Write h,l for survival from H,L after t further waits,
initially both one. They update to ((h+l)/2,h/2) and vanish since every
two steps give at least a quarter chance of delivery.

Put r=l/(h+l). The next ratio s=(1-r)/(2-r) is a decreasing contraction
on [0,1/2]. Consecutive ratios bracket its irrational fixed point
(3-sqrt(5))/2 in nested intervals [u,v]. Set the common rational bound
at time t+1 to max(hv,l(1-u)), with bound one initially. The actual tails
are ph and (1-p)l. Every finite test permits any rational p in its last
bracket. Dividing the bounds by h and l forces p to equal the fixed
point in the limit. tail.py checks through 129 slots. This refutes
rational-only preservation of the exact bounds, leaving qualitative
almost-sure completion and P4's rational synthesis intact.
