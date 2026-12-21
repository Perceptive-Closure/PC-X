"""PC-X Four Gaps. Read the locked records and create the print and evidence volume."""

import csv
import hashlib
import io
import json
import posixpath
import re
import subprocess
import sys
import textwrap
import zipfile
from pathlib import Path
from urllib.parse import quote, unquote

import pymupdf as pdf
import pypandoc
import typst
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R = HERE.parent / "SOLVABILITY-FOUR-GAPS"
OUT = HERE.parent / "output/pdf/PC-X-Four-Gaps.pdf"
TMP = ROOT / "tmp/pdfs/four-gaps"
BASE = HERE.parent / "solvability-volume"
sys.path.append(str(BASE))
import layout as ly
from layout import plain, q

TMP.mkdir(parents=True, exist_ok=True)
OUT.parent.mkdir(parents=True, exist_ok=True)
REV = "1f95232a8ef703bd7e4e390b3d3a666cfdf4ffb8"
GIT = "https://github.com/Perceptive-Closure/PC-X"
PREFIX = "RESEARCH/SOLVABILITY-FOUR-GAPS/"
ARCHIVE = HERE.parent / "PC-X-Four-Gaps-Local.zip"
DIGEST = "af4bc2ff47e95e08b60bd0d2aa9e153bf5e089d392f926c1c9d2d9997804d543"
TITLE = "Four Gaps in the Foundations of Solvability"
AUTHOR = "Saif Malik"
FRONT = 4


def sha(b):
    return hashlib.sha256(b).hexdigest()


def txt(p):
    return p.read_text("utf-8-sig")


def write(p, s):
    p.write_bytes(s.encode("utf8"))


def dump(p, v):
    write(p, json.dumps(v, ensure_ascii=False, indent=2) + "\n")


def rows(name):
    with (R / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def integrity():
    raw = ARCHIVE.read_bytes()
    assert sha(raw) == DIGEST
    h = {
        k: v
        for v, k in [
            line.split("  ", 1) for line in txt(R / "ARTIFACTS.sha256").splitlines()
        ]
    }
    assert len(h) == 422 and all(sha((R / p).read_bytes()) == v for p, v in h.items())
    paths = {k for k in h} | {"ARTIFACTS.sha256"}
    differences = []
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert z.testzip() is None and len(z.namelist()) == 423
        for p in paths:
            original = p.replace("supplement/", "aux/")
            b = z.read(R.name + "/" + original)
            if b != (R / p).read_bytes():
                differences.append(p)
    changes = {
        "README.md",
        "VERIFICATION.md",
        "ARTIFACTS.sha256",
        "replay.py",
        "G1.md",
        "G3.md",
        "FINAL-REPORT.md",
        "JOBS.csv",
        "dispatch/EXPOSURE.md",
        "attack/new/exposure.md",
        "dispatch/queue.json",
    }
    assert set(differences) == changes, differences
    return sorted(differences)


def repo(p):
    return GIT + "/blob/" + REV + "/" + quote(PREFIX + p, safe="/")


def target(path, url):
    if url.startswith(("http://", "https://", "mailto:")):
        return q(url)
    base, _, frag = url.partition("#")
    p = (
        posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(base)))
        if base
        else path
    )
    if p in ids:
        return "<" + ids[p] + ">"
    x = (R / p).resolve()
    assert x.exists(), (path, url)
    return q(
        GIT
        + ("/tree/" if x.is_dir() else "/blob/")
        + REV
        + "/"
        + quote(x.relative_to(ROOT).as_posix(), safe="/")
        + ("#" + quote(frag) if frag else "")
    )


ly.target = target
CH = []
docs = {}
ids = {}
md = {}
native = {}
parent = {}
hom = {}
DEC = rows("DECISIONS.csv")
MAT = rows("sources/MATRIX.csv")
PARTS = ["Findings", "Independent reviews", "Historical record", "Verification"]


def chapter(part, title, short, lead):
    no = f"{len(CH) + 1:02}"
    CH.append((no, part, title, short, lead, []))


def entry(path, title, note="", content=None):
    key = "doc" + str(len(docs) + 1)
    assert path not in ids, path
    docs[key] = (path, title, note)
    CH[-1][-1].append(key)
    ids[path] = key
    if content is None:
        content = txt(R / path)
    if content:
        md[key] = content


