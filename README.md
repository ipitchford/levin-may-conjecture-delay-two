# Local stability implies global stability for the delayed Ricker map with delay two

In 1976 Levin and May asked whether, for the delayed Ricker population model
x(n+1) = x(n) exp(alpha - x(n-d)), the positive equilibrium attracts every positive
solution whenever it is locally stable. This package proves the case d = 2: for every
0 < alpha <= alpha* = (sqrt5 - 1)/2 and every positive initial triple, the solution of
x(n+1) = x(n) exp(alpha - x(n-2)) converges to alpha, and the equilibrium is Lyapunov
stable; for alpha > alpha* it is unstable. The critical value alpha* itself is included.
Previously published global-stability bounds for d = 2 reached alpha < 5/9.

[Read the paper (PDF)](paper/levin-may-delay-two.pdf) or [its LaTeX source](paper/levin-may-delay-two.tex).

The proof is computer-assisted. A hand argument traps every orbit, in logarithmic
coordinates, in the box [-7/5, 3/4]^3. One explicit quartic polynomial V_h is then shown
to decrease strictly along the map on that box for the whole parameter range
[1/3, alpha*]; this inequality (Lemma 3.1) is reduced, with a proved Taylor-remainder
bound, to the positivity of finitely many polynomials, which is certified in exact
rational arithmetic by Bernstein expansion and de Casteljau subdivision on 2,750
rectangles. Small parameters 0 < alpha <= 1/3 are handled by hand.

## Status and assurance

- Produced with AI assistance. Checked internally by an exact certificate, a second
  implementation with a different encoding and positivity test, an exact comparison of
  the paper's coefficient table with both programs, six negative controls that must
  fail, a floating-point sampling check, and an adversarial review by a separate AI
  model (verdict: correct, with two fixable presentation gaps, both fixed).
- Not peer reviewed. Not formalised in a proof assistant. The two implementations share
  the mathematical reduction and were prepared in the same investigation.
- No priority claim. A related unpublished attack by the Szeged group (talk abstracts,
  CSM 2016 and 2018) is described in Section 9 of the paper.
- Delay d >= 3 is not addressed.

## Reproduce the certificate

Run from the package root. The default interpreter command is
`uv run -q --no-project --python 3.14 --with python-flint==0.9.0 --with mpmath==1.3.0 python`
(uv fetches CPython 3.14 and the pinned packages; mpmath is needed only for the illustrations).

```sh
bash verify/verify.sh full
```

This runs, with `-I -B -O`, and diffs each output against [verify/expected/](verify/expected/):

| Program | What it checks | Needs | Time on reference machine |
|---|---|---|---|
| [verify/verify.py](verify/verify.py) | Box barriers, Taylor tail, exact cancellation (4.2), all 816 Bernstein grids (2,750 leaves) | Python >= 3.10 standard library | about 2 s |
| [verify/controls.py](verify/controls.py) | Six deliberately broken inputs are rejected with the right diagnostic | standard library | under 1 s |
| [verify/radial.py](verify/radial.py) | Supplementary first Lyapunov coefficient (Proposition 8.1) | standard library | under 1 s |
| [verify/crosscheck.py](verify/crosscheck.py) | Second implementation of the certificate | python-flint 0.9.0 (FLINT 3.6.0) | about 2 s |
| [verify/compare.py](verify/compare.py) | Paper table = both programs' polynomial; 1,402 expansion coefficients agree | python-flint 0.9.0 | under 1 s |

The whole `full` replay took 4.3 s wall time and 36 MB peak memory on an Apple M2
(macOS 27.3, CPython 3.14.7, one thread). The standard-library checks alone:
`bash verify/verify.sh quick`, or with any Python >= 3.10, for example
`PYTHON=python3.12 bash verify/verify.sh quick`. Each program can also be run directly,
e.g. `python3 -I -B -O verify/verify.py`; success is exit status 0 and a final line
beginning `PASS`. A single negative control: `python3 -I -B -O verify/verify.py --fault above`
(must exit 1).

## Numerical illustrations (not part of the proof)

[illustrations/](illustrations/) contains floating-point scripts: `indep_decrease.py`
samples the decrease inequality at 200,000 points from the paper's coefficient table;
`check_threshold.py` recomputes the local-stability thresholds and runs a random-start
sweep; `critical_decay.py` iterates two orbits at alpha* for two million steps. Run them
with the same `uv run` command plus `--with numpy==2.4.4`; measured wall times on the
reference machine were 141 s, 29 s and 22 s respectively (smallest sampled ratio
(drop - margin)/S^2 = 0.00296 > 0). Figure 1 is drawn by
[paper/figures/make_figure.py](paper/figures/make_figure.py) (matplotlib 3.10.8).

## Files

[AI_INDEX.md](AI_INDEX.md) guides the package; [CLAIM_BINDING.md](CLAIM_BINDING.md) maps
every claim to its theorem number and program; [ENVIRONMENT.md](ENVIRONMENT.md) records
versions; [SHA256SUMS](SHA256SUMS) lists file digests (`shasum -a 256 -c SHA256SUMS`).

## Licence

Text, figures and data: CC0-1.0. Code: MIT ([licences/MIT.txt](licences/MIT.txt)).
Fonts embedded in the PDFs keep their own licences; see [LICENSE.md](LICENSE.md).
Author: Anonymous (Evidence Press).

Version 0.1.0-candidate · doi:[10.5281/zenodo.25522565](https://doi.org/10.5281/zenodo.25522565) · release records: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [RESEARCH_GATES.json](RESEARCH_GATES.json), [CITATION.cff](CITATION.cff)
