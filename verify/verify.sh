#!/usr/bin/env bash
# Replay the certificate for "Local stability implies global stability for the
# delayed Ricker map with delay two".
#
# Usage (from any directory):
#   bash verify/verify.sh quick   # standard-library checks: verify.py, controls.py, radial.py
#   bash verify/verify.sh full    # quick + crosscheck.py + compare.py (needs python-flint 0.9.0)
#
# Interpreter: by default the script uses
#   uv run -q --no-project --python 3.14 --with python-flint==0.9.0 --with mpmath==1.3.0 python
# Set PYTHON to another interpreter command to override, e.g.
#   PYTHON=/usr/bin/python3 bash verify/verify.sh quick
# Every check runs with -I -B -O (isolated, no bytecode, assertions disabled; the
# programs use explicit exceptions, never assert). Each output is compared with
# verify/expected/<name>.txt; any difference or nonzero exit fails the replay.
set -euo pipefail

mode="${1:-quick}"
case "$mode" in
  quick) checks="verify controls radial" ;;
  full) checks="verify controls radial crosscheck compare" ;;
  *) echo "usage: verify.sh quick|full" >&2; exit 2 ;;
esac

here="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
if [ -n "${PYTHON:-}" ]; then
  read -r -a py <<< "$PYTHON"
else
  py=(uv run -q --no-project --python 3.14 --with python-flint==0.9.0 --with mpmath==1.3.0 python)
fi

out="$(mktemp -d)"
"${py[@]}" -I -B -c 'import sys; print("interpreter:", sys.version.split()[0])'
for name in $checks; do
  start=$(date +%s)
  if ! "${py[@]}" -I -B -O "$here/$name.py" > "$out/$name.txt" 2> "$out/$name.err"; then
    echo "FAIL: $name.py exited nonzero" >&2
    cat "$out/$name.txt" "$out/$name.err" >&2
    exit 1
  fi
  if ! diff -u "$here/expected/$name.txt" "$out/$name.txt"; then
    echo "FAIL: $name.py output differs from expected/$name.txt" >&2
    exit 1
  fi
  end=$(date +%s)
  echo "ok  $name.py  ($((end - start)) s wall)"
done
echo "PASS. All $mode checks reproduced their expected output."
