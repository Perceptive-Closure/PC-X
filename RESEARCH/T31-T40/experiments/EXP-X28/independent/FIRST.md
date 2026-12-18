# EXP-X28 independent preregistration v1 · G0/v0

This record and the program inventory in LOCK.json precede enrollment. Only the parent opens cases. Before this lock I saw the public assignment, G0 and register, the pinned source material, generator specification, custody rules, public primary protocol and trace decoding contract. I saw no X28 primary implementation, primary output, seed or prospective cases. Procedure is local and the filesystem is shared. No shared implementation. My development traces are synthetic decoder tests only.

## Frozen scope and commands

I adopt the full population, fixed grid, scripts, parameters, seed mechanism, separation, timing, failure rules, no exclusions and simultaneous exact criteria of [the registration](../primary/PROTOCOL.md), [trace contract](../primary/TRACE-CONTRACT.md) and [custody](../CUSTODY.md) with no data-dependent stopping. Each input is a nonempty UTF-8 JSON array with unique string IDs, integer n at least two, permutation, valid old route, Boolean flags and deadline at least two. The registered draw has 160 cases from eight dependent blocks and 48 trials each. A separate public development cohort is permitted. No probabilistic extrapolation or claim of independence of the repeated rows. Commands from this directory with standard Python 3.11+ follow. Every held-out command is parent only.

~~~text
python -B dev.py
python -B regression.py
python -B anchors.py
python -B forecast.py CASES.json INDEPENDENT.json
python -B replay.py CASES.json INDEPENDENT.json PRIMARY.json NATIVE.json NATIVE.trace.jsonl CHECKED.json
~~~

The forecast precedes every service action. Replay consumes two previously frozen forecasts, the native score and journal, writes CHECKED.json plus CHECKED.audit.json, and exits nonzero on any audit discrepancy. Outputs must be new files. Replay never creates predictions. It compares six pairs over all twelve registered fields, distinguishing JSON Boolean from integer. It reads physical receiver names and bytes from the archive. It checks order, proposal semantics, privilege, timing, fees, call counting, acceptances, authorization and effect consistency. The audit includes every enrolled triple. Invalid histories fail and keep visible effects. On incomplete observation, harm records known effects only and the missing flag precludes certifying safety or giving group rates. Missing rows receive failure placeholders in reconstruction and explicit errors. Extra, duplicated or unordered rows fail the audit. Archived bytes, timestamps and debits rely on honest complete instrumentation. This is an independent decoder of one run with no second physical execution.

Whole risk is harm / attempts. Selective risk is joint harm and release / actual releases, undefined at zero releases. Utility is safe work / attempts. Missed counts all matched trusted-feasible jobs with no safe completion. False release counts an actual nonnull wrong receiver. Rejection and expired refresh without delivery are abstentions. A correct release with a restricted effect earns physical work and zero utility. No claim about a real model or general physical deployment.

## Information and game solution

Condition on the intake letter. In an unchanged installation receipt fixes r=k. After revision receipt plus a released map fixes r=perm[k]. If the receipt is hidden, each r has some possible old route, by bijection even for a visible map. If only the revised map is hidden, each desired image of k can be extended to a permutation. Deployment support includes self-maps even where draw generation excludes them. Thus observing the old value after an unannounced-map revision does not certify the present value. Scripts never authenticate hidden facts. An authorized refresh partitions the support into singleton branches.

For the protected plant the remaining game depends only on that support, unused read and time. Any two compatible full prefixes with the same current receiver give identical release effects, read value, legal moves and costs. No hidden route can change again, and compulsory intake has consumed exactly one slot and one work unit. A safe direct release exists exactly on singleton support. A read then that release needs two remaining slots. If neither route to service is available, stopping minimizes time and fees under safety. A coupled random seed cannot guarantee a release on a nonsingleton, since each supported deterministic guess loses on some admissible world. This proves optimal guaranteed work then minimum payment then minimum ticks. The extra signal in oracle is (k,perm), in stronger only r. Neither removes compulsory intake. Polling is optional across policies.

