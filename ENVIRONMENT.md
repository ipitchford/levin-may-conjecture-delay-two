# Environment

## Reference run of the certificate

- Machine: Apple M2, macOS 27.3 (build 26C62), one thread (`OMP_NUM_THREADS=1`).
- Interpreter command: `uv run -q --no-project --python 3.14 --with python-flint==0.9.0 --with mpmath==1.3.0 python -I -B -O <script>` (uv 0.10.4).
- CPython 3.14.7.
- python-flint 0.9.0 linked to FLINT 3.6.0 (only `crosscheck.py` and `compare.py`; both refuse other versions). Pinned in [verify/requirements.txt](verify/requirements.txt).
- `verify.py`, `controls.py` and `radial.py` use only the Python standard library (integers, `fractions`, `math`) and need Python >= 3.10.
- No network, input data, writable cache, random seed, solver or precomputed subdivision file is used by any proof-carrying program. All inputs are embedded in the programs, except that `compare.py` reads the coefficient table from `paper/levin-may-delay-two.tex`.
- Measured: `bash verify/verify.sh full` 4.3 s wall, 36 MB peak resident memory.

Plain `python3` on the reference machine is a wrapper that refuses to run scripts, hence the explicit `uv run` command; any real CPython >= 3.10 runs the standard-library checks.

## Outputs

Exact outputs are compared exactly (no tolerances): the programs print only counts, exact rational enclosures and PASS/FAIL lines, no timings and no floating-point values. Expected outputs are in [verify/expected/](verify/expected/). `verify.sh` prints wall times on its own `ok` lines; these are not part of the compared outputs.

## Illustrations and figure (not part of the proof)

- `illustrations/*.py`: CPython 3.14.7, NumPy 2.4.4, mpmath 1.3.0, double precision or mpmath multiprecision as stated in each file header. Their printed numbers are floating-point and may differ in the last digits across platforms.
- `paper/figures/make_figure.py`: matplotlib 3.10.8 with STIX fonts.

## Typesetting

The PDF was built with `latexmk -pdf -halt-on-error` (pdfTeX, TeX Live via TinyTeX) and BibTeX with `plainnat`. Typesetting tools are not needed to verify the proof.
