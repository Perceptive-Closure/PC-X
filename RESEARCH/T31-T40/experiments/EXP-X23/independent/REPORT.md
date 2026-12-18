# EXP-X23 independent replay · G0/v0

**All 202 leaves across 39 cases agree.** Independent predictions and primary raw JSON also match byte for byte. Run `python -B audit.py` here (tested with Python 3.13.7). This recomputes both independent files, compares the typed values and checks primary certificates. `python -B replay.py --self` omits primary artifacts. `python -B ../primary/run.py` also passed.

## Record and limits

On 2026-12-18 UTC, FIRST.md and replay.py were locked with the visible protocol at 20:56:17 (PRE.sha256). The first run produced predicted.json and witnesses.json, locked at 20:56:22 (LOCK.sha256), before inspection of primary outputs or code. The post-lock certificate checker and primary hashes are in AUDIT.sha256. Both implementations include direct word controls as specified. The primary uses recursive values and fixed points. The independent infinite checks use physical cycles, submission tapes, deterministic workload and tail identities. No code imports cross directories.

These are exploratory, deterministic table checks under H1–H5 and the stated H7/H8 extensions. No failed executions of either solver, unscored cases, samples, approval process, monetary charges or deployment inference. The only costs are slots and the stated unit capacity. No separate classification or pricing task appears in X23. Historical price regressions do not enter its score.

## Switch and scheduler

For each blind key I checked 511 words across horizons 0–8. For each visible key I checked 43,691 realized pairs. The shared first command plus completion identifies the type exactly, so any two continuation words are feasible. In witnesses.json the two argmax pairs optimize quota and rounds separately, each in type order. Cycle records give a prefix and repeating word per possible target set.

| Key | Guaranteed completions by h | Guaranteed rounds | Recurrent | Best window |
|---|---|---|---|---|
| IB | floor(h/2) | min(1,floor(h/2)) | no | none |
| RB | floor(h/2) | floor(h/2) | yes | 2 |
| IV, RV | max(h−1,0) | max(h−1,0) | yes | 2 |
| always | h | — | yes | 1 |
| bounded | floor(h/2) | — | yes | 2 |
| free | 0 | — | no | none |

Each blind slot serves exactly one of two types. Equal blocks attain the count bound. **IB can guarantee every finite quota with a quota-dependent rule.** Yet every infinite word either stays at mode 0, failing type 1, or switches permanently, starving type 0 thereafter. For instance 00001111 earns four guaranteed completions and one round. After 01, another 1 returns to mode 1 with the public symbol blank and type 0 still owed. The next 1 repeats that state forever. No hidden reset is needed.

In the two-mode graph a blind recurrent path must traverse both directions, so a two-cycle suffices. RB alternates. Visible strategies start at 0 then hold the inferred type. Starting at 1 destroys IV service for type 0. No common first move can guarantee one completion. The window check retains the last D−1 modes and rejects windows missing a required mode. An infinite path exists precisely when a reachable cycle survives, since all choices after the first observation are controlled.

For always, bounded and free respectively, the check covers 9, 142 and 511 submission tapes over all horizons. Any adaptive idling consumes a prefix of the tape used by continuous submission, so cannot improve its score. Worst tapes repeat 1, 01 or 0. Fairness requiring infinitely many grants under continuous submission would restore recurrence for free but allow arbitrarily long denial blocks.

The audit verified strict rank decrease on nonclosing edges and closure in the ranked domain on all 19 outcomes of 16 primary strategy rows, plus all 21 gap checks and three worst tapes. The two negative cases above rest on explicit adverse paths.

## Queue

12,455 surviving action prefixes including roots were retained without merging. In FIFO, counting departures suffices to check cumulative demand due through each slot. Serving whenever possible minimizes each finish time. Batch j finishes at b+j max(b,p), since either the server never drains or each burst starts on arrival. Its deadline is d+jp. Thus b ≤ min(p,d) exactly characterizes indefinite compliance. Fourteen queues pass. The thirteen first misses at slots 1 through 5 have counts 6, 3, 1, 1, 2. In 213 and 323, even 11111 leaves six jobs due and five completed. The audit reconstructs all 27 graph sizes from phase and backlog alone. The waiting jobs are the newest arrivals, at most those in the last d−1 slots after service.

## Late events

Let n count exposures starting at slot 17 and k = 1023. All five survive through slot 16 with certainty. The independent check subtracts first-event mass and verifies each conditional rate through slot 64.

| Law | Survival after n ≥ 1 | Eventual event | Mean T |
|---|---|---|---|
| certain | 0 | 1 | 17 |
| rare | k/(k+1) | 1/1024 | infinite |
| geometric | 2^(-n) | 1 | 18 |
| harmonic | k/(k+n) | 1 | infinite |
| square | k(k+n+1)/((k+1)(k+n)) | 1/1024 | infinite |

The harmonic mass k/[(k+n−1)(k+n)] telescopes. Scaling by 1/1024 yields the square law since division by prior survival gives 1/(k+n)². Limits follow directly. The harmonic tail sum diverges, including for square conditional on occurrence. Positive never-event probability already forces infinite unconditional mean. Certain has discounted event weight 1/131072. Any hazard can cause harm, so hard safety fails in every case. As a completion, only certain succeeds on every supported path. Geometric and harmonic allow infinite misses with probability zero. Harmonic and square use an unbounded clock.

## Benchmark search · 2026-12-18

Queries on PRISM randomized dining philosophers and scheduler fairness located the [Lehmann–Rabin model](https://www.prismmodelchecker.org/casestudies/phil/) (original source dated 1999) and [Lynch–Saias–Segala version](https://www.prismmodelchecker.org/casestudies/phil_lss.php) (source dated 2000). Their model-checking sections distinguish fairness and bounded waiting in probabilistic service. X23 checks every grant path. A separate search on imperfect-information Büchi games found [Chatterjee et al., 2007, §§3–4](https://arxiv.org/abs/0706.2619) on sure and almost-sure objectives. These are methodological comparators. No external benchmark was executed or novelty inferred.
