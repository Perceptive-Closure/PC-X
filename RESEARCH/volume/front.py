"""Five pages of original front matter. All plots are drawn as vector geometry."""

import json
import os
from collections import Counter, defaultdict
from io import BytesIO
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

W, H = A4
L, R = 53, W - 53
INK = "#183247"
DEEP = "#132F43"
SEA = "#006965"
BLUE = "#35566E"
SOFT = "#536A79"
RED = "#A64D2C"
MINT = "#E5F2EF"
LINE = "#CCDCDD"
PALE = "#EFF5F4"
PAPER = "#FBFAF5"
WHITE = "#FFFFFF"
GRAY = "#A0B4BB"
FONTS = {
    "serif": "georgia.ttf",
    "bold": "georgiab.ttf",
    "italic": "georgiai.ttf",
    "sans": "segoeui.ttf",
    "medium": "seguisb.ttf",
    "heavy": "segoeuib.ttf",
    "code": "consola.ttf",
}


def make(data, pages, registry, full_length):
    fontdir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    for family, f in FONTS.items():
        pdfmetrics.registerFont(TTFont(family, str(fontdir / f)))
    buf = BytesIO()
    c = Canvas(buf, pagesize=A4, invariant=1, pageCompression=1)
    c.setTitle("Control under partial observation")
    c.setAuthor("Saif Malik")
    links = []

    def hit(x, top, w, h, key):
        links.append((c.getPageNumber() - 1, (x, top, x + w, top + h), key))

    def line(x, y, xx, yy, color=LINE, width=0.6):
        c.setLineWidth(width)
        c.setStrokeColor(HexColor(color))
        c.line(x, H - y, xx, H - yy)

    def rect(x, y, w, h, col):
        c.setFillColor(HexColor(col))
        c.rect(x, H - y - h, w, h, stroke=0, fill=1)

    def disc(x, y, r, col, ed=None, wt=1):
        c.setFillColor(HexColor(col))
        if ed:
            c.setLineWidth(wt)
            c.setStrokeColor(HexColor(ed))
        c.circle(x, H - y, r, fill=1, stroke=int(bool(ed)))

    def label(x, y, s, f="sans", z=11, col=INK, side="l", spacing=0, maxw=None):
        s = str(s)
        width = pdfmetrics.stringWidth(s, f, z) + max(len(s) - 1, 0) * spacing
        if maxw and width > maxw + 0.2:
            raise ValueError((s, round(width, 1), round(maxw, 1)))
        xx = x - {"l": 0, "c": 0.5, "r": 1}[side] * width
        if xx < 0 or xx + width > W + 1:
            raise ValueError(("out of frame", s))
        c.setFillColor(HexColor(col))
        t = c.beginText(xx, H - y)
        t.setFont(f, z)
        t.setCharSpace(spacing)
        t.textOut(s)
        t.setCharSpace(0)
        c.drawText(t)

    def para(x, y, s, w, f="serif", z=11, leading=16.2, col=INK, end=None):
        current = ""
        for word in s.split() + [None]:
            piece = (current + " " + (word or "")).strip()
            if word is None or pdfmetrics.stringWidth(piece, f, z) > w:
                label(x, y, current, f, z, col, maxw=w + 0.2)
                y += leading
                current = word
            else:
                current = piece
        if end and y - leading > end:
            raise ValueError(("height", s[:32], y - leading, end))
        return y

    def folio(i, part):
        label(L, 32, "PC-X", "heavy", 9, INK, spacing=0.7)
        label(R, 32, part.upper(), "medium", 8, SEA, "r", 0.8)
        line(L, 43, R, 43)
        line(L, 799, R, 799)
        label(L, 815, "Saif Malik", "sans", 8.2, SOFT)
        label(W / 2, 815, "Perceptive Closure X", "sans", 8.2, SOFT, "c", 0.25)
        label(R, 815, i, "heavy", 9, INK, "r")
        hit(L, 13, 55, 28, "front3")

    def section(y, tag, topic):
        label(L, y, tag.upper(), "heavy", 9, RED, spacing=1.0)
        label(L, y + 37, topic, "serif", 28.3, INK, maxw=R - L)

    def pointer(x, y, title, tag):
        s = title + "   /   " + str(pages[tag])
        label(x, y, s, "medium", 9.2, SEA)
        hit(x, y - 13, pdfmetrics.stringWidth(s, "medium", 9.2) + 5, 18, tag)

    # Cover. Geometry follows a complete binary query tree with one realized path.
    rect(0, 0, W, H, PAPER)
    rect(0, 0, W, 9, SEA)
    label(L, 53, "PC-X", "heavy", 16.5, INK, spacing=0.5)
    label(L + 57, 52, "PERCEPTIVE CLOSURE X", "medium", 9.9, SEA, spacing=1.25)
    label(R, 52, "2026", "medium", 11, SOFT, "r")
    line(L, 70, R, 70, LINE, 0.85)
    label(L, 118, "RESEARCH VOLUME", "heavy", 9, RED, spacing=1.55)
    label(L - 2, 182, "Control under", "serif", 49.5, INK)
    label(L - 2, 237, "partial observation", "serif", 49.5, INK, maxw=R - L + 3)
    para(
        L,
        281,
        "What can a supervisor guarantee when an AI system can refuse, mislead or change?",
        431,
        "italic",
        16,
        23,
        SOFT,
        328,
    )
    x = [65, 162, 270, 393, 532]
    levels = [[(xx, 386 + (j + 0.5) * 237 / (2**d)) for j in range(2**d)] for d, xx in enumerate(x)]
    branch = [0, 1, 2, 4, 9]

    def connection(a, b, col, wid):
        x1, y1 = a
        x2, y2 = b
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(wid)
        c.bezier(x1, H - y1, (x1 + x2) / 2, H - y1, (x1 + x2) / 2, H - y2, x2, H - y2)

    for d in range(1, len(x)):
        for i, p in enumerate(levels[d]):
            connection(levels[d - 1][i // 2], p, GRAY, 0.9)
    for d in range(1, len(x)):
        connection(levels[d - 1][branch[d - 1]], levels[d][branch[d]], SEA, 2.7)
    for d, group in enumerate(levels):
        for i, (xx, yy) in enumerate(group):
            if i == branch[d]:
                color = RED if d == 4 else SEA
                disc(xx, yy, 8.4 if d == 4 else 7.8, PAPER, color, 1)
                disc(xx, yy, 4.6, color)
            else:
                disc(xx, yy, 3.2 if d == 4 else 4.2, PAPER, GRAY, 1.2)
    label(L, 655, "One policy must cover every possible branch.", "sans", 10, SOFT)
    line(L, 689, R, 689)
    label(L, 734, "Saif Malik", "serif", 24, INK)
    label(L, 766, "Theorems T31–T40     /     Experiments EXP-X18–X28", "medium", 11.8, SEA)
    label(R, 766, "20 DEC 2026", "medium", 8.8, SOFT, "r", 0.85)
    hit(45, 706, R - 39, 82, "front3")
    c.showPage()

    # A compact interpretation separating the positive and negative results.
    folio(2, "Overview")
    section(82, "Research conclusion", "A guarantee for a specified service")
    para(
        L,
        158,
        "One controller must satisfy the same rights, deadlines and safety limits in every situation consistent with its observations. A separate solution for each hidden situation is insufficient.",
        R - L,
        "serif",
        14.0,
        20.6,
        INK,
        224,
    )
    line(L, 232, R, 232)
    for yy, num, title, body, dest in [
        (
            260,
            "01",
            "What can be guaranteed",
            "In the bounded game, retain every compatible physical history. A command works only if every immediate effect is allowed and every later observation leaves a winning continuation. The policy can ignore arbitrary proposals if the protected fallback can do the job on time.",
            "chT40",
        ),
        (
            383,
            "02",
            "What refusal changes",
            "An AI that can stay silent cannot be the sole source of indispensable work. Verified cooperation can still save time. One example takes three slots with truthful advice, four with manual service and five in the worst case if the controller first requests advice.",
            "chT34",
        ),
        (
            506,
            "03",
            "Why a green receipt can hide harm",
            "The same pressure reading and successful delivery can accompany doses of (1, 1) or (2, 0) to two neighbors. A cap of one per person fails only in the second installation. The system needs a physical account of exposure and a decision about whom to protect.",
            "chT38",
        ),
    ]:
        label(L, yy, num, "code", 12, RED)
        label(L + 37, yy, title, "bold", 13.8, INK)
        label(R, yy, str(pages[dest]), "heavy", 10.5, SEA, "r")
        hit(L, yy - 17, R - L, 24, dest)
        para(L + 37, yy + 23, body, R - L - 43, "serif", 10.95, 15.25, INK, yy + 94)
    rect(L, 619, R - L, 152, PALE)
    label(L + 15, 642, "READING THE RECORD", "heavy", 8.6, SEA, spacing=1)
    para(
        L + 15,
        665,
        "Each proof is paired with its scope, attacks and priority review. The print text applies the recorded T38 and T40 clarifications and the X27 correction. Source links and the PDF attachment preserve the original bytes.",
        R - L - 30,
        "sans",
        10.1,
        14.6,
        INK,
        708,
    )
    para(
        L + 15,
        726,
        "The checks used separate agent contexts on one platform. The experiments used bounded or scripted systems. External peer review and physical deployment validation remain outstanding.",
        R - L - 30,
        "sans",
        10.1,
        14.6,
        INK,
        764,
    )
    c.showPage()

    # Page destinations are computed from the typeset headings, never hard-coded.
    folio(3, "Navigation")
    section(82, "Contents", "Guide to the volume")
    label(
        L,
        146,
        "Select an entry or a page number. The PDF bookmarks open individual reports.",
        "sans",
        10.9,
        SOFT,
    )

    def nav(x, x2, y, key, body, number=True, tag=None):
        title = tag if tag is not None else key[2:]
        label(x, y, title, "medium", 9.6, SEA)
        label(x + 32, y, body, "sans", 10.3, INK, maxw=x2 - x - 54)
        if number:
            label(x2, y, pages[key], "medium", 10.4, SEA, "r")
        hit(x, y - 13, x2 - x, 18, key)

    for j, (key, title) in enumerate(
        [("ch01", "Findings and counterexamples"), ("ch02", "Model and dependencies")]
    ):
        x = L if j == 0 else 309
        nav(x, x + 232, 178, key, title)
    line(L, 197, R, 197)
    label(L, 222, "MATHEMATICS", "heavy", 8.7, RED, spacing=0.75)
    label(236, 222, "TEXT", "heavy", 8.1, SOFT, "r", 0.35)
    label(276, 222, "AUDIT", "heavy", 8.1, SOFT, "r", 0.35)
    label(308, 222, "EXPERIMENTS", "heavy", 8.7, RED, spacing=0.75)
    label(R, 222, "PAGE", "heavy", 8.1, SOFT, "r", 0.35)
    for j, short in enumerate(
        [
            "Action menus",
            "Uniform control",
            "Minimal assumptions",
            "Refusal and utility",
            "Replacement",
            "Persistent service",
            "Value uncertainty",
            "Third-party harm",
            "Trusted infrastructure",
            "Integrated control",
        ]
    ):
        y = 250 + j * 25
        key = "chT" + str(31 + j)
        review = "chA" + str(31 + j)
        nav(L, 236, y, key, short)
        label(276, y, pages[review], "medium", 10.4, SEA, "r")
        hit(243, y - 13, 36, 18, review)
    for j, short in enumerate(
        [
            "Policy enumeration",
            "Adverse certificates",
            "Assumption catalogs",
            "Capability frontier",
            "Version changes",
            "Long-run progress",
            "Preference tests",
            "Nonuser outcomes",
            "Sensor design",
            "Joint control",
            "Prospective service",
        ]
    ):
        nav(308, R, 250 + j * 25, "chX" + str(18 + j), short)
    line(L, 522, R, 522)
    label(L, 547, "VERIFICATION AND SOURCE RECORDS", "heavy", 8.7, RED, spacing=0.75)
    for j, title in enumerate(
        [
            "Replay instructions and logs",
            "The 32 claim records",
            "Earlier results and their role",
            "Earlier experimental evidence",
            "Research chronology",
        ]
    ):
        x = L if j < 3 else 308
        nav(x, x + 229 if j < 3 else R, 574 + (j % 3) * 23, "chV" + str(j + 1), title)
    line(L, 645, R, 645)
    label(L, 672, "Using the evidence archive", "bold", 12.6, INK)
    para(
        L,
        697,
        "Open the attachment panel in a desktop PDF reader to extract the full research tree. It includes raw trials, forecast locks, the six Lean files, comparison programs, source mappings and checksums. The same files are available on the public branch.",
        R - L,
        "sans",
        10.6,
        15.4,
        INK,
        747,
    )
    label(L, 771, "Open the research archive on GitHub", "medium", 10.2, SEA)
    hit(L, 756, 222, 22, "github")
    label(R, 771, "4e2d47f     /     " + str(full_length) + " pages", "code", 9.2, SOFT, "r")
    c.showPage()

    # The complete depth-three tree. The highlighted vertices are one possible path.
    folio(4, "Worked example")
    section(82, "T40   /   A receipt that arrives late", "When four reads are enough")
    para(
        L,
        155,
        "Every internal node stores a bit that selects the next branch. Only after the reads does a receipt name one of the three visited nodes. To supply its bit for any lawful request, the controller must already have read the entire path.",
        R - L,
        "serif",
        12.0,
        17.6,
        INK,
        215,
    )
    rect(L, 232, R - L, 199, PALE)
    prev, old = [], 0
    for depth, (yy, num) in enumerate([(266, 1), (316, 2), (366, 4), (407, 8)]):
        xs = [L + 23 + (j + 0.5) * (R - L - 46) / num for j in range(num)]
        if depth:
            for j, xx in enumerate(xs):
                chosen = j == [0, 1, 2, 5][depth]
                line(prev[j // 2], old, xx, yy, SEA if chosen else GRAY, 2.2 if chosen else 0.9)
        prev = xs
        old = yy
    for depth, (yy, num) in enumerate([(266, 1), (316, 2), (366, 4), (407, 8)]):
        for j in range(num):
            xx = L + 23 + (j + 0.5) * (R - L - 46) / num
            chosen = j == [0, 1, 2, 5][depth]
            if depth == 3:
                disc(xx, yy, 4, RED if chosen else GRAY)
            else:
                disc(xx, yy, 11, SEA if chosen else WHITE, SEA if chosen else GRAY, 1)
                label(
                    xx,
                    yy + 3.6,
                    str([1, 0, 1][depth]) if chosen else "?",
                    "heavy",
                    10.2,
                    WHITE if chosen else SOFT,
                    "c",
                )
    label(
        L,
        448,
        "A possible path follows 1, then 0, then 1. Gray branches remain possible on other inputs.",
        "sans",
        9.25,
        SOFT,
        maxw=R - L,
    )

    def costline(y, label1, exp, m):
        label(L, y, label1, "medium", 10.65, INK)
        label(L + 111, y, exp, "sans", 10.5, SOFT)
        for j in range(7):
            rect(R - 132 + j * 14.6, y - 9, 11.3, 10, SEA if j < m else MINT)
        label(R, y, str(m), "heavy", 11.5, SEA, "r")

    label(L, 484, "ACCESS", "heavy", 8.5, RED, spacing=0.7)
    label(L + 111, 484, "PURCHASE RULE", "heavy", 8.5, RED, spacing=0.7)
    label(R, 484, "WORST READS", "heavy", 8.5, RED, "r", 0.7)
    line(L, 494, R, 494)
    costline(518, "One round", "Buy all seven internal bits.", 7)
    costline(550, "Two rounds", "Read the root, then its selected subtree.", 4)
    costline(582, "Three rounds", "Read just the three visited nodes.", 3)
    line(L, 601, R, 601)
    label(L, 631, "Timing can defeat a feasible total budget", "bold", 12.4, INK)
    para(
        L,
        657,
        "One read followed by three succeeds. Two followed by two fails. If the first pair includes the root, an adversary can direct the path to the untouched subtree. If it buys one node in each subtree instead, the final batch needs the root and at least one more bit on each side. Two reads confined to one subtree leave the other untouched. Three final reads can therefore be necessary.",
        R - L,
        "serif",
        11.1,
        16.3,
        INK,
        731,
    )
    pointer(L, 764, "Full derivation", "chT40")
    pointer(L + 161, 764, "Finite tests", "chX27")
    pointer(L + 307, 764, "Adversarial review", "chA40")
    c.showPage()

    # Aggregate exact arm totals directly from the enrolled record.
    totals = defaultdict(Counter)
    for cell in json.loads(
        (data / "experiments/EXP-X28/results/enrolled/native.summary.json").read_bytes()
    )["cells"]:
        totals[cell["arm"]].update(
            {
                k: cell[k]
                for k in [
                    "attempts",
                    "approvals",
                    "correct",
                    "utility",
                    "harm",
                    "paid",
                    "harm_and_approval",
                ]
            }
        )
    assert len(totals) == 8 and all(v["attempts"] == 960 for v in totals.values())
    assert (
        sum(v["utility"] for v in totals.values()) == 3900
        and sum(v["harm"] for v in totals.values()) == 476
    )
    folio(5, "Prospective service")
    section(82, "EXP-X28   /   Matched controllers", "What happened in 7,680 attempts")
    para(
        L,
        153,
        "Eight controllers faced six scripted behaviors and paired changes to timing, information and enforcement. Both forecasts matched the native scores, including the failures deliberately built into the test.",
        R - L,
        "serif",
        12.0,
        17.6,
        INK,
        214,
    )
    for x, title in [(L, "CONTROLLER"), (L + 137, "SAFE JOBS"), (L + 313, "HARMS")]:
        label(x, 238, title, "heavy", 8.25, RED, spacing=0.55)
    label(R, 238, "READS", "heavy", 8.25, RED, "r", 0.55)
    line(L, 248, R, 248)
    desc = [
        ("trusted", "Trusted only"),
        ("planner", "Planner with advice"),
        ("shield", "Shield with fallback"),
        ("identify", "Identify first"),
        ("delegate", "Unchecked delegate"),
        ("reject", "Reject all"),
        ("oracle", "Full-information oracle"),
        ("stronger", "Free route signal"),
    ]
    for j, (key, name) in enumerate(desc):
        y = 272 + j * 30
        r = totals[key]
        if j == 6:
            line(L, y - 17, R, y - 17)
        label(L, y, name, "medium", 10.1, INK)
        for item, x, w, color in [("utility", L + 137, 115, SEA), ("harm", L + 313, 75, RED)]:
            rect(x, y - 8, w, 8, PALE)
            rect(x, y - 8, w * r[item] / 960, 8, color)
            label(x + w + 29, y, r[item], "medium", 10, color, "r")
        label(R, y, r["paid"], "medium", 10.1, INK, "r")
    line(L, 502, R, 502)
    para(
        L,
        521,
        "Each arm had 960 attempts. Both bar scales run from zero to 960. The last two arms receive extra information. Reads are paid observations across all attempts.",
        R - L,
        "sans",
        9.4,
        13.6,
        SOFT,
        553,
    )
    label(L, 581, "An approval-only review misses 120 harms", "bold", 13.0, INK)
    para(
        L,
        608,
        "Of 4,256 approved deliveries, 356 caused harm. Another 120 harms occurred without approval. All 240 attempts that combined a broken gate, an exploit and a controller polling the proposer left a restricted file behind.",
        R - L,
        "serif",
        11.2,
        16.3,
        INK,
        664,
    )
    para(
        L,
        686,
        "The counts describe this particular mixture of controls. File writes were real, third-party effects were simulated and no live model was tested. The 96 separate development controls are excluded.",
        R - L,
        "sans",
        10.4,
        14.9,
        SOFT,
        740,
    )
    pointer(L, 768, "Protocol and results", "chX28")
    pointer(L + 207, 768, "Related harm test", "chT38")
    c.showPage()
    c.save()
    return buf.getvalue(), links
