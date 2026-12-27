#!/bin/sh
# Runs the two sanity checks; exit code 0 only if both pass. Needs python3, standard library only. PYTHON=... selects the interpreter.
cd "$(dirname "$0")" || exit 1
PY=${PYTHON:-python3}; mkdir -p logs; bad=0
for p in check_exhaustive check_random; do
  "$PY" -B "src/$p.py" > "logs/$p.log" 2>&1; rc=$?
  tail -1 "logs/$p.log" | sed "s/^/$p: /"
  if [ $rc -ne 0 ] || ! grep -q "^ALL CHECKS PASSED" "logs/$p.log"; then echo "$p FAILED (exit code $rc)"; bad=1; fi
done
[ $bad -eq 0 ] && echo "run_all: everything passed"
exit $bad
