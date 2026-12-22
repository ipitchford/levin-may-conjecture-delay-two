#!/usr/bin/env python3
"""Draw Figure 1 of the paper (illustration only; nothing here enters the proof).

Panel (a): the parameter ranges on the alpha axis for which global stability of the
delay-two Ricker map was proved before this paper, and the range proved here.
Panel (b): log-coordinate amplitude of one orbit at the critical value alpha* and at
alpha = 0.55, computed in double precision.

Run from this directory:
  uv run -q --no-project --python 3.14 --with matplotlib==3.10.8 --with numpy python -I -B make_figure.py
"""

import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402

A = (math.sqrt(5) - 1) / 2


def amplitude(alpha, y0, steps, every):
    """Return (n, max |y| over the last three entries) sampled at logarithmic times."""
    u, v, w = y0
    out = []
    targets = sorted({int(round(10 ** (k / every))) for k in range(0, every * 7 + 1)})
    targets = [t for t in targets if 1 <= t <= steps]
    ti = 0
    for n in range(1, steps + 1):
        u, v, w = v, w, w - alpha * math.expm1(u)
        if ti < len(targets) and n == targets[ti]:
            out.append((n, max(abs(u), abs(v), abs(w))))
            ti += 1
    return out


def main():
    if len(sys.argv) != 1:
        sys.exit("unexpected argument")
    plt.rcParams.update({"font.size": 9, "font.family": "STIXGeneral", "mathtext.fontset": "stix", "pdf.fonttype": 42})
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(6.3, 5.4), gridspec_kw={"height_ratios": [1, 1.5]}
    )

    # Panel (a): ranges on the alpha axis.
    rows = [
        ("Kocić–Ladas (1992): $\\alpha\\leq 1/3$", 0, 1 / 3, "0.75"),
        ("Liz–Tkachenko–Trofimchuk (2006): $\\alpha\\leq 1/2$", 0, 1 / 2, "0.6"),
        ("Tkachenko–Trofimchuk (2006): $\\alpha<5/9$", 0, 5 / 9, "0.45"),
        ("This paper: $0<\\alpha\\leq\\alpha^*$", 0, A, "#1f5fa8"),
    ]
    for i, (label, a, b, colour) in enumerate(rows):
        y = len(rows) - 1 - i
        ax1.plot([a, b], [y, y], lw=7, color=colour, solid_capstyle="butt")
        ax1.text(0.005, y + 0.33, label, fontsize=8, va="bottom")
    ax1.axvspan(5 / 9, A, color="#1f5fa8", alpha=0.12, lw=0)
    ax1.axvline(A, color="k", lw=0.8, ls="--")
    ax1.text(A + 0.004, 3.35, "$\\alpha^*=(\\sqrt{5}-1)/2$\nlocal stability lost", fontsize=8, va="top")
    ax1.text(A + 0.006, -0.05, "new range $[5/9,\\alpha^*]$", ha="left", va="center", fontsize=7.5, color="#1f5fa8")
    ax1.set_xlim(0, 0.75)
    ax1.set_ylim(-1.0, 4.0)
    ax1.set_yticks([])
    ax1.set_xlabel("growth parameter $\\alpha$")
    ax1.set_title("(a) Proved global stability ranges for delay $d=2$", fontsize=9, loc="left")
    for side in ("left", "right", "top"):
        ax1.spines[side].set_visible(False)

    # Panel (b): decay of one orbit, log coordinates y = log(x/alpha).
    start = (0.3, 0.0, -0.15)
    crit = amplitude(A, start, 10**6, 8)
    sub = amplitude(0.55, start, 10**3, 8)
    ax2.loglog([n for n, _ in crit], [r for _, r in crit], ".", ms=3.5, color="#1f5fa8",
               label="$\\alpha=\\alpha^*$ (critical)")
    ax2.loglog([n for n, _ in sub], [max(r, 1e-17) for _, r in sub], "x", ms=3.5, color="0.35",
               label="$\\alpha=0.55$")
    n0, r0 = crit[-1]
    ref = [(n, r0 * math.sqrt(n0 / n)) for n, _ in crit if n >= 30]
    ax2.loglog([n for n, _ in ref], [r for _, r in ref], "k--", lw=0.8,
               label="slope $-1/2$ (reference line)")
    ax2.set_ylim(1e-12, 3)
    ax2.set_xlabel("iteration $n$")
    ax2.set_ylabel("$\\max(|y_{n-2}|,|y_{n-1}|,|y_n|)$")
    ax2.set_title("(b) One orbit, from $(y_{-2},y_{-1},y_0)=(0.3,0,-0.15)$ (numerical illustration)",
                  fontsize=9, loc="left")
    ax2.legend(fontsize=8, loc="lower left", frameon=False)
    fig.tight_layout()
    fig.savefig("figure1.pdf", metadata={"CreationDate": None, "Creator": None, "Producer": None})
    print(f"critical orbit amplitude at n={n0}: {r0:.4g}; r*sqrt(n) = {r0 * math.sqrt(n0):.4g}")


if __name__ == "__main__":
    main()
