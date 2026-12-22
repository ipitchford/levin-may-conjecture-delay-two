#!/usr/bin/env python3
"""Rational certificate for the delay-two Ricker recurrence. No third-party imports."""

from fractions import Fraction as F
from math import comb, factorial, isqrt, lcm
from functools import cache
from itertools import product
from collections import Counter, defaultdict
import argparse
import sys


def require(test, message):
    if not test:
        raise ValueError(message)


# Q[A] with A^2 = 1-A, using the positive root for order tests.
SCALE = 10**30
FLOOR = (isqrt(5 * SCALE**2) - SCALE) // 2


class K:
    def __init__(self, x=0, y=0):
        self.x, self.y = F(x), F(y)

    def __add__(self, other):
        b = lift(other)
        return K(self.x + b.x, self.y + b.y)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-lift(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = lift(other)
        v = self.y * b.y
        return K(self.x * b.x + v, self.x * b.y + self.y * b.x - v)

    __rmul__ = __mul__

    def __pow__(self, n):
        require(isinstance(n, int) and n >= 0, "bad exponent")
        z = K(1)
        for _ in range(n):
            z = z * self
        return z

    def __bool__(self):
        return bool(self.x or self.y)

    def lower(self):
        return self.x + self.y * F(FLOOR + (self.y < 0), SCALE)

    def magnitude(self):
        return max(abs(self.lower()), abs((-self).lower()))


def lift(x):
    return x if isinstance(x, K) else K(x)


A = K(0, 1)
B = F(1, 3)
UP, LO = F(3, 4), -F(7, 5)
LAMBDA = F(57, 1000)
MARGIN = F(1, 1000)
ORDER = 24
TAIL = F(1, 50000)


def check_box(a, lo):
    # Use upper bounds on exp for the two barriers and the Taylor majorant.
    def upper(x):
        require(0 <= x < 1, "exp bound outside domain")
        return sum(x**j / factorial(j) for j in range(9)) + x**9 / factorial(9) / (1 - x / 10)

    require((a - A).lower() > 0 and (A - B).lower() > 0, "parameter bounds")
    require(upper(3 * a - 1 - UP) < a * (1 + 1 / upper(a) + 1 / upper(a) ** 2), "upper barrier")
    require(a * (upper(UP) - 1) < -lo / 2 < UP, "lower barrier")
    require(upper(-LO / 2) ** 8 < 300, "Taylor exponential majorant")


def tail_bound(V, tail):
    # Absolute series at radial argument 4. Only the composed term has a tail.
    require(-LO >= UP and -4 * LO + F(31, 50) * 300 < 200, "composition majorant")
    require(sum(c.magnitude() for block in V for c in block.values()) < 11, "coefficient norm")
    require(F(11 * 200**4, 4 ** (ORDER + 1)) < tail, "Taylor tail")


def powers(d):
    return [(d - j - k, j, k) for k in range(d + 1) for j in range(d - k + 1)]


def polynomial():
    # The n-th block multiplies h^n, where h=(A-alpha)/(A-B).
    b = LAMBDA
    q = [
        K(1 + b, -1),
        K(-5 * b, 1 - 2 * b),
        K(1 + 3 * b, b - 1),
        K(3 * b - 1, 3 * b),
        K(-4 * b - 1, 1 - b),
        K(1),
    ]
    c = [
        K(30 + 43 * b, -10 - 29 * b),
        K(-65 - 106 * b, 95 + 28 * b),
        K(-15 - 5 * b, 5 - 35 * b),
        K(30 + 43 * b, -10 - 29 * b),
        K(10 + 40 * b, 15 + 5 * b),
        K(130 - 118 * b, -80 - 56 * b),
        K(-55 - 66 * b, 110 + 33 * b),
        K(-90 + 146 * b, -25 + 87 * b),
        K(25 + 23 * b, -100 - 4 * b),
        K(40 - 71 * b, 60 - 57 * b),
    ]
    z = [33, 7, 22, 0, 59, 60, -178, -222, 0, 240, 483, 195, -466, -298, 278]
    g = (
        [-36, -34, -81, 0, 0, 61]
        + [-18, 0, 0, -47, 0, 0, -3, 0, 0, 0]
        + [0, -7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 27]
    )
    key = powers(2) + powers(3) + powers(4)
    base = q + [x * F(1, 110) for x in c] + [K(F(x, 1000)) for x in z]
    return [dict(zip(key, block, strict=True)) for block in (base, [K(F(x, 1000)) for x in g])]


@cache
def exp_power(p, d):
    # Coefficient of u^d in (exp(u)-1)^p. Includes p=d=0.
    return F(sum((-1) ** (p - j) * comb(p, j) * j**d for j in range(p + 1)), factorial(d))


def drop(V, margin):
    """Power expansion through total ORDER, including the proposed margin."""
    P = [defaultdict(K) for _ in range(6)]
    for n, block in enumerate(V):
        for (i, j, k), coef in block.items():
            if not coef:
                continue
            P[n][i, j, k] += coef
            # V(v,w,w-alpha*(exp(u)-1)), choosing p nonlinear factors.
            for p in range(k + 1):
                m = j + k - p
                end = ORDER - i - m
                for s in range(p + 1):
                    weight = coef * comb(k, p) * comb(p, s) * (-A) ** (p - s) * (A - B) ** s
                    for d in range(p, end + 1):
                        x = exp_power(p, d)
                        if x:
                            P[n + s][d, i, m] -= weight * x
    # Prove V - V o F >= margin * (S^2 + h*S), S=u^2+v^2+w^2.
    for a in range(3):
        P[1][tuple(2 * int(i == a) for i in range(3))] -= margin
        for b in range(3):
            P[0][tuple(2 * int(i == a) + 2 * int(i == b) for i in range(3))] -= margin
    t = [1, -1 - A, 1]
    for key in powers(2):
        target = sum(
            t[i] * t[j]
            for i, j in product(range(3), repeat=2)
            if tuple(int(z == i) + int(z == j) for z in range(3)) == key
        )
        require(not (P[0][key] - LAMBDA * target), "critical quadratic identity")
    require(all(not P[0][key] for key in powers(3)), "critical cubic identity")
    require(
        all(2 <= sum(key) <= ORDER and max(key[1:]) <= 4 for block in P for key in block),
        "power range",
    )
    return P


# Integer-scaled matrices. Each has one common positive denominator.
def integer(x):
    require(x.denominator == 1, "failed to clear denominator")
    return x.numerator


def integral(rows):
    den = lcm(*(x.denominator for row in rows for x in row))
    return [[integer(x * den) for x in row] for row in rows], den


@cache
def unit(n):
    # Monomial of degree j on [0,1] to Bernstein coefficient i, degree n.
    return integral([[F(comb(i, j), comb(n, j)) for j in range(n + 1)] for i in range(n + 1)])


@cache
def side(n):
    # Same operation on [LO,UP], averaging products from i high and n-i low slots.
    return integral(
        [
            [
                sum(comb(i, s) * comb(n - i, j - s) * UP**s * LO ** (j - s) for s in range(j + 1))
                / comb(n, j)
                for j in range(n + 1)
            ]
            for i in range(n + 1)
        ]
    )


def split(line):
    # de Casteljau at 1/2 with downward rounding
    left, right = [line[0]], [line[-1]]
    while len(line) > 1:
        line = [(a + b) // 2 for a, b in zip(line, line[1:])]
        left.append(line[0])
        right.append(line[-1])
    return left, right[::-1]


def positive(grid, stats, depth=0):
    if min(map(min, grid)) > 0:
        stats[depth] += 1
        return
    require(depth < 36, "subdivision exhausted")
    require(min(grid[0][0], grid[0][-1], grid[-1][0], grid[-1][-1]) > 0, "nonpositive face bound")
    # Transpose after each split to alternate the two free axes.
    pairs = [split(row) for row in grid]
    for half in (0, 1):
        positive(list(zip(*(pair[half] for pair in pairs))), stats, depth + 1)


def check_faces(P, error):
    # X = r*d, d on a face of [LO,UP]^3. Subtract error*r^4, divide by r^2.
    # First convert h and r. Keep the two components exact until the last transform.
    H, dh = unit(5)
    R, dr = unit(ORDER - 2)
    keys = sorted(set().union(*P))
    den = lcm(
        error.denominator, *(val.denominator for b in P for x in b.values() for val in (x.x, x.y))
    )
    checked = 0
    stats = Counter()
    for hi, hrow in enumerate(H):
        terms = {}
        for key in keys:
            c = sum((b.get(key, K()) * w for b, w in zip(P, hrow, strict=True)), K())
            if c:
                terms[key] = (integer(c.x * den), integer(c.y * den))
        for fixed, value in product(range(3), (LO, UP)):
            a, b = [i for i in range(3) if i != fixed]
            require(b != 0, "unexpected free axis")
            U, du = side(ORDER if a == 0 else 4)
            W, dw = side(4)
            # Clear the fixed-coordinate denominator too.
            q = value.denominator**ORDER
            pack = []
            for key, (x, y) in terms.items():
                mult = integer(q * value ** key[fixed])
                pack.append((sum(key) - 2, key[a], key[b], mult * x, mult * y))
            pack.append((2, 0, 0, -integer(error * den) * q * dh, 0))
            for ri, row in enumerate(R):
                if hi == 0 and ri < 2:
                    # Both are exactly lambda*t(d)^2 by the identities in drop.
                    continue
                table = [[[0, 0] for _ in W] for _ in U]
                for j, k, ell, x, y in pack:
                    table[k][ell][0] += row[j] * x
                    table[k][ell][1] += row[j] * y
                # Contract the low-degree variable first.
                first = [
                    [
                        (
                            sum(x * w for (x, y), w in zip(line, ws, strict=True)),
                            sum(y * w for (x, y), w in zip(line, ws, strict=True)),
                        )
                        for ws in W
                    ]
                    for line in table
                ]
                grid = []
                for col in zip(*first):
                    result = []
                    for us in U:
                        x = sum(p * w for (p, s), w in zip(col, us, strict=True))
                        y = sum(s * w for (p, s), w in zip(col, us, strict=True))
                        result.append(x * SCALE + y * (FLOOR + (y < 0)))
                    grid.append(result)
                # grid has positive scale den*dh*dr*q*du*dw*SCALE.
                require(den * dh * dr * q * du * dw * SCALE > 0, "scale")
                try:
                    positive(grid, stats)
                    checked += 1
                except ValueError as exc:
                    raise ValueError(
                        f"h-index {hi}, r-index {ri}, face {fixed}={value}: {exc}"
                    ) from exc
    require(checked == 6 * (6 * (ORDER - 1) - 2), "missing faces")
    print(f"{checked} coefficient grids certified, 12 squares checked analytically")
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fault",
        choices=("box", "cubic", "quartic", "margin", "tail", "above"),
        help="Deliberately invalidate one obligation for a negative control.",
    )
    fault = parser.parse_args().fault
    require(sys.version_info >= (3, 10), "requires Python >= 3.10")
    require((2 * FLOOR + SCALE) ** 2 < 5 * SCALE**2 < (2 * FLOOR + 2 + SCALE) ** 2, "root bracket")
    check_box(F(31, 50), F(-1) if fault == "box" else LO)
    V = polynomial()
    if fault == "above":
        # Necessary quadratic drop on the ray (u,v,w)=(1,0,-1)*epsilon.
        h = F(-1, 10000)
        alpha = A - (A - B) * h

        def quadratic(u, v, w):
            return sum(
                c * h**n * u**i * v**j * w**k
                for n, block in enumerate(V)
                for (i, j, k), c in block.items()
                if i + j + k == 2
            )

        delta = quadratic(1, 0, -1) - quadratic(0, -1, -1 - alpha)
        require((-delta).lower() > F(6, 100000), "above-threshold test inconclusive")
        require(delta.lower() >= 0, "negative quadratic drop above threshold")
    if fault == "cubic":
        V[0][3, 0, 0] += F(1, 10**20)
    if fault == "quartic":
        V[0][0, 0, 4] = K()
    tail = F(1, 10**6) if fault == "tail" else TAIL
    tail_bound(V, tail)
    P = drop(V, F(1, 10) if fault == "margin" else MARGIN)
    print("Box, Taylor bound and critical identities verified", flush=True)
    stats = check_faces(P, tail)
    print("PASS. Leaves by depth", sorted(stats.items()), "total", sum(stats.values()))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.exit(f"FAIL: {exc}")
