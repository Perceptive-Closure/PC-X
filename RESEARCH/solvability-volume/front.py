"""Five pages of original front matter. All plots are drawn as vector geometry."""

import os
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
    c.setTitle("Foundations of Solvability")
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

    # The cover shows the true total cost in the sealed calibration case E.
    rect(0, 0, W, H, PAPER)
    rect(0, 0, W, 9, SEA)
    label(L, 53, "PC-X", "heavy", 16.5, INK, spacing=0.5)
    label(L + 57, 52, "PERCEPTIVE CLOSURE X", "medium", 9.9, SEA, spacing=1.25)
    label(R, 52, "2026", "medium", 11, SOFT, "r")
    line(L, 70, R, 70)
    label(L, 119, "MATHEMATICAL RESEARCH", "heavy", 9, RED, spacing=1.55)
    label(L - 2, 183, "Foundations", "serif", 53, INK)
    label(L - 2, 241, "of Solvability", "serif", 53, INK)
    label(L, 290, "Saif Malik", "medium", 19, SEA)
    para(
        L,
        337,
        "Shared decisions, the price of lost information and the limits of effective choice",
        448,
        "italic",
        15.6,
        22,
        BLUE,
        365,
    )
    xx = lambda x: L + 26 + (R - L - 48) * x / 10
    yy = lambda a: 570 - (a - 12) * 21
    bands = [(0, 1), (2, 3), (7, 8), (9, 10)]
    amounts = [sum(max(lo - x, 0, x - hi) for lo, hi in bands) for x in range(11)]
    assert amounts == [18, 15, 13, 12, 12, 12, 12, 12, 13, 15, 18]
    rect(xx(3), 424, xx(7) - xx(3), 176, MINT)
    for a in (12, 14, 16, 18):
        label(L, yy(a) + 3, str(a), "medium", 9, SOFT)
        line(xx(0), yy(a), xx(10), yy(a))
    for x in range(10):
        line(
            xx(x),
            yy(amounts[x]),
            xx(x + 1),
            yy(amounts[x + 1]),
            RED if 3 <= x < 7 else SEA,
            2.7,
        )
    for x in [0, 1, 2, 3, 7, 8, 9, 10]:
        disc(xx(x), yy(amounts[x]), 3.7, PAPER, RED if x in (3, 7) else SEA, 1.8)
    for x in range(11):
        label(xx(x), 594, str(x), "medium", 9, SOFT, "c")
    label(xx(5), 478, "Minimum cost", "medium", 10, SEA, "c")
    label(xx(5), 515, "12", "serif", 31, INK, "c")
    label(xx(5), 537, "at every setting from 3 to 7", "sans", 9, SEA, "c")
    para(
        L,
        632,
        "Four instruments share a single dial. The curve gives their total adjustment at each setting. A certificate for the entire flat minimum appears on page 4.",
        R - L,
        "sans",
        10.6,
        15,
        SOFT,
        666,
    )
    hit(L, 410, R - L, 260, "front4")
    line(L, 720, R, 720)
    label(L, 747, "Theorems, proofs and counterexamples", "medium", 12, INK)
    label(
        L,
        769,
        "Independent reviews, verification records and source archive",
        "sans",
        10.2,
        SOFT,
    )
    label(R, 747, str(full_length) + " pages", "medium", 10.5, SEA, "r")
    label(R, 769, "Contents  /  3", "heavy", 9, SEA, "r")
    hit(R - 100, 731, 100, 50, "front3")
    c.showPage()

    folio(2, "Overview")
    section(80, "The central question", "When does a shared solution exist?")
    para(
        L,
        160,
        "One supplier needs a dial at zero. Another needs it at one. Each can quote a price of zero on its own. If each pays its distance from its preferred setting, their joint bill is at least one. To compute it, a buyer needs to know how each price depends on the same choice.",
        R - L,
        "serif",
        12.1,
        18,
        INK,
        235,
    )
    for y, tag, title, body, page in [
        (
            259,
            "01",
            "Which prices can another customer distinguish?",
            "Suppose all plans with a common setting can be installed together and their bills add. Under the compactness and attainment assumptions in Chapter 4, a distance penalty gives an exact record for tariffs with bounded variation per unit of distance. The proof also gives the largest error when two tariffs exceed that bound.",
            "ch04",
        ),
        (
            392,
            "02",
            "What can a compressed record still reveal?",
            "On a dial with integer-ended tolerance bands, the slopes of the internal bill are integers. That extra structure can make two true prices closer together than the error from simply substituting their common record. Page 5 calculates the difference for a fixed tariff.",
            "ch06",
        ),
        (
            525,
            "03",
            "Does every finite check settle the infinite problem?",
            "Compactness can turn consistency on every finite list into existence. Even with a decision procedure for each list and an optimum promised to be zero or one, a uniform method for producing the first bit of an optimum can fail to exist.",
            "ch07",
        ),
    ]:
        line(L, y - 18, R, y - 18)
        label(L, y + 1, tag, "heavy", 10, RED)
        label(L + 33, y + 1, title, "medium", 13, INK, maxw=R - L - 65)
        label(R, y + 1, pages[page], "heavy", 10, SEA, "r")
        hit(L, y - 15, R - L, 25, page)
        para(L + 33, y + 25, body, R - L - 33, "serif", 10.9, 15.8, INK, y + 99)
    rect(L, 649, R - L, 110, PALE)
    label(L + 14, 671, "HOW TO READ THE EVIDENCE", "heavy", 8.6, SEA, spacing=0.9)
    para(
        L + 14,
        692,
        "The 32 decisions include variants and conditional results. The 24 adverse examples show where stronger claims fail. All eight finite comparison blocks passed. Thirteen Lean declarations check selected steps. The record leaves priority open and identifies gaps in the earlier source history.",
        R - L - 28,
        "sans",
        10.7,
        15,
        INK,
        747,
    )
    c.showPage()

    folio(3, "Navigation")
    section(76, "Reading guide", "Contents")
    for x, title, dest in [
        (L, "Main conclusions", 2),
        (L + 167, "Calibration example", 4),
        (L + 345, "Price ambiguity", 5),
    ]:
        label(x, 145, title + "   /   " + str(dest), "medium", 10, SEA)
        hit(x, 129, 143, 23, "front" + str(dest))
    y = 165
    last = None
    from chapters import PARTS

    for ch in registry:
        if ch.part != last:
            last = ch.part
            y += 17
            label(
                L,
                y,
                ch.part + "    /    " + PARTS[ch.part].upper(),
                "heavy",
                8.5,
                RED,
                spacing=0.85,
            )
            line(L + 142, y - 3, R, y - 3)
            y += 7
        y += 20.6
        label(L + 3, y, ch.key, "medium", 9.4, SOFT)
        label(L + 35, y, ch.title, "serif", 11.4, INK, maxw=R - L - 73)
        label(R - 2, y, pages["ch" + ch.key], "heavy", 10, SEA, "r")
        hit(L, y - 14, R - L, 20, "ch" + ch.key)
        if ch is registry[-1] or registry[int(ch.key)].part != ch.part:
            y += 5
    assert y < 729
    line(L, 739, R, 739)
    label(
        L,
        756,
        "Select a title to jump to a chapter. Select PC-X in the header to return here.",
        "sans",
        9.7,
        SOFT,
    )
    label(L, 775, "Open the campaign on GitHub", "medium", 9.7, SEA)
    hit(L, 763, 160, 17, "github")
    label(R, 775, "The original ZIP is attached to this PDF.", "sans", 9.6, SOFT, "r")
    c.showPage()

    folio(4, "Worked example    /    C3")
    section(80, "Sealed case E", "One dial, four instruments")
    para(
        L,
        157,
        "Each instrument accepts a band of settings. Outside the band, it pays the distance to the nearest endpoint. What is the smallest total bill if the four instruments must use the same setting?",
        R - L,
        "serif",
        12,
        17.5,
        INK,
        200,
    )
    xat = lambda x: L + 91 + x * (R - L - 110) / 10
    rect(xat(3), 227, xat(7) - xat(3), 170, MINT)
    for k in range(11):
        line(xat(k), 227, xat(k), 397, LINE, 0.5)
        label(xat(k), 416, k, "medium", 9, SOFT, "c")
    for i, (a, b) in enumerate(bands):
        y = 250 + 41 * i
        label(L, y + 3, "[" + str(a) + ", " + str(b) + "]", "medium", 10.8, INK)
        p = min(max(5, a), b)
        line(xat(p), y, xat(5), y, RED, 1.4)
        line(xat(a), y, xat(b), y, SEA, 6)
        label((xat(p) + xat(5)) / 2, y - 7, str(abs(5 - p)), "heavy", 9, RED, "c")
        disc(xat(5), y, 2.9, INK)
    line(xat(5), 227, xat(5), 397, INK, 1.2)
    label(xat(5), 220, "x = 5", "medium", 10, INK, "c")
    label(L, 443, "Tolerance band", "medium", 9.4, SEA)
    label(L + 123, 443, "Distance paid at 5", "medium", 9.4, RED)
    label(R, 443, "Shading marks all optimal settings", "sans", 9.4, SOFT, "r")
    line(L, 463, R, 463)
    label(L, 491, "Lower bound", "medium", 13, INK)
    para(
        L,
        514,
        "Pair the outer bands. For any setting, the sum of the distances to them is at least the gap from 1 to 9, which is 8. The two inner bands require at least the gap from 3 to 7, another 4. Each instrument occurs once, so the bill is at least 12.",
        R - L,
        end=562,
    )
    label(L, 596, "Attaining the bound", "medium", 13, INK)
    para(
        L,
        619,
        "At 5 the four distances are 4, 2, 2 and 4. Their sum is 12. Both pairs attain their own lower bounds for every setting in [3, 7]. Outside that interval the inner pair costs more than 4.",
        R - L,
        end=666,
    )
    rect(L, 689, R - L, 45, PALE)
    label(L + 14, 717, "Budget 11½    /    infeasible", "medium", 12, RED)
    label(R - 14, 717, "Budget 12    /    feasible", "medium", 12, SEA, "r")
    pointer(L, 768, "Proof and challenge", "ch05")
    pointer(L + 246, 768, "Independent calculation", "ch13")
    c.showPage()

    folio(5, "Worked example    /    C5")
    section(80, "A result after disclosure", "How much can the record cost?")
    para(
        L,
        157,
        "Take two bands on [0, 2] with integer endpoints. Store their cost at resolution ½. The customer adds the known tariff",
        R - L,
        "serif",
        11.9,
        17.6,
        INK,
        194,
    )
    label(W / 2, 220, "T(x) = min(3x, 3|x – 1½| + ¼).", "serif", 17, SEA, "c")
    para(
        L,
        255,
        "At an integer anchor a, add q times the distance from a to the tariff and minimize over the dial. The minimum occurs at 0 or 1½ for the rates shown.",
        R - L,
        end=307,
    )
    cols = [L + 15, L + 154, L + 284, L + 414]
    rect(L, 322, R - L, 30, MINT)
    for j, values in enumerate(
        [
            ("Anchor", "q = ½", "q = 1", "q = 2"),
            ("0", "0", "0", "0"),
            ("1", "½", "¾", "1¼"),
            ("2", "½", "¾", "1¼"),
        ]
    ):
        for x, value in zip(cols, values):
            label(
                x,
                342 + 29 * j,
                value,
                "medium" if j == 0 else "serif",
                10.8 if j == 0 else 12,
                SEA if j == 0 else INK,
            )
        line(L, 352 + 29 * j, R, 352 + 29 * j)
    para(
        L,
        472,
        "Direct substitution compares the last column with the first price column. To measure the spread between true prices that share a record, round the rate up to 1. The largest differences occur at anchors 1 and 2.",
        R - L,
        end=515,
    )
    for i, (text, amount, col) in enumerate(
        [
            ("Worst direct underestimate", 0.75, RED),
            ("Largest spread at one record", 0.5, SEA),
            ("Best worst-case absolute error", 0.25, BLUE),
        ]
    ):
        y = 549 + 29 * i
        label(L, y, text, "medium", 10.6, INK)
        rect(L + 185, y - 9, 240 * amount / 0.75, 10, col)
        label(R - 5, y, ["¾", "½", "¼"][i], "serif", 13, col, "r")
    para(
        L,
        643,
        "An estimate halfway between the lowest and highest compatible prices has worst error equal to half their spread. No single estimate can improve on that guarantee for both endpoints.",
        R - L,
        end=686,
    )
    rect(L, 701, R - L, 46, PALE)
    para(
        L + 11,
        719,
        "On two separate finite grids, direct loss exceeded the spread in 518 of 2,048 and 768 of 1,944 cases. The proof for the continuous dial appears in Chapter 6.",
        R - L - 22,
        "sans",
        10.35,
        14.6,
        INK,
        740,
    )
    pointer(L, 775, "Fixed-tariff proof", "ch06")
    pointer(L + 246, 775, "Two independent checks", "ch13")
    c.showPage()
    c.save()
    return buf.getvalue(), links
