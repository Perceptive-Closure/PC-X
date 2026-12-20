"""Reading order and auditable joins for the Foundations of Solvability volume."""

import csv
import re

PARTS = {
    "I": "Findings",
    "II": "Proofs",
    "III": "Review",
    "IV": "Verification",
    "V": "Source records",
}


def literal(s):
    return re.sub(r"([\\*$`_{}~\[\]<>^|])", r"\\\1", " ".join(s.split()))


def catalogue(chapter, rows, txt, data):
    def start(n, part, title, desc, items=()):
        c = chapter(f"{n:02}", part, title, title, desc)
        for row in items:
            c.add(*row)
        return c

    start(
        1,
        "I",
        "What the results establish",
        "A solution for each case can coexist with the failure of every single method that must work across cases.",
        [
            (
                "Findings and limits",
                "FINAL-REPORT.md",
                "This edition preserves the original chronology. Statements about publication or local storage describe the investigation before release. Chapter 2 records the final decisions. The scope corrections in Chapter 4 govern earlier statements throughout.",
            ),
            ("Consequences for applications", "SIGNIFICANCE.md"),
            ("Prior work and the limits of priority", "PRIOR-WORK.md"),
        ],
    )
    c = start(
        2,
        "I",
        "Decisions and counterexamples",
        "Each decision links to its proof, challenge, verification and priority review. The counterexamples identify which hypothesis prevents each failure.",
    )
    decisions = list(
        csv.DictReader(txt(data / "results/decisions.psv").splitlines(), delimiter="|")
    )
    assert len(decisions) == 32 and {x["decision"] for x in decisions} == {"accept"}
    parts = []
    for row in decisions:
        links = "   ·   ".join(
            "[" + field.capitalize() + "](../" + row[field] + ")"
            for field in ("proof", "attack", "verification", "priority")
        )
        parts.append(
            "### "
            + row["ID"]
            + "  /  "
            + row["domain"]
            + "\n\n"
            + row["scope or reason"]
            + "\n\n"
            + links
        )
    c.add(
        "32 accepted decisions",
        "results/decisions.psv",
        "Acceptance concerns the mathematical statement within its scope. Several results adapt established arguments. The count includes variants and does not measure novelty.",
        "\n\n".join(parts),
    )
    failures = rows("results/failures.csv")
    assert len(failures) == 24
    parts = []
    for x in failures:
        parts.append(
            "**"
            + x["id"]
            + "   /   "
            + literal(x["target"])
            + "**  \n"
            + "Witness — "
            + literal(x["adverse witness"])
            + ".  \n"
            + "Consequence — "
            + literal(x["disposition"])
            + ".  [Record]("
            + x["source"]
            + ")"
        )
    c.add(
        "24 failed proposals and boundaries",
        "results/failures.csv",
        content="\n\n".join(parts),
    )
    start(
        3,
        "II",
        "The language of shared decisions",
        "The interface records which decisions are shared, what a participant may do and how a joint installation is charged.",
        [
            ("Native questions", "basis/native-v1.md"),
            ("Language and semantics", "basis/language-v1.md"),
            ("Independence and necessity", "basis/matrix.md"),
            ("Statements fixed before disclosure", "results/statements-v1.md"),
            ("Additional consequences under review", "results/extra-v1.md"),
        ],
    )
    start(
        4,
        "II",
        "Prices under composition",
        "A distance penalty describes exactly what bounded changes to an external price can reveal. A second customer may expose more information than the first.",
        [
            (
                "C0–C4  /  The main theorem and proof",
                "MAIN-THEOREM.md",
                "For C3 and C3q the two endpoints of the dial and every band endpoint are integers. In the original C3 proof take the nearest projection for an exact invoice.",
            ),
            (
                "C1w, C2f, AE2 and Bstop  /  Extensions and failures",
                "results/extensions.md",
            ),
            ("Reading conventions and the C5p algorithm", "results/clarifications.md"),
        ],
    )
    start(
        5,
        "II",
        "The sealed calibration problem",
        "The prediction and first proof precede disclosure. The last section records the actual challenge and its test cases.",
        [
            ("Native judgments", "held/scope.md"),
            ("Public specification", "held/public.md"),
            ("C3 and C3q  /  Prediction", "results/prediction-v1.md"),
            ("Endpoint theorem and gap certificate", "results/C3-first.md"),
            ("The sealed challenge as opened", "held/sealed.md"),
        ],
    )
    start(
        6,
        "II",
        "A fixed customer tariff",
        "Known prices can make the loss from using a compressed record larger than the uncertainty left by that same record.",
        [
            (
                "C5  /  Scope and quantifiers",
                "results/bands-v2.md",
                "This extension followed the opening of the sealed challenge. It has a separate finite protocol and independent checks.",
            ),
            ("Exact loss, ambiguity and minimax error", "results/bands-v2-proof.md"),
            ("C5p  /  Cost of an implementation", "results/v2-cost.md"),
        ],
    )
    start(
        7,
        "II",
        "Finite evidence and effective choice",
        "Closed feasible sets can turn finite consistency into existence. A procedure producing the required choice needs additional information.",
        [
            ("A1a–c, AU and AE  /  Proofs and boundaries", "results/A.md"),
            (
                "D1–D4  /  Truth, construction, identification and control",
                "results/domains.md",
            ),
        ],
    )
    start(
        8,
        "II",
        "The cost of a common answer",
        "An inverse theorem asks which entire price tables can be realized when the solver must use a single rule across a promise.",
        [
            ("B1N and B1S  /  Characterization and consequences", "results/B.md"),
            ("An alternative language using budget sets", "basis/rival/rival.md"),
        ],
    )
    start(
        9,
        "III",
        "Independent derivations",
        "The reviews preserve the sequence of tests, including provisional objections. The final dispositions in Chapter 2 take precedence.",
        [
            ("First derivation of the shared prices", "agents/derive/first.md"),
            ("First independent test of the fixed tariff", "agents/confirm/first.md"),
            ("Review of the shared-setting proofs", "agents/confirm/review.md"),
            ("First tuple construction", "agents/tuple/first.md"),
            ("Common answers and the converse argument", "agents/tuple/report.md"),
        ],
    )
    start(
        10,
        "III",
        "Adversarial tests",
        "The challenges seek cheaper strategies, missing assumptions and pairs of models that the proposed observations cannot distinguish.",
        [
            ("Attacks on the shared-setting statements", "agents/hostile/first.md"),
            ("Negative tests of the first statement set", "agents/negative/first.md"),
            (
                "Obstructions to effective choice and transfer",
                "agents/obstruct/first.md",
            ),
        ],
    )
    start(
        11,
        "III",
        "Proof audits",
        "An initial assessment before seeing the proofs is followed by direct comparison with the arguments and an independent examination of costs.",
        [
            ("Blind assessment", "agents/external/first.md"),
            ("Review after disclosure of the proofs", "agents/external/review.md"),
            ("Reverse costs, finite evidence and C5p", "agents/verify_ab/review.md"),
        ],
    )
    start(
        12,
        "III",
        "Priority and antecedents",
        "These reviews separate established ingredients, specializations and remaining candidates for a distinct contribution.",
        [
            ("First comparisons with prior work", "agents/priority/prior.md"),
            ("Independent challenge to priority", "agents/prev/prior.md"),
            ("Fixed tariffs after the sealed test", "agents/prior_v2/prior.md"),
        ],
    )
    start(
        13,
        "IV",
        "Protocols and finite checks",
        "The first round tests the original statements and sealed cases. The second compares two independent procedures for fixed tariffs.",
        [
            ("Protocol for the original statements", "verification/protocol-v1.md"),
            ("Direct proof for the dial", "verification/direct/native.md"),
            ("Independent results and resource use", "verification/direct/record.md"),
            ("Second protocol for C5", "verification/protocol-v2.md"),
            ("Enumeration of native band costs", "verification/grid/report.md"),
            ("Independent anchor calculation", "verification/anchor/report.md"),
        ],
    )

    def code(p):
        return "\n~~~\n" + txt(data / p).strip() + "\n~~~\n"

    c = start(
        14,
        "IV",
        "Lean verification",
        "These declarations check selected logical implications, arithmetic steps and countermodels. The full mathematical arguments appear in Part II.",
    )
    for name, title in [
        ("Core", "Installation, composition and countermodels"),
        ("Extensions", "Obstructions and sharp bounds"),
    ]:
        path = "verification/" + name + ".lean"
        c.add(title, path, content=code(path))
    c = start(
        15,
        "IV",
        "Reproduction and execution logs",
        "The replay checks the stated finite comparisons, earlier commands, formal declarations and archive integrity. The attached ZIP contains the raw data and programs.",
        [
            ("Replay procedure and scope", "verification/README.md"),
            ("Historical replication protocol", "verification/HISTORY.md"),
        ],
    )
    for title, p in [
        ("Historical suite", "history.log"),
        ("Clean run", "clean.log"),
        ("Complete run before packaging", "complete.log"),
    ]:
        path = "verification/" + p
        c.add(title, path, content=code(path))
    from pathlib import Path

    old = txt(data / "verification/complete.log").splitlines()
    replay = txt(Path(__file__).with_name("release-replay.log")).splitlines()
    assert old[-2] == "No closing manifest yet"
    assert old[:-2] == replay[:-4] and old[-1] == replay[-1] == "PASS replay full"
    assert (
        replay[-4] == "PASS manifest 124"
        and replay[-2] == "Checked 124 manifest entries"
    )
    c.add(
        "Final replay of the packaged campaign",
        "verification/replay.py",
        content="The complete replay on the publication branch reproduced every line of the preceding run through the archived suite. With the manifest and archive in place, the packaging checks gave the following final lines. The volume source includes the complete release log.\n\n~~~\n"
        + "\n".join(replay[-4:])
        + "\n~~~",
    )
    start(
        16,
        "V",
        "Reconstructing earlier results",
        "Three source families supply 215 records. The earlier studies and mathematical statements provide context for the new claims.",
        [
            ("Scope and unresolved source gaps", "sources/README.md"),
            ("Original PC reconstruction", "sources/pc/pc.md"),
            ("P1  /  Control and certificates", "sources/p1/review.md"),
            ("P2  /  Positive support", "sources/p2/review.md"),
            ("T3(ii)  /  Policy transport", "sources/t3/review.md"),
            ("Crosswalk of the earlier manuscript", "sources/atlas/README.md"),
            ("Adversarial tests of inherited claims", "sources/stress/README.md"),
            ("Comparison with earlier work", "sources/priorpc/README.md"),
        ],
    )
    c = start(
        17,
        "V",
        "The 215 inherited records",
        "Each entry pairs the inherited statement and argument with an adverse test and its closest recorded comparison. Source locators and dependency tables travel with the PDF.",
    )
    stress, prior = (
        rows("sources/stress/audit.csv"),
        rows("sources/priorpc/comparisons.csv"),
    )
    assert len(stress) == len(prior) == 215
    i = 0
    for path, count, name, fields in [
        (
            "sources/pc/inventory.csv",
            62,
            "Original PC records",
            [
                ("Scope", "quantified_content"),
                ("Premises", "premises"),
                ("Argument", "proof_step"),
                ("Limit", "adversarial_test"),
            ],
        ),
        (
            "sources/atlas/recovery.csv",
            121,
            "The manuscript and its variants",
            [
                ("Scope", "normalized_scope"),
                ("Conclusion", "conclusion"),
                ("Argument", "argument_and_dependencies"),
                ("Limit", "adverse_test"),
            ],
        ),
        (
            "sources/later.csv",
            32,
            "T31–T40 decisions",
            [
                ("Scope", "quantified_scope"),
                ("Status", "mathematical"),
                ("Argument", "step"),
                ("Limit", "countercheck_or_limit"),
            ],
        ),
    ]:
        units = rows(path)
        assert len(units) == count
        entries = []
        for u in units:
            a, b = stress[i], prior[i]
            key = u.get("id") or u.get("claim") or u["number"] + "/" + u["variant"]
            assert a["id"] == key and key.replace(" ", "_") == b["key"], (
                i,
                key,
                a["id"],
                b["key"],
            )
            i += 1
            head = "### " + str(i).zfill(3) + "   /   " + literal(key)
            content = [
                "**" + label + ".** " + literal(u[field]) for label, field in fields
            ]
            content += [
                "**Challenge.** " + literal(a["challenge"] + " " + a["scope_outcome"]),
                "**Comparison.** "
                + literal(
                    b["inherited_comparator"] + " — " + b["comparison_and_limit"]
                ),
            ]
            entries.append(head + "\n\n" + "  \n".join(content))
        c.add(name, path, content="\n\n".join(entries))
    assert i == 215
    c = start(
        18,
        "V",
        "Evidence from X01 to X28",
        "Each study has a distinct population and verification scope. The historical checks in Chapter 15 specify what was run again.",
    )
    studies = rows("sources/studies.csv")
    assert len(studies) == 28
    c.add(
        "Study observations and replay scope",
        "sources/studies.csv",
        content="\n\n".join(
            "### EXP-"
            + x["study"]
            + "   /   "
            + literal(x["topic"])
            + "\n\n"
            + literal(x["observed_evidence_only"])
            + "\n\n**Recheck.** "
            + literal(x["rechecked"])
            for x in studies
        ),
    )
    start(
        19,
        "V",
        "Original mathematical proposals",
        "The initial proposals explain where the questions came from. Read them alongside the final decisions, which narrow some claims and reject others.",
        [
            ("The starting research kit", "kit/README.md"),
            ("A basis for constrained solvability", "kit/PC-X-Solvability-Basis.md"),
            ("The common-answer proposal", "kit/PC-X-Common-Answer.md"),
        ],
    )
    c = start(
        20,
        "V",
        "Research chronology",
        "The original planning and assignment records date the stages of the investigation. The research brief and all machine-readable materials are included in the attached archive.",
        [
            ("Original plan", "WorkPlan.md"),
            ("Chronology and corrections", "Path.md"),
            ("Assignment procedure", "DISPATCH.md"),
        ],
    )
    jobs = rows("JOBS.csv")
    assert len(jobs) == 24
    c.add(
        "The 24 assignments",
        "JOBS.csv",
        content="\n\n".join(
            "**"
            + literal(x["assignment"])
            + "   /   "
            + literal(x["version"])
            + "**   ·   "
            + literal(x["state"])
            + "  \n"
            + literal(x["question and role"])
            for x in jobs
        ),
    )
