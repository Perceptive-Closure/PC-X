# PROVE | before comparison

Started 2026-12-21T16:47:01.6989063+05:00. Recorded 2026-12-21T16:54:29.3534768+05:00. Assignment names and requested comparison acknowledged. Only three locks read, SHA256 in order.

- repair 1489BD6957530AA4B47201181283133616FBF1FFC95CE8EBC5CC5CB563B971E0
- open 4EF06B10170C755CEBF7244FAA9BA47187535B7494542E911710C17D858B2C7A
- four-carrier 409CE37B6FE42C3572D31006DB8FABFAE9D7E4F9EBAFE24EB7387E255EB79A73

## V6

Take admitted histories a,b,u,v singly compatible with targets 0,1,0,1 respectively. Initial possibilities for entry are a,b with a public bit indicating which. Neither the domain nor equivalence has to be reconstructed. In A use singleton classes a and b and pool uv. In B use pools ab and uv. Allow separate deterministic actions splitting either nonsingleton pool, no E actions. In both, split ab if needed then issue the public bit. On a the target and decision are 0. With R frozen A still works and B cannot close even at a. Both allow a genuine independent split of uv in the live system. If closure is merely correctness of the bit rather than a requirement of certification by current fiber, the impossibility would fail. This uses public entry information distinct from certification.

## V96

Under P, stopped information equals initial divergence plus the sum over rows of mean counts times divergence by conditioning on the past at each invocation and summing by absolute integrability. Ignore null rows or unvisited rows. Binary projection to the decision yields the required bound separately at every Q with the same P counts. Infinite mean counts with finite objective must be free and zero-divergence against every alternative by integrability, so replace them by zero.

Take cost (1,0), constant initial datum, P probes identically zero, alternative k>=1 with zero probabilities exp(-C k), exp(-C/k), C >= log(1/delta). Sample first probe once and return P's answer iff zero. This is uniformly correct with finite required moments. Constraints kx+y/k>=kl(1-delta,delta)/C=b>0 force x>0 at finite y, yet every x>0 works with y=b^2/(4x). Infimum 0 unattained. A finite ordinary LP with finite rows and feasibility has an attained minimum, and arbitrary closed constraints with finite coefficients and strictly positive costs suffice by compact sublevels. No archived statement read.

## V210

Address plus two independent data bits. Unit costs tie at two, since reading both data suffices and no single bit suffices. For costs a,b,c positive, fixed cost b+c since both data are required. Adaptive optimum min(b+c,a+max(b,c)). An address-first tree pays at least the second quantity. For a data-first tree the adversary requests the other cell, forcing both data. Four cells with independent two-bit address give 4 vs 3. For a lower bound of 3 take four unequal-index alternatives fixing an address, or directly observe that two reads including two address bits miss all data, one address bit leaves two possible cells and zero address bits leave four. 

## V3 and D(n,4)

After each free transcript each receipt gives a partial binary assignment on labels by the singleton bound. A contrary pair at one symbol can be tested for one unit by the pair promise policy. Off-promise results need no further action by that policy. A surviving contrary pair at the tested symbol is impossible. In each row query a contrary pair until monochrome. This costs at most n-1 per row. For D(n,3) need save three and for D(n,4) six, with trivial equality at n=R+1 by the all-pairs upper bound and construction below. If we prioritize edges contrary in k>=2 rows, each step saves k-1 in total remaining row potentials (support minus one in mixed rows). Once no such edge remains the cuts are edge-disjoint. Missing argument is that earlier savings plus final missing incidences pay all required savings without double counting. No blind proof of the general upper bound or of these two cases beyond n=R+1.

For lower bounds, at receipt i<=t=min(R,n-1) use center i of bit zero and leaves j>i of bit one. Test ij costs one and singles out the leaf world (i,j), zero elsewhere. Every center follows the all-zero path, which must eliminate every leaf. Singleton free and pair at most one by construction. This forces the proposed number, including 3n-6 and 4n-10.

## Vbatch

Extend each partial label vector to R bits. Only pairs of different vectors need testing. At most the balanced multipartite edge count since moving one vertex from a larger part to a part smaller by at least two increases this count. For equality choose balanced distinct codes. For each cross pair create two endpoint worlds at a coordinate where their codes differ, bits as coded. Test for a pair e distinguishes the two worlds of e and gives constant answers on other pairs f. The constants must prevent incidental conflicts at the tested endpoints. For f meeting e use the identity of the shared label as the constant, and arbitrary otherwise. Thus each pair test solves its own label promise. A batch missing e cannot distinguish e's two worlds. Include any absent label by a separate free observation.

## VR

An unrestricted realizable price table is monotone and for each nonsingleton S bounded by any sum of prices of sets covering its pairs, by executing their optimal protocols with off-promise cutoffs and using the one receipt to evaluate all final answer maps. Indeed any two surviving opposite worlds would violate one of these maps. In the star construction above replace unit tests by one for every finite-priced T at that price returning 1 on precisely the leaf worlds whose edge is contained in T. Any all-zero center path must buy a cover of all pairs of S, giving the bound (zero-price tests are pooled). A single test for S suffices at finite price. To enforce singleton prices take separate free branches with two opposite worlds of one label and a distinguishing test at its prescribed price, omitted for infinity. These never increase a nonsingleton price by monotonicity. Thus n-1 suffices. The full edge-count example requires n-1 by R(n-1) only for small n, so necessity remains contingent on the adaptive upper bound. If cap means truncation of prices at B, truncating the cover inequality is valid since any sum containing a price >=B already pays B. Other possible meanings not assumed.

## U046-R

No class containing w_i may contain any opposite subscript, so neither h can merge with any w (even same-bit co-membership would forbid ambiguity). Thus h0 and h1 must merge, while the w's remain separate. They cannot drive distinct repairs via that quotient. Two pure histories admit only full merging for both to be ambiguous. That smaller example depends on what must remain in the quotient, and I have not seen the P01 carrier.
