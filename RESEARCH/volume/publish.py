"""Combine the original front matter, the typeset body and a byte-identical evidence ZIP."""

import hashlib
import io
import json
import zipfile
from urllib.parse import unquote

import pymupdf as pdf
from front import make
from pypdf import PdfReader

FRONT_TITLES = [
    "Control under partial observation",
    "A guarantee for a specified service",
    "Guide to the volume",
    "When four reads are enough",
    "What happened in 7,680 attempts",
]
PARTS = {
    "I": "Findings and foundations",
    "II": "Mathematics",
    "III": "Experiments",
    "IV": "Independent reviews",
    "V": "Verification and source records",
}


def assemble(body, archive, chapters, data, destination, attachment, tree):
    doc = pdf.open(body)
    names = doc.resolve_names()
    pages = {k: rec["page"] + 1 + len(FRONT_TITLES) for k, rec in names.items()}
    front, actions = make(data, pages, chapters, len(doc) + len(FRONT_TITLES))
    (body.parent / "front.pdf").write_bytes(front)
    with pdf.open(stream=front, filetype="pdf") as prefix:
        assert len(prefix) == len(FRONT_TITLES)
        doc.insert_pdf(prefix, start_at=0)
    for pno, area, target in actions:
        record = {"from": pdf.Rect(*area)}
        if target == "github":
            record.update(kind=pdf.LINK_URI, uri=tree)
        else:
            p = int(target[5:]) if target.startswith("front") else pages[target]
            record.update(kind=pdf.LINK_GOTO, page=p - 1, to=pdf.Point(0, 0))
        doc[pno].insert_link(record)
    for j in range(len(FRONT_TITLES), len(doc)):
        doc[j].insert_link(
            {
                "kind": pdf.LINK_GOTO,
                "from": pdf.Rect(51, 12, 101, 38),
                "page": 2,
                "to": pdf.Point(0, 0),
            }
        )
    old = iter(doc.get_toc(simple=False))
    new = [[1 if j == 0 else 2, name, j + 1] for j, name in enumerate(FRONT_TITLES)]
    part = None
    for ch in chapters:
        n, t, page, dest = next(old)
        assert n == 1 and page == pages["ch" + ch.key]
        if ch.part != part:
            part = ch.part
            new.append([1, part + "   /   " + PARTS[part], page])
        tag = "EXP-" + ch.key if part == "III" else ch.key
        title = " ".join(t.split())
        if part != "IV":
            title = tag + "   /   " + title
        new.append([2, title, page, dest])
        for entry in ch.items:
            n, t, page, dest = next(old)
            assert n == 2 and page == pages[entry.key]
            new.append([3, " ".join(t.split()), page, dest])
    assert next(old, None) is None
    doc.set_toc(new, collapse=2)
    doc.set_metadata(
        {
            "title": "PC-X | Control under partial observation",
            "author": "Saif Malik",
            "subject": "Theorems T31 to T40, experiments EXP-X18 to EXP-X28, proofs, reviews and verification",
            "keywords": "PC-X, Perceptive Closure X, partial observation, guaranteed service, T31-T40, EXP-X18-X28",
            "creator": "ReportLab and Typst",
            "producer": "PC-X research volume",
            "creationDate": "D:20261220000000Z",
            "modDate": "D:20261220000000Z",
        }
    )
    catalog = doc.pdf_catalog()
    doc.xref_set_key(catalog, "PageMode", "/UseOutlines")
    doc.xref_set_key(catalog, "Lang", "(en)")
    doc.xref_set_key(catalog, "ViewerPreferences", "<</DisplayDocTitle true>>")
    ref = doc.embfile_add(
        attachment,
        archive,
        filename=attachment,
        ufilename=attachment,
        desc="Frozen research tree and original SHA-256 manifest",
    )
    doc.xref_set_key(ref, "Subtype", "/application#2Fzip")
    for prop in ["CreationDate", "ModDate"]:
        doc.xref_set_key(ref, "Params/" + prop, "(D:20261220000000Z)")
    doc.save(destination, garbage=4, deflate=True, use_objstms=1, no_new_id=True)
    doc.close()
    print("Saved", destination.name, len(new), "bookmarks", flush=True)


def sha(content):
    return hashlib.sha256(content).hexdigest()