def contents():
    chapter(
        0,
        "What the campaign established",
        "Overview",
        "Four problems, the limits of a joint answer, and the distinction between a proved result and a claim of originality.",
    )
    entry(
        "FINAL-REPORT.md",
        "Final adjudication",
        "This report records the decision at the close of the local investigation. Its references to publication and local custody describe that stage. The exact grid count is a separate retest. This edition includes page links, the final decisions and the original evidence archive.",
    )
    chapter(
        0,
        "Decisions and proof index",
        "Decisions",
        "The 38 entries include separate directions, tests, repairs and obstructions. Each entry links to its governing discussion and four role reports. Labels in the matching family are separate from the earlier G0 hypotheses.",
    )
    entry("DECISIONS.csv", "Questions, corrections and rulings", content="")
    chapter(
        0,
        "The joint theorem",
        "Integration",
        "A finite obstruction can survive translation and composition without supplying a computable time by which it must appear.",
    )
    entry("MAIN-THEOREM.md", "When local records suffice for a uniform joint decision")
    entry(
        "locks/native.md",
        "Native classes and resource conventions",
        "The original research questions and test contracts are reproduced as records. Their conjectures are evaluated in the decision index.",
    )
    for title, name, lead, path, item in [
        (
            "Representation and fidelity",
            "Representation",
            "G1  /  When can a family of local checks preserve every original witness at every budget?",
            "G1.md",
            "Shared settings and upward sets",
        ),
        (
            "Composing coupled decisions",
            "Composition",
            "G2  /  Keep the common mode and the exposed fields until every dependent decision has been made.",
            "G2.md",
            "Observable costs and distinguishing contexts",
        ),
        (
            "From existence to a solution",
            "Effective choice",
            "G3  /  A finite contradiction, a solution stream and a decision procedure require different forms of access.",
            "G3.md",
            "Evidence, lookahead and recurrence",
        ),
        (
            "The price of late information",
            "Receipts",
            "G4  /  Exact adaptive ranges, a one-batch extremum and the smallest universal alphabet for binary answers.",
            "G4.md",
            "Adaptive tests with a late receipt",
        ),
        (
            "Simultaneous stable marriage",
            "Matching",
            "G4  /  One matching must survive every preference profile. An assignment restriction never deletes a blocking right.",
            "held/G4-MATCHING.md",
            "Minimum signed cost across profiles",
        ),
        (
            "Counterexamples and repairs",
            "Failures",
            "The decisive failures, hypotheses restored by each repair and limits on importing earlier results.",
            "COUNTEREXAMPLES.md",
            "Adjudicated adverse cases",
        ),
    ]:
        chapter(0, title, name, lead)
        entry(path, item)
        if name == "Matching":
            entry("held/selector/public.md", "Public interface before disclosure")
            entry("held/selector/secret.md", "Revealed challenge and baseline")
            entry("held/prediction.md", "Prediction before the native comparison")
        if name == "Failures":
            entry(
                "attack/B-supplement.md",
                "Spare histories, output arity and selectable menus",
            )
    for family, name, short, labels in [
        ("bridge", "Foundations and compilation", "Foundation", "F1–F3 and R1–R3"),
        ("compose", "Coupling and tariffs", "Contexts", "C1–C5"),
        ("count", "Exact storage on a grid", "Grid count", "C3-exact"),
        ("access", "Constructive access", "Selection", "E1–E5"),
        ("integration", "The joint criterion", "Joint test", "J1–J4"),
        ("open", "Adaptive receipt bounds", "Receipt review", "O1–O5"),
        ("held", "The matching algorithm", "Matching review", "H1–H5"),
        (
            "repair",
            "Repaired claims and sharpness",
            "Repairs",
            "V6, V96, V210, V3, Vbatch, VR and U046-R",
        ),
    ]:
        chapter(
            1,
            name,
            short,
            labels
            + "   /   Read the decided scope in chapter 02 before using an initial derivation. Earlier objections remain visible even when resolved.",
        )
        entry("locks/" + family + ".md", "Questions as registered")
        if family == "repair":
            entry("locks/four-carrier.md", "Supplement on the four-history carrier")
        entry("proof/new/" + family + ".md", "Proof and domain of validity")
        entry("attack/new/" + family + ".md", "Challenges to the argument")
        entry("verify/new/" + family + ".md", "Independent verification")
        entry("prior/new/" + family + ".md", "Prior results and unresolved priority")
        entry(
            "attack/new/" + family + "-first.md",
            "First attack before comparison",
            "This is an initial attempt. The comparison and verification above govern its interpretation.",
        )
        if family == "repair":
            entry(
                "attack/new/four-carrier-first.md",
                "First attack on the four-history case",
            )
            entry("proof/new/repair-first.md", "First proof attempts and open steps")
        if family == "open":
            entry("supplement/parent-receipt-first.md", "Initial receipt analysis")
    chapter(
        1,
        "Alternative approaches",
        "Alternatives",
        "Independent formulations test whether the proposed framework is necessary and where an earlier theorem already suffices.",
    )
    entry("supplement/rival/rival.md", "A language of forbidden patterns")
    entry("supplement/effective/first.md", "An independent joint selection obstruction")
    entry("supplement/unify/first.md", "Earlier unification results")
    chapter(
        2,
        "Original sources and amendments",
        "Crosswalk",
        "The source question T0 remains unresolved. Earlier section numbers and incidental occurrences cannot establish a theorem.",
    )
    entry("sources/pc/PC.md", "Original Perceptive Closure and the charter")
    entry("sources/crosswalk/README.md", "Which results can be used together?")
    entry("prior/inherited.md", "Reference key for inherited comparisons")
    chapter(
        2,
        "G0 and the later questions",
        "Native scopes",
        "The assumptions, initial statements and supplemental questions for T31 through T40. The records in chapter 23 give their dispositions.",
    )
    entry("locks/L-T31-T40-ASSUMPTIONS.md", "G0 and its eight hypotheses")
    for p in sorted((R / "locks").glob("L-T*.md")):
        if "ASSUMPTIONS" in p.name:
            continue
        key = p.stem[2:].split("-")
        entry("locks/" + p.name, key[0] + "   /   " + " ".join(key[1:]).capitalize())
    for a, b, title, name in [
        (0, 62, "Original PC and its reconstruction", "Original PC"),
        (62, 183, "T01 to T30 and their variants", "Manuscript"),
        (183, 215, "T31 to T40 and their corrections", "Later families"),
        (215, 247, "The 32 earlier basis decisions", "Basis"),
        (247, 271, "The 24 earlier failures", "Adverse tests"),
    ]:
        chapter(
            2,
            title,
            name,
            "Each entry preserves the original status, source, reconstruction, counterexample, proof challenge, verification and comparison. A review is not a new acceptance decision.",
        )
        if a == 215:
            entry(
                "locks/F-input.md",
                "Initial questions of the first foundation study",
                "Earlier conjectures are reproduced here with their original scope. Use the corresponding review entries for the rulings.",
            )
        for r in MAT[a:b]:
            k = r["id"]
            key = "case" + k
            CH[-1][-1].append(key)
            hom[key] = r
            _main, sep, s = r["claim"].partition(" | printed parent: ")
            if sep and s not in native:
                native[s] = key
                parent[key] = s
    assert len(parent) == 80
    chapter(
        3,
        "Experiments and reproduction",
        "Reproduction",
        "Two independent implementations, exact ranges, evidence conventions and the limits of the computational checks.",
    )
    entry("VERIFICATION.md", "Replaying and interpreting the evidence")
    entry("locks/experiments.md", "Registered test ranges and stopping rules")
    entry("locks/regression.md", "Six-label and correction checks")
    entry("experiments/P/notes.md", "Primary implementation")
    entry("experiments/Q/notes.md", "Independent implementation")
    entry("experiments/P/raw.json", "Comparison by block and test case", content="")
    chapter(
        3,
        "Formal results and earlier tests",
        "Evidence",
        "The Lean declarations prove their stated fragments only. The complete analytic proofs and finite experimental checks have distinct roles.",
    )
    for path, title in [
        ("formal/Core.lean", "Eight statements in Lean"),
        ("logs/formal.txt", "Reported axiom dependencies"),
        ("logs/optional.txt", "Supplied checker output"),
        ("logs/isolated-history.txt", "Independent local replay transcript"),
    ]:
        entry(path, title, content="")
    entry("logs/X01-final.txt", "Individual results for earlier packages", content="")
    order = CH[-1][-1]
    order[-2:] = order[-2:][::-1]
    chapter(
        3,
        "Review provenance and custody",
        "Provenance",
        "Statements were released to distinct research roles. These records document first attempts, later exposure and the custody of the source files.",
    )
    for path, title in [
        ("dispatch/EXPOSURE.md", "Assignments and evidence boundaries"),
        ("locks/review.md", "Inherited review rules"),
        ("proof/PROVE-log.txt", "Proof reconstruction log"),
        ("attack/exposure.md", "Historical attack sequence"),
        ("attack/new/exposure.md", "New claim review sequence"),
        ("Path.md", "Research chronology"),
        ("WorkPlan.md", "Initial plan and closeout"),
    ]:
        entry(path, title, content=None if not path.endswith(".txt") else "")
    expected = {
        p.relative_to(R).as_posix() for p in R.rglob("*.md") if "kit" not in p.parts
    }
    assert expected - set(ids) == {"README.md"}, expected - set(ids)
    assert len(hom) == 271 and len(DEC) == 38 and len(CH) == 28


