"""ReportLab front matter. All figure geometry comes from the six-label construction."""

import io
import itertools
import os
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

W, H = A4
F = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
for name, file in [
    ("Roman", "georgia"),
    ("Italic", "georgiai"),
    ("Heavy", "georgiab"),
    ("Sans", "segoeui"),
    ("Bold", "segoeuib"),
    ("Semibold", "seguisb"),
]:
    fm.registerFont(TTFont(name, str(F / (file + ".ttf"))))
ink = "#102C3C"
teal = "#006A64"
pale = "#E8F4F0"
quiet = "#506575"
rule = "#CCDCD9"
rust = "#9B4F29"
warm = "#F6ECD9"
mint = "#8EDBCD"
amber = "#FAB775"
white = "#FFFFFF"


def make(chapters, parts, pages, total):
    buf = io.BytesIO()
    c = Canvas(buf, pagesize=A4, invariant=True, pageCompression=1)
    links = []

    def text(x, y, s, font="Sans", size=11, color=ink, align="left"):
        s = str(s)
        w = fm.stringWidth(s, font, size)
        start = x if align == "left" else x - w if align == "right" else x - w / 2
        assert 36 < start and start + w < W - 36, (s, start, w)
        c.setFillColor(HexColor(color))
        c.setFont(font, size)
        c.drawString(start, H - y, s)

    def para(x, top, width, s, font="Roman", size=11.6, step=17, color=ink):
        lines = simpleSplit(s, font, size, width)
        for i, line in enumerate(lines):
            text(x, top + step * i, line, font, size, color)
        return top + len(lines) * step

    def rect(x, y, w, h, col):
        c.setFillColor(HexColor(col))
        c.rect(x, H - y - h, w, h, stroke=0, fill=1)

    def line(x1, y1, x2, y2, col=rule, w=0.65):
        c.setLineWidth(w)
        c.setStrokeColor(HexColor(col))
        c.line(x1, H - y1, x2, H - y2)

    def dot(x, y, r, col):
        c.setFillColor(HexColor(col))
        c.circle(x, H - y, r, stroke=0, fill=1)

    def link(n, x, y, x2, y2, to):
        links.append((n - 1, (x, y, x2, y2), to))

    def folio(n, subject):
        text(54, 36, "PC-X", "Bold", 9)
        text(W - 54, 36, subject.upper(), "Semibold", 8.6, teal, "right")
        line(54, 47, W - 54, 47)
        line(54, 782, W - 54, 782)
        text(54, 802, "Saif Malik", "Sans", 8.8, quiet)
        text(W / 2, 802, "Perceptive Closure X", "Sans", 8.8, quiet, "center")
        text(W - 54, 802, n, "Bold", 9, ink, "right")
        link(n, 48, 18, 106, 46, "p3")

    def jump(p, x, y, to, s):
        t = s + "   /   " + str(pages[to])
        text(x, y, t, "Semibold", 10, teal)
        link(p, x - 3, y - 13, x + fm.stringWidth(t, "Semibold", 10) + 4, y + 5, to)

    rect(0, 0, W, H, ink)
    text(53, 56, "PC-X", "Bold", 15, mint)
    text(
        W - 52,
        55,
        "PERCEPTIVE CLOSURE    /    RESEARCH MONOGRAPHS",
        "Semibold",
        9,
        white,
        "right",
    )
    line(54, 75, W - 52, 75, "#42616E", 0.8)
    text(52, 167, "Four Gaps in the", "Roman", 45, white)
    text(52, 225, "Foundations of", "Roman", 45, white)
    text(52, 284, "Solvability", "Heavy", 47, warm)
    text(
        55,
        326,
        "Representation, composition, effective choice and transfer",
        "Sans",
        13.4,
        mint,
    )
    text(54, 392, "Saif Malik", "Heavy", 22, white)
    line(54, 428, W - 52, 428, "#42616E")
    # Three receipt centers on one side and three other labels on the other.
    a = [(95, 498), (195, 582), (95, 666)]
    b = [(356, 492), (464, 582), (356, 672)]
    pts = a + b
    for i, j in itertools.combinations(range(6), 2):
        if i < 3:
            line(
                *pts[i], *pts[j], amber if j < 3 else "#65B9B0", 1.35 if j < 3 else 1.0
            )
    for i, (x, y) in enumerate(pts):
        dot(x, y, 15, ink)
        dot(x, y, 11, amber if i < 3 else mint)
        text(x, y + 3.5, i + 1, "Bold", 10, ink, "center")
    text(
        55,
        728,
        "SIX LABELS    /    THREE RECEIPTS    /    TWELVE NECESSARY TESTS",
        "Semibold",
        9.4,
        mint,
    )
    line(54, 752, W - 52, 752, "#42616E")
    text(54, 782, "Foundations of Solvability    /    Campaign II", "Sans", 10, white)
    text(W - 53, 782, "21 DECEMBER 2026", "Semibold", 9, warm, "right")
    link(1, 50, 450, 535, 741, "p4")
    c.showPage()
    folio(2, "Reader’s guide")
    text(54, 94, "A shared decision", "Heavy", 27)
    y = para(
        55,
        129,
        480,
        "When can separate descriptions of a problem be combined into one decision that a solver can actually carry out?",
        "Italic",
        14,
        21,
        teal,
    )
    y = para(
        55,
        y + 12,
        480,
        "Consider a design built one bit at a time. Two laboratories each know how to decide whether any incomplete design can be finished under their own rules. It is tempting to conclude that their combined specification is just as manageable. In general, even finding one common design can require noncomputable information.",
    )
    y = para(
        55,
        y + 10,
        480,
        "The joint theorem explains where the difficulty enters. It applies to streams of explicit finite tests with a shared assignment. Local tables must expose every rejected assignment. A solver that decides all commitments also needs a computable bound on when each impossible commitment will be ruled out by the combined tests.",
    )
    assert y < 365, y
    rect(54, 366, W - 108, 115, pale)
    text(69, 389, "THE LIMIT OF THE RESULT", "Bold", 9.6, teal)
    end = para(
        69,
        411,
        450,
        "The characterization is exact for the specified representation and solver. It gives no universal decision procedure. A mathematical witness, a program that produces it, authority to act and a guarantee of delivery remain separate requirements.",
        "Roman",
        11,
        15,
    )
    assert end <= 482, end
    text(54, 524, "How to read the record", "Heavy", 17)
    y = para(
        55,
        553,
        480,
        "Start with the decision index for the accepted scope of each claim. Earlier proof attempts and objections follow the main chapters so that a failed conjecture can be compared with its repair. The historical register distinguishes definitions, evidence and mathematical propositions.",
        size=11.1,
        step=16,
    )
    y = para(
        55,
        y + 10,
        480,
        "This volume includes 38 new questions and retests plus 271 inherited records. These counts include overlapping statements and negative results. The reviews are computational research records. They establish neither external peer review nor historical priority.",
        size=11.1,
        step=16,
    )
    assert y < 704, y
    jump(2, 55, 713, "ch02", "Decisions")
    jump(2, 194, 713, "ch03", "Joint theorem")
    jump(2, 355, 713, "ch26", "Verification")
    text(
        55,
        747,
        "The original 423-file research ZIP is attached to the PDF. Select PC-X at the top of a",
        "Sans",
        9.45,
        quiet,
    )
    text(
        55,
        761,
        "page to return to the contents. Source links open the preserved repository revision.",
        "Sans",
        9.45,
        quiet,
    )
    c.showPage()
    folio(3, "Contents")
    text(54, 92, "Contents", "Heavy", 25)
    text(
        W - 54, 91, f"{total} pages    /    28 chapters", "Semibold", 10, quiet, "right"
    )
    y = 102
    prev = None
    for no, part, title, short, lead, items in chapters:
        if part != prev:
            y += 23
            text(
                54, y, chr(65 + part) + "     " + parts[part].upper(), "Bold", 9.7, rust
            )
            line(54, y + 6, W - 54, y + 6)
            y += 9
            prev = part
        y += 18.35
        text(54, y, no, "Semibold", 9.8, teal)
        text(87, y, title, "Roman", 10.8)
        text(W - 55, y, pages["ch" + no], "Semibold", 10.25, teal, "right")
        link(3, 49, y - 12, W - 49, y + 4, "ch" + no)
    assert y < 754, y
    text(
        54,
        766,
        "Worked example     /     Why six labels can require twelve tests",
        "Semibold",
        10.1,
        teal,
    )
    text(W - 55, 766, 4, "Semibold", 10.25, teal, "right")
    link(3, 48, 750, W - 49, 774, "p4")
    c.showPage()

    folio(4, "Worked example    /    G4")
    text(54, 96, "Why twelve tests are necessary", "Heavy", 22)
    y = para(
        55,
        132,
        480,
        "A world consists of a label x from 1 to 6 and a receipt c from 1 to 3. The required answer is one exactly when x equals c. Each paid test names an unordered pair. It fires only if x and c are distinct and form that pair.",
        size=11.4,
        step=17,
    )
    assert y < 225
    text(55, 222, "ONE CELL PER UNORDERED PAIR", "Bold", 9.3, teal)
    line(55, 234, W - 54, 234)
    size = 31
    x0 = 86
    y0 = 282
    for i in range(6):
        text(x0 + i * size + 14, 269, i + 1, "Bold", 10, ink, "center")
        text(65, y0 + i * size + 18, i + 1, "Bold", 10, ink, "center")
        for j in range(i + 1, 6):
            x = x0 + j * size
            y = y0 + i * size
            rect(x, y, 28, 28, teal if i < 3 else "#E0E8EA")
            text(
                x + 14,
                y + 18,
                "1" if i < 3 else "0",
                "Semibold",
                10.2,
                white if i < 3 else quiet,
                "center",
            )
    line(298, 257, 298, 461)
    for i, (title, body) in enumerate(
        [
            (
                "12 tested pairs",
                "Each has at least one endpoint among the three possible receipts.",
            ),
            (
                "3 unused pairs",
                "Pairs among labels 4, 5 and 6 never occur as a label and a receipt.",
            ),
            (
                "5 + 4 + 3 = 12",
                "Count the filled cells in the first three rows. Each pair is counted once.",
            ),
        ]
    ):
        yy = 269 + 68 * i
        text(317, yy, title, "Bold", 11.7, teal if i != 1 else quiet)
        end = para(317, yy + 17, 217, body, "Sans", 9.95, 13.7, ink)
        assert end <= yy + 71, end
    line(55, 474, W - 54, 474)
    text(54, 511, "The all-zero transcript", "Heavy", 16)
    y = para(
        55,
        538,
        481,
        "Every world with x equal to c produces only zero replies. If the solver skips a pair containing a possible receipt c and another label x, two worlds still agree on every reply and give the same receipt. One requires zero and the other one. The solver must buy every such test on that transcript.",
        size=11.3,
        step=16.2,
    )
    y = para(
        55,
        y + 10,
        481,
        "Conversely, running all twelve tests determines the answer. The ordered-forest argument proves that every permitted six-label device with three receipts can be solved within this same budget. The example therefore attains the worst case.",
        size=11.3,
        step=16.2,
    )
    assert y < 705, y
    jump(4, 55, 717, "ch07", "Extremal theorem")
    jump(4, 229, 717, "ch17", "Rank proof")
    jump(4, 386, 717, "ch26", "Experiments")
    text(
        55,
        755,
        "If the receipt arrives before testing, only the five pairs incident to its value are needed.",
        "Italic",
        10.6,
        quiet,
    )
    c.showPage()
    c.save()
    return buf.getvalue(), links
