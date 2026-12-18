# X26 primary freeze · G0/v0 with T39 scope 1.1

Exploratory deterministic enumeration. T39 statement, proof, scope ruling and disposition already seen. No held-out set, random seed, tuning, statistical threshold, live model or physical test. Lock before coding and lock code before running. Exhaust the following finite tables once, preserving failures. Exact comparisons require zero discrepancies.

## One-slot service

Pick one public mask before hidden realization. Full inventory is affordable. Prepay per-job credits for installation, validation, monitoring and operation in that order, summing all four at equal weight even on failure. Price includes reserved computation, timing and checking. There is no additional read or action charge. All prefixes until actuation are safe. A common public decoder sees only released readings and chooses one n-bit command. Actual on-time routing to hidden n-bit x serves all parcels safely and absorbs. Any wrong bit harms a recipient. Waiting, refusal, invalid or late commands expire without work. There are no subsequent effects. Any model messages can be ignored and give no information under silence. A protected independent coin cannot help under universal support.

**Bank cases.** A mandatory bank costs (n,n,n,n) and reveals b=x XOR k for hidden calibration k. Every x,k pair occurs. Mask bits from least significant upward are enforcement E, isolation I, timing T, fallback F, coin P, then for block i=0,...,n-1 its archive A_i and m raw sensors in order j=0,...,m-1. Enumerate all masks. All items cost (1,1,1,1) except A_i at (0,11,1,1), buying validation of an existing calibration record. With all EITF the command always executes, including through silence. Any omitted E,T,F permits respectively refusal, expiry or no command. Omitted I permits inversion of every bit. Ordinary execution remains possible. Simultaneous failures combine by suppressing delivery before inversion. P can be ignored.

Normal archive returns k, normal raw readings repeat x_i with every pattern of at most one flip **per block**. Generate full potential readings before masking, allowing all combinations across blocks. No fault indicators are public. Cases are as follows.

- B (n=1,m=5) and D (n=2,m=3) are normal.
- X is B allowing up to two flips instead of one.
- L is B with last raw sensor j=4 always late and hence blank.
- C is B additionally allowing a single common event forcing all raw readings low. K is B additionally allowing archive inversion.
- J is B allowing either or both of the C and K events, including neither.
- H is D additionally allowing one common event forcing **all** raw readings of **both** blocks low at once.

**Relay controls.** One bit x, both values possible. Mandatory functioning controller and actuator (1,1,1,1). Optional sensor s (bit 0) and inline relay r (bit 1), each (1,1,1,1). No other items or hidden parameters. In U the sensor if present reveals x with or without relay. In V the relay if present delays it past commitment. In W the sensor is permanently disconnected. Missing or delayed readings are blank. Exhaust all four masks per case.

## Analysis and baselines

Directly group all compatible released transcripts. Require a common successful action per group under every allowed outcome. Retain each mask, cost vector, verdict and one failure reason (first missing E,I,T,F in this order, otherwise two colliding rows) or winning decoder via its unique response per attainable transcript. A basis is a winner with no winning proper subset. Report all bases, winner counts and cheapest price, including infeasibility. All baseline outputs are evaluated by this same direct test. Ties after each objective use smallest integer mask.

1. Exact minimizes total over winners. Count minimizes number of optional items over winners, breaking ties by total first.
2. Redundancy buys EITF plus all raw in bank cases, both items in relay cases. No post hoc repair.
3. Fresh cuts for banks use singleton E,I,T,F and every pair with same b and different x, adding the mask of differing on-time optional answers. Deduplicate and retain inclusion-minimal edges, including any empty edge. Hit every edge with a cheapest mask. For relays use the transparent U cuts ({s}) in all three cases, explicitly testing projection failure. Frozen cuts always reuse B for one-block and D for two-block banks, U for relays. Report false passes and false rejections for **every** mask under both cut predictions.
4. Greedy uses fresh reduced edges (U edges for relays), starting empty. Buy an unchosen item maximizing number of still-unhit edges covered per total credit, ties by lowest bit index. Stop once covered or declare infeasible if no positive gain.

Record selected masks, cost vectors, feasibility and absolute cost gap to exact for winners. Abstention on infeasibility has no gap. Predict B and D need three normal raws per uncalibrated block, calibration costs one extra per block, X needs five, C/H defeat raw replication, J fails, and V breaks upward closure. Fresh bank cuts should match exactly. Greedy may overpay. No approval law or likelihood is assumed. Relevant G0 checks are exclusive-action n-way guessing versus authenticated reads and the three-action pairwise obstruction. Other pricing and probabilistic regressions belong to separate interfaces.
