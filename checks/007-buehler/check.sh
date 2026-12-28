#!/bin/sh
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
lean --version
lean -DwarningAsError=true -o "$d/Harmony.olean" Harmony.lean
LEAN_PATH="$d${LEAN_PATH:+:$LEAN_PATH}" lean -DwarningAsError=true Audit.lean
python3 verify.py
