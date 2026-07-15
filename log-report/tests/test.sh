#!/bin/bash
set -uo pipefail

# pytest and pytest-json-ctrf are already installed in the environment
# image (environment/Dockerfile) - this just runs plain pytest, no
# verify-time installs.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
