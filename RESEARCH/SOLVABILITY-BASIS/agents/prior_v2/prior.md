# C5 v2 prior-work challenge

20 December 2026 UTC. Post-holdout review of the [statement](../../results/bands-v2.md) and [proof](../../results/bands-v2-proof.md), following [C3q](../../MAIN-THEOREM.md), the [first priority check](../priority/prior.md) and the [external review](../external/review.md).

**Verdict.** Both sharp formulas are routine consequences of standard min-convolution and elementary properties of this input class. The sources checked do not state the two extrema together for integer-ended bands and one fixed continuous tariff. This leaves a useful specialization with explicit witnesses. A search miss offers no evidence of priority.

## Shortest reduction

Write \(D=[A,B]\), \(I=D\cap\mathbb Z\), \(P(F)=\min_D(F+T)\) and \(P_t(F)=P(E_tF)\). Keep \(T\) fixed and continuous. For every \(t\ge0\),

\[
P_t(F)=\min\left\{P(F),\ \min_{a\in I}[F(a)+E_tT(a)]\right\}.
\]

Indeed at fixed \(z\) minimize \(F(x)+t|x-z|\) over \(x\). The function is affine between successive points of \(I\cup\{z\}\). Selecting \(x=z\) gives the first term after adding \(T(z)\) and minimizing over real \(z\). Selecting an integer gives the second. Dropping the diagonal can be wrong even for full bands if the tariff has a strict interior minimum between integers.

Now \(P_m(F)=P(F)\) by the \(m\)-Lipschitz bound. Compare the two displayed minima at \(m\) and \(q\le m\) entry by entry. The diagonal stays fixed and every other entry falls by at most \(W(q)=\max_{a\in I}(E_mT(a)-E_qT(a))\). Thus \(0\le P(F)-P_q(F)\le W(q)\). This step only uses affinity on unit cells and the Lipschitz bound. At a maximizing \(a\), take \(F=m|\cdot-a|\) from \(m\) point bands. Its \(q\)-envelope is \(q|\cdot-a|\) by the triangle inequality, attaining the bound. Taking \(q=\min(m,r)\) proves sharp direct loss.

[Kolmogorov, Pock and Rolinek, *Total variation on a tree*, §4, Algorithm 2 lines 2–3, p. 9](https://arxiv.org/pdf/1502.07770#page=9) give derivative clipping for one convex unary and a symmetric edge. Extend the interval distances to the line. Projection back onto \(D\) cannot increase either term for \(z\in D\). On each open unit cell the original slope is an integer in \([-m,m]\). Thus clipping at \(r\) determines clipping at \(k=\min(m,\lceil r\rceil)\). For \(0<r<m\) nonintegral replace saturated slopes by \(\pm k\) with the same sign. Otherwise the two outputs already agree. Both envelopes preserve the minimum, fixing the additive constant.

Consequently identical records give a common \(P_k\). Both prices lie in \([P_k,P_k+W(k)]\). The preceding \(F\) at an anchor maximizing \(W(k)\) and \(G=k|\cdot-a|\) give the two extremes because \(G\) uses \(k\) point bands padded with \(m-k\) full bands and \(E_rF=E_rG\). This proves sharp ambiguity over all records, including \(r=0\) and \(r\ge m\). The distinction between integer knots, integer slopes and availability of both cone inputs accounts for all class-specific steps.

The midpoint gives uniform absolute error \(W(k)/2\), forced by the same pair. This is the scalar case of [Packel and Traub, *Information-based complexity*, “The radius of information” and following theorem, PDF pp. 3–4](https://iiif.library.cmu.edu/file/Traub_box00029_fld00011_bdl0001_doc0001/Traub_box00029_fld00011_bdl0001_doc0001.pdf#page=3). Their finite-dimensional information can be the vector of envelope values at integer knots, since clipping leaves the envelope affine between them. Recovery theory supplies the radius principle once the spread has been evaluated.

## Exploratory cost check

[Kolmogorov et al., §3, Lemma 2, p. 5 and §3.2, pp. 6–7](https://arxiv.org/pdf/1502.07770#page=5) already give linear work and at most the input breakpoint count for each continuous piecewise-linear message with untruncated absolute-value edge. This applies even to nonconvex \(T\). Extend it constantly outside \(D\), adding at most two knots. Projection preserves the restricted envelope. Normalize each output to minimum \(\min_D T\), since their representation omits an additive constant. Merge the two ordered breakpoint lists. On each closed piece the difference is affine, so test only the least and greatest integers it contains, skipping empty pieces. For \(p\) ordered rational pieces and rational rates this takes \(O(p)\) arithmetic operations, comparisons and floors, without a unit-cost claim for arbitrary bit lengths. Rate zero gives a constant. [Felzenszwalb and Huttenlocher, Algorithm 2 and Theorem 3.1, p. 423](https://cs.brown.edu/people/pfelzens/papers/dt-final.pdf#page=9) give the sampled-grid analogue. Sampling only integer tariff values can miss the real minimizer. No finite evaluation algorithm follows for arbitrary continuous \(T\).

## Public queries

Direct source checks above supplemented the following generic searches. No new experiments were run.

- Kolmogorov Pock Rolinek continuous piecewise linear nonconvex min convolution distance transform tree total variation derivative clipping
- Pasch Hausdorff envelope exact Lipschitz regularization error bounds min convolution convex piecewise linear functions
- radius of information optimal recovery worst case error diameter scalar nonlinear information functions
- radius of information nonlinear scalar problem worst case error half diameter optimal algorithm real-valued functions
- optimal recovery diameter information half radius scalar information based complexity real-valued
- "Pasch-Hausdorff" "piecewise linear" approximation optimal error Lipschitz envelope
- "min-convolution" "total variation" piecewise linear exact recovery integer slopes distance transform
- distance transform convex piecewise linear slope clipping worst case error infimal convolution sensitivity
