# Four Gaps · Publication and replay

[Complete volume](../output/pdf/PC-X-Four-Gaps.pdf) · [Verification and hashes](verification.json) · [Page destinations](pages.json) · [Campaign directory](../SOLVABILITY-FOUR-GAPS/)

This volume names Saif Malik on its title page and in the PDF metadata. The [research snapshot](https://github.com/Perceptive-Closure/PC-X/tree/1f95232a8ef703bd7e4e390b3d3a666cfdf4ffb8/RESEARCH/SOLVABILITY-FOUR-GAPS) supplies the text, data and internal references. The [first campaign](../solvability-volume/) supplies the shared typesetting functions and design.

## Original evidence and the portable tree

The original [ZIP](../PC-X-Four-Gaps-Local.zip) has SHA-256 `af4bc2ff47e95e08b60bd0d2aa9e153bf5e089d392f926c1c9d2d9997804d543`. It includes 422 files plus their manifest. Its bytes are also embedded in the PDF. Some PDF viewers hide attachments. In that case the ZIP on this branch provides the same data.

Windows reserves the name `aux`. Use the checkout for direct work on Windows. It names the four original supplementary files under `supplement/` and adjusts the associated links, job paths, publication notes and manifest. The published history check accepts descendants of the original 5b6b496 commit so that it runs from the new branch. The original ZIP expects that exact commit for historical comparisons. All 11 files with byte differences after path mapping are enumerated in [verification.json](verification.json). The two raw experimental outputs, all four sets of mathematical reviews and the original protocol locks remain available in the archive. The verification script rejects any additional differences.

## Check the publication

Use a full Git checkout with the original branches available locally. Run the following PowerShell commands at its root. The publication environment used Windows x64, CPython 3.13.7, Georgia, Segoe UI, Consolas and the system mathematical fonts.

~~~powershell
python -m venv tmp/four-gaps-env
$python = "tmp/four-gaps-env/Scripts/python.exe"
& $python -m pip install -r RESEARCH/four-gaps-volume/requirements.txt
& $python -B -X utf8 RESEARCH/four-gaps-volume/build.py --verify
~~~

The verifier renders every page, checks the page numbers, text bounds, missing glyphs and internal destinations, and independently extracts the evidence with PyMuPDF and pypdf. It verifies all 190 index links, all 271 inherited record headings and every member of the attached archive. Repository source links are checked against local paths. External website availability is outside the verification scope.

## Rebuild the volume

~~~powershell
& $python -B -X utf8 RESEARCH/four-gaps-volume/build.py
~~~

[ReportLab](front.py) draws the cover, reading guide, linked contents and worked example. The [builder](build.py) uses Pandoc and Typst to typeset the mathematical body, then adds bookmarks and the attachment. Intermediate files are written to `tmp/pdfs/four-gaps`. Rebuilding replaces the local PDF, page map and publication checks. Two builds on the publication machine yielded identical PDF bytes. Different fonts or compiler versions can affect pagination.

The printed chapters include the main results, all 38 adjudication entries, initial and final arguments, counterexamples, source comparisons, independent reviews and the historical matrix. For manuscript readings with the same printed parent statement, a page reference leads to its first occurrence. Earlier conjectures are preserved in context. The final decisions and their corrected hypotheses govern interpretation. The original kit, machine-readable tables, exact test outputs and detailed execution logs travel in the attachment.

## Replay the mathematics

With Git history including the separate EXP-X16 revision, Python 3.13 and Lean 4.21.0 installed, run the command below from the project root. Leave Python assertions enabled.

~~~powershell
python -I -B -X utf8 RESEARCH/SOLVABILITY-FOUR-GAPS/replay.py --history
~~~

Omit `--history` for the package checks alone. The [original run](original-replay.log) and [portable release run](release-replay.log) both passed. They cover the seven new blocks, eight new Lean declarations and selected historical checks. See [scope and exclusions](../SOLVABILITY-FOUR-GAPS/VERIFICATION.md) before interpreting these results. A coverage check does not prove a theorem, establish novelty or resolve an open case.