def pandoc(s, source, fmt):
    p = subprocess.run(
        [pypandoc.get_pandoc_path(), "-f", source, "-t", fmt, "--wrap=none"],
        input=s.encode(),
        capture_output=True,
        check=True,
    )
    if p.stderr:
        print(p.stderr.decode()[:400])
    return p.stdout.decode().replace("\r", "")


def walk(t):
    if isinstance(t, dict):
        if "t" in t:
            yield t
        yield from walk(t.get("c"))
    if isinstance(t, list):
        for x in t:
            yield from walk(x)


def full(s):
    if s.startswith("# "):
        s = s.partition("\n")[2]
    s = s.replace("\u00ad", "").replace("\u2011", "-").replace("\u200b", "")
    s = re.sub(r"(?m)^### Local adjudication .+\n", "", s)
    s = re.sub(r"(?m)^([A-Z]+[0-9a-z]+(?:\.[0-9a-z]+)?\.?[:.] )", r"\n\1", s)
    return s.strip().removesuffix(r"\n")


def parent_text(s):
    s = s.replace(r"\def\labelenumi{\arabic{enumi}.}", "")
    s = re.sub(
        r"\\(textbf|emph)\{([^{}]+)\}",
        lambda m: "**" + m[2] + "**" if m[1] == "textbf" else "*" + m[2] + "*",
        s,
    )
    s = re.sub(r"\\ref\{([^{}]+)\}", lambda m: "`" + m[1] + "`", s)
    s = re.sub(r"\\(?:begin|end)\{(?:enumerate|itemize)\}", "\n\n", s)
    s = s.replace("\\item ", "\n\n- ")
    s = re.sub(
        r"\\\[(.*?)\\\]",
        lambda m: "\n\n$$" + m[1].strip() + "$$\n\n",
        s,
        flags=re.DOTALL,
    )
    return s


