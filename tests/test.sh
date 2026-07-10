#!/bin/bash

# 1. Safety First
# This is standard bash practice. It tells the script to fail immediately if any 
# command fails (-e), if an undefined variable is used (-u), or if a command within 
# a pipeline fails (-o pipefail).
set -uo pipefail

# 2. The Core Fix: Creating the Harbor Output Directory
# The original script just dumped everything into the main /app/ folder.
# Harbor strictly requires that all grading outputs go into the /logs/verifier/ directory.
# This command ensures that folder exists before we try to put anything inside it.
mkdir -p /logs/verifier

# 3. Running the Test and Generating the CTRF Report
# The original script ran pytest but completely skipped generating the CTRF report.
# We added `--json-ctrf=/logs/verifier/ctrf.json` so the grading system gets the 
# detailed test breakdown it expects, saved in the exact right location.
if pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -rA; then

# 4. The Core Fix: Writing the Reward Score
# $? checks the exit code of the previous command (pytest). If it's 0, all tests passed.
# We changed the output path from `/app/reward.txt` to `/logs/verifier/reward.txt`.
# If the AI passes, it gets a 1 (reward). If it fails, it gets a 0.
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi 


