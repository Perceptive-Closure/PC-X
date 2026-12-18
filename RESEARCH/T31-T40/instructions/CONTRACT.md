## 4. Subagent execution contract

Use actual subagent spawning. The parent owns the common definitions, integration, final judgments and replay. Keep separate records of the agents that generated and reviewed each result.

For **each** i from 31 through 40, instantiate four distinct subagents. Use the numeric ID in each name.

| Agent name pattern | Assignment |
|---|---|
| prove_tNN | Formalize the conjecture, derive its strongest justified version, construct witnesses and write a complete proof attempt. |
| break_tNN | Start with the frozen statement and assumptions alone. Seek an in-scope refutation independently. Lock the first report before seeing the proposed proof. Then attack the proof line by line. |
| prior_tNN | Search for existing results and reductions, including prior PC-X material. Start from the formal problem without the author's novelty pitch. Recheck the final surviving version. |
| check_tNN | Independently reconstruct the hardest argument from the definitions, then audit the proof, counterexamples, repairs, quantifiers and dependency chain. |

For **each** named experiment EXP-X18 through EXP-X28, instantiate two further dedicated subagents.

| Agent name pattern | Assignment |
|---|---|
| run_xNN | Design, preregister, implement and run that experiment, with positive and negative controls. |
| replay_xNN | Independently derive an oracle or comparator from the frozen protocol, attack the design, implement a separate check and rerun. Freeze predictions or reference outputs before comparing with primary outputs. |

Apply this ownership and replay rule to additional named experiments, too. The base design comprises 40 theorem assignments and 22 experiment assignments. Use fresh agent contexts and disjoint work directories. Use only the concurrency the runtime actually supports. Queue work in waves, release completed slots and persist the queue. No recursive spawning by children. Start T31 and T32 proof and attack tracks and the first novelty searches while building the shared map. Next prioritize T33, T34 and T39, then T35–T38. Begin T40’s specification early and close it only after dependency review. Experimental work can proceed as soon as the relevant interface and question are frozen.

Send each agent its ID, permitted paths, pinned sources, versioned question, assumptions, required outputs and dependencies. Each returns an auditable artifact, claims, residual gaps and exact replay steps. Record actual agent IDs, inputs, artifacts and review relationships in AGENTS-LEDGER.md. Separate contexts provide procedural separation. Human peer review remains a separate step. If tools cannot isolate workers, do not claim blinding. If subagents are unavailable or quota-limited, finish all possible work in clearly marked sequential passes, preserve incomplete independent assignments for resumption and never simulate agent receipts or mark a self-check independent.

Use the platform's actual agent tools, including spawn_agent when exposed. The role names above identify work assignments. Do not assume the platform supports 62 simultaneous workers, a specific model name, or unlimited calls. No child may approve a result it helped construct. Give blind workers only the frozen definitions, their assignment and authorized source paths until the first pass is saved.

Persist a task queue in QUEUE.json with job ID, claim version, owner, dependencies, status, input hash, result path, reviewer, unresolved objections and next action. On resume, reconcile the ledger, hashes and outputs before continuing. Invalidate reviews tied to a changed statement. Reuse completed results whose dependencies still match.

Update WorkPlan.md and append to Path.md at each significant milestone. Record hypotheses, decisions, failed attempts, counterexamples, corrections, commands, revisions, dependencies and remaining work. A child’s confidence, majority vote, or agreement among models is never a correctness certificate.
