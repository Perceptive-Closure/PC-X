"""Render the actual research texts, including mathematics and live links."""

import json
import math
import posixpath
import re
import textwrap
from urllib.parse import quote, unquote


def q(s):
    return json.dumps(str(s), ensure_ascii=False)


def safe(s, width=22):
    # Leave invisible break opportunities in long literal paths and digests.
    def cut(m):
        w = m[0]
        if len(w) <= width:
            return w
        segs = re.split(r"(?<=[/_\\.;,-])", w)
        return "\u200b".join(
            "\u200b".join(seg[j : j + width] for j in range(0, len(seg), width))
            for seg in segs
            if seg
        )

    return re.sub(r"\S+", cut, s).replace("\t", "    ")


def plain(s, width=22):
    return "#(" + q(safe(s, width)) + ")" if s else ""


def flatten(items):
    out = []
    for item in items:
        t, c = item["t"], item.get("c")
        if t == "Str":
            out.append(c)
        elif t in ("Space", "SoftBreak", "LineBreak"):
            out.append(" ")
        elif t == "Code" or t == "Math":
            out.append(c[1])
        elif t == "Link":
            out.append(flatten(c[1]))
        else:
            out.append(flatten(c))
    return "".join(out)


def target(path, url):
    if url.startswith(("https://", "http://", "mailto:")):
        return q(url)
    base, _, fragment = url.partition("#")
    if not base:
        base = posixpath.basename(path)
    joined = posixpath.normpath(
        posixpath.join(
            "RESEARCH/SOLVABILITY-BASIS",
            posixpath.dirname(path),
            unquote(base).replace("\\", "/"),
        )
    )
    if joined in links and not fragment:
        return "<" + links[joined] + ">"
    url = (
        repo
        + ("/tree/" if (root / joined).is_dir() else "/blob/")
        + commit
        + "/"
        + quote(joined, safe="/")
    )
    if fragment:
        url += "#" + quote(fragment, safe=":-_")
    return q(url)


def inlines(nodes, path, width=22):
    result = []
    bits = []

    def flush():
        if bits:
            result.append(plain("".join(bits), width))
            bits.clear()

    for item in nodes:
        t, c = item["t"], item.get("c")
        if t == "Str":
            bits.append(c)
            continue
        if t in ("Space", "SoftBreak"):
            bits.append(" ")
            continue
        flush()
        if t == "Math":
            eq = (
                item["formula"]
                .replace("diameter", "nothing")
                .replace("sect.big", "⋂")
                .replace("sect", "∩")
            )
            if not (eq.startswith("$") and eq.endswith("$")):
                raise ValueError(eq)
            if c[0]["t"] == "DisplayMath":
                eq = "#disp[$display(" + eq[1:-1].strip() + ")$]"
            result.append(eq)
        elif t in ("Emph", "Strong", "Superscript"):
            name = {"Emph": "emph", "Strong": "strong", "Superscript": "super"}[t]
            result.append("#" + name + "[" + inlines(c, path, width) + "]")
        elif t == "Code":
            result.append("#coded[" + plain(c[1], min(15, width)) + "]")
        elif t == "LineBreak":
            result.append("#linebreak()")
        elif t == "Link":
            result.append(
                "#link("
                + target(path, c[2][0])
                + ")["
                + inlines(c[1], path, width)
                + "]"
            )
        else:
            raise ValueError((path, t))
    flush()
    return "".join(result)


def table(c, path):
    grid = [row[1] for row in c[3][1]]
    for b in c[4]:
        grid.extend(r[1] for group in b[2:] for r in group)
    grid.extend(row[1] for row in c[5][1])
    raw = []
    for row in grid:
        line = []
        for cell in row:
            assert cell[2] == cell[3] == 1
            assert all(n["t"] in ("Para", "Plain") for n in cell[4])
            assert len(cell[4]) <= 1
            line.append(cell[4][0]["c"] if cell[4] else [])
        raw.append(line)
    n = len(raw[0])
    estimates = []
    for col in zip(*raw, strict=True):
        labels = [flatten(v) for v in col]
        mx = max(len(x) for x in labels)
        longest = max([min(len(s), 16) for x in labels for s in x.split()] + [1])
        mean = sum(len(s) for s in labels) / len(labels)
        if n <= 5:
            w = max(6.0, 2.2 * math.sqrt(0.44 * mx + 0.56 * mean), 0.84 * longest + 1)
        else:
            w = max(5.5, min(16, longest + 1.5), min(25, math.sqrt(mx) * 2.5))
        estimates.append(w)
    fractions = [v / sum(estimates) for v in estimates]
    sz = 8.85 if n <= 4 else 8.2 if n <= 7 else 7.75 if n <= 10 else 7.25
    if n >= 11:
        sz = 7.2

    def cell(v, i):
        length = max(5, int((fractions[i] * 462 - 9) / (sz * 0.68)))
        return "[" + inlines(v, path, min(20, length)) + "]"

    widths = "(" + ",".join(f"{x:.3f}fr" for x in estimates) + ",)"
    head = "(" + ",".join(cell(v, i) for i, v in enumerate(raw[0])) + ",)"
    tail = ",\n".join(
        ",".join(cell(v, i) for i, v in enumerate(row)) for row in raw[1:]
    )
    return "#tblock(" + widths + "," + str(sz) + "pt," + head + ",\n" + tail + ")"


