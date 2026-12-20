"""Combine the original front matter, the typeset body and a byte-identical evidence ZIP."""

import csv
import hashlib
import io
import json
import posixpath
import re
import zipfile
from urllib.parse import unquote

import pymupdf as pdf
from chapters import PARTS
from front import make
from pypdf import PdfReader

FRONT_TITLES = [
    "Foundations of Solvability",
    "When does a shared solution exist?",
    "Contents",
    "A certificate for four tolerance bands",
    "How much can the record cost?",
]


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
        title = ch.key + "   /   " + " ".join(t.split())
        new.append([2, title, page, dest])
        for entry in ch.items:
            n, t, page, dest = next(old)
            assert n == 2 and page == pages[entry.key]
            new.append([3, " ".join(t.split()), page, dest])
    assert next(old, None) is None
    doc.set_toc(new, collapse=2)
    doc.set_metadata(
        {
            "title": "PC-X | Foundations of Solvability",
            "author": "Saif Malik",
            "subject": "Theorems, proofs, counterexamples and verification of the PC-X solvability investigation",
            "keywords": "PC-X, Perceptive Closure X, solvability, common answer, composition, computability, tolerance bands",
            "creator": "ReportLab and Typst",
            "producer": "PC-X research volume",
            "creationDate": "D:20261221000000Z",
            "modDate": "D:20261221000000Z",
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
        doc.xref_set_key(ref, "Params/" + prop, "(D:20261221000000Z)")
    doc.save(destination, garbage=4, deflate=True, use_objstms=1, no_new_id=True)
    doc.close()
    print("Saved", destination.name, len(new), "bookmarks", flush=True)


def sha(content):
    return hashlib.sha256(content).hexdigest()


def verify(output, expected, records, attachment, revision, section_ids):
    """Use a second parser for the embedded archive and page index."""
    doc = pdf.open(output)
    reader = PdfReader(output)
    assert (
        reader.metadata.author == "Saif Malik"
        and reader.metadata.title == doc.metadata["title"]
    )
    assert (
        len(reader.pages) == len(doc) > 80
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
        assert set(z.namelist()) == {"SOLVABILITY-BASIS/" + k for k in records}
        for k, h in records.items():
            assert sha(z.read("SOLVABILITY-BASIS/" + k)) == h, k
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
            assert p.get_text(clip=pdf.Rect(485, 790, 565, 836)).strip() == str(
                j + 1
            ), (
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
                        x0 >= 37
                        and x1 <= p.rect.width - 37
                        and y0 >= 6
                        and y1 <= p.rect.height - 6
                    ), (j + 1, span)
        assert not any(
            char[1] == 0 and char[0] > 32
            for span in p.get_texttrace()
            for char in span["chars"]
        ), (j + 1, "missing glyph")
        shot = p.get_pixmap(
            matrix=pdf.Matrix(0.6, 0.6), colorspace=pdf.csGRAY, alpha=False
        )
        assert min(shot.samples) < 140
    joined = "\n".join(texts)
    for token in (
        "C3q",
        "C5p",
        "AE2",
        "Bstop",
        "N24",
        "14,004",
        "229,376",
        "PASS replay full",
        "PASS manifest 124",
        "PASS C5 independent",
        "Limits.bandExact",
        "T40.v0",
    ):
        assert token in joined, token
    assert sha(raw) == sha(
        (root / "RESEARCH/SOLVABILITY-BASIS" / attachment).read_bytes()
    )
    targets = {l["page"] for l in doc[2].get_links() if l["kind"] == pdf.LINK_GOTO}
    assert all(expected[k] in targets for k in names if k.startswith("ch"))
    source = root / "RESEARCH/SOLVABILITY-BASIS"
    with (source / "results/decisions.psv").open(encoding="utf8") as inp:
        decisions = list(csv.DictReader(inp, delimiter="|"))
    with (source / "results/failures.csv").open(encoding="utf8") as inp:
        failures = list(csv.DictReader(inp))
    begin, end = expected["ch02"], expected["ch03"]
    index = "\n".join(texts[begin:end])
    expected_links = []
    for x in decisions:
        assert x["ID"] + " / " + x["domain"] in index, x["ID"]
        expected_links.extend(
            section_ids[x[field]]
            for field in ("proof", "attack", "verification", "priority")
        )
    for x in failures:
        assert x["id"] + " / " in index, x["id"]
        expected_links.append(section_ids[posixpath.normpath("results/" + x["source"])])
    actual_links = [
        l["nameddest"]
        for j in range(begin, end)
        for l in doc[j].get_links()
        if l.get("nameddest", "").startswith("d")
    ]
    assert actual_links == expected_links and len(actual_links) == 152
    inherited = "\n".join(texts[expected["ch17"] : expected["ch18"]])
    assert re.findall(r"(?m)^(\d{3}) / ", inherited) == [
        f"{n:03}" for n in range(1, 216)
    ]
    studies = "\n".join(texts[expected["ch18"] : expected["ch19"]])
    assert all(f"EXP-X{n:02} / " in studies for n in range(1, 29))
    report = {
        "file": output.name,
        "sha256": sha(output.read_bytes()),
        "revision": revision,
        "pages_rendered": len(doc),
        "bookmarks": len(doc.get_toc()),
        "chapters": sum(k.startswith("ch") for k in names),
        "sections": sum(k.startswith("d") for k in names),
        "internal_links_checked": internal,
        "decisions_indexed": len(decisions),
        "adverse_cases_indexed": len(failures),
        "index_destinations_matched_in_order": len(actual_links),
        "inherited_records_indexed": 215,
        "earlier_studies_indexed": 28,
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
