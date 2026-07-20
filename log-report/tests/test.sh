#!/bin/bash
# Verifier entrypoint. Runs the pytest checks and reports the outcome to Harbor via
# /logs/verifier/reward.txt (1 = pass, 0 = fail) and a CTRF report at
# /logs/verifier/ctrf.json. Do not use `set -e`: the reward must still be written
# when the tests fail.

mkdir -p /logs/verifier

# pytest and pytest-json-ctrf are baked into the environment image (environment/Dockerfile),
# so the verifier runs fully offline.
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
rc=$?

if [ "$rc" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
