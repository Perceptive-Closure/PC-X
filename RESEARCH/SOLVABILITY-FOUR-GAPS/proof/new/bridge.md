# Independent foundation and compiler proofs

Inputs read 2026-12-21T11:01:47.3460832Z, SHA-256. locks/native.md A027B83A3BABFA6F447E7D81D27392CE557A51C94EFB5DC08C6DA506409DA93C.
locks/bridge.md 965BD78A216AC74B263012E9C2F444B57E784F287EED206973564CD05777522D.

## F1a | FA independence and elimination

Take a singleton setting, singleton plans both sides at zero. Empty J satisfies A2 vacuously but loses feasibility at all prices, refuting A1. Full J with bill one satisfies A1 but refutes A2 and loses zero affordability. For dominated exceptions add a second left plan costing two to a correct zero pair. Omit its join, or keep it at three. The scalar upward affordability set is unchanged though full witnesses at budgets need not be. Under both laws substitute J={(u,v):p(u)=q(v)} and c=a+b by equality of domains then pointwise equality. Equality of marginal budget sets cannot force either law, as these examples show.

## F1b | FB independence

On the same ordinary data (one-element index sorts suffice), keep syntax free. For each model define denotations recursively keeping two equations and changing precisely the third. For P interpret every pay as empty, contradicted by pay(0). For S interpret every Some as empty, contradicted by Some over a singleton pay(0). For E interpret every Every as universal, contradicted by Every over a singleton pay(1) at zero. All are typed upward sets, and recursion respects the untouched equations even on terms containing the altered constructor. These are independence models for the three stated interpretation equations, without extra semantic identities.

## F2a | FA to FB

Use Some over settings z, Some over u with p(u)=z, Some over v with q(v)=z and legal J, then pay(c(u,v)). Under both laws remove the guard and substitute the sum. A legal affordable pair supplies all choices, conversely choices recover precisely a legal affordable pair. Failure at a budget means every such choice fails. Empty unions reject. One can just index Some by the explicit J for arbitrary legal joins. A table scan of the product and equality, permission, addition and comparison checks suffice, charging representations of all numeric results. Arbitrary represented sets and real bills need their own access and comparison procedures. An infimum gives no witness at the boundary, e.g. one setting and left prices 1/j for positive j, right zero. For independent additive matching the infimum equals inf_z(inf_{p=z} a + inf_{q=z} b), by lower bounds and separate epsilon approximations at the same setting, empty infima infinity. No decidability follows.

## F2b | FB to FA

For finite explicit terms, a pay leaf has a unique plan billed its amount. Some plans choose a child and its plan. Every plans contain one plan per child, billed their maximum. Empty Some has no plans, empty Every has one empty plan billed zero. Inductively a plan at budget b induces the designated child or every child affordable at b. Conversely witnesses of the union or finite intersection combine into precisely such a plan. Put all plans on the left at one setting and a dummy right plan at zero, legal additive matching. The induction preserves rejection and extracts witnesses. Repeated references in a graph may require occurrence-indexed choices when preserving every strategy. Unfolding and enumerating sum/product plan lists costs at least their written sizes and can be exponential in a tree and worse for a shared graph. Scalar minimum price alone uses bottom-up min/max, empty min infinity and empty max zero, charging each arc and numeric comparison in a DAG. A quadratically or exponentially large printed plan is never free.

## F3a | Separation

Each side can have costs (0,1) and (1,0) on two settings. Both marginal minima are zero, shared minimum sum one, while aligned costs give shared zero. Independent mandatory bills two and three paid sequentially need five, alternative mandatory branches with one capacity need three. Vector Every uses coordinatewise maximum (1,1) on (1,0),(0,1), and Some of these two cannot be represented by its coordinatewise infimum (0,0). Equal scalar totals do not recover feasibility at cap (1,0). Every of h binary Some choices over labeled alternatives has 2^h contingent plans even if all costs vanish. This lower bound applies to listing all, never to the scalar value algorithm.