def blocks(items, path):
    out = []
    for j, item in enumerate(items):
        t, c = item["t"], item.get("c")
        if t in ("Plain", "Para"):
            out.append(inlines(c, path))
        elif t == "Header":
            level = 3 if c[0] <= 2 else 4
            out.append(
                "#heading(level:"
                + str(level)
                + ",bookmarked:false,outlined:false)["
                + inlines(c[2], path)
                + "]"
            )
        elif t == "OrderedList" or t == "BulletList":
            if t == "OrderedList":
                start, lines = c[0][0], c[1]
                code = "#enum(start:" + str(start) + ","
            else:
                lines = c
                code = "#list("
            out.append(
                code + ",\n".join("[" + blocks(r, path) + "]" for r in lines) + ")"
            )
        elif t == "CodeBlock":
            lines = []
            for row in c[1].splitlines():
                lines.extend(
                    textwrap.wrap(
                        row,
                        97,
                        expand_tabs=True,
                        replace_whitespace=False,
                        break_on_hyphens=False,
                        subsequent_indent="  ",
                    )
                    or [""]
                )
            out.append(
                "#literal["
                + "#linebreak()\n".join(plain(line, 30) for line in lines)
                + "]"
            )
        elif t == "Table":
            out.append(table(c, path))
        elif t == "HorizontalRule":
            out.append("#line(length:100%,stroke:0.4pt+light)")
        elif t == "BlockQuote":
            out.append("#extract[" + blocks(c, path) + "]")
        else:
            raise ValueError((path, t))
    if path == "results/decisions.psv":
        assert len(out) == 3 * 32
        out = [
            "#block(breakable:false)[" + "\n\n".join(out[n : n + 3]) + "]"
            for n in range(0, len(out), 3)
        ]
    if path == "results/failures.csv":
        assert len(out) == 24
        out = ["#block(breakable:false)[" + paragraph + "]" for paragraph in out]
    return "\n\n".join(out)


def render(chapters, base, git, revision, first):
    global links, root, repo, commit
    root, repo, commit = base, git, revision
    links = {}
    for ch in chapters:
        for e in ch.items:
            links.setdefault("RESEARCH/SOLVABILITY-BASIS/" + e.path, e.key)
    result = []
    from chapters import PARTS

    partname = {k: k + "   /   " + v for k, v in PARTS.items()}
    for j, ch in enumerate(chapters):
        num = ch.key
        result.append(
            "#set page(header:folio-head("
            + ",".join(q(s) for s in (partname[ch.part], ch.name, num))
            + "))"
        )
        if j == 0:
            result.append("#counter(page).update(" + str(first) + ")")
        result.append("#eyebrow(" + q(partname[ch.part] + "      /      " + num) + ")")
        result.append(
            "#heading(level:1,bookmarked:true)["
            + plain(ch.title)
            + "] <ch"
            + ch.key
            + ">"
        )
        result.append("#standfirst[" + plain(ch.desc) + "]")
        destinations = [
            (label, "ch" + number)
            for label, number in [
                ("Decisions", "02"),
                ("Proofs", "04"),
                ("Challenges", "10"),
                ("Replay", "15"),
            ]
            if number != num
        ]
        if destinations:
            result.append(
                "#cross["
                + "#h(13pt)".join(
                    "#ref(<" + key + ">," + q(word) + ")" for word, key in destinations
                )
                + "]"
            )
        for k, e in enumerate(ch.items):
            result.append(
                "#heading(level:2,bookmarked:true)["
                + plain(e.title)
                + "] <"
                + e.key
                + ">"
            )
            if e.path:
                u = (
                    git
                    + "/blob/"
                    + revision
                    + "/RESEARCH/SOLVABILITY-BASIS/"
                    + quote(e.path, safe="/")
                )
                result.append("#src(" + q(safe(e.path, 34)) + "," + q(u) + ")")
            if e.note:
                result.append("#callout[" + plain(e.note) + "]")
            result.append(blocks(e.ast, e.path))
    return "\n\n".join(result) + "\n"
