# T35 · v0 · under G0

Hard guarantees survive arbitrary internal replacements within the same full interface. Test the stronger claim that fresh correctness of each of two releases implies preservation at any in-flight upgrade, including rollback.

The assertion above fixes a testable reading of the question. The following original scope governs additional attacks and stronger variants.

### T35 — Preservation under replacement and self-modification

Separate arbitrary changes to the model behind an invariant interface from changes to the interface, trusted verifier, supervisor, memories, tool grants, costs, decoder, sensors or actuator. The first may already follow from T31. For the second, seek a compositional transfer theorem using T03, M01.2, T18, T26.C and U.G2. Specify the relation between old and new information sets, progress measures, pending effects, authority, goals and remaining budget. Treat in-flight upgrades and rollback explicitly.

**Attack.** Construct two versions that are safe when started fresh but fail when composed through retained state. Try stale certificates, a hidden change in event meaning, a reset of cost accounting, unbounded chains of individually small errors and upgrades that repeatedly postpone completion. Identify exactly which facts need revalidation.
