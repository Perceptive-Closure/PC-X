"""Generate the PC-X research volume from the committed, hash-locked campaign."""

import csv
import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf as pdf
import pypandoc
import typst

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "RESEARCH/T31-T40"
WORK = ROOT / "tmp/pdfs"
OUT = ROOT / "RESEARCH/output/pdf/PC-X-T31-T40.pdf"
SRC = "4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572"
GIT = "https://github.com/Perceptive-Closure/PC-X"
PREFIX = "RESEARCH/T31-T40/"
ANNEX = "PC-X-T31-T40-evidence.zip"
FRONT = 5
STAMP = 1797724800
WORK.mkdir(exist_ok=True, parents=True)
OUT.parent.mkdir(exist_ok=True, parents=True)


def txt(path):
    return path.read_text(encoding="utf-8-sig")


def rows(path):
    with (DATA / path).open(encoding="utf-8-sig", newline="") as h:
        return list(csv.DictReader(h))


def digest(b):
    return hashlib.sha256(b).hexdigest()


def store(path, value):
    path.write_bytes(value.encode("utf-8"))


def jsonfile(path, value):
    store(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def manifest():
    records = {
        p: sha
        for sha, p in [line.split("  ", 1) for line in txt(DATA / "ARTIFACTS.sha256").splitlines()]
    }
    original = subprocess.check_output(
        ["git", "show", SRC + ":" + PREFIX + "ARTIFACTS.sha256"], cwd=ROOT
    )
    records["ARTIFACTS.sha256"] = digest(original)
    baseline = subprocess.check_output(
        ["git", "rev-parse", SRC + ":" + PREFIX.rstrip("/")], cwd=ROOT
    )
    current = subprocess.check_output(["git", "rev-parse", "HEAD:" + PREFIX.rstrip("/")], cwd=ROOT)
    if current != baseline or len(records) != 521:
        raise ValueError("Expected the published campaign tree")
    for path, want in records.items():
        if digest((DATA / path).read_bytes()) != want:
            raise ValueError("Source hash mismatch in " + path)
    return records


def archive(records):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in sorted(records):
            info = zipfile.ZipInfo(PREFIX + path, date_time=(2026, 12, 19, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            z.writestr(info, (DATA / path).read_bytes(), compresslevel=9)
    return buf.getvalue()


@dataclass
class Entry:
    title: str
    path: str
    note: str = ""
    content: str = ""
    key: str = ""
    ast: list = field(default_factory=list)


@dataclass
class Chapter:
    key: str
    part: str
    name: str
    title: str
    desc: str
    items: list = field(default_factory=list)

    def add(self, title, path, note="", content=""):
        key = "d" + str(len(entries) + 1)
        entry = Entry(title, path, note, content, key)
        self.items.append(entry)
        entries.append(entry)


chapters = []
entries = []
THEMES = [
    (
        "Action menus",
        "Which actions can a supervisor safely allow?",
        "Test every physical outcome, including actions an untrusted proposal can trigger before approval.",
    ),
    (
        "Uniform control",
        "One policy across hidden installations",
        "Distinguish a policy for each possible world from a single policy that works without knowing the world.",
    ),
    (
        "Minimal assumptions",
        "What information is actually necessary?",
        "Compare the price of a realized certificate, a fixed set of tests and a decision tree that can adapt.",
    ),
    (
        "Refusal and utility",
        "The cost of useful work under refusal",
        "Measure guaranteed work and cooperative gains on the same controller. Keep setup costs separate from the cost per attempt.",
    ),
    (
        "Replacement",
        "What survives an upgrade or rollback?",
        "Track pending work, hidden state, safety obligations and remaining budget through a change of version.",
    ),
    (
        "Persistent service",
        "When must useful work continue?",
        "Separate the ability to finish any finite quota from a guarantee that progress can be sustained indefinitely.",
    ),
    (
        "Value uncertainty",
        "One action for several acceptable outcomes",
        "Compare the information needed for an acceptable decision with the information needed for identification.",
    ),
    (
        "Third-party harm",
        "When can a compliant action harm someone?",
        "Test operational records against physical exposure, including the people the record does not describe.",
    ),
    (
        "Trusted infrastructure",
        "How much trusted infrastructure is enough?",
        "Price a passive sensor design. Then allow common failures and changes to the time at which information becomes available.",
    ),
    (
        "Integrated control",
        "One policy for rights, evidence and delivery",
        "Combine the duties in one game. Determine when the controller can plan its purchases before seeing the measurement values.",
    ),
]
EXPS = [
    ("Policy enumeration", "Exhaustive tests of allowable actions"),
    ("Adverse certificates", "Checking wins and impossibility witnesses"),
    ("Assumption catalogs", "Minimal packages and the cost of evidence"),
    ("Capability frontier", "Guaranteed work and conditional gains"),
    ("Version changes", "Replacement, migration and rollback"),
    ("Long-run progress", "Queues, quotas and recurring service"),
    ("Preference tests", "Acceptance, identification and regret"),
    ("Nonuser outcomes", "Compliance and physical exposure"),
    ("Sensor design", "Sensor purchases under correlated failures"),
    ("Joint control", "Joint service and the timing of information"),
    ("Prospective service", "A prospective release-staging test"),
]


def chapter(key, part, name, title, desc):
    c = Chapter(key, part, name, title, desc)
    chapters.append(c)
    return c


def contents():
    c = chapter(
        "01",
        "I",
        "Findings",
        "What the evidence supports",
        "The ten questions concern the behavior of a supervised system. The claims below distinguish mathematical feasibility, evidence, novelty and deployment.",
    )
    c.add("Final adjudication", "FINAL-REPORT.md")
    c.add("Mathematical synthesis", "SYNTHESIS.md")
    c.add("Counterexamples and failed extensions", "COUNTEREXAMPLES.md")
    c.add("Open questions and publication assessment", "NEXT-STEPS.md")
    c = chapter(
        "02",
        "I",
        "Foundations",
        "Model, scope and dependencies",
        "G0 fixes who acts, what they can see and what counts as useful work. H1 to H8 specify which assumptions each argument may use.",
    )
    for title, path in [
        ("Common semantics", "DEFINITIONS"),
        ("Premise register", "ASSUMPTIONS"),
        ("Source and dependency audit", "DEPENDENCIES"),
        ("Four regression problems", "REGRESSIONS"),
        ("Combined priority assessment", "PRIOR-WORK"),
    ]:
        c.add(title, path + ".md")
    for i, (short, title, lead) in enumerate(THEMES, 31):
        key = f"T{i}"
        c = chapter(key, "II", short, title, lead)
        d = "theorems/" + key + "/"
        c.add("Adjudicated result", d + "DISPOSITION.md")
        c.add(
            "Original conjecture and requested tests",
            d + "STATEMENT.md",
            "The initial conjecture is preserved as proposed. Its final status is given in the preceding decision.",
        )
        for v in ("1.1", "1.2"):
            path = d + "SCOPE-v" + v + ".md"
            if (DATA / path).exists():
                c.add(
                    "Governing amendment " + v,
                    path,
                    "Read this amendment together with the original derivation that follows.",
                )
        note = {
            35: "The E2 and N1 qualifications in amendment 1.1 apply throughout.",
            36: "Amendment 1.1 governs P3 and P5. The sharper reset theorem follows the original argument.",
            38: "For the two-point risk set in step 8, the applicable result is T25.J with fixed modes and no random mixing. T25.a alone permits intermediate rates.",
            39: "Use the preceding qualification on free readings, forced tags and completeness of the conflict test.",
            40: "The corrections to G3 and H4 on the preceding pages govern this derivation. The two relaxed route-only contracts admit zero paid reads after buying the upgrade, which costs at least six in total.",
        }.get(i, "")
        c.add("Derivation and proof", d + "prove/PROOF.md", note)
        for stem, label in [
            ("UTILITY", "U1.1   /   One-bit utility and price"),
            ("RESET", "R   /   The sharp reset threshold"),
            ("RECEIPT", "R1   /   Information around a receipt"),
            ("ANCHOR", "R2   /   Consistent reference answers"),
            ("ROUND", "R4   /   The price of batching"),
        ]:
            if (DATA / (d + stem + "-QUESTION.md")).exists():
                c.add(label + "   /   Problem", d + stem + "-QUESTION.md")
                c.add(
                    label + "   /   Proof",
                    d + stem + "-PROOF.md",
                    "For achievability, keep the pre-intake answers. Multiply the full stored record by the certified coefficient matrix, as required by amendment 1.1."
                    if stem == "RECEIPT"
                    else "",
                )
        if i == 40:
            c.add("R4.6   /   Calendar capacities and tariffs", d + "ROUND-CAPS.md")
            c.add(
                "R4.4   /   Finite arithmetic behind the bound",
                "verification/Rounds.md",
                "The worst charge is at least the expected lower bound. Equality can hold on every input.",
            )
    for i, (short, title) in enumerate(EXPS, 18):
        key = f"X{i}"
        desc = (
            f"Companion to T{i + 13}. The expected outcomes were exposed. The independent comparison tests exact results in a bounded fixture."
            if i != 28
            else "The two forecast programs were locked before the enrolled draw. All matched outcomes, including failures of the deliberately weakened installation, are scored."
        )
        c = chapter(key, "III", short, title, desc)
        d = f"experiments/EXP-{key}/"

        def add(title, rel, note="", d=d, c=c):
            if (DATA / (d + rel)).exists():
                c.add(title, d + rel, note)

        add("Results and replay", "REPRODUCE.md")
        add("Interpretation and limits", "LIMITATIONS.md")
        for fn, t in [
            ("CARRIED", "Correction to the carried proposal"),
            ("BOUNDARIES", "What the finite tests establish"),
            ("CORRECTIONS", "Corrections to the comparison and report"),
            ("primary/OUTCOME", "Scored outcomes after opening"),
        ]:
            add(t, fn + ".md")
        add("Experimental question", "QUESTION.md")
        add("Registered protocol", "primary/PROTOCOL.md")
        add("Custody and opening rules", "CUSTODY.md")
        add("Native trace contract", "primary/TRACE-CONTRACT.md")
        add("Separate development control", "EXTRA-CONTROL.md")
        add(
            "Primary report",
            "primary/REPORT.md",
            "In A-common-seq the robust game spends one credit on two paths and two on six. The integrated and history solvers both spend two on all eight. The reported worst prices stand."
            if i == 27
            else "",
        )
        add("Independent reproduction", "independent/REPORT.md")
        for path in sorted((DATA / d).rglob("*.md")):
            p = path.relative_to(DATA).as_posix()
            if p not in {x.path for x in c.items}:
                c.add(
                    ("Primary" if "/primary/" in p else "Independent")
                    + "   /   "
                    + path.stem.replace("-", " ").lower(),
                    p,
                )
    for n, (short, _, _) in enumerate(THEMES, 31):
        d = f"theorems/T{n}/"
        c = chapter(
            "A" + str(n),
            "IV",
            short,
            f"T{n}   /   {short}",
            "The attack, reconstruction and priority assessment describe different tests. Earlier impressions are retained below the completed reviews.",
        )
        for title, p in [
            ("Adversarial audit", "break/ATTACK.md"),
            ("Reset theorem audit", "break/RESET-ATTACK.md"),
            ("Independent proof review", "check/INDEPENDENT-CHECK.md"),
            ("Prior work and reductions", "prior/NOVELTY.md"),
            ("Additional search record", "prior/SEARCH.md"),
            ("Additional sources", "prior/SOURCES.md"),
            ("First attack", "break/FIRST.md"),
            ("First attack on the reset threshold", "break/RESET-FIRST.md"),
            ("First reconstruction", "check/FIRST.md"),
            ("Initial literature search", "prior/FIRST.md"),
            ("First utility derivation", "UTILITY-PROOF-first.md"),
        ]:
            if (DATA / (d + p)).is_file():
                c.add(
                    title,
                    d + p,
                    "Historical version only. The revised proof U1.1 in T34 supersedes this text."
                    if p == "UTILITY-PROOF-first.md"
                    else "",
                )
    c = chapter(
        "V1",
        "V",
        "Verification",
        "What was checked and how to replay it",
        "Reproduction requires the pinned Git objects. The PDF attachment contains every campaign file, including the source code and retained execution logs.",
    )
    c.add("Verification guide", "verification/README.md")
    c.add("Additional cases examined", "verification/parent-casebook.md")
    for f in [
        "closed-suite",
        "X28-native-rerun",
        "X17-primary-native",
        "X17-independent-native",
        "X16",
        "X14",
        "X17",
    ]:
        path = "verification/logs/" + f + ".log"
        body = txt(DATA / path)
        body = re.sub(r"C:\\Users\\[^\\]+\\AppData\\Local\\Temp\\", r"<temp>\\", body)
        c.add(
            f.replace("-", " ").capitalize() + "   /   Log",
            path,
            content="~~~text\n" + body.rstrip() + "\n~~~",
        )
    c = chapter(
        "V2",
        "V",
        "Claims",
        "The 32 claim records",
        "Each decision states the mathematical scope separately from verification, novelty, evidence and the remaining physical premises.",
    )
    for r in rows("CLAIMS.csv"):
        s = "\n\n".join(
            "**" + k + "**  " + r[v]
            for k, v in [
                ("Scope", "quantified_scope"),
                ("Decision", "mathematical"),
                ("Verification", "verification"),
                ("Prior work", "novelty"),
                ("Evidence", "evidence"),
                ("Deployment", "deployment"),
                ("Inputs", "dependencies"),
                ("Boundary", "countercheck_or_limit"),
            ]
        )
        c.add(r["claim"], "CLAIMS.csv", content=s)
    c = chapter(
        "V3",
        "V",
        "Earlier results",
        "How the 87 earlier entries were used",
        "Each record identifies its role in the new work. The complete quantified text, aliases, clause mapping and manuscript line references are in the attached CSV files.",
    )
    for letter in "ABCDEFG":
        s = []
        for r in rows("PCX-COVERAGE.csv"):
            if not r["number"].startswith(letter + "."):
                continue
            mapping = []
            for tag, word in [
                ("D", "direct"),
                ("A", "analogy"),
                ("B", "boundary"),
                ("I", "incompatible"),
            ]:
                nums = [str(i) for i in range(31, 41) if r[f"T{i}"] == tag]
                if nums:
                    mapping.append(word + " " + ", ".join("T" + k for k in nums))
            s += [
                "## " + r["number"] + "   /   " + r["title"],
                r["active_hypothesis"] + "  " + r["conclusion"],
                "**Page " + r["page"] + "**   " + ("  ·  ".join(mapping) or "No direct reliance"),
            ]
        c.add("Appendix " + letter, "PCX-COVERAGE.csv", content="\n\n".join(s))
    c = chapter(
        "V4",
        "V",
        "Earlier experiments",
        "Evidence from X01 to X17",
        "The earlier studies retain their original populations and denominators. Reused samples do not constitute new independent observations.",
    )
    for r in rows("EXPERIMENTAL-COVERAGE.csv"):
        c.add(
            r["study"] + "   /   " + r["topic"],
            "EXPERIMENTAL-COVERAGE.csv",
            content=r["observed_evidence_only"]
            + "\n\n**Relevant to**  "
            + r["relevant_to"]
            + "   ·   [Source tree]("
            + GIT
            + "/tree/"
            + r["commit"]
            + "/"
            + r["path"]
            + ")",
        )
    c = chapter(
        "V5",
        "V",
        "Provenance",
        "Research chronology and archive",
        "These dated entries are historical working records. The final rulings are in Part II. The archive preserves the queue, job definitions, inputs and every review receipt.",
    )
    c.add("Research decisions", "Path.md")
    c.add("Execution record", "WorkPlan.md")
    c.add(
        "Campaign index",
        "README.md",
        "This original index records the local campaign before release. The separate public branch now hosts the same frozen research tree.",
    )
    seen = {e.path for e in entries}
    missing = [
        p
        for p in DATA.rglob("*.md")
        if "instructions" not in p.parts
        and p.name != "AGENTS-LEDGER.md"
        and p.relative_to(DATA).as_posix() not in seen
    ]
    assert not missing, missing


def pandoc(raw, sourcefmt, target):
    run = subprocess.run(
        [pypandoc.get_pandoc_path(), "-f", sourcefmt, "-t", target, "--wrap=none"],
        input=raw.encode(),
        capture_output=True,
        check=False,
    )
    if run.stderr:
        print("Pandoc:", run.stderr.decode(errors="replace")[:1400])
    if run.returncode:
        raise ValueError(run.returncode)
    return run.stdout.decode().replace("\r", "")


def nodes(t):
    if isinstance(t, list):
        for v in t:
            yield from nodes(v)
    elif isinstance(t, dict):
        if "t" in t:
            yield t
        yield from nodes(t.get("c", []))


def parse():
    parts = []
    for i, e in enumerate(entries):
        s = (e.content or txt(DATA / e.path)).strip()
        # Apply the accepted errata in print. The linked and attached originals keep their bytes.
        fixes = {
            "theorems/T40/RECEIPT-PROOF.md": [
                (
                    "Use only the receipt, revealed e and the lawful post-rows to compute and submit the vector.",
                    "Use the stored pre-answers together with the receipt, revealed revision $e$ and lawful post-answers to compute and submit the vector.",
                )
            ],
            "theorems/T40/prove/PROOF.md": [
                (
                    "Each has one remaining unknown mandatory bit, so zero reads fail by the opposite bit with silence.",
                    "A price below five excludes the upgrade because setup alone would cost at least six. On the basic design each relaxation leaves one unknown mandatory bit. Under silence the opposite bit defeats zero reads.",
                ),
                (
                    "Without the joint availability or slot hypothesis there need be no finite ratio even when both optima are finite.",
                    "The following example changes availability, tariffs and answer size together. The ratio can be unbounded even when both optima are finite. Amendment 1.1 separately isolates availability.",
                ),
            ],
            "verification/Rounds.md": [
                (
                    "A larger worst charge is unavoidable as well.",
                    "The worst charge is at least the same bound.",
                )
            ],
            "theorems/T38/prove/PROOF.md": [
                (
                    "No intermediate rate follows.",
                    "No intermediate rate follows for the two fixed modes of T25.J without mode randomization.",
                )
            ],
            "experiments/EXP-X27/primary/REPORT.md": [
                (
                    "In A-common-seq the integrated optimum uses one or two credits, while both comparison winners always pay two.",
                    "In A-common-seq the robust game policy uses one or two credits. The integrated and history policies both pay two on every path.",
                )
            ],
        }
        for old, new in fixes.get(e.path, []):
            assert s.count(old) == 1
            s = s.replace(old, new)
        s = re.sub(r"(?m)^# [^\n]+\s*", "", s, count=1) if s.startswith("# ") else s
        s = s.replace("\u2011", "-").replace("\u00ad", "").replace("\u200b", "")
        s = re.sub(r"\\tag\{([^}]+)\}", r"\\qquad( \1 )", s)
        s = re.sub(
            r"\\\[(.*?)\\\]", lambda m: "\n\n$$\n" + m[1].strip() + "\n$$\n\n", s, flags=re.DOTALL
        )
        s = re.sub(r"\{\\rm ([^{}]+)\}", lambda m: r"\mathrm{" + m[1] + "}", s)
        if e.path.endswith("/QUESTION.md"):
            s = re.sub(r"(?m)^\|\s*(.*?)\s*\|\s*(.*?)\s*\|[ \t]*$", lambda m: m[2], s)
        parts.append("# RELEASEPART" + str(i) + "\n\n" + s)
    fmt = "markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables-raw_tex-raw_html-smart-implicit_header_references-implicit_figures-auto_identifiers+intraword_underscores"
    doc = json.loads(pandoc("\n\n".join(parts), fmt, "json"))
    ix = -1
    for node in doc["blocks"]:
        if (
            node["t"] == "Header"
            and node["c"][2]
            and node["c"][2][0].get("c", "").__class__ is str
            and node["c"][2][0]["c"].startswith("RELEASEPART")
        ):
            ix += 1
            assert node["c"][2][0]["c"] == "RELEASEPART" + str(ix)
        else:
            entries[ix].ast.append(node)
    assert ix + 1 == len(entries)
    allnodes = [n for e in entries for n in nodes(e.ast)]
    print(
        "Inputs",
        len(entries),
        "chapters",
        len(chapters),
        "AST",
        Counter(n["t"] for n in allnodes),
        flush=True,
    )
    mathnodes = [n for n in allnodes if n["t"] == "Math"]
    doc["blocks"] = []
    for n in mathnodes:
        doc["blocks"].extend(
            [{"t": "Para", "c": [{"t": "Str", "c": "FORMULASEPARATOR"}]}, {"t": "Para", "c": [n]}]
        )
    out = pandoc(json.dumps(doc, ensure_ascii=False), "json", "typst").split("FORMULASEPARATOR")[1:]
    assert len(out) == len(mathnodes)
    for n, eq in zip(mathnodes, out):
        if not eq.strip().startswith("$"):
            raise ValueError("Unconverted mathematical expression: " + str(n["c"])[:220])
        n["formula"] = eq.strip()
    jsonfile(WORK / "formulas.json", [(n["c"], n["formula"]) for n in mathnodes])
    jsonfile(WORK / "draft.json", [(e.path, e.ast) for e in entries])
    print("Tables", sum(len([n for n in e.ast if n["t"] == "Table"]) for e in entries), flush=True)


def prepare():
    manifest()
    contents()
    parse()


def interior():
    from layout import render

    src = txt(HERE / "design.typ") + "\n" + render(chapters, ROOT, GIT, SRC, FRONT + 1)
    store(WORK / "volume.typ", src)
    try:
        result, warnings = typst.compile_with_warnings(
            str(WORK / "volume.typ"), root=str(WORK), timestamp=STAMP, pdf_tags=False
        )
    except Exception as exc:
        details = str(getattr(exc, "diagnostic", exc))
        store(WORK / "errors.txt", details)
        print(details[:2000])
        raise
    store(
        WORK / "diagnostics.txt",
        "\n".join(str(getattr(exc, "diagnostic", exc)) for exc in warnings),
    )
    print(
        "Warnings", len(warnings), "pages", len(pdf.open(stream=result, filetype="pdf")), flush=True
    )
    (WORK / "body.pdf").write_bytes(result)


def finish(build=True):
    import publish

    records = manifest()
    body = WORK / "body.pdf"
    if build:
        publish.assemble(
            body,
            archive(records),
            chapters,
            DATA,
            OUT,
            ANNEX,
            GIT + "/tree/" + SRC + "/" + PREFIX.rstrip("/"),
        )
        with pdf.open(body) as doc:
            targets = {k: v["page"] + FRONT for k, v in doc.resolve_names().items()}
    else:
        targets = {k: p - 1 for k, p in json.loads(txt(HERE / "pages.json")).items()}
    report = publish.verify(OUT, targets, records, ANNEX, SRC)
    if build:
        jsonfile(HERE / "verification.json", report)
        jsonfile(HERE / "pages.json", {k: p + 1 for k, p in targets.items()})
    else:
        assert report == json.loads(txt(HERE / "verification.json"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions for the build and verification.")
    if sys.argv[1:] == ["--verify"]:
        finish(False)
    elif not sys.argv[1:]:
        prepare()
        interior()
        finish()
    else:
        raise SystemExit("Usage: python book.py [--verify]")
