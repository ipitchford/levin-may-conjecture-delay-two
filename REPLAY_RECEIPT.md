# Release replay

The frozen candidate package (29 files plus its `SHA256SUMS`) was replayed once, from a fresh extraction of a ZIP of
those files, before the release was assembled. The released files differ from the replayed bytes only as follows: the DOI
and version were added to the date line of `paper/levin-may-delay-two.tex`, and `paper/levin-may-delay-two.pdf` was
rebuilt from that source with `latexmk -norc -pdf -halt-on-error` (14 pages; every label keeps its number and page; the
bibliography file is byte-identical); the DOI and links to the release records were added to `README.md` and
`AI_INDEX.md`; `SHA256SUMS` was regenerated and now lists every file except itself. Added: this receipt,
`RESEARCH_GATES.json`, `CITATION.cff`, `.zenodo.json` and `.github/workflows/verify.yml` (records CC0-1.0; workflow MIT).
No code and no expected output changed: every `.py`, `.sh` and `verify/expected/` file is byte-identical to the replayed
one, and the coefficient table that `compare.py` reads from the LaTeX source is unchanged.

- Replayed ZIP: SHA-256 `9f590c96c0ebf2d156a05a409b760943455b08b3308a4030a742d9a81a7030e9`.
- Started 2026-12-22T10:23:35Z; ended 2026-12-22T10:23:40Z (UTC).
- Machine: Apple M2 8 cores, 16 GB; one thread.
- Interpreter: the default of `verify/verify.sh`, `uv run -q --no-project --python 3.14 --with python-flint==0.9.0 --with mpmath==1.3.0 python`
  (uv 0.10.4 (Homebrew 2026-02-17)), resolving to CPython 3.14.7 with python-flint 0.9.0 (FLINT 3.6.0).

## Results

1. `SHA256SUMS` matched all 29 listed files before the run.
2. `bash verify/verify.sh full` exited 0 and ended with `PASS. All full checks reproduced their expected output.` The
   script runs `verify.py`, `controls.py`, `radial.py`, `crosscheck.py` and `compare.py` with `python -I -B -O` and
   compares each output exactly with `verify/expected/`: `verify.py` certified 816 coefficient grids (2,750 leaves),
   `crosscheck.py` reproduced the 2,750 leaves at both root-enclosure endpoints, all six negative controls were
   rejected, the paper's coefficient table matched both programs in all 1,402 nonzero terms, and the supplementary
   sign check of Proposition 8.1 passed. Peak resident memory 34 MB.
3. No Python file contains an `assert` statement (9 files scanned), so no check can be disabled by `python -O`.
4. The LaTeX source was rebuilt on a separate extraction (pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)); the rebuilt PDF has 14 pages, its text equals
   the text of the shipped candidate PDF, and the rebuilt bibliography equals the shipped `.bbl`.
5. The run changed no shipped file.

The floating-point illustrations in `illustrations/` and `paper/figures/make_figure.py` are not part of the proof and
were not rerun. Wall times depend on the machine and its load and are not part of any comparison.

## Other runs

- Research CI on GitHub (ubuntu-24.04, CPython 3.14.7) checks `SHA256SUMS` and runs `bash verify/verify.sh quick`
  (the standard-library programs `verify.py`, `controls.py` and `radial.py`, outputs compared exactly); see the
  repository's Actions page.

This is a replay by the producer, not an independent reproduction.
