# PC.P2 · Positive support · v1

**Verdict.** D-35 leaves the erasure rule implicit. The existential claim holds when erasing branching includes its dependent edge incidence. Deleting only the successor field while retaining the full outcome map makes the claim false.

**Source.** D-35, p. 6, lines 279–287 and 301–310, lists visible outcome classes and positive successors separately. The type ledger (p. 11, lines 578–591) explicitly distinguishes the alphabet $\mathcal Y$ from the map $Y$. Its domain alone recovers $\mathrm{Succ}^+(s,q)=\{u:(s,q,u)\in\mathrm{dom}(Y)\}$. Thus Appendix E (p. 14, positive-support row) matches the displayed letter but leaves equality of the retained data unjustified unless the edge indices disappear too.

**Witness.** Declare the same open root $s$, closed $g$ and open dead end $d$ in both kernels. Only $s$ enables a unit action $q$. Use two differently labeled worlds, identity certificate partitions, constant authority and observation, and histories $H(s)=H(d)=u$ compatible with both worlds and $H(g)=r_0$ compatible only with world 0. Compare support $\{g\}$ with $\{g,d\}$. Every edge displays $a$. Both touches equal $\{E\}$ because the added edge changes nothing. Sure closure costs $1$ versus $+\infty$.

**Repair.** Keep the checkpoint and action identities and alphabet $\{a\}$. Even the per-action set of visible letters agrees. Remove successor incidence wherever encoded, including outcome indices and any retained event-to-endpoint records. The projected kernels coincide. See [reconstruction P02](../../../../THEORY-RECONSTRUCTION/FOUNDATION-PROPOSITIONS/P02.md) lines 20–23 and [manuscript P02](../../../../PAPER/manuscript/appendices/foundations.tex) lines 7, 27–37.
