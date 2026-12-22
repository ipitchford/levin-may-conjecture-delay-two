# Guide to the research package

This package proves the Levin–May conjecture for the delayed Ricker map with delay two:
for x(n+1) = x(n) exp(alpha - x(n-2)) with positive initial data and
0 < alpha <= (sqrt5 - 1)/2, the critical value included, every solution converges to alpha
and the equilibrium is Lyapunov stable; for larger alpha the equilibrium is unstable. So
global asymptotic stability holds exactly on (0, (sqrt5 - 1)/2]. The proof is
computer-assisted and has not been peer reviewed or formalised.

Version 0.1.0-candidate, doi:[10.5281/zenodo.25522565](https://doi.org/10.5281/zenodo.25522565). Release records: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md) (what was replayed), [RESEARCH_GATES.json](RESEARCH_GATES.json) (dated prior-art searches and open limitations), [CITATION.cff](CITATION.cff). [SHA256SUMS](SHA256SUMS) lists every file of the release except itself.

## Where to start

- [The paper (PDF)](paper/levin-may-delay-two.pdf), with [LaTeX source](paper/levin-may-delay-two.tex) and [bibliography](paper/refs.bib). Theorem 1.1 is the main result; Table 1 lists every claim; Table 2 is the notation.
- [CLAIM_BINDING.md](CLAIM_BINDING.md) maps each claim (C1–C7) to its theorem, lemma or proposition number in the final build and to the program that checks it.
- [README.md](README.md) gives the one-command replay and measured times; [ENVIRONMENT.md](ENVIRONMENT.md) gives versions.

## Structure of the proof (paper section numbers)

1. Section 2, Lemma 2.2: in logarithmic coordinates y = log(x/alpha), every orbit with 1/3 <= alpha <= alpha* eventually stays in the box [-7/5, 3/4]^3 (or converges to 0 anyway, Lemma 2.1).
2. Section 3, Lemma 3.1: the explicit quartic V_h (Section 4, coefficient table, with parameter coordinate h = (alpha* - alpha)/(alpha* - 1/3)) satisfies V_h(X) - V_h(F(X)) >= (S^2 + hS)/1000 on the box, S = |X|^2. Propositions 3.2 and 3.3 deduce convergence and Lyapunov stability with an explicit neighbourhood.
3. Section 5: Lemma 5.1 bounds the Taylor remainder after degree 24 by r^4/50000; Proposition 5.2 states what the exact Bernstein certificate establishes (816 coefficient grids, 12 identically nonnegative cases from identity (4.2), 2,750 leaves).
4. Section 6: Proposition 6.1 (0 < alpha <= 1/3, by hand) and Proposition 6.2 (linear stability below alpha*, instability above by an invariant cone).
5. Section 7 assembles Theorem 1.1. Section 8 (Proposition 8.1) is a supplementary first-Lyapunov-coefficient computation, not used in the proof.

## Verification programs

- [verify/verify.py](verify/verify.py): the primary certificate, standard library only, exact rationals with the golden-ratio conjugate handled symbolically.
- [verify/crosscheck.py](verify/crosscheck.py): second implementation (python-flint), different polynomial encoding and projective positivity test.
- [verify/compare.py](verify/compare.py): reads the coefficient table from the paper source and checks it against both programs, coefficient by coefficient.
- [verify/controls.py](verify/controls.py): six negative controls that must fail.
- [verify/radial.py](verify/radial.py): supplementary exact identity for Proposition 8.1.
- [verify/verify.sh](verify/verify.sh) runs them and diffs against [verify/expected/](verify/expected/).

## Illustrations (numerical, not proof)

- [illustrations/indep_decrease.py](illustrations/indep_decrease.py), [illustrations/check_threshold.py](illustrations/check_threshold.py), [illustrations/critical_decay.py](illustrations/critical_decay.py); [paper/figures/make_figure.py](paper/figures/make_figure.py) draws Figure 1.

## Scope and limits

Not peer reviewed; not formalised; produced with AI assistance and checked internally (exact certificate, second implementation, negative controls, adversarial review by a separate AI model). Delay d >= 3 is not addressed. No convergence rate is proved at the critical value. No priority claim is made; related unpublished work by J. Dudás (talk abstracts, 2016 and 2018) is discussed in Section 9 of the paper. Licences: [LICENSE.md](LICENSE.md).
