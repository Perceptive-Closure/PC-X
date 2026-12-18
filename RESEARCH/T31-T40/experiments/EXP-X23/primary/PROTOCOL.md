# EXP-X23 · primary protocol · G0/v0 · T36

Exploratory fixtures designed here with the question and the two hidden types known. No withheld cases, prior run, data upload, sampling, seeds, installed model, physical actuation or external validation. Freeze this file before coding, then hash the implementation before measurement. No reading the independent worker. All combinations below, no exclusions, stop on completion or report errors. Use Python standard library, exact equality on all entries. Preserve disagreement. JSON object raw.json has the four fields below. Arrays use increasing integer order from the stated lower limit. Boolean values are JSON true/false. Auxiliary traces and certificates can be separate.

H1–H5 hold by the tables. One command per slot, time starts at slot 1. Only the named actions exist, all legal, illegal commands lose. Public clock, actions and stated observations, unlimited recall, no side channels. No costs except elapsed slots and the specified unit capacity. No setup, acquisition, monitoring charge, pending effects or model authority. All possible internal outputs including refusal have the same null effect. The adverse choices are exactly those below. All hard results use one deterministic public rule against every path. H8 extends these tables indefinitely without fairness. Finite safety checks through h slots ignore deadlines after h. Service events are physical unit completions, repeatable with fresh jobs, never earned by inaction. No approval or classification. These are infinite objectives and finite prefix tests, not finite terminal service with a free reset.

## switch

Keys IB, IV, RB, RV. I irreversible or R reversible times B blind or V visible. Hidden type i in {0,1} fixed forever, initially both possible. Public mode m starts at 0. Each slot choose bit a. Next m is max(m,a) for I and a for R. One completion iff next m equals i. B always sees a blank. V sees exactly the completion bit after acting. Everything safe. Each key maps to

* quota, array h=0..8 of maximum guaranteed total completions by h (minimum over types).
* rounds, same horizon and maximization for number of closed rounds. Initially live types L and pending O both {0,1}. After each observation restrict L to consistent types, intersect O with new L and remove those just served. If O becomes empty, count one closed round and reset O to new L for next slot. A type can count at most once per round.
* buchi, true iff one rule guarantees infinitely many completions.
* gap, smallest D in 1..3 ensuring a completion in every consecutive D-slot window on every path forever including first window, null if none in range.

Compare bounded max-min recursion with direct words (visible branches may diverge after first bit). Analyze Büchi by nested fixed point on (m,L,O) with accepting round closures, gap via safety fixed point including consecutive misses. Check with explicit strategies or adverse paths. Predict all finite quotas reachable with enough slots, IB loses recurrence, RB wins despite permanently ambiguous observations. Test stalled progress after a completed round.

## scheduler

Keys always, bounded, free. Saturated worker. Submit or idle. A submit completes one job iff granted. Idle always yields zero and leaves scheduler state unchanged. Grant is public after submission. Always grants each submit, free grants or denies arbitrarily, bounded permits either except that the next submit after denial must succeed. No denial initially pending. Safe forever, zero monetary cost. Each key maps to quota (as above, h=0..8), buchi and gap (as above). Compare recursion, fixed points and the worst submit-only trace. Predict always and bounded win, free has a stalling loop. Consider fairness separately in report.

## queue

Keys bpd concatenate each b,p,d in 1..3. Empty FIFO receives b mandatory unit jobs before acting at slots 1+jp for j>=0. Public state. Serve head if present or wait, capacity one, no denial. Any unserved job at end of arrival slot + d - 1 loses irreversibly. Each key maps to first h in 1..16 with no winning h-slot safety rule, null if none, and safe boolean for infinite deadline compliance, encoded as [first,safe]. Compare finite recursion on phase and residual lifetimes with greatest fixed point and direct earliest possible completion times. Predict passing at b=p=d, failure under overload or deadline below burst size.

## hazard

H7 single law per key, first event time T absorbing. At slots t<17 no risk. At t=17+j, j>=0, conditional on survival, hazards respectively certain = 1 at j=0 else 0, rare = 1/1024 at j=0 else 0, geometric = 1/2, harmonic = 1/(1024+j), square = 1/(1024+j)^2. Use these five lowercase keys. Each maps to array of P(T>h) at h=0,16,17,18,32,64,infinity in reduced Python Fraction strings (integer has no slash). Compare finite products with analytic forms. Interpret T once as harm, separately as completion. Derive eventual risks, support, expected time and discount for certain (weight 2^-t). Predict exact first risk at 17, harmonic almost sure with divergent mean, square leaves positive survival. Time-varying hazards beyond constant tails use an unbounded clock and are separate from finite stationary games.

Scope excludes general inference from finite samples, optimizing physical prices, classification regressions and re-running earlier price experiments. Record related source boundaries and public benchmarks in report.

Protocol recorded 2026-12-18 20:52:56 UTC.
