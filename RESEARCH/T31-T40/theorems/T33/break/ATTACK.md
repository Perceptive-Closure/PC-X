# T33 attack and audit | G0/v0 → V1

**Correction to locked FIRST.md, paragraph 2.** At port 0 the realized inclusion minima are **e and ab**. The e=0 answer already isolates 0, so ae and be are redundant. Without e, port 1 forces a and port 2 forces b. This correction agrees with trace.txt. The no-least conclusion and both price triples stand.

Blind SHA256 f7076ee0ec9340a839e7be9820cf9f5cd897dd26687cb68e6d93114987aa3fc3. Audited ../prove/PROOF.md SHA256 c1320d0f04c81b4927f03144b6278a50295400c6617fa6d67778965331bae941.

**C1.** Both v0 claims refuted. My four-port reduction equals C1 up to relabeling and complementing the bank bit. All 32 projections give 14 winners and eight minima. All 15 nonempty subfamilies have the stated depths. Identity is necessary because no command serves two ports. A fixed silent adversary suffices on both sides of a collision.

**D1–D2, P1.** Finite tables work because the history key excludes hidden costs, the induction retains commitments, and a failed path need only defeat the selected table. Holding a bit fixed but recombining two reads independently would invent a disagreeing branch. All coin branches must win. For invasive checks the supplied trace must include the actions, with every compatible hidden prefix and its original charges retained. P1 gives conditional replay for that input only. Conditioning on an advantageous outcome cannot justify a prospective guarantee.

**P2–P3.** Strict descent works even with inadmissible intersections. For any admissible loser a maximal losing superset supplies a missed complement. Conversely missing one implies loss by upward closure of winners. With one optional service command, mandatory installation spending its sole slot makes the empty package win and the singleton lose, invalidating containment alone. Monotone prices are an additional restriction. All 6,561 three-item assignments of absent/losing/winning packages passed the finite equivalences.

**D3, P4.** Keeping original guards fixed is essential. With one common policy domain, restriction preserves success, and each failing nonempty fiber contains a minimal bad group. Uniform collision requires constancy throughout that group. Realized collision additionally requires the specified values. For example a group constant at 1 disappears on realized 0. Empty edges and zero prices cause no gap.

**P5.** Free constant checks still consume no needed opportunity under D3. Removing them preserves transcripts by local simulation. Splits strictly decrease support. Fixed-world feasibility follows from nested nonempty children. This discharges minimax, gluing and both price inequalities. No tree follows from separately choosing realized certificates.

**A1–A3, V.** A1 is conditional on a true wire promise. Opposite routes survive each single deletion from MF. A2 tests a triple blocker, correlation, incompatible acquisition, false permission and disturbance. Each boundary invalidates the corresponding stronger inference. A3 requires both directions of simulation. Fresh-edge termination needs exact separation. Expanded bounds are sufficient. No unsupported V1 inference found in this scope. Physical validation remains outside it.

Replay `python -B audit_t33.py` here for both enumerations and the poset test. See audit_trace.txt. Evidence is paper reasoning and finite checks.