def verify(output, expected, records, attachment, revision):
    """Use a second parser for the embedded archive and page index."""
    doc = pdf.open(output)
    reader = PdfReader(output)
    assert reader.metadata.author == "Saif Malik" and reader.metadata.title == doc.metadata["title"]
    assert (
        len(reader.pages) == len(doc) > 200
        and reader.pages[0].extract_text().find("Saif Malik") >= 0
    )
    names = doc.resolve_names()
    assert set(names) == set(expected)
    assert all(names[k]["page"] == p for k, p in expected.items())
    assert doc.embfile_names() == [attachment]
    raw = doc.embfile_get(attachment)
    assert reader.attachments[attachment] == [raw]
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.infolist()) == len(records)
        assert set(z.namelist()) == {"RESEARCH/T31-T40/" + k for k in records}
        for k, h in records.items():
            assert sha(z.read("RESEARCH/T31-T40/" + k)) == h, k
    assert all(1 <= t[2] <= len(doc) for t in doc.get_toc())
    internal = 0
    uris = set()
    texts = []
    root = output.parents[3]
    for j, p in enumerate(doc):
        tokens = p.get_text()
        texts.append(tokens)
        assert tokens.strip() and "\ufffd" not in tokens and "\0" not in tokens, j + 1
        if j > 0:
            assert p.get_text(clip=pdf.Rect(485, 790, 565, 836)).strip() == str(j + 1), (
                j + 1,
                "folio",
            )
        for l in p.get_links():
            if l["kind"] == pdf.LINK_URI:
                url = l["uri"]
                assert url.startswith(("https://", "http://", "mailto:")), url
                if revision + "/" in url:
                    target = unquote(url.split(revision + "/", 1)[1].split("#")[0])
                    assert (root / target).exists(), target
                uris.add(url)
            elif l["kind"] in (pdf.LINK_NAMED, pdf.LINK_GOTO):
                assert 0 <= l["page"] < len(doc), l
                if l.get("nameddest"):
                    assert l["page"] == expected[l["nameddest"]]
                internal += 1
            else:
                raise ValueError(l)
        # Bounds include the right edge outside the media box.
        for b in p.get_text("dict", clip=pdf.INFINITE_RECT())["blocks"]:
            for line in b.get("lines", []):
                for span in line["spans"]:
                    if not span["text"].strip():
                        continue
                    x0, y0, x1, y1 = span["bbox"]
                    assert (
                        x0 >= 37 and x1 <= p.rect.width - 37 and y0 >= 6 and y1 <= p.rect.height - 6
                    ), (j + 1, span)
        shot = p.get_pixmap(matrix=pdf.Matrix(0.6, 0.6), colorspace=pdf.csGRAY, alpha=False)
        assert min(shot.samples) < 140
    joined = "\n".join(texts)
    for n in range(31, 41):
        assert f"T{n}" in joined
        assert f"chT{n}" in names and f"chA{n}" in names
    for n in range(18, 29):
        assert f"EXP-X{n}" in joined and f"chX{n}" in names
    for token in (
        "7,680",
        "13,692",
        "138,384",
        "PASS X14 X16 X17",
        "PASS T40 Anchor Lean",
        "1,901,232",
    ):
        assert token in joined, token
    targets = {l["page"] for l in doc[2].get_links() if l["kind"] == pdf.LINK_GOTO}
    assert all(expected[k] in targets for k in names if k.startswith("ch"))
    report = {
        "file": output.name,
        "sha256": sha(output.read_bytes()),
        "revision": revision,
        "pages_rendered": len(doc),
        "bookmarks": len(doc.get_toc()),
        "chapters": sum(k.startswith("ch") for k in names),
        "sections": sum(k.startswith("d") for k in names),
        "internal_links_checked": internal,
        "unique_external_links": len(uris),
        "external_check": "URI scheme and existence of local source paths. No availability test of external websites.",
        "embedded_archive": attachment,
        "embedded_sha256": sha(raw),
        "embedded_files_compared": len(records),
        "comparison": "Every extracted file matched the original bytes by SHA-256, including ARTIFACTS.sha256.",
        "parsers": ["PyMuPDF", "pypdf"],
        "author": doc.metadata["author"],
    }
    print(json.dumps(report, indent=2))
    return report
