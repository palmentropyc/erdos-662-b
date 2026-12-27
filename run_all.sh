#!/bin/sh
# Reproduces every check. Needs only Python 3 (standard library). Exit status 0 only if all checks pass.
# Theorem 2 rests on the first two programs; the last three only test the hand proof of Theorem 1.
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
mkdir -p logs
run() { log=$1; shift; echo "== $*"; "$PY" "$@" > "logs/$log" 2>&1 || { cat "logs/$log"; echo "FAILED: $*"; exit 1; }; cat "logs/$log"; }
run check_crystals.log src/check_crystals.py
run check_block.log src/check_block.py
# control: moving one point by 0.001 must be rejected by both programs
"$PY" - <<'P' > logs/bad.json
import json
d = json.load(open("src/crystals.json")); d["crystals"][0]["P"][1][0] += 10000; print(json.dumps(d))
P
for p in src/check_crystals.py src/check_block.py; do
  if "$PY" "$p" logs/bad.json > logs/control.log 2>&1; then echo "FAILED: $p accepted a wrong set"; exit 1; fi
  grep -q "^FAIL:" logs/control.log || { cat logs/control.log; echo "FAILED: unexpected error in the control"; exit 1; }
  echo "control rejected by $p: $(cat logs/control.log | tail -n 1)"
done
rm -f logs/bad.json logs/control.log
run test_lemmas.log src/test_lemmas.py 60
run test_counting.log src/test_counting.py 60
run test_counting2.log src/test_counting2.py 1 60
# control: with 1.75 in place of sqrt 3 the same program must find violations
if "$PY" src/test_counting2.py 1 20 1.75 > logs/control.log 2>&1; then echo "FAILED: test_counting2 found nothing at 1.75"; exit 1; fi
grep -q "^VIOLATION" logs/control.log || { cat logs/control.log; echo "FAILED: unexpected error in the control"; exit 1; }
echo "control at 1.75: $(grep "^VIOLATION" logs/control.log | head -n 1)"; rm -f logs/control.log
echo "ALL CHECKS PASSED"
