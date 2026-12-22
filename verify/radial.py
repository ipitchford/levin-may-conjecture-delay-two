#!/usr/bin/env python3
"""Optional cubic radial calculation. Exact polynomial identity by interpolation."""

from fractions import Fraction as Q
import sys

# Coefficients in ascending order
NUM = (2, 4, -12, -40, -36, -1, 39, 53, 36, 13, 2)


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def numerator(s):
    return sum(c * s**i for i, c in enumerate(NUM))


def denominator(s):
    return (
        4
        * s
        * s
        * (s + 2)
        * (3 * s + 2)
        * (s**3 + s * s + 2 * s + 1)
        * (s**3 + 3 * s * s + 2 * s - 1)
    )


def identity(s):
    # x+y*z for z^2=(1+s)z-s(1+s), formal even if roots coincide.
    t = 1 + s
    p = s * t
    a = s * p

    def mul(*pairs):
        x, y = 1, 0
        for u, v in pairs:
            x, y = x * u - p * y * v, x * v + y * u + t * y * v
        return x, y

    def combine(*terms):
        return tuple(sum(c * b[i] for c, b in terms) for i in range(2))

    z = (0, 1)
    z2 = mul(z, z)
    Pp = (p**3 - p**2 + a, 0)
    Pz2 = combine((1, mul(z2, z2, z2)), (-1, mul(z2, z2)), (a, (1, 0)))
    deriv = combine((3, z2), (-2, z))
    # N/D is c/z, with all denominators cleared.
    N = combine((-a, mul(Pp, Pz2)), (2 * a * a, Pz2), (a * a, Pp))
    D = mul((2, 0), z, deriv, Pp, Pz2)
    conj = (D[0] + t * D[1], -D[1])
    norm, zero = mul(D, conj)
    u, v = mul(N, conj)
    check(
        zero == 0 and (2 * u + t * v) * denominator(s) == 2 * norm * numerator(s),
        "cleared radial identity",
    )


def main():
    check(len(sys.argv) == 1, "unexpected argument")
    # Both sides have degree <=40 in s after taking the real part.
    for s in range(41):
        identity(s)
    lo, hi = Q(1, 2), Q(31, 50)
    check(denominator(lo) > 0 and lo**3 + 3 * lo**2 + 2 * lo - 1 > 0, "denominator")
    check(sum(c * (hi if c > 0 else lo) ** i for i, c in enumerate(NUM)) < 0, "uniform sign")

    # Reduce (3*s-8)*denominator(s) - 44*numerator(s) at s^2+s=1.
    # Its degree is <=11. Evaluate in Z[s]/(s^2+s-1) by ordinary Horner arithmetic.
    def product(*args):
        u, v = 1, 0
        for x, y in args:
            u, v = u * x + v * y, u * y + v * x - v * y
        return u, v

    def evaluate(coeffs):
        u, v = 0, 0
        for c in reversed(coeffs):
            u, v = v + c, u - v
        return u, v

    D = product(
        (4, 0), (0, 1), (0, 1), (2, 1), (2, 3), evaluate((1, 2, 1, 1)), evaluate((-1, 2, 3, 1))
    )
    check(product((-8, 3), D) == product((44, 0), evaluate(NUM)), "threshold value")
    left, right = Q(61803, 10**5), Q(61804, 10**5)
    check(
        left * left + left < 1 < right * right + right
        and Q(-140, 1000) < (3 * left - 8) / 44 < (3 * right - 8) / 44 < Q(-139, 1000),
        "coefficient enclosure",
    )
    print("PASS. Re(c/z) < 0 on 1/2 <= s <= 31/50. Critical (3A-8)/44 in (-0.140,-0.139)")


if __name__ == "__main__":
    main()
