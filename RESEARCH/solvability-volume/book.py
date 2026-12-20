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
DATA = ROOT / "RESEARCH/SOLVABILITY-BASIS"
WORK = ROOT / "tmp/pdfs/solvability"
OUT = ROOT / "RESEARCH/output/pdf/PC-X-Foundations-of-Solvability.pdf"
SRC = "6d140a39d195d004ee30af7e25cc7eaf48649dd0"
GIT = "https://github.com/Perceptive-Closure/PC-X"
PREFIX = "RESEARCH/SOLVABILITY-BASIS/"
ANNEX = "PC-X-Solvability-Basis.zip"
FRONT = 5
STAMP = 1797811200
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
        for sha, p in [
            line.split("  ", 1) for line in txt(DATA / "ARTIFACTS.sha256").splitlines()
        ]
    }
    original = subprocess.check_output(
        ["git", "show", SRC + ":" + PREFIX + "ARTIFACTS.sha256"], cwd=ROOT
    )
    records["ARTIFACTS.sha256"] = digest(original)
    baseline = subprocess.check_output(
        ["git", "rev-parse", SRC + ":" + PREFIX.rstrip("/")], cwd=ROOT
    )
    current = subprocess.check_output(
        ["git", "rev-parse", "HEAD:" + PREFIX.rstrip("/")], cwd=ROOT
    )
    if current != baseline or len(records) != 125:
        raise ValueError("Expected the published campaign tree")
    for path, want in records.items():
        if digest((DATA / path).read_bytes()) != want:
            raise ValueError("Source hash mismatch in " + path)
    return records


def archive(records):
    raw = (DATA / ANNEX).read_bytes()
    assert (
        digest(raw)
        == "ca1df28cd3ac6357dd9806f994024b6f89a1b106e4621d1778c1da19ff2b5292"
    )
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert z.testzip() is None and len(z.namelist()) == len(records)
        for path, h in records.items():
            assert digest(z.read("SOLVABILITY-BASIS/" + path)) == h
    return raw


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


def chapter(key, part, name, title, desc):
    c = Chapter(key, part, name, title, desc)
    chapters.append(c)
    return c


def contents():
    from chapters import catalogue

    catalogue(chapter, rows, txt, DATA)
    printed = {e.path for e in entries}
    sources = set(manifest())
    assert printed <= sources
    appendix_only = {"kit/PC-X-Foundations-of-Solvability-Codex-Prompt.md"}
    assert {
        p for p in sources if p.endswith((".md", ".lean", ".log"))
    } - printed == appendix_only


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
        # Keep interval brackets and algebraic symbols literal in tabular source text.
        if e.path.endswith((".csv", ".psv")):
            s = s.replace(r"\[", "&#91;").replace(r"\]", "&#93;")
        if e.path == "agents/tuple/report.md":
            s = s.replace("Γ*", "Γ&#42;").replace("^", "&#94;")
        if e.path == "agents/hostile/first.md":
            s = s.replace(")_+", ")&#95;+")
        if e.path == "sources/pc/pc.md":
            s = (
                s.replace("*,", "&#42;,")
                .replace("* with", "&#42; with")
                .replace("* would", "&#42; would")
            )

        s = re.sub(r"(?m)^# [^\n]+\s*", "", s, count=1) if s.startswith("# ") else s
        s = s.replace("\u2011", "-").replace("\u00ad", "").replace("\u200b", "")
        s = re.sub(r"\\tag\{([^}]+)\}", r"\\qquad( \1 )", s)
        s = re.sub(
            r"\\\[(.*?)\\\]",
            lambda m: "\n\n$$\n" + m[1].strip() + "\n$$\n\n",
            s,
            flags=re.DOTALL,
        )
        s = re.sub(r"\{\\rm ([^{}]+)\}", lambda m: r"\mathrm{" + m[1] + "}", s)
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
    for e in entries:
        if e.path.endswith((".csv", ".psv")):
            assert not any(
                n["t"] in {"Math", "Emph", "Superscript"} for n in nodes(e.ast)
            ), e.path
    doc["blocks"] = []
    for n in mathnodes:
        doc["blocks"].extend(
            [
                {"t": "Para", "c": [{"t": "Str", "c": "FORMULASEPARATOR"}]},
                {"t": "Para", "c": [n]},
            ]
        )
    out = pandoc(json.dumps(doc, ensure_ascii=False), "json", "typst").split(
        "FORMULASEPARATOR"
    )[1:]
    assert len(out) == len(mathnodes)
    for n, eq in zip(mathnodes, out):
        if not eq.strip().startswith("$"):
            raise ValueError(
                "Unconverted mathematical expression: " + str(n["c"])[:220]
            )
        n["formula"] = eq.strip()
    jsonfile(WORK / "formulas.json", [(n["c"], n["formula"]) for n in mathnodes])
    jsonfile(WORK / "draft.json", [(e.path, e.ast) for e in entries])
    print(
        "Tables",
        sum(len([n for n in e.ast if n["t"] == "Table"]) for e in entries),
        flush=True,
    )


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
        "Warnings",
        len(warnings),
        "pages",
        len(pdf.open(stream=result, filetype="pdf")),
        flush=True,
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
    if not entries:
        contents()
    section_ids = {e.path: e.key for e in entries}
    assert len(section_ids) == len(entries)
    report = publish.verify(OUT, targets, records, ANNEX, SRC, section_ids)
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
