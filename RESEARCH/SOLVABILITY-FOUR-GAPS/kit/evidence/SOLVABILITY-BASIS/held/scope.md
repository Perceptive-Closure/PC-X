# Native judgments v1

These questions fix the meaning of success before any proposed axioms. A claim of recovery must say which judgment it covers. The input to each question consists of the ordinary data described below. An optimal price, a solution table or a verdict cannot be included in the input. The independent analysis question is in public.md.

## Logic and proof

Fix a finite first-order signature with equality, a finite theory T, a finite nonempty structure M presented by its tables and a closed sentence p. Fix a sound classical first-order proof calculus with a decidable proof checker, a finite alphabet and an explicit encoding of proofs. Vary T, M, p and the natural number k. Distinguish the following questions even when M models T.

- Does M satisfy p under the usual semantics?
- Is there a finite checked derivation of p from T? Is there one whose encoded length is at most k?
- For a specified uniform enumeration of proof strings, does the search return a checked derivation? Does it return within t computation steps? Does a proposed decision method halt with the correct yes or no answer on every instance in its stated class?

A proof witnesses derivability. For the bounded question one can ask for the least accepted length, using infinity for no proof. The time to find or rule out a proof is a separate measurement. A countermodel to consequence must satisfy T and refute p. Failure of a timed search alone certifies only the search outcome.

## Computable selection

Fix finite alphabets, sets of mathematical inputs X and outputs Y with partial surjective decoding maps from finite strings, and a specified relation R contained in X times Y. The relation describes validity mathematically. A program has only the named input and its fixed instructions, with no membership oracle unless explicitly included in a separate variant. Include the case of natural numbers with canonical binary names and arithmetically specified R.

- For each x in X does some y satisfy R(x,y)?
- Is there one deterministic Turing machine which halts on every valid name of every x and prints a valid name of an allowed y? No behavior is prescribed on invalid names. When a single function on X is required, demand additionally that names of the same x produce the same decoded y.
- Given a bound t on input name length and a step allowance h, does the specified machine meet that allowance on every valid name of length at most t, including output writing? For a global bound require one machine for every input length. Charge conversions between representations explicitly.

A separate program for each input witnesses no uniformity. A finite trace can show a returned answer, with validity checked separately where possible. A general failure of computable selection need not have a finite decidable test.

## Dynamic control

Supply finite sets of states, controls, observations and modes, a nonempty set of initial state and mode pairs, an observation map, a set of permitted controls at each observation, and a nonempty successor set for each state, mode and permitted control. Supply a safe set S, target G, nonnegative integer transition costs, a horizon H and a budget b. The controller sees its observations and past controls, including the initial observation. Costs and the hidden state are not extra signals. A deterministic policy chooses a permitted control from each reachable observable history where a control is required. An empty permission set at such a history causes failure.

- In the fixed case the adversary chooses an allowed initial pair once. The mode persists. In the changing case it may also replace the mode under a given serial mode relation after each transition and before the next observation. In both cases the adversary chooses any allowed successor. The controller acts before that successor is chosen.
- Does one policy keep every run safe through H and pay at most b in total on each run? Does one policy additionally visit G by H on every run, including possible visits at time zero? Continue checking safety and spending through H after a visit.
- With the horizon removed, can one policy keep every run safe forever? Can it also visit G infinitely often on every run? These last two questions have no spending cap unless a prefix bound is explicitly imposed. Distinguish one infinite policy from separately chosen finite policies.

Vary H and the finite descriptions. For finite obligations ask for the least feasible worst-case spending or infinity. If memory is bounded, specify the number of controller states and the update rule separately. An unsafe trace refutes its policy. Refuting all policies needs a further argument.

## Perceptive Closure and interventions

Take a nonempty finite set W of possible completions, a passive observation map o, a fact f on W, and a finite menu of named interventions with specified outcome maps on W, nonnegative integer charges and permission rules on transcripts. In this finite diagnostic case the completion persists and interventions reveal their recorded outcomes. The input also specifies the terminal actions valid in each completion and the actions authorized at each transcript. For interventions that change the system, require the native post-intervention state and fact explicitly and analyze that case separately.

- Passive identification at an observation means f agrees on every pair of completions giving that observation. For a specified lawful intervention sequence, replace the observation by its full transcript. Compare the same initial fact across the surviving completions.
- A transcript certifies a reported fact value when it is lawfully generated, compatible with at least one completion, and every compatible completion has that value. A documentary certificate additionally requires the specified verifier to accept the supplied evidence. Check the verifier's soundness separately.
- A common action at a reachable transcript must be authorized there and valid for every compatible completion. Identification and permission are distinct judgments.
- Is there one deterministic observation-based policy that, for every initial completion, terminates with the required correct report, certificate or valid authorized action within budget b? Specify which terminal obligation is required. The policy may branch only on the passive observation and prior visible interventions and outcomes. Charge every intervention along its branch. Compare the least feasible worst-case total with the cost of a prescribed sequence, using infinity when no such method exists.

Vary the number of completions, interventions and budgets. This diagnostic scope fixes questions for a finite class. A historical claim still requires correspondence to the original hypotheses, intervention semantics, resource bounds and certificates of the specific result.
