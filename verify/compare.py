#!/usr/bin/env python3
"""Optional exact comparison of the paper's coefficient table and the two code paths."""

import ast
import re
import sys
from pathlib import Path


def main():
    sys.dont_write_bytecode = True
    # Under python -I the script directory is not on sys.path; add it explicitly
    # so that the two sibling implementations are imported from this bundle.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import flint
    import crosscheck
    import verify

    if len(sys.argv) != 1:
        sys.exit("unexpected argument")
    if flint.__version__ != "0.9.0" or flint.__FLINT_VERSION__ != "3.6.0":
        sys.exit("FLINT version mismatch")
    flint.ctx.threads = 1
    paper = Path(__file__).resolve().parent.parent / "paper" / "levin-may-delay-two.tex"
    text = paper.read_text(encoding="utf-8")
    rows = re.findall(r"^([pqg][234]) = (\[.*\])$", text, re.M)
    data = {key: ast.literal_eval(value) for key, value in rows}
    if len(rows) != 9 or len(data) != 9:
        sys.exit("coefficient table missing or ambiguous")
    V = verify.polynomial()
    x, y, z, h, t = flint.fmpq_mpoly_ctx.get(["x", "y", "z", "h", "t"]).gens()
    expected = 0
    for degree in (2, 3, 4):
        monomials = [
            (degree - j - k, j, k) for k in range(degree + 1) for j in range(degree + 1 - k)
        ]
        vectors = [data[a + str(degree)] for a in "pqg"]
        for key, p, q, g in zip(monomials, *vectors, strict=True):
            i, j, k = key
            c = V[0][key]
            if c.x * 110000 != p or c.y * 110000 != q or V[1][key] * 1000 - g:
                sys.exit(f"main potential mismatch at {key}")
            expected += (p + t * q + 110 * h * g) * x**i * y**j * z**k
    if expected != crosscheck.potential(x, y, z, h, t):
        sys.exit("second potential mismatch")
    terms = crosscheck.expansion()
    count = len(terms)
    for n, block in enumerate(verify.drop(V, verify.MARGIN)):
        for key, coef in block.items():
            for m, v in enumerate((coef.x, coef.y)):
                w = v * 110000
                if terms.pop((*key, n, m), 0) != flint.fmpq(w.numerator, w.denominator):
                    sys.exit(f"expansion mismatch at {key}, h^{n}, A^{m}")
    if terms:
        sys.exit("unmatched terms")
    print(f"PASS. Paper table matches both potentials. All {count} nonzero terms agree.")


if __name__ == "__main__":
    main()
