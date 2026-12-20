# Building and checking Foundations of Solvability

[Research volume](../output/pdf/PC-X-Foundations-of-Solvability.pdf) · [Page destinations](pages.json) · [PDF verification](verification.json) · [Campaign replay](release-replay.log)

The publication uses [the preserved source tree](https://github.com/Perceptive-Closure/PC-X/tree/6d140a39d195d004ee30af7e25cc7eaf48649dd0/RESEARCH/SOLVABILITY-BASIS). The build verifies the Git tree and the 124 entries of the original manifest, then compares all 125 members of the original ZIP, including the manifest. The ZIP travels unchanged inside the PDF.

## Verify the PDF

Run these commands in PowerShell from the root of a Git checkout with the campaign history. The publication environment used Windows x64, CPython 3.13.7 and the packages in [requirements.txt](requirements.txt). Leave Python assertions enabled.

~~~powershell
python -m venv tmp/solvability-env
$python = "tmp/solvability-env/Scripts/python.exe"
& $python -m pip install -r RESEARCH/solvability-volume/requirements.txt
& $python -B -X utf8 RESEARCH/solvability-volume/book.py --verify
~~~

[The verifier](publish.py) compares the PDF digest and publication metrics with the saved report. It reads the title and author, checks all page numbers and internal links, renders every page and tests text bounds and missing glyphs. It checks each proof, challenge, verification and priority link in decision order, followed by the source link for every adverse case. It checks the indexes for 215 earlier records and 28 earlier studies. PyMuPDF and pypdf independently extract the attached archive. External link checks cover URI schemes and repository paths. Third-party website availability is outside this check.

## Rebuild locally

Use the same environment, with Georgia, Segoe UI, Consolas and the Windows mathematical and symbol fonts installed. [The build](book.py) uses the Pandoc binary packaged with pypandoc_binary and the Python Typst compiler. It writes intermediate files to `tmp/pdfs/solvability` and replaces the local volume, page map and PDF verification report. Differences in fonts or environments can change pagination and hashes. Two full builds in the publication environment produced the same PDF bytes.

~~~powershell
& $python -B -X utf8 RESEARCH/solvability-volume/book.py
& $python -B -X utf8 RESEARCH/solvability-volume/book.py --verify
~~~

## Research replay

The scientific replay is separate. Follow the [original environment and coverage notes](../SOLVABILITY-BASIS/verification/README.md). Use a full Git checkout with the [pinned revisions](../SOLVABILITY-BASIS/sources/pins.json), including the separate `codex/exp-x16` branch, and install Lean 4.21.0 before starting.

~~~powershell
python -I -B -X utf8 RESEARCH/SOLVABILITY-BASIS/verification/replay.py
~~~

The [release run](release-replay.log) reproduced the [complete run](../SOLVABILITY-BASIS/verification/complete.log) through the historical suite. After packaging, the final checks confirmed the manifest and archive. The original investigator’s search for T0 depended on local historical materials. Its recorded result remains unresolved.

## Editorial scope

[The chapter catalogue](chapters.py) requires coverage of every campaign Markdown document except the execution brief, both Lean source files and the archived logs. The execution brief is preserved with the original research kit in the ZIP. The opening pages illustrate sealed case E and the later fixed-tariff example. The 32 decisions and 24 adverse cases link to the corresponding arguments. The print register draws from the three inherited inventories and joins the adverse tests and prior-work comparisons by identifier. Source tables, dependency maps, raw results, code and protocol locks remain available in the attachment.

Earlier opinions and tentative statements remain visible for comparison. The [final decisions](../SOLVABILITY-BASIS/results/decisions.psv) and [scope clarifications](../SOLVABILITY-BASIS/results/clarifications.md) govern their interpretation. References to a local investigation describe its status before this publication.