ast = {}


def parse():
    texts = {k: full(v) for k, v in md.items()}
    texts.update({k: parent_text(s) for k, s in parent.items()})
    src = "\n\n".join("# SECTIONMARK" + key + "\n\n" + s for key, s in texts.items())
    fmt = "markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables-raw_tex-raw_html-smart-implicit_header_references-implicit_figures-auto_identifiers+intraword_underscores-superscript-subscript-strikeout-definition_lists-fancy_lists"
    src = re.sub(r"\{\\rm ([^{}]+)\}", r"\\mathrm{\1}", src)
    doc = json.loads(pandoc(src, fmt, "json"))
    for item in doc["blocks"]:
        if (
            item["t"] == "Header"
            and item["c"][2]
            and str(item["c"][2][0].get("c")).startswith("SECTIONMARK")
        ):
            key = item["c"][2][0]["c"][11:]
            ast[key] = []
        else:
            ast[key].append(item)
    assert ast.keys() == texts.keys(), (list(ast)[:3], list(texts)[:3])
    maths = [n for x in ast.values() for n in walk(x) if n["t"] == "Math"]
    doc["blocks"] = []
    for n in maths:
        doc["blocks"] += [
            {"t": "Para", "c": [{"t": "Str", "c": "SPLITFORMULA"}]},
            {"t": "Para", "c": [n]},
        ]
    formulas = pandoc(json.dumps(doc, ensure_ascii=False), "json", "typst").split(
        "SPLITFORMULA"
    )[1:]
    assert len(maths) == len(formulas)
    for n, f in zip(maths, formulas):
        s = f.strip()
        if not s.startswith("$"):
            raise ValueError((n, s))
        n["formula"] = s
    dump(TMP / "math.json", [(n["c"][1], n["formula"]) for n in maths])
    dump(TMP / "ast.json", ast)
    print(len(ast), "documents,", len(maths), "formulas", flush=True)


def route(k, t):
    return "#ref(<" + k + ">," + q(t) + ")"


def head(title, key):
    return "#heading(level:2,bookmarked:true)[" + plain(title) + "] <" + key + ">"


def blocklabel(t, s):
    return (
        "#block(above:4pt,below:4pt)["
        + '#text(font:sans,size:8.7pt,fill:sea,weight:"bold")['
        + plain(t)
        + "] #h(3pt) "
        + plain(s)
        + "]"
    )


