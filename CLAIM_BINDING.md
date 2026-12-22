# Claim binding

Numbers are taken from the final LaTeX build (`paper/levin-may-delay-two.aux`) of
[paper/levin-may-delay-two.tex](paper/levin-may-delay-two.tex). Commands assume the
repository root as working directory; see [README.md](README.md) for the interpreter.

| Claim (Table 1) | Paper location | Status | Evidence |
|---|---|---|---|
| Main result: global asymptotic stability exactly for 0 < alpha <= (sqrt5-1)/2 | Theorem 1.1, assembled in Section 7 | Proved (computer-assisted) | Combines the rows below |
| C1. Global convergence for 0 < alpha <= 1/3 | Proposition 6.1 (uses Lemma 2.1) | Proved by hand | Paper only |
| C2. Absorbing box [-7/5, 3/4]^3 for 1/3 <= alpha <= alpha* | Lemma 2.2, inequalities (2.2) | Proved by hand; the two rational inequalities (2.2) and e^{28/5} < 300 are checked exactly | [verify/verify.py](verify/verify.py) `check_box` (Section 5.1) |
| C3. Decrease inequality (3.1) for V_h on the box, all h in [0,1] | Lemma 3.1; reduction in Lemma 5.1 and (5.1); certificate statement Proposition 5.2 | Computer-assisted, exact rational arithmetic | [verify/verify.py](verify/verify.py) (`tail_bound`, `drop`, `check_faces`): 816 grids, 12 analytic cases, 2,750 leaves, max depth 12. Second implementation [verify/crosscheck.py](verify/crosscheck.py) (Section 5.4). Table check [verify/compare.py](verify/compare.py) reads the coefficient table of Section 4 from the .tex file. Negative controls [verify/controls.py](verify/controls.py) (Section 5.5) |
| Exact cancellation (4.2) at the critical parameter | Section 4, identity (4.2) | Checked exactly | `verify.py` `drop` ("critical quadratic identity", "critical cubic identity"); `crosscheck.py` ("critical identity") |
| C4. Global convergence for 1/3 <= alpha <= alpha* | Proposition 3.2 | Proved by hand from C2 and C3 | Paper only |
| C5. Lyapunov stability for 0 < alpha <= alpha*; explicit neighbourhood |log(x_j/alpha)| <= 10^-3 for 1/3 <= alpha <= alpha* | Proposition 3.3 and Proposition 6.2 | Proved by hand from C2, C3 and linearisation | Coefficient-norm bound < 11 checked in `verify.py` `tail_bound` |
| C6. Instability for alpha > alpha* | Proposition 6.2 | Proved by hand (invariant cone) | Paper only |
| C7 (supplementary, not used in the proof). First Lyapunov coefficient (3A-8)/44 < 0 at alpha*, and Re(c/z) < 0 for 1/2 <= s <= 31/50 | Section 8, Proposition 8.1 | Exact identity by interpolation at 41 integer points | [verify/radial.py](verify/radial.py) |
| Figure 1 | Figure 1 | Numerical illustration, not proof | [paper/figures/make_figure.py](paper/figures/make_figure.py) |
| Numerical sanity checks | Section 11 item (v) | Illustration, not proof | [illustrations/](illustrations/) |

Reference outputs for every proof-carrying program are in [verify/expected/](verify/expected/).
