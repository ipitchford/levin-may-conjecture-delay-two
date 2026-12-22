#!/usr/bin/env python3
"""Separate implementation of the finite sign check by projective substitutions."""

from functools import cache
from math import factorial
from itertools import product
import flint
from flint import fmpq as Q, fmpq_mat as Matrix, fmpq_mpoly_ctx, fmpq_poly
import sys


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def potential(x, y, z, h, t):
    # 110000 times V. t represents the golden-ratio conjugate (sqrt(5)-1)/2.
    two = (116270 - 110000 * t) * x**2 + (97460 * t - 31350) * x * y + (128810 - 103730 * t) * y**2
    two += (18810 * t - 91190) * x * z + (103730 * t - 135080) * y * z + 110000 * z**2
    three = (
        (32451 - 11653 * t) * (x**3 + y**3)
        + (96596 * t - 71042) * x**2 * y
        + (3005 * t - 15285) * x * y**2
        + (12280 + 15285 * t) * x**2 * z
        + (123274 - 83192 * t) * x * y * z
        + (111881 * t - 58762) * y**2 * z
        - (81678 + 20041 * t) * x * z**2
        + (26311 - 100228 * t) * y * z**2
        + (35953 + 56751 * t) * z**3
    )
    four = (
        33 * x**4
        + 7 * x**3 * y
        + 22 * x**2 * y**2
        + 59 * y**4
        + (60 * x**3 - 178 * x * x * y - 222 * x * y * y) * z
        + (240 * x * x + 483 * x * y + 195 * y * y) * z * z
        - (466 * x + 298 * y) * z**3
        + 278 * z**4
    )
    change = (
        -36 * x * x
        - 34 * x * y
        - 81 * y * y
        + 61 * z * z
        - 18 * x**3
        - 47 * y**3
        - 3 * y * y * z
        - 7 * x**3 * y
        + 27 * z**4
    )
    return two + three + 110 * (four + h * change)


def expansion():
    ring = fmpq_mpoly_ctx.get(["x", "y", "z", "h", "t"])
    x, y, z, h, t = ring.gens()
    divisor = t * t + t - 1
    a = (1 - h) * t + h * Q(1, 3)
    series = sum(x**i * Q(1, factorial(i)) for i in range(1, 25))
    S = x * x + y * y + z * z
    P = (
        potential(x, y, z, h, t) - potential(y, z, z - a * series, h, t) - 110 * S * (S + h)
    ) % divisor
    terms = {}
    low = ring.constant(0)
    for key, c in P.terms():
        i, j, k, b, d = key
        n = i + j + k
        if n > 24:
            continue
        check(2 <= n and b <= 5 and d <= 1 and j <= 4 and k <= 4, "unexpected degree")
        terms[key] = c
        if b == 0 and n < 4:
            low += ring.from_dict({key: c})
    check((low - 6270 * (x - (1 + t) * y + z) ** 2) % divisor == 0, "critical identity")
    return terms


@cache
def transform(n, lo, hi):
    # Columns of (lo+hi*X)^j (1+X)^(n-j), from cleared substitution.
    e = fmpq_poly([lo, hi])
    f = fmpq_poly([1, 1])
    cols = [e**j * f ** (n - j) for j in range(n + 1)]
    return Matrix([[p[i] for p in cols] for i in range(n + 1)])


def certify(C, x, y, depth=0):
    rows = transform(C.nrows() - 1, *x)
    cols = transform(C.ncols() - 1, *y)
    m = rows * C * cols.transpose()
    if all(c > 0 for c in m.entries()):
        return 1
    check(depth < 32, "unresolved projective coefficients")
    mid = (x[0] + x[1]) / 2
    return sum(
        certify(C.transpose(), y, interval, depth + 1) for interval in [(x[0], mid), (mid, x[1])]
    )


def evaluate(terms, t, box):
    count = leaves = 0
    # t substituted AFTER reducing modulo t^2+t-1. Check both ends of its enclosure.
    for axis, side in product(range(3), box):
        i, j = [k for k in range(3) if k != axis]
        rows = 5 if axis == 0 else 25
        width = rows * 5
        arr = Matrix(6 * 23, width)
        for key, c in terms.items():
            deg = sum(key[:3]) - 2
            slot = (key[3] * 23 + deg, 5 * key[i] + key[j])
            arr[slot] += c * t ** key[4] * side ** key[axis]
        arr[2, 0] -= Q(110000, 50000)
        flat = Matrix(6, 23 * width, arr.entries())
        by_h = transform(5, 0, 1) * flat
        for h_index, group in enumerate(by_h.tolist()):
            by_r = transform(22, 0, 1) * Matrix(23, width, group)
            for r_index, line in enumerate(by_r.tolist()):
                if h_index == 0 and r_index < 2:
                    continue
                leaves += certify(Matrix(rows, 5, line), box, box)
                count += 1
    check(count == 816, "incomplete parameter or radial coverage")
    return leaves


def main():
    check(sys.argv[1:] == [], "unexpected argument")
    check(flint.__version__ == "0.9.0" and flint.__FLINT_VERSION__ == "3.6.0", "FLINT version")
    flint.ctx.threads = 1
    poly = expansion()
    box = (Q(-7, 5), Q(3, 4))
    left = Q(618033988749, 10**12)
    right = left + Q(1, 10**12)
    check(0 < left and left * left + left < 1 < right * right + right, "bracket")
    print("Direct expansion and critical identity OK,", len(poly), "nonzero terms")
    for t in (left, right):
        leaves = evaluate(poly, t, box)
        print("Root enclosure endpoint", t, "passed,", leaves, "leaves")
    print("PASS. Projective sign check")


if __name__ == "__main__":
    main()