def record(k):
    v = hom[k]
    claim, sep, s = v["claim"].partition(" | printed parent: ")
    parts = [
        head(v["id"] + "   /   " + v["source"], k),
        "#metaentry[" + plain(v["status"] + "     •     " + v["locator"], 34) + "]",
    ]
    if sep:
        if native[s] == k:
            parts.append(ly.blocks(ast[k], "sources/MATRIX.csv"))
        else:
            parts.append(
                "#smallref[Shared statement  /  "
                + route(native[s], hom[native[s]]["id"])
                + "]"
            )
    for label, field in [
        ("Scope", "premises"),
        ("Claim", "claim"),
        ("Recovery", "argument"),
        ("Derivation", "PROVE"),
        ("Adverse case", "stress"),
        ("Boundary", "boundary"),
        ("First attack", "ATTACK"),
        ("Proof review", "comparison"),
        ("Verification", "VERIFY"),
        ("Prior comparison", "PRIOR"),
        ("Use here", "campaign"),
        ("Ruling", "parent_ruling"),
    ]:
        s = claim if field == "claim" else v[field]
        if field == "parent_ruling" and s.startswith("Keep source status"):
            continue
        if s.strip() and s != "none":
            parts.append(blocklabel(label, s))
    return "\n\n".join(parts)


def literal(path):
    lines = []
    for s in txt(R / path).splitlines():
        lines.extend(
            textwrap.wrap(
                s,
                92,
                replace_whitespace=False,
                break_on_hyphens=False,
                subsequent_indent="  ",
            )
            or [""]
        )
    return "#literal[" + "#linebreak()\n".join(plain(s, 30) for s in lines) + "]"


def decisions():
    blocks = []
    for v in DEC:
        a = "   ".join((v["id"], v["version"], v["mathematical_status"].upper()))
        links = "#h(12pt)".join(
            route(ids[v[field]], title)
            for field, title in [
                ("evidence", "Result"),
                ("proof", "Proof"),
                ("attack", "Attack"),
                ("verification", "Check"),
                ("comparison", "Prior work"),
            ]
        )
        blocks.append(
            "#ruling("
            + q(a)
            + ")["
            + plain(v["scope"])
            + "]["
            + plain(v["prior_verdict"])
            + "]["
            + links
            + "]"
        )
    return "\n\n".join(blocks)


def early():
    records = [
        "| Package | Unit tests | Additional command | Exit |",
        "|:---|---:|:---|:---|",
    ]
    samples = commands = 0
    for f in sorted((R / "logs").glob("X*-final.txt")):
        s = txt(f)
        n = int(re.search(r"Ran (\d+) test", s)[1])
        codes = re.findall("^exit (\\d+)", s, re.MULTILINE)
        samples += n
        commands += len(codes)
        assert set(codes) == {"0"}
        extra = {
            "X01": "Output check",
            "X02": "Details check",
            "X03": "Output check",
            "X04": "Output check",
            "X05": "Output check",
            "X08": "Exact enumeration",
            "X09": "Exact enumeration",
            "X10": "Replay",
            "X11": "Replay",
            "X13": "Replay",
        }.get(f.stem[:3], "Unit suite only")
        records.append(
            "| ["
            + f.stem[:3]
            + "]("
            + repo("logs/" + f.name)
            + ") | "
            + str(n)
            + " | "
            + extra
            + " | "
            + ", ".join(codes)
            + " |"
        )
    assert commands == 24 and len(records) == 16
    records += [
        "",
        f"All {commands} commands returned zero. The 14 unit suites ran {samples} tests. Individual package labels link to the final logs. The original archive retains the earlier harness failures. X14, X16 and X17 are checked by the historical subset in the preceding transcript.",
    ]
    return ly.blocks(
        json.loads(pandoc("\n".join(records), "markdown+pipe_tables", "json"))[
            "blocks"
        ],
        "",
    )


