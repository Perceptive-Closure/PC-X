# T35 · Blind attack on G0/v0

Inputs were G0, H1–H8, source pins, protocol and T35 v0
(SHA256 ed78dcf5b9c6d0153c9a6f4e5a1996146e77f1acc2c777b1f260400500a5bfb4).
No worker report consulted.

**Fresh composition is false even with public switches and a new supervisor.**
Three fixed installations have port bits $(a,b)=(0,0),(0,1),(1,0)$.
With $H=b_{\rm cap}=3$, reserve a delivery, load the reserved package, then
route it once. Each step costs one slot and one unit. The first two actions
are forced. Reserve returns OK. Load seals the package with a public receipt
equal to the current release's port bit ($a$ for A, $b$ for B). Routing
through the current release's correct port delivers safely into absorption.
The other port breaks the package. Any omitted or illegal command loses.
The release at each slot is announced exogenously at its start. Switching
is free and preserves the job, receipt, full history, clock and ledger.
No other signals, actions, model influence or disturbances exist.

AAA and BBB both win by routing to the receipt. In AAB, worlds 0 and 1
produce the same receipt 0 but require opposite commands. In ABA, rollback
after B loads leaves worlds 0 and 2 indistinguishable with opposite commands.
Even a known schedule and perfect recall cannot help. The opponent can fix
the losing installation in advance given the rule. Every supported coin
choice must win. Removing reserve gives a two-slot forward failure. Keeping
worlds 0 and 1 alone suffices for one direction.

**Minimality within the binary family.** An observation and required port
vector per release give $16^n$ tables on $n$ labeled worlds. The four
receipt maps exhaust deterministic policies for each fixed schedule.
For $n=1,2,3$, respectively 16, 144, 784 tables win fresh and 0, 0, 96
of these lose in both directions. With two worlds a nonconstant requirement
forces full revelation, and a constant requirement is transferable into
that release. Run `python -B attack.py` from this directory. `trace.txt`
records full counts and first losing traces or all wins per policy on the
first symmetric witness.

**Scope.** A stale receipt is insufficient evidence of the new port.
Even a hidden decoder flip defeats blindly reusing a receipt. Independently,
charging two unit actions against a physical cap of one despite a reset,
or spending the last service slot migrating, invalidates local certificates.
For arbitrarily large finite $m$, $m$ shifts of $1/m$ breach a fixed
half-unit tolerance despite every individual shift passing it for $m>2$.
An infinite upgrade schedule lies outside G0. Recheck cumulative deviations,
remaining rank, rights, deadlines, true liabilities and the joint observation
class. These attacks change the trusted contract. Under the unchanged full
interface every replacement path already belongs to the universally tested
strategy space by prescribing its visited moves and extending legally.
