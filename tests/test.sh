#!/bin/bash
# Harbor verifier entrypoint.
#
# pytest + pytest-json-ctrf are baked into the environment image
# (see environment/Dockerfile). Results are reported to Harbor via:
#   /logs/verifier/reward.txt  -> "1" (pass) or "0" (fail)
#   /logs/verifier/ctrf.json   -> CTRF-format per-test report
set -uo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit "$status"