def grids():
    p, qv = [json.loads(txt(R / "experiments" / x / "raw.json")) for x in "PQ"]
    assert p == qv
    assert p["D"] == [5984, 12] and p["V"] == [1] * 4
    O = p["O"]
    lines = [
        "Every saved JSON value agrees. The primary and reproduction scripts use different methods. The following ranges and counts are computed from both saved outputs. These are finite comparisons.",
        "",
        "### Center devices",
        "",
        "| Labels | R = 1 | R = 2 | R = 3 | R = 4 | R = 5 |",
        "|---|---|---|---|---|---|",
    ]
    for n in range(2, 7):
        vals = O[(n - 1) * (n - 2) // 2 : n * (n - 1) // 2]
        lines.append(
            "| " + str(n) + " | " + " | ".join(map(str, vals + ["–"] * (6 - n))) + " |"
        )
    lines += [
        "",
        "### Extension, prices and matching",
        "",
        "| Test | Range | Outcome |",
        "|---|---|---|",
        "| Projection | 256 relations | "
        + str(sum(i == x for i, x in enumerate(p["R"])))
        + " exact joins |",
        "| Suppliers | 256 ordered pairs | "
        + str(sum(a < b for a, b in p["C"]))
        + " strict price drops |",
        "| First halt | 0 through 10 | Failure sizes "
        + ", ".join(map(str, p["E"]))
        + " |",
        "| Six labels | 5,984 column triples | All within 12 |",
        "| Repairs | V6, V96, V210, U046-R | All four passed |",
    ]
    for n, l in [(2, p["H"][:256]), (3, p["H"][256:])]:
        lines.append(
            "| Matching, n = "
            + str(n)
            + " | "
            + str(len(l))
            + " profile pairs | "
            + str(sum(c is None for k, c in l))
            + " infeasible, "
            + str(sum(k == 2 for k, c in l))
            + " with k = 2 |"
        )
    lines += [
        "",
        "### Matching results by case",
        "",
        "Read each entry as the minimum parameter k followed by the minimum signed cost. A dash in the cost position marks infeasibility. Cases 0 through 255 use n = 2. Cases 256 through 315 use n = 3. The protocol gives the profile ordering.",
        "",
        "| Start | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for i in range(0, 316, 8):
        cells = [
            str(k) + " / " + ("–" if v is None else str(v))
            for k, v in p["H"][i : i + 8]
        ]
        lines.append(
            "| " + str(i) + " | " + " | ".join(cells + [""] * (8 - len(cells))) + " |"
        )
    return ly.blocks(
        json.loads(pandoc("\n".join(lines), "markdown+pipe_tables", "json"))["blocks"],
        "",
    )


def render():
    styles = (
        txt(BASE / "design.typ")
        .replace("PC-X  /  Foundations of Solvability", TITLE)
        .replace(
            "Shared decisions, finite evidence, common answers and the limits of effective choice.",
            "A mathematical investigation of representation, composition, effective choice and transfer.",
        )
    )
    styles = (
        styles.replace("#006965", "#006a64")
        .replace("#9c4e2f", "#984621")
        .replace("#183247", "#102c3c")
    )
    out = [styles, txt(HERE / "edition.typ")]
    for no, part, title, short, desc, items in CH:
        out.append(
            "#set page(header:folio-head("
            + ",".join(q(t) for t in [PARTS[part], short, no])
            + "))"
        )
        if no == "01":
            out.append("#counter(page).update(5)")
        out.append(
            "#set text(size:"
            + (
                "10.08pt"
                if no == "22"
                else "10.1pt"
                if 21 <= int(no) <= 25
                else "10.35pt"
                if no in ("12", "13")
                else "10.92pt"
                if no == "09"
                else "10.7pt"
                if 10 <= int(no)
                else "11.2pt"
            )
            + ")"
        )
        out.append("#eyebrow(" + q(PARTS[part] + "     /     " + no) + ")")
        out.append(
            "#heading(level:1,bookmarked:true)[" + plain(title) + "] <ch" + no + ">"
        )
        out.append("#standfirst[" + plain(desc) + "]")
        out.append(
            "#cross["
            + "#h(16pt)".join(
                route("ch" + n, t)
                for t, n in [
                    ("Decisions", "02"),
                    ("Theorem", "03"),
                    ("Failures", "09"),
                    ("Evidence", "26"),
                ]
                if n != no
            )
            + "]"
        )
        for key in items:
            if key in hom:
                out.append(record(key))
                continue
            path, label, note = docs[key]
            out.append(head(label, key))
            out.append("#src(" + q(ly.safe(path, 34)) + "," + q(repo(path)) + ")")
            if note:
                out.append("#callout[" + plain(note) + "]")
            if key in ast:
                out.append(ly.blocks(ast[key], path))
            elif path == "DECISIONS.csv":
                out.append(decisions())
            elif path == "experiments/P/raw.json":
                out.append(grids())
            elif path == "logs/X01-final.txt":
                out.append(early())
            else:
                out.append(literal(path))
    write(TMP / "body.typ", "\n\n".join(out))
    try:
        result, warnings = typst.compile_with_warnings(
            str(TMP / "body.typ"), root=str(TMP), timestamp=1797811200, pdf_tags=False
        )
    except Exception as e:
        msg = str(getattr(e, "diagnostic", e))
        write(TMP / "err.txt", msg)
        print(msg[:1200])
        raise
    write(
        TMP / "warnings.txt",
        "\n".join(str(getattr(w, "diagnostic", w)) for w in warnings),
    )
    print(
        "Body",
        len(pdf.open(stream=result, filetype="pdf")),
        "pages. Typst diagnostics",
        len(warnings),
        flush=True,
    )
    (TMP / "body.pdf").write_bytes(result)


def main():
    assert __debug__
    changes = integrity()
    contents()
    if "--verify" not in sys.argv:
        if "--assemble" not in sys.argv:
            parse()
            render()
        if "--body" in sys.argv:
            return
        assemble()
    report = verify(changes)
    if "--verify" in sys.argv:
        assert report == json.loads(txt(HERE / "verification.json"))
    else:
        dump(HERE / "verification.json", report)
    print("PASS", report)


ANNEX = "PC-X-Four-Gaps-Local.zip"


def assemble():
    from front import make

    d = pdf.open(TMP / "body.pdf")
    pages = {n: rec["page"] + FRONT + 1 for n, rec in d.resolve_names().items()}
    assert len(pages) == len(docs) + len(hom) + len(CH)
    cover, links = make(CH, PARTS, pages, len(d) + FRONT)
    (TMP / "front.pdf").write_bytes(cover)
    with pdf.open(stream=cover, filetype="pdf") as start:
        assert len(start) == FRONT
        d.insert_pdf(start, start_at=0)
    for pn, b, k in links:
        dest = int(k[1:]) if k.startswith("p") else pages[k]
        d[pn].insert_link(
            {
                "kind": pdf.LINK_GOTO,
                "from": pdf.Rect(b),
                "page": dest - 1,
                "to": pdf.Point(0, 0),
            }
        )
    for j in range(FRONT, len(d)):
        d[j].insert_link(
            {
                "kind": pdf.LINK_GOTO,
                "from": pdf.Rect(50, 13, 102, 39),
                "page": 2,
                "to": pdf.Point(0, 0),
            }
        )
    toc = [
        [1, TITLE, 1],
        [2, "A shared decision", 2],
        [2, "Contents", 3],
        [2, "Why twelve tests are necessary", 4],
    ]
    old = iter(d.get_toc(simple=False))
    last = None
    for no, part, title, name, desc, keys in CH:
        level, _, pn, dest = next(old)
        assert level == 1 and pn == pages["ch" + no]
        if part != last:
            toc.append([1, chr(65 + part) + "   /   " + PARTS[part], pn])
            last = part
        toc.append([2, no + "   /   " + title, pn, dest])
        for key in keys:
            lev, s, page, dest = next(old)
            assert lev == 2 and page == pages[key]
            toc.append([3, " ".join(s.split()).replace("\u200b", ""), page, dest])
    assert next(old, None) is None
    d.set_toc(toc, collapse=2)
    stamp = "D:20261221000000Z"
    d.set_metadata(
        {
            "title": TITLE,
            "author": AUTHOR,
            "subject": "PC-X research campaign II. Theorems, proofs, counterexamples and verification.",
            "keywords": "PC-X, solvability, constructive choice, late receipts, stable marriage",
            "creator": "ReportLab and Typst",
            "producer": "Perceptive Closure X",
            "creationDate": stamp,
            "modDate": stamp,
        }
    )
    cat = d.pdf_catalog()
    d.xref_set_key(cat, "PageMode", "/UseOutlines")
    d.xref_set_key(cat, "Lang", "(en)")
    d.xref_set_key(cat, "ViewerPreferences", "<</DisplayDocTitle true>>")
    x = d.embfile_add(
        ANNEX,
        ARCHIVE.read_bytes(),
        filename=ANNEX,
        ufilename=ANNEX,
        desc="Original campaign snapshot, 423 files with SHA-256 manifest",
    )
    d.xref_set_key(x, "Subtype", "/application#2Fzip")
    for prop in ["CreationDate", "ModDate"]:
        d.xref_set_key(x, "Params/" + prop, "(" + stamp + ")")
    d.save(OUT, garbage=4, deflate=True, use_objstms=1, no_new_id=True)
    d.close()
    dump(HERE / "pages.json", pages)
    print("Assembled", len(toc), "bookmarks.", flush=True)


def verify(changes):
    d = pdf.open(OUT)
    reader = PdfReader(OUT)
    assert (
        len(reader.pages) == len(d)
        and reader.metadata.author == d.metadata["author"] == AUTHOR
    )
    assert reader.metadata.title == d.metadata["title"] == TITLE
    cover = " ".join(reader.pages[0].extract_text().split())
    assert AUTHOR in cover and TITLE in cover
    assert d.embfile_names() == [ANNEX]
    raw = d.embfile_get(ANNEX)
    assert sha(raw) == DIGEST and reader.attachments[ANNEX] == [raw]
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        expected = {
            p: h
            for h, p in [
                l.split("  ", 1)
                for l in z.read(R.name + "/ARTIFACTS.sha256").decode().splitlines()
            ]
        }
        assert len(expected) == 422 and len(z.namelist()) == 423
        assert all(sha(z.read(R.name + "/" + p)) == h for p, h in expected.items())
    pages = json.loads(txt(HERE / "pages.json"))
    assert {k: v["page"] + 1 for k, v in d.resolve_names().items()} == pages
    assert len(d.get_toc()) == len(pages) + 8
    assert all(1 <= p <= len(d) for level, title, p in d.get_toc())
    count = external = 0
    uris = set()
    text = []
    dec_links = []
    case_count = 0
    for i, p in enumerate(d):
        s = p.get_text().replace("\u200b", "").replace("\u00ad", "")
        text.append(s)
        assert (
            s.strip() and "\ufffd" not in s and "\0" not in s and "SECTIONMARK" not in s
        ), i + 1
        if i > 0:
            assert p.get_text(clip=pdf.Rect(490, 786, 566, 831)).strip() == str(
                i + 1
            ), i + 1
        for k in p.get_links():
            if k["kind"] in (pdf.LINK_GOTO, pdf.LINK_NAMED):
                assert 0 <= k["page"] < len(d)
                n = k.get("nameddest")
                if n:
                    assert pages[n] == k["page"] + 1
                    if pages["ch02"] <= i + 1 < pages["ch03"] and n.startswith("doc"):
                        dec_links.append(n)
                count += 1
            else:
                assert k["kind"] == pdf.LINK_URI, k
                u = k["uri"]
                uris.add(u)
                assert u.startswith(("https://", "http://")), u
                if REV + "/" in u:
                    path = unquote(u.split(REV + "/", 1)[1].split("#")[0])
                    assert (ROOT / path).exists(), path
                external += 1
        if i == 2:
            assert {k["page"] + 1 for k in p.get_links()} >= {
                pages["ch" + ch[0]] for ch in CH
            }
        for b in p.get_text("dict", clip=pdf.INFINITE_RECT())["blocks"]:
            for line in b.get("lines", []):
                for span in line["spans"]:
                    if not span["text"].strip():
                        continue
                    x, y, x1, y1 = span["bbox"]
                    assert (
                        x >= 35
                        and y >= 5
                        and x1 <= p.rect.width - 35
                        and y1 <= p.rect.height - 5
                    ), (i + 1, span)
        assert not any(
            ch[1] == 0 and ch[0] > 32 for sp in p.get_texttrace() for ch in sp["chars"]
        ), (i + 1, "glyph")
        img = p.get_pixmap(
            matrix=pdf.Matrix(0.55, 0.55), colorspace=pdf.csGRAY, alpha=False
        )
        assert min(img.samples) < 141
    want = [
        ids[v[key]]
        for v in DEC
        for key in ["evidence", "proof", "attack", "verification", "comparison"]
    ]
    assert dec_links == want, (len(dec_links), dec_links[:10], want[:10])
    for key, row in hom.items():
        page = pages[key] - 1
        assert re.sub(r"\s+", "", row["id"] + "/") in re.sub(r"\s+", "", text[page]), (
            key
        )
        case_count += 1
    assert case_count == 271
    alltext = " ".join(" ".join(text).split())
    for term in (
        "Vbatch",
        "C3-exact",
        "U046-R",
        "T0_UNRESOLVED",
        "D(6,3)",
        "5,984",
        "Gaps.local_iff",
        "PASS replay full",
        "PASS 14 early packages",
        "T40.R1",
        "FAE2",
    ):
        assert term in alltext, term
    report = {
        "title": TITLE,
        "author": AUTHOR,
        "sha256": sha(OUT.read_bytes()),
        "pages": len(d),
        "rendered_pages": len(d),
        "chapter_count": len(CH),
        "bookmarks": len(d.get_toc()),
        "internal_links": count,
        "external_links": external,
        "distinct_uris": len(uris),
        "checked_decision_destinations": len(dec_links),
        "inherited_rows": case_count,
        "adjudication_entries": len(DEC),
        "printed_parent_statements": len(parent),
        "evidence_sha256": DIGEST,
        "embedded_files": 423,
        "record_revision": REV,
        "portable_differences": changes,
    }
    d.close()
    return report


if __name__ == "__main__":
    main()
