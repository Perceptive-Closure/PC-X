# Building and checking the research volume

[Read the volume](../output/pdf/PC-X-T31-T40.pdf) · [Page index](pages.json) · [Release checks](verification.json) · [Scientific replay](../T31-T40/verification/README.md)

The edition uses the [frozen research tree](https://github.com/Perceptive-Closure/PC-X/tree/4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572/RESEARCH/T31-T40). The publisher compares the Git tree with that revision, checks the original manifest against the committed blob and verifies every listed file before assembly. It writes locally. It does not change the research files or contact GitHub.

## Verify the published PDF

Use a Git checkout with the campaign history. Run the following in PowerShell at the repository root. The release used 64-bit CPython 3.13.7 on Windows, with assertions enabled. For a digest check alone, compare `Get-FileHash RESEARCH/output/pdf/PC-X-T31-T40.pdf -Algorithm SHA256` with `sha256` in [verification.json](verification.json).

~~~powershell
python -m venv tmp/volume-env
$python = "tmp/volume-env/Scripts/python.exe"
& $python -m pip install -r RESEARCH/volume/requirements.txt
& $python -B -X utf8 RESEARCH/volume/book.py --verify
~~~

The verifier opens the PDF using PyMuPDF and pypdf. It checks the title and byline, compares the two readers’ extracted ZIPs, verifies all 521 member hashes and checks the published PDF digest. It renders each page, checks text bounds and page numbers, resolves internal links, tests the chapter index and checks the recorded page destinations. It checks the scheme of external links and the existence of the linked campaign paths. It does not test the uptime of third-party sites. These are publication checks. To reproduce the mathematical and experimental checks, follow the separate [verification instructions](../T31-T40/verification/README.md).

## Rebuild from the research records

The build uses Pandoc 3.9 from the binary wheel, Typst’s bundled fonts and Windows fonts including Georgia, Segoe UI, Segoe UI Symbol, Consolas and Cambria Math. Use the same environment as above. Run the verification first if you want to compare against the existing copy.

~~~powershell
& $python -B -X utf8 RESEARCH/volume/book.py
& $python -B -X utf8 RESEARCH/volume/book.py --verify
~~~

A rebuild replaces the PDF, `pages.json` and `verification.json`. Intermediates go to `tmp/pdfs/`. Font or toolchain changes may change pagination and the PDF hash. Check the diff before accepting a rebuild.

- [book.py](book.py) selects and orders the articles, parses the sources, applies documented corrections and constructs the ZIP. The ZIP always contains the unedited source files.
- [front.py](front.py) draws the five introductory pages. The X28 chart is computed from enrolled observations.
- [layout.py](layout.py) and [design.typ](design.typ) handle body text, equations, tables and links.
- [publish.py](publish.py) merges the two parts, creates bookmarks and attachment metadata, and runs the checks.

## Editorial treatment

Each chapter presents the decision before the initial conjecture. Earlier objections and superseded approaches remain available in the review chapters. The print text clarifies the [T38 fixed-mode hypothesis](../T31-T40/theorems/T38/DISPOSITION.md), the [T40 use of earlier answers and limits of the availability example](../T31-T40/theorems/T40/SCOPE-v1.1.md), the [upgrade price](../T31-T40/theorems/T40/SCOPE-v1.2.md) and the [X27 attribution of the observed read costs](../T31-T40/experiments/EXP-X27/CORRECTIONS.md). In the finite arithmetic note for T40.R4, the worst cost is at least the expected lower bound. Equality is possible. The section links and attached files preserve the original language.

The printed archive includes the closing suite and selected replay logs. All intermediate logs, raw data, job definitions, implementations and formal proofs are available in the attachment and in the Git tree. The earlier 87 entries and 17 experiments have index entries with source references. Their original source packages remain in the earlier revisions.