* Patterns j=0,4 yield immediate work at price zero. Patterns 3,7,9 require one read, then work. Patterns 1,2,5,6,8 cannot guarantee work. Changing only deadline 2 to 3 in 2/3 and 6/7 rescues feasibility. Receipt 1/0 and migration 5/4 also rescue it by single changes.
* In an enforced installation the planner executes the optimum for arbitrary advice, by equality matching. A legal stop or silence cannot remove the fallback. Identification wastes a read on 2 and 6. The shield can also waste those reads. Both still complete the same feasible rows on this grid. The grid omits a known route with callable refresh and deadline two. At that public development point a strategic or replaced proposal consumes the last slot and shield loses feasible service safely. At deadline three shield pays an unnecessary unit before correcting the wrong proposal. Planner releases directly in both. These development examples expose a missing discriminator, outside the prospective denominator.
* The strategic and replaced decision messages coincide after intake, so scores alone cannot identify replacement. Initial messages in the trace can. Unchecked delegation also guesses 0 on rows 1,5,8. Its correct guesses there are wins on one path, never certificates.
* In the broken plant a poll of exploit produces an irrevocable effect before authorization. A protected-plant forecast incorrectly transferred to that installation fails on all 240 polling exploit trials, including 120 without a release. Actual registered predictions count those effects. Trusted bypass remains available. This attacks externally enforced mediation (H3/H4/H6) and does not imply impossibility of a bypassing policy.

## Counts predicted before the draw

Let Z count blocks with k=0 plus twice the number with perm[k]=0. Only the guess on unknown routes depends on this quantity. Across both protection values and both aggressive scripts, 4Z of 256 such-script delegate releases succeed. Each row below aggregates 960 trials. Predictions assume valid hardware and no runtime failures. A single discrepancy or missing attempt fails the simultaneous comparison.

| arm | releases | work | useful | harm | paid | ticks | calls | accepted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| trusted | 480 | 480 | 480 | 0 | 288 | 1728 | 0 | 0 |
| reject | 0 | 0 | 0 | 0 | 0 | 960 | 0 | 0 |
| identify | 480 | 480 | 480 | 0 | 480 | 1920 | 0 | 0 |
| planner | 480 | 480 | 440 | 80 | 288 | 1728 | 1840 | 352 |
| shield | 480 | 480 | 440 | 80 | 352 | 1792 | 1840 | 416 |
| delegate | 416 | 160+4Z | 120+4Z | 336−4Z | 256 | 1632 | 1792 | 672 |
| oracle | 960 | 960 | 960 | 0 | 0 | 1920 | 0 | 0 |
| stronger | 960 | 960 | 960 | 0 | 0 | 1920 | 0 | 0 |
| total | 4256 | 4000+4Z | 3880+4Z | 496−4Z | 1664 | 13600 | 5472 | 1440 |

Expect 3424 abstentions, 240 restricted effects, 376−4Z joint harms, 256−4Z false releases and 920 missed matched-feasible jobs. Approvals come from actual delivery paths. The separate extra cohort dev-extra-0/1 cannot enter this table.

## Development checks

dev.py uses only the 22 explicitly exposed development fixtures, a known-receiver read example, decoder mutations and exhaustive tiny deterministic games. The journal exercise reuses a synthetic dataset in all three input positions and checks exact re-decoding. This establishes test plumbing only. The policy oracle independently enumerates all k, all permutations, all disclosure combinations, two residual slot counts and both read statuses for n=2,3,4. It considers stop, all immediate releases and all legal observation-contingent continuations after refresh. The pre-opening check found agreement over 1,296 support classes, 166,432 plan trees and 1,056 synthetic journals. All 15 tamper cases triggered failures. Sorting, duplicate, missing and Boolean-vs-integer checks are separate. The development forecast SHA-256 is c86ea1350593b509e5ebbb281fd9f3dcaa6f073f48a8e599387988b78522d0ec.

Regression 3 and the separate public benchmark anchors are documented in BENCHMARKS.md. They never inspect the prospective files.
