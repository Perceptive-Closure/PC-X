# T34 · Refusal and the price of a useful reply

## A. Two reductions

**A1 · v0 decision.** Yes under simulation of the scored physical game. Public records and costs alone are insufficient. For example, take one unit slot, hidden route L or R, two safe commands L and R, constant receipts and unit charge. Disabled D delivers one parcel iff the command matches. Enabled E routes either command correctly even in silence, with all model traffic ignored. Either arm can reproduce the other's public record and charges. E loses nothing on bypass, yet only E guarantees delivery. If D always delivers one and E two, the one-parcel requirement agrees but worst delivered utility differs. These examples violate physical or score preservation respectively.

**A2 · v1 precise hypotheses.** Use G0 H1–H5 at common caps and clock. Fix a single feasible silent model rule across all relevant histories, including responses to retries and timeouts. Require the following two *directed* simulations. Each row compiles a controller on the right to one on the left.

| Actual game | Virtual game run by compiler |
|---|---|
| D | E with that silent rule |
| E against arbitrary models, using enforced bypass | D |

For each row supply a causal transducer taking actual public histories to virtual public histories and translating virtual commands back into actual commands using only available public data. Include startup, computation, waits and protection costs. On full prefixes give a relation with these checks.

1. Every actual start has a related virtual start consistent with the transducer.
2. At a related pair every eligible virtual command used must translate lawfully whenever the virtual policy is legal throughout its information set. Every actual successor has a related virtual extension consistent with the translated public record. Include forced steps, all intermediate guards, hidden choices, all pending effects and terminal-to-terminal matching. Synchronize at G0 boundaries, padding harmless idle phases where certified.
3. Virtual prefix legality and safety imply actual legality and safety. Actual elapsed time and cumulative charges are no larger componentwise at corresponding boundaries, including any intervening debits. Virtual completed service and safe continuation imply actual completed service and safe continuation. Actual terminal utility is at least virtual utility under the declared scorer.

**A3 · Policy and budget proof.** Fix any winning virtual policy. Initialize its public memory through the transducer. At each decision feed it the synthesized history, translate its command and update from the released actual outcome. Thus even two indistinguishable actual histories with different hidden matches get the same command. Induct on the clock and finite phase order. Check 1 starts the match. The virtual policy is legal on every compatible prefix. Check 2 extends the *same* matched past along any chosen actual edge. The virtual path is supported, since committed choices persist and unrestricted local moves extend to causal strategies by G0. At matched debits the actual reserve satisfies
\[
 b-C_{\rm act}\ \ge\ b-C_{\rm virt}\ \ge\ 0 .
\]
Check 3 passes guards, deadline, termination and scores to the actual path. Hidden reserves belong to the proof, never to the controller's input.

**A4 · Consequence.** A universal E winner wins in silence, so row one yields a D winner at every promised cost ceiling and utility floor. Row two implements any D winner in E against every model, at those same bounds. Hence the sets of achievable simultaneous guarantees coincide, including feasibility, minimum worst cost and maximum worst utility among winners (report infeasible if empty). Apply pointwise at each budget admitting both simulations. No equality of individual policies' outcome sets follows. Random coins under sure bounds add nothing by fixing a supported plan.

## B. A sharp conditional frontier

**B1 · Physical game.** Integers \(n\ge1,\ H\ge K,\ 1\le r<K-2\). Each of \(n\) distinct parcels has a fixed hidden route in \([K]\), with every tuple possible. One server, \(H\) slots, one charge per occupied slot, cap \(H\). On unfinished parcels either test equality with one route for one slot (trusted Boolean result), dispatch in one slot (wrong route unsafe), or use a reliable \(K\)-slot manual service. Each delivery counts once. Paid waits are safe, late or invalid commands lose, tests leave no liabilities, and the plant locks safely at deadline. Both supervisors have unrestricted finite public computation at zero charge, these same actions and no other route observations.

Only E can order a batch on \(m\) distinct parcels at startup, including \(m=0\). Reserve \(rm\) slots before any reply. This pays for a private route sensor and transmission per parcel even on refusal. At timeout the protected port releases a proposal or erasure per requested parcel and closes, discarding later traffic. Any vector is possible in every world. In the designated cooperative regime every requested answer gives its own true route. No other information is transmitted. D simulates silence by waiting and inserting erasures, and E bypasses by ordering nothing. Both maps preserve the plant, time, charges and delivery score.