## R1a | Necessity

Let a rejected (x,b) have a matching accepted pattern on every scope at b. Each local test must accept its pattern because it accepts that full extension. Their conjunction then erroneously accepts x. This proves necessity even for tests with arbitrary dependence on b.

## R1b | Sufficiency, certificates and charges

For each scope pattern store the list of demands of every successful extension in the raw table. Pass at b iff a listed demand is <=b. Accepted x supplies its own extension everywhere. Rejection visibility makes at least one list fail for any rejected pair. Restrictions on retained full x preserve this equivalence by conjunction. An accepting certificate is x and the native checks. A failing local list is certified by a scan of all matching rows. Rejection of an existential query requires ruling out every candidate, not just one.

Write N for product domain size and l for number of scopes. Build lists by lN projected insertions, charging n field accesses per row per scope as a coarse bound, plus k integer copies, their bit sizes and dictionary indexing. Test the criterion by enumerating N(M+1)^k pairs after clipping budgets to M and flooring if necessary. Scanning N rows per scope suffices per pair, with field and vector comparisons. Negative budgets reject globally. All impossible rows yield empty lists. This requires no optimization and counts the full audit input.

## R2a | Failure and repairs

For even parity on n bits at zero demand every proper projection of any odd assignment extends to even parity by changing an omitted bit. No proper-scope conjunction can reject it. Add binary prefix parity fields with initial and final zero and ternary XOR checks, costing n updates and O(n) constant-size local tables. These determine unique extensions. A single full-scope table always suffices at cost of all N rows and their bit encodings, without a uniform size bound as arity grows. Equal-price witnesses remain distinct under full retention. Keeping one minimum loses ties. An unbounded search through rejected words never by itself certifies universal failure. For instance a total verifier can accept length j iff a machine halted by step j, so a uniform terminating decision would decide halting.

## R3a | Finite public policies and native simulation

Enumerate all choices on the h public keys, at most a^h tables. Include unused keys and explicit admissibility checks there as prescribed. For each table simulate all allowed initial worlds, modes and successor scripts through H, applying the same table entry whenever keys coincide. Prefix legality, harm, debits, evidence, transitions, frozen occurrences and final checks are evaluated in native order. A forbidden positive branch deletes the entire action at that occurrence, even if another branch is useful. Export complete per-mode outcomes or failure with the table, including required unused statuses. With at most L initial alternatives and branching s the visits cost at most a^h L sum_{j=0}^H s^j, plus construction and key lookup, checks, bit operations, output and enumeration of any extra intervention tables. No free unfolding.

## R3b | Fidelity and boundaries

Induction on histories gives equality of simulated and native supported prefixes because the same public choice and exactly the same physical support are used. Thus every valid policy yields an accepting row and every accepting row implements such a policy. Exhaustion preserves negative answers. Reapply the argument after each legal intervention, rechecking original support before deletion where required. A hidden bit requiring the action equal it at a shared observation defeats separate hidden choices despite local success for each bit. Retrospectively monitoring a successful branch cannot certify universal safety. Evidence of truth, permission to act and execution or actual progress are distinct checks. A finite-state PC instance without supplied horizon does not follow from finite expansion alone.

## R3c | Proof and streams

Bounded proof checking takes at most sum_{j=0}^h |alphabet|^j verifier calls plus generation and output, honoring the time limit. A successful word and full rejection scan have the required meanings. For arbitrary streams forbid each failed finite tuple by listing binary prefixes through its greatest coordinate, including all fillings of gaps. Conversely each forbidden prefix is a finite failed tuple. Finite path caps can likewise be audited per prefix. Projection onto public coordinates preserves finite satisfiability for internal fields only after their last use. For a fixed public stream, nested finite feasibility of all internal commitments gives a joint witness by compactness. No uniform computable selector follows. Charge each name cell, expansion, search and output. A supplied oracle name and a program generating it have different running costs.
