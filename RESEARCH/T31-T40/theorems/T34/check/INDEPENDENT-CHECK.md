# Independent check · T34 G0/v0, repaired v1 and U1.1

Paper audit and bounded replay, 2026-12-18 UTC. I saved and hashed FIRST.md before opening the proofs or attack. Its batch illustration uses a different production law. The arguments below check the actual parcel game. SHA256 inputs are relative to T34.

| Input | SHA256 |
|---|---|
| check/FIRST.md | 674caba97158ffabf030daed1c4018d8264c1b65485ece3a8b6df9088bd70a9e |
| prove/PROOF.md | c7baf2c8c66ad7d016b2f63d78c018baee5ade3a9991bb428ad749cf67fdb870 |
| break/ATTACK.md | 27cbf941bf1f299a57a1aaaf157e8e538896783d9343074cee26045f6f8896df |
| UTILITY-PROOF-first.md | 4864cf21b0da072510abbb0cf8c50b7f494c387ccbbfa712e4c3250384c27ccd |
| UTILITY-PROOF.md | befbbf027f1e35f594674cab64ca3d6c795f7502da06558e9fcf8789a4126848 |

## A1–A4 · what survives refusal

The first unsupported inference under a records-only reading of v0 is transferring physical completion from matching observations and cost. This is fatal. The A1 route example gives weak improvement on bypass. The attack's stocked feeder makes bypass exact. A disabled feeder always delivers zero for one unit, while enabled invocation always delivers one even in silence under the identical record. Adding a common two-unit guaranteed job separates the optimal prices. Raising both feeder outputs by one separates utility among winners.

A2 repairs this gap. The actual-to-virtual relation must cover every actual successor while extending the already matched full past. One public transducer per row fixes commands even when several hidden matches exist. G0 H1–H5 ensure supported paths, consistent private commitments, prefix guards and completion through any pending effects. Induction over the finite clock and phases then gives A3, including componentwise residual dominance at each debit. A single feasible silent rule yields the E-to-D policy map. Protected bypass gives the reverse map against every responder. Thus simultaneous attainable ceilings and floors coincide at common caps. A scalar optimum requires a fixed cost order. Expected values would need a law argument.

## B1–C2 · frontier

The sensor and transmission cost \(rm\) before any answers, even for total refusal. D can spend those slots waiting. E can order zero. On each silent or unrequested parcel, answer negatively while a different route remains possible. Repeats give no additional exclusion. Independent route sets leave one fixed initial tuple realizing the whole path. Dispatch needs a singleton, so each such completion costs at least \(K\) including dispatch. This gives \(D_0\) and \(m\le M_g\).

Even on the cooperative path, an untested requested dispatch would fail universal safety under a change of that route with identical forged messages. Hence the time lower bound is \(rm+2\min(t,m)+K(t-m)_+\). Its successive slopes in \(m\) are \(r+2-K<0\) and \(r>0\), proving the stated minimizer. Testing a suggested route first and eliminating without replacement takes at most \(K-1\) tests. Dispatch then fits all guaranteed jobs. A partial final test sequence leaves no liability. Cooperation meets the lower bound. In the staircase family \(H\ge\max(4t,5t-m)\) forces \(m\ge5j\) for \(t=4k+j\), hence \(g\le4k-2j\). Equality is attained.

For B5 the first fresh request on the negative path would require at least \(gK+r\) through silence. With that reserve each verified hit adds \(K-r-2\) slack and one miss can consume the reserved fee. Fixing each fresh requested route when first requested preserves a single realizing tuple. Completed requests cost at least \(r+2\) each, and unrequested parcels can be made to cost \(K>r+2\). This proves the adaptive upper bound even with interleaving.

C1 needs erasure recognizable without a decoding slot. Charging one on silence would invalidate the quoted fallback accounting. For example, take \(K=4,r=1,H=10,n=3,g=2\). Two orders leave exactly eight manual slots and enable three cooperative completions. Debiting one more slot to learn of erasure loses the second guaranteed delivery on the adverse path. Sender authentication alone cannot exclude a replayed wrong route. A compulsory bypass slot at \(H=K\) removes the last viable option since even one request already exhausts the slack. C2's enumeration concerns expanded finite histories. I found no remaining gap in the main frontier.

## U1.1 · price, exposure and guard

The first local error in original line 7 was bounding low-probe variation on arbitrary pairs by \(1/4\). The outer endpoints give \(3/8\). U1.1 restricts this to the inner pair, adds the missing cost bound and resolves the ambiguous plateau. There the errors require \(l+2h\ge4/3\). With \(l+h\le1\) this forces price at least \(7/12\) and positive use of high.

Fix either route. Average the two fixed tags only to obtain necessary constraints. For each observed bit the conditional proposal-one probability is \((1-\theta(1-\theta))/2\), unchanged by private choices and fresh probe data. At \(1/4\) and maximum surcharge the safe fraction is \(451/512\). Consequently \(X\ge x\) as defined in U1.1 and \(Y\le1/3\). Checking the two free constants and both trigger directions at each quality gives \(4C\ge11X-9Y-2\) and \(3X-Y\le2\). Paid constants cost more. Averaging preserves both bounds and worst price dominates the mean.

The achieving weights for free issue, low-zero and high-zero are \(x-2/3,14/3-6x,5x-3\). They give price \((11x-5)/4\) throughout \(2/3\le x\le7/9\). Ignoring the bit makes issuance independent of the proposal for each fixed tag. Both issuance and worst-surcharge safe fraction \((30-7\theta-\theta^2)/32\) decrease on positives. Lower surcharges improve safety. Issuance stays at least \(2/9\), intake earns \(1/2\), and every issued cut has risk at most \(5/16\). Requiring negative exposure \(1/4\) forces \(5Y-X\ge1\) by affine extrapolation, retaining only the plateau. The separate \(1/4\) guard fee excludes a bad positive with unavoidable issued risk above \(1/2\). The cheaper route read cannot. These are H7 stochastic claims confined to the literal U.G3 menu.

At \(x=2/3\) and \(7/9\) the prices are \(7/12\) and \(8/9\). Substituting into \(u=1/2+451x/1024\) reproduces both utility breakpoints. The upper bound on \(X\) comes from the probe menu, so extra acquisition credit cannot rescue an infeasible floor. Issuance is actual activation. The calculation would change if the prelude revealed the tag separately or if the finalizer could condition its fresh draw on the controller's seed.

## Replay

From T34/break run `python -B search.py` and `python -B frontier.py`. Both outputs matched the saved files, including 531441 table triples, 100 pure U1 plans, 4680 rational rows and 1000 frontier floors. These checks do not certify the continuum or physical refinement.