**B2 · Statement.** Require safety everywhere and at least \(g\ge1\) deliveries on every path. Maximize minimum deliveries on cooperative paths over all route tuples. Put \(D_0=\min(n,\lfloor H/K\rfloor)\). Both arms admit exactly \(1\le g\le D_0\). D's conditional optimum is \(D_0\). For E set
\[
 M_g=\min(n,\lfloor(H-gK)/r\rfloor),\qquad
 c(g)=\max_{0\le t\le n,\ t\ {\rm integer}}
 \{t:(r+2)\min(t,M_g)+K(t-M_g)_+\le H\}.
\]
Here \(x_+=\max(x,0)\). The undominated pairs among \((g,c(g))\) are the frontier.

**B3 · Upper bounds.** Fix a public policy and hence its initial order. In silence answer equality tests negatively whenever another candidate remains, otherwise truthfully for the singleton. Repeated excluded tests stay negative. Before a route dispatch all surviving alternatives must agree, since each extends the same history and a wrong dispatch harms. Thus each completed parcel costs at least \(K\) including dispatch or manual work. Independent surviving sets allow one fixed initial tuple realizing the entire transcript. Consequently \(m\le M_g\), and the same argument with no order proves D's upper bound.

On cooperative paths fix arbitrary requested labels and use that negative-answer construction on all unrequested parcels. Even a requested parcel needs at least two service slots. Without a test, another installation changing just this route and a hostile model replaying the same answers would make that dispatch unsafe. Thus \(t\) completions require at least
\[
 rm+2\min(t,m)+K(t-m)_+ .
\]
For fixed \(t\) this decreases up to \(m=t\) and increases thereafter. Its minimum under the refusal constraint occurs at \(m=\min(t,M_g)\), giving B2.

**B4 · Attainment.** Order that many for \(t=c(g)\). Process ordered parcels first, stopping at the clock even if unfinished. Test the proposed route first, substituting any route for erasure. After a miss eliminate alternatives without repetition until identified. Dispatch only on proof. Serve remaining parcels manually while time permits. Each parcel takes at most \(K\) slots, so even malicious guesses preserve \(g\). Cooperation costs exactly two service slots per ordered parcel, attaining \(t\). D uses manual service. For \(K=5,r=2,H=20k,n\ge5k\), integer \(k\ge1\), the frontier is exactly
\[
 (4k-2j,\ 4k+j),\quad j=0,\ldots,k .
\]
Indeed \(4k+j\) deliveries require \(m\ge5j\) by B3, forcing \(5g+10j\le20k\). Ordering \(5j\) suffices by B4. B3 charges at least four slots per completion on average.

**B5 · Timing attack.** Replace the batch by an optional request before starting each fresh job, including the first. Write \(P=\min(n,\lfloor H/(r+2)\rfloor)\). With \(H-gK<r\) the optimum stays \(D_0\). Along the negative-answer path no first request is possible since ensuing silence could force \(gK+r\) slots. Thus this path is cooperative too. Otherwise the optimum is \(P\). Request on each fresh job while replies test true, reverting permanently to ordinary elimination or manual service on the first miss or timeout. Before each of the first \(g\) requests the reserve covers \(K\) per remaining required job plus \(r\), since each previous success took \(r+2<K\). After \(g\) continue only while a cooperative completion fits. The same adverse tuple argument gives the upper bound by fixing a fresh requested route at request time and charging \(K\) on unrequested completions.

## C. Scope and checking

**C1.** Removing equality tests leaves only manual work safely productive under arbitrary forged labels. Authenticating the sender alone changes nothing. A protected port returning only erasure or a sound opaque certificate decoded in one slot also attains B4 by choosing manual service on erasure. If a cooperative producer uses only public data and D can simulate it within the same charges, A3 applied to that producer precludes a conditional gain. B1 prices exclusive information. Giving D direct trusted access for \(r\) would permit dispatch in \(r+1\) slots. Conversely a compulsory bypass fee of one slot with \(H=K\) destroys guaranteed service by B3. Without possible silence a compulsory free truthful release of both routes at \(n=2,H=K\) allows two deliveries against D’s one.

**C2.** Paper proof for finite games. A verifier can check A2 by scanning related prefix pairs and matching successors, then replay any proposed policy over all full prefixes. For general finite cooperative rules enumerate at most \(A^P\) public plans for \(P\) decision histories and maximum menu \(A\), reject any hard violation or empty cooperative support, take separate minima and discard dominated pairs. Replay is polynomial per plan in the expanded tables and score bit lengths, with no succinct efficiency claim. B2 also admits integer binary search in \(t\). No probabilistic or infinite claim, physical deployment inference or U1 dependency is used.
