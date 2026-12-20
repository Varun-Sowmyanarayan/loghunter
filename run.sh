#!/bin/bash
# Tells the computer "run this file with bash"

set -e
# if any command fails, stop the script right away instead of carrying on.

trap 'rm -f access.log' EXIT
#promise: when the script ends (success or failure), delete access.log. This is the cleanup.

echo "Step 1: making the fake log..."
#print a message so you can see what's happening

python3 make_log.py
#run the python file that creates the fake log

echo "Step 2: hunting for suspicious requests..."

python3 hunt.py
#run the python file that scans the log and prints the report

echo "Cleaning up..."

rm -f access.log
#delete the fake log. The "-f" means don't complain if its already gone

echo "Done. Nothing left running"
