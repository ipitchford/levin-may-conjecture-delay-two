#!/usr/bin/env python3
"""Require a nonzero exit and the expected diagnostic for each perturbation."""

import subprocess
import sys
from pathlib import Path

cases = {
    "above": "negative quadratic drop above threshold",
    "cubic": "critical cubic identity",
    "box": "lower barrier",
    "tail": "Taylor tail",
    "margin": "nonpositive face bound",
    "quartic": "nonpositive face bound",
}


def main():
    if len(sys.argv) != 1:
        sys.exit("unexpected argument")
    for fault, diagnostic in cases.items():
        cmd = [
            sys.executable,
            "-I",
            "-B",
            "-O",
            str(Path(__file__).with_name("verify.py")),
            "--fault",
            fault,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if (
            proc.returncode != 1
            or not proc.stderr.startswith("FAIL: ")
            or diagnostic not in proc.stderr
            or "PASS" in proc.stdout
        ):
            sys.exit(f"unexpected result for {fault}: {proc!r}")
        print(f"{fault} rejected (exit 1): {proc.stderr.strip()}")
    print("PASS. All six negative controls rejected")


if __name__ == "__main__":
    main()
